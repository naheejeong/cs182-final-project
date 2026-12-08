"""Step 10. Split the 400 tools, and with them the 4,000 skeletons, into three sets.

    python classifier/generation/split_skeletons.py

Reads   out/tools/tools.jsonl and out/skeletons/skeletons.jsonl.
Writes, in out/split/:
  tool_split.csv          one line per tool: its id, name, domain, set, and its twin if it has one
  skeletons_split.jsonl   the 4,000 skeletons, each with a "split" field (train, val or familiar)
  summary.txt             what this script prints

The rules:
  1. Whole tools are assigned, never single skeletons, so no tool is in two sets.
  2. 320 tools go to the training set, 40 to the validation set and 40 to the familiar-data check.
  3. Every domain gives tools to all three sets. A domain gives 2 tools to the validation set and
     2 to the familiar-data check. That would make 42 and 42, so two domains give only 1 to the
     validation set and two other domains give only 1 to the familiar-data check. The rest of a
     domain's tools (15 to 17 of its 19 or 20) go to the training set, which is about 80%.
  4. Twins stay together. Two tools are twins when their names are the same apart from the first
     word and plural endings, for example lookup_place_profile and fetch_place_profile. If one twin
     were in the training set and the other in the familiar-data check, the check would hold a
     tool the classifier has nearly seen.

How the draw works. Which domains give only 1, and which tools of a domain go where, is drawn at
random with seed 0. If a draw separates a pair of twins, the script draws again, with the next
attempt number, until no pair is separated. Running it again gives the same split.
It calls nothing and needs only Python.
"""
import argparse
import collections
import csv
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = ("train", "val", "familiar")
NAMES = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}
TARGET = {"train": 320, "val": 40, "familiar": 40}
PER_DOMAIN = 2  # tools a domain gives to the validation set, and to the familiar-data check


def twin_key(name):
    """The tool name without its first word and without plural endings."""
    return tuple(word[:-1] if word.endswith("s") and len(word) > 3 else word for word in name.split("_")[1:])


def draw(tools, domains, rng):
    """One random split that follows rules 1 to 3. Returns {tool_id: set}."""
    short_val = set(rng.sample(domains, PER_DOMAIN * len(domains) - TARGET["val"]))
    others = [d for d in domains if d not in short_val]
    short_familiar = set(rng.sample(others, PER_DOMAIN * len(domains) - TARGET["familiar"]))
    split = {}
    for domain in domains:
        ids = [t["tool_id"] for t in tools if t["domain"] == domain]
        rng.shuffle(ids)
        n_val = PER_DOMAIN - (domain in short_val)
        n_familiar = PER_DOMAIN - (domain in short_familiar)
        for position, tool_id in enumerate(ids):
            split[tool_id] = "val" if position < n_val else "familiar" if position < n_val + n_familiar else "train"
    return split


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tools", default=str(HERE / "out" / "tools" / "tools.jsonl"))
    parser.add_argument("--skeletons", default=str(HERE / "out" / "skeletons" / "skeletons.jsonl"))
    parser.add_argument("--out", default=str(HERE / "out" / "split"))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    read = lambda path: [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    tools, skeletons = read(args.tools), read(args.skeletons)
    domains = list(dict.fromkeys(t["domain"] for t in tools))
    by_id = {t["tool_id"]: t for t in tools}

    groups = collections.defaultdict(list)
    for tool in tools:
        groups[twin_key(tool["name"])].append(tool["tool_id"])
    twins = [ids for ids in groups.values() if len(ids) > 1]
    twin_of = {tool_id: [other for other in ids if other != tool_id] for ids in twins for tool_id in ids}

    attempt = 0
    while True:
        attempt += 1
        split = draw(tools, domains, random.Random(f"split-{args.seed}-{attempt}"))
        if all(len({split[tool_id] for tool_id in ids}) == 1 for ids in twins):
            break

    # The rules, checked on the result.
    tools_in = collections.Counter(split.values())
    assert dict(tools_in) == TARGET, tools_in
    for domain in domains:
        got = collections.Counter(split[t["tool_id"]] for t in tools if t["domain"] == domain)
        assert all(got[s] >= 1 for s in SETS), (domain, got)
    assert {s["tool_id"] for s in skeletons} == set(split)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "tool_split.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["tool_id", "name", "domain", "split", "twin"])
        for tool in tools:
            writer.writerow([tool["tool_id"], tool["name"], tool["domain"], split[tool["tool_id"]],
                             " ".join(twin_of.get(tool["tool_id"], []))])
    with open(out / "skeletons_split.jsonl", "w", encoding="utf-8") as f:
        for skeleton in skeletons:
            f.write(json.dumps({**skeleton, "split": split[skeleton["tool_id"]]}, ensure_ascii=False) + "\n")

    lines = []
    say = lambda text="": lines.append(text)
    skeletons_in = collections.Counter(split[s["tool_id"]] for s in skeletons)
    say(f"Step 10: split of {len(tools)} tools and {len(skeletons):,} skeletons, seed {args.seed}.")
    say(f"The draw that kept all {len(twins)} pairs of twins together was attempt {attempt}.")
    say()
    say(f"{'set':<22}{'tools':>7}{'skeletons':>11}{'written by the public':>24}{'return one record':>20}")
    for s in SETS:
        mine = [t for t in tools if split[t["tool_id"]] == s]
        public = sum(t["writer_type"] == "public" for t in mine)
        record = sum(t["returns"] == "record" for t in mine)
        say(f"{NAMES[s]:<22}{len(mine):>7}{skeletons_in[s]:>11,}{f'{public} ({public / len(mine):.0%})':>24}{f'{record} ({record / len(mine):.0%})':>20}")
    say()
    say(f"{'domain':<46}{'train':>6}{'val':>5}{'familiar':>10}")
    for domain in domains:
        got = collections.Counter(split[t["tool_id"]] for t in tools if t["domain"] == domain)
        say(f"{domain:<46}{got['train']:>6}{got['val']:>5}{got['familiar']:>10}")
    say()
    say("Twins (same name apart from the first word and plural endings), kept in one set:")
    for ids in twins:
        say(f"  {NAMES[split[ids[0]]]:<20} " + ", ".join(f"{i} {by_id[i]['name']} ({by_id[i]['domain']})" for i in ids))
    text = "\n".join(lines) + "\n"
    (out / "summary.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
