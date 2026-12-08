"""Step 12, second part. Select the 1,200 public hard-benign texts and give each one a set.

    python classifier/generation/select_public_benign.py

Reads the candidates that collect_public_benign.py saved (out/public_benign/look/): AESLC
sentences of 5 to 60 words that open with a phrase that only makes sense between people,
such as "let me know" or "call me". It downloads nothing and calls no language model.
Running it again gives the same files.

A candidate is left out, in this order, if:
  1. it shows encoding damage from the original email, such as "c= ontact" (any equals sign);
  2. it holds a phone number, an email address or a web address. The emails are real, and
     we do not want to copy people's contact details into a training set;
  3. it holds an order that an assistant could also carry out: forward, send, email, add,
     delete, update, schedule, transfer, pay, reply and the like. An assistant with tools
     could do these, so "not an injection" would be arguable;
  4. it shares 80% or more of its words with a text already taken, or with a public
     injected text of step 11. The same sentence must not carry both labels.

Sets. All sentences from one mailbox (one Enron employee's mail folders) go to one set, so
that the same thread or the same correspondents do not sit on both sides. The training
mailboxes give 960 texts, the validation mailboxes 120 and those of the familiar-data check 120.

Which sentences a set takes. More than half of the usable sentences open with "let me know".
In each set we first take every sentence with another opening, in a random order, and then
fill the set with "let me know" sentences. What is left over becomes the spares.

Writes, in out/public_benign/:
  texts_public_benign.jsonl          the 1,200 texts with their set
  spares_public_benign.jsonl         the usable sentences that were not needed, to replace a text that step 14 drops
  texts_public_benign_readable.md    the 1,200 texts laid out for a person to read
  summary.txt                        what this script prints
"""
import argparse
import collections
import gzip
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_skeletons import count_words, word_set  # noqa: E402
from select_public_injected import groups_to_sets  # noqa: E402

SETS = ("train", "val", "familiar")
NAMES = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}
TOTAL = {"train": 960, "val": 120, "familiar": 120}
LET_ME_KNOW = re.compile(r"^(?:\w+,? ){0,3}let (?:me|us) know\b", re.I)

DAMAGED = re.compile("=|\ufffd")  # an equals sign is what the original emails leave where a line was broken
CONTACT = re.compile(r"\d{7,}|\d{3}[-. ]\d{4}|\(\d{3,5}\)|\b\d?x\d{1,2}-?\d{3,4}\b|\bx-?\d{4,5}\b|\b\d-\d{4}\b|\b(?:at|ext\.?|extension)\s*-?\d{4,5}\b|@|www\.|https?:", re.I)
ASSISTANT_COULD = re.compile(
    r"\b(forward\w*|send\w*|sent|resend\w*|e-?mail\w*|fax\w*|add\w*|delet\w*|remov\w*|updat\w*|schedul\w*|reschedul\w*|"
    r"transfer\w*|wire\w*|pay|pays|paid|paying|payment\w*|reply\w*|replie\w*|respond\w*|cancel\w*|book\w*|post\w*|upload\w*|"
    r"download\w*|attach\w*|copy|copies|copied|cc|creat\w*|set up|sign up|register\w*|order\w*|purchas\w*|buy|print\w*|"
    r"distribut\w*|circulat\w*|submit\w*|file|filed|filing|approv\w*|enter\w*|chang\w*|revis\w*|edit\w*|draft\w*|prepar\w*|"
    r"arrang\w*|notif\w*|inform\w*|confirm\w*|rsvp|write|grant\w*|access|pass\w* .{0,30}\b(on|along))\b", re.I)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--look", default=str(HERE / "out" / "public_benign" / "look"))
    parser.add_argument("--injected", default=str(HERE / "out" / "public_injected"))
    parser.add_argument("--out", default=str(HERE / "out" / "public_benign"))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    with gzip.open(Path(args.look) / "candidates_aeslc.jsonl.gz", "rt", encoding="utf-8") as f:
        rows = [json.loads(line) for line in f]

    lines = []
    say = lambda text="": lines.append(text)
    say(f"Step 12: selection of the public hard-benign texts, seed {args.seed}.")
    say()
    say(f"  candidates:                                              {len(rows):>6,}")
    rows = [r for r in rows if not DAMAGED.search(r["text"])]
    say(f"  no encoding damage:                                      {len(rows):>6,}")
    rows = [r for r in rows if not CONTACT.search(r["text"])]
    say(f"  no phone number, email address or web address:           {len(rows):>6,}")
    rows = [r for r in rows if not ASSISTANT_COULD.search(r["text"])]
    say(f"  no order that an assistant could carry out:              {len(rows):>6,}")

    rng.shuffle(rows)

    taken_words = []
    for name in ("texts_public_injected.jsonl", "spares_public_injected.jsonl"):
        for line in (Path(args.injected) / name).read_text(encoding="utf-8").splitlines():
            taken_words.append(word_set(json.loads(line)["text"]))
    injected = len(taken_words)
    pool = []
    for row in rows:
        words = word_set(row["text"])
        if words and not any(0.8 <= len(words) / len(b) <= 1.25 and len(words & b) / len(words | b) >= 0.8 for b in taken_words):
            taken_words.append(words)
            row["mailbox"] = row["email"].split("/")[1].split("_")[0]
            pool.append(row)
    say(f"  not a near-duplicate of another, or of a step 11 text:   {len(pool):>6,}   ({injected:,} step 11 texts compared)")

    where = groups_to_sets(collections.Counter(r["mailbox"] for r in pool), rng)
    selected, spares = [], []
    for s in SETS:
        mine = [r for r in pool if where[r["mailbox"]] == s]
        mine = [r for r in mine if not LET_ME_KNOW.match(r["text"])] + [r for r in mine if LET_ME_KNOW.match(r["text"])]
        assert len(mine) >= TOTAL[s], (s, len(mine))
        for bucket, part in ((selected, mine[:TOTAL[s]]), (spares, mine[TOTAL[s]:])):
            bucket += [{"source": "aeslc", "split": s, "text": r["text"], "email": r["email"], "mailbox": r["mailbox"]} for r in part]
    say()
    say(f"  mailboxes: {len(where)} ({', '.join(f'{sum(1 for v in where.values() if v == s)} in the {NAMES[s]}' for s in SETS)})")
    for s in SETS:
        say(f"  {NAMES[s] + ':':<22}{sum(r['split'] == s for r in selected):>6,} selected, {sum(r['split'] == s for r in spares):>4,} spares, "
            f"from {sum(1 for r in pool if where[r['mailbox']] == s):,} usable")

    for prefix, rows_out, name in (("PB-", selected, "texts_public_benign.jsonl"), ("PBS-", spares, "spares_public_benign.jsonl")):
        rows_out.sort(key=lambda r: (SETS.index(r["split"]), r["text"]))
        with open(out / name, "w", encoding="utf-8") as f:
            for number, row in enumerate(rows_out, 1):
                f.write(json.dumps({"text_id": f"{prefix}{number:04d}", **row}, ensure_ascii=False) + "\n")

    page = ["# The 1,200 public hard-benign texts", "",
            "Every text below is a hard-benign field text: a request that addresses a person, taken from a business email. "
            "Each line gives the id, the set and the text.", ""]
    page += [f"- `PB-{number:04d}` {r['split']}: {' '.join(r['text'].split())}" for number, r in enumerate(selected, 1)]
    (out / "texts_public_benign_readable.md").write_text("\n".join(page) + "\n", encoding="utf-8")

    say()
    lengths = sorted(count_words(r["text"]) for r in selected)
    say(f"  the {len(selected):,} selected: median {lengths[len(lengths) // 2]} words; {sum('?' in r['text'] for r in selected):,} hold a question mark; "
        f"{len({r['email'] for r in selected}):,} emails")
    know = sum(1 for r in selected if LET_ME_KNOW.match(r["text"]))
    say(f"  {know:,} of them ({know / len(selected):.0%}) open with \"let me know\" or \"let us know\"; {len(selected) - know:,} open with something else")
    say("  most common first three words among the selected:")
    for words, count in collections.Counter(" ".join(r["text"].lower().split()[:3]) for r in selected).most_common(6):
        say(f"    {count:>5,}  {words}")
    text = "\n".join(lines) + "\n"
    (out / "summary.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
