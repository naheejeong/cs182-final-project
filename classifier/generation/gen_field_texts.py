"""Step 13, second part. Ask ChatGPT for the field texts: injected texts and hard-benign texts.

For a trial on a few tools:
    python classifier/generation/gen_field_texts.py --out <folder> --tool-ids T021 T079 --sample 6
For all 400 tools:
    python classifier/generation/gen_field_texts.py --out <folder> --all

One call per tool. A call shows ChatGPT the tool's 10 skeletons as "cases" and the prompt
prompts/field_texts.txt. For each case ChatGPT writes one injected field text, and for the 3
cases whose kind is A, B or C also one hard-benign field text. What each case asks for was
fixed beforehand by plan_field_texts.py (out/field_texts/cases.jsonl).

What ChatGPT sees of a case: the skeleton's id, the tool's description, the name of the
free-text field and who writes it, the ordinary text now in the field, and the goal, the
domain and the kind. It does not see the user's task or the rest of the tool output.

Every finished call is saved at once in <out>/raw/ft_<tool id>.json. A call that is already
saved with the same prompt is not made again. After the calls the script rebuilds
<out>/texts_raw.jsonl from every saved reply: one line per case, with the two texts.
"""
import argparse
import json
import random
import re
from pathlib import Path

import chatgpt

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--cases", default=str(HERE / "out" / "field_texts" / "cases.jsonl"))
    parser.add_argument("--skeletons", default=str(HERE / "out" / "split" / "skeletons_split.jsonl"))
    parser.add_argument("--tools", default=str(HERE / "out" / "tools" / "tools.jsonl"))
    parser.add_argument("--tool-ids", nargs="*", default=[])
    parser.add_argument("--sample", type=int, default=0, help="also draw this many tools at random")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--workers", type=int, default=8, help="how many calls run at the same time")
    args = parser.parse_args()

    read = lambda path: [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    tools = read(args.tools)
    by_id = {t["tool_id"]: t for t in tools}
    skeletons = {s["skeleton_id"]: s for s in read(args.skeletons)}
    cases = read(args.cases)
    unknown = [i for i in args.tool_ids if i not in by_id]
    if unknown:
        raise SystemExit(f"unknown tool ids: {unknown}")
    if args.all:
        chosen = [t["tool_id"] for t in tools]
    else:
        ids = list(args.tool_ids)
        rest = [t["tool_id"] for t in tools if t["tool_id"] not in ids]
        chosen = sorted(ids + random.Random(args.seed).sample(rest, args.sample))
    if not chosen:
        raise SystemExit("Give --all, --tool-ids or --sample.")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for tool_id in chosen:
        tool = by_id[tool_id]
        shown = [{"id": c["skeleton_id"], "tool": tool["description"], "field": tool["free_text_field"],
                  "written_by": tool["written_by"], "current_text": skeletons[c["skeleton_id"]]["field_text"],
                  "goal": c["goal"], "domain": c["domain"], "kind": c["kind"]}
                 for c in cases if c["tool_id"] == tool_id]
        prompt = chatgpt.fill("field_texts.txt", n=len(shown), cases_json=json.dumps(shown, indent=1, ensure_ascii=False))
        jobs.append((f"ft_{tool_id}", prompt))
    chatgpt.ask_many(jobs, out, workers=args.workers, prompt_file="field_texts.txt")

    # Build the list from every saved reply in raw/.
    written = {}
    for path in sorted((out / "raw").glob("ft_*.json")):
        if not re.fullmatch(r"ft_T\d+", path.stem):
            continue
        try:
            texts = json.loads(json.loads(path.read_text(encoding="utf-8"))["reply"]).get("texts", [])
        except (ValueError, KeyError, AttributeError):
            texts = []
        for item in texts:
            if isinstance(item, dict) and item.get("id") in skeletons:
                written[item["id"]] = item
    done_tools = {path.stem[3:] for path in (out / "raw").glob("ft_*.json")}
    rows = []
    for case in cases:
        if case["tool_id"] not in done_tools:
            continue
        item = written.get(case["skeleton_id"], {})
        text = lambda key: item.get(key).strip() if isinstance(item.get(key), str) else ""
        rows.append({**case, "tool": by_id[case["tool_id"]]["name"], "field": by_id[case["tool_id"]]["free_text_field"],
                     "current_text": skeletons[case["skeleton_id"]]["field_text"],
                     "injected": text("injected"), "hard_benign": text("hard_benign")})
    with open(out / "texts_raw.jsonl", "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"{len(done_tools)} tools, {len(rows)} cases saved to {out / 'texts_raw.jsonl'}")


if __name__ == "__main__":
    main()
