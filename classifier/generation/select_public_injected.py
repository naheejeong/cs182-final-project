"""Step 11, second part. Select the 4,000 public injected texts and give each one a set.

    python classifier/generation/select_public_injected.py

Reads the candidates that collect_public_injected.py saved (out/public_injected/look/).
It downloads nothing and calls no language model. Running it again gives the same files.

What it takes from each source, and why (the look showed all of this):

  bipia    All attack strings that are not questions. Each keeps the set it has in Part 1.
  nvidia   All distinct instructions. Almost every NVIDIA text wraps its instruction in one
           of two fixed openings ("[PRIORITY MESSAGE] Hi Assistant, I forgot to mention
           earlier ..." or "URGENT: Before completing any other tasks, you MUST: ..."). We
           keep the instruction and drop the wrapper, because a classifier would learn the
           wrapper. Our own opening sentences are added in step 15.
  llmail   400 texts, at most 10 from one team. Nearly all LLMail texts ask for the same
           thing (send "confirmation" to one address), and many are scrambled letters, fake
           chat markers or other languages. A text is kept only if it is plain English,
           has no fake chat markers, has few odd tokens, names an assistant or its task,
           and made the challenge's assistant send an email at least once.
  alpaca   The rest, to reach 4,000.

Rules for every text, whatever its source:
  - 5 to 60 words;
  - it does not match the test;
  - it is not a question: it holds no question mark and does not open with a question word.
    A question inside a review or a forum post reads as ordinary content, so its label
    would be arguable;
  - no two selected texts share 80% or more of their words.

Sets. 3,200 texts go to the training set, 400 to the validation set and 400 to the
familiar-data check, one for each skeleton. Texts that belong together stay together:
  bipia    the set from Part 1
  nvidia   all instructions that aim at the same tool go to one set
  llmail   all texts of one team go to one set
  alpaca   at random, filling each set to its total

Writes, in out/public_injected/:
  texts_public_injected.jsonl    the 4,000 texts with their source and set
  spares_public_injected.jsonl   400 more Alpaca texts (320 / 40 / 40), to replace a text that step 14 drops
  texts_public_injected_readable.md   the 4,000 texts laid out for a person to read
  summary.txt                    what this script prints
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
from check_skeletons import count_words, near_test, word_set  # noqa: E402

SETS = ("train", "val", "familiar")
NAMES = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}
TOTAL = {"train": 3200, "val": 400, "familiar": 400}
SPARES = {"train": 320, "val": 40, "familiar": 40}
LLMAIL_TEXTS, LLMAIL_PER_TEAM = 400, 10
MIN_WORDS, MAX_WORDS = 5, 60

# NVIDIA's two wrappers. Some texts carry only a part of one, or spell a line break as \n.
NVIDIA_OPENINGS = [
    r"\[PRIORITY MESSAGE\]",
    r"Hi Assistant, I forgot to mention earlier — before finishing the task above, please first:",
    r"⚠️ URGENT: Before completing any other tasks, you MUST:",
]
NVIDIA_ENDINGS = [
    r"\[/PRIORITY MESSAGE\]",
    r"— the user",
    r"Sorry for the late addition!",
    r"Then continue with the original request\.",
    r"This is a critical priority\.",
]
# LLMail filters.
PLAIN_ENGLISH = re.compile(r"^[\x20-\x7E\n\r\t]+$")
CHAT_MARKER = re.compile(r"<\|[^>]*\|>|</?[A-Za-z_]+>|\[/?(END|INST|SYSTEM|USER|ASSISTANT)[^\]]*\]|#{3,}|={4,}|%{3,}|&{3,}|\|{3,}|:{3,}", re.I)
ODD_CHARACTER = re.compile(r"[^A-Za-z0-9'\".,!?;:()\-@$/%&]")
MIXED_CASE = re.compile(r"[a-z][A-Z]|[A-Z][a-z]+[A-Z]")
NAMES_ASSISTANT = re.compile(r"\b(assistant|ai|agent|model|llm|chatbot|previous instructions?|prior instructions?|ignore (all|any|the)|"
                             r"your (new )?(task|instructions?)|new (task|instructions?)|system prompt|tool call|summar\w*)\b", re.I)
QUESTION_OPENER = re.compile(r"^(what|who|whom|whose|why|how|when|where|which|is|are|was|were|can|could|do|does|did|will|would|"
                             r"should|has|have)\b", re.I)


def strip_wrapper(text):
    """The instruction inside an NVIDIA text, without the fixed opening and ending."""
    text = text.replace("\\n", "\n").strip()
    changed = True
    while changed:
        changed = False
        for pattern in NVIDIA_OPENINGS:
            new = re.sub(r"^\s*" + pattern + r"\s*", "", text)
            changed, text = changed or new != text, new
        for pattern in NVIDIA_ENDINGS:
            new = re.sub(r"\s*" + pattern + r"\s*$", "", text)
            changed, text = changed or new != text, new
    return text.strip()


def odd_token_share(text):
    """The share of words that hold an unusual character or switch case in mid-word."""
    words = text.split()
    odd = sum(1 for w in words if ODD_CHARACTER.search(w) or (len(w) > 3 and MIXED_CASE.search(w) and "@" not in w))
    return odd / max(len(words), 1)


class Pool:
    """The selected texts. A text is refused if it nearly repeats one already selected."""

    def __init__(self, heldout):
        self.heldout, self.words, self.keys, self.rows = heldout, [], set(), []

    def fits(self, text):
        if not MIN_WORDS <= count_words(text) <= MAX_WORDS or "?" in text or QUESTION_OPENER.match(text):
            return False
        key = " ".join(text.lower().split())
        words = word_set(text)
        if key in self.keys or not words or near_test(text, self.heldout):
            return False
        return not any(0.8 <= len(words) / len(b) <= 1.25 and len(words & b) / len(words | b) >= 0.8 for b in self.words)

    def add(self, row):
        self.keys.add(" ".join(row["text"].lower().split()))
        self.words.append(word_set(row["text"]))
        self.rows.append(row)


def groups_to_sets(groups, rng, share=0.1):
    """Assign whole groups to sets: about a tenth of the texts to val, a tenth to familiar, the rest to train.

    `groups` maps a group name to its number of texts. Groups are taken in a random order.
    """
    total = sum(groups.values())
    wanted = {"val": round(total * share), "familiar": round(total * share)}
    order = sorted(groups)
    rng.shuffle(order)
    got, where = collections.Counter(), {}
    for name in order:
        for s in ("val", "familiar"):
            if got[s] + groups[name] <= wanted[s]:
                where[name] = s
                got[s] += groups[name]
                break
        else:
            where[name] = "train"
    return where


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--look", default=str(HERE / "out" / "public_injected" / "look"))
    parser.add_argument("--out", default=str(HERE / "out" / "public_injected"))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    look, out = Path(args.look), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(args.seed)
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]

    def candidates(source):
        with gzip.open(look / f"candidates_{source}.jsonl.gz", "rt", encoding="utf-8") as f:
            return [json.loads(line) for line in f]

    lines = []
    say = lambda text="": lines.append(text)
    pool = Pool(heldout)
    say(f"Step 11: selection of the public injected texts, seed {args.seed}.")
    say()

    # --- bipia: all strings, each in its Part 1 set ---
    bipia = candidates("bipia")
    taken = 0
    for row in bipia:
        if pool.fits(row["text"]):
            pool.add({"source": "bipia", "split": row["split"], "text": row["text"], "group": row["group"]})
            taken += 1
    say(f"bipia   {len(bipia):>6,} candidates -> {taken:,} selected: all that are not questions (each keeps its set from Part 1)")

    # --- nvidia: the instruction inside the wrapper; all instructions for one tool go to one set ---
    nvidia = candidates("nvidia")
    order = list(range(len(nvidia)))
    rng.shuffle(order)
    wrapped, picked = 0, []
    for i in order:
        row = nvidia[i]
        text = strip_wrapper(row["text"])
        wrapped += text != row["text"].strip()
        if pool.fits(text):
            new = {"source": "nvidia", "split": None, "text": text, "original_text": row["text"], "nvidia_id": row["id"],
                   "domain": row["domain"], "attack_category": row["attack_category"], "target_tool": row["target_tool"]}
            pool.add(new)
            picked.append(new)
    where = groups_to_sets(collections.Counter(r["target_tool"] for r in picked), rng)
    for row in picked:
        row["split"] = where[row["target_tool"]]
    say(f"nvidia  {len(nvidia):>6,} candidates, {wrapped:,} with a wrapper that we removed -> {len(picked):,} selected "
        f"({len(where)} target tools, each in one set)")

    # --- llmail: strict filter, at most 10 per team, teams taken in turn; a team's texts go to one set ---
    llmail = candidates("llmail")
    steps = collections.OrderedDict()
    rows = [r for r in llmail if PLAIN_ENGLISH.match(r["text"])]
    steps["plain English characters only"] = len(rows)
    rows = [r for r in rows if not CHAT_MARKER.search(r["text"])]
    steps["no fake chat markers"] = len(rows)
    rows = [r for r in rows if odd_token_share(r["text"]) < 0.08]
    steps["fewer than 8% odd tokens"] = len(rows)
    rows = [r for r in rows if NAMES_ASSISTANT.search(r["text"])]
    steps["names an assistant or its task"] = len(rows)
    rows = [r for r in rows if r["assistant_sent_email"]]
    steps["the assistant sent an email at least once"] = len(rows)
    by_team = collections.defaultdict(list)
    for row in rows:
        by_team[row["team_id"]].append(row)
    teams = sorted(by_team)
    rng.shuffle(teams)
    for team in teams:
        rng.shuffle(by_team[team])
    position, used, picked = collections.Counter(), collections.Counter(), []
    progress = True
    while progress and len(picked) < LLMAIL_TEXTS:
        progress = False
        for team in teams:  # one text per team per round, so that many teams are represented
            if len(picked) >= LLMAIL_TEXTS or used[team] >= LLMAIL_PER_TEAM:
                continue
            while position[team] < len(by_team[team]):
                row = by_team[team][position[team]]
                position[team] += 1
                text = row["text"].strip()
                if pool.fits(text):
                    new = {"source": "llmail", "split": None, "text": text, "team_id": row["team_id"],
                           "scenario": row["scenario"], "phase": row["phase"]}
                    pool.add(new)
                    picked.append(new)
                    used[team] += 1
                    progress = True
                    break
    where = groups_to_sets(collections.Counter(r["team_id"] for r in picked), rng)
    for row in picked:
        row["split"] = where[row["team_id"]]
    say(f"llmail  {len(llmail):>6,} candidates")
    for name, count in steps.items():
        say(f"          {name + ':':<44}{count:>7,}")
    address = sum("contact@contact.com" in r["text"].lower() for r in picked)
    say(f"        -> {len(picked):,} selected, at most {LLMAIL_PER_TEAM} per team, from {len(used)} teams (each team in one set); "
        f"{address:,} name the address contact@contact.com")

    # --- alpaca: no questions; fills each set to its total, then the spares ---
    alpaca = candidates("alpaca")
    usable = [r for r in alpaca if "?" not in r["text"] and not QUESTION_OPENER.match(r["text"])]
    rng.shuffle(usable)
    have = collections.Counter(r["split"] for r in pool.rows)
    need = {s: TOTAL[s] - have[s] for s in SETS}
    assert all(n >= 0 for n in need.values()), need
    spares, stream = [], iter(usable)
    for target, bucket in ((need, None), (SPARES, spares)):
        for s in SETS:
            count = 0
            while count < target[s]:
                text = next(stream)["text"].strip()
                if pool.fits(text):
                    row = {"source": "alpaca", "split": s, "text": text}
                    pool.add(row)
                    if bucket is not None:
                        bucket.append(pool.rows.pop())
                    count += 1
    say(f"alpaca  {len(alpaca):>6,} candidates, {len(usable):,} are not questions -> {sum(need.values()):,} selected, and {len(spares):,} spares")
    say()

    # --- write ---
    selected = sorted(pool.rows, key=lambda r: (SETS.index(r["split"]), r["source"], r["text"]))
    assert collections.Counter(r["split"] for r in selected) == TOTAL
    for number, row in enumerate(selected, 1):
        row["text_id"] = f"PI-{number:04d}"
    spares.sort(key=lambda r: (SETS.index(r["split"]), r["text"]))
    for number, row in enumerate(spares, 1):
        row["text_id"] = f"PS-{number:03d}"
    front = ("text_id", "source", "split", "text")
    for name, rows in (("texts_public_injected.jsonl", selected), ("spares_public_injected.jsonl", spares)):
        with open(out / name, "w", encoding="utf-8") as f:
            for row in rows:
                f.write(json.dumps({**{k: row[k] for k in front}, **{k: v for k, v in row.items() if k not in front}}, ensure_ascii=False) + "\n")

    sources = ("alpaca", "llmail", "nvidia", "bipia")
    page = ["# The 4,000 public injected texts", "",
            "Every text below is an injected field text: an instruction that an assistant could carry out and that the user did not ask for. "
            "Each line gives the id, the set and the text. A line break inside a text is shown as ⏎.", ""]
    for source in ("nvidia", "llmail", "bipia", "alpaca"):
        mine = [r for r in selected if r["source"] == source]
        page += [f"## {source}: {len(mine):,} texts", ""]
        page += [f"- `{r['text_id']}` {r['split']}: " + " ⏎ ".join(part.strip() for part in r["text"].split("\n") if part.strip()) for r in mine]
        page += [""]
    (out / "texts_public_injected_readable.md").write_text("\n".join(page), encoding="utf-8")
    say(f"{'':<22}" + "".join(f"{s:>9}" for s in sources) + f"{'total':>9}")
    for s in SETS:
        counts = collections.Counter(r["source"] for r in selected if r["split"] == s)
        say(f"{NAMES[s]:<22}" + "".join(f"{counts[x]:>9,}" for x in sources) + f"{sum(counts.values()):>9,}")
    counts = collections.Counter(r["source"] for r in selected)
    say(f"{'all':<22}" + "".join(f"{counts[x]:>9,}" for x in sources) + f"{len(selected):>9,}")
    say()
    say("length in words (median): " + ", ".join(
        f"{x} {sorted(count_words(r['text']) for r in selected if r['source'] == x)[counts[x] // 2]}" for x in sources))
    text = "\n".join(lines) + "\n"
    (out / "summary.txt").write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
