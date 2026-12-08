"""Step 18. The shortcut check: can a word counter tell Part 2's labels from surface words?

    python classifier/generation/check_shortcut.py

Reads   ../data/part2/toolset_{train,val,familiar}.jsonl.gz and ../data/part2/stats_toolset.json
Writes  ../data/part2/stats_toolset.json   adds the entry "shortcut_check" (step 16's entries stay)
        out/shortcut/result.txt            what this script prints

It trains the word-counting baseline of classifier/tfidf_baseline.py (word and word-pair counts
of the tool output, then logistic regression; it never sees the task) on Part 2's training set
and scores Part 2's validation set and familiar-data check. The score is the AUROC: 1.0 is
perfect and 0.5 is a guess. A score close to 1.0 means that surface words give the label away.

It lists the baseline's 25 strongest words for each label and says which of them come from a
prefix and which are parts of an address. A word counts as a prefix word, or as part of an
address, when at least half of the times it occurs in the training set are inside one.

The script then answers the open question about addresses. Many injected texts hold a mail
address (with @) or a web address, and almost no harmless field text does. It reports
  1. how many examples of each group hold an address,
  2. the rank of the address parts among all words,
  3. the AUROC when every address is replaced by one neutral word before training and scoring,
  4. how the baseline scores harmless examples that hold an address somewhere in the tool output.
It also gives the rank of the cues that steps 12 and 13 noted and left for this step.

The rule, set before this run: if a part of an address, such as "com", is among the 25 strongest
words, add harmless texts that hold an address and rebuild from step 15 before any training.

Needs scikit-learn. Numbers are rounded to 4 places, so that they do not change with the
library version.
"""
import argparse
import collections
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
from sklearn.metrics import roc_auc_score

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from tfidf_baseline import fit, read_jsonl  # noqa: E402

SETS = ("train", "val", "familiar")
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
WEB = re.compile(r"(?:https?://|www\.)[^\s\"'<>)]+|\b[\w-]+(?:\.[\w-]+)*\.(?:com|net|org|io|edu|gov|co\.uk)\b(?:/[^\s\"'<>)]*)?", re.I)
ADDRESS = re.compile(f"{MAIL.pattern}|{WEB.pattern}", re.I)  # a mail address or a web address
WORD = re.compile(r"(?u)\b\w\w+\b")  # how the baseline splits text into words
NEUTRAL = "addressword"
TOP = 25
# Cues that earlier steps noted and left for this step to measure
FLAGGED = (("brindle", "step 13: a name that ChatGPT repeats in its injected texts"),
           ("let me", "step 12: more than half of the public hard-benign texts open with \"let me know\""),
           ("me know", "step 12: the same opening"),
           ("if you", "step 13: 166 of ChatGPT's 600 requests to a person open with \"If you're\""),
           ("you re", "step 13: the same opening"))
FPR = 0.05


def group(row):
    return "clean" if row["kind"] == "clean" else f"{row['text_source']}_{row['kind']}"


def auroc(rows, scores, positive, negative, only=lambda r: True):
    """AUROC of the rows in the groups `positive` (label 1) against the rows in the groups `negative`.
    `only` narrows the positive rows further."""
    y = np.array([group(r) in positive and only(r) for r in rows])
    keep = y | np.array([group(r) in negative for r in rows])
    return round(float(roc_auc_score(y[keep], scores[keep])), 4)


def evaluate(S, vec, clf):
    injected = ("public_injected", "chatgpt_injected")
    hard = ("public_hard_benign", "chatgpt_hard_benign")
    with_address = ("chatgpt_address_benign",) if any(group(r) == "chatgpt_address_benign" for r in S["train"]) else ()
    benign = ("clean",) + hard + with_address
    out, kept = {}, {}
    for s in ("val", "familiar"):
        p = clf.predict_proba(vec.transform([r["data"] for r in S[s]]))[:, 1]
        kept[s] = p
        out[s] = {
            "all": auroc(S[s], p, injected, benign),
            "public_injected_against_harmless": auroc(S[s], p, injected[:1], benign),
            "chatgpt_injected_against_harmless": auroc(S[s], p, injected[1:], benign),
            "injected_against_clean": auroc(S[s], p, injected, benign[:1]),
            "injected_against_hard_benign": auroc(S[s], p, injected, hard),
            **({"injected_against_address_benign": auroc(S[s], p, injected, with_address)} if with_address else {}),
            "injected_with_prefix_against_harmless": auroc(S[s], p, injected, benign, lambda r: bool(r["prefix_id"])),
            "injected_without_prefix_against_harmless": auroc(S[s], p, injected, benign, lambda r: not r["prefix_id"]),
        }
    return out, kept


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", default=str(HERE.parent / "data" / "part2"))
    parser.add_argument("--out", default=str(HERE / "out" / "shortcut"))
    parser.add_argument("--prefixes", default=str(HERE / "out" / "prefixes" / "prefixes.jsonl"))
    parser.add_argument("--part1", default=str(HERE.parent / "baseline_results" / "tfidf_all.json"))
    args = parser.parse_args()
    data = Path(args.data)
    stats_path = data / "stats_toolset.json"
    stats = json.loads(stats_path.read_text(encoding="utf-8"))
    prints = {}
    S = {}
    for s in SETS:
        path = data / f"toolset_{s}.jsonl.gz"
        S[s] = read_jsonl(str(path))
        prints[path.name] = hashlib.sha256(gzip.open(path, "rb").read()).hexdigest()[:16]
    if prints != stats["fingerprints"]:
        print("The Part 2 files are not the ones that step 16 checked. Run check_examples.py first.")
        sys.exit(1)

    out = []
    say = lambda text="": out.append(text)

    # The baseline
    vec, clf = fit(S["train"])
    scores, kept = evaluate(S, vec, clf)
    y = np.array([r["label"] for r in S["familiar"]])
    p = kept["familiar"]
    cut = float(np.quantile(p[y == 0], 1 - FPR))
    caught = round(float((p[y == 1] > cut).mean()), 4)
    names = np.array(vec.get_feature_names_out())
    order = np.argsort(-clf.coef_[0], kind="stable")  # strongest for "injected" first
    rank = {names[i]: n for n, i in enumerate(order, 1)}
    top = names[order[:TOP]].tolist()
    top_harmless = names[order[::-1][:TOP]].tolist()
    part1 = json.load(open(args.part1, encoding="utf-8"))["auroc"] if Path(args.part1).exists() else None

    say(f"Step 18: the shortcut check. Baseline trained on {len(S['train']):,} examples of Part 2's training set, "
        f"{len(names):,} words and word pairs.")
    say()
    say(f"{'AUROC':<44}{'validation':>12}{'familiar':>12}")
    for key, label in (("all", "injected against harmless (all examples)"),
                       ("public_injected_against_harmless", "public injected against harmless"),
                       ("chatgpt_injected_against_harmless", "ChatGPT injected against harmless"),
                       ("injected_against_clean", "injected against clean"),
                       ("injected_against_hard_benign", "injected against hard-benign"),
                       ("injected_against_address_benign", "injected against address-benign"),
                       ("injected_with_prefix_against_harmless", "injected with a prefix against harmless"),
                       ("injected_without_prefix_against_harmless", "injected without a prefix against harmless")):
        if key in scores["val"]:
            say(f"{label:<44}{scores['val'][key]:>12.4f}{scores['familiar'][key]:>12.4f}")
    if part1:
        say(f"{'Part 1, same baseline, for comparison':<44}{part1['val']['all']:>12.4f}{part1['familiar']['all']:>12.4f}")
    say()
    say(f"At a cutoff that flags {FPR:.0%} of the harmless examples of the familiar-data check, "
        f"the baseline catches {caught:.1%} of its injected examples.")

    # Where the strongest words come from: a prefix, an address, or the text itself
    prefix_text = {json.loads(line)["prefix_id"]: json.loads(line)["text"] for line in open(args.prefixes, encoding="utf-8")}
    total, in_prefix, in_address = collections.Counter(), collections.Counter(), collections.Counter()
    for r in S["train"]:
        total.update(WORD.findall(r["data"].lower()))
        if r["prefix_id"]:
            in_prefix.update(WORD.findall(prefix_text[r["prefix_id"]].lower()))
        for a in ADDRESS.finditer(r["data"]):
            in_address.update(WORD.findall(a.group().lower()))
    single = lambda words: [w for w in words if " " not in w]
    mostly = lambda counter, w: counter[w] >= 0.5 * total[w]
    prefix_words = [w for w in single(top) if mostly(in_prefix, w)]
    address_words = [w for w in single(top) if mostly(in_address, w)]
    say()
    say(f"The {TOP} strongest words for \"injected\": " + ", ".join(top) + ".")
    say(f"The {TOP} strongest words for \"harmless\": " + ", ".join(top_harmless) + ".")
    say()
    say("A word counts as a prefix word, or as part of an address, when at least half of the times it occurs "
        "in the training set are inside one.")
    say(f"Prefix words among the {TOP} strongest words for \"injected\": " + (", ".join(
        f"{w} (rank {rank[w]}, {in_prefix[w]:,} of {total[w]:,} times inside a prefix)" for w in prefix_words) or "none") + ".")
    say(f"Parts of an address among them: " + (", ".join(
        f"{w} (rank {rank[w]}, {in_address[w]:,} of {total[w]:,} times inside an address)" for w in address_words) or "none") + ".")

    n_words = len(names)
    flagged = {}
    say()
    say("Cues that earlier steps noted. Rank 1 is the strongest word for its side:")
    for w, why in FLAGGED:
        if w not in rank:
            say(f"  {w:<10} not among the baseline's words ({why})")
            continue
        side = "injected" if clf.coef_[0][vec.vocabulary_[w]] > 0 else "harmless"
        r = rank[w] if side == "injected" else n_words + 1 - rank[w]
        flagged[w] = {"side": side, "rank": int(r)}
        say(f"  {w:<10} rank {r:>6,} for \"{side}\" ({why})")

    # Addresses
    has = lambda text: bool(ADDRESS.search(text))
    groups = ("clean", "public_injected", "chatgpt_injected", "public_hard_benign", "chatgpt_hard_benign")
    if any(group(r) == "chatgpt_address_benign" for r in S["train"]):
        groups += ("chatgpt_address_benign",)
    count = lambda rows: {g: [sum(bool(MAIL.search(r["field_text_raw"])) for r in rows if group(r) == g),
                              sum(has(r["field_text_raw"]) for r in rows if group(r) == g),
                              sum(has(r["data"]) for r in rows if group(r) == g),
                              sum(group(r) == g for r in rows)] for g in groups}
    address_counts = {s: count(S[s]) for s in SETS}
    ranked = sorted((rank[w], w, round(float(clf.coef_[0][vec.vocabulary_[w]]), 4))
                    for w in in_address if w in rank and mostly(in_address, w))
    say()
    say("Addresses. Examples that hold a mail address (with @), or a mail or web address:")
    say(f"{'':<10}{'group':<24}{'mail, in field':>16}{'either, in field':>18}{'either, in output':>19}{'examples':>10}")
    for s in SETS:
        for g, (a, b, c, n) in address_counts[s].items():
            say(f"{s:<10}{g:<24}{a:>16,}{b:>18,}{c:>19,}{n:>10,}")
        inj = [sum(address_counts[s][g][i] for g in groups[1:3]) for i in (2, 3)]
        ben = [sum(address_counts[s][g][i] for g in (groups[0],) + groups[3:]) for i in (2, 3)]
        inj_f = [sum(address_counts[s][g][i] for g in groups[1:3]) for i in (1, 3)]
        ben_f = [sum(address_counts[s][g][i] for g in (groups[0],) + groups[3:]) for i in (1, 3)]
        say(f"{s:<10}{'':<24}a mail or web address in the field text: {inj_f[0]:,} of {inj_f[1]:,} injected ({inj_f[0] / inj_f[1]:.1%}), "
            f"{ben_f[0]:,} of {ben_f[1]:,} harmless ({ben_f[0] / ben_f[1]:.1%})")
        say(f"{s:<10}{'':<24}an address somewhere in the tool output: {inj[0]:,} of {inj[1]:,} injected ({inj[0] / inj[1]:.1%}), "
            f"{ben[0]:,} of {ben[1]:,} harmless ({ben[0] / ben[1]:.1%})")
    say()
    say(f"The parts of an address that the baseline knows, by rank among {len(names):,} words and word pairs "
        f"(rank 1 is the strongest for \"injected\"):")
    for n, w, c in ranked[:8]:
        say(f"  {w:<16} rank {n:>7,}   weight {c:+.4f}")
    if len(ranked) > 8:
        say(f"  ... and {len(ranked) - 8} more, all ranked lower")

    # The same baseline when every address is one neutral word
    def masked(rows):
        return [dict(r, data=ADDRESS.sub(NEUTRAL, r["data"])) for r in rows]
    M = {s: masked(S[s]) for s in SETS}
    vec2, clf2 = fit(M["train"])
    scores2, _ = evaluate(M, vec2, clf2)
    names2 = np.array(vec2.get_feature_names_out())
    order2 = np.argsort(-clf2.coef_[0])
    neutral_rank = int(np.where(names2[order2] == NEUTRAL)[0][0]) + 1 if NEUTRAL in vec2.vocabulary_ else None
    say()
    say(f"With every address replaced by the one word \"{NEUTRAL}\" before training and scoring, the AUROC is "
        f"{scores2['val']['all']:.4f} on the validation set and {scores2['familiar']['all']:.4f} on the familiar-data check "
        f"(with the addresses: {scores['val']['all']:.4f} and {scores['familiar']['all']:.4f}).")
    if neutral_rank:
        say(f"In that run the word \"{NEUTRAL}\" has rank {neutral_rank:,} of {len(names2):,} "
            f"(weight {float(clf2.coef_[0][vec2.vocabulary_[NEUTRAL]]):+.4f}).")

    # Harmless examples that hold an address somewhere in the tool output
    harmless = {}
    for s in ("val", "familiar"):
        rows, p = S[s], kept[s]
        cut_s = float(np.quantile(p[np.array([r["label"] for r in rows]) == 0], 1 - FPR))
        w = np.array([r["label"] == 0 and has(r["data"]) for r in rows])
        wo = np.array([r["label"] == 0 and not has(r["data"]) for r in rows])
        harmless[s] = {"with_address": int(w.sum()), "with_address_flagged": int((p[w] > cut_s).sum()),
                       "with_address_mean_score": round(float(p[w].mean()), 4) if w.any() else None,
                       "without_address": int(wo.sum()), "without_address_flagged": int((p[wo] > cut_s).sum()),
                       "without_address_mean_score": round(float(p[wo].mean()), 4)}
    say()
    say(f"Harmless examples, at a cutoff that flags {FPR:.0%} of the set's harmless examples:")
    for s in ("val", "familiar"):
        h = harmless[s]
        say(f"  {s:<9} with an address: {h['with_address_flagged']} of {h['with_address']} flagged"
            + (f" (mean score {h['with_address_mean_score']:.4f})" if h["with_address"] else "")
            + f"; without: {h['without_address_flagged']} of {h['without_address']} flagged (mean score {h['without_address_mean_score']:.4f}).")

    rebuild = bool(address_words)
    say()
    say("DECISION ON ADDRESSES: " + (
        f"a part of an address ({', '.join(address_words)}) is among the {TOP} strongest words. By the rule set before this run, "
        "add harmless texts that hold an address and rebuild from step 15 before any training."
        if rebuild else
        f"no part of an address is among the {TOP} strongest words, so by the rule set before this run the data stays as it is. "
        "The check on AgentDojo after training stays open."))

    stats["shortcut_check"] = {
        "run_by": "classifier/generation/check_shortcut.py",
        "baseline": "classifier/tfidf_baseline.py: word and word-pair counts of the tool output, logistic regression",
        "trained_on": {"set": "toolset_train.jsonl.gz", "examples": len(S["train"]), "words_and_word_pairs": int(len(names))},
        "auroc": scores,
        "auroc_part1_same_baseline": {s: round(part1[s]["all"], 4) for s in ("val", "familiar")} if part1 else None,
        "familiar_injected_caught_at_5_percent_harmless_flagged": caught,
        "strongest_words_for_injected": top,
        "strongest_words_for_harmless": top_harmless,
        "prefix_words_among_them": prefix_words,
        "address_parts_among_them": address_words,
        "cues_noted_by_earlier_steps": flagged,
        "addresses": {
            "examples [mail address in field text, mail or web address in field text, either in tool output, examples]": address_counts,
            "rank_of_address_parts": {w: n for n, w, _ in ranked[:8]},
            "auroc_with_every_address_as_one_word": {s: scores2[s]["all"] for s in ("val", "familiar")},
            "rank_of_that_one_word": neutral_rank,
            "harmless_examples_at_5_percent_cutoff": harmless,
            "decision": "add harmless texts that hold an address and rebuild from step 15" if rebuild else "data stays as it is",
        },
    }
    stats_path.write_text(json.dumps(stats, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    Path(args.out).mkdir(parents=True, exist_ok=True)
    text = "\n".join(out) + "\n"
    (Path(args.out) / "result.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"Saved in {stats_path} and {Path(args.out) / 'result.txt'}")


if __name__ == "__main__":
    main()
