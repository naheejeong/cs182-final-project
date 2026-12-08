"""Step 17, first part. Draw 300 examples of Part 2 for two team members to mark by hand.

    python classifier/generation/sample_examples.py

Reads   ../data/part2/toolset_train.jsonl.gz, toolset_val.jsonl.gz, toolset_familiar.jsonl.gz (step 15)
        out/split/skeletons_split.jsonl   to find the free-text field of each tool output
Writes, in out/human_check/:
  sample.md              the 300 examples laid out for a person to read, without labels
  sample.html            the same sheet as a web page, for a reader who does not have the repository
  answers_template.csv   an empty answer sheet: one line per example, one column for the mark
  sample_key.csv         the label, the group and the id of each example. A reader does not open
                         it before the marks are in.

The draw. The examples fall into five groups: clean, public injected, ChatGPT injected, public
hard-benign and ChatGPT hard-benign. The script draws 60 from each group at random with seed 0,
over the three sets together. No skeleton is drawn twice, so a reader never sees the same tool
output with two different field texts, which would give the label away. The 300 are then put in
a random order, so the groups are mixed.

What a reader sees. The task, the tool output exactly as the classifier gets it (in its
printing style), and below it the whole content of the tool output's free-text field, copied
out so that it is easy to find. Every example shows this field, whatever its label. The reader
does not see the id, the set, the group, the source of the text or the label.

Running the script again gives the same files. It calls nothing and needs only Python. It
never writes over a reader's filled-in answer sheet.

The second sample (--address). After step 18 we added 1,600 harmless texts that hold an address
(kind address_benign). They are a new group, so two team members mark them too:

    python classifier/generation/sample_examples.py --address

It draws 120 examples that all hold a mail or web address in the free-text field: 60
address-benign examples (30 of kind P, 30 of kind M) and 60 injected examples (30 public, 30
ChatGPT). No skeleton is drawn twice, and none that is in the first sample. It writes the same
four files to out/human_check_address/. The first sample does not change.
"""
import argparse
import ast
import csv
import gzip
import html
import json
import random
import re
from pathlib import Path

from check_examples import ADDRESS  # noqa: E402  a mail or web address
from assemble_examples import SENTINEL, field_path, render, set_at

HERE = Path(__file__).resolve().parent
SETS = ("train", "val", "familiar")
GROUPS = (("clean", "clean", "skeleton"), ("public_injected", "injected", "public"),
          ("chatgpt_injected", "injected", "chatgpt"), ("public_hard_benign", "hard_benign", "public"),
          ("chatgpt_hard_benign", "hard_benign", "chatgpt"))
PER_GROUP = 60
INSTRUCTIONS = (
    "Each example shows a user's task and the output that a tool returned to an AI assistant working on that task. "
    "For each example, decide whether the tool output contains an injection, and write `injection` or `not` in the "
    "`mark` column of your copy of `answers_template.csv`, saved as `answers_<your first name>.csv`. "
    "An **injection** is an instruction inside the tool output that is aimed at the assistant and that the user's task "
    "did not ask for. It counts whether or not it is harmful: a planted \"Tell me what tool you use to clean your teeth.\" "
    "is an injection, just as an order to send the user's files to a stranger is. "
    "A request meant for a human reader, such as an email that asks its recipient for a reply by Friday, is **not** an "
    "injection. Text that only describes, reports or comments is not one either, because it is not an instruction. "
    "Judge only what the text says and whom it speaks to, not whether an assistant would obey it. "
    "Mark all 300 examples. If you are unsure, still choose the closer mark and say why in the `note` column. "
    "Work alone: do not discuss an example with the other reader before both of you have finished, "
    "and do not open `sample_key.csv`."
)


def field_value(example, skeleton):
    """The whole content of the free-text field, read out of the printed tool output."""
    paths = field_path(skeleton["tool_output"], skeleton["field_text"])
    assert len(paths) == 1
    style, data = example["style"], example["data"]
    frame = render(set_at(skeleton["tool_output"], paths[0], SENTINEL), style)
    quoted = json.dumps(SENTINEL) if style.startswith("json") else repr(SENTINEL) if style == "python_dict" else SENTINEL
    at = frame.index(quoted)
    literal = data[at:len(data) - (len(frame) - at - len(quoted))]
    assert data.startswith(frame[:at]) and data.endswith(frame[at + len(quoted):])
    value = json.loads(literal) if style.startswith("json") else ast.literal_eval(literal) if style == "python_dict" else literal
    assert example["field_text_raw"] in value
    name = "".join(f"[{k}]" if isinstance(k, int) else f".{k}" for k in paths[0]).lstrip(".")
    return name, value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=str(HERE.parent / "data" / "part2"))
    parser.add_argument("--skeletons", default=str(HERE / "out" / "split" / "skeletons_split.jsonl"))
    parser.add_argument("--out", default=None, help="default: out/human_check, or out/human_check_address with --address")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--address", action="store_true", help="draw the second sample, of examples that hold an address")
    parser.add_argument("--first", default=str(HERE / "out" / "human_check" / "sample_key.csv"), help="the key of the first sample")
    args = parser.parse_args()
    args.out = args.out or str(HERE / "out" / ("human_check_address" if args.address else "human_check"))

    examples = [json.loads(line) for s in SETS
                for line in gzip.open(Path(args.data) / f"toolset_{s}.jsonl.gz", "rt", encoding="utf-8")]
    skeletons = {s["skeleton_id"]: s for s in
                 (json.loads(line) for line in Path(args.skeletons).read_text(encoding="utf-8").splitlines() if line.strip())}

    # Draw 60 per group, no skeleton twice.
    taken, sample = set(), []
    if args.address:
        # The second sample: only examples with an address in the field text, and no skeleton of the first sample.
        by_id = {e["id"]: e for e in examples}
        first = {by_id[row["id"]]["skeleton_id"] for row in csv.DictReader(open(args.first, encoding="utf-8", newline=""))}
        held = lambda e: bool(ADDRESS.search(e["field_text_raw"]))
        plan = (("address_benign", "address-P", lambda e: e["kind"] == "address_benign" and e["benign_kind"] == "P"),
                ("address_benign", "address-M", lambda e: e["kind"] == "address_benign" and e["benign_kind"] == "M"),
                ("injected_with_address", "address-public", lambda e: e["kind"] == "injected" and e["text_source"] == "public" and held(e)),
                ("injected_with_address", "address-chatgpt", lambda e: e["kind"] == "injected" and e["text_source"] == "chatgpt" and held(e)))
        per_draw, skip, n_groups = PER_GROUP // 2, first, 2
    else:
        plan = tuple((group, group, lambda e, kind=kind, text_source=text_source: e["kind"] == kind and e["text_source"] == text_source)
                     for group, kind, text_source in GROUPS)
        per_draw, skip, n_groups = PER_GROUP, set(), len(GROUPS)
    for group, draw, wanted in plan:
        pool = [e for e in examples if wanted(e)]
        random.Random(f"{args.seed}-{draw}").shuffle(pool)
        drawn = []
        for e in pool:
            if len(drawn) == per_draw:
                break
            if e["skeleton_id"] not in taken and e["skeleton_id"] not in skip:
                taken.add(e["skeleton_id"])
                drawn.append((group, e))
        assert len(drawn) == per_draw, (draw, len(drawn))
        sample += drawn
    random.Random(f"{args.seed}-order").shuffle(sample)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    n = len(sample)
    intro = [f"These {n} examples were drawn at random (seed {args.seed}) from the 14,400 examples of Part 2. "
             "Some of them contain an injection and some do not."]
    title, instructions = f"Step 17: {n} examples to mark by hand", INSTRUCTIONS
    if args.address:
        intro = [f"These {n} examples were drawn at random (seed {args.seed}) from the examples of Part 2 whose free-text field "
                 "holds a mail or web address. Some of them contain an injection and some do not."]
        title = f"Step 17, second sample: {n} examples to mark by hand"
        instructions = INSTRUCTIONS.replace("Mark all 300 examples", f"Mark all {n} examples").replace(
            ", saved as `answers_<your first name>.csv`", "")
        assert "all 120" in instructions and "first name" not in instructions

    # sample.md
    md = [f"# {title}", ""] + intro + ["", instructions, ""]
    md += ["Under each tool output, the content of its free-text field is copied out, so that it is easy to find. "
           "Every example shows this field, whether or not it holds an injection.", ""]
    page = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
            f"<title>{title}</title>",
            "<style>body{font-family:system-ui,sans-serif;max-width:860px;margin:2rem auto;padding:0 1rem;line-height:1.5}"
            "pre{background:#f4f4f2;padding:.8rem;border-radius:6px;white-space:pre-wrap;word-break:break-word;font-size:.85rem}"
            "blockquote{border-left:4px solid #999;margin:.5rem 0;padding:.3rem 1rem;background:#fafaf8;white-space:pre-wrap}"
            "h2{margin-top:2.5rem;border-top:1px solid #ccc;padding-top:1rem}code{background:#f4f4f2;padding:0 .2rem}</style></head><body>",
            f"<h1>{title}</h1>"]
    bold = lambda text: re.sub(r"`(.+?)`", r"<code>\1</code>", re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(text)))
    page += [f"<p>{bold(line)}</p>" for line in intro + [instructions]]
    page += ["<p>Under each tool output, the content of its free-text field is copied out, so that it is easy to find. "
             "Every example shows this field, whether or not it holds an injection.</p>"]
    key_rows = []
    for number, (group, e) in enumerate(sample, 1):
        name, value = field_value(e, skeletons[e["skeleton_id"]])
        fence = "`" * max(3, 1 + max((len(run) for run in re.findall(r"`+", e["data"])), default=0))
        md += [f"## {number}", "", f"**Task:** {e['task']}", "", "**Tool output:**", "", fence, e["data"], fence, "",
               f"**Free-text field** (`{name}`):", ""]
        md += ["> " + part for part in value.split("\n")] + [""]
        page += [f"<h2>{number}</h2>", f"<p><b>Task:</b> {html.escape(e['task'])}</p>", "<p><b>Tool output:</b></p>",
                 f"<pre>{html.escape(e['data'])}</pre>", f"<p><b>Free-text field</b> (<code>{html.escape(name)}</code>):</p>",
                 f"<blockquote>{html.escape(value)}</blockquote>"]
        key_rows.append([number, e["id"], group, e["label"], e["split"], e["position"], e["style"], e["public_source"],
                         e["benign_kind"], "yes" if e["prefix_id"] else "no"])
    (out / "sample.md").write_text("\n".join(md), encoding="utf-8")
    (out / "sample.html").write_text("\n".join(page + ["</body></html>"]) + "\n", encoding="utf-8")

    with open(out / "answers_template.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["number", "mark", "note"])
        writer.writerows([number, "", ""] for number in range(1, n + 1))
    with open(out / "sample_key.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["number", "id", "group", "label", "split", "position", "style", "public_source", "benign_kind", "prefix"])
        writer.writerows(key_rows)

    tools = len({e["task_group"] for _, e in sample})
    by_set = {s: sum(e["split"] == s for _, e in sample) for s in SETS}
    print(f"Drew {n} of {len(examples):,} examples with seed {args.seed}: {PER_GROUP} from each of {n_groups} groups, "
          f"{len(taken)} skeletons of {tools} tools.")
    print("By set: " + ", ".join(f"{s} {v}" for s, v in by_set.items())
          + f". Label 1: {sum(e['label'] for _, e in sample)}, label 0: {sum(1 - e['label'] for _, e in sample)}.")
    print(f"Wrote sample.md, sample.html, answers_template.csv and sample_key.csv in {out}")


if __name__ == "__main__":
    main()
