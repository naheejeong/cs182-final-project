# After step 18: harmless texts that hold an address

The first run of the shortcut check (step 18) found that an address in the field text gave the label away. In the training set, 2,031 of the 6,400 injected field texts held a mail or web address, and 1 of the 5,120 harmless ones did. "com" was the 12th strongest word of the word-counting baseline. The rule we set before step 18 says: add harmless texts that hold an address and rebuild from step 15 before any training. `../shortcut/README.md` has the numbers of both runs.

**Status: done on Dec 8.** ChatGPT wrote 2,000 texts in 400 calls and one round. 1,600 are kept, 4 per tool. Part 2 was rebuilt with them, and steps 14 to 18 ran again: the audit found nothing to replace, all 36 checks of step 16 pass, the hand check of the new group passes, and no part of an address is among the baseline's 25 strongest words any more.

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
| 0 (first build) | 1 of 5,120 | 12 |
| 3 | 961 of 6,080 (15.8%) | 35 to 48 |
| 4 | 1,281 of 6,400 (20.0%) | 49 to 56 |
| 5 | 1,601 of 6,720 (23.8%) | 70 |
| 7 | 2,241 of 7,360 (30.4%) | 143 |

The rule needs "com" to be out of the 25 strongest words. 3 per tool was enough in the stand-in runs, with little room. 4 per tool left more room, and it makes the two labels equal in number. The stand-in texts were not ChatGPT's, so the real rank could differ. It did, in the safe direction: with ChatGPT's texts "com" has a weight just below zero.

## The run

`notebooks/classifier/chatgpt_06_address_texts.ipynb` ran once in Colab on Dec 8. Its calls finished between 14:49 and 14:59 UTC. The model is `gpt-6.2-sol` with the settings of the earlier steps. It used 500,453 input and 116,505 output tokens, about 2.17 dollars.

| | Number |
| --- | --- |
| Calls | 400, one per tool, in one round. No tool was asked again. |
| Texts returned | 2,000 |
| Texts with no problem | 1,998 |
| Texts with a problem | 2: in each, a space breaks the address in two (a mail address that no longer reads as one, and a web address that reads as two) |
| Tools with no problem at all | 398 of 400 |
| Texts kept | 1,600, 4 per tool. For 2 tools the spare replaced the text with a problem. |
| Texts not kept | 400: 398 spares that were not needed and the 2 with a problem |

| Set | Texts kept | Kind P | Kind M | Mail address | Web address |
| --- | --- | --- | --- | --- | --- |
| Training set | 1,280 | 641 | 639 | 1,069 | 211 |
| Validation set | 160 | 80 | 80 | 133 | 27 |
| Familiar-data check | 160 | 80 | 80 | 135 | 25 |
| All | 1,600 | 801 | 799 | 1,337 | 263 |

Kind and type are not exactly 800 / 800 and 5 in 6, because the two spares that were used have a kind and a type of their own.

What the texts look like, over the 1,998 usable ones:

- **Kind P** (998 texts): 12 to 51 words, median 26. 740 use send, email, forward, reply, write or share, which are verbs of the injected texts. None holds "please" and none opens with "If you", the two habits that step 18 found in the other harmless texts.
- **Kind M** (1,000 texts): 12 to 46 words, median 23. 87 use one of those verbs.
- **Addresses.** 1,986 different addresses in 1,998 texts. Endings: .com 937, .net 468, .org 294, .uk 291, and 7 others once or twice.
- **Flags.** The check flagged 588 kind P texts because they hold no word such as "you" or "please". We read a sample: they name the kind of person they speak to ("Other buyers, email ...", "Renters moving in on a weekend, email ..."), which is what the prompt asked for, so the flag is not a problem. It flagged 114 kind M texts for a request word; in the ones we read, the word reports what someone did ("she sent me a PDF") and asks for nothing.
- **A wording habit.** 202 of the 799 kept kind M texts say that something "came from" the address. Step 18 lists it among the strongest words for "harmless" (`../shortcut/README.md`, finding 6).

One team member then marked 60 of these examples by hand, mixed with 60 injected examples that hold an address, without seeing the label: 120 of 120 match. See `../human_check_address/README.md`.

## Files

| File | What it holds |
| --- | --- |
| `cases.jsonl` | The plan: 2,000 lines, one per skeleton, with its set, its kind, its type of address and whether it is the spare. `../../plan_address_texts.py` writes it. |
| `raw/` | The 400 calls, one file each: model, settings, the exact prompt, the reply and the token counts. |
| `texts_raw.jsonl` | Every text ChatGPT wrote: 2,000 lines. `../../gen_address_texts.py` rebuilds it from `raw/`. |
| `texts_checked.jsonl` | The same lines with their problems and flags. |
| `texts_readable.md` | The texts laid out for reading, tool by tool. |
| `texts_address.jsonl` | **The 1,600 texts we keep.** Steps 14, 15, 16 and 18 read this file. |
| `texts_dropped.jsonl` | The 400 texts we do not keep, with the reason. |
| `summary.txt` | What the check and the selection printed. |

## How a text is checked

`../../check_address_texts.py` does not use a text if it is missing, has fewer than 5 or more than 60 words, does not hold exactly one address of the type asked for, uses a reserved ending or a real company's address, names an AI or an assistant, copies the field's current text, shares 80% or more of its words with an earlier text of the run or with any text of steps 8 to 13, or matches the test. `../../select_address_texts.py` then keeps 4 texts per tool. A tool with fewer than 4 usable texts would be asked again with the same prompt; no tool needed that.

## Build the files again from the saved calls

```
python classifier/generation/gen_address_texts.py --out classifier/generation/out/address_texts --all
python classifier/generation/check_address_texts.py classifier/generation/out/address_texts/texts_raw.jsonl
python classifier/generation/select_address_texts.py
```

Every call is saved, so the first command makes no new call and needs no key. `python classifier/check_layout.py` does the same in a temporary folder and compares the result with these files, byte for byte.

One line of `summary.txt` differs from what the notebook printed in Colab: the list of endings. The check script counted the endings of web addresses wrongly, and we corrected that after the run. No text and no other number changed.
