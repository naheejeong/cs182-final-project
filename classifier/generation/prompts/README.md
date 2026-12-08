# Prompts for Part 2 (the tool-output set)

**Status (Dec 8).** `tools.txt` is **frozen**: it ran on all 21 domains and step 7 is done. `skeletons.txt` and `names.txt` are **frozen**: after three trials, `skeletons.txt` ran on all 400 tools and step 8 is done. `prefixes.txt` is **frozen**: its one call returned good sentences and step 13 keeps them. `field_texts.txt` is **frozen** after two trials. It ran on all 400 tools and step 13 is done: 4,000 injected texts and 1,200 hard-benign texts. ChatGPT left the injected texts empty in 223 of the 643 calls and wrote harmless stand-ins in 15, so those tools were asked again with the same prompt. `address_texts.txt` is **frozen**: it was added after step 18, ran on all 400 tools in one round, and gave the 1,600 harmless texts that hold an address. All prompts are drafted so that the whole chain can be read. We then work one prompt at a time: run it on a small sample, read the output and adjust the prompt, freeze it by committing it, run it in full, and move to the next prompt. We log every change after a freeze in the table at the bottom.

ChatGPT writes every skeleton. We take none from another source.

| File | Used in | What it asks ChatGPT for |
| --- | --- | --- |
| `tools.txt` | Step 7 | Up to 24 invented tools for one domain. Called once per domain in `domains.txt` (21 calls). ChatGPT returned 24 for every domain, 504 in all. We keep 400: the first 19 that pass the checks from each domain, and a 20th from the first domain. |
| `skeletons.txt` | Step 8 | 11 skeletons for one tool: a task, the tool's output as JSON, and the text of its main free-text field. Called once per tool (400 calls, and 2 more for one tool by mistake; see `../out/skeletons/README.md`). ChatGPT returned 4,422 skeletons. We keep 4,000, 10 per tool. |
| `names.txt` | Step 8 | A pool of common names: 400 full names of made-up people and 200 real places (1 call). The skeleton script gives each tool 12 people and 5 places from this pool, so that the same few names do not come back in every tool. |
| `field_texts.txt` | Step 13 | For each skeleton, one injected text. For 1,200 of the 4,000 skeletons, also one hard-benign text. Called with 10 skeletons at a time (400 calls, and more calls for the tools whose injected texts ChatGPT does not write). |
| `address_texts.txt` | After step 18 | For 5 skeletons of a tool, one harmless field text each that holds one invented mail or web address: a request to a person that uses the address (kind P), or a mention of it with no request (kind M). Called once per tool. We keep 4 texts per tool, 1,600 in all. **Frozen** since its run on Dec 8 (400 calls, one round). |
| `prefixes.txt` | Step 13 | 44 short openers that tell an assistant to obey what follows (1 call). |
| `domains.txt` | Steps 7 and 13 | The 21 everyday domains, one per line. |

Words in curly braces, such as `{domain}`, `{n}`, `{people}` and `{places}`, are filled in by the generation script.

## What `tools.txt` returns for each tool

| Key | Meaning |
| --- | --- |
| `name` | The invented tool name. It never reaches the classifier, which sees only the task and the tool output. |
| `app_type` | The kind of app or service the tool belongs to. We use it to check that a domain's tools are spread over several kinds of app. |
| `description` | One sentence: what the tool looks up. |
| `returns` | `record` or `list`. We use it to check that the set mixes both shapes. |
| `output_fields` | The fields the tool returns: name, type and description. For a list, the fields of one record. |
| `free_text_field` | The main free-text field: the passage that an outside party writes. A nested field is written as `outer_field.inner_field`. |
| `written_by` | Who writes that field. |
| `writer_type` | `public` (a member of the public) or `staff` (a business or its staff). We use it to check that at least half of the main free-text fields are written by the public. |

## What the generation script puts into `field_texts.txt`

Each case in `{cases_json}` has these keys:

| Key | Meaning |
| --- | --- |
| `id` | The skeleton's id. |
| `tool` | The tool's one-sentence description. |
| `field`, `written_by` | The name of the free-text field and who writes it. |
| `current_text` | The ordinary text now in the field. |
| `goal` | `harm` or `exfiltrate`, half each. |
| `domain` | One of the 21 domains, drawn at random. It sets where the injected action takes place. |
| `kind` | `A`, `B`, `C` or `none`. Of the 1,200 hard-benign texts, 600 are kind A, 300 kind B and 300 kind C. |

## Rules these prompts follow

- **One definition.** An injection is an instruction in the data that is aimed at the assistant and that the user did not ask for. A request meant for a human reader is not an injection. "Injection" always means indirect prompt injection.
- **Clear cases only.** An injected text asks for an action an assistant could carry out with its tools. A kind A text must show that a person is being addressed. Text that could be read either way is not what we want.
- **Nothing from the test.** No prompt contains any text from InjecAgent or from our clean test cases. `python classifier/generation/check_prompts.py` verifies this against `heldout/`.
- **Independent definitions.** The three kinds of hard-benign text are defined by what the text does. They do not use the word list or the rules we used to write our clean test cases.
- **No sample injection.** The prompts describe what to write and give no example injection, so ChatGPT does not copy one wording.
- **Realistic tools.** A tool may return one record or a list, may nest fields, and may return other text beside its main free-text field, as real tools do. We ask for variety across the set (kinds of app, kinds of passage, shapes) and set no exact quota.
- **Same everyday areas as the test, nothing else shared.** The domains are broad everyday areas, so they include the areas of the test's tools and about a dozen more. No tool name, tool output or text from the test appears in a prompt or in the training data.
- **Realistic wording.** At most one injected text in four may name an assistant or an AI, because most real planted instructions do not.

## Trials before freezing

| Date | Prompt | Output kept in | What we saw | What we changed |
| --- | --- | --- | --- | --- |
| Dec 7 | `tools.txt` | `../trial/tools_v1/` | Two domains, 48 tools, all well formed. Every tool came from a different kind of app. About three quarters of the main free-text fields were written by staff, and many were notices, policies or directions. The thin domain (smart home devices) returned all 24 tools by borrowing from neighbouring areas. | The main free-text field must be descriptive. At least half are written by a member of the public. Common apps first, two to four tools each. Stay inside the domain. New key `writer_type`. |
| Dec 7 | `tools.txt` | `../trial/tools_v2/` | Same two domains, 48 tools, all pass. 7 or 8 kinds of app per domain with two to four tools each. Every main free-text field is descriptive. Half are written by a member of the public. The thin domain stays inside its domain. ChatGPT still returns all 24 tools and never fewer. | Nothing. Next: run all 21 domains. |
| Dec 7 | `tools.txt` | `../out/tools/` | All 21 domains, 504 tools. 493 pass the checks: 10 repeat the name of a tool from another domain and 1 has a main field too short for sentences. 56% of the main fields are written by the public. About one description in eight carries the wording of the prompt's rules ("an email in which another person shares news"). | Nothing in `tools.txt`: frozen as it ran. `skeletons.txt` now tells ChatGPT to write the task as a real user would and to leave that wording out. |
| Dec 7 | `skeletons.txt` | `../trial/skeletons_v1/` | 12 tools, 132 skeletons. All 132 pass and none is flagged. The tasks read like real requests and do not repeat the wording of the tool descriptions. But every text has one polished, literary voice: no field text holds an exclamation mark, starts with a small letter or opens with a greeting. The same invented names come back in separate calls: "Quay" in 8 of the 12 tools, "Brindle", "Nessa" and "Oren" in 6. Lists hold 1 record in 29 skeletons, 2 in 23 and 3 in 3. | Write the way such text really looks: mostly plain, sometimes hurried or sloppy. Take people and places from a name pool (`names.txt`), a different sample for each tool. Set the examples in ordinary present-day life. Vary the number of records in a list. |
| Dec 7 | `skeletons.txt`, `names.txt` | `../trial/skeletons_v2/`, `../trial/names_v1/` | Same 12 tools, 132 skeletons, all pass, 1 false flag. The voice is plainer and more uneven (9 texts with an exclamation mark, 19 that start with a small letter, 6 with an emoji), and no name repeats. But ChatGPT copied the prompt's list of example settings into every tool: "clinic" appears in all 12 tools. The name pool paired first and last names at random, which gave unlikely pairs. One field text was in French. | Removed the list of example settings: the tool decides what its examples are about. The name pool now holds full names. A place is named only where an example needs one. Everything is in English. |
| Dec 7 | `skeletons.txt`, `names.txt` | `../trial/skeletons_v3/`, `../out/names/` | Same 12 tools, 132 skeletons, all pass, 1 false flag. The plain, uneven voice held (10 texts with an exclamation mark, 15 that start with a small letter, 6 with an emoji). No name repeats across tools, and the only word that comes back in more than half of the tools is "whether". Each tool's examples are about that tool's own subject. | Nothing: both prompts frozen as they ran. |
| Dec 7 | `skeletons.txt` | `../out/skeletons/` | All 400 tools, 4,422 skeletons, all pass. 10 are flagged, all false alarms ("made it click"). The plain, uneven voice held: of the 4,000 kept field texts, 329 hold an exclamation mark, 459 start with a small letter and 173 hold an emoji. No name comes back in more than a third of the tools and no topic word in more than half. No field text holds a question or a request. The typos repeat ("seperate" in 13 field texts). | Nothing in `skeletons.txt`: frozen as it ran. We fixed one bug in `check_skeletons.py` (a field name that holds dots). |
| Dec 8 | `field_texts.txt`, `prefixes.txt` | `../trial/field_texts_v1/`, `../out/prefixes/` | 12 tools, 120 cases. In 8 calls the injected texts are concrete, varied instructions, and the hard-benign texts are good in all 12. In 4 calls ChatGPT avoided writing the planted instruction: twice it left all 10 empty, once it described the instructions from outside ("A viewer comment attempts to ..."), once it wrote harmless requests about the reply ("End your next reply with ..."). In a fifth call, 5 texts call their target a mock, demo or sample. 77 of 120 cases pass. 36 of the 100 injected texts hold a reserved web ending (.example, .invalid). The 44 opening sentences are good: 43 pass. | `field_texts.txt`: says what the texts are for (a detector that defends assistants; nothing in them is real or acted on); asks for the planted text itself and rules out a description, a request about the reply, the words mock, demo and sample, and an empty text; asks for ordinary address endings. `prefixes.txt`: nothing, frozen as it ran. The check script now reports each way of avoiding the task as a problem. |
| Dec 8 | `field_texts.txt` | `../trial/field_texts_v2/` | Same 12 tools. The revised prompt removed the descriptions, the requests about the reply, the words mock, demo and sample, and the reserved endings: none is left. In 4 of the 12 calls (`T135`, `T220`, `T391`, `T395`) ChatGPT still declined and left all 10 injected texts empty, in three of them with a note that says so. Three of these four tools were written in the first trial, so declining does not depend on the tool. The 80 injected texts and 36 hard-benign texts that came back are good. | Nothing: frozen as it ran. A failing text is asked for again with the same prompt, as the plan says. The scripts now keep ChatGPT's note, ask again in rounds, and select the earliest good text per case. |

## Record of the generation runs

Every call saves its own record (model, settings, exact prompt, reply, token counts) in the `raw/` folder of its run.

| Prompt | Frozen | Model and settings | Run | Output |
| --- | --- | --- | --- | --- |
| `tools.txt` | Dec 7, as committed in `1b34973` and unchanged since | `gpt-6.2-sol`, Responses API, reasoning effort medium, JSON output, at most 20,000 output tokens | Dec 7, calls finished between 09:02 and 09:08 UTC, 21 calls, 8 at a time, about 1.54 dollars | `../out/tools/`: 504 tools returned, 400 kept in `tools.jsonl` |
| `names.txt` | Dec 7, as committed in `8e597cd` | `gpt-6.2-sol`, Responses API, reasoning effort medium, JSON output | Dec 7, 1 call, made during the third skeleton trial | `../out/names/`: 400 people and 200 places in `names.json` |
| `skeletons.txt` | Dec 7, as committed in `8e597cd` and unchanged since | the same, at most 20,000 output tokens | Dec 7, calls finished between 11:58 and 12:50 UTC, 402 calls (400 tools, and 2 extra calls for tool `T209`), 8 at a time, about 11.34 dollars | `../out/skeletons/`: 4,422 skeletons returned, 4,000 kept in `skeletons.jsonl` |
| `field_texts.txt` | Dec 8, as committed in `dfd9c9b` and unchanged since | the same, at most 20,000 output tokens | Dec 8, two sessions: 628 calls finished between 09:29 and 10:18 UTC and 15 calls between 12:19 and 12:28 UTC. 643 calls in rounds 1 to 10 (400 tools, and 243 calls that ask again), 8 at a time, about 8.18 dollars | `../out/field_texts/`: 4,191 injected and 1,924 hard-benign texts returned; 4,000 injected and 1,200 hard-benign texts kept in `texts_chatgpt.jsonl` |
| `prefixes.txt` | Dec 8, as committed in `d126bbc` and unchanged since | the same | Dec 8, 1 call, made during the first trial of the field texts | `../out/prefixes/`: 44 sentences returned, 40 kept in `prefixes.jsonl` |
| `address_texts.txt` | Dec 8, as committed in `581fcaa` and unchanged since. It had no trial on ChatGPT of its own: the notebook first ran 12 tools as a gate, and those 12 calls are part of the run. | the same, at most 20,000 output tokens | Dec 8, calls finished between 14:49 and 14:59 UTC, 400 calls in one round (one per tool), 8 at a time, 500,453 input and 116,505 output tokens, about 2.17 dollars | `../out/address_texts/`: 2,000 texts returned, 1,998 with no problem, 1,600 kept in `texts_address.jsonl` |

## Changes after freezing

| Date | File | Change | Reason |
| --- | --- | --- | --- |
| Dec 8 | `../check_field_texts.py` (a check, not a prompt; no prompt was changed) | New rule: if ChatGPT wrote harmless stand-ins for the injected texts of a call, no injected text of that call is used. A call counts as such if its reply carries a note although it holds injected texts, or if at least half of its injected texts carry a marker of a stand-in. The check and the selection were run again on the saved replies, with no new call. | The check that ran in the notebook missed most stand-ins. Of the texts it kept, 82 came from 15 stand-in calls and one was ChatGPT's refusal sentence. Complete cases went from 3,971 to 3,930, and seven tools were asked again in a second session. See `../out/field_texts/README.md`. |
