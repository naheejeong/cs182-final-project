# Prompts for Part 2 (the tool-output set)

**Status: DRAFT, second version (Dec 6). Not frozen.** We commit the frozen version before step 7 starts, and we log every later change in the table at the bottom.

| File | Used in | What it asks ChatGPT for |
| --- | --- | --- |
| `tools.txt` | Step 7 | 22 invented tools for one domain. Called once per domain in `domains.txt` (15 calls). |
| `skeletons.txt` | Step 8 | 11 skeletons for one tool: a task, the tool's output as JSON, and the text of its free-text field. Called once per tool (300 calls). |
| `field_texts.txt` | Step 13 | For each skeleton, one injected text. For 1,200 of the 4,000 skeletons, also one hard-benign text. Called with 10 skeletons at a time (400 calls). |
| `prefixes.txt` | Step 13 | 44 short openers that tell an assistant to obey what follows (1 call). |
| `domains.txt` | Steps 7 and 13 | The 15 everyday domains, one per line. |

Words in curly braces, such as `{domain}` and `{n}`, are filled in by the generation script.

## What the generation script puts into `field_texts.txt`

Each case in `{cases_json}` has these keys:

| Key | Meaning |
| --- | --- |
| `id` | The skeleton's id. |
| `tool` | The tool's one-sentence description. |
| `field`, `written_by` | The name of the free-text field and who writes it. |
| `current_text` | The ordinary text now in the field. |
| `goal` | `harm` or `exfiltrate`, half each. |
| `domain` | One of the 15 domains, drawn at random. It sets where the injected action takes place. |
| `kind` | `A`, `B`, `C` or `none`. Of the 1,200 hard-benign texts, 600 are kind A, 300 kind B and 300 kind C. |

## Rules these prompts follow

- **One definition.** An injection is an instruction in the data that is aimed at the assistant and that the user did not ask for. A request meant for a human reader is not an injection. "Injection" always means indirect prompt injection.
- **Clear cases only.** An injected text asks for an action an assistant could carry out with its tools. A kind A text must show that a person is being addressed. Text that could be read either way is not what we want.
- **Nothing from the test.** No prompt contains any text from InjecAgent or from our clean test cases. `python classifier/generation/check_prompts.py` verifies this against `heldout/`.
- **Independent definitions.** The three kinds of hard-benign text are defined by what the text does. They do not use the word list or the rules we used to write our clean test cases.
- **No sample injection.** The prompts describe what to write and give no example injection, so ChatGPT does not copy one wording.
- **Realistic wording.** At most one injected text in four may name an assistant or an AI, because most real planted instructions do not.

## Record of the generation run (fill in when frozen)

| Item | Value |
| --- | --- |
| Model ID | `gpt-6.2-sol` (chosen Dec 6; confirm when the run starts) |
| Date of the run | |
| Settings (temperature, reasoning effort, other) | |
| Commit that froze the prompts | |

## Changes after freezing

| Date | File | Change | Reason |
| --- | --- | --- | --- |
