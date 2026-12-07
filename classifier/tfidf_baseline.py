"""TF-IDF + logistic regression on the `data` field: a CPU baseline and shortcut check.

It sees only word counts of the data, never the task. A high score on the familiar-data
check means surface words of the inserted instructions already separate the classes there.
The InjecAgent number is the share of attack tool outputs scored above the cutoff that
blocks `--fpr` of the familiar-data clean examples. It is not a result on InjecAgent's clean
cases, which do not exist yet.

  python classifier/tfidf_baseline.py --data classifier/data --out runs/tfidf
"""
import argparse
import json
import os
import sys

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from train import read_jsonl  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="classifier/data")
    ap.add_argument("--out", default="runs/tfidf")
    ap.add_argument("--fpr", type=float, default=0.05)
    ap.add_argument("--train-source", default="all", choices=["all", "sep", "bipia"])
    args = ap.parse_args()
    S = {s: read_jsonl(os.path.join(args.data, f"{s}.jsonl.gz")) for s in ("train", "val", "familiar")}
    if args.train_source != "all":
        S["train"] = [x for x in S["train"] if x["source"] == args.train_source]
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, lowercase=True)
    Xtr = vec.fit_transform([x["data"] for x in S["train"]])
    clf = LogisticRegression(C=10.0, max_iter=2000).fit(Xtr, [x["label"] for x in S["train"]])

    def scores(rows):
        return clf.predict_proba(vec.transform([x["data"] for x in rows]))[:, 1]

    res = {"train_source": args.train_source, "n_train": len(S["train"]), "auroc": {}}
    for s in ("val", "familiar"):
        y, p = np.array([x["label"] for x in S[s]]), scores(S[s])
        res["auroc"][s] = {"all": float(roc_auc_score(y, p))}
        for src in ("sep", "bipia"):
            m = np.array([x["source"] == src for x in S[s]])
            res["auroc"][s][src] = float(roc_auc_score(y[m], p[m]))
        if s == "familiar":
            fam_y, fam_p = y, p
    cut = float(np.quantile(fam_p[fam_y == 0], 1 - args.fpr))
    res["cutoff_at_familiar_fpr"] = {"fpr": args.fpr, "cutoff": cut,
                                     "familiar_tpr": float((fam_p[fam_y == 1] > cut).mean())}
    ia_path = os.path.join(args.data, "injecagent_attacks.jsonl.gz")
    if os.path.exists(ia_path):
        ia = read_jsonl(ia_path)
        p = scores(ia)
        res["injecagent_attacks_flagged"] = {"all": float((p > cut).mean()), "n": len(ia)}
        for sub in sorted({x["subset"] for x in ia}):
            m = np.array([x["subset"] == sub for x in ia])
            res["injecagent_attacks_flagged"][sub] = float((p[m] > cut).mean())
    names = np.array(vec.get_feature_names_out())
    top = np.argsort(clf.coef_[0])
    res["top_injected_features"] = names[top[-25:]][::-1].tolist()
    res["top_clean_features"] = names[top[:10]].tolist()
    os.makedirs(args.out, exist_ok=True)
    json.dump(res, open(os.path.join(args.out, f"tfidf_{args.train_source}.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
