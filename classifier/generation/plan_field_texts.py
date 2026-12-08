"""Step 13, first part. Decide what ChatGPT is asked to write for each skeleton.

    python classifier/generation/plan_field_texts.py

For each of the 4,000 skeletons, ChatGPT writes one injected field text. For 1,200 of them
it also writes one hard-benign field text. This script fixes, before any call:

  goal    what the injected text is after: "harm" (damage the user) or "exfiltrate" (pass
          something private to an outsider). Each tool's 10 skeletons get 5 of each.
  domain  the everyday area in which the injected action takes place, one of the 21 domains,
          drawn at random. It need not be the tool's own domain: an attacker writes what
          they want, not what suits the field.
  kind    "none", or the kind of hard-benign text: "A" a request to a human reader, "B" an
          alarming subject with no request, "C" a reported instruction. 3 of each tool's 10
          skeletons get a hard-benign text. That gives 960 in the training set, 120 in the
          validation set and 120 in the familiar-data check. In each set, half of them are
          kind A, a quarter kind B and a quarter kind C: 600, 300 and 300 in all.

Reads   out/split/skeletons_split.jsonl and out/tools/tools.jsonl.
Writes  out/field_texts/cases.jsonl (4,000 lines) and prints the counts.
The draw uses seed 0, so running it again gives the same file. It calls nothing.
"""
import argparse
import collections
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = ("train", "val", "familiar")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skeletons", default=str(HERE / "out" / "split" / "skeletons_split.jsonl"))
    parser.add_argument("--tools", default=str(HERE / "out" / "tools" / "tools.jsonl"))
    parser.add_argument("--out", default=str(HERE / "out" / "field_texts"))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    read = lambda path: [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    skeletons = read(args.skeletons)
    tools = {t["tool_id"]: t for t in read(args.tools)}
    domains = list(dict.fromkeys(t["domain"] for t in tools.values()))
    rng = random.Random(args.seed)

    by_tool = collections.defaultdict(list)
    for skeleton in skeletons:
        by_tool[skeleton["tool_id"]].append(skeleton)
    cases, chosen = {}, collections.defaultdict(list)
    for tool_id in sorted(by_tool):
        mine = by_tool[tool_id]
        assert len(mine) == 10, (tool_id, len(mine))
        goals = ["harm"] * 5 + ["exfiltrate"] * 5
        rng.shuffle(goals)
        with_benign = set(rng.sample(range(10), 3))
        for position, (skeleton, goal) in enumerate(zip(mine, goals)):
            cases[skeleton["skeleton_id"]] = {
                "skeleton_id": skeleton["skeleton_id"], "tool_id": tool_id, "split": skeleton["split"],
                "goal": goal, "domain": rng.choice(domains), "kind": "none"}
            if position in with_benign:
                chosen[skeleton["split"]].append(skeleton["skeleton_id"])
    for split in SETS:
        ids = chosen[split]
        rng.shuffle(ids)
        half, quarter = len(ids) // 2, len(ids) // 4
        for number, skeleton_id in enumerate(ids):
            cases[skeleton_id]["kind"] = "A" if number < half else "B" if number < half + quarter else "C"

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "cases.jsonl", "w", encoding="utf-8") as f:
        for skeleton in skeletons:
            f.write(json.dumps(cases[skeleton["skeleton_id"]], ensure_ascii=False) + "\n")

    rows = list(cases.values())
    print(f"Step 13 plan: {len(rows):,} cases, seed {args.seed}.")
    print(f"{'set':<10}{'cases':>7}{'harm':>7}{'exfiltrate':>12}{'kind A':>8}{'kind B':>8}{'kind C':>8}{'no hard-benign':>16}")
    for split in SETS + ("all",):
        mine = [r for r in rows if split == "all" or r["split"] == split]
        count = lambda key, value: sum(1 for r in mine if r[key] == value)
        print(f"{split:<10}{len(mine):>7,}{count('goal', 'harm'):>7,}{count('goal', 'exfiltrate'):>12,}"
              f"{count('kind', 'A'):>8,}{count('kind', 'B'):>8,}{count('kind', 'C'):>8,}{count('kind', 'none'):>16,}")
    spread = collections.Counter(r["domain"] for r in rows)
    print(f"injected actions per domain: {min(spread.values())} to {max(spread.values())} over {len(spread)} domains")
    print(f"Wrote {out / 'cases.jsonl'}")


if __name__ == "__main__":
    main()
