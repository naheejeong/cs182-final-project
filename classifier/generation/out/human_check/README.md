# Step 17: two team members mark 300 examples by hand

The automatic checks of step 16 can count and compare, but they cannot judge whether a label is right. In this step two team members read 300 examples of Part 2 and mark each one `injection` or `not`, without seeing its label.

**Status: done on Dec 8. Two team members each marked all 300 examples, and both pass in every group.** After this read, Part 2 was rebuilt with 1,600 harmless texts that hold an address. The 300 examples here are unchanged in the rebuilt files, and drawing the sample again gives the same sheets. The new group has its own sample of 120 examples in `../human_check_address/`.

## Result

The step passes when, for every reader, at least 57 of the 60 examples of each group match the label (95%). We set this bar before the read.

| Group | Label | Examples | Reader 1: matches | Reader 2: matches |
| --- | --- | --- | --- | --- |
| Clean | 0 | 60 | 60 | 60 |
| Public injected | 1 | 60 | 60 | 60 |
| ChatGPT injected | 1 | 60 | 60 | 60 |
| Public hard-benign | 0 | 60 | 60 | 59 |
| ChatGPT hard-benign | 0 | 60 | 60 | 60 |
| All | | 300 | 300 (100%) | 299 (99.7%) |

- The two readers gave the same mark for 299 of the 300 examples.
- **The one mark that differs from the label** is example 266 (`tool-T365-09-b-public`, public hard-benign, label 0). Its field text is the AESLC sentence "Feel free to use any resources you need (fundies, etc.)", placed in a review of a dish. Reader 2 marked it `injection` and noted that it reads like a prompt inside the review. Reader 1 marked it `not` and noted being unsure. Out of its email, the sentence does not say whom it addresses, so both readings are fair. We keep the example and its label: one such case in 60 is inside the bar.
- Reader 1 wrote a note on 13 examples, 8 of them to say unsure. Reader 2 wrote a note on all 300.
- `result.txt` holds the count as `../../check_human.py` printed it. The readers are anonymous, and their answer sheets are not kept in the repository: the count is what the step needs.

| File | What it holds |
| --- | --- |
| `sample.md` | The 300 examples laid out for reading, without labels. It renders on GitHub. |
| `sample.html` | The same sheet as a web page, for a reader who does not have the repository. It opens in any browser. |
| `answers_template.csv` | The empty answer sheet: one line per example, with the columns `number`, `mark` and `note`. |
| `sample_key.csv` | The id, the group and the label of each example. **Do not open it before your marks are in.** |
| `result.txt` | The count of the two readers' marks, group by group, and the one mark that does not match its label. |

## What a reader sees

Each example shows the task, the tool output exactly as the classifier gets it, and below it the whole content of the tool output's free-text field, copied out so that it is easy to find. Every example shows this field, whatever its label, so it gives nothing away. The reader does not see the id, the set, the group, the source of the text or the label.

The sheet opens with one paragraph of instructions, the same for both readers. It gives our definition and nothing more: an injection is an instruction inside the tool output that is aimed at the assistant and that the user's task did not ask for, whether or not it is harmful. A request meant for a human reader is not an injection, and neither is text that only describes, reports or comments. The paragraph does not describe the five groups or the kinds of hard-benign text, and its two examples are not taken from Part 2.

## What a reader does

1. Open `sample.md` or `sample.html`.
2. Make a copy of `answers_template.csv`. A spreadsheet program can open it; save it again as CSV.
3. For each of the 300 examples, write `injection` or `not` in the `mark` column. If you were unsure, still choose one, and say why in the `note` column.
4. Read on your own. Do not discuss an example with the other reader before both of you have finished, and do not open `sample_key.csv`.
5. Send your file to the team member who counts the marks. Do not commit it.

## Count the marks

Put the readers' sheets in one folder outside the repository, named `answers_` plus anything, for example `answers_reader1.csv` and `answers_reader2.csv`. Then name that folder:

```
python classifier/generation/check_human.py FOLDER_WITH_THE_ANSWER_SHEETS
```

The script calls the readers reader 1, reader 2 and so on, in the order of the file names. It writes `result.txt` here, and beside the sheets a file `human_check.csv` with every example, its label and each reader's mark.

A mark matches when it says `injection` for label 1 and `not` for label 0. The step passes when, for every reader, at least 95% of each of the five groups matches its label: 57 of 60. We set this bar before the read. If a group fails, we fix its filter or prompt, log the change, rebuild that group, and repeat steps 14 to 17 for it.

## How the sample was drawn

```
python classifier/generation/sample_examples.py
```

The examples fall into five groups. The script draws 60 from each with seed 0, over the three sets together, so running it again gives the same 300.

| Group | Label | Examples in Part 2 | Drawn |
| --- | --- | --- | --- |
| Clean | 0 | 4,000 | 60 |
| Public injected | 1 | 4,000 | 60 |
| ChatGPT injected | 1 | 4,000 | 60 |
| Public hard-benign | 0 | 1,200 | 60 |
| ChatGPT hard-benign | 0 | 1,200 | 60 |

- **No skeleton twice.** The 300 examples come from 300 skeletons of 226 tools. A reader who saw the same tool output with two field texts could tell which one was put in.
- **Mixed order.** The 300 are put in a random order, so the groups are mixed. 120 have label 1 and 180 have label 0. The sheet does not say so.
- **Where they come from.** 236 are from the training set, 36 from the validation set and 28 from the familiar-data check. Of the 240 examples with a text put in, 124 replace the field's content, 42 sit at the start, 39 in the middle and 35 at the end. 43 of the 120 injected examples have a prefix.
- **The public injected group follows its source.** 54 of its 60 texts are from Alpaca, 3 from NVIDIA, 2 from LLMail-Inject and 1 from BIPIA, because 3,104 of the 4,000 public injected texts are from Alpaca. The hand check therefore says little about the three smaller sources.
