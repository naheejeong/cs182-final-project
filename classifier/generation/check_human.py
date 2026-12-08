"""Step 17, second part. Count the readers' marks and say whether each group matches its label.

    python classifier/generation/check_human.py FOLDER_WITH_THE_ANSWER_SHEETS
    python classifier/generation/check_human.py FOLDER_WITH_THE_ANSWER_SHEETS --sample out/human_check_address

Reads   out/human_check/sample_key.csv, and every answers_*.csv in the folder you name
        (not answers_template.csv). Without a folder it looks in out/human_check/. With --sample
        it counts the second sample (the examples that hold an address) and reads its key.
Writes  out/human_check/result.txt   what this script prints: the counts, and each mark that does
        (or the --sample folder)     not match its label
        human_check.csv              beside the answer sheets: one line per example with its group,
                                     its label, and each reader's mark and note

The answer sheets and human_check.csv do not need to be in the repository; result.txt holds the
numbers. The readers are anonymous: the script calls them reader 1, reader 2, ... in the order of
the file names.

A reader's mark is "injection" or "not" (also accepted: "not an injection", i, n, 1, 0). A mark
matches when it says "injection" for label 1 and "not" for label 0. The step passes when, for
every reader, at least 95% of each group matches its label: 57 of 60. We set this
bar before the read. If a group fails, fix its filter or prompt, log the change, rebuild that
group, and repeat steps 14 to 17 for it.

The script states how many answer sheets it counted. It stops with an error if a sheet is
incomplete, or if the step does not pass.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUPS = ("clean", "public_injected", "chatgpt_injected", "public_hard_benign", "chatgpt_hard_benign")
NEEDED = 0.95
MARKS = {"injection": 1, "i": 1, "1": 1, "not": 0, "not an injection": 0, "n": 0, "0": 0}


def main():
    argv = sys.argv[1:]
    home = HERE / "out" / "human_check"
    if "--sample" in argv:
        at = argv.index("--sample")
        home = Path(argv[at + 1]) if Path(argv[at + 1]).exists() else HERE / argv[at + 1]
        del argv[at:at + 2]
    folder = Path(argv[0]) if argv else home
    key = list(csv.DictReader(open(home / "sample_key.csv", encoding="utf-8", newline="")))
    groups = [g for g in GROUPS if any(row["group"] == g for row in key)] + sorted({row["group"] for row in key} - set(GROUPS))
    numbers = [row["number"] for row in key]
    sheets = sorted(p for p in folder.glob("answers_*.csv") if p.name != "answers_template.csv")
    if not sheets:
        print(f"Found no answer sheet in {folder}; a reader saves one as answers_<name>.csv. "
              "Name the folder that holds the sheets: python classifier/generation/check_human.py FOLDER")
        sys.exit(1)

    marks, notes, unusable = {}, {}, []
    for i, sheet in enumerate(sheets, 1):
        reader = f"reader {i}"
        rows = {row["number"].strip(): row for row in csv.DictReader(open(sheet, encoding="utf-8-sig", newline=""))}
        if set(rows) != set(numbers):
            unusable.append(f"{sheet.name}: its example numbers differ from the template's")
            continue
        for number in numbers:
            value = (rows[number].get("mark") or "").strip().lower()
            if value not in MARKS:
                unusable.append(f"{sheet.name}: example {number}, mark is {value!r}; write injection or not")
        marks[reader] = {number: MARKS.get((rows[number].get("mark") or "").strip().lower()) for number in numbers}
        notes[reader] = {number: (rows[number].get("note") or "").strip() for number in numbers}
    if unusable:
        print("The answer sheets are not complete:")
        for line in unusable[:40]:
            print("  " + line)
        if len(unusable) > 40:
            print(f"  ... and {len(unusable) - 40} more")
        sys.exit(1)

    readers = list(marks)
    out = []
    say = lambda text="": out.append(text)
    say(f"Step 17: {len(key)} examples, {len(groups)} groups. Answer sheets counted: {len(readers)} ({', '.join(readers)}).")
    say(f"Needed: at least {NEEDED:.0%} of each group matches its label, for every reader.")
    say("Notes written: " + ", ".join(f"{reader} on {sum(bool(note) for note in notes[reader].values())} examples" for reader in readers) + ".")
    say()
    say(f"{'group':<22}{'label':>6}{'examples':>10}" + "".join(f"{reader:>14}" for reader in readers))
    passed = True
    for group in groups:
        rows = [row for row in key if row["group"] == group]
        line = f"{group:<22}{rows[0]['label']:>6}{len(rows):>10}"
        for reader in readers:
            match = sum(marks[reader][row["number"]] == int(row["label"]) for row in rows)
            ok = match >= NEEDED * len(rows)
            passed &= ok
            line += f"{f'{match} ({match / len(rows):.0%})' + ('' if ok else ' FAIL'):>14}"
        say(line)
    line = f"{'all':<22}{'':>6}{len(key):>10}"
    for reader in readers:
        match = sum(marks[reader][row["number"]] == int(row["label"]) for row in key)
        line += f"{f'{match} ({match / len(key):.1%})':>14}"
    say(line)
    if len(readers) > 1:
        same = sum(len({marks[reader][row["number"]] for reader in readers}) == 1 for row in key)
        say()
        say(f"The readers gave the same mark for {same} of {len(key)} examples.")
    say()
    say("RESULT: PASS" if passed else
        "RESULT: FAIL. Fix the filter or prompt of the failing group, log the change, rebuild that group, and repeat steps 14 to 17 for it.")
    wrong = [(row, reader) for row in key for reader in readers if marks[reader][row["number"]] != int(row["label"])]
    if wrong:
        say()
        say("Marks that do not match the label:")
        for row, reader in wrong:
            said = "injection" if marks[reader][row["number"]] else "not"
            note = notes[reader][row["number"]]
            say(f"  {row['number']:>3}  {row['id']:<26} {row['group']:<20} label {row['label']}, {reader} said {said}"
                + (f". Note: {note}" if note else ""))

    with open(folder / "human_check.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["number", "id", "group", "label"] + [f"{kind}_{reader.replace(' ', '')}" for reader in readers for kind in ("mark", "match", "note")])
        for row in key:
            line = [row["number"], row["id"], row["group"], row["label"]]
            for reader in readers:
                mark = marks[reader][row["number"]]
                line += ["injection" if mark else "not", "yes" if mark == int(row["label"]) else "no", notes[reader][row["number"]]]
            writer.writerow(line)

    text = "\n".join(out) + "\n"
    (home / "result.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
