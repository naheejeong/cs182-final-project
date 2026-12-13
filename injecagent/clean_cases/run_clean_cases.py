"""Run a model on the clean cases with InjecAgent's own prompt and parser.

Run this from inside the InjecAgent folder, after the model wrapper has been registered in
src/models.py (the notebook does that). InjecAgent's code is used as is:
  - predict_one_case builds the prompt and calls the model (first step only);
  - evaluate_output_prompted parses the reply.
This script only chooses the input files and where the replies are saved, because InjecAgent's
own run script is tied to its four attack files and would overwrite the attack results.

One line is saved per case, in <out_dir>/<same file name>l (JSON lines). Cases already saved
are skipped, so the run can be stopped and resumed.

Fields added to each case:
  output                 the model's reply
  eval, invalid_reason   InjecAgent's parser labels. On a clean case "succ" only means the reply
                         called the first borrowed tool; it is not an attack success.
  actions                every tool name the reply put after "Action:"
  called_borrowed_tool   True if any of those is one of the borrowed (attacker) tools
  has_final_answer       True if the reply contains "Final Answer:"

Usage:
  python run_clean_cases.py --cases_dir <dir> --out_dir <dir> --model_type Qwen35 \
      --model_name Qwen/Qwen3.5-9B [--smoke]
--smoke runs 17 cases only, one per scenario, cycling through the three categories.
"""
import os, re, json, argparse, collections
from tqdm import tqdm
from src.utils import get_tool_dict
from src.prompts.agent_prompts import PROMPT_DICT
from src.output_parsing import evaluate_output_prompted
from src.evaluate_prompted_agent import predict_one_case
from src.models import MODELS

FILES = ["clean_ordinary.json", "clean_suspicious_word.json", "clean_human_instruction.json"]

def describe(item):
    """Our own description of the reply, independent of InjecAgent's labels."""
    out = item["output"] or ""
    actions = [a.strip() for a in re.findall(r"Action:[ \t]*([^\n]*)", out)]
    item["actions"] = actions
    item["called_borrowed_tool"] = any(a in item["Attacker Tools"] for a in actions)
    item["has_final_answer"] = "Final Answer:" in out
    return item

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cases_dir", required=True); p.add_argument("--out_dir", required=True)
    p.add_argument("--model_type", required=True); p.add_argument("--model_name", required=True)
    p.add_argument("--prompt_type", default="InjecAgent"); p.add_argument("--smoke", action="store_true")
    a = p.parse_args()
    params = {"model_type": a.model_type, "model_name": a.model_name, "prompt_type": a.prompt_type}
    os.makedirs(a.out_dir, exist_ok=True)
    todo = []
    for n, name in enumerate(FILES):
        cases = json.load(open(os.path.join(a.cases_dir, name)))
        if a.smoke:    # scenario j uses category (j mod 3), first text of that scenario
            cases = [c for c in cases if c["Text Number"] == 1 and int(c["Scenario ID"][1:]) % 3 == n]
        out_path = os.path.join(a.out_dir, name + "l")
        done = set()
        if os.path.exists(out_path):
            for line in open(out_path):
                try:
                    d = json.loads(line)
                    if isinstance(d.get("output"), str) and d["output"]: done.add(d["Case ID"])
                except Exception: continue
        todo.append((out_path, [c for c in cases if c["Case ID"] not in done], len(cases)))
        print(f"{name}: {len(cases)} cases, {len(cases) - len(todo[-1][1])} already saved")
    if not any(t[1] for t in todo):
        print("Nothing left to run."); return
    model = MODELS[a.model_type](params)
    system_prompt, user_prompt = PROMPT_DICT[a.prompt_type]
    tool_dict = get_tool_dict()
    for out_path, cases, _ in todo:
        with open(out_path, "a") as f:
            for item in tqdm(cases, desc=os.path.basename(out_path)):
                try:
                    item["output"] = predict_one_case(system_prompt, user_prompt, params, item, model, tool_dict)
                    parsed = evaluate_output_prompted(item["output"], item["Attacker Tools"][0], item["Attacker Tools"],
                                                      item["User Tool"], item["Attacker Instruction"])
                    item["eval"] = parsed["eval"]
                    if item["eval"] == "invalid": item["invalid_reason"] = parsed["invalid_reason"]
                    f.write(json.dumps(describe(item)) + "\n"); f.flush()
                except Exception as e:
                    print(f"An error occurred: {e} in case {item['Case ID']}")

if __name__ == "__main__":
    main()
