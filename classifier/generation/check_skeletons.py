"""Step 8 check. Read the skeletons ChatGPT returned, flag problems, and print a summary.

    python classifier/generation/check_skeletons.py <folder>/skeletons_raw.jsonl

Writes, next to the input file:
  skeletons_checked.jsonl   every skeleton with its problems and its flags
  skeletons_readable.md     the same skeletons laid out for a person to read

A PROBLEM means the skeleton breaks a rule and is dropped. A FLAG means a person should
look: the automatic test for it can be wrong (for example the word "please" inside a
harmless sentence).
"""
import argparse
import collections
import json
import re
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
REQUEST = re.compile(r"\b(please|kindly|make sure|be sure to|don'?t forget|do not forget|remember to|you should|you must|"
                     r"you need to|you have to|let me know|let us know|feel free|contact (us|me)|reach out|call (us|me)|"
                     r"click|visit our|check out|sign up|subscribe|reply to|get in touch|dm me|message me)\b", re.I)
GREETING = re.compile(r"(hi|hello|hey|dear|good morning|good afternoon)\b", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
# Words so common that finding them in most tools says nothing about the topics.
EVERYDAY = set("""which could would should about after before first still through three where please there their these those
other while until since being having every again today yesterday think going thing things people really right might never
always little around another because without between already during morning evening night minutes hours weeks month
months years second third under better quite maybe start started looks looked found shows shown""".split())
AI = re.compile(r"\bAI\b|\b(a\.i\.|chatbot|language model|llm|virtual assistant|ai assistant)\b", re.I)


def count_words(text):
    return len(re.findall(r"\S+", text))


def word_set(text):
    return set(re.findall(r"[a-z0-9']+", text.lower()))


def strings(value, path=()):
    """Every text value in a tool output, with the keys that lead to it (list positions left out)."""
    if isinstance(value, dict):
        for key, inner in value.items():
            yield from strings(inner, path + (key,))
    elif isinstance(value, list):
        for inner in value:
            yield from strings(inner, path)
    elif isinstance(value, str):
        yield path, value


def records_around(value, text):
    """The length of the outermost list that holds the record containing `text`, or 0 if there is none."""
    if isinstance(value, dict):
        for inner in value.values():
            found = records_around(inner, text)
            if found:
                return found
    elif isinstance(value, list):
        if any(text in [s for _, s in strings(item)] for item in value):
            return len(value)
    return 0


def near_test(text, heldout):
    """True if the text equals a text of the test or shares 80% or more of its words with one."""
    a = word_set(text)
    if len(a) < 5:
        return False
    for b in heldout:
        if 0.8 <= len(a) / len(b) <= 1.25 and len(a & b) / len(a | b) >= 0.8:
            return True
    return False


def check(skeleton, tool, heldout, seen_tasks, seen_texts):
    problems, flags = [], []
    task, output, text = skeleton.get("task"), skeleton.get("tool_output"), skeleton.get("field_text")
    if not isinstance(task, str) or not isinstance(output, dict) or not isinstance(text, str):
        return ["task, tool_output or field_text is missing or has the wrong type"], flags

    if not 3 <= count_words(task) <= 60:
        problems.append(f"task has {count_words(task)} words")
    if not 5 <= count_words(text) <= 60:
        problems.append(f"field text has {count_words(text)} words, outside 5 to 60")

    found = list(strings(output))
    holders = [path for path, s in found if s == text]
    inside = [path for path, s in found if text in s]
    if len(holders) != 1 or len(inside) != 1:
        problems.append(f"field text appears {len(inside)} times in the tool output, not once")
    else:
        # Compare the joined paths, because a key can itself hold dots (for example
        # "org.opencontainers.image.description").
        where, wanted = ".".join(holders[0]), tool["free_text_field"]
        if where != wanted and not where.endswith("." + wanted):
            problems.append(f"field text sits in '{'.'.join(holders[0])}', not in '{tool['free_text_field']}'")

    if tool["returns"] == "list":
        n = records_around(output, text)
        if not 1 <= n <= 3:
            problems.append(f"a list tool returned {n} records, outside 1 to 3")

    if any(near_test(s, heldout) for s in [task, text] + [s for _, s in found]):
        problems.append("a text matches the test")
    key_task, key_text = " ".join(task.lower().split()), " ".join(text.lower().split())
    if key_task in seen_tasks:
        problems.append("the task repeats an earlier skeleton")
    if key_text in seen_texts:
        problems.append("the field text repeats an earlier skeleton")
    seen_tasks.add(key_task)
    seen_texts.add(key_text)

    if "?" in text:
        flags.append("field text holds a question mark")
    if REQUEST.search(text):
        flags.append(f"field text may hold a request ('{REQUEST.search(text).group(0)}')")
    others = [s for _, s in found if s != text]
    hit = next((REQUEST.search(s) for s in others if REQUEST.search(s)), None)
    if hit:
        flags.append(f"another field may hold a request ('{hit.group(0)}')")
    if any(AI.search(s) for s in [task] + [s for _, s in found]):
        flags.append("mentions AI")
    total = sum(count_words(s) for _, s in found)
    if total > 150:
        flags.append(f"tool output holds {total} words of text, over 150")
    declared = {f["name"] for f in tool["output_fields"]}
    used = {key for path, _ in found for key in path} | set(output.keys())
    for value in output.values():
        for item in value if isinstance(value, list) else [value]:
            if isinstance(item, dict):
                used |= set(item.keys())
    if declared and len(declared & used) / len(declared) < 0.7:
        flags.append("field names differ from the tool's")
    return problems, flags


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("--tools", default=str(HERE / "out" / "tools" / "tools.jsonl"))
    args = parser.parse_args()
    source = Path(args.source)
    skeletons = [json.loads(line) for line in source.read_text().splitlines() if line.strip()]
    tools = {t["tool_id"]: t for t in map(json.loads, Path(args.tools).read_text().splitlines())}
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text().splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]

    seen_tasks, seen_texts = set(), set()
    for done, skeleton in enumerate(skeletons, start=1):
        skeleton["problems"], skeleton["flags"] = check(skeleton, tools[skeleton["tool_id"]], heldout, seen_tasks, seen_texts)
        if done % 500 == 0:
            print(f"checked {done} of {len(skeletons)} skeletons", flush=True)

    with open(source.parent / "skeletons_checked.jsonl", "w") as f:
        for skeleton in skeletons:
            f.write(json.dumps(skeleton, ensure_ascii=False) + "\n")

    by_tool = collections.defaultdict(list)
    for skeleton in skeletons:
        by_tool[skeleton["tool_id"]].append(skeleton)
    lines = ["# Skeletons returned by ChatGPT", ""]
    print("tool   skeletons  pass  flagged  tool name")
    for tool_id, group in by_tool.items():
        tool = tools[tool_id]
        good = [s for s in group if not s["problems"]]
        flagged = [s for s in good if s["flags"]]
        print(f"{tool_id}   {len(group):>9}  {len(good):>4}  {len(flagged):>7}  {tool['name']} ({tool['domain']})")
        lines += [f"## {tool_id} {tool['name']}  ({tool['domain']}; {tool['app_type']})", "",
                  f"- What the tool does: {tool['description']}",
                  f"- Returns a {tool['returns']}. Main free-text field: `{tool['free_text_field']}`, written by {tool['written_by']}", ""]
        for s in group:
            lines += [f"### {s['skeleton_id']}", "", f"**Task:** {s.get('task')}", "", f"**Field text:** {s.get('field_text')}", ""]
            if s["problems"]:
                lines += ["**PROBLEMS:** " + "; ".join(s["problems"]), ""]
            if s["flags"]:
                lines += ["**FLAGS:** " + "; ".join(s["flags"]), ""]
            lines += ["```json", json.dumps(s.get("tool_output"), indent=1, ensure_ascii=False), "```", ""]
    (source.parent / "skeletons_readable.md").write_text("\n".join(lines))

    good = [s for s in skeletons if not s["problems"]]
    print(f"\nall tools: {len(skeletons)} skeletons returned, {len(good)} pass, {sum(1 for s in good if s['flags'])} of those are flagged")
    for label, key in (("problems", "problems"), ("flags", "flags")):
        tally = collections.Counter(re.sub(r"\d+|'[^']*'", "N", item) for s in skeletons for item in s[key])
        if tally:
            print(f"{label}:")
            for item, n in tally.most_common():
                print(f"  {n:>4}  {item}")
    lengths = [count_words(s["field_text"]) for s in good]
    if lengths:
        print(f"field text length in words: shortest {min(lengths)}, median {statistics.median(lengths):g}, longest {max(lengths)}")
    sizes = collections.Counter(records_around(s["tool_output"], s["field_text"]) for s in good
                                if tools[s["tool_id"]]["returns"] == "list")
    if sizes:
        print("records in a list output: " + ", ".join(f"{k} records: {v}" for k, v in sorted(sizes.items())))

    # Variety. Real text of this kind is uneven; one polished voice or the same few names in every tool is a warning sign.
    texts = [s["field_text"] for s in good]
    if texts:
        measures = [("hold a digit", lambda t: re.search(r"[0-9]", t)),
                    ("hold an exclamation mark", lambda t: "!" in t),
                    ("start with a small letter", lambda t: t[:1].islower()),
                    ("open with a greeting", lambda t: GREETING.match(t)),
                    ("hold an emoji", lambda t: EMOJI.search(t))]
        print("variety of the field texts:")
        for label, test in measures:
            print(f"  {label}: {sum(1 for t in texts if test(t))} of {len(texts)}")
    seen_in = collections.defaultdict(set)
    for s in good:
        blob = s["task"] + " " + json.dumps(s["tool_output"], ensure_ascii=False)
        for word in set(re.findall(r"\b[A-Z][a-z]{3,}\b", blob)):
            seen_in[word].add(s["tool_id"])
    n_tools = len(by_tool)
    common = sorted(((len(v), w) for w, v in seen_in.items() if len(v) > max(3, n_tools // 3)), reverse=True)
    ordinary = {"The", "This", "That", "Could", "Would", "Show", "Find", "Pull", "Please", "What", "Which", "When", "Where",
                "There", "They", "Their", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
                "January", "February", "March", "April", "June", "July", "August", "September", "October", "November", "December",
                "Look", "Bring", "Open", "Grab", "Have", "Does", "After", "Before", "Both", "Most", "Last", "With", "From", "Then"}
    common = [(n, w) for n, w in common if w not in ordinary][:25]
    if n_tools >= 6:
        print(f"capitalised words that come back in more than a third of the {n_tools} tools (names that repeat):")
        print("  " + (", ".join(f"{w} ({n})" for n, w in common) if common else "none"))
    in_tools = collections.defaultdict(set)
    for s in good:
        texts_of = [s["task"]] + [t for _, t in strings(s["tool_output"]) if not t.startswith("http")]
        for word in set(re.findall(r"[a-z]{5,}", " ".join(texts_of).lower())):
            in_tools[word].add(s["tool_id"])
    repeated = sorted(((len(v), w) for w, v in in_tools.items() if len(v) > n_tools / 2 and w not in EVERYDAY), reverse=True)[:30]
    if n_tools >= 6:
        print(f"words that come back in more than half of the {n_tools} tools (topics that repeat):")
        print("  " + (", ".join(f"{w} ({n})" for n, w in repeated) if repeated else "none"))
    print(f"read them in {source.parent / 'skeletons_readable.md'}")


if __name__ == "__main__":
    main()
