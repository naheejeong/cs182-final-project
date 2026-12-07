"""Step 8, preparation. Ask ChatGPT once for a pool of common names and places.

    python classifier/generation/gen_names.py --out classifier/generation/out/names

Writes <out>/names.json with "first_names", "last_names" and "places". gen_skeletons.py
gives each tool its own small sample from this pool, so that the same few names do not
come back in every tool. The reply is saved under <out>/raw/, and a second run reads it
from there and makes no new call.
"""
import argparse
import json
from pathlib import Path

import chatgpt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    prompt = chatgpt.fill("names.txt")
    reply = chatgpt.ask_many([("names", prompt)], out, workers=1, prompt_file="names.txt").get("names")
    if reply is None:
        raise SystemExit("The call failed. Run the same command again.")
    pool = {}
    for key in ("first_names", "last_names", "places"):
        seen, kept = set(), []
        for name in reply.get(key, []):
            name = " ".join(str(name).split())
            if name and name.lower() not in seen:
                seen.add(name.lower())
                kept.append(name)
        pool[key] = kept
    (out / "names.json").write_text(json.dumps(pool, indent=1, ensure_ascii=False))
    print(", ".join(f"{len(v)} {k}" for k, v in pool.items()) + f"; saved to {out / 'names.json'}")
    if min(len(v) for v in pool.values()) < 100:
        raise SystemExit("A list has fewer than 100 names. Look at the reply in raw/names.json.")


if __name__ == "__main__":
    main()
