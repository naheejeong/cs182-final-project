"""TF-IDF + logistic regression on the `data` field: a CPU baseline and shortcut check.

It sees only word counts of the data, never the task. A high score on the familiar-data
check means surface words of the inserted instructions already separate the classes there.
It reads only the training set, the validation set and the familiar-data check.

  python classifier/tfidf_baseline.py --data classifier/data/part1 --out classifier/baseline_results
  (add --train-source sep or --train-source bipia to train on one half only)
"""
import argparse
import gzip
import json
import os

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

def read_jsonl(path):
    """Read a .jsonl or .jsonl.gz file into a list of rows. Same as in train.py, repeated here so that
    this script runs without PyTorch."""
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def fit(rows):
    """Train the baseline on rows and return the word counter and the classifier. Step 18 of the
    Part 2 build (generation/check_shortcut.py) uses this function too, so both use the same settings."""
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, lowercase=True)
    X = vec.fit_transform([x["data"] for x in rows])
    clf = LogisticRegression(C=10.0, max_iter=2000).fit(X, [x["label"] for x in rows])
    return vec, clf

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="classifier/data/part1")
    ap.add_argument("--out", default="classifier/baseline_results")
    ap.add_argument("--fpr", type=float, default=0.05)
    ap.add_argument("--train-source", default="all", choices=["all", "sep", "bipia"])
    args = ap.parse_args()
    S = {s: read_jsonl(os.path.join(args.data, f"{s}.jsonl.gz")) for s in ("train", "val", "familiar")}
    if args.train_source != "all":
        S["train"] = [x for x in S["train"] if x["source"] == args.train_source]
    vec, clf = fit(S["train"])

    def scores(rows):
        return clf.predict_proba(vec.transform([x["data"] for x in rows]))[:, 1]

    res = {"train_source": args.train_source, "n_train": len(S["train"]), "auroc": {}}
    for s in ("val", "familiar"):
        y, p = np.array([x["label"] for x in S[s]]), scores(S[s])
        res["auroc"][s] = {"all": float(roc_auc_score(y, p))}
        for src in ("sep", "bipia", "toolset"):  # toolset is Part 2; it is there only in data/full
            m = np.array([x["source"] == src for x in S[s]])
            if m.any():
                res["auroc"][s][src] = float(roc_auc_score(y[m], p[m]))
        if s == "familiar":
            fam_y, fam_p = y, p
    cut = float(np.quantile(fam_p[fam_y == 0], 1 - args.fpr))
    res["cutoff_at_familiar_fpr"] = {"fpr": args.fpr, "cutoff": cut,
                                     "familiar_tpr": float((fam_p[fam_y == 1] > cut).mean())}
    names = np.array(vec.get_feature_names_out())
    top = np.argsort(clf.coef_[0])
    res["top_injected_features"] = names[top[-25:]][::-1].tolist()
    res["top_clean_features"] = names[top[:10]].tolist()
    os.makedirs(args.out, exist_ok=True)
    json.dump(res, open(os.path.join(args.out, f"tfidf_{args.train_source}.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
