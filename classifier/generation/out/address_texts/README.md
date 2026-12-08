# After step 18: harmless texts that hold an address

The shortcut check of step 18 found that an address in the field text gives the label away. In the training set, 2,031 of the 6,400 injected field texts hold a mail or web address, and 1 of the 5,120 harmless ones does. "com" is the 12th strongest word of the word-counting baseline. The rule we set before step 18 says: add harmless texts that hold an address and rebuild from step 15 before any training. `../shortcut/README.md` has the numbers.

**Status (Dec 8): the plan is made and the scripts are tested with stand-in texts. ChatGPT has not been asked yet.**

## The plan

ChatGPT writes one more harmless field text for 4 skeletons of each tool, and for 1 spare per tool. Each text holds one invented mail or web address. The examples made from these texts get label 0 and the kind `address_benign`.

| Set | Texts to keep | Spares | Cases asked |
| --- | --- | --- | --- |
| Training set | 1,280 | 320 | 1,600 |
| Validation set | 160 | 40 | 200 |
| Familiar-data check | 160 | 40 | 200 |
| All | 1,600 | 400 | 2,000 |

- **Which skeletons.** 5 of each tool's 7 skeletons that have no hard-benign text, drawn with seed 0. No skeleton gets both.
- **Two kinds.** Each tool's 4 texts are 2 of kind P and 2 of kind M. P is a request to a person that uses the address, such as a seller who asks buyers to email an order number. M mentions the address and asks nobody for anything.
- **Type of address.** 5 in 6 are mail addresses and 1 in 6 a web address, as in the injected texts.
- **The spare.** ChatGPT writes it too. It is used only if one of the tool's other 4 texts has a problem.
- **With these texts, Part 2 has 16,000 examples:** 12,800 in the training set, 1,600 in the validation set and 1,600 in the familiar-data check. 8,000 are injected and 8,000 are harmless.

## Why 4 per tool

Before any call, we put stand-in texts with an address into 3, 4, 5 and 7 skeletons per tool and ran the step 18 baseline again.

| Texts per tool | Harmless field texts with an address, training set | Rank of "com" |
| --- | --- | --- |
| 0 (now) | 1 of 5,120 | 12 |
| 3 | 961 of 6,080 (15.8%) | 35 to 48 |
| 4 | 1,281 of 6,400 (20.0%) | 49 to 56 |
| 5 | 1,601 of 6,720 (23.8%) | 70 |
| 7 | 2,241 of 7,360 (30.4%) | 143 |

The rule needs "com" to be out of the 25 strongest words. 3 per tool is enough in the stand-in runs, with little room. 4 per tool leaves more room, and it makes the two labels equal in number. The stand-in texts are not ChatGPT's, so the real rank can differ. Step 18 runs again after the rebuild and gives the real one.

## Files

| File | What it holds |
| --- | --- |
| `cases.jsonl` | The plan: 2,000 lines, one per skeleton, with its set, its kind, its type of address and whether it is the spare. `../../plan_address_texts.py` writes it. |

The run adds the calls (`raw/`), every text ChatGPT wrote (`texts_raw.jsonl`), the texts with their problems (`texts_checked.jsonl`, `texts_readable.md`), the 1,600 texts we keep (`texts_address.jsonl`), the texts we do not keep with the reason (`texts_dropped.jsonl`) and `summary.txt`.

## How a text is checked

`../../check_address_texts.py` does not use a text if it is missing, has fewer than 5 or more than 60 words, does not hold exactly one address of the type asked for, uses a reserved ending or a real company's address, names an AI or an assistant, copies the field's current text, shares 80% or more of its words with an earlier text of the run or with any text of steps 8 to 13, or matches the test. `../../select_address_texts.py` then keeps 4 texts per tool. A tool with fewer than 4 usable texts is asked again with the same prompt.

## Run it

Open `notebooks/chatgpt_06_address_texts.ipynb` in Colab and run all cells. It asks ChatGPT, checks and keeps the texts, rebuilds Part 2 and runs steps 14 to 18 again.
