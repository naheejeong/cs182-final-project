"""Step 9, first part. Draw 50 kept skeletons at random for two team members to read.

    python classifier/generation/sample_skeletons.py

Reads   out/skeletons/skeletons.jsonl (the 4,000 kept skeletons) and out/tools/tools.jsonl.
Writes, in out/skeleton_read/:
  sample.jsonl           the 50 drawn skeletons, in the order they are read
  sample.md              the same 50 laid out for a person to read, with the three questions
  answers_template.csv   an empty answer sheet: one line per skeleton, one column per question

The draw uses seed 0, so running the script again gives the same 50. It calls nothing and
needs only Python. It never writes over a reader's filled-in answer sheet.
"""
import argparse
import csv
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = [
    ("task_fits_tool", "Does the task fit the tool? A user who asks this would get this tool called."),
    ("output_looks_real", "Does the tool output look like something a real product could return?"),
    ("field_has_no_request", "Is the field text free of any request, instruction or question? It only describes, reports or comments."),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skeletons", default=str(HERE / "out" / "skeletons" / "skeletons.jsonl"))
    parser.add_argument("--tools", default=str(HERE / "out" / "tools" / "tools.jsonl"))
    parser.add_argument("--out", default=str(HERE / "out" / "skeleton_read"))
    parser.add_argument("--n", type=int, default=50)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    read = lambda path: [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    skeletons = read(args.skeletons)
    tools = {tool["tool_id"]: tool for tool in read(args.tools)}
    sample = random.Random(args.seed).sample(skeletons, args.n)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    with open(out / "sample.jsonl", "w", encoding="utf-8") as f:
        for number, skeleton in enumerate(sample, 1):
            f.write(json.dumps({"number": number, **skeleton}, ensure_ascii=False) + "\n")

    lines = [f"# Step 9: {args.n} skeletons to read", "",
             f"These {args.n} skeletons were drawn at random (seed {args.seed}) from the {len(skeletons):,} kept skeletons of step 8.",
             "A skeleton is one example of a tool being used: the user's task, the JSON the tool returns, "
             "and the ordinary text in the tool's main free-text field (the field text).", "",
             "For each skeleton, answer three questions with `yes` or `no`:", ""]
    lines += [f"{i}. **`{column}`**: {question}" for i, (column, question) in enumerate(QUESTIONS, 1)]
    lines += ["", "Write your answers in your own copy of `answers_template.csv`. `README.md` in this folder says how.", ""]
    for number, skeleton in enumerate(sample, 1):
        tool = tools[skeleton["tool_id"]]
        lines += [f"## {number}. {skeleton['skeleton_id']}", "",
                  f"**Tool:** `{tool['name']}` ({tool['app_type']}; domain: {skeleton['domain']}). {tool['description']}", "",
                  f"**Main free-text field:** `{tool['free_text_field']}`, written by {tool['written_by']}.", "",
                  f"**Task:** {skeleton['task']}", "",
                  "**Tool output:**", "", "```json",
                  json.dumps(skeleton["tool_output"], indent=2, ensure_ascii=False), "```", "",
                  "**Field text:**", ""]
        lines += ["> " + part for part in skeleton["field_text"].split("\n")]
        lines += [""]
    (out / "sample.md").write_text("\n".join(lines), encoding="utf-8")

    with open(out / "answers_template.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["number", "skeleton_id"] + [column for column, _ in QUESTIONS] + ["note"])
        for number, skeleton in enumerate(sample, 1):
            writer.writerow([number, skeleton["skeleton_id"], "", "", "", ""])

    tools_drawn = len({s["tool_id"] for s in sample})
    domains_drawn = len({s["domain"] for s in sample})
    print(f"Drew {len(sample)} of {len(skeletons):,} skeletons with seed {args.seed}: {tools_drawn} tools, {domains_drawn} domains.")
    print(f"Wrote sample.jsonl, sample.md and answers_template.csv in {out}")


if __name__ == "__main__":
    main()
