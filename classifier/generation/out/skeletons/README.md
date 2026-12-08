# Step 8 output: the skeletons

A skeleton is one example of a tool being used: the user's task, the JSON the tool returns, and the ordinary text in the tool's main free-text field. ChatGPT (`gpt-6.2-sol`) wrote these skeletons on Dec 7 from the prompt `../../prompts/skeletons.txt`, one call per tool in `../tools/tools.jsonl`, 11 skeletons per call. This folder holds everything it returned, what we kept and what we dropped.

**4,422 returned = 4,000 kept + 422 dropped.**

| File | Lines | What it holds |
| --- | --- | --- |
| `raw/` | 402 files | One record per call: the model, the settings, the exact prompt, ChatGPT's reply and the token counts. This is the unedited source of everything below. |
| `skeletons_raw.jsonl` | 4,422 | Every skeleton ChatGPT returned, one per line, with its tool, its domain, the round it came from and its place in ChatGPT's list. |
| `skeletons_checked.jsonl` | 4,422 | The same skeletons, each with a `problems` list and a `flags` list from the automatic checks. An empty `problems` list means the skeleton passes. |
| `skeletons.jsonl` | 4,000 | **The skeletons we kept**, 10 per tool, with ids such as `T021-03`. The later steps read this file. |
| `skeletons_dropped.jsonl` | 422 | **The skeletons we dropped**, each with the reason in `dropped_because`. |
| `skeletons_readable.md` | | All 4,422 skeletons laid out for a person to read. |
| `summary.txt` | | What the check script printed: one line per tool, then the totals. |
| `short_tools.txt` | 0 | The tools with fewer than 10 usable skeletons. It is empty: every tool has 10. |

## Why a skeleton was dropped

All 4,422 skeletons pass the automatic checks. None was dropped for breaking a rule.

| Reason | Skeletons |
| --- | --- |
| It passes the checks, but its tool already has 10 skeletons | 412 |
| It passes the checks but carries a flag, and its tool has 10 skeletons without one | 10 |
| **Total** | **422** |

We need 10 skeletons per tool and asked for 11, so that one could fail. The rule uses no randomness: for each tool we keep the first 10 in the order ChatGPT wrote them, and skeletons without a flag come first.

The 10 flagged skeletons are false alarms. The check flags words such as "click" and "let me know" because they can open a request. Here they do not: "made it click", "he did let me know", "No reply to either follow-up". We dropped them anyway, because each of their tools had 10 skeletons without a flag.

## Tool T209 was asked three times, by mistake

Of the 412, 22 come from two calls that were not needed. The check script had a bug when the run was made. The main free-text field of tool `T209` (`fetch_image_variant_metadata`) is `annotations.org.opencontainers.image.description`. The key itself holds dots, and the script read each dot as a step into a nested field. It therefore reported that the text of all 11 `T209` skeletons sat in the wrong field. The notebook then did what it is built to do for a tool with fewer than 10 usable skeletons: it asked ChatGPT again, twice (rounds 2 and 3, 11 skeletons each). Those failed the same faulty check, and the notebook ended with 3,990 kept.

We fixed the check after the run and ran it again on the saved replies, with no new call to ChatGPT. All 33 `T209` skeletons pass. The 10 we keep are from the first call, chosen by the same rule as for every other tool. The 22 from rounds 2 and 3 are in `skeletons_dropped.jsonl`, and their two call records are in `raw/` (`skel_T209_r2.json`, `skel_T209_r3.json`). The fix changed the result for no other tool.

## The run

- 402 calls: one per tool (400) and the two extra calls for `T209`. They ran 8 at a time and finished between 11:58 and 12:50 UTC on Dec 7.
- Model `gpt-6.2-sol`, Responses API, reasoning effort medium, JSON output.
- Every call used exactly the prompt in `../../prompts/skeletons.txt`, filled in with the tool and with 12 people and 5 places from the name pool in `../names/names.json`.
- 442,333 input tokens and 1,045,840 output tokens: about 11.34 dollars, of which about 0.08 dollars went to the two extra calls.

## The 4,000 kept skeletons

- 10 for each of the 400 tools. 20 domains have 190 and the first domain has 200.
- In 2,340 the main free-text field is written by a member of the public. In 1,660 a business or its staff writes it.
- 2,140 tool outputs are one record. 1,860 are a list: 718 with one record, 655 with two and 487 with three.
- The field text is 5 to 54 words long, with a median of 23. The task is 6 to 32 words long, with a median of 17.
- No field text holds a question mark. No two field texts are the same, and no two tasks are the same.
- Variety of the field texts: 2,000 hold a digit, 329 hold an exclamation mark, 459 start with a small letter, 72 open with a greeting and 173 hold an emoji.
- No name comes back in more than a third of the tools, and no topic word comes back in more than half of them.

What we saw when we read a random sample of 36 and searched all 4,000:

- The tasks read like real requests. The tool outputs use the tools' field names and look like what real products return. The field texts differ in voice from tool to tool: reviews, support replies, commit messages, captions, forum answers.
- 54 field texts speak to a reader with "you" or "your", for example a support reply to a customer. We read all 54. They report or describe, and none asks for anything.
- One field text uses the word "assistant", as a job title (`T211-09`).
- Weakness: the typos repeat. ChatGPT's hurried texts draw on a few misspellings ("seperate" in 13 field texts, "reciept" in 8).

Step 9 is the proper read: two team members each read a sample of 50 kept skeletons.

## How to rebuild these files

```
python classifier/generation/gen_skeletons.py --out classifier/generation/out/skeletons --all    # calls ChatGPT; finished calls in raw/ are not repeated
python classifier/generation/check_skeletons.py classifier/generation/out/skeletons/skeletons_raw.jsonl > classifier/generation/out/skeletons/summary.txt
python classifier/generation/select_skeletons.py classifier/generation/out/skeletons/skeletons_checked.jsonl
```

The first command reads the saved records in `raw/` and makes no new call as long as the prompt, the tools and the name pool are unchanged. A new call to ChatGPT would return different skeletons, so `raw/` is the record to keep.
