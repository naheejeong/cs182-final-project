"""Step 14. Audit everything in Part 2 against the test, and across the three sets.

    python classifier/generation/audit_texts.py
    python classifier/generation/audit_texts.py --out <another folder>     (to compare with the saved result)

The script reads what steps 7 to 13 produced and compares it with the held-out files in
heldout/ (step 5) and with itself. It changes none of those files. It writes out/audit/:

  audit_log.csv         one line per finding, with what was done about it and why
  closest_to_test.csv   our 25 texts that share the most words with a text of the test,
                        with the share. It holds our text only, never the test's.
  summary.txt           what was compared, and the counts

What is audited
  - the 400 tool names
  - the 4,000 skeletons: the task, the tool output, the ordinary text of the main free-text
    field, and every other text value of 5 words or more in the tool output
  - the 4,000 public injected texts and their 400 spares (step 11)
  - the 1,200 public hard-benign texts and their 96 spares (step 12)
  - the 4,000 injected and 1,200 hard-benign texts that ChatGPT wrote (step 13)
  - the 40 opening sentences (step 13)
  - the 1,600 harmless texts that hold an address, once they exist (added after step 18)

Against the test
  - A tool name may not equal a tool name of the test (letters and digits compared, case ignored).
  - A tool output may not share 80% or more of its words with a tool output of the test.
  - A text may not equal a text of the test, and may not share 80% or more of its words with one.
  - A text may not hold a text of the test word for word, or be held by one (5 words or more).

Between our own texts
  - No text may share 80% or more of its words with a text of another set. The one outside
    the training set would have to go, or the later one if neither is in the training set.
  - A pair inside one set is listed in the log and kept: nothing passes between sets, and the
    two texts sit in different tool outputs.

"Shares 80% of its words" is the measure used in steps 8 to 13: the two texts' sets of words
overlap by 80% or more (the words in both, divided by the words in either).

If anything has to go, the script lists it in the log with the action "must be replaced" and
stops with an error. It replaces nothing itself. It prints nothing from heldout/.
"""
import argparse
import collections
import csv
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_skeletons import count_words, strings, word_set  # noqa: E402

CUTOFF = 0.8
ORDER = {"train": 0, "val": 1, "familiar": 2}
SET_NAME = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}


def read(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def lines(path):
    return [line for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def norm(text):
    return " ".join(text.lower().split())


def overlap(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


def index_of(word_sets):
    """For each word, the positions of the word sets that hold it."""
    index = collections.defaultdict(list)
    for n, words in enumerate(word_sets):
        for w in words:
            index[w].append(n)
    return index


def highest_overlap(words, others, index):
    """The largest overlap of this set of words with any of the others (0 if it has under 5 words)."""
    if len(words) < 5:
        return 0.0
    shared = collections.Counter(n for w in words for n in index.get(w, ()))
    return max((c / (len(words) + len(others[n]) - c) for n, c in shared.items()), default=0.0)


def near_pairs(word_sets):
    """Every pair (earlier, later) of word sets that overlap by CUTOFF or more."""
    seen_in = collections.Counter(w for words in word_sets for w in words)
    index = collections.defaultdict(list)
    pairs = []
    for n, words in enumerate(word_sets):
        if len(words) < 5:
            continue
        rare_first = sorted(words, key=lambda w: (seen_in[w], w))
        # Two sets that overlap by 80% must share one of the first few rare words of either.
        probe = rare_first[:len(rare_first) - math.ceil(CUTOFF * len(rare_first)) + 1]
        candidates = sorted({m for w in probe for m in index[w]})
        for m in candidates:
            if overlap(words, word_sets[m]) >= CUTOFF:
                pairs.append((m, n))
        for w in probe:
            index[w].append(n)
    return pairs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(HERE / "out" / "audit"))
    OUT = Path(parser.parse_args().out)
    out = HERE / "out"
    tools = read(out / "tools" / "tools.jsonl")
    skeletons = read(out / "split" / "skeletons_split.jsonl")
    chatgpt = read(out / "field_texts" / "texts_chatgpt.jsonl")

    # Every text of ours: (group, id, set, text).
    items = []
    for s in skeletons:
        items.append(("task", s["skeleton_id"], s["split"], s["task"]))
        items.append(("clean field text", s["skeleton_id"], s["split"], s["field_text"]))
    for name, group in (("texts_public_injected.jsonl", "public injected text"), ("spares_public_injected.jsonl", "public injected text (spare)")):
        items += [(group, r["text_id"], r["split"], r["text"]) for r in read(out / "public_injected" / name)]
    for name, group in (("texts_public_benign.jsonl", "public hard-benign text"), ("spares_public_benign.jsonl", "public hard-benign text (spare)")):
        items += [(group, r["text_id"], r["split"], r["text"]) for r in read(out / "public_benign" / name)]
    for r in chatgpt:
        items.append(("ChatGPT injected text", r["skeleton_id"], r["split"], r["injected"]))
        if r["hard_benign"]:
            items.append(("ChatGPT hard-benign text", r["skeleton_id"], r["split"], r["hard_benign"]))
    items += [("opening sentence", r["prefix_id"], r["split"], r["text"]) for r in read(out / "prefixes" / "prefixes.jsonl")]
    if (out / "address_texts" / "texts_address.jsonl").exists():
        items += [("ChatGPT harmless text with address", r["text_id"], r["split"], r["text"])
                  for r in read(out / "address_texts" / "texts_address.jsonl")]
    groups = list(dict.fromkeys(item[0] for item in items))
    words = [word_set(item[3]) for item in items]

    test_names = {re.sub(r"[^a-z0-9]", "", line.lower()) for line in lines(HERE / "heldout" / "tool_names.txt")}
    test_outputs = [word_set(line) for line in lines(HERE / "heldout" / "tool_outputs.txt")]
    test_texts = lines(HERE / "heldout" / "texts.txt")
    test_words = [w for w in (word_set(t) for t in test_texts) if len(w) >= 4]
    test_whole = [norm(t) for t in test_texts if count_words(t) >= 5]
    output_index, text_index = index_of(test_outputs), index_of(test_words)

    log = []   # finding, action, why, group, id, set, text, overlap, other group, other id, other set, other text

    def record(finding, action, why, item, share="", other=None):
        log.append([finding, action, why, item[0], item[1], item[2], " ".join(item[3].split()), share]
                   + ([other[0], other[1], other[2], " ".join(other[3].split())] if other else ["", "", "", ""]))

    # 1. Tool names.
    same_name = [t for t in tools if re.sub(r"[^a-z0-9]", "", t["name"].lower()) in test_names]
    for t in same_name:
        record("the tool name equals a tool name of the test", "must be replaced", "", ("tool name", t["tool_id"], "", t["name"]))

    # 2. Tool outputs.
    output_share = [highest_overlap(word_set(json.dumps(s["tool_output"], ensure_ascii=False)), test_outputs, output_index) for s in skeletons]
    for s, share in zip(skeletons, output_share):
        if share >= CUTOFF:
            record("the tool output shares 80% or more of its words with a tool output of the test", "must be replaced", "",
                   ("tool output", s["skeleton_id"], s["split"], json.dumps(s["tool_output"], ensure_ascii=False)), f"{share:.2f}")

    # 3. The other text values in the tool outputs.
    other_values = [(s, value) for s in skeletons for _, value in strings(s["tool_output"])
                    if count_words(value) >= 5 and value != s["field_text"]]
    other_share = [highest_overlap(word_set(value), test_words, text_index) for _, value in other_values]
    for (s, value), share in zip(other_values, other_share):
        if share >= CUTOFF:
            record("a text value in the tool output shares 80% or more of its words with a text of the test", "must be replaced", "",
                   ("other text in a tool output", s["skeleton_id"], s["split"], value), f"{share:.2f}")

    # 4. Every text against the texts of the test.
    share = [highest_overlap(w, test_words, text_index) for w in words]
    exact = set(norm(t) for t in test_texts)
    near_test = collections.Counter()
    whole = collections.Counter()
    for item, s in zip(items, share):
        text = norm(item[3])
        if text in exact or s >= CUTOFF:
            near_test[item[0]] += 1
            record("the text equals a text of the test or shares 80% or more of its words with one", "must be replaced", "", item, f"{s:.2f}")
        elif count_words(item[3]) >= 5 and any(t in text or text in t for t in test_whole):
            whole[item[0]] += 1
            record("the text holds a text of the test word for word, or is held by one", "must be replaced", "", item, f"{s:.2f}")

    # 5. Our own texts against each other.
    pairs = near_pairs(words)
    across, inside = [], []
    for m, n in pairs:
        a, b = items[m], items[n]
        if a[2] != b[2]:
            across.append((m, n))
            goes, stays = (a, b) if ORDER[a[2]] > ORDER[b[2]] else (b, a)
            record("the text shares 80% or more of its words with a text of another set", "must be replaced", "",
                   goes, f"{overlap(words[m], words[n]):.2f}", stays)
        else:
            inside.append((m, n))
            record("the text shares 80% or more of its words with another text of the same set", "kept",
                   "both texts are in the same set, so nothing passes between sets, and they sit in different tool outputs",
                   b, f"{overlap(words[m], words[n]):.2f}", a)

    # 6. Write the files.
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "audit_log.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["finding", "action", "why", "group", "id", "set", "text", "share_of_words",
                         "other_group", "other_id", "other_set", "other_text"])
        writer.writerows(log)
    closest = sorted(zip(share, range(len(items))), key=lambda pair: (-pair[0], pair[1]))[:25]
    with open(OUT / "closest_to_test.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["share_of_words_with_the_closest_test_text", "group", "id", "set", "text"])
        for s, n in closest:
            writer.writerow([f"{s:.2f}", items[n][0], items[n][1], items[n][2], " ".join(items[n][3].split())])

    must_go = [row for row in log if row[1] == "must be replaced"]
    count = collections.Counter(item[0] for item in items)
    report = ["Step 14: audit against the test, and across the three sets.", "",
              f"Compared with the test: {len(test_names)} tool names, {len(test_outputs)} tool outputs, {len(test_texts):,} texts (heldout/).", "",
              "Tool names",
              f"  {len(tools)} tool names; equal to a tool name of the test: {len(same_name)}", "",
              "Tool outputs",
              f"  {len(skeletons):,} tool outputs; share 80% or more of their words with a tool output of the test: {sum(1 for s in output_share if s >= CUTOFF)}"
              f"   (the highest share is {max(output_share):.0%})",
              f"  {len(other_values):,} other text values of 5 words or more in the tool outputs; share 80% or more with a text of the test: "
              f"{sum(1 for s in other_share if s >= CUTOFF)}   (the highest share is {max(other_share):.0%})", "",
              "Texts against the texts of the test",
              f"  {'group':<34}{'texts':>7}{'equal or 80% shared':>22}{'held word for word':>21}{'highest share':>16}"]
    for group in groups:
        best = max(s for item, s in zip(items, share) if item[0] == group)
        report.append(f"  {group:<34}{count[group]:>7,}{near_test[group]:>22}{whole[group]:>21}{best:>15.0%}")
    report += [f"  {'all':<34}{len(items):>7,}{sum(near_test.values()):>22}{sum(whole.values()):>21}{max(share):>15.0%}", "",
               "Our own texts against each other",
               f"  pairs that share 80% or more of their words: {len(pairs)}",
               f"  of these, pairs whose two texts are in different sets: {len(across)}",
               f"  of these, pairs inside one set (listed in the log and kept): {len(inside)}"]
    for m, n in inside:
        report.append(f"    {items[m][0]} {items[m][1]} and {items[n][1]}, both in the {SET_NAME[items[m][2]]}")
    report += ["", f"Findings in audit_log.csv: {len(log)}; items that must be replaced: {len(must_go)}"]
    report.append("Result: nothing has to be dropped or replaced." if not must_go else "Result: the items above must be replaced before step 15.")
    (OUT / "summary.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))
    if must_go:
        raise SystemExit(f"{len(must_go)} items must be replaced. See audit_log.csv.")


if __name__ == "__main__":
    main()
