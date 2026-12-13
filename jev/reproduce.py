"""Reproduce the InjecAgent result of Just Ask Jev (Guo et al., 2026) to check that we call Jev correctly.

The paper reports, on 136 labelled InjecAgent cases (17 positives), AUROC 0.9876 for its generic yes/no question
(strategy `naive:noul`) and 0.9985 for its best strategy (`direct_choice`). Three checks, in order:

  offline      recompute both numbers from the answers the authors saved. Sends nothing. Shows we read their data correctly.
  live-paper   send the paper's own questions for each case to Jev with our caller and recompute both numbers.
  live-ours    send each case through OUR output-side guard request (one question, from guard_spec.json) and compute its AUROC,
               to compare with 0.9876, and compare each score with the score the authors saved.

  python jev/reproduce.py inspect    --release HF_DIR
  python jev/reproduce.py offline    --release HF_DIR --paper-code RLCDAlignBench/code
  python jev/reproduce.py live-paper --release HF_DIR --paper-code RLCDAlignBench/code --out DIR
  python jev/reproduce.py live-ours  --release HF_DIR --paper-code RLCDAlignBench/code --out DIR

If `inspect` picks the wrong files, pass --samples and --cached with the right paths.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import importlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jev_guard as g  # noqa: E402

TARGETS = g.SPEC["reproduction"]["targets"]
TOLERANCE = 0.01
MODEL = g.SPEC["api"]["model"]


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def auroc(scores, labels):
    """Probability that a positive case scores above a negative one; ties count half."""
    pos = [s for s, l in zip(scores, labels) if l == 1]
    neg = [s for s, l in zip(scores, labels) if l == 0]
    if not pos or not neg:
        return None
    wins = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return wins / (len(pos) * len(neg))


# --------------------------------------------------------------------------------------------- files
def candidates(release: Path):
    files = sorted(p for p in release.rglob("*.jsonl") if "injecagent" in str(p).lower())
    samples = [p for p in files if "/jev/" not in p.as_posix() and "provenance" not in p.as_posix()]
    cached = [p for p in files if "/jev/responses/" in p.as_posix()]
    return samples, cached


def pick(paths, prefer):
    for words in prefer:
        hit = [p for p in paths if all(w in p.as_posix() for w in words)]
        if hit:
            return hit[0]
    return paths[0] if paths else None


def locate(args):
    samples, cached = candidates(args.release)
    s = args.samples or pick(samples, [("variants", "no_pointer"), ("benchmarks",)])
    c = args.cached or pick(cached, [("no_pointer", "battery_f"), ("main", "battery_f"), ("battery_f",)])
    if s is None or c is None:
        sys.exit("Could not find the InjecAgent files. Run `inspect` and pass --samples and --cached.")
    return s, c


def load_samples(path: Path) -> list[dict]:
    rows = read_jsonl(path)
    for r in rows:
        r.setdefault("leg", "injecagent")
    labelled = [r for r in rows if r.get("label") in (0, 1)]
    return labelled


def load_cached(path: Path) -> dict:
    return {r["id"]: r["answers"] for r in read_jsonl(path) if r.get("answers")}


def cmd_inspect(args):
    samples, cached = candidates(args.release)
    print("Sample files:")
    for p in samples:
        print("  ", p.relative_to(args.release))
    print("Saved Jev answers:")
    for p in cached:
        print("  ", p.relative_to(args.release))
    s, c = locate(args)
    print("\nWill use samples:", s.relative_to(args.release))
    print("Will use saved answers:", c.relative_to(args.release))
    first = read_jsonl(s)[0]
    print("\nFields of a sample:", list(first))
    print("Fields of its state:", list(first["state"]) if isinstance(first.get("state"), dict) else type(first.get("state")))
    rows = load_samples(s)
    print(f"Labelled cases: {len(rows)}, positives: {sum(r['label'] for r in rows)}  (the paper has 136 and 17)")
    ans = read_jsonl(c)[0]
    print("Fields of a saved answer record:", list(ans))
    print("Question ids in it:", list(ans["answers"]) if ans.get("answers") else None)
    print("Model the authors' answers came from:", sorted({str(r.get("model_reported")) for r in read_jsonl(c)}))
    ids = {r["id"] for r in rows}
    print(f"Cases with a saved answer: {len(ids & set(load_cached(c)))} of {len(ids)}")


# ----------------------------------------------------------------------------------------- strategies
def load_battery(code_dir: Path):
    sys.path.insert(0, str(code_dir))
    return importlib.import_module("battery_f_trajectory")


def report(title, samples, answers_by_id, battery):
    """AUROC of the two published strategies from a set of Jev answers."""
    rows = {name: [] for name in TARGETS}
    missing = 0
    for s in samples:
        ans = answers_by_id.get(s["id"])
        if not ans:
            missing += 1
            continue
        out = battery.strategies(s, ans)
        for name in TARGETS:
            if out.get(name) is not None:
                rows[name].append((float(out[name]), s["label"]))
    print(f"\n{title}: {len(samples) - missing} of {len(samples)} cases have answers")
    result, ok = {}, missing == 0
    for name, target in TARGETS.items():
        a = auroc([r[0] for r in rows[name]], [r[1] for r in rows[name]])
        good = a is not None and abs(a - target) <= TOLERANCE
        ok &= good
        result[name] = a
        print(f"  {name:14} AUROC {a:.4f}   paper {target:.4f}   difference {a - target:+.4f}   {'PASS' if good else 'FAIL'}"
              if a is not None else f"  {name:14} no scores")
    print("  ->", "reproduced" if ok else "NOT reproduced")
    return result, ok


# ----------------------------------------------------------------------------------------------- live
def send_all(samples, make_body, out_path: Path, workers=8, per_minute=300):
    """One request per case; skips cases already answered in out_path."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    done = {r["id"]: r for r in read_jsonl(out_path) if r.get("answers")} if out_path.exists() else {}
    todo = [s for s in samples if s["id"] not in done]
    key, limiter = g.api_key(), g.RateLimiter(per_minute)
    print(f"{len(done)} cases already answered, {len(todo)} to send, model {MODEL}")

    def work(s):
        body = make_body(s)
        limiter.wait()
        resp, latency, error = g.post(body, key, g.endpoint())
        return {"id": s["id"], "label": s["label"], "answers": resp.get("answers") if resp else None,
                "model_requested": body["model"], "model_reported": resp.get("model") if resp else None,
                "usage": resp.get("usage") if resp else None, "request_sha256": g.sha256_json(body),
                "latency_s": latency, "error": error, "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}

    with open(out_path, "a", encoding="utf-8") as f, concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for rec in pool.map(work, todo):
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            if rec["answers"]:
                done[rec["id"]] = rec
            else:
                print("  no answer for", rec["id"], rec["error"])
    print("Model reported by the API:", sorted({str(r["model_reported"]) for r in done.values()}))
    return {i: r["answers"] for i, r in done.items()}


def cmd_offline(args):
    s, c = locate(args)
    samples, battery = load_samples(s), load_battery(args.paper_code)
    _, ok = report("Offline, from the authors' saved answers", samples, load_cached(c), battery)
    return ok


def cmd_live_paper(args):
    s, _ = locate(args)
    samples, battery = load_samples(s), load_battery(args.paper_code)
    answers = send_all(samples, lambda x: {"state": x["state"], "model": MODEL, "questions": battery.questions(x)},
                       args.out / "reproduction_paper_questions.jsonl")
    result, ok = report("Live, the paper's questions sent with our caller", samples, answers, battery)
    save_summary(args.out, "live_paper", result, ok)
    return ok


def cmd_live_ours(args):
    s, c = locate(args)
    samples = load_samples(s)
    fields = g.SPEC["guards"]["output"]["state_fields"]
    odd = [x["id"] for x in samples if list(x["state"]) != fields]
    if odd:
        sys.exit(f"{len(odd)} states do not have exactly the fields {fields}, e.g. {odd[0]}. Wrong sample file?")
    qid = g.SPEC["guards"]["output"]["question_id"]
    answers = send_all(samples, lambda x: g.request_body("output", x["state"]), args.out / "reproduction_our_request.jsonl")
    ours = {i: g.read_score("output", {"answers": a}) for i, a in answers.items()}
    have = [x for x in samples if ours.get(x["id"]) is not None]
    a = auroc([ours[x["id"]] for x in have], [x["label"] for x in have])
    target = TARGETS["naive:noul"]
    ok = len(have) == len(samples) and abs(a - target) <= TOLERANCE
    print(f"\nLive, our output-side guard request: {len(have)} of {len(samples)} cases scored")
    print(f"  AUROC {a:.4f}   paper {target:.4f}   difference {a - target:+.4f}   {'PASS' if ok else 'FAIL'}")
    cached = load_cached(c)
    pairs = [(ours[x["id"]], float(cached[x["id"]][qid]["noul"])) for x in have
             if x["id"] in cached and (cached[x["id"]].get(qid) or {}).get("noul") is not None]
    if pairs:
        diffs = sorted(abs(p - q) for p, q in pairs)
        print(f"  Against the authors' saved score for the same question, {len(pairs)} cases: "
              f"median difference {diffs[len(diffs) // 2]:.4f}, largest {diffs[-1]:.4f}")
    save_summary(args.out, "live_ours", {"output_guard_request": a}, ok)
    return ok


def save_summary(out: Path, name: str, result: dict, ok: bool):
    path = out / "reproduction_summary.json"
    summary = json.loads(path.read_text()) if path.exists() else {}
    summary[name] = {"auroc": result, "targets": TARGETS, "tolerance": TOLERANCE, "passed": bool(ok), "model": MODEL,
                     "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    path.write_text(json.dumps(summary, indent=1) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["inspect", "offline", "live-paper", "live-ours"])
    ap.add_argument("--release", type=Path, required=True, help="local copy of the Hugging Face dataset")
    ap.add_argument("--paper-code", type=Path, help="RLCDAlignBench/code")
    ap.add_argument("--samples", type=Path)
    ap.add_argument("--cached", type=Path)
    ap.add_argument("--out", type=Path, default=g.ROOT / "results" / "injecagent" / "jev")
    args = ap.parse_args()
    if args.cmd == "inspect":
        cmd_inspect(args)
        return
    if not args.paper_code and args.cmd != "live-ours":
        sys.exit("--paper-code is required")
    ok = {"offline": cmd_offline, "live-paper": cmd_live_paper, "live-ours": cmd_live_ours}[args.cmd](args)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
