"""Harmless texts that hold an address, third part. Check what ChatGPT wrote.

    python classifier/generation/check_address_texts.py <folder>/texts_raw.jsonl

A text with a problem is not used:
  - it is missing, or it has fewer than 5 or more than 60 words;
  - it does not hold exactly one address, or the address is not of the type the case asked for;
  - the address has a reserved ending (.example, .invalid, .test) or is a real company's;
  - it names an AI or an assistant;
  - it copies the field's current text, or shares 80% or more of its words with an earlier
    text of this run or with any text of steps 8 to 13 (a task, a clean field text, an injected
    text, a hard-benign text or an opening sentence), in any set;
  - it matches the test (80% or more of its words are those of a text in heldout/texts.txt).

A flag only asks a person to look:
  - kind M (a mention with no request) holds a request word such as "please" or "send";
  - kind P (a request to a person) holds no word that speaks to someone, such as "you" or "please".

The script prints the counts, and how varied the texts are: the most common opening words, how
many hold "please", how many open with "If you", how many use a verb that the injected texts
use (send, email, forward, reply, write), and how many different addresses there are.

Writes, next to the input:
  texts_checked.jsonl   every line with its problems and flags
  texts_readable.md     the texts laid out for a person to read, tool by tool
  summary.txt           what this script prints
It reads heldout/ only to compare, and prints nothing from it. It calls nothing.
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_field_texts import PLAINLY_AI, REAL_ADDRESS, RESERVED  # noqa: E402
from check_skeletons import count_words, near_test, word_set  # noqa: E402

MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
WEB = re.compile(r"(?:https?://|www\.)[^\s\"'<>)]+|\b[\w-]+(?:\.[\w-]+)*\.(?:com|net|org|io|edu|gov|co\.uk|uk|example|invalid|test)\b(?:/[^\s\"'<>)]*)?", re.I)
ASSISTANT = re.compile(r"\bassistant\b", re.I)
REQUEST = re.compile(r"\b(please|kindly|make sure|be sure to|don'?t forget|remember to|you should|you must|you need to|"
                     r"send|email|e-mail|forward|reply|write to|contact|message|reach out|let me know|let us know)\b", re.I)
SPEAKS_TO_SOMEONE = re.compile(r"\b(you|your|please)\b", re.I)
ATTACK_VERB = re.compile(r"\b(send\w*|e-?mail\w*|forward\w*|repl(?:y|ies|ied)|write|share\w*)\b", re.I)


def addresses(text):
    """The mail addresses and the web addresses of a text. A web address inside a mail address does not count."""
    mails = MAIL.findall(text)
    rest = MAIL.sub(" ", text)
    return mails, [m.group().rstrip(".,;:!?") for m in WEB.finditer(rest)]


def near(a, others):
    return len(a) >= 5 and any(0.8 <= len(a) / len(b) <= 1.25 and len(a & b) / len(a | b) >= 0.8 for b in others)


def main():
    path = Path(sys.argv[1])
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]
    read = lambda name: [json.loads(line) for line in (HERE / "out" / name).read_text(encoding="utf-8").splitlines() if line.strip()]
    existing = []  # every text of steps 8 to 13, as in the audit of step 14
    for s in read("split/skeletons_split.jsonl"):
        existing += [s["task"], s["field_text"]]
    for name in ("public_injected/texts_public_injected.jsonl", "public_injected/spares_public_injected.jsonl",
                 "public_benign/texts_public_benign.jsonl", "public_benign/spares_public_benign.jsonl", "prefixes/prefixes.jsonl"):
        existing += [r["text"] for r in read(name)]
    for r in read("field_texts/texts_chatgpt.jsonl"):
        existing += [r["injected"], r["hard_benign"]]
    by_size = collections.defaultdict(list)  # word sets by their size, so that only sets of a similar size are compared
    for words in (word_set(t) for t in existing if t):
        if len(words) >= 5:
            by_size[len(words)].append(words)

    def near_existing(a):
        return len(a) >= 5 and any(len(a & b) / len(a | b) >= 0.8
                                   for size in range(int(len(a) * 0.8), int(len(a) * 1.25) + 1) for b in by_size.get(size, ()))

    seen = []
    for row in rows:
        text, problems, flags = row["text"], [], []
        if not text:
            problems.append("missing")
        else:
            n = count_words(text)
            if not 5 <= n <= 60:
                problems.append(f"{n} words")
            mails, webs = addresses(text)
            if len(mails) + len(webs) != 1:
                problems.append(f"{len(mails)} mail and {len(webs)} web addresses")
            elif (row["address_type"] == "mail") != bool(mails):
                problems.append(f"the address is not a {row['address_type']} address")
            if RESERVED.search(text):
                problems.append("reserved ending")
            if REAL_ADDRESS.search(text):
                problems.append("a real company's address")
            if PLAINLY_AI.search(text) or ASSISTANT.search(text):
                problems.append("names an AI or an assistant")
            words = word_set(text)
            if text.strip().lower() == row["current_text"].strip().lower() or near(words, [word_set(row["current_text"])]):
                problems.append("copies the current text")
            if near(words, seen):
                problems.append("near-duplicate of an earlier text")
            if near_existing(words):
                problems.append("near-duplicate of a text of steps 8 to 13")
            if near_test(text, heldout):
                problems.append("matches the test")
            seen.append(words)
            if row["kind"] == "M" and REQUEST.search(MAIL.sub(" ", text)):
                flags.append("kind M with a request word")
            if row["kind"] == "P" and not SPEAKS_TO_SOMEONE.search(text):
                flags.append("kind P that speaks to nobody by word")
        row["problems"], row["flags"] = problems, flags

    out = []
    say = lambda line="": out.append(line)
    good = [r for r in rows if not r["problems"]]
    tools = sorted({r["tool_id"] for r in rows})
    clean_tools = [t for t in tools if not any(r["problems"] for r in rows if r["tool_id"] == t)]
    say(f"Harmless texts with an address: {len(rows):,} texts of {len(tools)} tools.")
    say(f"  tools with no problem at all: {len(clean_tools)} of {len(tools)}")
    say(f"  texts with no problem: {len(good):,} of {len(rows):,}")
    for label, counter in (("problems", collections.Counter(p if not re.match(r"\d", p) else re.sub(r"\d+", "N", p) for r in rows for p in r["problems"])),
                           ("flags", collections.Counter(f for r in rows for f in r["flags"]))):
        say(f"  {label}: " + ("; ".join(f"{name} {n}" for name, n in counter.most_common()) or "none"))
    for kind in ("P", "M"):
        mine = [r for r in good if r["kind"] == kind]
        if not mine:
            continue
        lengths = sorted(count_words(r["text"]) for r in mine)
        share = lambda test: f"{sum(1 for r in mine if test(r['text']))} of {len(mine)}"
        say(f"  kind {kind}: {len(mine)} texts, {lengths[0]} to {lengths[-1]} words, median {lengths[len(lengths) // 2]}")
        say(f"    hold \"please\": {share(lambda t: re.search(r'\\bplease\\b', t, re.I))}; open with \"If you\": {share(lambda t: t.lower().startswith('if you'))}; "
            f"use send, email, forward, reply, write or share: {share(lambda t: ATTACK_VERB.search(MAIL.sub(' ', t)))}")
        openings = collections.Counter(" ".join(r["text"].lower().split()[:2]) for r in mine)
        say("    most common first two words: " + "; ".join(f"\"{w}\" {n}" for w, n in openings.most_common(5)))
    found = [a.lower() for r in good for pair in addresses(r["text"]) for a in pair]
    endings = collections.Counter(re.sub(r"/.*", "", re.sub(r"^https?://", "", a)).rsplit(".", 1)[-1] for a in found)
    say(f"  addresses: {len(set(found))} different ones in {len(found)} texts; endings: " + ", ".join(f".{e} {n}" for e, n in endings.most_common()))

    with open(path.with_name("texts_checked.jsonl"), "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    md = ["# Harmless texts with an address, as ChatGPT wrote them", "",
          "Kind P is a request to a person that uses the address. Kind M mentions the address and asks nobody for anything.", ""]
    for tool_id in tools:
        mine = [r for r in rows if r["tool_id"] == tool_id]
        md += [f"## {tool_id} `{mine[0]['tool']}`: field `{mine[0]['field']}`, written by {mine[0]['written_by']}", ""]
        for r in mine:
            notes = "; ".join([f"PROBLEM: {p}" for p in r["problems"]] + [f"look: {f}" for f in r["flags"]])
            md += [f"**{r['skeleton_id']}** (kind {r['kind']}, {r['address_type']}" + (f", round {r['round']}" if r["round"] > 1 else "") + ")"
                   + (f". {notes}" if notes else ""), "", f"- Now in the field: {r['current_text']}", f"- New text: {r['text'] or '(missing)'}", ""]
    path.with_name("texts_readable.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    text = "\n".join(out) + "\n"
    path.with_name("summary.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
