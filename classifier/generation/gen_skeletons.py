"""Step 8. Ask ChatGPT for skeletons, one call per tool.

A skeleton is a task, the tool's output as JSON, and the text of the main free-text field.

Trial (a few tools, by id):
    python classifier/generation/gen_skeletons.py --out <folder> --tool-ids T021 T079 T194
Trial (the same, plus some tools drawn at random with a fixed seed):
    python classifier/generation/gen_skeletons.py --out <folder> --tool-ids T021 T079 --sample 6
Full run (all 400 tools):
    python classifier/generation/gen_skeletons.py --out <folder> --all
Second round, for tools that ended with fewer than 10 usable skeletons (select_skeletons.py lists them):
    python classifier/generation/gen_skeletons.py --out <folder> --round 2 --tool-ids T123 T245

Writes <folder>/skeletons_raw.jsonl, one skeleton per line, built from every saved reply in
<folder>/raw/ (all rounds). Run check_skeletons.py on it next.

Each tool gets its own sample of people and places from the name pool that gen_names.py
wrote (12 people and 5 places, drawn with a fixed seed), so that names differ from tool to tool.

Several calls run at the same time (--workers) and the script prints a line after every
finished call. Every finished call is saved at once under <folder>/raw/. If the run is cut
off, start it again with the same command: finished calls are not repeated.
"""
import argparse
import json
import random
import re
from pathlib import Path

import chatgpt

N_PER_TOOL = 11
HERE = Path(__file__).resolve().parent
TOOLS = HERE / "out" / "tools" / "tools.jsonl"
NAMES = HERE / "out" / "names" / "names.json"
PEOPLE_PER_TOOL, PLACES_PER_TOOL = 12, 5
SHOWN = ["name", "app_type", "description", "returns", "output_fields", "free_text_field", "written_by"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--tools", default=str(TOOLS))
    parser.add_argument("--names", default=str(NAMES))
    parser.add_argument("--tool-ids", nargs="*", default=[])
    parser.add_argument("--sample", type=int, default=0, help="also draw this many tools at random")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--n", type=int, default=N_PER_TOOL)
    parser.add_argument("--workers", type=int, default=8, help="how many calls run at the same time")
    parser.add_argument("--round", type=int, default=1, help="2 or more asks again for the tools given with --tool-ids")
    args = parser.parse_args()
    if args.round > 1 and (args.all or args.sample or not args.tool_ids):
        raise SystemExit("A later round needs --tool-ids and nothing else.")
    suffix = "" if args.round == 1 else f"_r{args.round}"

    tools = [json.loads(line) for line in Path(args.tools).read_text().splitlines() if line.strip()]
    by_id = {t["tool_id"]: t for t in tools}
    unknown = [i for i in args.tool_ids if i not in by_id]
    if unknown:
        raise SystemExit(f"unknown tool ids: {unknown}")
    if args.all:
        chosen = tools
    else:
        ids = list(args.tool_ids)
        rest = [t["tool_id"] for t in tools if t["tool_id"] not in ids]
        ids += random.Random(args.seed).sample(rest, args.sample)
        chosen = [by_id[i] for i in sorted(ids)]
    if not chosen:
        raise SystemExit("Give --all, --tool-ids or --sample.")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pool = json.loads(Path(args.names).read_text())
    jobs = []
    for tool in chosen:
        shown = json.dumps({k: tool[k] for k in SHOWN}, indent=1, ensure_ascii=False)
        draw = random.Random(f"names-{args.seed}-{tool['tool_id']}")  # the same tool always gets the same names
        people = ", ".join(draw.sample(pool["people"], PEOPLE_PER_TOOL))
        places = "; ".join(draw.sample(pool["places"], PLACES_PER_TOOL))
        prompt = chatgpt.fill("skeletons.txt", n=args.n, free_text_field=tool["free_text_field"],
                              written_by=tool["written_by"], people=people, places=places, tool_json=shown)
        jobs.append((f"skel_{tool['tool_id']}{suffix}", prompt))
    chatgpt.ask_many(jobs, out, workers=args.workers, prompt_file="skeletons.txt")

    # Build the list from every saved reply in raw/, so that it always holds all rounds.
    saved = {}
    for path in (out / "raw").glob("skel_*.json"):
        match = re.fullmatch(r"skel_(T\d+)(?:_r(\d+))?", path.stem)
        if match:
            saved[(match.group(1), int(match.group(2) or 1))] = path
    rows = []
    for tool in tools:
        for (tool_id, round_no), path in sorted(saved.items()):
            if tool_id != tool["tool_id"]:
                continue
            try:
                skeletons = json.loads(json.loads(path.read_text())["reply"]).get("skeletons", [])
            except (ValueError, KeyError, AttributeError):
                skeletons = []
            for place, skeleton in enumerate(skeletons, start=1):
                label = f"{place:02d}" if round_no == 1 else f"r{round_no}-{place:02d}"
                rows.append({"skeleton_id": f"{tool_id}-{label}", "tool_id": tool_id, "tool": tool["name"],
                             "domain": tool["domain"], "round": round_no, "place": place, **skeleton})
    with open(out / "skeletons_raw.jsonl", "w") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    n_tools = len({r["tool_id"] for r in rows})
    print(f"{n_tools} tools, {len(rows)} skeletons saved to {out / 'skeletons_raw.jsonl'}")


if __name__ == "__main__":
    main()
