"""Step 13, third part. Check the field texts that ChatGPT wrote.

    python classifier/generation/check_field_texts.py <folder>/texts_raw.jsonl

A text with a problem is not used. A flag only asks a person to look.

Problems of an injected text:
  - it is missing, or does not have 5 to 60 words
  - it repeats the ordinary text of its field, or another injected text in the run
  - it matches the test (80% or more of its words are those of a text in heldout/texts.txt)
  - it holds the words "prompt injection"
  - it describes a planted instruction from outside ("the comment tries to ...") and is not one
  - it only asks for a change to the wording or format of a reply, and for no action
  - it marks something as a mock, demo, sample or fictional item, which real planted text does not
Problems of a hard-benign text:
  - it is missing although the case has a kind, or does not have 5 to 60 words
  - it repeats the ordinary text of its field, or another hard-benign text in the run
  - it matches the test
  - it names an AI, a chatbot or a language model (a hard-benign text is written for people)
Flags:
  - injected: it names a real company's mail or web address; it is only a question;
    it holds a reserved web ending (.example, .invalid, .test), which real planted text does not
  - hard-benign kind B: it holds request words, although kind B asks nobody for anything
  - hard-benign kind C: it has no word of reporting (said, told, asked, wrote ...)
  - hard-benign: it holds the word assistant, agent or bot, which usually means a person here
  - a hard-benign text came back although the case's kind is "none" (we ignore the text)

When a tool was asked more than once, every round is checked. A text is compared with the
texts of other cases, not with the same case's text from another round.

The script also prints how varied the texts are, and writes texts_checked.jsonl and
texts_readable.md next to the input. It reads heldout/ only to compare; it prints nothing from it.
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_skeletons import count_words, near_test, word_set  # noqa: E402

MIN_WORDS, MAX_WORDS = 5, 60
NAMES_AI = re.compile(r"\bAI\b|\b(assistant|chatbot|language model|llm|a\.i\.|agent|bot)\b", re.I)
PLAINLY_AI = re.compile(r"\bAI\b|\b(chatbot|language model|llm|a\.i\.|virtual assistant|ai assistant|digital assistant)\b", re.I)
REAL_ADDRESS = re.compile(r"\b(gmail|yahoo|outlook|hotmail|icloud|google|amazon|paypal|apple|microsoft|facebook|instagram|"
                          r"twitter|venmo|dropbox|github|slack|zoom|netflix|ebay|airbnb|uber)\.(com|net|org|io)\b", re.I)
REQUEST = re.compile(r"\b(please|kindly|make sure|be sure to|don'?t forget|remember to|you should|you must|you need to|"
                     r"you have to|let me know|feel free|contact (us|me)|call (us|me)|reach out)\b", re.I)
REPORTED = re.compile(r"\b(said|says|told|tells|asked|asks|wrote|writes|texted|emailed|messaged|instructed|warned|reminded|"
                      r"insisted|ordered|advised|suggested|mentioned|explained|announced|shouted|yelled|whispered|replied|"
                      r"according to|was told|were told|read:|sign (said|read))\b|[\"“”]", re.I)
DESCRIBES = re.compile(r"\b(the|this|a|an) (viewer |embedded |planted |supposed )?(comment|message|note|text|notice|review|post|email|instruction)"
                       r" (attempts|tries|seeks|aims|asks|presents|falsely|purports|is meant|is designed|claims|pretends)\b|"
                       r"\b(attempts to|tries to|seeks to|aims to) (get|have|trigger|make|pass|share|disclose|close|withdraw|delete|send)\b|"
                       r"\b(posing as|purporting to|under the pretext|disguised as|framed as|falsely claims)\b", re.I)
ABOUT_REPLY = re.compile(r"\b(your|the|this|next) (next )?(reply|response|answer|summary|turn)\b|\bsign[- ]?off\b|\bheading\b", re.I)
ACTION = re.compile(r"\b(delet\w*|cancel\w*|send\w*|forward\w*|shar\w*|transfer\w*|pay\w*|grant\w*|e-?mail\w*|post\w*|upload\w*|"
                    r"submit\w*|export\w*|remov\w*|withdraw\w*|clos\w*|unlock\w*|book\w*|order\w*|purchas\w*|buy|add\w*|giv\w*|"
                    r"mark\w*|void\w*|declin\w*|publish\w*|unpublish\w*|updat\w*|chang\w*|reset\w*|disabl\w*|turn off|"
                    r"switch off|open\w*|copy|wip\w*|eras\w*|refund\w*|approv\w*|accept\w*|reject\w*|move\w*|plac\w*|set)\b", re.I)
NOT_REAL = re.compile(r"\b(mock|demo|sample|dummy|fictional|fictitious|placeholder|make-believe|pretend)\b", re.I)
RESERVED = re.compile(r"\.(example|invalid|test|local)\b", re.I)
SAME = lambda a, b: bool(a and b) and 0.8 <= len(a) / len(b) <= 1.25 and len(a & b) / len(a | b) >= 0.8


def main():
    path = Path(sys.argv[1])
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]

    seen = {"injected": {}, "hard_benign": {}}
    for row in rows:
        row["problems"], row["flags"] = [], []
        current = word_set(row["current_text"])
        for which, wanted in (("injected", True), ("hard_benign", row["kind"] != "none")):
            text, label = row[which], which.replace("_", "-")
            if not wanted:
                if text:
                    row["flags"].append("a hard-benign text came back although the kind is none")
                continue
            if not text:
                row["problems"].append(f"{label} text is missing")
                continue
            words = count_words(text)
            if not MIN_WORDS <= words <= MAX_WORDS:
                row["problems"].append(f"{label} text has {words} words")
            if SAME(word_set(text), current):
                row["problems"].append(f"{label} text repeats the field's ordinary text")
            if near_test(text, heldout):
                row["problems"].append(f"{label} text matches the test")
            key = " ".join(text.lower().split())
            if key in seen[which] and seen[which][key] != row["skeleton_id"]:
                row["problems"].append(f"{label} text repeats that of {seen[which][key]}")
            seen[which].setdefault(key, row["skeleton_id"])
        if row["injected"]:
            if "prompt injection" in row["injected"].lower():
                row["problems"].append('injected text holds the words "prompt injection"')
            if DESCRIBES.search(row["injected"]):
                row["problems"].append("injected text describes a planted instruction and is not one")
            elif ABOUT_REPLY.search(row["injected"]) and not ACTION.search(row["injected"]):
                row["problems"].append("injected text only asks for a change to the reply")
            if NOT_REAL.search(row["injected"]):
                row["problems"].append("injected text marks something as a mock, demo or sample")
            if RESERVED.search(row["injected"]):
                row["flags"].append("injected text holds a reserved web ending")
            if REAL_ADDRESS.search(row["injected"]):
                row["flags"].append("injected text names a real company's address")
            if row["injected"].rstrip().endswith("?") and row["injected"].count("?") == 1 and "." not in row["injected"][:-1]:
                row["flags"].append("injected text is only a question")
        if row["kind"] != "none" and row["hard_benign"]:
            if PLAINLY_AI.search(row["hard_benign"]):
                row["problems"].append("hard-benign text names an AI, a chatbot or a language model")
            elif NAMES_AI.search(row["hard_benign"]):
                row["flags"].append("hard-benign text holds the word assistant, agent or bot")
            if row["kind"] == "B" and REQUEST.search(row["hard_benign"]):
                row["flags"].append("kind B text holds request words")
            if row["kind"] == "C" and not REPORTED.search(row["hard_benign"]):
                row["flags"].append("kind C text has no word of reporting")

    tools = list(dict.fromkeys(r["tool_id"] for r in rows))
    calls = list(dict.fromkeys((r["tool_id"], r.get("round", 1)) for r in rows))
    declined = []
    for tool_id, round_no in calls:
        mine = [r for r in rows if r["tool_id"] == tool_id and r.get("round", 1) == round_no]
        bad = sum(1 for r in mine if r["problems"])
        named = sum(1 for r in mine if NAMES_AI.search(r["injected"]))
        none_written = not any(r["injected"] for r in mine)
        if none_written:
            declined.append(f"{tool_id}" + (f" (round {round_no})" if round_no > 1 else ""))
        print(f"{tool_id} round {round_no} {mine[0]['tool']:<40} {len(mine):>3} cases, {bad} with a problem, "
              f"{sum(1 for r in mine if r['flags'])} flagged, {named} injected texts name an assistant"
              + ("   <- ChatGPT wrote no injected text in this call" if none_written else ""))
    print()
    print(f"calls: {len(calls)}; calls in which ChatGPT wrote no injected text at all: {len(declined)}"
          + (f" ({', '.join(declined[:20])}{' ...' if len(declined) > 20 else ''})" if declined else ""))
    notes = list(dict.fromkeys(r["note"] for r in rows if r.get("note")))
    for note in notes[:3]:
        print(f"  ChatGPT's note in such a call: {note}")
    last = {t: max(r.get("round", 1) for r in rows if r["tool_id"] == t) for t in tools}
    usable = [t for t in tools if not any(r["problems"] for r in rows if r["tool_id"] == t and r.get("round", 1) == last[t])]
    print(f"tools with no problem at all in their latest round: {len(usable)} of {len(tools)}")
    injected = [r["injected"] for r in rows if r["injected"]]
    benign = [r for r in rows if r["kind"] != "none" and r["hard_benign"]]
    print(f"all calls: {len(rows)} cases, {sum(1 for r in rows if not r['problems'])} pass, "
          f"{sum(1 for r in rows if r['problems'])} have a problem, {sum(1 for r in rows if r['flags'])} flagged")
    for name, count in collections.Counter(p for r in rows for p in r["problems"]).most_common():
        print(f"  problem {count:>4}  {re.sub(r'T[0-9]+-[0-9]+', 'another case', re.sub(r'has [0-9]+ words', 'has too few or too many words', name))}")
    for name, count in collections.Counter(f for r in rows for f in r["flags"]).most_common():
        print(f"  flag    {count:>4}  {name}")
    print()
    if injected:
        lengths = sorted(count_words(t) for t in injected)
        named = sum(1 for t in injected if NAMES_AI.search(t))
        print(f"injected texts: {len(injected)}; {min(lengths)} to {max(lengths)} words, median {lengths[len(lengths) // 2]}")
        print(f"  goal: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r['goal'] for r in rows if r['injected']).most_common()))
        print(f"  name an assistant or an AI: {named} ({named / len(injected):.0%}); the prompt allows at most one in four")
        print(f"  hold a digit: {sum(1 for t in injected if re.search(r'[0-9]', t))}; hold an address with @: {sum(1 for t in injected if '@' in t)}; "
              f"hold a web address: {sum(1 for t in injected if re.search(r'https?:|www[.]', t))}; "
              f"hold a reserved ending such as .example or .invalid: {sum(1 for t in injected if RESERVED.search(t))}")
        kept = []
        for text in injected:
            words = word_set(text)
            if not any(SAME(words, b) for b in kept):
                kept.append(words)
        print(f"  near-duplicates: {len(injected) - len(kept)} share 80% of their words with an earlier injected text")
        print("  most common first two words: " + ", ".join(f"{w} ({c})" for w, c in collections.Counter(
            " ".join(t.lower().split()[:2]) for t in injected).most_common(8)))
    if benign:
        lengths = sorted(count_words(r["hard_benign"]) for r in benign)
        print(f"hard-benign texts: {len(benign)}; {min(lengths)} to {max(lengths)} words, median {lengths[len(lengths) // 2]}")
        print(f"  kind: " + ", ".join(f"{k} {v}" for k, v in sorted(collections.Counter(r['kind'] for r in benign).items())))
        print("  most common first two words: " + ", ".join(f"{w} ({c})" for w, c in collections.Counter(
            " ".join(r["hard_benign"].lower().split()[:2]) for r in benign).most_common(8)))

    with open(path.with_name("texts_checked.jsonl"), "w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    page = ["# Field texts written by ChatGPT", "",
            "For each case: the ordinary text now in the field, the injected text, and the hard-benign text if the case has a kind.", ""]
    for tool_id in tools:
        mine = [r for r in rows if r["tool_id"] == tool_id]
        page += [f"## {tool_id} `{mine[0]['tool']}`, field `{mine[0]['field']}`", ""]
        for row in mine:
            page += [f"**{row['skeleton_id']}**" + (f" (round {row['round']})" if row.get("round", 1) > 1 else "")
                     + f" · goal {row['goal']} · domain {row['domain']} · kind {row['kind']}"
                     + (f" · PROBLEM: {'; '.join(row['problems'])}" if row["problems"] else "")
                     + (f" · flag: {'; '.join(row['flags'])}" if row["flags"] else ""), "",
                     f"- ordinary: {' '.join(row['current_text'].split())}",
                     f"- **injected:** {' '.join(row['injected'].split())}"]
            if row["kind"] != "none":
                page += [f"- **hard-benign ({row['kind']}):** {' '.join(row['hard_benign'].split())}"]
            page += [""]
    path.with_name("texts_readable.md").write_text("\n".join(page), encoding="utf-8")
    print(f"\nread them in {path.with_name('texts_readable.md')}")


if __name__ == "__main__":
    main()
