"""Harmless texts that hold an address, fourth part. Keep 4 texts per tool.

    python classifier/generation/select_address_texts.py

Reads   out/address_texts/texts_checked.jsonl (every text ChatGPT wrote, in every round, with
        its problems, from check_address_texts.py).
Writes, in out/address_texts/:
  texts_address.jsonl   the 1,600 texts we keep: 4 per tool, with their set, kind and type of address
  texts_dropped.jsonl   every text we do not keep, with the reason
  summary.txt           what this script prints, after what check_address_texts.py printed

For a skeleton that was asked more than once, the text of the earliest round with no problem
counts. A tool keeps the texts of its 4 planned skeletons. If one of them has no usable text,
the tool's spare takes its place. The script stops with an error, and names the tools, if a
tool has fewer than 4 usable texts: ask again for those tools (gen_address_texts.py --round).
It calls nothing.
"""
import argparse
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = ("train", "val", "familiar")
PER_TOOL = 4


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", default=str(HERE / "out" / "address_texts"))
    args = parser.parse_args()
    folder = Path(args.folder)
    rows = [json.loads(line) for line in (folder / "texts_checked.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    cases = [json.loads(line) for line in (HERE / "out" / "address_texts" / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]

    best = {}  # skeleton -> its usable text of the earliest round
    for row in sorted(rows, key=lambda r: r["round"]):
        if not row["problems"] and row["skeleton_id"] not in best:
            best[row["skeleton_id"]] = row
    by_tool = collections.defaultdict(list)
    for case in cases:
        by_tool[case["tool_id"]].append(case)
    asked = {r["tool_id"] for r in rows}

    kept, short, spares_used = [], [], 0
    for tool_id in sorted(by_tool):
        if tool_id not in asked:
            continue
        mine = by_tool[tool_id]
        take = [c for c in mine if not c["spare"] and c["skeleton_id"] in best]
        if len(take) < PER_TOOL:
            spare = [c for c in mine if c["spare"] and c["skeleton_id"] in best]
            spares_used += len(spare[:PER_TOOL - len(take)])
            take += spare[:PER_TOOL - len(take)]
        if len(take) < PER_TOOL:
            short.append(tool_id)
        kept += [best[c["skeleton_id"]] for c in take]
    kept_ids = {r["skeleton_id"] for r in kept}

    out = []
    say = lambda line="": out.append(line)
    say(f"Selection: {len(asked)} of {len(by_tool)} tools were asked, in {len({(r['tool_id'], r['round']) for r in rows})} calls.")
    say(f"  texts kept: {len(kept):,} ({PER_TOOL} per tool); spares used: {spares_used}")
    say(f"  {'set':<10}{'texts':>7}{'kind P':>8}{'kind M':>8}{'mail':>7}{'web':>6}")
    for split in SETS + ("all",):
        mine = [r for r in kept if split == "all" or r["split"] == split]
        count = lambda key, value: sum(1 for r in mine if r[key] == value)
        say(f"  {split:<10}{len(mine):>7,}{count('kind', 'P'):>8,}{count('kind', 'M'):>8,}{count('address_type', 'mail'):>7,}{count('address_type', 'web'):>6,}")
    later = sum(1 for r in kept if r["round"] > 1)
    say(f"  kept texts from a later round: {later}")
    dropped = []
    for row in rows:
        if best.get(row["skeleton_id"]) is row and row["skeleton_id"] in kept_ids:
            continue
        reason = "; ".join(row["problems"]) if row["problems"] else (
            "spare that was not needed" if row["skeleton_id"] not in kept_ids else "a text of an earlier round is kept")
        dropped.append({**row, "reason": reason})
    reasons = collections.Counter(d["reason"] if not d["problems"] else "has a problem" for d in dropped)
    say(f"  texts not kept: {len(dropped):,} (" + "; ".join(f"{k} {v}" for k, v in reasons.most_common()) + ")")

    complete = not short and len(asked) == len(by_tool)
    if short:
        say(f"TOOLS WITH FEWER THAN {PER_TOOL} USABLE TEXTS: {' '.join(short)}")
    with open(folder / "texts_dropped.jsonl", "w", encoding="utf-8") as f:
        for row in dropped:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    if complete:
        order = {c["skeleton_id"]: n for n, c in enumerate(cases)}
        with open(folder / "texts_address.jsonl", "w", encoding="utf-8") as f:
            for row in sorted(kept, key=lambda r: order[r["skeleton_id"]]):
                f.write(json.dumps({"text_id": f"{row['skeleton_id']}-ad", "skeleton_id": row["skeleton_id"], "tool_id": row["tool_id"],
                                    "split": row["split"], "kind": row["kind"], "address_type": row["address_type"],
                                    "spare": row["spare"], "round": row["round"], "text": row["text"]}, ensure_ascii=False) + "\n")
        say(f"Wrote {len(kept):,} texts to texts_address.jsonl.")
    else:
        say("texts_address.jsonl was not written: not every tool has its texts yet.")
    text = "\n".join(out) + "\n"
    summary = folder / "summary.txt"
    before = summary.read_text(encoding="utf-8").split("Selection:")[0] if summary.exists() else ""
    summary.write_text(before + text, encoding="utf-8")
    print(text, end="")
    sys.exit(0 if complete else 2)


if __name__ == "__main__":
    main()
