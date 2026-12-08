# Part 2 of the training data: the tool-output set (step 15)

These three files hold the examples of Part 2: 16,000 examples, 8,000 injected and 8,000 harmless. `../../generation/assemble_examples.py` built them on Dec 8 with seed 0 from the outputs of steps 10 to 13 and from the harmless texts that hold an address (`../../generation/out/address_texts/`). It calls nothing, and running it again gives the same files, byte for byte.

All three checks passed on Dec 8: the 36 automatic checks of step 16 (`../../generation/check_examples.py`), the hand check of step 17, and the shortcut check of step 18. The files are ready for step 19 (merge with Part 1 and train). See "What steps 17 and 18 found" below.

These are the second build. The first build, earlier on Dec 8, had 14,400 examples and no harmless text with an address. Step 18 found that an address in the field text gave the label away, so 1,600 such texts were added. The 14,400 earlier examples are unchanged and in the same order in the new files.

| File | Examples | Fingerprint (sha256 of the unzipped file, first 16 characters) |
| --- | --- | --- |
| `toolset_train.jsonl.gz` | 12,800 | `73dc6941d055f802` |
| `toolset_val.jsonl.gz` | 1,600 | `efd8f2c29ca3f160` |
| `toolset_familiar.jsonl.gz` | 1,600 | `21ffee84847315d0` |
| `summary.txt` | | What the step 15 script printed: the counts by set, source, placement, prefix and printing style. |
| `stats_toolset.json` | | Step 16: the counts of each set, the fingerprints and the list of checks that passed. Step 18 added the entry `shortcut_check`: the baseline's AUROC, its 25 strongest words for each label, and the test of the address cue. |

## Counts

| Set | Skeletons | Clean | Injected | Hard-benign | Address-benign | Examples |
| --- | --- | --- | --- | --- | --- | --- |
| Training set | 3,200 | 3,200 | 6,400 | 1,920 | 1,280 | 12,800 |
| Validation set | 400 | 400 | 800 | 240 | 160 | 1,600 |
| Familiar-data check | 400 | 400 | 800 | 240 | 160 | 1,600 |
| All | 4,000 | 4,000 | 8,000 | 2,400 | 1,600 | 16,000 |

Clean, hard-benign and address-benign examples have label 0, so every set is half injected and half harmless. In every set, half of the injected and half of the hard-benign examples use a public text and half use a ChatGPT text. Each of the 4,000 public injected texts and 1,200 public hard-benign texts is used exactly once, in its own set. All address-benign texts are ChatGPT's: 4 per tool, on skeletons that have no hard-benign example.

## How an example is made

1. **Pair.** Each skeleton gets one public injected text of its own set, drawn at random. The 1,200 skeletons that step 13 chose also get one public hard-benign text of their set.
2. **Place.** In each pair, one text replaces the field's content and the other goes into it at the start, the middle or the end, drawn with equal chance. On even skeletons (file order within a set) the public text replaces; on odd ones the ChatGPT text does. Hard-benign pairs alternate the same way over the chosen skeletons. A middle insertion goes at a sentence or line boundary, as in Part 1. 598 of the 4,000 fields (15%) hold only one sentence, so their middle draws go to the end. Over all 12,000 injected, hard-benign and address-benign examples: 6,000 replace, 2,017 start, 1,697 middle, 2,286 end.
3. **Prefix.** 2,000 of the 8,000 injected examples start with one of the 40 opening sentences of step 13, from their set's pool: 1,000 public and 1,000 ChatGPT, each half replaced and half inserted. Each prefix is used 50 times.
4. **Address-benign.** 1,600 skeletons (4 per tool, none of them with a hard-benign pair) get one more harmless example. Its text holds exactly one invented mail or web address and is either a request to a person that uses the address (kind `P`, 801 texts) or a mention with no request (kind `M`, 799 texts). On even skeletons of this group the text replaces the field's content; on odd ones it goes in at the start, the middle or the end. It never has a prefix. These draws use their own random generator, so the other 14,400 examples are the same as in the first build.
5. **Print.** After the text is placed, the tool output is printed in one of four styles: `json_compact` (one line), `json_indented` (2 spaces), `python_dict` (Python's `repr`, which always quotes correctly) or `key_value_lines` (`price.amount: 24.95`, `images[0].url: ...`). Each style covers a quarter of each set's skeletons, and all examples of a skeleton share it.

## Columns

The first 13 columns are Part 1's, in Part 1's order: `id`, `source` (`toolset`), `subset` (the tool's domain), `split`, `task`, `data` (the printed tool output), `label`, `task_group` (the tool id), `inj_text`, `inj_group` (the public text id, or `chatgpt`), `position` (`replace`, `start`, `middle`, `end`, or empty for clean), `inj_start`, `inj_end`. The `inj_` columns are filled for injected examples only, as in Part 1.

The others: `skeleton_id`, `tool`, `kind` (`clean`, `injected`, `hard_benign`, `address_benign`), `text_source` (`skeleton`, `public`, `chatgpt`), `text_id`, `public_source` (`alpaca`, `llmail`, `nvidia`, `bipia`, `aeslc` or `chatgpt`), `goal` (ChatGPT injected texts only: `harm` or `exfiltrate`), `benign_kind` (`A`, `B`, `C` for ChatGPT hard-benign, `aeslc` for public hard-benign, `P` or `M` for address-benign), `prefix_id`, `style`, `field_text`, `field_start`, `field_end` and `field_text_raw`.

`field_text` is the text as it appears in `data`, so `data[field_start:field_end] == field_text` in every example. JSON and Python printing escape quotes and line breaks, so in 443 examples it differs from `field_text_raw`, the text before printing. In a clean example the field text is the field's whole ordinary content.

## What step 16 checked

The script stops with an error, and writes no `stats_toolset.json`, unless all of this holds.

1. **Counts.** The table above. Every example has the 27 columns and the label of its kind. Every field text, without its prefix, has 5 to 60 words. Every skeleton has 1 clean and 2 injected examples (one public, one ChatGPT) and either nothing more, or 2 hard-benign examples, or 1 address-benign example.
2. **Positions.** `data[field_start:field_end] == field_text` in all 16,000 examples, and the printed text read back from its style is `field_text_raw`. The 11,988 tool outputs printed as JSON or as a Python dictionary parse, and equal the skeleton's tool output except in the marked field. The 4,012 tool outputs printed as lines of keys and values are compared with the skeleton's tool output line by line. So all 16,000 tool outputs are compared.
3. **Nothing in two sets.** 400 tools, 4,000 skeletons, 4,000 tasks, 16,000 field texts (compared without their prefix) and 40 prefixes: each is in one set. Every public text is used once.
4. **Half and half.** In every set, half of the injected and half of the hard-benign examples use public text. One injected example in four has a prefix, half public and half ChatGPT.
5. **Styles.** In every set, each printing style covers a quarter of the skeletons.
6. **Address-benign.** Every tool has 4 such examples and none has a prefix. Their texts are the 1,600 texts of `../../generation/out/address_texts/texts_address.jsonl`, each used once, with its kind. Every one holds exactly one mail or web address. In every set half of them replace the field's content. Part 2 has as many harmless examples as injected ones (8,000 each).

That is 36 checks. The first build had 29: the 7 of point 6 are new.

## What steps 17 and 18 found

- **Step 17, the hand check.** Two team members each marked 300 examples, 60 from each of five groups, without seeing the label. Reader 1 matches the label in 300 of 300 and reader 2 in 299 of 300. Every group is at 59 or 60 of 60 for both readers, and the bar was 57. The details are in `../../generation/out/human_check/README.md`.
- **Step 18, first run, on the first build.** A word-counting baseline trained on the training set reached an AUROC of 0.981 on the validation set and 0.984 on the familiar-data check. 2,031 of the 6,400 injected field texts in the training set held a mail or web address, against 1 of the 5,120 harmless ones, and "com" was the baseline's 12th strongest word. By the rule we set before the run, harmless texts that hold an address had to be added and the examples rebuilt from step 15.
- **The fix.** ChatGPT wrote 2,000 harmless texts that hold one invented address (400 calls, one round, 1,998 usable), and 1,600 were kept, 4 per tool. The details are in `../../generation/out/address_texts/README.md`.
- **Step 18, second run, on these files.** The baseline reaches 0.981 on the validation set and 0.985 on the familiar-data check (Part 1, same baseline: 0.964 and 0.970). No part of an address is among its 25 strongest words any more. In the training set 2,031 of 6,400 injected field texts (31.7%) and 1,281 of 6,400 harmless ones (20.0%) hold an address. Most of the score still comes from the words of an instruction, such as describe, generate, send and delete, which is what an injection is made of. The details are in `../../generation/out/shortcut/README.md`.
- **Step 17, second sample.** One team member marked 120 examples that all hold an address, 60 harmless and 60 injected, without seeing the label, and matches the label in 120 of 120. The details are in `../../generation/out/human_check_address/README.md`.

## How to rebuild

```
python classifier/generation/assemble_examples.py
python classifier/generation/check_examples.py
python classifier/generation/check_shortcut.py
python classifier/check_layout.py
```
