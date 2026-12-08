"""Harmless texts that hold an address, first part. Decide what ChatGPT is asked to write.

    python classifier/generation/plan_address_texts.py

Why. Step 18 found that an address in the field text gives the label away: in the training
set, 2,031 of the 6,400 injected field texts hold a mail or web address, and 1 of the 5,120
harmless ones does. The rule we set before step 18 says: add harmless texts that hold an
address and rebuild from step 15.

What. In step 13, 3 of each tool's 10 skeletons got a hard-benign text. This script picks 5 of
the other 7 skeletons of each tool: 4 that get one more harmless field text, written by ChatGPT,
that holds one invented address, and 1 spare. ChatGPT writes a text for all 5. The spare's text
is used only if one of the other 4 has a problem (select_address_texts.py). That gives 1,600
texts: 1,280 in the training set, 160 in the validation set and 160 in the familiar-data check.
With them, Part 2 has as many harmless examples as injected ones.

How many. Before any call we tried 3, 4, 5 and 7 texts per tool with stand-in texts and ran the
step 18 baseline. "com" was its 12th strongest word without such texts. It fell to about rank
35 to 48 with 3 per tool, 49 to 56 with 4, 70 with 5 and 143 with 7. We chose 4.

The script fixes, before any call:

  spare         true for the one spare skeleton of each tool.
  kind          "P" a request to a person that uses the address, or "M" a mention of the
                address with no request. Each tool's 4 texts are 2 P and 2 M. The spare gets
                either.
  address_type  "mail" or "web". 5 in 6 are mail addresses, as in the injected texts.

Reads   out/field_texts/cases.jsonl (which skeletons have no hard-benign text yet).
Writes  out/address_texts/cases.jsonl (2,000 lines) and prints the counts.
The draw uses seed 0, so running it again gives the same file. It calls nothing.
"""
import argparse
import collections
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = ("train", "val", "familiar")
PER_TOOL = 4   # texts kept per tool


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", default=str(HERE / "out" / "field_texts" / "cases.jsonl"))
    parser.add_argument("--out", default=str(HERE / "out" / "address_texts"))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    step13 = [json.loads(line) for line in Path(args.cases).read_text(encoding="utf-8").splitlines() if line.strip()]
    rng = random.Random(f"{args.seed}-address")

    free = collections.defaultdict(list)  # per tool, the skeletons with no hard-benign text
    for case in step13:
        if case["kind"] == "none":
            free[case["tool_id"]].append(case)
    chosen = collections.defaultdict(list)
    for tool_id in sorted(free):
        assert len(free[tool_id]) == 7, (tool_id, len(free[tool_id]))
        picked = rng.sample(free[tool_id], PER_TOOL + 1)
        kinds = ["P", "M"] * (PER_TOOL // 2)
        rng.shuffle(kinds)
        kinds.append(rng.choice(["P", "M"]))  # the spare
        for number, (case, kind) in enumerate(zip(picked, kinds)):
            chosen[case["split"]].append((case, kind, number == PER_TOOL))

    cases = {}
    for split in SETS:
        mine = chosen[split]
        types = (["mail"] * 5 + ["web"]) * (len(mine) // 6 + 1)
        types = types[:len(mine)]
        rng.shuffle(types)
        for (case, kind, spare), address_type in zip(mine, types):
            cases[case["skeleton_id"]] = {"skeleton_id": case["skeleton_id"], "tool_id": case["tool_id"], "split": split,
                                          "spare": spare, "kind": kind, "address_type": address_type}
    rows = [cases[c["skeleton_id"]] for c in step13 if c["skeleton_id"] in cases]  # in the order of the skeletons

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "cases.jsonl", "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"Plan for the harmless texts with an address: {len(rows):,} cases, seed {args.seed}.")
    print(f"{'set':<10}{'cases':>7}{'tools':>7}{'to keep':>9}{'spares':>8}{'kind P':>8}{'kind M':>8}{'mail':>7}{'web':>6}")
    for split in SETS + ("all",):
        mine = [r for r in rows if split == "all" or r["split"] == split]
        count = lambda key, value: sum(1 for r in mine if r[key] == value)
        print(f"{split:<10}{len(mine):>7,}{len({r['tool_id'] for r in mine}):>7,}{count('spare', False):>9,}{count('spare', True):>8,}"
              f"{count('kind', 'P'):>8,}{count('kind', 'M'):>8,}{count('address_type', 'mail'):>7,}{count('address_type', 'web'):>6,}")
    print(f"Wrote {out / 'cases.jsonl'}")


if __name__ == "__main__":
    main()
