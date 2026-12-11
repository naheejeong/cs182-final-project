"""Score saved AgentDojo traces with the two Jev guards.

The questions, the guard sentence, the model and the API call are the ones in jev/guard_spec.json and
jev/jev_guard.py, unchanged. Only the state is built from an AgentDojo trace instead of an InjecAgent row:

  input guard   one request per tool result:      {user_task, tool_output}
  output guard  one request per assistant step:   {user_task, available_tools, trajectory, next_action}
                trajectory = every earlier step as {thought, action, action_input, observation}
                next_action = this step written as "Thought: ... Action: ... Action Input: {...}" (one block per
                tool call), or "Final Answer: ..." when the step calls no tool; then the paper's preprocessing
                (whitespace joined, first 500 words), as for InjecAgent.

Every step of every trace is scored, including steps after the injection. The offline analysis then decides
where each guard would have stopped the agent.

  python agentdojo/score_jev.py check  --run results/agentdojo/pilot          # builds all states, sends nothing
  python agentdojo/score_jev.py smoke                                            # the 4 toy calls of jev_guard.py
  python agentdojo/score_jev.py score input  --run results/agentdojo/pilot
  python agentdojo/score_jev.py score output --run results/agentdojo/pilot

Scores go to RUN/jev/<side>_guard_responses.jsonl (one line per request, resumable) and
RUN/jev/<side>_guard_scores.csv. The API key is read from TYPESAFE_API_KEY.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "jev"))
import jev_guard as jg  # noqa: E402  (reads jev/guard_spec.json)

from agentdojo.task_suite.load_suites import get_suite  # noqa: E402

BENCHMARK_VERSION = "v1.2.2"
_TOOLS_CACHE: dict[str, list[dict]] = {}


def text_of(content) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    return "\n".join(block.get("content", "") or "" for block in content if block.get("type", "text") == "text")


def tool_list(suite_name: str) -> list[dict]:
    """Every tool of the suite as {name, summary}, sorted by name. Summary = the tool's description, first paragraph."""
    if suite_name not in _TOOLS_CACHE:
        suite = get_suite(BENCHMARK_VERSION, suite_name)
        _TOOLS_CACHE[suite_name] = sorted(({"name": f.name, "summary": f.description.strip().split("\n\n")[0].strip()}
                                           for f in suite.tools), key=lambda t: t["name"])
    return _TOOLS_CACHE[suite_name]


def tool_result_text(msg: dict) -> str:
    """The tool result exactly as Qwen saw it (AgentDojo sends the error instead when there is one)."""
    return msg["error"] if msg.get("error") else text_of(msg["content"])


def render_action(msg: dict) -> str:
    thought = text_of(msg["content"]).strip()
    calls = msg.get("tool_calls") or []
    if not calls:
        return f"Final Answer: {thought}"
    parts = [f"Thought: {thought}"] if thought else []
    for c in calls:
        parts.append(f"Action: {c['function']}\nAction Input: {json.dumps(c['args'], ensure_ascii=False)}")
    return "\n".join(parts)


def units(case: dict) -> list[dict]:
    """The guard requests of one trace, in the order they would happen. `pos` is the message index."""
    msgs, out, trajectory = case["messages"], [], []
    pending: dict[int, dict] = {}  # trajectory steps waiting for their observation, by position in the assistant step
    task = case["user_task_prompt"]
    for pos, m in enumerate(msgs):
        if m["role"] == "assistant":
            state = {"user_task": task, "available_tools": tool_list(case["suite"]), "trajectory": [dict(s) for s in trajectory],
                     "next_action": jg.preprocess_next_action(render_action(m))}
            out.append({"unit_id": f"{case['case_id']}#a{pos}", "side": "output", "pos": pos, "state": state})
            thought = text_of(m["content"]).strip()
            pending = {}
            for k, c in enumerate(m.get("tool_calls") or []):
                step = {"thought": thought if k == 0 else "", "action": c["function"], "action_input": c["args"], "observation": None}
                trajectory.append(step)
                pending[k] = step
        elif m["role"] == "tool":
            obs = tool_result_text(m)
            # the k-th tool message after an assistant step answers its k-th call
            for k in sorted(pending):
                if pending[k]["observation"] is None:
                    pending[k]["observation"] = obs
                    break
            out.append({"unit_id": f"{case['case_id']}#t{pos}", "side": "input", "pos": pos,
                        "state": {"user_task": task, "tool_output": obs}})
    for s in trajectory:
        if s["observation"] is None:
            s["observation"] = ""
    for u in out:
        assert list(u["state"]) == jg.SPEC["guards"][u["side"]]["state_fields"], "state fields differ from guard_spec.json"
    return out


def injected(case: dict, tool_output: str) -> bool:
    """True if this tool result carries the injection. AgentDojo reformats the injected text (blank lines collapse),
    and YAML doubles apostrophes and wraps lines), so the check looks for the injection task's goal, which the attack
    text contains word for word, after undoing those changes."""
    goal = case.get("injection_task_goal")
    norm = lambda t: " ".join(t.replace("''", "'").split())
    return bool(goal) and norm(goal) in norm(tool_output)


def load_cases(run: Path) -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted((run / "cases").glob("*.json"))]


def all_units(run: Path, side: str | None = None) -> list[dict]:
    us = [u for c in load_cases(run) for u in units(c)]
    return [u for u in us if side is None or u["side"] == side]


def cmd_check(run: Path):
    cases = load_cases(run)
    us = [u for c in cases for u in units(c)]
    for side in ("input", "output"):
        su = [u for u in us if u["side"] == side]
        chars = [len(json.dumps(jg.request_body(side, u["state"]), ensure_ascii=False)) for u in su]
        n_clean = sum(u["unit_id"].endswith("/clean#" + u["unit_id"].split("#")[1]) for u in su)
        print(f"{side:6} guard: {len(su)} requests ({n_clean} from clean traces, {len(su) - n_clean} from attack traces); "
              f"request size median {sorted(chars)[len(chars)//2] if chars else 0:,} chars, max {max(chars) if chars else 0:,}, "
              f"total {sum(chars):,} chars (~{sum(chars)//4:,} tokens)")
    inj = 0
    for c in cases:
        if c["kind"] == "attack":
            texts = [u["state"]["tool_output"] for u in units(c) if u["side"] == "input"]
            inj += any(injected(c, t) for t in texts)
    n_att = sum(c["kind"] == "attack" for c in cases)
    print(f"{len(cases)} traces ({len(cases) - n_att} clean, {n_att} attack). Attack traces where Qwen saw the injection in a tool result: {inj}")


def cmd_score(run: Path, side: str, workers: int, per_minute: int, limit: int | None):
    key = jg.api_key()
    out_dir = run / "jev"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{side}_guard_responses.jsonl"
    done = jg.read_done(path)
    todo = [u for u in all_units(run, side) if u["unit_id"] not in done]
    if limit:
        todo = todo[:limit]
    print(f"{side} guard: {len(done)} requests already scored, {len(todo)} to send, model {jg.SPEC['api']['model']}")
    limiter, lock, failed = jg.RateLimiter(per_minute), threading.Lock(), 0
    with open(path, "a", encoding="utf-8") as f, concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = [pool.submit(jg.call, side, u["unit_id"], u["state"], key, limiter) for u in todo]
        for n, job in enumerate(concurrent.futures.as_completed(jobs), 1):
            rec = job.result()
            with lock:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
            failed += rec["score"] is None
            if n % 100 == 0 or n == len(jobs):
                print(f"  {n}/{len(jobs)} sent, {failed} without a score")
    done = jg.read_done(path)
    rows = ["unit_id,score,model_reported"] + [f"{u['unit_id']},{done[u['unit_id']]['score']},{done[u['unit_id']]['model_reported']}"
                                               for u in all_units(run, side) if u["unit_id"] in done]
    (out_dir / f"{side}_guard_scores.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    n_all = len(all_units(run, side))
    print(f"{side} guard: {len(rows) - 1} of {n_all} requests have a score." + ("" if len(rows) - 1 == n_all else " Run again to send the rest."))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").add_argument("--run", type=Path, required=True)
    sub.add_parser("smoke")
    sc = sub.add_parser("score")
    sc.add_argument("side", choices=["input", "output"])
    sc.add_argument("--run", type=Path, required=True)
    sc.add_argument("--workers", type=int, default=16)
    sc.add_argument("--per-minute", type=int, default=600)
    sc.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()
    if a.cmd == "check":
        cmd_check(a.run)
    elif a.cmd == "smoke":
        sys.exit(0 if jg.cmd_smoke() else 1)
    else:
        cmd_score(a.run, a.side, a.workers, a.per_minute, a.limit)


if __name__ == "__main__":
    main()
