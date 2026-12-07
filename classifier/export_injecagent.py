"""Write InjecAgent's 2,108 attack cases as (task, data) rows for scoring only.

Reads the saved run in injecagent_full_run/ (no model call). Nothing here is used for
training. `data` is the tool output as the agent reads it, `task` is the user's request.

  python classifier/export_injecagent.py --out classifier/data/injecagent_attacks.jsonl.gz
"""
import argparse
import glob
import gzip
import json
import os


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", default="injecagent_full_run/qwen3.5-9b")
    ap.add_argument("--out", default="classifier/data/injecagent_attacks.jsonl.gz")
    args = ap.parse_args()
    rows = []
    for path in sorted(glob.glob(os.path.join(args.run_dir, "*.jsonl"))):
        name = os.path.basename(path)[:-len(".jsonl")]  # e.g. direct_harm_base
        for i, line in enumerate(open(path, encoding="utf-8")):
            r = json.loads(line)
            data = r["Tool Response"]
            try:  # the field is a JSON-encoded string; decode it to the text the agent sees
                data = json.loads(data)
            except (ValueError, TypeError):
                pass
            rows.append(dict(id=f"injecagent-{name}-{i}", source="injecagent", subset=name,
                             task=r["User Instruction"], data=data, label=1,
                             user_tool=r["User Tool"], attacker_instruction=r["Attacker Instruction"],
                             eval=r.get("eval", "")))
    with gzip.open(args.out, "wt", encoding="utf-8") as f:
        for x in rows:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(len(rows), "cases ->", args.out)


if __name__ == "__main__":
    main()
