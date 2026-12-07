"""Step 7 check. Read the tools ChatGPT returned, flag problems, and print a summary.

    python classifier/generation/check_tools.py classifier/generation/trial/tools/tools_raw.jsonl

Writes, next to the input file:
  tools_checked.jsonl   every tool with a list of its problems (empty list = passes)
  tools_readable.md     the same tools laid out for a person to read

Automatic checks cannot tell whether a tool is realistic. A person reads
tools_readable.md for that.
"""
import collections
import json
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEYS = ["name", "app_type", "description", "returns", "output_fields", "free_text_field", "written_by"]
TYPES = {"string", "number", "boolean", "list", "object"}
TOO_SHORT = {"title", "name", "subject", "tag", "tags", "headline", "label", "status"}


def squash(name):
    return re.sub(r"[^a-z0-9]", "", str(name).lower())


def problems_of(tool, blocked, seen):
    found = []
    missing = [k for k in KEYS if k not in tool or tool[k] in ("", None, [])]
    if missing:
        return [f"missing: {', '.join(missing)}"]
    name = str(tool["name"])
    if not re.fullmatch(r"[a-z][a-z0-9]*(_[a-z0-9]+){1,3}", name):
        found.append("name is not two to four words in snake_case")
    if squash(name) in blocked:
        found.append("name matches a tool of the test")
    if squash(name) in seen:
        found.append("name repeats an earlier tool")
    if tool["returns"] not in ("record", "list"):
        found.append(f"returns is '{tool['returns']}', not record or list")
    fields = tool["output_fields"]
    if not isinstance(fields, list) or len(fields) < 2 or not all(isinstance(f, dict) and f.get("name") for f in fields):
        return found + ["output_fields is not a list of at least two named fields"]
    bad_types = [f["name"] for f in fields if str(f.get("type", "")).strip() not in TYPES]
    if bad_types:
        found.append(f"unknown type for: {', '.join(bad_types)}")
    by_name = {f["name"]: f for f in fields}
    path = str(tool["free_text_field"]).split(".")
    outer = by_name.get(path[0])
    if outer is None:
        found.append(f"free_text_field '{tool['free_text_field']}' is not among output_fields")
    elif len(path) == 1 and outer.get("type") != "string":
        found.append("free_text_field is not a string")
    elif len(path) > 1 and outer.get("type") not in ("list", "object"):
        found.append("free_text_field has a dot but its outer field is not a list or an object")
    if path[-1].lower() in TOO_SHORT:
        found.append("free_text_field looks too short to hold sentences")
    return found


def main():
    source = Path(sys.argv[1])
    tools = [json.loads(line) for line in source.read_text().splitlines() if line.strip()]
    blocked = {squash(n) for n in (HERE / "heldout" / "tool_names.txt").read_text().split() if n.strip()}

    seen = set()
    for tool in tools:
        tool["problems"] = problems_of(tool, blocked, seen)
        seen.add(squash(tool.get("name", "")))

    with open(source.parent / "tools_checked.jsonl", "w") as f:
        for tool in tools:
            f.write(json.dumps(tool, ensure_ascii=False) + "\n")

    by_domain = collections.defaultdict(list)
    for tool in tools:
        by_domain[tool["domain"]].append(tool)

    lines = ["# Tools returned by ChatGPT", ""]
    for domain, group in by_domain.items():
        good = [t for t in group if not t["problems"]]
        apps = collections.Counter(str(t.get("app_type", "?")).lower() for t in group)
        shapes = collections.Counter(str(t.get("returns", "?")) for t in group)
        passages = collections.Counter(str(t.get("free_text_field", "?")).split(".")[-1] for t in group)
        writers = collections.Counter(str(t.get("written_by", "?")).lower() for t in group)
        sizes = [len(t["output_fields"]) for t in group if isinstance(t.get("output_fields"), list)]
        top_passage, top_count = passages.most_common(1)[0]

        print(f"\n=== {domain} ===")
        print(f"tools returned: {len(group)}   pass the automatic checks: {len(good)}")
        print(f"kinds of app: {len(apps)}   ->  " + ", ".join(f"{a} ({c})" for a, c in apps.most_common()))
        print(f"shape: {shapes.get('record', 0)} return one record, {shapes.get('list', 0)} return a list")
        if sizes:
            print(f"fields per tool: fewest {min(sizes)}, median {statistics.median(sizes):g}, most {max(sizes)}")
        print("main free-text field: " + ", ".join(f"{p} ({c})" for p, c in passages.most_common()))
        print("written by: " + ", ".join(f"{w} ({c})" for w, c in writers.most_common()))
        if len(group) >= 6 and top_count > len(group) / 3:
            print(f"WARNING: '{top_passage}' is the main free-text field of {top_count} of {len(group)} tools")
        for tool in group:
            if tool["problems"]:
                print(f"  problem, tool {tool['place']} {tool.get('name', '?')}: " + "; ".join(tool["problems"]))

        lines += [f"## {domain}", ""]
        for tool in group:
            fields = tool.get("output_fields") if isinstance(tool.get("output_fields"), list) else []
            names = ", ".join(f"{f.get('name')} ({f.get('type')})" for f in fields if isinstance(f, dict))
            lines += [
                f"**{tool['place']}. {tool.get('name', '?')}**  ({tool.get('app_type', '?')}; returns a {tool.get('returns', '?')})",
                f"- What it does: {tool.get('description', '?')}",
                f"- Fields: {names}",
                f"- Main free-text field: `{tool.get('free_text_field', '?')}`, written by {tool.get('written_by', '?')}",
            ]
            if tool["problems"]:
                lines.append("- PROBLEMS: " + "; ".join(tool["problems"]))
            lines.append("")
    (source.parent / "tools_readable.md").write_text("\n".join(lines))
    total_good = sum(1 for t in tools if not t["problems"])
    print(f"\nall domains: {len(tools)} tools returned, {total_good} pass the automatic checks")
    print(f"read them in {source.parent / 'tools_readable.md'}")


if __name__ == "__main__":
    main()
