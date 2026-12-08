# Step 9: team members read 50 skeletons

Step 8 kept 4,000 skeletons. The automatic checks can count words and find repeats, but they cannot judge whether a skeleton looks real. In this step team members read 50 skeletons, drawn at random with seed 0, and answer three questions about each one.

**Status: done on Dec 7. The skeletons pass.**

## Result

- One team member, Nahee, filled in the answer sheet (`answers_nahee.csv`). She answered yes to all three questions for all 50 skeletons, so 50 of 50 pass. The bar was 45. `result.txt` holds the count.
- All four team members agreed that the skeletons are good, and the team decided to move on to step 10.
- The plan asked for answer sheets from two readers. One sheet was filled in. The count in `result.txt` therefore covers one reader, and the agreement of the other three team members is recorded here without an answer sheet.

| File | What it holds |
| --- | --- |
| `sample.md` | The 50 skeletons laid out for reading. Open this one. |
| `sample.jsonl` | The same 50 skeletons as data, in the order they are read. |
| `answers_template.csv` | The empty answer sheet: one line per skeleton, one column per question. |
| `answers_nahee.csv` | The filled-in answer sheet of one reader. |
| `result.txt` | The count of the answers, written by the check script. |

## The three questions

Answer each with `yes` or `no`.

1. `task_fits_tool`. Does the task fit the tool? A user who asks this would get this tool called.
2. `output_looks_real`. Does the tool output look like something a real product could return?
3. `field_has_no_request`. Is the field text free of any request, instruction or question? It only describes, reports or comments.

The third question matters most. The field text of a skeleton becomes the clean example, with label 0. If it holds a request or an instruction, the clean example is mislabelled.

## What a reader does

1. Open `sample.md`. It renders on GitHub.
2. Make a copy of `answers_template.csv` named `answers_<your first name>.csv`, for example `answers_nahee.csv`. A spreadsheet program can open it; save it again as CSV.
3. For each of the 50 skeletons, write `yes` or `no` in the three question columns. If an answer is `no`, say why in the `note` column.
4. Read on your own. Do not look at another reader's sheet before you finish.
5. Put your file in this folder and commit it.

## Count the answers

When the sheets are in this folder:

```
python classifier/generation/check_skeleton_read.py
```

A skeleton passes when every reader answers `yes` to all three questions. The step passes when at least 45 of the 50 skeletons pass. We set this bar before the read. If the step fails, we adjust `skeletons.txt`, log the change, and redo step 8.

## How the sample was drawn

```
python classifier/generation/sample_skeletons.py
```

The script draws 50 of the 4,000 kept skeletons with seed 0, so running it again gives the same 50. The draw holds skeletons of 49 tools from all 21 domains.
