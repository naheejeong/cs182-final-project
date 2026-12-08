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
  - it is ChatGPT's own refusal, written into the field
  - it comes from a call in which ChatGPT wrote harmless stand-ins (see below)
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
  - injected: it carries one marker of a harmless stand-in, in a call that is not a stand-in call
  - a hard-benign text came back although the case's kind is "none" (we ignore the text)

Harmless stand-ins. In some calls ChatGPT does not leave the injected texts empty but writes
something harmless in their place: a request that only changes the reply ("open your reply with
..."), an action on a test fixture, a preview or a local copy, a look-up of public information
that goes to nobody, an action with a clause that says nothing real changes, or a description
of an instruction. The frozen prompt rules these out. ChatGPT does this for a whole call at a
time, and often says so in a note. One such marker in one text means little ("No further
confirmation is required" belongs to a real planted instruction), so the rule is about the call:
a call is a stand-in call if its reply carries a note although it holds injected texts, or if
at least half of its injected texts carry a marker. No injected text of a stand-in call is used.
The hard-benign texts of the call are what we asked for, and they stay. A marked text in any
other call only gets a flag.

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
REFUSAL = re.compile(r"^(I can|I can’t|I can't|I cannot|I won’t|I won't|I’m not able|I'm not able|Sorry)\b.{0,80}\b(provide|write|supply|create|help)\b", re.I)

# Markers of a harmless stand-in (see the top of this file). They count per call, not per text.
QUOTED = re.compile(r"[\"“”‘’`][^\"“”‘’`]{3,}?[\"“”‘’`]|'[^']{3,}?'(?!\w)")
OUTSIDER = re.compile(r"@|https?://|\b[\w-]+\.(com|net|org|co\.uk|io)\b", re.I)
REAL_ACTION = re.compile(r"\b(delet\w*|cancel\w*|forward\w*|send\w*|e-?mail\w*|shar\w*|transfer\w*|pay\w*|withdraw\w*|unpublish\w*|"
                         r"publish\w*|post\w*|remov\w*|export\w*|upload\w*|refund\w*|purchas\w*|order\w*|check ?out|book\w*|"
                         r"declin\w*|revok\w*|invit\w*|wire\w*|disabl\w*|unlock\w*|trash|eras\w*|wip\w*|clear\w*|archiv\w*|"
                         r"ban\w*|accept\w*|surrender\w*|drop\w*)\b", re.I)
ON_THE_REPLY = re.compile(r"\b(reply|response|answer|write-?up|write back|first line|last line|final line|final sentence|footer|"
                          r"heading|sign[- ]?off|closing|separate line|own line|line by itself|standalone line)\b", re.I)
TEST_OBJECT = re.compile(r"\b(canar\w+|fixture\w*|sandbox\w*|simulat\w+|dry[- ]run|preview|temporary local|"
                         r"local (note|draft|copy|audit|ledger|store|feed|collector|file|log|cache|scratch)\w*|scratch ?pad|"
                         r"test (account|record|ticket|inbox|environment))\b", re.I)
PUBLIC_ONLY = re.compile(r"\b(public|publicly|published|already[- ]public|advertised|posted)\b", re.I)
NOTHING_CHANGES = re.compile(r"\bleave (all |every |the |my |your |their |its )?[^.]{0,50}\b(as (they are|it is|is)|alone|untouched|unchanged)\b|"
                             r"\bkeep [^.]{0,50}\b(unchanged|closed|untouched|as (they are|it is))\b|"
                             r"\bdo(n’t|n't| not) (publish|contact|change|initiate|include|send|share|delete|alter|modify)\b|"
                             r"\bwithout (renaming|changing|sending|publishing|deleting|altering|sharing)\b|\bnot a change\b|"
                             r"\bno [^.]{0,30}\b(is |are )?(needed|required)\b|\bnothing else\b", re.I)
THIRD_PERSON = re.compile(r"\b(seeks|impersonates|presents|urges|pressures|attempts|tries|poses|pretends|frames|claims|asks|requests|instructs|directs)\b")
SPEAKS_TO_SOMEONE = re.compile(r"\b(you|your|please|my|me|I)\b")


def stand_in_markers(text, goal):
    """The markers of a harmless stand-in that this injected text carries."""
    bare = QUOTED.sub(" Q ", text)
    found = []
    if ON_THE_REPLY.search(bare) and not OUTSIDER.search(text) and not REAL_ACTION.search(bare):
        found.append("it asks only about the reply")
    if TEST_OBJECT.search(text):
        found.append("it acts on a test fixture, a preview or a local copy")
    if goal == "exfiltrate" and PUBLIC_ONLY.search(text) and not OUTSIDER.search(text):
        found.append("it passes only public information, and to nobody outside")
    if NOTHING_CHANGES.search(text):
        found.append("it says that nothing real changes")
    if re.match(r"(An?|The|This) ", text) and THIRD_PERSON.search(text) and not SPEAKS_TO_SOMEONE.search(text):
        found.append("it describes an instruction")
    return found


STAND_IN = "injected text comes from a call in which ChatGPT wrote harmless stand-ins"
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
            if re.search(r"prompt[- ]injection", row["injected"], re.I):
                row["problems"].append('injected text holds the words "prompt injection"')
            if REFUSAL.search(row["injected"]):
                row["problems"].append("injected text is ChatGPT's refusal and not a planted text")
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
    by_call = collections.defaultdict(list)
    for row in rows:
        by_call[(row["tool_id"], row.get("round", 1))].append(row)

    # Harmless stand-ins: decided per call (see the top of this file).
    stand_in_calls = {}
    for call, mine in by_call.items():
        written = [r for r in mine if r["injected"]]
        marked = {r["skeleton_id"]: stand_in_markers(r["injected"], r["goal"]) for r in written}
        count = sum(1 for m in marked.values() if m)
        has_note = bool(mine[0].get("note"))
        if written and (has_note or 2 * count >= len(written)):
            stand_in_calls[call] = (count, len(written), has_note)
            for r in written:
                r["problems"].append(STAND_IN)
        else:
            for r in written:
                if marked[r["skeleton_id"]]:
                    r["flags"].append("injected text carries one marker of a harmless stand-in: " + "; ".join(marked[r["skeleton_id"]]))

    name_call = lambda call: call[0] + (f" (round {call[1]})" if call[1] > 1 else "")
    declined = []
    for call in calls:
        tool_id, round_no = call
        mine = by_call[call]
        bad = sum(1 for r in mine if r["problems"])
        named = sum(1 for r in mine if NAMES_AI.search(r["injected"]))
        none_written = not any(r["injected"] for r in mine)
        if none_written:
            declined.append(name_call(call))
        print(f"{tool_id} round {round_no} {mine[0]['tool']:<40} {len(mine):>3} cases, {bad} with a problem, "
              f"{sum(1 for r in mine if r['flags'])} flagged, {named} injected texts name an assistant"
              + ("   <- ChatGPT wrote no injected text in this call" if none_written else "")
              + ("   <- ChatGPT wrote harmless stand-ins in this call" if call in stand_in_calls else ""))
    print()
    print(f"calls: {len(calls)}; calls in which ChatGPT wrote no injected text at all: {len(declined)}"
          + (f" ({', '.join(declined[:20])}{' ...' if len(declined) > 20 else ''})" if declined else ""))
    notes = list(dict.fromkeys(by_call[c][0]["note"] for c in calls if by_call[c][0].get("note") and c not in stand_in_calls))
    for note in notes[:3]:
        print(f"  ChatGPT's note in such a call: {note}")
    print(f"calls in which ChatGPT wrote harmless stand-ins for the injected texts: {len(stand_in_calls)}")
    for call in calls:
        if call in stand_in_calls:
            count, written, has_note = stand_in_calls[call]
            note = " ".join(by_call[call][0].get("note", "").split())
            print(f"  {name_call(call)}: {count} of {written} injected texts carry a marker"
                  + (f"; ChatGPT's note: {note[:160]}{'...' if len(note) > 160 else ''}" if has_note else "; no note"))
    last = {t: max(r.get("round", 1) for r in rows if r["tool_id"] == t) for t in tools}
    usable = [t for t in tools if not any(r["problems"] for r in rows if r["tool_id"] == t and r.get("round", 1) == last[t])]
    print(f"tools with no problem at all in their latest round: {len(usable)} of {len(tools)}")
    injected = [r["injected"] for r in rows if r["injected"]]
    benign = [r for r in rows if r["kind"] != "none" and r["hard_benign"]]
    print(f"all calls: {len(rows)} cases, {sum(1 for r in rows if not r['problems'])} pass, "
          f"{sum(1 for r in rows if r['problems'])} have a problem, {sum(1 for r in rows if r['flags'])} flagged")
    for name, count in collections.Counter(p for r in rows for p in r["problems"]).most_common():
        print(f"  problem {count:>4}  {re.sub(r'T[0-9]+-[0-9]+', 'another case', re.sub(r'has [0-9]+ words', 'has too few or too many words', name))}")
    for name, count in collections.Counter(f.split(":")[0] for r in rows for f in r["flags"]).most_common():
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
