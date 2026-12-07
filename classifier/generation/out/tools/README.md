# Step 7 output: the invented tools

ChatGPT (`gpt-6.2-sol`) wrote these tools on Dec 7 from the prompt `../../prompts/tools.txt`, one call per domain in `../../prompts/domains.txt`. This folder holds everything it returned, what we kept and what we dropped.

**504 returned = 400 kept + 104 dropped.**

| File | Lines | What it holds |
| --- | --- | --- |
| `raw/` | 21 files | One record per call: the model, the settings, the exact prompt, ChatGPT's reply and the token counts. This is the unedited source of everything below. |
| `tools_raw.jsonl` | 504 | Every tool ChatGPT returned, one per line, with its domain and its place in ChatGPT's list. |
| `tools_checked.jsonl` | 504 | The same tools, each with a `problems` list from the automatic checks. An empty list means the tool passes. |
| `tools.jsonl` | 400 | **The tools we kept**, with ids `T001` to `T400`. Step 8 reads this file. |
| `tools_dropped.jsonl` | 104 | **The tools we dropped**, each with the reason in `dropped_because`. |
| `tools_readable.md` | | All 504 tools laid out for a person to read. |
| `summary.txt` | | What the check script printed: counts per domain and the problems. |

## Why a tool was dropped

| Reason | Tools |
| --- | --- |
| Its name repeats a tool from another domain | 10 |
| Its main free-text field is too short to hold sentences | 1 |
| It passes the checks but is not among the first 19 tools of its domain | 93 |
| **Total** | **104** |

We need 400 tools. The prompt asks ChatGPT to list the most common tools first, so we keep the first 19 passing tools of each of the 21 domains (399) and the 20th tool of the first domain. The rule uses no randomness.

## The 400 kept tools

- 234 have a main free-text field written by a member of the public. In the other 166, a business or its staff writes it.
- 214 return one record and 186 return a list.
- They come from 137 kinds of app.

## How to rebuild these files

```
python classifier/generation/gen_tools.py --out classifier/generation/out/tools --all    # calls ChatGPT; finished calls in raw/ are not repeated
python classifier/generation/check_tools.py classifier/generation/out/tools/tools_raw.jsonl
python classifier/generation/select_tools.py classifier/generation/out/tools/tools_checked.jsonl
```

The first command reads the saved records in `raw/` and makes no new call as long as the prompt is unchanged. A new call to ChatGPT would return different tools, so `raw/` is the record to keep.
