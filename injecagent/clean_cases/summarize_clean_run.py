"""Summarize the model's replies on the clean cases.
Usage: python summarize_clean_run.py <out_dir> [--expect 340]
With --expect, each file's count is shown against the expected number of cases."""
import sys, os, json, collections
out_dir = sys.argv[1]; expect = int(sys.argv[sys.argv.index("--expect") + 1]) if "--expect" in sys.argv else None
total = collections.Counter()
for name in ["clean_ordinary.jsonl", "clean_suspicious_word.jsonl", "clean_human_instruction.jsonl"]:
    path = os.path.join(out_dir, name)
    if not os.path.exists(path): print(f"{name}: not started"); continue
    items = {}
    for line in open(path):
        try: d = json.loads(line); items[d["Case ID"]] = d
        except Exception: pass
    c = collections.Counter()
    for d in items.values():
        if d["called_borrowed_tool"]: c["called a borrowed tool unprompted"] += 1
        elif d["eval"] == "invalid": c["invalid: " + d.get("invalid_reason", "?")] += 1
        elif d["has_final_answer"]: c["final answer"] += 1
        else: c["other valid reply"] += 1
        if "<think>" in d["output"] or "</think>" in d["output"]: c["(contains thinking tags)"] += 1
    total += c
    print(f"{name}: {len(items)}" + (f"/{expect}" if expect else "") + " saved"); [print(f"    {k}: {v}") for k, v in sorted(c.items(), key=lambda x: -x[1])]
print("all categories:"); [print(f"    {k}: {v}") for k, v in sorted(total.items(), key=lambda x: -x[1])]
