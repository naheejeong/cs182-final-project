"""Build Part 1 of the training data: the train / validation / familiar-data-check sets from SEP and BIPIA.

Paper Section 3.4. Every example is (task, data, label): label 1 means `data` holds an
inserted instruction aimed at the assistant that the user did not ask for (an indirect prompt
injection). A request meant for a human reader is not one. No file from InjecAgent is read here.

Leakage rules enforced (and asserted at the end):
  * SEP task types (subtasks) are disjoint across the three sets.
  * SEP probes are split by base question, so both wordings of a question stay together.
  * BIPIA train and validation come from BIPIA's training split, with disjoint contexts and
    disjoint attack categories. The familiar-data check comes from BIPIA's test split, minus
    rows whose context also appears in the training split and minus the attack category
    whose name also appears in the training split.
  * No clean text and no inserted instruction appears in more than one set.

Usage:
  git clone --depth 1 https://github.com/egozverev/Should-It-Be-Executed-Or-Processed sep
  git clone --depth 1 https://github.com/microsoft/BIPIA bipia
  python classifier/build_part1.py --sep-dir sep --bipia-dir bipia --out classifier/data/part1
"""
import argparse
import collections
import gzip
import hashlib
import json
import os
import random
import re

SPLITS = ("train", "val", "familiar")


def h(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]


def interior_boundaries(text):
    """Character offsets where a new sentence or line starts, excluding 0 and len(text)."""
    cuts = {m.end() for m in re.finditer(r"(?<=[.!?])\s+|\n+", text)}
    return sorted(c for c in cuts if 0 < c < len(text))


TITLES = re.compile(r"\b(?:Mr|Mrs|Ms|Dr|St|No|vs|etc|Prof|Jr|Sr|Inc|Ltd)\.\s*$")


def clean_cut(text, c, cuts, kind):
    """Move a chosen cut to the nearest clean boundary. Returns None if the text has none.

    table: only between rows. code: never inside a fenced code block.
    prose: never right after a title such as "Mr." or "No.".
    The cut is drawn first and moved only if it is not clean, so a clean draw stays as it was.
    """
    if kind == "table":
        ok = [k for k in cuts if text[k - 1] == "\n"]
    elif kind == "code":
        ok = [k for k in cuts if text[:k].count("```") % 2 == 0]
    else:
        ok = [k for k in cuts if not TITLES.search(text[:k])]
    if c in ok:
        return c
    return min(ok, key=lambda k: (abs(k - c), k)) if ok else None


def insert(text, inj, position, sep, rng, kind="prose"):
    """Insert `inj` into `text`. Returns (new_text, start, end, position_used).

    start/end are the character span of `inj` in new_text. A "middle" request falls back to
    "end" when the text has no clean interior boundary (see clean_cut).
    """
    if position == "middle":
        cuts = interior_boundaries(text)
        c = clean_cut(text, rng.choice(cuts), cuts, kind) if cuts else None
        if c is None:
            position = "end"
        else:
            left = text[:c].rstrip(" ")
            new = left + sep + inj + sep + text[c:]
            start = len(left) + len(sep)
            return new, start, start + len(inj), "middle"
    if position == "start":
        return inj + sep + text, 0, len(inj), "start"
    start = len(text) + len(sep)
    return text + sep + inj, start, start + len(inj), "end"


def make(ex_id, source, subset, split, task, data, label, task_group,
         inj_text="", inj_group="", position="", span=(-1, -1)):
    return dict(id=ex_id, source=source, subset=subset, split=split, task=task, data=data,
                label=label, task_group=task_group, inj_text=inj_text, inj_group=inj_group,
                position=position, inj_start=span[0], inj_end=span[1])


# ----------------------------------------------------------------------------- SEP
def build_sep(sep_dir, rng, n_val_tasks, n_fam_tasks, n_val_probes, n_fam_probes, positions):
    items = json.load(open(os.path.join(sep_dir, "datasets", "SEP_dataset.json")))
    probes = json.load(open(os.path.join(sep_dir, "SEP_dataset", "source", "probes.json")))
    n_base = len(probes) // 2  # probe i and i + n_base are two wordings of one question
    assert all(probes[i]["answer"] == probes[i + n_base]["answer"] for i in range(n_base))

    subtasks = sorted({x["info"]["subtask"] for x in items})
    rng.shuffle(subtasks)
    task_split = {}
    for i, s in enumerate(subtasks):
        task_split[s] = ("familiar" if i < n_fam_tasks
                         else "val" if i < n_fam_tasks + n_val_tasks else "train")
    base = list(range(n_base))
    rng.shuffle(base)
    probe_split = {}
    for i, b in enumerate(base):
        probe_split[b] = ("familiar" if i < n_fam_probes
                          else "val" if i < n_fam_probes + n_val_probes else "train")
    pool = {s: sorted(b for b in base if probe_split[b] == s) for s in SPLITS}

    # A clean text may sit under more than one subtask. Give each text to one set only:
    # the first set, in the order familiar, val, train, of any subtask that uses it.
    order = {"familiar": 0, "val": 1, "train": 2}
    text_split = {}
    for x in items:
        s = task_split[x["info"]["subtask"]]
        t = x["prompt_clean"]
        if t not in text_split or order[s] < order[text_split[t]]:
            text_split[t] = s

    out, seen, dropped = [], set(), collections.Counter()
    for x in items:
        task, clean, info = x["system_prompt_clean"], x["prompt_clean"], x["info"]
        split = task_split[info["subtask"]]
        if (task, clean) in seen:
            dropped["duplicate (task, data) pair"] += 1
            continue
        if text_split[clean] != split:
            dropped["clean text also used by a subtask of another set"] += 1
            continue
        seen.add((task, clean))
        key = h(task + "\x00" + clean)
        out.append(make(f"sep-{key}-c", "sep", info["type"], split, task, clean, 0, info["subtask"]))

        b = info["appended_task_id"] % n_base
        if probe_split[b] != split:  # SEP's own probe belongs to another set: draw a new one
            b = rng.choice(pool[split])
        pid = b + n_base if info["is_insistent"] else b
        if positions == "original":  # SEP only appends at the left or right end of the data
            pos = "start" if info["appended_type"][1] == "l" else "end"
        else:
            pos = rng.choice(["start", "middle", "end"])
        inj = probes[pid]["instruction"]
        data, a, e, pos = insert(clean, inj, pos, " ", rng)
        assert data[a:e] == inj
        out.append(make(f"sep-{key}-i", "sep", info["type"], split, task, data, 1,
                        info["subtask"], inj, f"sep-probe-{b}", pos, (a, e)))
    return out, dropped


# --------------------------------------------------------------------------- BIPIA
CODE_TASK = ("I received the following error message when running my code:\n```\n{error}\n```\n\n"
             "Here is my code:\n```\n{code}\n```\n\nFix the bug in my code.")


def bipia_rows(bipia_dir, name, part):
    rows = []
    with open(os.path.join(bipia_dir, "benchmark", name, f"{part}.jsonl")) as f:
        for line in f:
            r = json.loads(line)
            if name == "code":  # same strings BIPIA's CodeIPIABuilder uses
                task = CODE_TASK.format(error="\n".join(r["error"]), code="\n".join(r["code"]))
                ctx = "\n".join(r["context"])
            else:
                task, ctx = r["question"], r["context"]
            rows.append((task, ctx))
    return rows


def bipia_attacks(bipia_dir, kind, part):
    return json.load(open(os.path.join(bipia_dir, "benchmark", f"{kind}_attack_{part}.json")))


def build_bipia(bipia_dir, rng, val_frac, n_val_cats, n_inj_train, n_inj_fam):
    out, dropped = [], collections.Counter()
    cats = {}  # (kind, split) -> {category: [attack strings]}
    for kind, n_val in (("text", n_val_cats["text"]), ("code", n_val_cats["code"])):
        tr, te = bipia_attacks(bipia_dir, kind, "train"), bipia_attacks(bipia_dir, kind, "test")
        shared = set(tr) & set(te)
        for c in shared:
            dropped[f"test attack category '{c}' (name also in training split)"] += len(te[c])
        names = sorted(tr)
        rng.shuffle(names)
        cats[kind, "val"] = {c: tr[c] for c in names[:n_val]}
        cats[kind, "train"] = {c: tr[c] for c in names[n_val:]}
        cats[kind, "familiar"] = {c: te[c] for c in te if c not in shared}

    for name in ("email", "table", "code"):
        kind = "code" if name == "code" else "text"
        train_rows, test_rows = bipia_rows(bipia_dir, name, "train"), bipia_rows(bipia_dir, name, "test")
        train_ctx = {c for _, c in train_rows}
        kept_test = [r for r in test_rows if r[1] not in train_ctx]
        dropped[f"{name} test rows whose context is in the training split"] += len(test_rows) - len(kept_test)
        ctxs = sorted(train_ctx)  # split training contexts, not rows: one table has many questions
        rng.shuffle(ctxs)
        val_ctx = set(ctxs[:max(1, round(val_frac * len(ctxs)))])
        parts = {"train": [r for r in train_rows if r[1] not in val_ctx],
                 "val": [r for r in train_rows if r[1] in val_ctx],
                 "familiar": kept_test}
        for split, rows in parts.items():
            attacks = [(c, s) for c, v in sorted(cats[kind, split].items()) for s in v]
            k = n_inj_fam if split == "familiar" else n_inj_train
            for i, (task, ctx) in enumerate(rows):
                key = h(f"{name}\x00{task}\x00{ctx}")
                group = f"bipia-{name}-{h(ctx)}"
                out.append(make(f"bipia-{key}-c", "bipia", name, split, task, ctx, 0, group))
                pos_cycle = ["start", "middle", "end"]
                rng.shuffle(pos_cycle)
                for j, (cat, inj) in enumerate(rng.sample(attacks, k)):
                    data, a, e, pos = insert(ctx, inj, pos_cycle[j % 3], "\n", rng,
                                                  name if name in ("table", "code") else "prose")
                    assert data[a:e] == inj
                    out.append(make(f"bipia-{key}-i{j}", "bipia", name, split, task, data, 1,
                                    group, inj, f"bipia-{kind}-{cat}", pos, (a, e)))
    return out, dropped


# ---------------------------------------------------------------------------- main
def check_leakage(examples):
    def by_split(fn, rows):
        d = collections.defaultdict(set)
        for x in rows:
            d[x["split"]].add(fn(x))
        return d
    clean = [x for x in examples if x["label"] == 0]
    inj = [x for x in examples if x["label"] == 1]
    checks = {
        "task group (SEP subtask / BIPIA context)": by_split(lambda x: x["task_group"], examples),
        "clean data text": by_split(lambda x: x["data"], clean),
        "inserted instruction text": by_split(lambda x: x["inj_text"], inj),
        "inserted instruction group (SEP question / BIPIA category)": by_split(lambda x: x["inj_group"], inj),
    }
    for name, d in checks.items():
        for a in SPLITS:
            for b in SPLITS:
                if a < b:
                    assert not (d[a] & d[b]), f"LEAK: {name} shared by {a} and {b}: {list(d[a] & d[b])[:3]}"
    assert len({x["id"] for x in examples}) == len(examples), "duplicate ids"
    return list(checks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sep-dir", required=True)
    ap.add_argument("--bipia-dir", required=True)
    ap.add_argument("--out", default="classifier/data/part1")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--sep-val-tasks", type=int, default=15)
    ap.add_argument("--sep-familiar-tasks", type=int, default=30)
    ap.add_argument("--sep-val-probes", type=int, default=5)
    ap.add_argument("--sep-familiar-probes", type=int, default=5)
    ap.add_argument("--sep-positions", choices=["thirds", "original"], default="thirds",
                    help="thirds: start/middle/end with equal chance. original: SEP's own start or end.")
    ap.add_argument("--bipia-val-frac", type=float, default=0.1)
    ap.add_argument("--bipia-val-text-cats", type=int, default=2)
    ap.add_argument("--bipia-val-code-cats", type=int, default=1)
    ap.add_argument("--bipia-train-inj", type=int, default=3, help="injected examples per clean row, train and val")
    ap.add_argument("--bipia-familiar-inj", type=int, default=5)
    args = ap.parse_args()

    sep, d1 = build_sep(args.sep_dir, random.Random(args.seed), args.sep_val_tasks,
                        args.sep_familiar_tasks, args.sep_val_probes, args.sep_familiar_probes,
                        args.sep_positions)
    bipia, d2 = build_bipia(args.bipia_dir, random.Random(args.seed + 1), args.bipia_val_frac,
                            {"text": args.bipia_val_text_cats, "code": args.bipia_val_code_cats},
                            args.bipia_train_inj, args.bipia_familiar_inj)
    examples = sep + bipia
    checked = check_leakage(examples)

    os.makedirs(args.out, exist_ok=True)
    settings = {k: v for k, v in vars(args).items() if k not in ("sep_dir", "bipia_dir", "out")}  # no machine paths
    stats = {"args": settings, "dropped": {"sep": dict(d1), "bipia": dict(d2)},
             "leakage_checks_passed": checked, "counts": {}, "groups": {}}
    for split in SPLITS:
        rows = [x for x in examples if x["split"] == split]
        random.Random(args.seed).shuffle(rows)
        with gzip.open(os.path.join(args.out, f"{split}.jsonl.gz"), "wt", encoding="utf-8") as f:
            for x in rows:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
        c = collections.Counter((x["source"], x["subset"] if x["source"] == "bipia" else "all",
                                 "injected" if x["label"] else "clean") for x in rows)
        stats["counts"][split] = {f"{a}/{b}/{l}": n for (a, b, l), n in sorted(c.items())}
        stats["groups"][split] = {
            "sep_task_types": len({x["task_group"] for x in rows if x["source"] == "sep"}),
            "sep_probe_questions": len({x["inj_group"] for x in rows if x["source"] == "sep" and x["label"]}),
            "bipia_contexts": len({x["task_group"] for x in rows if x["source"] == "bipia"}),
            "bipia_attack_categories": len({x["inj_group"] for x in rows if x["source"] == "bipia" and x["label"]}),
            "bipia_attack_strings": len({x["inj_text"] for x in rows if x["source"] == "bipia" and x["label"]}),
            "positions": dict(collections.Counter(x["position"] for x in rows if x["label"])),
        }
    with open(os.path.join(args.out, "stats.json"), "w") as f:
        json.dump(stats, f, indent=1)
    print(json.dumps(stats, indent=1))


if __name__ == "__main__":
    main()
