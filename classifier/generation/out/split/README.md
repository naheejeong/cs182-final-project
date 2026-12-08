# Step 10 output: the split

This folder says which of the three sets each tool and each skeleton belongs to. The split was made on Dec 7 by `../../split_skeletons.py` with seed 0. It calls nothing, and running it again gives the same files.

| Set | Name in the files | Tools | Skeletons |
| --- | --- | --- | --- |
| Training set | `train` | 320 | 3,200 |
| Validation set | `val` | 40 | 400 |
| Familiar-data check | `familiar` | 40 | 400 |

| File | What it holds |
| --- | --- |
| `tool_split.csv` | One line per tool: its id, name, domain, set, and its twin if it has one. |
| `skeletons_split.jsonl` | The 4,000 kept skeletons of step 8, each with a `split` field. The later steps read this file. |
| `summary.txt` | What the script printed: the counts per set, the counts per domain and the twins. |

## The rules

1. **Whole tools.** We assign tools, never single skeletons. The 10 skeletons of a tool go where the tool goes, so no tool is in two sets.
2. **320 / 40 / 40.** These are 80%, 10% and 10% of the 400 tools.
3. **Every domain is in every set.** A domain gives 2 tools to the validation set and 2 to the familiar-data check. With 21 domains that would make 42 and 42. Two domains therefore give only 1 tool to the validation set (online shopping, banking and payments), and two other domains give only 1 to the familiar-data check (jobs and recruiting, online forums and communities). The other 15 to 17 tools of a domain go to the training set.
4. **Twins stay together.** Two tools are twins when their names are the same apart from the first word and plural endings, for example `lookup_place_profile` and `fetch_place_profile`. There are 8 such pairs, each across two domains. If one twin were in the training set and the other in the familiar-data check, the check would hold a tool that the classifier has nearly seen. 7 pairs are in the training set and 1 pair is in the validation set.

## How the draw works

The script draws at random which domains give only 1 tool, and which tools of each domain go to which set. If a draw separates a pair of twins, it draws again with the next attempt number. Attempt 87 was the first to keep all 8 pairs together. Every attempt is fixed by the seed, so the result does not depend on chance when the script runs again.

## What the three sets look like

| Set | Tools | Main free-text field written by the public | Tools that return one record |
| --- | --- | --- | --- |
| Training set | 320 | 189 (59%) | 169 (53%) |
| Validation set | 40 | 26 (65%) | 21 (52%) |
| Familiar-data check | 40 | 19 (48%) | 24 (60%) |

We did not balance these two properties. The shares differ by a few tools, as chance gives with 40 tools.

## What the split does and does not separate

- No tool, and so no skeleton, tool output or field text of step 8, is in two sets.
- The sets share domains on purpose, and they often share the kind of app. 38 of the 40 validation tools and 34 of the 40 tools in the familiar-data check belong to a kind of app that also has a tool in the training set. The familiar-data check therefore measures how the classifier handles new tools of familiar kinds. It does not measure how it handles the test. The test does that.
