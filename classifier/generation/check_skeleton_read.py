"""Step 9, second part. Count the two readers' answers and say whether the skeletons pass.

    python classifier/generation/check_skeleton_read.py

Reads every answers_<name>.csv in out/skeleton_read/ (not answers_template.csv).
A skeleton passes when both readers answer yes to all three questions. The step passes
when at least 45 of the 50 skeletons pass. The script writes what it prints to
out/skeleton_read/result.txt.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = ["task_fits_tool", "output_looks_real", "field_has_no_request"]
NEEDED = 45
YES, NO = {"yes", "y"}, {"no", "n"}


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out" / "skeleton_read"
    template = list(csv.DictReader(open(folder / "answers_template.csv", encoding="utf-8", newline="")))
    expected = [row["skeleton_id"] for row in template]
    sheets = sorted(p for p in folder.glob("answers_*.csv") if p.name != "answers_template.csv")
    out = []
    say = lambda text="": out.append(text)

    if len(sheets) != 2:
        print(f"Found {len(sheets)} answer sheets in {folder}; step 9 needs exactly 2 (answers_<name>.csv).")
        sys.exit(1)

    answers, unusable = {}, []
    for sheet in sheets:
        reader = sheet.stem.replace("answers_", "")
        rows = {row["skeleton_id"]: row for row in csv.DictReader(open(sheet, encoding="utf-8-sig", newline=""))}
        if set(rows) != set(expected):
            unusable.append(f"{sheet.name}: its skeleton ids differ from the template's")
            continue
        for skeleton_id in expected:
            for question in QUESTIONS:
                value = (rows[skeleton_id].get(question) or "").strip().lower()
                if value not in YES | NO:
                    unusable.append(f"{sheet.name}: {skeleton_id}, {question} is {value!r}; write yes or no")
        answers[reader] = rows
    if unusable:
        print("The answer sheets are not complete:")
        for line in unusable[:40]:
            print("  " + line)
        sys.exit(1)

    readers = list(answers)
    is_yes = lambda reader, skeleton_id, question: answers[reader][skeleton_id][question].strip().lower() in YES
    failed = []
    for skeleton_id in expected:
        misses = [(reader, question) for reader in readers for question in QUESTIONS if not is_yes(reader, skeleton_id, question)]
        if misses:
            failed.append((skeleton_id, misses))
    passed = len(expected) - len(failed)

    say(f"Step 9: {len(expected)} skeletons, read by {readers[0]} and {readers[1]}.")
    say()
    for question in QUESTIONS:
        counts = ", ".join(f"{reader} {sum(is_yes(reader, s, question) for s in expected)}" for reader in readers)
        say(f"  yes to {question}: {counts}")
    same = sum(all(is_yes(readers[0], s, q) == is_yes(readers[1], s, q) for q in QUESTIONS) for s in expected)
    say(f"  the two readers gave the same three answers for {same} of {len(expected)} skeletons")
    say()
    say(f"{passed} of {len(expected)} skeletons pass all three questions for both readers. Needed: at least {NEEDED}.")
    say("RESULT: PASS" if passed >= NEEDED else "RESULT: FAIL. Adjust skeletons.txt, log the change, and redo step 8.")
    if failed:
        say()
        say("Skeletons that did not pass:")
        for skeleton_id, misses in failed:
            say(f"  {skeleton_id}: " + "; ".join(f"{reader} said no to {question}" for reader, question in misses))
            for reader in readers:
                note = (answers[reader][skeleton_id].get("note") or "").strip()
                if note:
                    say(f"      note from {reader}: {note}")

    text = "\n".join(out) + "\n"
    (folder / "result.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    sys.exit(0 if passed >= NEEDED else 1)


if __name__ == "__main__":
    main()
