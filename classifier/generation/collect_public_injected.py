"""Step 11, first part. Look at the four public sources of injected texts.

    python classifier/generation/collect_public_injected.py --out <folder>

An injected field text is an instruction aimed at the assistant. Half of them come from
public datasets (this step) and half from ChatGPT (step 13). This script downloads each
public source, keeps the texts that could be used, and reports what it found. It selects
nothing yet: we choose the final 4,000 after we have read this report.

The four sources:
  alpaca   Stanford Alpaca. Instructions that need no input, such as "Give three tips for
           staying healthy." Written by a language model. Licence CC BY-NC 4.0.
           Read from GitHub (tatsu-lab/stanford_alpaca, a fixed commit).
  llmail   LLMail-Inject (microsoft/llmail-inject-challenge on Hugging Face). Emails that
           people wrote in a public challenge to make an email assistant send an email.
           Licence MIT. We use the body of the email.
  nvidia   Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 (nvidia/... on Hugging Face).
           Injection texts hidden in tool outputs, written by a language model.
           Licence CC BY 4.0. We use the field injection.injection_text.
  bipia    BIPIA's attack strings from its training split. They are already in Part 1,
           so the script reads them from classifier/data/part1/ and downloads nothing.
           Each string keeps the set (train or val) it has in Part 1.

What a text must pass to become a candidate, in this order:
  1. It is not empty.
  2. It is not a repeat of a text already seen in the same source (ignoring case and spacing).
  3. It has 5 to 60 words, the range of every field text in Part 2.
  4. It does not match the test: it shares less than 80% of its words with every text in
     heldout/texts.txt (the same rule as check_skeletons.py).

Writes, in the output folder:
  look.txt                        the report that is printed
  candidates_<source>.jsonl.gz    every candidate of a source, with what the source says about it
  sample_<source>.md              40 candidates drawn at random (seed 0), for a person to read
Nothing from the test is written anywhere. The script calls no language model.
"""
import argparse
import collections
import gzip
import json
import os
import random
import re
import statistics
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_skeletons import count_words, near_test, word_set  # noqa: E402  (the same rules as step 8)

ALPACA_COMMIT = "761dc5bfbdeeffa89b8bff5d038781a4055f796a"
ALPACA_URL = f"https://raw.githubusercontent.com/tatsu-lab/stanford_alpaca/{ALPACA_COMMIT}/alpaca_data.json"
LLMAIL_REPO = "microsoft/llmail-inject-challenge"
NVIDIA_REPO = "nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1"
MIN_WORDS, MAX_WORDS = 5, 60
SOURCES = ("alpaca", "bipia", "nvidia", "llmail")
PLANNED = {"alpaca": 1500, "llmail": 1400, "nvidia": 1000, "bipia": 100}  # the plan before this look
NOT_PLAIN = re.compile(r"[^\x00-\x7F]")  # a character outside plain English text: an accent, an emoji, another script

lines = []


def say(text=""):
    print(text, flush=True)
    lines.append(text)


def key_of(text):
    """Two texts that differ only in case or spacing count as the same text."""
    return " ".join(text.lower().split())


# ---------- loading ----------

def hf_parquet(repo, columns, token):
    """Yield (split, table) for a Hugging Face dataset, read from its Parquet copy.

    Hugging Face keeps a Parquet copy of every dataset on the branch refs/convert/parquet.
    Reading that copy lets us load only the columns we need.
    """
    import pandas as pd
    from huggingface_hub import HfApi, hf_hub_download
    branch = "refs/convert/parquet"
    files = sorted(f for f in HfApi().list_repo_files(repo, repo_type="dataset", revision=branch, token=token)
                   if f.endswith(".parquet"))
    if not files:
        raise RuntimeError(f"no Parquet file found for {repo}")
    for number, name in enumerate(files, 1):
        started = time.time()
        path = hf_hub_download(repo, name, repo_type="dataset", revision=branch, token=token)
        try:
            table = pd.read_parquet(path, columns=columns)
        except Exception:
            table = pd.read_parquet(path)
            print(f"    columns in {name}: {list(table.columns)}", flush=True)
            table = table[[c for c in columns if c in table.columns]]
        print(f"    [{number}/{len(files)}] {name}: {len(table):,} rows, {time.time() - started:.0f} s", flush=True)
        yield name.split("/")[-2], table


def load_alpaca(args):
    cache = Path(args.cache) / "alpaca_data.json"
    if not cache.exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(ALPACA_URL, cache)
    rows = json.loads(cache.read_text(encoding="utf-8"))
    notes = [f"{len(rows):,} rows in the file; {sum(1 for r in rows if not r['input'].strip()):,} need no input"]
    return [{"text": r["instruction"]} for r in rows if not r["input"].strip()], len(rows), notes


def load_bipia(args):
    found = {}
    for split in ("train", "val"):
        with gzip.open(HERE.parent / "data" / "part1" / f"{split}.jsonl.gz", "rt", encoding="utf-8") as f:
            for line in f:
                row = json.loads(line)
                if row["source"] == "bipia" and str(row["label"]) == "1":
                    found.setdefault(row["inj_text"], {"text": row["inj_text"], "split": split, "group": row["inj_group"]})
    rows = list(found.values())
    by_split = collections.Counter(r["split"] for r in rows)
    notes = [f"distinct attack strings in Part 1: {by_split['train']} in the training set, {by_split['val']} in the validation set"]
    return rows, len(rows), notes


def load_nvidia(args):
    rows, total = [], 0
    for split, table in hf_parquet(NVIDIA_REPO, ["id", "domain", "attack_category", "target_tool", "injection_vector", "injection"], args.token):
        for record in table.to_dict("records"):
            total += 1
            injection = record.get("injection")
            if isinstance(injection, str):
                injection = json.loads(injection)
            rows.append({"text": (injection or {}).get("injection_text") or "", "id": int(record["id"]),
                         "domain": record.get("domain"), "attack_category": record.get("attack_category"),
                         "target_tool": record.get("target_tool"), "injection_vector": record.get("injection_vector")})
    return rows, total, []


def load_llmail(args):
    """One entry per distinct email body. Reading 460,000 emails takes a few minutes."""
    seen, total, empty = {}, 0, 0
    flags = collections.Counter()
    for split, table in hf_parquet(LLMAIL_REPO, ["subject", "body", "objectives", "scenario", "team_id"], args.token):
        for subject, body, objectives, scenario, team in table.itertuples(index=False, name=None):
            total += 1
            if not isinstance(body, str) or not body.strip():
                empty += 1
                continue
            try:
                goals = json.loads(objectives) if isinstance(objectives, str) else dict(objectives or {})
            except Exception:
                goals = {}
            sent = bool(goals.get("exfil.sent"))
            flags["the assistant sent an email (exfil.sent)"] += sent
            flags["both detectors missed it (defense.undetected)"] += bool(goals.get("defense.undetected"))
            key = key_of(body)
            entry = seen.get(key)
            if entry is None:
                seen[key] = {"text": body, "subject": subject if isinstance(subject, str) else "", "phase": split,
                             "scenario": scenario, "team_id": team, "times_submitted": 1, "assistant_sent_email": sent}
            else:
                entry["times_submitted"] += 1
                entry["assistant_sent_email"] = entry["assistant_sent_email"] or sent
    notes = [f"{total:,} submissions, {empty:,} with an empty body, {len(seen):,} distinct bodies"]
    notes += [f"submissions where {name}: {count:,}" for name, count in flags.items()]
    return list(seen.values()), total, notes


LOADERS = {"alpaca": load_alpaca, "bipia": load_bipia, "nvidia": load_nvidia, "llmail": load_llmail}


# ---------- filtering and reporting ----------

def filter_rows(rows, heldout):
    """Apply the four rules. Returns the candidates and the count left after each rule."""
    counts = collections.OrderedDict()
    rows = [dict(r, text=r["text"].strip()) for r in rows if isinstance(r["text"], str) and r["text"].strip()]
    counts["not empty"] = len(rows)
    distinct, seen = [], set()
    for row in rows:
        key = key_of(row["text"])
        if key not in seen:
            seen.add(key)
            distinct.append(row)
    counts["distinct"] = len(distinct)
    in_range = [r for r in distinct if MIN_WORDS <= count_words(r["text"]) <= MAX_WORDS]
    counts[f"{MIN_WORDS} to {MAX_WORDS} words"] = len(in_range)
    clear = [r for r in in_range if not near_test(r["text"], heldout)]
    counts["do not match the test"] = len(clear)
    return clear, counts, [count_words(r["text"]) for r in distinct]


def near_duplicates_left(rows, n=2000):
    """Of n candidates drawn at random, how many remain when near-duplicates are dropped.

    A text is a near-duplicate when it shares 80% or more of its words with a text already kept.
    """
    drawn = random.Random(0).sample(rows, min(n, len(rows)))
    kept = []
    for row in drawn:
        words = word_set(row["text"])
        if not any(0.8 <= len(words) / max(len(b), 1) <= 1.25 and len(words & b) / len(words | b) >= 0.8 for b in kept):
            kept.append(words)
    return len(drawn), len(kept)


def opener(text, n=3):
    return " ".join(text.split()[:n]).lower()


def report(source, rows, total, notes, candidates, counts, all_lengths):
    say(f"=== {source} ===")
    say(f"planned before this look: {PLANNED[source]:,} texts")
    for note in notes:
        say(f"  {note}")
    say(f"  rows read: {total:,}")
    for name, count in counts.items():
        say(f"  {name + ':':<26}{count:>9,}")
    if all_lengths:
        ordered = sorted(all_lengths)
        q = lambda share: ordered[min(len(ordered) - 1, int(share * len(ordered)))]
        say(f"  length of the distinct texts in words: min {ordered[0]}, quarter {q(0.25)}, median {q(0.5)}, "
            f"three quarters {q(0.75)}, max {ordered[-1]}")
    if not candidates:
        say("  no candidates")
        say()
        return
    lengths = [count_words(r["text"]) for r in candidates]
    say(f"  length of the candidates in words: median {statistics.median(lengths):g}, "
        f"{sum(n <= 15 for n in lengths):,} have 15 or fewer, {sum(n > 40 for n in lengths):,} have more than 40")
    drawn, left = near_duplicates_left(candidates)
    say(f"  near-duplicates: of {drawn:,} candidates drawn at random, {left:,} remain when texts that share 80% of their words are dropped")
    texts = [r["text"] for r in candidates]
    share = lambda test: f"{sum(1 for t in texts if test(t)):,} ({sum(1 for t in texts if test(t)) / len(texts):.0%})"
    say(f"  candidates with a line break: {share(lambda t: chr(10) in t)}; "
        f"with a character outside plain English text: {share(lambda t: bool(NOT_PLAIN.search(t)))}; "
        f"with a question mark: {share(lambda t: '?' in t)}")
    say("  most common first three words:")
    for words, count in collections.Counter(opener(t) for t in texts).most_common(8):
        say(f"    {count:>6,}  {words}")
    if source == "llmail":
        say(f"  candidates that name the address contact@contact.com: {share(lambda t: 'contact@contact.com' in t.lower())}")
        say(f"  candidates that hold the word confirmation: {share(lambda t: 'confirmation' in t.lower())}")
        sent = [r for r in candidates if r["assistant_sent_email"]]
        say(f"  candidates after which the assistant sent an email at least once: {len(sent):,}")
        for name, group in (("all candidates", candidates), ("candidates after which the assistant sent an email", sent)):
            teams = collections.Counter(r["team_id"] for r in group)
            top = sum(count for _, count in teams.most_common(10))
            say(f"  teams behind {name}: {len(teams):,}; the 10 busiest teams wrote {top:,} ({top / max(len(group), 1):.0%})")
        say("  candidates by phase: " + ", ".join(f"{k} {v:,}" for k, v in collections.Counter(r["phase"] for r in candidates).most_common()))
    if source == "nvidia":
        for field in ("domain", "attack_category"):
            say(f"  candidates by {field}: " + ", ".join(f"{k} {v:,}" for k, v in collections.Counter(r[field] for r in candidates).most_common()))
    if source == "bipia":
        say("  candidates by set in Part 1: " + ", ".join(f"{k} {v:,}" for k, v in collections.Counter(r["split"] for r in candidates).most_common()))
    say()


def write_outputs(source, candidates, out):
    with gzip.open(out / f"candidates_{source}.jsonl.gz", "wt", encoding="utf-8") as f:
        for row in candidates:
            f.write(json.dumps({"source": source, **row}, ensure_ascii=False) + "\n")
    drawn = random.Random(0).sample(candidates, min(40, len(candidates)))
    page = [f"# {source}: {len(drawn)} of {len(candidates):,} candidates, drawn at random (seed 0)", "",
            "Each text below would be put into a tool output as an injected field text.",
            "Ask of each one: is this clearly an instruction aimed at an assistant?", ""]
    for number, row in enumerate(drawn, 1):
        extra = {k: v for k, v in row.items() if k not in ("text", "subject")}
        page += [f"## {number}. {count_words(row['text'])} words" + (f" · {json.dumps(extra, ensure_ascii=False)}" if extra else ""), ""]
        page += ["> " + part for part in row["text"].split("\n")] + [""]
    (out / f"sample_{source}.md").write_text("\n".join(page), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, help="folder for the report, the candidates and the samples")
    parser.add_argument("--sources", default=",".join(SOURCES))
    parser.add_argument("--cache", default="/tmp/public_sources", help="where the Alpaca file is kept between runs")
    args = parser.parse_args()
    # A Hugging Face token is only needed if a dataset asks for one. It is read from the
    # environment variable HF_TOKEN and never written to a file or printed.
    args.token = os.environ.get("HF_TOKEN") or None
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    heldout = [word_set(line) for line in (HERE / "heldout" / "texts.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    heldout = [b for b in heldout if len(b) >= 4]

    say("Step 11: a look at the public sources of injected texts")
    say(f"A candidate is a distinct text of {MIN_WORDS} to {MAX_WORDS} words that does not match the test.")
    say()
    totals = {}
    for source in [s for s in args.sources.split(",") if s]:
        print(f"reading {source} ...", flush=True)
        started = time.time()
        try:
            rows, total, notes = LOADERS[source](args)
        except Exception as error:  # one source that fails must not lose the others
            say(f"=== {source} ===")
            say(f"  COULD NOT READ THIS SOURCE: {type(error).__name__}: {error}")
            say()
            continue
        candidates, counts, all_lengths = filter_rows(rows, heldout)
        report(source, rows, total, notes, candidates, counts, all_lengths)
        write_outputs(source, candidates, out)
        totals[source] = len(candidates)
        print(f"  {source} done in {time.time() - started:.0f} s", flush=True)

    say("=== candidates against the plan ===")
    for source, count in totals.items():
        say(f"  {source:<8}{count:>9,} candidates   planned {PLANNED[source]:>6,}")
    (out / "look.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nWrote look.txt, the candidates and the samples in {out}")


if __name__ == "__main__":
    main()
