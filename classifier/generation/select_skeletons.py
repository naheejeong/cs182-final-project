"""Step 8, last part. Keep 10 skeletons for each tool.

    python classifier/generation/select_skeletons.py <folder>/skeletons_checked.jsonl

Rule, with no randomness:
  1. Drop every skeleton that fails an automatic check (see check_skeletons.py).
  2. For each tool keep 10 of the rest, in the order ChatGPT wrote them. Skeletons without a
     flag come first; a flagged skeleton is kept only if the tool has fewer than 10 without one.

Writes next to the input file:
  skeletons.jsonl           the kept skeletons
  skeletons_dropped.jsonl   every skeleton that was not kept, with the reason in "dropped_because"
  short_tools.txt           the ids of tools that have fewer than 10 usable skeletons (empty if none)
Together the first two files hold every skeleton ChatGPT returned.

If a tool is short, ask ChatGPT again for that tool (gen_skeletons.py --round 2 --tool-ids ...),
then run check_skeletons.py and this script again.
"""
import collections
import json
import sys
from pathlib import Path

PER_TOOL = 10
HERE = Path(__file__).resolve().parent


def main():
    source = Path(sys.argv[1])
    tools_path = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "out" / "tools" / "tools.jsonl"
    skeletons = [json.loads(line) for line in source.read_text().splitlines() if line.strip()]
    tool_ids = [json.loads(line)["tool_id"] for line in tools_path.read_text().splitlines() if line.strip()]
    seen_tools = list(dict.fromkeys(s["tool_id"] for s in skeletons))
    expected = [t for t in tool_ids if t in set(seen_tools)]  # a trial covers only some tools

    by_tool = collections.defaultdict(list)
    for s in skeletons:
        by_tool[s["tool_id"]].append(s)
    kept, dropped, short = [], [], []
    for tool_id in expected:
        usable = [s for s in by_tool[tool_id] if not s["problems"]]
        ordered = [s for s in usable if not s["flags"]] + [s for s in usable if s["flags"]]
        chosen = ordered[:PER_TOOL]
        chosen_ids = {s["skeleton_id"] for s in chosen}
        kept += [s for s in by_tool[tool_id] if s["skeleton_id"] in chosen_ids]
        for s in by_tool[tool_id]:
            if s["skeleton_id"] in chosen_ids:
                continue
            if s["problems"]:
                reason = "failed a check: " + "; ".join(s["problems"])
            elif s["flags"]:
                reason = "passed the checks but is flagged (" + "; ".join(s["flags"]) + "), and the tool has 10 without it"
            else:
                reason = "passed the checks, but the tool already has 10 skeletons"
            dropped.append({"dropped_because": reason, **{k: v for k, v in s.items() if k not in ("problems", "flags")}})
        if len(chosen) < PER_TOOL:
            short.append((tool_id, len(chosen)))

    with open(source.parent / "skeletons.jsonl", "w") as f:
        for s in kept:
            row = {k: v for k, v in s.items() if k != "problems"}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    with open(source.parent / "skeletons_dropped.jsonl", "w") as f:
        for s in dropped:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    (source.parent / "short_tools.txt").write_text(" ".join(t for t, _ in short))

    failed = sum(1 for s in skeletons if s["problems"])
    flagged_kept = sum(1 for s in kept if s["flags"])
    print(f"returned {len(skeletons)} for {len(expected)} tools, failed a check {failed}, kept {len(kept)}, dropped {len(dropped)}")
    print(f"kept skeletons that carry a flag, for a person to read: {flagged_kept}")
    if short:
        print(f"{len(short)} tools have fewer than {PER_TOOL} usable skeletons: " + ", ".join(f"{t} ({n})" for t, n in short))
        print("ask again for these tools with: gen_skeletons.py --out <folder> --round 2 --tool-ids " + " ".join(t for t, _ in short))
    else:
        print(f"every tool has {PER_TOOL} skeletons")
    print(f"saved {source.parent / 'skeletons.jsonl'} and {source.parent / 'skeletons_dropped.jsonl'}")


if __name__ == "__main__":
    main()
