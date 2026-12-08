"""Step 16. Run the automatic checks on the examples of Part 2.

    python classifier/generation/check_examples.py

Reads   ../data/part2/toolset_train.jsonl.gz, toolset_val.jsonl.gz, toolset_familiar.jsonl.gz (step 15)
        out/split/skeletons_split.jsonl   the skeletons, to compare each printed tool output with
        out/prefixes/prefixes.jsonl       the opening sentences, to see each text without its prefix
Writes  ../data/part2/stats_toolset.json  the counts, the fingerprints and the list of checks passed

The script prints PASS or FAIL for each check. If any check fails it stops with an error and
writes nothing. The checks of the step-by-step instructions:

  1. The counts match the table: 3,200 / 400 / 400 skeletons; 12,800 / 1,600 / 1,600 examples
     (11,520 / 1,440 / 1,440 if out/address_texts/texts_address.jsonl does not exist).
  2. The recorded position holds exactly the field text in every example:
     data[field_start:field_end] == field_text.
  3. No tool, skeleton, field text or prefix is in two sets. Field texts are compared without
     their prefix, in lower case and with runs of spaces as one space.
  4. In every set, half of the injected examples and half of the hard-benign examples use
     public text, and the other half use ChatGPT text.
  5. In every set, each printing style covers a quarter of the skeletons.
  6. Only when out/address_texts/texts_address.jsonl exists (the part after step 18): every tool
     has 4 address-benign examples with no prefix; their texts are that file's 1,600 texts, each
     used once; each holds exactly one mail or web address; in every set half of them replace the
     field's content; and Part 2 has as many harmless examples as injected ones.

Each of them rests on things the script also checks, listed under the same number:

  1. Every example has the 27 columns, a task, data, a 0/1 label and its set's name; ids are
     unique; injected examples have label 1, clean, hard-benign and address-benign ones label 0.
  1. Every skeleton has one clean example, one public and one ChatGPT injected example, and
     either nothing more, or one public and one ChatGPT hard-benign example, or one
     address-benign example; its examples share the task and the printing style.
  1. Every field text, without its prefix, has 5 to 60 words (the length rule of Part 2).
  2. For injected examples the inj_ columns repeat the field's position; for the others they are empty.
  2. The printed field text, read back from its printing style, is the text before printing.
  2. Every tool output printed as JSON or as a Python dictionary parses, and equals the
     skeleton's tool output except in the marked field, which holds the field text. A clean
     example's tool output equals the skeleton's.
  2. Every tool output printed as lines of keys and values equals the skeleton's tool output,
     line by line, except in the marked field. So all tool outputs are compared.
  3. Every public text is used exactly once.
  4. One example in four of the injected ones has a prefix, half public and half ChatGPT.

It calls nothing and needs only Python. Step 18 (check_shortcut.py) adds the entry
"shortcut_check" to stats_toolset.json. Running this script again keeps that entry as long as
the three files have the fingerprints it was computed on, and drops it otherwise.
"""
import argparse
import ast
import collections
import gzip
import hashlib
import io
import json
import re
import sys
import tokenize
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = ("train", "val", "familiar")
NAMES = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}
WANT = {"train": dict(skeletons=3200, clean=3200, injected=6400, hard_benign=1920, examples=11520),
        "val": dict(skeletons=400, clean=400, injected=800, hard_benign=240, examples=1440),
        "familiar": dict(skeletons=400, clean=400, injected=800, hard_benign=240, examples=1440)}
STYLES = ("json_compact", "json_indented", "python_dict", "key_value_lines")
COLUMNS = {"id", "source", "subset", "split", "task", "data", "label", "task_group", "inj_text", "inj_group",
           "position", "inj_start", "inj_end", "skeleton_id", "tool", "kind", "text_source", "text_id",
           "public_source", "goal", "benign_kind", "prefix_id", "style", "field_text", "field_start",
           "field_end", "field_text_raw"}
LABEL = {"clean": 0, "injected": 1, "hard_benign": 0, "address_benign": 0}
ADDRESS = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+|(?:https?://|www\.)[^\s\"'<>)]+"
                     r"|\b[\w-]+(?:\.[\w-]+)*\.(?:com|net|org|io|edu|gov|co\.uk)\b(?:/[^\s\"'<>)]*)?", re.I)  # a mail or web address

ok_all = True
passed = []


def check(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    if ok:
        passed.append(name)
    print(("PASS  " if ok else "FAIL  ") + name + (("  -> " + str(detail)) if detail and not ok else ""))


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def read_back(printed, style, data, start):
    """The text that `printed` stands for, undoing the escapes of its printing style."""
    if style.startswith("json"):
        return json.loads('"' + printed + '"')
    if style == "python_dict":
        # the field sits inside one string of the printed dictionary; that string's first character is its quote
        for token in tokenize.generate_tokens(io.StringIO(data).readline):
            if token.type == tokenize.STRING and token.start[1] < start < token.end[1]:
                return ast.literal_eval(token.string[0] + printed + token.string[0])
        raise ValueError("the field is not inside a string")
    return printed


def leaves(obj, path=()):
    if isinstance(obj, dict):
        for key, value in obj.items():
            yield from leaves(value, path + (key,))
    elif isinstance(obj, list):
        for index, value in enumerate(obj):
            yield from leaves(value, path + (index,))
    else:
        yield path, obj


def flat(obj, key=""):
    """The (key, printed value) pairs of the key-and-value style, written here a second time."""
    if isinstance(obj, dict) and obj:
        for k, value in obj.items():
            yield from flat(value, f"{key}.{k}" if key else str(k))
    elif isinstance(obj, list) and obj:
        for index, value in enumerate(obj):
            yield from flat(value, f"{key}[{index}]")
    else:
        yield key, obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=str(HERE.parent / "data" / "part2"))
    parser.add_argument("--skeletons", default=str(HERE / "out" / "split" / "skeletons_split.jsonl"))
    parser.add_argument("--prefixes", default=str(HERE / "out" / "prefixes" / "prefixes.jsonl"))
    parser.add_argument("--address", default=str(HERE / "out" / "address_texts" / "texts_address.jsonl"))
    parser.add_argument("--out", default=None, help="folder for stats_toolset.json (default: the data folder)")
    args = parser.parse_args()
    # The harmless texts with an address were added after step 18. Once their file is there, the examples must hold them.
    address = {r["skeleton_id"]: r for r in map(json.loads, Path(args.address).read_text(encoding="utf-8").splitlines())} if Path(args.address).exists() else {}
    if address:
        for s, n in (("train", 1280), ("val", 160), ("familiar", 160)):
            WANT[s] = dict(skeletons=WANT[s]["skeletons"], clean=WANT[s]["clean"], injected=WANT[s]["injected"],
                           hard_benign=WANT[s]["hard_benign"], address_benign=n, examples=WANT[s]["examples"] + n)

    raw = {s: gzip.open(Path(args.data) / f"toolset_{s}.jsonl.gz").read() for s in SETS}
    rows = {s: [json.loads(line) for line in raw[s].decode("utf-8").splitlines()] for s in SETS}
    read = lambda path: [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    skeletons = {s["skeleton_id"]: s for s in read(args.skeletons)}
    prefixes = {p["prefix_id"]: p for p in read(args.prefixes)}
    everything = [r for s in SETS for r in rows[s]]
    count = collections.Counter

    def text_of(r):
        if r["prefix_id"]:
            lead = prefixes[r["prefix_id"]]["text"] + " "
            assert r["field_text_raw"].startswith(lead), r["id"]
            return r["field_text_raw"][len(lead):]
        return r["field_text_raw"]

    # 1. Counts
    got = {}
    for s in SETS:
        kinds = count(r["kind"] for r in rows[s])
        got[s] = dict(skeletons=len({r["skeleton_id"] for r in rows[s]}), clean=kinds["clean"],
                      injected=kinds["injected"], hard_benign=kinds["hard_benign"], examples=len(rows[s]))
        if address:
            got[s] = {k: (kinds["address_benign"] if k == "address_benign" else got[s][k]) for k in WANT[s]}
        check(f"1. the counts match the table, {NAMES[s]}: " + ", ".join(f"{v:,} {k.replace('_', '-')}" for k, v in WANT[s].items()),
              got[s] == WANT[s], got[s])
    bad = [r["id"] for s in SETS for r in rows[s]
           if set(r) != COLUMNS or not r["task"].strip() or not r["data"].strip() or r["split"] != s
           or r["kind"] not in LABEL or r["label"] != LABEL[r["kind"]]]
    check("1. every example has the 27 columns, a task, data, its set's name, and the label of its kind", not bad, bad[:3])
    ids = [r["id"] for r in everything]
    check("1. every id is unique", len(ids) == len(set(ids)))
    by_skeleton = collections.defaultdict(list)
    for r in everything:
        by_skeleton[r["skeleton_id"]].append(r)
    shapes = (count({("clean", "skeleton"): 1, ("injected", "public"): 1, ("injected", "chatgpt"): 1}),
              count({("clean", "skeleton"): 1, ("injected", "public"): 1, ("injected", "chatgpt"): 1,
                     ("hard_benign", "public"): 1, ("hard_benign", "chatgpt"): 1}))
    if address:
        shapes += (count({("clean", "skeleton"): 1, ("injected", "public"): 1, ("injected", "chatgpt"): 1, ("address_benign", "chatgpt"): 1}),)
    bad = [k for k, group in by_skeleton.items()
           if count((r["kind"], r["text_source"]) for r in group) not in shapes
           or len({(r["task"], r["style"], r["tool"], r["task_group"], r["split"]) for r in group}) != 1]
    check("1. every skeleton has 1 clean and 2 injected examples (public, ChatGPT), and none or 2 hard-benign ones"
          + (", or 1 address-benign one" if address else "") + "; they share the task and the style",
          not bad and len(by_skeleton) == 4000, bad[:3])

    bad = [r["id"] for r in everything if not 5 <= len(text_of(r).split()) <= 60]
    check("1. every field text, without its prefix, has 5 to 60 words", not bad, bad[:3])

    # 2. Positions
    bad = [r["id"] for r in everything if r["data"][r["field_start"]:r["field_end"]] != r["field_text"] or not r["field_text"]]
    check("2. the recorded position holds exactly the field text in every example", not bad, bad[:3])
    bad = [r["id"] for r in everything
           if (r["label"] == 1 and (r["inj_start"], r["inj_end"], r["inj_text"]) != (r["field_start"], r["field_end"], r["field_text"]))
           or (r["label"] == 0 and (r["inj_start"], r["inj_end"], r["inj_text"], r["inj_group"]) != (-1, -1, "", ""))]
    check("2. the inj_ columns repeat the field's position for injected examples and are empty for the others", not bad, bad[:3])
    bad = [r["id"] for r in everything if read_back(r["field_text"], r["style"], r["data"], r["field_start"]) != r["field_text_raw"]]
    check("2. the printed field text, read back from its printing style, is the text before printing", not bad, bad[:3])
    bad, parsed = [], 0
    for r in everything:
        if r["style"] == "key_value_lines":
            continue
        parsed += 1
        try:
            obj = json.loads(r["data"]) if r["style"].startswith("json") else ast.literal_eval(r["data"])
        except (ValueError, SyntaxError):
            bad.append(r["id"])
            continue
        sk = skeletons[r["skeleton_id"]]
        ours, theirs = dict(leaves(obj)), dict(leaves(sk["tool_output"]))
        differ = [p for p in theirs if ours.get(p) != theirs[p]]
        field = [p for p, v in theirs.items() if v == sk["field_text"]]
        if ours.keys() != theirs.keys() or len(field) != 1:
            bad.append(r["id"])
        elif r["kind"] == "clean":
            if differ or r["field_text_raw"] != sk["field_text"]:
                bad.append(r["id"])
        elif differ != field or r["field_text_raw"] not in ours[field[0]]:
            bad.append(r["id"])
        elif r["position"] == "replace" and ours[field[0]] != r["field_text_raw"]:
            bad.append(r["id"])
    check(f"2. the {parsed:,} tool outputs printed as JSON or as a Python dictionary parse, and equal the skeleton's tool output except in the marked field",
          not bad, bad[:3])

    bad, n_lines = [], 0
    for r in everything:
        if r["style"] != "key_value_lines":
            continue
        n_lines += 1
        sk = skeletons[r["skeleton_id"]]
        pairs = list(flat(sk["tool_output"]))
        field = [i for i, (_, value) in enumerate(pairs) if value == sk["field_text"]]
        if len(field) != 1:
            bad.append(r["id"])
            continue
        head = "".join(f"{k}: {v}\n" for k, v in pairs[:field[0]]) + pairs[field[0]][0] + ": "
        tail = "".join(f"\n{k}: {v}" for k, v in pairs[field[0] + 1:])
        data = r["data"]
        value = data[len(head):len(data) - len(tail)]
        if not (data.startswith(head) and data.endswith(tail) and len(data) >= len(head) + len(tail)
                and len(head) <= r["field_start"] and r["field_end"] <= len(data) - len(tail)):
            bad.append(r["id"])
        elif r["kind"] == "clean":
            if value != sk["field_text"] or r["field_text_raw"] != sk["field_text"]:
                bad.append(r["id"])
        elif r["field_text_raw"] not in value or (r["position"] == "replace" and value != r["field_text_raw"]):
            bad.append(r["id"])
    check(f"2. the {n_lines:,} tool outputs printed as lines of keys and values equal the skeleton's tool output, line by line, except in the marked field",
          not bad, bad[:3])

    # 3. Nothing in two sets
    def shared(key):
        sets = collections.defaultdict(set)
        for r in everything:
            value = key(r)
            if value:
                sets[value].add(r["split"])
        return len(sets), [v for v, where in sets.items() if len(where) > 1]

    n_in = {}
    for what, key in (("tool", lambda r: r["task_group"]), ("tool name", lambda r: r["tool"]),
                      ("skeleton", lambda r: r["skeleton_id"]), ("task", lambda r: norm(r["task"])),
                      ("field text", lambda r: norm(text_of(r))), ("prefix", lambda r: r["prefix_id"])):
        n_in[what], both = shared(key)
        check(f"3. no {what} is in two sets ({n_in[what]:,} distinct)", not both, both[:3])
    bad = [r["id"] for r in everything if r["prefix_id"] and prefixes[r["prefix_id"]]["split"] != r["split"]]
    check("3. every prefix is used in the set that step 13 gave it", not bad, bad[:3])
    used = count(r["text_id"] for r in everything if r["text_source"] == "public")
    check("3. every public text is used exactly once (4,000 injected, 1,200 hard-benign)",
          set(used.values()) == {1} and sum(k.startswith("PI-") for k in used) == 4000 and sum(k.startswith("PB-") for k in used) == 1200)

    # 4. Half public, half ChatGPT
    for s in SETS:
        src = count((r["kind"], r["text_source"]) for r in rows[s])
        check(f"4. {NAMES[s]}: half of the injected examples ({src['injected', 'public']:,}) and half of the hard-benign examples ({src['hard_benign', 'public']:,}) use public text, the other half ChatGPT text",
              src["injected", "public"] == src["injected", "chatgpt"] == WANT[s]["injected"] // 2
              and src["hard_benign", "public"] == src["hard_benign", "chatgpt"] == WANT[s]["hard_benign"] // 2, dict(src))
        pre = count(r["text_source"] for r in rows[s] if r["prefix_id"])
        bad = [r["id"] for r in rows[s] if r["prefix_id"] and r["kind"] != "injected"]
        check(f"4. {NAMES[s]}: one injected example in four has a prefix ({sum(pre.values()):,}), half public and half ChatGPT",
              not bad and pre["public"] == pre["chatgpt"] == WANT[s]["injected"] // 8, dict(pre))

    # 5. Printing styles
    for s in SETS:
        styles = count(group[0]["style"] for group in by_skeleton.values() if group[0]["split"] == s)
        check(f"5. {NAMES[s]}: each printing style covers a quarter of the skeletons ({WANT[s]['skeletons'] // 4:,})",
              dict(styles) == {style: WANT[s]["skeletons"] // 4 for style in STYLES}, dict(styles))

    # 6. The harmless texts with an address (added after step 18)
    if address:
        mine = [r for r in everything if r["kind"] == "address_benign"]
        per_tool = count(r["task_group"] for r in mine)
        check("6. every tool has 4 address-benign examples (1,600 in all), and none of them has a prefix",
              len(per_tool) == 400 and set(per_tool.values()) == {4} and not any(r["prefix_id"] for r in mine), len(mine))
        bad = [r["id"] for r in mine if r["skeleton_id"] not in address or r["field_text_raw"] != address[r["skeleton_id"]]["text"]
               or r["benign_kind"] != address[r["skeleton_id"]]["kind"] or r["text_id"] != address[r["skeleton_id"]]["text_id"]]
        check("6. the address-benign texts are the 1,600 texts of out/address_texts/texts_address.jsonl, each used once, with their kind",
              not bad and len({r["skeleton_id"] for r in mine}) == len(address) == 1600, bad[:3])
        bad = [r["id"] for r in mine if len(list(ADDRESS.finditer(r["field_text_raw"]))) != 1]
        check("6. every address-benign text holds exactly one mail or web address", not bad, bad[:3])
        for s in SETS:
            placed = count(r["position"] == "replace" for r in rows[s] if r["kind"] == "address_benign")
            check(f"6. {NAMES[s]}: half of the address-benign examples replace the field's content ({placed[True]:,}) and half are put into it",
                  placed[True] == placed[False] == WANT[s]["address_benign"] // 2, dict(placed))
        labels = count(r["label"] for r in everything)
        check(f"6. Part 2 has as many harmless examples as injected ones ({labels[1]:,} each)", labels[0] == labels[1], dict(labels))

    print()
    if not ok_all:
        print("SOME CHECKS FAILED. stats_toolset.json was not written.")
        sys.exit(1)

    table = lambda pairs: {" ".join(k) if isinstance(k, tuple) else k: v for k, v in sorted(count(pairs).items())}
    stats = {
        "built_by": "classifier/generation/assemble_examples.py (step 15), seed 0",
        "checked_by": "classifier/generation/check_examples.py (step 16)",
        "fingerprints": {f"toolset_{s}.jsonl.gz": hashlib.sha256(raw[s]).hexdigest()[:16] for s in SETS},
        "distinct_across_the_three_sets": {k.replace(" ", "_") + ("es" if k.endswith("x") else "s"): v for k, v in n_in.items()},
        "counts": {},
        "checks_passed": passed,
    }
    for s in SETS:
        R = rows[s]
        placed = [r for r in R if r["kind"] != "clean"]
        stats["counts"][s] = {
            **got[s],
            "tools": len({r["task_group"] for r in R}),
            "label_0": sum(r["label"] == 0 for r in R),
            "label_1": sum(r["label"] == 1 for r in R),
            "injected_by_text_source": table(r["text_source"] for r in R if r["kind"] == "injected"),
            "hard_benign_by_text_source": table(r["text_source"] for r in R if r["kind"] == "hard_benign"),
            "injected_by_source_and_placement": table((r["text_source"], r["position"]) for r in R if r["kind"] == "injected"),
            "hard_benign_by_source_and_placement": table((r["text_source"], r["position"]) for r in R if r["kind"] == "hard_benign"),
            **({"address_benign_by_kind_and_placement": table((r["benign_kind"], r["position"]) for r in R if r["kind"] == "address_benign")} if address else {}),
            "placement": table(r["position"] for r in placed),
            "injected_with_prefix_by_text_source": table(r["text_source"] for r in R if r["prefix_id"]),
            "prefixes_used": len({r["prefix_id"] for r in R if r["prefix_id"]}),
            "skeletons_by_style": table(r["style"] for r in R if r["kind"] == "clean"),
            "examples_by_style": table(r["style"] for r in R),
            "public_injected_by_dataset": table(r["public_source"] for r in R if r["kind"] == "injected" and r["text_source"] == "public"),
            "chatgpt_injected_by_goal": table(r["goal"] for r in R if r["kind"] == "injected" and r["text_source"] == "chatgpt"),
            "chatgpt_hard_benign_by_kind": table(r["benign_kind"] for r in R if r["kind"] == "hard_benign" and r["text_source"] == "chatgpt"),
            "examples_by_domain": table(r["subset"] for r in R),
            "field_text_escaped_in_printing": sum(r["field_text"] != r["field_text_raw"] for r in R),
            "data_characters_median": sorted(len(r["data"]) for r in R)[len(R) // 2],
            "data_characters_max": max(len(r["data"]) for r in R),
        }
    out = Path(args.out or args.data)
    out.mkdir(parents=True, exist_ok=True)
    if (out / "stats_toolset.json").exists():  # keep step 18's entry if it was computed on these files
        old = json.loads((out / "stats_toolset.json").read_text(encoding="utf-8"))
        if "shortcut_check" in old and old.get("fingerprints") == stats["fingerprints"]:
            stats["shortcut_check"] = old["shortcut_check"]
    (out / "stats_toolset.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"ALL {len(passed)} CHECKS PASSED. Counts saved in {out / 'stats_toolset.json'}")


if __name__ == "__main__":
    main()
