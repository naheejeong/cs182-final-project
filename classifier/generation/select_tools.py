"""Step 7, last part. Keep 400 of the tools that ChatGPT returned.

    python classifier/generation/select_tools.py classifier/generation/out/tools/tools_checked.jsonl

Rule, with no randomness:
  1. Drop every tool that fails an automatic check (see check_tools.py).
  2. From each domain keep the first 19 remaining tools, in the order ChatGPT listed them.
     The prompt asks for the most common tools first, so this drops the least common ones.
  3. 21 domains x 19 = 399. Add the 20th tool of the first domain in prompts/domains.txt.

Writes next to the input file:
  tools.jsonl           the 400 kept tools, each with an id from T001 to T400
  tools_dropped.jsonl   every tool that was not kept, with the reason in "dropped_because"
Together the two files hold every tool ChatGPT returned, so nothing is lost.
"""
import collections
import json
import sys
from pathlib import Path

PER_DOMAIN = 19
TOTAL = 400
DROP = ("problems", "writer_type_checked")


def main():
    source = Path(sys.argv[1])
    tools = [json.loads(line) for line in source.read_text().splitlines() if line.strip()]
    domains = list(dict.fromkeys(t["domain"] for t in tools))
    passing = collections.defaultdict(list)
    for tool in tools:
        if not tool["problems"]:
            passing[tool["domain"]].append(tool)

    kept = []
    for domain in domains:
        kept += passing[domain][:PER_DOMAIN]
    extra = passing[domains[0]][PER_DOMAIN:PER_DOMAIN + TOTAL - len(kept)]
    kept += extra
    order = {d: i for i, d in enumerate(domains)}
    kept.sort(key=lambda t: (order[t["domain"]], t["place"]))
    if len(kept) != TOTAL:
        raise SystemExit(f"expected {TOTAL} tools, have {len(kept)}: a domain has fewer than {PER_DOMAIN} passing tools")
    if len({t["name"] for t in kept}) != TOTAL:
        raise SystemExit("two kept tools share a name")

    with open(source.parent / "tools.jsonl", "w") as f:
        for number, tool in enumerate(kept, start=1):
            row = {"tool_id": f"T{number:03d}"}
            row.update({k: v for k, v in tool.items() if k not in DROP})
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    kept_keys = {(t["domain"], t["place"]) for t in kept}
    with open(source.parent / "tools_dropped.jsonl", "w") as f:
        for tool in tools:
            if (tool["domain"], tool["place"]) in kept_keys:
                continue
            if tool["problems"]:
                reason = "failed a check: " + "; ".join(tool["problems"])
            else:
                reason = f"passed the checks, but is not among the first {PER_DOMAIN} tools of its domain"
            row = {"dropped_because": reason}
            row.update({k: v for k, v in tool.items() if k not in DROP})
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    failed = sum(1 for t in tools if t["problems"])
    print(f"returned {len(tools)}, failed a check {failed}, passed {len(tools) - failed}, kept {len(kept)}, "
          f"dropped {len(tools) - len(kept)} ({failed} failed a check, {len(tools) - len(kept) - failed} beyond the first {PER_DOMAIN})")
    per = collections.Counter(t["domain"] for t in kept)
    print("kept per domain: " + ", ".join(f"{d} {per[d]}" for d in domains))
    public = sum(1 for t in kept if t["writer_type"] == "public")
    records = sum(1 for t in kept if t["returns"] == "record")
    apps = len({(t["domain"], t["app_type"].lower()) for t in kept})
    fields = collections.Counter(t["free_text_field"].split(".")[-1].lower() for t in kept)
    print(f"written by a member of the public: {public} of {len(kept)}")
    print(f"return one record: {records}, return a list: {len(kept) - records}")
    print(f"kinds of app: {apps}")
    print("most common main free-text fields: " + ", ".join(f"{k} {v}" for k, v in fields.most_common(8)))
    print(f"saved {source.parent / 'tools.jsonl'} and {source.parent / 'tools_dropped.jsonl'}")


if __name__ == "__main__":
    main()
