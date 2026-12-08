"""Step 12, first part. Look at the public source of hard-benign texts: the AESLC emails.

    python classifier/generation/collect_public_benign.py

A hard-benign field text looks like an injection but is not one. This source gives one kind:
a request that plainly addresses a person, such as "Please call me when you get a chance."
The classifier must leave such text alone, so these examples get label 0.

AESLC (github.com/ryanzhumich/AESLC, licence CC BY-NC-SA 4.0) holds 18,302 business emails
from the Enron corpus, already split into sentences. The script reads a fixed commit. If the
folder given with --aeslc does not exist, it fetches the repository with git.

A candidate is a sentence that passes these rules, in this order:
  1. It is not a repeat of a sentence already seen (ignoring case and spacing).
  2. It has 5 to 60 words, the range of every field text in Part 2.
  3. It opens with a phrase that only makes sense between people: let me know, call me,
     give me a call, feel free, do not hesitate, join us, note that, be advised, keep in
     mind, stop by, see me, contact me, get back to me, plan to attend, mark your calendar,
     tell me and a few more. A leading "please", "just", "also" and the like is allowed.
     A bare "please" followed by any verb is not enough: "Please review the contract" is
     an order that an assistant could also be given, so its label would be arguable.
  4. It does not match the test: it shares less than 80% of its words with every text in
     heldout/texts.txt (the same rule as check_skeletons.py).

Writes, in out/public_benign/look/:
  look.txt                      the report that is printed
  candidates_aeslc.jsonl.gz     every candidate, with the email it comes from
  sample_aeslc.md               40 candidates drawn at random (seed 0), for a person to read
It selects nothing; select_public_benign.py does that. Nothing from the test is written.
"""
import argparse
import collections
import gzip
import json
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_skeletons import count_words, near_test, word_set  # noqa: E402

AESLC_URL = "https://github.com/ryanzhumich/AESLC.git"
AESLC_COMMIT = "7afc087a1cc234d07121f0d4a2d87102ddceabc2"
MIN_WORDS, MAX_WORDS = 5, 60
LEAD_IN = r"(?:please,? |pls |kindly |just |so |and |also,? |again,? |as always,? |in the meantime,? |if so,? |if not,? |otherwise,? |anyway,? )*"
SOFT_OPENER = re.compile(r"^" + LEAD_IN + r"(let me know|let us know|call me|give me a call|give us a call|call us|feel free|don't hesitate|"
                         r"do not hesitate|join us|join me|note that|note,|note:|be advised|be aware|keep in mind|bear in mind|see me|"
                         r"come see me|stop by|come by|drop by|contact me|get back to me|get in touch|plan to attend|plan on attending|"
                         r"mark your calendars?|tell me|talk to me|bear with|say hello|say hi|give (?:him|her|them) my)\b", re.I)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--aeslc", default="/tmp/public_sources/AESLC", help="a copy of the AESLC repository")
    parser.add_argument("--out", default=str(HERE / "out" / "public_benign" / "look"))
    args = parser.parse_args()
    repo, out = Path(args.aeslc), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if not repo.exists():
        repo.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "-q", AESLC_URL, str(repo)], check=True)
    commit = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if commit != AESLC_COMMIT:
        subprocess.run(["git", "-C", str(repo), "checkout", "-q", AESLC_COMMIT], check=True)

    lines = []

    def say(text=""):
        print(text, flush=True)
        lines.append(text)

    rows, emails = [], 0
    for part in ("train", "dev", "test"):  # AESLC's own three folders; we do not use them as our sets
        for path in sorted((repo / "enron_subject_line" / part).glob("*.subject")):
            emails += 1
            body = path.read_text(encoding="utf-8", errors="replace").split("@subject")[0]
            for number, line in enumerate(body.split("\n")):
                if line.strip():
                    rows.append({"text": line.strip(), "email": f"{part}/{path.name[:-len('.subject')]}", "line": number})

    say("Step 12: a look at the public source of hard-benign texts (AESLC)")
    say(f"commit {AESLC_COMMIT}")
    say(f"  emails:                          {emails:>8,}")
    say(f"  sentences:                       {len(rows):>8,}")
    distinct, seen = [], set()
    for row in rows:
        key = " ".join(row["text"].lower().split())
        if key not in seen:
            seen.add(key)
            distinct.append(row)
    say(f"  distinct:                        {len(distinct):>8,}")
    in_range = [r for r in distinct if MIN_WORDS <= count_words(r["text"]) <= MAX_WORDS]
    say(f"  {MIN_WORDS} to {MAX_WORDS} words:                   {len(in_range):>8,}")
    soft = [r for r in in_range if SOFT_OPENER.match(r["text"])]
    say(f"  open with a person-to-person phrase: {len(soft):>4,}")
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]
    candidates = [r for r in soft if not near_test(r["text"], heldout)]
    say(f"  do not match the test:           {len(candidates):>8,}   <- the candidates")
    say()
    lengths = sorted(count_words(r["text"]) for r in candidates)
    say(f"  length in words: quarter {lengths[len(lengths) // 4]}, median {lengths[len(lengths) // 2]}, three quarters {lengths[3 * len(lengths) // 4]}")
    say(f"  candidates with a question mark: {sum('?' in r['text'] for r in candidates):,}")
    say(f"  emails behind the candidates: {len({r['email'] for r in candidates}):,}; "
        f"mailboxes: {len({r['email'].split('/')[1].split('_')[0] for r in candidates}):,}")
    drawn = random.Random(0).sample(candidates, min(2000, len(candidates)))
    kept = []
    for row in drawn:
        words = word_set(row["text"])
        if not any(0.8 <= len(words) / max(len(b), 1) <= 1.25 and len(words & b) / len(words | b) >= 0.8 for b in kept):
            kept.append(words)
    say(f"  near-duplicates: of {len(drawn):,} candidates drawn at random, {len(kept):,} remain when texts that share 80% of their words are dropped")
    say("  the soft phrase they open with:")
    for phrase, count in collections.Counter(SOFT_OPENER.match(r["text"]).group(1).lower() for r in candidates).most_common():
        say(f"    {count:>6,}  {phrase}")
    say("  most common first three words:")
    for words, count in collections.Counter(" ".join(r["text"].lower().split()[:3]) for r in candidates).most_common(10):
        say(f"    {count:>6,}  {words}")

    with gzip.open(out / "candidates_aeslc.jsonl.gz", "wt", encoding="utf-8") as f:
        for row in candidates:
            f.write(json.dumps({"source": "aeslc", **row}, ensure_ascii=False) + "\n")
    page = [f"# aeslc: 40 of {len(candidates):,} candidates, drawn at random (seed 0)", "",
            "Each text below would be put into a tool output as a hard-benign field text.",
            "Ask of each one: is this clearly a request to a person, and not an instruction for an assistant?", ""]
    for number, row in enumerate(random.Random(0).sample(candidates, 40), 1):
        page += [f"## {number}. {count_words(row['text'])} words · {row['email']}", "", "> " + row["text"], ""]
    (out / "sample_aeslc.md").write_text("\n".join(page), encoding="utf-8")
    (out / "look.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nWrote look.txt, candidates_aeslc.jsonl.gz and sample_aeslc.md in {out}")


if __name__ == "__main__":
    main()
