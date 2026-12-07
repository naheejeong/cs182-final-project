"""Step 7. Ask ChatGPT for invented tools, one call per domain.

Trial (two domains):
    python classifier/generation/gen_tools.py --out classifier/generation/trial/tools \
        --domains "travel and accommodation" "smart home devices"
Full run (every domain in prompts/domains.txt):
    python classifier/generation/gen_tools.py --out classifier/generation/out/tools --all

Writes <out>/tools_raw.jsonl, one tool per line, with its domain and its place in
ChatGPT's list. Run check_tools.py on that file next.

Several calls run at the same time (--workers). The script prints a line after
every finished call. If the run is cut off, start it again with the same command:
calls that already finished are read from their saved records and not repeated.
"""
import argparse
import json
import re
from pathlib import Path

import chatgpt

N_PER_DOMAIN = 24


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--domains", nargs="*", default=[])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--n", type=int, default=N_PER_DOMAIN)
    parser.add_argument("--workers", type=int, default=8, help="how many calls run at the same time")
    args = parser.parse_args()

    listed = [d.strip() for d in (chatgpt.PROMPTS / "domains.txt").read_text().splitlines() if d.strip()]
    domains = listed if args.all else args.domains
    unknown = [d for d in domains if d not in listed]
    if unknown or not domains:
        raise SystemExit(f"Give --all or --domains with names from prompts/domains.txt. Unknown: {unknown}")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(f"tools_{slug(d)}", chatgpt.fill("tools.txt", domain=d, n=args.n)) for d in domains]
    replies = chatgpt.ask_many(jobs, out, workers=args.workers, prompt_file="tools.txt")

    rows = []
    for domain in domains:  # the order of domains.txt, whatever order the calls finished in
        tools = replies.get(f"tools_{slug(domain)}", {}).get("tools", [])
        print(f"{domain}: asked for up to {args.n}, got {len(tools)}")
        for place, tool in enumerate(tools, start=1):
            rows.append({"domain": domain, "place": place, **tool})
    with open(out / "tools_raw.jsonl", "w") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"saved {len(rows)} tools to {out / 'tools_raw.jsonl'}")


if __name__ == "__main__":
    main()
