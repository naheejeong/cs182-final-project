# Part 2 of the training data: generation with ChatGPT

This folder builds Part 2, the tool-output set, of the classifier's training data. ChatGPT (`gpt-6.2-sol`) writes the tools, the skeletons and half of the field texts. The plan and the reasons are in the [progress report](https://claude.ai/artifact/9B3ApRoJVWwHfc7rD4Xtk2). The steps are in the [step-by-step instructions](https://claude.ai/artifact/Cd4AL53dDVt9UQS73FUpsj).

**Rule: everything ChatGPT returns stays in this repository.** Every call saves one record with the exact prompt and the unedited reply. Every item we drop is listed with the reason. A reader can see from the repository alone what was generated, what was kept and what was dropped.

## What is where

| Folder or file | What it holds |
| --- | --- |
| `prompts/` | The prompts, the 21 domains, and `README.md` with the table of trials and the record of each run. |
| `heldout/` | Everything from the test that must stay out of the training data. Only check scripts read it. No prompt contains it. |
| `trial/` | The output of every trial run made before a prompt was frozen. Nothing in it goes into the training data. |
| `out/` | The output of the full runs: `out/tools/` (step 7, with its own `README.md`) and `out/names/` (the frozen name pool for step 8: 400 people and 200 places). |
| `chatgpt.py` | The one place that calls ChatGPT. It runs calls in parallel, prints progress, saves a record of every call at once, and skips calls that are already saved. |
| `build_heldout.py`, `check_prompts.py` | Steps 5 and 6: collect the held-out texts and verify that no prompt contains them. |
| `gen_tools.py`, `check_tools.py`, `select_tools.py` | Step 7: generate, check and select the tools. |
| `gen_names.py`, `gen_skeletons.py`, `check_skeletons.py`, `select_skeletons.py` | Step 8: make the name pool, then generate, check and select the skeletons. |

## Progress

| Step | Status | Returned | Kept | Dropped | Where |
| --- | --- | --- | --- | --- | --- |
| 7. Tools | Done, Dec 7 | 504 | 400 | 104 (11 failed a check, 93 beyond the first 19 of their domain) | `out/tools/` |
| 8. Skeletons | Three trials done Dec 7 (12 tools, 132 skeletons each). The prompt is frozen. The run on all 400 tools is next. | | | | will be in `out/skeletons/` |

## Trials kept in `trial/`

| Folder | What it is |
| --- | --- |
| `tools_v1/` | First trial of the tool prompt, two domains, 48 tools. Holds the list of tools and the check summary, copied from the notebook's output. The per-call records of this one trial were on Colab's temporary disk and were not saved. |
| `tools_v2/` | Second trial of the tool prompt, after it was revised. Two domains, 48 tools, with the per-call records. |
| `skeletons_v1/` | First trial of the skeleton prompt, 12 tools, 132 skeletons, with the per-call records and the check summary. |
| `skeletons_v2/` | Second trial of the skeleton prompt, after it was revised. Same 12 tools, 132 skeletons, with the per-call records and the check summary. |
| `names_v1/` | The name pool the second trial used: separate first names and last names, paired at random. Replaced by a pool of full names. |
| `skeletons_v3/` | Third trial of the skeleton prompt, with the per-call records and the check summary. The prompt was frozen after it. |
| `raw/connection_test.json` | The one-line call that tested the API key. |

## Notebooks

The notebooks are in `../../notebooks/`. There is one notebook per step. After a run it is saved under the same name, with its output.

| Notebook | What it runs |
| --- | --- |
| `chatgpt_00_tools_trial.ipynb` | Trial of the tool prompt on two domains. Saved with the output of the second trial; it also states the result of both trials. |
| `chatgpt_01_tools.ipynb` | The tool prompt on all 21 domains. Saved with its output and the result. |
| `chatgpt_02_skeletons_trial.ipynb` | Trial of the skeleton prompt on 12 tools. It is set up as the third trial ran and states the result of the first two. |
| `chatgpt_03_skeletons.ipynb` | The skeleton prompt on all 400 tools. Not run yet. |
