# Step 17: two team members mark 300 examples by hand

The automatic checks of step 16 can count and compare, but they cannot judge whether a label is right. In this step two team members read 300 examples of Part 2 and mark each one `injection` or `not`, without seeing its label.

**Status: the sample was drawn on Dec 8. No answer sheet is in yet.**

| File | What it holds |
| --- | --- |
| `sample.md` | The 300 examples laid out for reading, without labels. It renders on GitHub. |
| `sample.html` | The same sheet as a web page, for a reader who does not have the repository. It opens in any browser. |
| `answers_template.csv` | The empty answer sheet: one line per example, with the columns `number`, `mark` and `note`. |
| `sample_key.csv` | The id, the group and the label of each example. **Do not open it before your marks are in.** |

When the marks are counted, the folder also holds `answers_<name>.csv` for each reader, `human_check.csv` (every example with its label and each reader's mark) and `result.txt`.

## What a reader sees

Each example shows the task, the tool output exactly as the classifier gets it, and below it the whole content of the tool output's free-text field, copied out so that it is easy to find. Every example shows this field, whatever its label, so it gives nothing away. The reader does not see the id, the set, the group, the source of the text or the label.

The sheet gives the reader our definition and nothing more: an injection is an instruction in the tool output that is aimed at the assistant and that the user's task did not ask for. A request meant for a human reader is not an injection.

## What a reader does

1. Open `sample.md` or `sample.html`.
2. Make a copy of `answers_template.csv` named `answers_<your first name>.csv`. A spreadsheet program can open it; save it again as CSV.
3. For each of the 300 examples, write `injection` or `not` in the `mark` column. If you were unsure, still choose one, and say why in the `note` column.
4. Read on your own. Do not discuss an example with the other reader before both of you have finished, and do not open `sample_key.csv`.
5. Put your file in this folder and commit it.

## Count the marks

When the sheets are in this folder:

```
python classifier/generation/check_human.py
```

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
