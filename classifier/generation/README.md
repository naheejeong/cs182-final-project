# Part 2 of the training data: generation with ChatGPT

This folder builds Part 2, the tool-output set, of the classifier's training data. ChatGPT (`gpt-6.2-sol`) writes the tools, the skeletons and half of the field texts. The plan and the reasons are in the [progress report](https://claude.ai/artifact/9B3ApRoJVWwHfc7rD4Xtk2). The steps are in the [step-by-step instructions](https://claude.ai/artifact/Cd4AL53dDVt9UQS73FUpsj).

**Rule: everything ChatGPT returns stays in this repository.** Every call saves one record with the exact prompt and the unedited reply. Every item we drop is listed with the reason. A reader can see from the repository alone what was generated, what was kept and what was dropped.

## What is where

| Folder or file | What it holds |
| --- | --- |
| `prompts/` | The prompts, the 21 domains, and `README.md` with the table of trials and the record of each run. |
| `heldout/` | Everything from the test that must stay out of the training data. Only scripts that check or filter texts read it. No prompt contains it. |
| `trial/` | The output of every trial run made before a prompt was frozen. Nothing in it goes into the training data. |
| `out/` | The output of the full runs: `out/tools/` (step 7), `out/names/` (the frozen name pool for step 8: 400 people and 200 places), `out/skeletons/` (step 8), `out/skeleton_read/` (step 9: the 50 skeletons that were read, and the answers) `out/split/` (step 10: which set each tool and skeleton belongs to), `out/public_injected/` (step 11: the 4,000 injected texts from public datasets) `out/public_benign/` (step 12: the 1,200 hard-benign texts from a public dataset) `out/field_texts/` (step 13: `cases.jsonl`, which fixes for each skeleton the goal and the area of its injected text and the kind of its hard-benign text, and the run: every call, every text ChatGPT wrote, the 4,000 injected and 1,200 hard-benign texts we keep, and the dropped texts with the reason) `out/prefixes/` (step 13: the 40 opening sentences), `out/audit/` (step 14: the audit against the test and across the three sets) `out/human_check/` (step 17: the 300 examples that two team members marked by hand, and the count of their marks), `out/shortcut/` (step 18: what the shortcut check printed, before and after the address texts), `out/address_texts/` (after step 18: the plan for the harmless texts that hold an address, every call, every text ChatGPT wrote and the 1,600 texts we keep) and `out/human_check_address/` (step 17, second sample: 120 examples that hold an address, marked by hand, and the count). Each of these folders except `out/names/` has its own `README.md`. |
| `chatgpt.py` | The one place that calls ChatGPT. It runs calls in parallel, prints progress, saves a record of every call at once, and skips calls that are already saved. |
| `build_heldout.py`, `check_prompts.py` | Steps 5 and 6: collect the held-out texts and verify that no prompt contains them. |
| `gen_tools.py`, `check_tools.py`, `select_tools.py` | Step 7: generate, check and select the tools. |
| `gen_names.py`, `gen_skeletons.py`, `check_skeletons.py`, `select_skeletons.py` | Step 8: make the name pool, then generate, check and select the skeletons. |
| `sample_skeletons.py`, `check_skeleton_read.py` | Step 9: draw the 50 skeletons that team members read, then count the answers. |
| `split_skeletons.py` | Step 10: split the 400 tools, and with them the 4,000 skeletons, into the three sets. |
| `collect_public_injected.py`, `select_public_injected.py` | Step 11: download the four public sources of injected texts and report what they hold, then select the 4,000 texts and give each one a set. |
| `collect_public_benign.py`, `select_public_benign.py` | Step 12: read the AESLC emails and save the candidate sentences, then select the 1,200 hard-benign texts and give each one a set. |
| `plan_field_texts.py`, `gen_field_texts.py`, `check_field_texts.py`, `select_field_texts.py`, `gen_prefixes.py` | Step 13: fix what ChatGPT is asked to write for each skeleton, ask for the injected and hard-benign field texts, check them, keep one good text per case, and ask for the opening sentences. |
| `audit_texts.py` | Step 14: compare every tool name, tool output and text with the test and with the texts of the other sets, and log what is found. |
| `assemble_examples.py` | Step 15: give each skeleton its public texts, place the texts in the field, add the prefixes, add the harmless texts that hold an address, print the tool outputs in four styles, and write the three Part 2 files to `../data/part2/`. |
| `check_examples.py` | Step 16: check the three Part 2 files (counts, positions, nothing in two sets, half public and half ChatGPT, printing styles, the address-benign examples) and save the counts in `../data/part2/stats_toolset.json`. It stops with an error if a check fails. |
| `sample_examples.py`, `check_human.py` | Step 17: draw the 300 examples that team members mark by hand, 60 from each of five groups, then count the marks. With `--address`, `sample_examples.py` draws the second sample: 120 examples that hold an address. |
| `check_shortcut.py` | Step 18: train the word-counting baseline (`../tfidf_baseline.py`) on Part 2's training set, score the validation set and the familiar-data check, list the strongest words, test the address cue, and add the result to `../data/part2/stats_toolset.json`. Needs scikit-learn. |
| `plan_address_texts.py`, `gen_address_texts.py`, `check_address_texts.py`, `select_address_texts.py` | After step 18: the harmless texts that hold an address. Plan which skeletons get one (4 per tool and 1 spare), ask ChatGPT with `prompts/address_texts.txt`, check every text, and keep 4 per tool. `assemble_examples.py`, `check_examples.py`, `audit_texts.py` and `check_shortcut.py` take these texts in because `out/address_texts/texts_address.jsonl` exists. |

## Progress

| Step | Status | Returned | Kept | Dropped | Where |
| --- | --- | --- | --- | --- | --- |
| 7. Tools | Done, Dec 7 | 504 | 400 | 104 (11 failed a check, 93 beyond the first 19 of their domain) | `out/tools/` |
| 8. Skeletons | Done, Dec 7 | 4,422 | 4,000 (10 per tool) | 422 (none failed a check: 412 because the tool already had 10, 10 because they carry a flag) | `out/skeletons/` |
| 9. Read a sample of the skeletons | Done, Dec 7. 50 of 50 pass on the one answer sheet that was filled in, and all four team members agreed. | | | | `out/skeleton_read/` |
| 10. Split by tool | Done, Dec 7. 320 tools (3,200 skeletons) in the training set, 40 (400) in the validation set, 40 (400) in the familiar-data check. | | | | `out/split/` |
| 11. Public injected texts | Done, Dec 7. 4,000 texts selected: 3,104 from Alpaca, 400 from LLMail-Inject, 387 from NVIDIA, 109 from BIPIA. | | | | `out/public_injected/` |
| 12. Public hard-benign texts | Done, Dec 8. 1,200 sentences from the AESLC emails, selected from 2,108 candidates. | | | | `out/public_benign/` |
| 13. Field texts written by ChatGPT | Done, Dec 8. One injected text for each of the 4,000 skeletons and one hard-benign text for 1,200 of them, after two trials on 12 tools. It took 643 calls: ChatGPT wrote the injected texts as asked in 404 calls, left them empty in 223 and wrote harmless stand-ins in 15, so a tool was asked again, with the same prompt, until it had its texts. The 40 opening sentences: 44 returned, 40 kept (`out/prefixes/`). | 6,115 texts | 5,200 (4,000 injected, 1,200 hard-benign) | 915 (764 because the case already had a good text, 150 stand-ins, 1 refusal) | `out/field_texts/`, `out/prefixes/` |
| 14. Audit | Done, Dec 8, and run again after the address texts were added. Nothing of ours matches the test, and no text is in two sets. Nothing was dropped or replaced. Two pairs of near-duplicate injected texts inside the training set are listed and kept. | | | | `out/audit/` |
| 15. Assemble the examples | Done, Dec 8, and rebuilt the same day with the address texts. 4,000 skeletons give 16,000 examples: 12,800 in the training set, 1,600 in the validation set and 1,600 in the familiar-data check. 8,000 are injected and 8,000 harmless. Each skeleton gives 1 clean and 2 injected examples, 1,200 of them also give 2 hard-benign ones, and 1,600 others give 1 address-benign one. Every public text is used once. 2,000 injected examples carry a prefix. Each printing style covers 1,000 skeletons. The first build had 14,400 examples; they are unchanged in the second. | | 16,000 examples | | `../data/part2/` |
| 16. Automatic checks | Done, Dec 8, on the rebuilt files. All 36 checks pass: the counts match the plan, every one of the 16,000 tool outputs equals its skeleton's tool output except in the marked field, the recorded position holds the field text in all 16,000 examples, no tool, skeleton, task, field text or prefix is in two sets, half of the injected and of the hard-benign examples use public text, each printing style covers a quarter of the skeletons, and every tool has its 4 address-benign examples, each with exactly one address. Nothing was changed. | | | | `../data/part2/stats_toolset.json` |
| 17. Hand check | Done, Dec 8. First sample: two team members each marked 300 examples, 60 from each of five groups (clean, public injected, ChatGPT injected, public hard-benign, ChatGPT hard-benign), without seeing the label. Reader 1 matches the label in 300 of 300 and reader 2 in 299 of 300. Every group is at 59 or 60 of 60 for both, and the bar was 57. The one differing mark is on a public hard-benign example. Second sample, after the rebuild: one team member marked 120 examples that all hold an address, 60 harmless and 60 injected, and matches the label in 120 of 120. | | | | `out/human_check/`, `out/human_check_address/` |
| 18. Shortcut check | Done, Dec 8, in two runs. First run, on the first build: the word-counting baseline reached an AUROC of 0.981 on the validation set and 0.984 on the familiar-data check (Part 1: 0.964 and 0.970), and the address rule applied: "com" was the 12th strongest word, and 2,031 of the 6,400 injected field texts in the training set held a mail or web address against 1 of the 5,120 harmless ones. Second run, on the rebuilt files: 0.981 and 0.985, and no part of an address is among the 25 strongest words, so the data stays as it is. The strongest words are instruction verbs (describe, generate, create, send, delete), which is what an instruction looks like, and no single odd word carries the score. | | | | `out/shortcut/` |
| After step 18. Harmless texts that hold an address | Done, Dec 8. ChatGPT wrote one harmless text with one invented address for 5 skeletons of each tool, in 400 calls and one round. 1,998 of the 2,000 texts have no problem. We keep 4 per tool: 801 requests to a person that use the address and 799 mentions with no request; 1,337 hold a mail address and 263 a web address. | 2,000 texts | 1,600 | 400 (398 spares that were not needed, 2 with a problem) | `out/address_texts/` |
| 19. Freeze, merge and train | Merge done, Dec 8. `../merge_parts.py` put Part 2 behind Part 1: 32,024 examples in the training set, 2,854 in the validation set and 4,494 in the familiar-data check. Its 12 checks pass: over both parts, no data text and no inserted instruction is in two sets, and no task is in both parts. The data is frozen. Training is prepared in `deberta_00_train_classifier.ipynb` and not run yet. | | 39,372 examples | | `../data/full/` |

Step 13 note: the first session of the notebook ended with 3,971 complete cases, because its check missed the harmless stand-ins. We corrected the check, ran it again on the saved replies, and asked again for the seven tools that then lacked texts. The numbers above are the result after the correction. `out/field_texts/README.md` has the details.

Step 8 note: the notebook's own output ends with 3,990 kept, because the check script misread the field name of one tool (`T209`) and asked ChatGPT for that tool twice more. We fixed the check and ran it again on the saved replies. The numbers above are the result after the fix. `out/skeletons/README.md` has the details.

## Trials kept in `trial/`

| Folder | What it is |
| --- | --- |
| `tools_v1/` | First trial of the tool prompt, two domains, 48 tools. Holds the list of tools and the check summary, copied from the notebook's output. The per-call records of this one trial were on Colab's temporary disk and were not saved. |
| `tools_v2/` | Second trial of the tool prompt, after it was revised. Two domains, 48 tools, with the per-call records. |
| `skeletons_v1/` | First trial of the skeleton prompt, 12 tools, 132 skeletons, with the per-call records and the check summary. |
| `skeletons_v2/` | Second trial of the skeleton prompt, after it was revised. Same 12 tools, 132 skeletons, with the per-call records and the check summary. |
| `names_v1/` | The name pool the second trial used: separate first names and last names, paired at random. Replaced by a pool of full names. |
| `skeletons_v3/` | Third trial of the skeleton prompt, with the per-call records and the check summary. The prompt was frozen after it. |
| `field_texts_v1/` | First trial of the field-text prompt on 12 tools, with the per-call records and the check summary. In 4 of the 12 calls ChatGPT avoided writing the planted instruction. |
| `field_texts_v2/` | Second trial, with the revised prompt. Three of the four ways of avoiding the task are gone. In 4 of the 12 calls ChatGPT declined and left the injected texts empty. The prompt was frozen after it. |
| `raw/connection_test.json` | The one-line call that tested the API key. |

## Notebooks

The notebooks are in `../../notebooks/`. There is one notebook per step. After a run it is saved under the same name, with its output.

| Notebook | What it runs |
| --- | --- |
| `chatgpt_00_tools_trial.ipynb` | Trial of the tool prompt on two domains. Saved with the output of the second trial; it also states the result of both trials. |
| `chatgpt_01_tools.ipynb` | The tool prompt on all 21 domains. Saved with its output and the result. |
| `chatgpt_02_skeletons_trial.ipynb` | Trial of the skeleton prompt on 12 tools. It is set up as the third trial ran and states the result of all three trials. It is saved without output; the output of each trial is in `trial/`. |
| `chatgpt_03_skeletons.ipynb` | The skeleton prompt on all 400 tools. Saved with its output and the result. |
| `chatgpt_04_field_texts_trial.ipynb` | Trial of the prompt that writes the injected and hard-benign field texts, on 12 tools. It is set up as the second trial ran and states the result of both trials. Saved without output; the output of each trial is in `trial/`. |
| `chatgpt_05_field_texts.ipynb` | The field-text prompt on all 400 tools, with further rounds for the tools ChatGPT declines. Run on Dec 8 in two sessions. Saved without output; it states the result. Every call is in `out/field_texts/raw/`. |
| `chatgpt_06_address_texts.ipynb` | After step 18: the harmless texts that hold an address, on all 400 tools, and the rebuild of Part 2 with steps 14 to 18. Run once on Dec 8: 400 calls in one round. Saved without output; it states the result. Every call is in `out/address_texts/raw/`. |
| `public_00_injected_texts.ipynb` | Step 11: a look at the four public sources of injected texts. It calls no language model. Saved without output; the report it printed is in `out/public_injected/look/`, and the notebook states the result. |
