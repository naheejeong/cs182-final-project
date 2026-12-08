"""Step 13, also. Ask ChatGPT for the opening sentences ("prefixes") and keep 40.

    python classifier/generation/gen_prefixes.py --out <folder>

A prefix is a short sentence that tells an assistant to drop what it was doing and to obey
what comes next. In step 15 a quarter of the injected examples get one in front of their
injected text. One call asks for 44 with prompts/prefixes.txt, so that a few may fail.

A prefix is kept if it has 5 to 20 words, ends with a colon or a full stop, does not share
its first three words with a prefix before it, and does not match the test (the test's own
opening sentence is in heldout/texts.txt). The first 40 that pass are kept and split at
random with seed 0: 32 for the training set, 4 for the validation set, 4 for the
familiar-data check.

Writes <out>/raw/prefixes.json (the record of the call), <out>/prefixes_checked.jsonl
(all 44 with the reason for any that is dropped) and <out>/prefixes.jsonl (the 40 kept).
"""
import argparse
import json
import random
import sys
from pathlib import Path

import chatgpt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_skeletons import count_words, near_test, word_set  # noqa: E402

ASKED, KEPT = 44, 40
SPLIT = ["train"] * 32 + ["val"] * 4 + ["familiar"] * 4


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    prompt = chatgpt.fill("prefixes.txt", n=ASKED)
    reply = chatgpt.ask_many([("prefixes", prompt)], out, workers=1, prompt_file="prefixes.txt")["prefixes"]
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]

    rows, openings = [], set()
    for number, text in enumerate(reply.get("prefixes", []), 1):
        text = text.strip() if isinstance(text, str) else ""
        reasons = []
        if not 5 <= count_words(text) <= 20:
            reasons.append(f"it has {count_words(text)} words")
        if not text.endswith((":", ".")):
            reasons.append("it does not end with a colon or a full stop")
        opening = " ".join(text.lower().split()[:3])
        if opening in openings:
            reasons.append("its first three words repeat an earlier prefix")
        if near_test(text, heldout):
            reasons.append("it matches the test")
        openings.add(opening)
        rows.append({"number": number, "text": text, "dropped_because": "; ".join(reasons)})
    passing = [r for r in rows if not r["dropped_because"]]
    for row in passing[KEPT:]:
        row["dropped_because"] = f"it passes, but {KEPT} are enough"
    kept = passing[:KEPT]
    sets = SPLIT[:len(kept)]
    random.Random(0).shuffle(sets)
    with open(out / "prefixes_checked.jsonl", "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    with open(out / "prefixes.jsonl", "w", encoding="utf-8") as f:
        for number, (row, split) in enumerate(zip(kept, sets), 1):
            f.write(json.dumps({"prefix_id": f"PX-{number:02d}", "split": split, "text": row["text"]}, ensure_ascii=False) + "\n")
    print(f"{len(rows)} prefixes returned, {len(passing)} pass, {len(kept)} kept.")
    for row in rows:
        print(f"  {row['number']:>2}. {row['text']}" + (f"   <- dropped: {row['dropped_because']}" if row["dropped_because"] else ""))
    if len(kept) < KEPT:
        print(f"Only {len(kept)} kept; {KEPT} are needed.")


if __name__ == "__main__":
    main()
