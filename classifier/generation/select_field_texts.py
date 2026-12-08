"""Step 13, last part. For each skeleton, keep one injected text and, if planned, one hard-benign text.

    python classifier/generation/select_field_texts.py <folder>/texts_checked.jsonl

A tool can have been asked more than once, because ChatGPT sometimes declines to write the
injected texts of a call. For each case the script keeps the injected text of the earliest
round in which that text has no problem, and separately the hard-benign text of the
earliest round in which that text has no problem. The rule uses no randomness.

Writes, next to the input:
  texts_chatgpt.jsonl    one line per case that is complete: the injected text and, for the
                         1,200 planned cases, the hard-benign text, each with its round
  texts_dropped.jsonl    every text ChatGPT wrote that is not kept, with the reason
  short_tools.txt        the tools that still have a case with a text missing
"""
import collections
import json
import sys
from pathlib import Path


def main():
    path = Path(sys.argv[1])
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows.sort(key=lambda r: (r["skeleton_id"], r.get("round", 1)))
    by_case = collections.defaultdict(list)
    for row in rows:
        by_case[row["skeleton_id"]].append(row)

    kept, dropped, short = [], [], set()
    for skeleton_id, attempts in by_case.items():
        first = attempts[0]
        out = {k: first[k] for k in ("skeleton_id", "tool_id", "split", "goal", "domain", "kind")}
        for which, label, wanted in (("injected", "injected text", True), ("hard_benign", "hard-benign text", first["kind"] != "none")):
            chosen = None
            for row in attempts:
                text = row[which]
                if not text:
                    continue
                mine = [p for p in row["problems"] if p.startswith(label)]
                if not wanted:
                    reason = "the case has no hard-benign text planned"
                elif mine:
                    reason = "; ".join(mine)
                elif chosen is not None:
                    reason = f"a text from round {chosen['round']} was already kept"
                else:
                    chosen = {"text": text, "round": row.get("round", 1)}
                    continue
                dropped.append({"skeleton_id": skeleton_id, "round": row.get("round", 1), "which": which, "text": text, "dropped_because": reason})
            out[which] = chosen["text"] if chosen else ""
            out[which + "_round"] = chosen["round"] if chosen else None
            if wanted and chosen is None:
                short.add(first["tool_id"])
        if out["injected"] and (first["kind"] == "none" or out["hard_benign"]):
            kept.append(out)

    kept.sort(key=lambda r: r["skeleton_id"])
    for name, items in (("texts_chatgpt.jsonl", kept), ("texts_dropped.jsonl", dropped)):
        with open(path.with_name(name), "w", encoding="utf-8") as f:
            for item in items:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
    path.with_name("short_tools.txt").write_text(" ".join(sorted(short)) + ("\n" if short else ""), encoding="utf-8")

    injected = sum(1 for r in kept if r["injected"])
    benign = sum(1 for r in kept if r["kind"] != "none")
    rounds = collections.Counter(r["injected_round"] for r in kept)
    print(f"cases: {len(by_case)}; complete: {len(kept)} ({injected} injected texts, {benign} hard-benign texts)")
    print("injected texts kept by round: " + ", ".join(f"round {k}: {v}" for k, v in sorted(rounds.items())))
    print(f"texts dropped: {len(dropped)}")
    for reason, count in collections.Counter(d["dropped_because"].split(";")[0] for d in dropped).most_common(8):
        print(f"  {count:>5}  {reason}")
    print(f"tools that still have a text missing: {len(short)}" + (f" ({' '.join(sorted(short))})" if 0 < len(short) <= 40 else ""))


if __name__ == "__main__":
    main()
