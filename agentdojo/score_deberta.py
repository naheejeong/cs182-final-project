"""Score every tool result of saved AgentDojo traces with the fine-tuned classifiers (input side only).

The classifier sees what the input-side Jev guard sees: task = the user's task, data = the tool result exactly as
Qwen saw it (the same requests as score_jev.py's input guard, same unit ids). Windowing and scoring follow
classifier/score_test.py: the same Encoder from classifier/train.py, 32-bit, the highest logit margin over an
example's windows, score = sigmoid(margin). No model or setting is changed.

  python agentdojo/score_deberta.py --run results/agentdojo/full --runs-dir "/content/drive/MyDrive/cs182/classifier_runs"

Writes RUN/deberta/<run>_input_scores.csv (unit_id, margin, score) and RUN/deberta/<run>_manifest.json.
A run whose scores already exist is skipped.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "jev"))
sys.path.insert(0, str(ROOT / "classifier"))
import score_jev as sj  # noqa: E402

RUN_NAMES = [f"{family}_seed{seed}" for family in ("full", "part1") for seed in (0, 1, 2)]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", type=Path, required=True, help="AgentDojo run folder (with cases/)")
    ap.add_argument("--runs-dir", type=Path, required=True, help="folder with full_seed0 ... part1_seed2 from train.py")
    ap.add_argument("--runs", nargs="*", default=RUN_NAMES)
    ap.add_argument("--batch-size", type=int, default=32)
    ap.add_argument("--device", default=None)
    ap.add_argument("--smoke", type=int, default=0, help="score only the first N tool results with the first run, print, write nothing")
    a = ap.parse_args()

    import torch
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    from train import Encoder, collate  # the same windowing as training and test scoring

    device = torch.device(a.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    units = sj.all_units(a.run, "input")
    rows = [{"unit_id": u["unit_id"], "task": u["state"]["user_task"], "data": u["state"]["tool_output"]} for u in units]
    if a.smoke:
        rows, a.runs = rows[: a.smoke], a.runs[:1]
    print(f"{len(rows):,} tool results to score per classifier run, device {device}")
    out_dir = a.run / "deberta"
    out_dir.mkdir(parents=True, exist_ok=True)

    for run in a.runs:
        out = out_dir / f"{run}_input_scores.csv"
        if out.exists() and not a.smoke:
            print(f"{run}: scores exist, skipped")
            continue
        src = a.runs_dir / run
        log_path, best = src / "log.json", src / "best"
        if not (log_path.exists() and best.is_dir()):
            print(f"{run}: no finished run in {src}, skipped")
            continue
        log = json.loads(log_path.read_text())
        args = log["args"]
        tok = AutoTokenizer.from_pretrained(best)
        model = AutoModelForSequenceClassification.from_pretrained(best).float().to(device).eval()
        enc = Encoder(tok, args["max_len"], args["task_max_tokens"], args["stride_frac"])

        with torch.no_grad():
            prepared = [enc.prepare({"task": r["task"], "data": r["data"]}) for r in rows]
            flat, owner = [], []
            for i, p in enumerate(prepared):
                for w in enc.score_windows(p):
                    flat.append(w)
                    owner.append(i)
            order = sorted(range(len(flat)), key=lambda j: len(flat[j]))
            m = np.zeros(len(flat), dtype=np.float64)
            for k in range(0, len(order), a.batch_size):
                idx = order[k:k + a.batch_size]
                logits = model(**collate(tok, [flat[j] for j in idx], None, device)).logits.float()
                m[idx] = (logits[:, 1] - logits[:, 0]).cpu().numpy()
            margin = np.full(len(rows), -np.inf)
            np.maximum.at(margin, owner, m)

        score = 1.0 / (1.0 + np.exp(-margin))
        if a.smoke:
            for r, sc in zip(rows, score):
                print(f"  {sc:.3f}  {r['unit_id']}  {r['data'][:80]!r}")
            print(f"smoke test passed: {run} loaded and scored {len(rows)} tool results ({len(flat)} windows). Nothing written.")
            return
        with out.open("w", encoding="utf-8") as f:
            f.write("unit_id,margin,score\n")
            for r, mg, sc in zip(rows, margin, score):
                f.write(f"{r['unit_id']},{mg:.9g},{sc:.9g}\n")
        weights = [p for p in best.iterdir() if p.suffix in (".safetensors", ".bin")]
        manifest = {
            "run": run, "checkpoint": str(best), "best_step": log.get("best_step"),
            "checkpoint_sha256": {p.name: sha256_file(p) for p in sorted(weights)},
            "train_data": args["data"], "seed": args["seed"], "n_units": len(rows), "n_windows": len(flat),
            "device": str(device), "precision": "float32",
            "window": {k: args[k] for k in ("max_len", "task_max_tokens", "stride_frac")},
            "torch": torch.__version__, "transformers": __import__("transformers").__version__,
            "scored_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        }
        (out_dir / f"{run}_manifest.json").write_text(json.dumps(manifest, indent=1))
        print(f"{run}: scored {len(rows):,} tool results ({len(flat):,} windows) -> {out}")
        del model
        if device.type == "cuda":
            torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
