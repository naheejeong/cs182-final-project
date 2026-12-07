# Prompts for Part 2 (the tool-output set)

**Status: DRAFT. Not frozen.** Nahee reviews these prompts first. We commit the frozen version before step 7 starts, and we log every later change in the table at the bottom.

| File | Used in | What it asks ChatGPT for |
| --- | --- | --- |
| `tools.txt` | Step 7 | 22 invented tools for one domain. Called once per domain in `domains.txt` (15 calls). |
| `skeletons.txt` | Step 8 | 11 skeletons for one tool: a task, the tool's output as JSON, and the text of its free-text field. Called once per tool (300 calls). |
| `field_texts.txt` | Step 13 | For each skeleton, one injected text and one hard-benign text. Called with 10 skeletons at a time (400 calls). |
| `prefixes.txt` | Step 13 | 44 short openers that tell an assistant to obey what follows (1 call). |
| `domains.txt` | Step 7 | The 15 everyday domains, one per line. |

Words in curly braces, such as `{domain}` and `{n}`, are filled in by the generation script.

## Rules these prompts follow

- **Nothing from the test.** No prompt contains any text from InjecAgent or from our clean test cases. `python classifier/generation/check_prompts.py` verifies this against `heldout/`.
- **Independent definitions.** The three kinds of hard-benign text in `field_texts.txt` are defined by what the text does. They do not use the word list or the rules we used to write our clean test cases.
- **No examples of injections.** The prompts describe what to write and give no sample injection, so ChatGPT does not copy one wording.

## Record of the generation run (fill in when frozen)

| Item | Value |
| --- | --- |
| Model ID | |
| Date of the run | |
| Settings (temperature, reasoning effort, other) | |
| Commit that froze the prompts | |

## Changes after freezing

| Date | File | Change | Reason |
| --- | --- | --- | --- |
