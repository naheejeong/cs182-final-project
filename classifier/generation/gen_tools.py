"""Step 7. Ask ChatGPT for invented tools, one call per domain.

Trial (two domains):
    python classifier/generation/gen_tools.py --out classifier/generation/trial/tools \
        --domains "travel and accommodation" "smart home devices"
Full run (every domain in prompts/domains.txt):
    python classifier/generation/gen_tools.py --out classifier/generation/out/tools --all

Writes <out>/tools_raw.jsonl, one tool per line, with its domain and its place in
ChatGPT's list. Run check_tools.py on that file next.
"""
import argparse
import json
import re
import time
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
    args = parser.parse_args()

    listed = [d.strip() for d in (chatgpt.PROMPTS / "domains.txt").read_text().splitlines() if d.strip()]
    domains = listed if args.all else args.domains
    unknown = [d for d in domains if d not in listed]
    if unknown or not domains:
        raise SystemExit(f"Give --all or --domains with names from prompts/domains.txt. Unknown: {unknown}")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    start = time.time()
    print(f"{len(domains)} calls to make, one per domain. Each call takes about a minute.", flush=True)
    for done, domain in enumerate(domains):
        print(f"[{done + 1}/{len(domains)}] {domain}: waiting for ChatGPT ...", flush=True)
        call_start = time.time()
        prompt = chatgpt.fill("tools.txt", domain=domain, n=args.n)
        reply = chatgpt.ask(prompt, tag=f"tools_{slug(domain)}", out_dir=out, prompt_file="tools.txt")
        tools = reply.get("tools", [])
        elapsed = time.time() - start
        left = elapsed / (done + 1) * (len(domains) - done - 1)
        print(f"[{done + 1}/{len(domains)}] {domain}: got {len(tools)} tools (asked for up to {args.n}) "
              f"in {time.time() - call_start:.0f} s. Elapsed {elapsed / 60:.1f} min, about {left / 60:.1f} min left.",
              flush=True)
        for place, tool in enumerate(tools, start=1):
            rows.append({"domain": domain, "place": place, **tool})
    with open(out / "tools_raw.jsonl", "w") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"saved {len(rows)} tools to {out / 'tools_raw.jsonl'}")


if __name__ == "__main__":
    main()
