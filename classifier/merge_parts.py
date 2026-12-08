"""Step 19. Merge Part 1 and Part 2 into the full dataset. Run from the repository root:

    python classifier/merge_parts.py

Reads   data/part1/train.jsonl.gz, val.jsonl.gz, familiar.jsonl.gz            (SEP + BIPIA)
        data/part2/toolset_train.jsonl.gz, toolset_val.jsonl.gz, toolset_familiar.jsonl.gz
Writes  data/full/train.jsonl.gz, val.jsonl.gz, familiar.jsonl.gz
        data/full/stats_full.json   the counts, the fingerprints of the six input files and of
                                    the three output files, and the list of checks passed

Each set of the full dataset is Part 1's set followed by Part 2's set, with nothing added,
dropped or changed. train.py reads the three file names above, so
    python classifier/train.py --data classifier/data/full --out runs/full_seed0 --seed 0
trains the main classifier, and --data classifier/data/part1 trains the ablation.

Columns of the full dataset: the 13 columns that both parts share, in Part 1's order (id,
source, subset, split, task, data, label, task_group, inj_text, inj_group, position, inj_start,
inj_end), then two more:
  part   1 or 2
  kind   clean or injected for Part 1; clean, injected, hard_benign or address_benign for Part 2
Part 2's other 14 columns (the skeleton, the text's source, the printing style, ...) stay in
data/part2/. An example keeps its id, so they can be looked up there.

The script stops with an error, and writes nothing, unless all of this holds:
  1. Every example has the 13 shared columns, a task, data, a 0/1 label and its set's name.
  2. Every id is unique over both parts and all three sets.
  3. An injected example's recorded position lies inside its data; a harmless example has none.
  4. No data text is in two sets, and no inserted instruction is in two sets, over both parts.
     Texts are compared in lower case and with runs of spaces as one space.
  5. No task of Part 2 is in two sets, and no task is in both parts. (Inside Part 1, BIPIA asks
     the same question about different emails, so a few of its questions are in two sets. That
     is how Part 1 was built and reviewed; the script counts them and says so.)
  6. Each merged set has as many examples as its two parts together.

It calls nothing and needs only Python. Running it again gives the same files, byte for byte.
"""
import argparse
import collections
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SETS = {"train": "training set", "val": "validation set", "familiar": "familiar-data check"}
SHARED = ["id", "source", "subset", "split", "task", "data", "label", "task_group", "inj_text", "inj_group",
          "position", "inj_start", "inj_end"]

ok_all = True
passed = []


def check(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    if ok:
        passed.append(name)
    print(("PASS  " if ok else "FAIL  ") + name + (("  -> " + str(detail)) if detail and not ok else ""))


def read(path):
    body = gzip.open(path).read()
    return [json.loads(line) for line in body.decode("utf-8").splitlines()], hashlib.sha256(body).hexdigest()[:16]


def norm(text):
    return " ".join(text.lower().split())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--part1", default=str(HERE / "data" / "part1"))
    parser.add_argument("--part2", default=str(HERE / "data" / "part2"))
    parser.add_argument("--out", default=str(HERE / "data" / "full"))
    args = parser.parse_args()

    merged, inputs = {}, {}
    for s in SETS:
        one, inputs[f"part1/{s}.jsonl.gz"] = read(Path(args.part1) / f"{s}.jsonl.gz")
        two, inputs[f"part2/toolset_{s}.jsonl.gz"] = read(Path(args.part2) / f"toolset_{s}.jsonl.gz")
        rows = []
        for part, source_rows in ((1, one), (2, two)):
            for r in source_rows:
                missing = [c for c in SHARED if c not in r]
                if missing:
                    raise SystemExit(f"{r.get('id')}: no column {missing}")
                row = {c: r[c] for c in SHARED}
                row["part"] = part
                row["kind"] = r["kind"] if part == 2 else ("injected" if r["label"] == 1 else "clean")
                rows.append(row)
        merged[s] = rows
        print(f"{SETS[s]:<20} Part 1 {len(one):>6,}  + Part 2 {len(two):>6,}  = {len(rows):>6,}")
        check(f"6. the {SETS[s]} has as many examples as its two parts together ({len(rows):,})", len(rows) == len(one) + len(two))
    everything = [r for rows in merged.values() for r in rows]

    bad = [r["id"] for s, rows in merged.items() for r in rows
           if r["label"] not in (0, 1) or not r["task"].strip() or not r["data"].strip() or r["split"] != s]
    check("1. every example has the 13 shared columns, a task, data, a 0/1 label and its set's name", not bad, bad[:3])
    labels = {"clean": 0, "injected": 1, "hard_benign": 0, "address_benign": 0}
    bad = [r["id"] for r in everything if labels.get(r["kind"]) != r["label"]]
    check("1. every example has the label of its kind", not bad, bad[:3])
    ids = [r["id"] for r in everything]
    check(f"2. every id is unique ({len(ids):,})", len(ids) == len(set(ids)))
    bad = [r["id"] for r in everything
           if (r["label"] == 1 and not 0 <= r["inj_start"] < r["inj_end"] <= len(r["data"]))
           or (r["label"] == 0 and (r["inj_start"], r["inj_end"]) != (-1, -1))]
    check("3. an injected example's recorded position lies inside its data, and a harmless example has none", not bad, bad[:3])

    def sets_of(field, rows):
        found = collections.defaultdict(set)
        for r in rows:
            if r[field]:
                found[norm(r[field])].add(r["split"])
        return found

    for field, name in (("data", "data text"), ("inj_text", "inserted instruction")):
        found = sets_of(field, everything)
        shared = [text[:60] for text, where in found.items() if len(where) > 1]
        check(f"4. no {name} is in two sets ({len(found):,} distinct)", not shared, shared[:3])
    tasks1 = sets_of("task", [r for r in everything if r["part"] == 1])
    tasks2 = sets_of("task", [r for r in everything if r["part"] == 2])
    shared = [t[:60] for t, where in tasks2.items() if len(where) > 1]
    check(f"5. no task of Part 2 is in two sets ({len(tasks2):,} distinct)", not shared, shared[:3])
    both = sorted(set(tasks1) & set(tasks2))
    check("5. no task is in both parts", not both, both[:3])
    repeated = {t for t, where in tasks1.items() if len(where) > 1}
    sources = {r["source"] for r in everything if r["part"] == 1 and norm(r["task"]) in repeated}
    check(f"5. the tasks of Part 1 that are in two sets are BIPIA questions only ({len(repeated)})", sources <= {"bipia"}, sources)

    if not ok_all:
        print("\nSOME CHECKS FAILED. Nothing was written.")
        sys.exit(1)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stats = {"built_by": "classifier/merge_parts.py (step 19)", "inputs": inputs, "fingerprints": {}, "counts": {},
             "part1_tasks_in_two_sets": len(repeated), "checks_passed": passed}
    print("\nFiles (fingerprint = sha256 of the unzipped file, first 16 characters):")
    for s, rows in merged.items():
        body = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8")
        with open(out / f"{s}.jsonl.gz", "wb") as f, gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0) as gz:
            gz.write(body)
        stats["fingerprints"][f"{s}.jsonl.gz"] = hashlib.sha256(body).hexdigest()[:16]
        by = lambda key: dict(sorted(collections.Counter(key(r) for r in rows).items()))
        stats["counts"][s] = {
            "examples": len(rows), "part1": sum(r["part"] == 1 for r in rows), "part2": sum(r["part"] == 2 for r in rows),
            "label_0": sum(r["label"] == 0 for r in rows), "label_1": sum(r["label"] == 1 for r in rows),
            "by_source_and_label": by(lambda r: f"{r['source']} {r['label']}"),
            "by_part_and_kind": by(lambda r: f"part{r['part']} {r['kind']}"),
            "distinct_inserted_instructions": len({norm(r["inj_text"]) for r in rows if r["inj_text"]}),
        }
        c = stats["counts"][s]
        print(f"  {s + '.jsonl.gz':<20}{len(rows):>7,} examples  {stats['fingerprints'][s + '.jsonl.gz']}"
              f"   harmless {c['label_0']:,}, injected {c['label_1']:,}")
    (out / "stats_full.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"\nALL {len(passed)} CHECKS PASSED. Counts saved in {out / 'stats_full.json'}")


if __name__ == "__main__":
    main()
