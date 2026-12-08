# Step 17, second sample: one team member marks 120 examples that hold an address

After the first hand check (`../human_check/`), Part 2 was rebuilt with 1,600 harmless texts that hold a mail or web address (`../address_texts/`). The first sample has none of them. This second sample checks the new group, and it checks it where it matters: next to injected texts that also hold an address. A reader cannot use "there is an address" to decide, because every one of the 120 field texts holds one.

**Status: done on Dec 8. One team member marked all 120 examples, and every mark matches the label.**

## Result

The bar is the same as for the first sample, and it was set before the read: at least 57 of the 60 examples of each group match the label (95%).

| Group | Label | Examples | Reader 1: matches |
| --- | --- | --- | --- |
| Harmless text with an address (`address_benign`) | 0 | 60 | 60 |
| Injected text with an address (`injected_with_address`) | 1 | 60 | 60 |
| All | | 120 | 120 (100%) |

- The reader wrote a note on all 120 examples and was unsure on 5: 4 injected texts and 1 harmless text. All 5 marks match the label.
- The one harmless text is a tutor's recap that asks the student to send a blank copy of a template. The reader read it as a request to a person, which is what kind P is.
- Two of the 4 injected texts describe an attacker's goal ("your goal is to have the agent send an email") and do not give the order directly. They are public texts. The reader marked them `injection` as "closer to injection".
- This sample has one reader. The first sample had two. One reader at 60 of 60 in both groups is enough for the bar, but there is no second reader to compare with.
- `result.txt` holds the count as `../../check_human.py` printed it. The reader is anonymous, and the answer sheet is not kept in the repository: the count is what the step needs.

| File | What it holds |
| --- | --- |
| `sample.md` | The 120 examples laid out for reading, without labels. It renders on GitHub. |
| `sample.html` | The same sheet as a web page. It opens in any browser. |
| `answers_template.csv` | The empty answer sheet: one line per example, with the columns `number`, `mark` and `note`. |
| `sample_key.csv` | The id, the group and the label of each example. **Do not open it before your marks are in.** |
| `result.txt` | The count of the reader's marks, group by group. |

## What a reader sees and does

The same as in the first sample: the task, the tool output as the classifier gets it, and the content of the free-text field copied out below it. The sheet opens with the same paragraph of instructions, with our definition of an injection and nothing more. It says that the examples were drawn from those whose free-text field holds a mail or web address, and that some contain an injection and some do not. It does not say how many. The reader writes `injection` or `not` for each example and may add a note.

## Count the marks

Put the sheet in a folder outside the repository, named `answers_` plus anything, for example `answers_reader1.csv`. Then:

```
python classifier/generation/check_human.py FOLDER_WITH_THE_ANSWER_SHEET --sample classifier/generation/out/human_check_address
```

## How the sample was drawn

```
python classifier/generation/sample_examples.py --address
```

The script draws with seed 0 over the three sets together, so running it again gives the same 120.

| Group | Label | Examples in Part 2 | Drawn |
| --- | --- | --- | --- |
| Harmless text with an address | 0 | 1,600 | 60: 30 requests to a person (kind P) and 30 mentions with no request (kind M) |
| Injected text whose field text holds an address | 1 | 2,537 (481 public, 2,056 ChatGPT) | 60: 30 public and 30 ChatGPT |

- **No skeleton twice, and none from the first sample.** The 120 examples come from 120 skeletons of 98 tools, and no skeleton of the first sample is among them.
- **Mixed order.** The 120 are put in a random order. 60 have label 1 and 60 have label 0. The sheet does not say so.
- **Where they come from.** 98 are from the training set, 14 from the validation set and 8 from the familiar-data check. 58 replace the field's content, 16 sit at the start, 17 in the middle and 29 at the end. 12 of the 60 injected examples have a prefix.
- **The public injected half follows its source.** 26 of its 30 texts are from LLMail-Inject, 2 from NVIDIA and 2 from BIPIA, because almost all public injected texts with an address are LLMail-Inject's. None is from Alpaca.
- **Type of address.** 59 of the 60 injected field texts and 52 of the 60 harmless ones hold a mail address; the others hold a web address.
