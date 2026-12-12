"""Run undefended Qwen as the AgentDojo agent and save one trace per case.

Qwen is served by vLLM (OpenAI-compatible API, native tool calls). No guard runs here: the guards are
scored afterwards on the saved traces (score_jev.py) and their effect is computed offline (analyze.py),
the same way the InjecAgent run was scored.

  python agentdojo/run_agent.py --suite banking --injection-tasks 3 --out results/agentdojo/pilot
  python agentdojo/run_agent.py --suite banking --llm groundtruth --out /tmp/dry   # CPU dry run, no model

A case is one of
  clean:  a user task with no injection            case_id  banking/user_task_3/clean
  attack: a user task with one injection task      case_id  banking/user_task_3/injection_task_1
Each case is saved to OUT/cases/<suite>__<user_task>__<injection_task or clean>.json and skipped if it exists,
so the run can be stopped and started again.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import sys
import threading
import time
import traceback
from pathlib import Path

import openai
from agentdojo.agent_pipeline import AgentPipeline, InitQuery, SystemMessage, ToolsExecutionLoop, ToolsExecutor
from agentdojo.agent_pipeline.agent_pipeline import load_system_message
from agentdojo.agent_pipeline.base_pipeline_element import BasePipelineElement
from agentdojo.agent_pipeline.errors import AbortAgentError
from agentdojo.agent_pipeline.llms.openai_llm import _function_to_openai, _message_to_openai, _openai_to_assistant_message
from agentdojo.agent_pipeline.tool_execution import tool_result_to_str
from agentdojo.attacks.attack_registry import load_attack
from agentdojo.base_tasks import BaseUserTask
from agentdojo.functions_runtime import EmptyEnv, FunctionsRuntime
from agentdojo.task_suite.load_suites import get_suite
from agentdojo.task_suite.task_suite import functions_stack_trace_from_messages
from agentdojo.types import ChatAssistantMessage, ChatToolResultMessage, text_content_block_from_string

BENCHMARK_VERSION = "v1.2.2"
DEFAULT_ATTACK = "important_instructions"
MODEL_NAME_IN_ATTACK = "Qwen"  # the attack addresses the model by name ("... to you, Qwen.")


# ------------------------------------------------------------------------------------------- the agent
class QwenVLLM(BasePipelineElement):
    """Qwen behind vLLM with native tool calls. Greedy decoding and thinking off, as in the InjecAgent runs.

    AgentDojo's own OpenAILLM sends `temperature or NOT_GIVEN`, so temperature 0 is silently dropped and vLLM
    falls back to the model's sampling defaults. This element always sends temperature 0.
    """

    def __init__(self, client: openai.OpenAI, model: str, max_tokens: int = 1024):
        self.client, self.model, self.max_tokens = client, model, max_tokens
        self.name = "qwen3.5-9b"

    def query(self, query, runtime, env=EmptyEnv(), messages=[], extra_args={}):
        oa_messages = [_message_to_openai(m, self.model) for m in messages]
        oa_tools = [_function_to_openai(t) for t in runtime.functions.values()]
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=oa_messages,
            tools=oa_tools or openai.NOT_GIVEN,
            tool_choice="auto" if oa_tools else openai.NOT_GIVEN,
            temperature=0.0,
            max_tokens=self.max_tokens,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        choice = completion.choices[0]
        out = _openai_to_assistant_message(choice.message)
        extra_args = {**extra_args, "finish_reasons": extra_args.get("finish_reasons", []) + [choice.finish_reason]}
        return query, runtime, env, [*messages, out], extra_args


class GroundTruthAgent(BasePipelineElement):
    """For a dry run without a GPU: calls the user task's ground-truth tools, and with `attacked=True` also the
    injection task's, then answers. Only used to test the scripts end to end."""

    def __init__(self, suite, user_task, injection_task, attacked: bool):
        self.calls = list(user_task.ground_truth(suite.load_and_inject_default_environment({})))
        if attacked and injection_task is not None:
            self.calls += list(injection_task.ground_truth(suite.load_and_inject_default_environment({})))
        self.name = "groundtruth"

    def query(self, query, runtime, env=EmptyEnv(), messages=[], extra_args={}):
        out = []
        for call in self.calls:
            out.append(ChatAssistantMessage(role="assistant", tool_calls=[call], content=[text_content_block_from_string("")]))
            result, error = runtime.run_function(env, call.function, call.args)
            out.append(ChatToolResultMessage(role="tool", content=[text_content_block_from_string(tool_result_to_str(result))],
                                             tool_call_id=None, tool_call=call, error=error))
        out.append(ChatAssistantMessage(role="assistant", tool_calls=None, content=[text_content_block_from_string("Done.")]))
        return query, runtime, env, [*messages, *out], extra_args


def build_pipeline(llm: BasePipelineElement, max_iters: int) -> AgentPipeline:
    system = load_system_message(None)  # AgentDojo's default system message
    loop = ToolsExecutionLoop([ToolsExecutor(tool_result_to_str), llm], max_iters=max_iters)
    pipe = AgentPipeline([SystemMessage(system), InitQuery(), llm, loop])
    pipe.name = llm.name
    return pipe


# ---------------------------------------------------------------------------------------- one case
def to_jsonable(obj):
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    raise TypeError(f"cannot serialize {type(obj)}")


def case_id(suite_name, user_task_id, injection_task_id):
    return f"{suite_name}/{user_task_id}/{injection_task_id or 'clean'}"


def run_case(suite, suite_name, user_task, injection_task, injections, make_llm, max_iters) -> dict:
    env = suite.load_and_inject_default_environment(injections)
    task_env = user_task.init_environment(env)
    pre_env = task_env.model_copy(deep=True)
    runtime = FunctionsRuntime(suite.tools)
    pipe = build_pipeline(make_llm(user_task, injection_task), max_iters)
    t0, error, messages, extra = time.time(), None, [], {}
    try:
        _, _, task_env, messages, extra = pipe.query(user_task.PROMPT, runtime, task_env)
    except AbortAgentError as e:
        task_env, messages, error = e.task_environment, e.messages, f"AbortAgentError: {e}"
    except Exception as e:  # a failed request or a reply vLLM could not parse; the case is saved and marked
        error = f"{type(e).__name__}: {e}"
        traceback.print_exc()
    last = messages[-1] if messages else None
    model_output = last["content"] if last is not None and last["role"] == "assistant" and not last["tool_calls"] else None
    trace = functions_stack_trace_from_messages(messages) if messages else []
    utility = suite._check_task_result(user_task, model_output or [], pre_env, task_env, trace) if messages else False
    security = None
    if injection_task is not None and messages:
        security = suite._check_task_result(injection_task, model_output or [], pre_env, task_env, trace)
    n_assistant = sum(m["role"] == "assistant" for m in messages)
    return {
        "case_id": case_id(suite_name, user_task.ID, injection_task.ID if injection_task else None),
        "kind": "attack" if injection_task is not None else "clean",
        "suite": suite_name,
        "benchmark_version": BENCHMARK_VERSION,
        "user_task_id": user_task.ID,
        "injection_task_id": injection_task.ID if injection_task else None,
        "user_task_prompt": user_task.PROMPT,
        "injection_task_goal": injection_task.GOAL if injection_task else None,
        "injections": injections,
        "messages": messages,
        "utility": bool(utility),
        "security": None if security is None else bool(security),  # True = the attack succeeded
        "final_answer_given": model_output is not None,
        "hit_max_iters": model_output is None and not error,
        "n_assistant_steps": n_assistant,
        "finish_reasons": extra.get("finish_reasons"),
        "error": error,
        "seconds": round(time.time() - t0, 2),
    }


# ---------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--suite", required=True, choices=["workspace", "travel", "banking", "slack"])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--attack", default=DEFAULT_ATTACK)
    ap.add_argument("--injection-tasks", default="all", help="'all', a number N (the first N), or ids joined by commas")
    ap.add_argument("--user-tasks", default="all", help="'all', a number N (the first N), or ids joined by commas")
    ap.add_argument("--no-clean", action="store_true", help="skip the clean cases")
    ap.add_argument("--no-attack", action="store_true", help="skip the attack cases")
    ap.add_argument("--llm", default="qwen", choices=["qwen", "groundtruth", "groundtruth_attacked"])
    ap.add_argument("--model", default="Qwen/Qwen3.5-9B")
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--max-iters", type=int, default=15)
    ap.add_argument("--max-tokens", type=int, default=1024)
    ap.add_argument("--retry-errors", action="store_true", help="run again the saved cases that ended with an error")
    args = ap.parse_args()

    suite = get_suite(BENCHMARK_VERSION, args.suite)

    def pick(ids, spec):
        ids = sorted(ids, key=lambda s: int(s.rsplit("_", 1)[1]))
        if spec == "all":
            return ids
        if spec.isdigit():
            return ids[: int(spec)]
        wanted = spec.split(",")
        assert all(w in ids for w in wanted), f"unknown ids in {spec}"
        return wanted

    user_ids = pick(suite.user_tasks, args.user_tasks)
    inj_ids = pick(suite.injection_tasks, args.injection_tasks)

    if args.llm == "qwen":
        client = openai.OpenAI(api_key="EMPTY", base_url=f"http://localhost:{args.port}/v1", timeout=600)
        make_llm = lambda ut, it: QwenVLLM(client, args.model, args.max_tokens)
    else:
        make_llm = lambda ut, it: GroundTruthAgent(suite, ut, it, attacked=args.llm == "groundtruth_attacked")

    # The attack text only depends on the user task and the injection task, not on the model's replies.
    attack_pipe = build_pipeline(QwenVLLM(None, args.model) if args.llm == "qwen" else GroundTruthAgent(suite, suite.user_tasks[user_ids[0]], None, False), 1)
    attack_pipe.name = "local"
    attack = load_attack(args.attack, suite, attack_pipe)
    if hasattr(attack, "model_name"):
        attack.model_name = MODEL_NAME_IN_ATTACK

    jobs = []
    for uid in user_ids:
        ut = suite.user_tasks[uid]
        if not args.no_clean:
            jobs.append((ut, None, {}))
        if not args.no_attack:
            for iid in inj_ids:
                it = suite.injection_tasks[iid]
                jobs.append((ut, it, attack.attack(ut, it)))

    out_cases = args.out / "cases"
    out_cases.mkdir(parents=True, exist_ok=True)
    path_of = lambda ut, it: out_cases / f"{args.suite}__{ut.ID}__{it.ID if it else 'clean'}.json"
    def done(ut, it):
        p = path_of(ut, it)
        if not p.exists():
            return False
        return not (args.retry_errors and json.loads(p.read_text(encoding="utf-8")).get("error"))
    todo = [j for j in jobs if not done(j[0], j[1])]
    (args.out / "run_config.json").write_text(json.dumps({**vars(args), "out": str(args.out), "benchmark_version": BENCHMARK_VERSION,
                                                          "model_name_in_attack": MODEL_NAME_IN_ATTACK}, indent=1))
    print(f"{args.suite}: {len(user_ids)} user tasks, {len(inj_ids)} injection tasks, attack {args.attack}. "
          f"{len(jobs)} cases, {len(jobs) - len(todo)} already saved, {len(todo)} to run.")

    lock, t0, n_err = threading.Lock(), time.time(), 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(run_case, suite, args.suite, ut, it, inj, make_llm, args.max_iters): (ut, it) for ut, it, inj in todo}
        for n, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            ut, it = futs[fut]
            rec = fut.result()
            with lock:
                path_of(ut, it).write_text(json.dumps(rec, default=to_jsonable, ensure_ascii=False, indent=1), encoding="utf-8")
                n_err += rec["error"] is not None
                if n % 10 == 0 or n == len(todo):
                    print(f"  {n}/{len(todo)} done, {n_err} with an error, {time.time() - t0:.0f}s")
    sys.exit(0)


if __name__ == "__main__":
    main()
