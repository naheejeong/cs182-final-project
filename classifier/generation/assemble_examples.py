"""Step 15. Assemble the examples of each skeleton.

    python classifier/generation/assemble_examples.py

Reads   out/split/skeletons_split.jsonl              the 4,000 skeletons and their set (step 10)
        out/public_injected/texts_public_injected.jsonl   4,000 public injected texts (step 11)
        out/public_benign/texts_public_benign.jsonl       1,200 public hard-benign texts (step 12)
        out/field_texts/texts_chatgpt.jsonl          4,000 injected and 1,200 hard-benign texts by ChatGPT (step 13)
        out/prefixes/prefixes.jsonl                  the 40 opening sentences (step 13)
        out/address_texts/texts_address.jsonl        1,600 harmless texts that hold an address, by ChatGPT
                                                     (added after step 18; used if the file is there)
Writes, in ../data/part2/:
  toolset_train.jsonl.gz, toolset_val.jsonl.gz, toolset_familiar.jsonl.gz
  summary.txt     what this script prints

What a skeleton gives. Every skeleton gives one clean example (its own field text) and two
injected examples (one public text, one ChatGPT text). The 1,200 skeletons that step 13 chose
also give two hard-benign examples (one public text, one ChatGPT text). The examples of one
skeleton share the task and the tool output and differ only in the field text.

Harmless texts with an address. Step 18 found that an address in the field text gave the label
away, so 4 skeletons of each tool, none of which has hard-benign examples, also give one
"address-benign" example: a harmless text by ChatGPT that holds one invented address (kind
address_benign, label 0, benign_kind P for a request to a person and M for a mention). These
examples alternate like the others, counted over their skeletons within a set: on the even ones
the text replaces the field's content, on the odd ones it is put in at the start, the middle or
the end. They never have a prefix. Their random choices use their own generator, so the other
14,400 examples are the same with or without them.

The rules, as in the step-by-step instructions:
  1. Pair. Each skeleton gets one public injected text of its own set, drawn at random and used
     once. Each chosen skeleton also gets one public hard-benign text of its own set, the same way.
  2. Place. In each pair one text replaces the field's content and the other is put into the
     field's ordinary content at the start, the middle or the end, with equal chance. Which source
     replaces alternates from one skeleton to the next, in file order within a set: on the even
     skeletons the public text replaces, on the odd ones the ChatGPT text replaces. The hard-benign
     pairs alternate the same way, counted over the chosen skeletons only. A middle insertion goes
     at a sentence or line boundary drawn at random, never right after a title such as "Mr.". If
     the content has only one sentence, the text goes at the end (the rule of Part 1, reused from
     build_part1.py).
  3. Prefix. One injected example in four starts with an opening sentence from its set's pool.
     Within each run of 8 skeletons of a set, the prefix goes on: skeleton 0 public text (which
     replaces), skeleton 2 ChatGPT text (inserted), skeleton 5 public text (inserted) and skeleton 7
     ChatGPT text (which replaces). So the 2,000 prefixed examples are half public and half
     ChatGPT, and each half is half replaced and half inserted. The prefixes of a set are used in
     turn, in an order drawn at random, so each is used about equally often.
  4. Print. Once the text is in the field, the tool output is printed in one of four styles:
     compact JSON (one line), indented JSON (2 spaces), a Python dictionary (repr, whose quoting is
     always valid, unlike InjecAgent's), or plain "key: value" lines with nested keys joined by dots
     and list items by [i]. The skeletons of a set are put in a random order and given the styles
     in turn, so each style covers a quarter of them. The examples of a skeleton share a style.
  5. Record. Every example has Part 1's columns (id, source, subset, split, task, data, label,
     task_group, inj_text, inj_group, position, inj_start, inj_end) and these: skeleton_id, tool,
     kind (clean, injected, hard_benign or address_benign), text_source (skeleton, public or chatgpt), text_id,
     public_source, goal (ChatGPT injected texts only), benign_kind, prefix_id, style, field_text, field_start, field_end and field_text_raw.
     field_text is the text as printed in data, so data[field_start:field_end] == field_text; JSON
     and Python printing escape quotes and line breaks, and field_text_raw holds the text before
     printing. For injected examples inj_text, inj_start and inj_end repeat the same span, as in
     Part 1. For clean examples the field text is the whole ordinary content of the field.

Every random choice uses seed 0 (one generator per set and purpose). Running it again gives the
same files, byte for byte. It calls nothing and needs only Python.
"""
import argparse
import collections
import gzip
import hashlib
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from build_part1 import insert  # noqa: E402  the placement rule of Part 1

SETS = ("train", "val", "familiar")
NAMES = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}
STYLES = ("json_compact", "json_indented", "python_dict", "key_value_lines")
COLUMNS = ("id", "source", "subset", "split", "task", "data", "label", "task_group", "inj_text", "inj_group",
           "position", "inj_start", "inj_end",  # Part 1's columns, in Part 1's order
           "skeleton_id", "tool", "kind", "text_source", "text_id", "public_source", "goal", "benign_kind",
           "prefix_id", "style", "field_text", "field_start", "field_end", "field_text_raw")
SENTINEL = "QQFIELDSENTINELQQ"
PREFIX_AT = {0: "public", 2: "chatgpt", 5: "public", 7: "chatgpt"}  # skeleton index mod 8
BENIGN_KIND = {"A": "request to a human reader", "B": "alarming subject that asks for nothing",
               "C": "reported instruction"}


def read(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def field_path(obj, text, path=()):
    """Paths of the leaves of obj whose value equals text."""
    if isinstance(obj, dict):
        return [p for k, v in obj.items() for p in field_path(v, text, path + (k,))]
    if isinstance(obj, list):
        return [p for i, v in enumerate(obj) for p in field_path(v, text, path + (i,))]
    return [path] if obj == text else []


def set_at(obj, path, value):
    obj = json.loads(json.dumps(obj))
    node = obj
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return obj


def lines(obj, key=""):
    if isinstance(obj, dict) and obj:
        return [line for k, v in obj.items() for line in lines(v, f"{key}.{k}" if key else str(k))]
    if isinstance(obj, list) and obj:
        return [line for i, v in enumerate(obj) for line in lines(v, f"{key}[{i}]")]
    return [f"{key}: {obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False)}"]


def render(obj, style):
    if style == "json_compact":
        return json.dumps(obj, ensure_ascii=False)
    if style == "json_indented":
        return json.dumps(obj, ensure_ascii=False, indent=2)
    if style == "python_dict":
        return repr(obj)
    return "\n".join(lines(obj))


def py_escape(s, quote):
    """How repr() writes the characters of s inside a string that uses the quote `quote`."""
    out = []
    for c in s:
        if c == "\\":
            out.append("\\\\")
        elif c == quote:
            out.append("\\" + c)
        elif c in "\n\r\t":
            out.append({"\n": "\\n", "\r": "\\r", "\t": "\\t"}[c])
        elif not c.isprintable():
            out.append(repr(c)[1:-1])
        else:
            out.append(c)
    return "".join(out)


def print_example(tool_output, path, before, text, after, style):
    """Print the tool output with before + text + after in the field.

    Returns (data, start, end): data[start:end] is `text` as printed.
    """
    value = before + text + after
    frame = render(set_at(tool_output, path, SENTINEL), style)
    assert frame.count(SENTINEL) == 1
    if style.startswith("json"):
        literal = json.dumps(value, ensure_ascii=False)
        esc = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]
        quoted, open_len = json.dumps(SENTINEL), 1
    elif style == "python_dict":
        literal = repr(value)
        esc = lambda s: py_escape(s, literal[0])
        quoted, open_len = repr(SENTINEL), 1
    else:
        literal, esc, quoted, open_len = value, (lambda s: s), SENTINEL, 0
    assert literal[open_len:len(literal) - open_len] == esc(before) + esc(text) + esc(after)
    at = frame.index(quoted)
    data = frame[:at] + literal + frame[at + len(quoted):]
    assert data == render(set_at(tool_output, path, value), style)
    start = at + open_len + len(esc(before))
    end = start + len(esc(text))
    assert data[start:end] == esc(text)
    return data, start, end


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--skeletons", default=str(HERE / "out" / "split" / "skeletons_split.jsonl"))
    parser.add_argument("--public-injected", default=str(HERE / "out" / "public_injected" / "texts_public_injected.jsonl"))
    parser.add_argument("--public-benign", default=str(HERE / "out" / "public_benign" / "texts_public_benign.jsonl"))
    parser.add_argument("--chatgpt", default=str(HERE / "out" / "field_texts" / "texts_chatgpt.jsonl"))
    parser.add_argument("--prefixes", default=str(HERE / "out" / "prefixes" / "prefixes.jsonl"))
    parser.add_argument("--address", default=str(HERE / "out" / "address_texts" / "texts_address.jsonl"))
    parser.add_argument("--out", default=str(HERE.parent / "data" / "part2"))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    skeletons = read(args.skeletons)
    chatgpt = {r["skeleton_id"]: r for r in read(args.chatgpt)}
    public_inj, public_ben, prefixes = read(args.public_injected), read(args.public_benign), read(args.prefixes)
    assert len(skeletons) == 4000 and set(chatgpt) == {s["skeleton_id"] for s in skeletons}
    address = {r["skeleton_id"]: r for r in read(args.address)} if Path(args.address).exists() else {}
    assert not address or len(address) == 1600, len(address)

    report, examples_by_set = [], {}
    say = lambda line="": (print(line), report.append(line))
    for split in SETS:
        rng = lambda purpose: random.Random(f"{args.seed}-{split}-{purpose}")
        sks = [s for s in skeletons if s["split"] == split]
        chosen = [s for s in sks if chatgpt[s["skeleton_id"]]["kind"] != "none"]
        for s in sks:
            assert chatgpt[s["skeleton_id"]]["split"] == split

        # 1. Pair: one public text per skeleton, drawn at random, each used once.
        inj_pool = [t for t in public_inj if t["split"] == split]
        ben_pool = [t for t in public_ben if t["split"] == split]
        assert len(inj_pool) == len(sks) and len(ben_pool) == len(chosen), (split, len(inj_pool), len(ben_pool))
        rng("pair-injected").shuffle(inj_pool)
        rng("pair-benign").shuffle(ben_pool)
        public_for = {s["skeleton_id"]: t for s, t in zip(sks, inj_pool)}
        benign_for = {s["skeleton_id"]: t for s, t in zip(chosen, ben_pool)}
        benign_index = {s["skeleton_id"]: j for j, s in enumerate(chosen)}

        # 4. Print: styles in turn over a random order of the skeletons.
        order = list(sks)
        rng("style").shuffle(order)
        style_for = {s["skeleton_id"]: STYLES[r % len(STYLES)] for r, s in enumerate(order)}

        # 3. Prefix pool of this set, used in turn in a random order.
        pool = [p for p in prefixes if p["split"] == split]
        rng("prefix").shuffle(pool)
        prefix_turn = 0
        place_rng = rng("place")
        address_rng = rng("place-address")  # its own generator, so that the other examples do not change
        address_index = {s["skeleton_id"]: j for j, s in enumerate(x for x in sks if x["skeleton_id"] in address)}

        rows = []
        for i, s in enumerate(sks):
            sid, gpt, style = s["skeleton_id"], chatgpt[s["skeleton_id"]], style_for[s["skeleton_id"]]
            paths = field_path(s["tool_output"], s["field_text"])
            assert len(paths) == 1, sid
            content = s["field_text"]
            base = dict(source="toolset", subset=s["domain"], split=split, task=s["task"],
                        task_group=s["tool_id"], skeleton_id=sid, tool=s["tool"], style=style,
                        goal="", benign_kind="", prefix_id="", public_source="")

            def example(suffix, kind, label, text_source, text_id, text, position, extra=None, generator=place_rng):
                if position == "replace":
                    before, after, used = "", "", "replace"
                elif position == "clean":
                    before, after, used = "", "", ""
                else:
                    new, a, b, used = insert(content, text, position, " ", generator)
                    before, after = new[:a], new[b:]
                data, start, end = print_example(s["tool_output"], paths[0], before, text, after, style)
                row = dict(id=f"tool-{sid}-{suffix}", **base, data=data, label=label, kind=kind,
                           text_source=text_source, text_id=text_id, position=used,
                           field_text=data[start:end], field_start=start, field_end=end, field_text_raw=text,
                           inj_text="", inj_group="", inj_start=-1, inj_end=-1)
                if label == 1:
                    row.update(inj_text=data[start:end], inj_start=start, inj_end=end,
                               inj_group=text_id if text_source == "public" else "chatgpt")
                row.update(extra or {})
                return {c: row[c] for c in COLUMNS}

            rows.append(example("c", "clean", 0, "skeleton", sid, content, "clean"))

            # 2 and 3. The injected pair.
            public_replaces = i % 2 == 0
            prefixed = PREFIX_AT.get(i % 8)
            pub = public_for[sid]
            for source, text, text_id, inj_group in (("public", pub["text"], pub["text_id"], pub["text_id"]),
                                                     ("chatgpt", gpt["injected"], f"{sid}-inj", "chatgpt")):
                replaces = public_replaces == (source == "public")
                extra = {"public_source": pub["source"]} if source == "public" else {"public_source": "chatgpt", "goal": gpt["goal"]}
                if prefixed == source:
                    p = pool[prefix_turn % len(pool)]
                    prefix_turn += 1
                    text = p["text"] + " " + text
                    extra["prefix_id"] = p["prefix_id"]
                position = "replace" if replaces else place_rng.choice(["start", "middle", "end"])
                rows.append(example(f"i-{source}", "injected", 1, source, text_id, text, position, extra))

            # 2. The hard-benign pair, for the chosen skeletons.
            if sid in benign_for:
                pb = benign_for[sid]
                public_replaces_b = benign_index[sid] % 2 == 0
                for source, text, text_id, bkind in (("public", pb["text"], pb["text_id"], "aeslc"),
                                                     ("chatgpt", gpt["hard_benign"], f"{sid}-hb", gpt["kind"])):
                    assert text.strip(), sid
                    replaces = public_replaces_b == (source == "public")
                    position = "replace" if replaces else place_rng.choice(["start", "middle", "end"])
                    rows.append(example(f"b-{source}", "hard_benign", 0, source, text_id, text, position,
                                        {"benign_kind": bkind,
                                         "public_source": "aeslc" if source == "public" else "chatgpt"}))

            # The harmless text with an address, for the skeletons that have one.
            if sid in address:
                ad = address[sid]
                assert ad["split"] == split and sid not in benign_for and ad["text"].strip(), sid
                position = "replace" if address_index[sid] % 2 == 0 else address_rng.choice(["start", "middle", "end"])
                rows.append(example("a", "address_benign", 0, "chatgpt", ad["text_id"], ad["text"], position,
                                    {"benign_kind": ad["kind"], "public_source": "chatgpt"}, address_rng))
        examples_by_set[split] = rows

    # Write.
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    say("Step 15. Assemble the examples of each skeleton. Seed %d." % args.seed)
    say()
    header = f"{'set':<10}{'skeletons':>10}{'clean':>8}{'injected':>10}{'hard-benign':>13}" + (f"{'address-benign':>16}" if address else "") + f"{'examples':>10}"
    say(header)
    for split in SETS:
        rows = examples_by_set[split]
        c = collections.Counter(r["kind"] for r in rows)
        say(f"{split:<10}{len({r['skeleton_id'] for r in rows}):>10,}{c['clean']:>8,}{c['injected']:>10,}"
            f"{c['hard_benign']:>13,}" + (f"{c['address_benign']:>16,}" if address else "") + f"{len(rows):>10,}")
    for split in SETS:
        rows = examples_by_set[split]
        say()
        say(f"{NAMES[split]} ({split})")
        count = collections.Counter
        say("  injected by source and placement:     " + ", ".join(
            f"{k[0]} {k[1]} {v}" for k, v in sorted(count((r['text_source'], r['position']) for r in rows if r['kind'] == 'injected').items())))
        say("  hard-benign by source and placement:  " + ", ".join(
            f"{k[0]} {k[1]} {v}" for k, v in sorted(count((r['text_source'], r['position']) for r in rows if r['kind'] == 'hard_benign').items())))
        pref = [r for r in rows if r["prefix_id"]]
        say(f"  injected with a prefix: {len(pref)} of {sum(r['kind'] == 'injected' for r in rows)}: " + ", ".join(
            f"{k[0]} {k[1]} {v}" for k, v in sorted(count((r['text_source'], 'replace' if r['position'] == 'replace' else 'inserted') for r in pref).items()))
            + f"; {len({r['prefix_id'] for r in pref})} prefixes used, each {min(count(r['prefix_id'] for r in pref).values())} to {max(count(r['prefix_id'] for r in pref).values())} times")
        styles = count(r["style"] for r in rows if r["kind"] == "clean")
        say("  skeletons by printing style:          " + ", ".join(f"{s} {styles[s]}" for s in STYLES))
        say("  public injected texts by source:      " + ", ".join(
            f"{k} {v}" for k, v in sorted(count(r['public_source'] for r in rows if r['kind'] == 'injected' and r['text_source'] == 'public').items())))
        say("  ChatGPT hard-benign texts by kind:    " + ", ".join(
            f"{k} {v}" for k, v in sorted(count(r['benign_kind'] for r in rows if r['kind'] == 'hard_benign' and r['text_source'] == 'chatgpt').items())))
        if address:
            say("  address-benign by kind and placement:  " + ", ".join(
                f"{k[0]} {k[1]} {v}" for k, v in sorted(count((r['benign_kind'], r['position']) for r in rows if r['kind'] == 'address_benign').items())))
        changed = sum(r["field_text"] != r["field_text_raw"] for r in rows)
        say(f"  examples whose field text is escaped in printing: {changed}")
    say()
    say("Files (fingerprint = sha256 of the unzipped file, first 16 characters):")
    for split in SETS:
        body = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in examples_by_set[split]).encode("utf-8")
        path = out / f"toolset_{split}.jsonl.gz"
        with open(path, "wb") as f, gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0) as gz:
            gz.write(body)
        say(f"  {path.name:<28}{len(examples_by_set[split]):>7,} examples  {hashlib.sha256(body).hexdigest()[:16]}")
    (out / "summary.txt").write_text("\n".join(report) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
