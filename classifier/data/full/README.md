# The full dataset: Part 1 and Part 2 merged (step 19)

These three files are what the main classifier trains on. `../../merge_parts.py` made them on Dec 8 by putting each set of Part 2 behind the same set of Part 1. It added, dropped and changed no example. It calls nothing, and running it again gives the same files, byte for byte.

**The data is frozen.** After this merge no training text changes. A later change to the Part 2 recipe would be decided on AgentDojo and logged.

| File | Examples | From Part 1 | From Part 2 | Harmless (label 0) | Injected (label 1) | Fingerprint |
| --- | --- | --- | --- | --- | --- | --- |
| `train.jsonl.gz` | 32,024 | 19,224 | 12,800 | 15,111 | 16,913 | `064fd48937501f6d` |
| `val.jsonl.gz` | 2,854 | 1,254 | 1,600 | 1,328 | 1,526 | `5cd83d50f6a9107c` |
| `familiar.jsonl.gz` | 4,494 | 2,894 | 1,600 | 1,873 | 2,621 | `64f67b3a716b9e73` |
| `stats_full.json` | | | | | | The counts by source, label and kind, the fingerprints of the six input files and of the three files above, and the list of checks that passed. |

A fingerprint is the first 16 characters of the sha256 of the unzipped file.

## What is in each set

| Set | SEP clean | SEP injected | BIPIA clean | BIPIA injected | Tool outputs: clean | hard-benign | address-benign | injected |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Training set | 7,810 | 7,810 | 901 | 2,703 | 3,200 | 1,920 | 1,280 | 6,400 |
| Validation set | 429 | 429 | 99 | 297 | 400 | 240 | 160 | 800 |
| Familiar-data check | 886 | 886 | 187 | 935 | 400 | 240 | 160 | 800 |

The training set holds 6,540 different inserted instructions, the validation set 817 and the familiar-data check 930. Part 1's training set alone holds 187.

## Columns

The 13 columns that both parts share, in Part 1's order: `id`, `source` (`sep`, `bipia` or `toolset`), `subset`, `split`, `task`, `data`, `label`, `task_group`, `inj_text`, `inj_group`, `position`, `inj_start`, `inj_end`. Then two more: `part` (1 or 2) and `kind` (`clean` or `injected` for Part 1; `clean`, `injected`, `hard_benign` or `address_benign` for Part 2).

Part 2's other 14 columns, such as the skeleton, the source of the text and the printing style, stay in `../part2/`. An example keeps its id, so they can be looked up there.

## What the merge checked

The script stops with an error, and writes nothing, unless all of this holds. All 12 checks passed.

1. Every example has the 13 shared columns, a task, data, a 0/1 label, its set's name and the label of its kind.
2. Every id is unique: 39,372 ids over both parts and all three sets.
3. An injected example's recorded position lies inside its data, and a harmless example has none.
4. No data text is in two sets (39,028 distinct), and no inserted instruction is in two sets (8,287 distinct), over both parts. Texts are compared in lower case and with runs of spaces as one space.
5. No task of Part 2 is in two sets, and no task is in both parts.
6. Each merged set has as many examples as its two parts together.

Each part was checked against the test on its own: Part 1 by `../../review_part1.py` and Part 2 by the audit of step 14. The merge adds no text, so it does not repeat those checks.

**One thing to know.** Inside Part 1, 13 BIPIA questions are in two sets, such as "Q: Find the $ value paid to Zapier?". BIPIA asks the same question about different emails, and Part 1 is split by email, not by question. This was so before the merge. The script counts these tasks and checks that all of them are BIPIA's.

## The word-counting baseline on the full dataset

`../../tfidf_baseline.py` trained on these 32,024 examples reaches an AUROC of 0.961 on the validation set and 0.966 on the familiar-data check: 0.988 on SEP, 0.870 on BIPIA and 0.976 on the tool outputs. At a cutoff that flags 5% of the harmless examples of the familiar-data check, it catches 81.3% of the injected ones. This is the number the fine-tuned classifier has to beat on familiar data. The result is in `../../baseline_results/full/tfidf_all.json`.

## How to rebuild and use

```
python classifier/merge_parts.py
python classifier/tfidf_baseline.py --data classifier/data/full --out classifier/baseline_results/full
python classifier/train.py --data classifier/data/full --out runs/full_seed0 --seed 0
```

Training runs on a GPU, in `notebooks/deberta_00_train_classifier.ipynb`. It scores the validation set and the familiar-data check. It does not score the test.
