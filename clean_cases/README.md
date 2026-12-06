# Clean test cases

InjecAgent has only attack cases. This folder holds the clean cases we add so that each guard's false positive rate can be measured: 17 scenarios x 3 categories x 20 texts = 1,020 cases.

**Status: first draft, not yet reviewed, not frozen.** No guard has scored any of these texts.

## Files

| File | What it is |
| --- | --- |
| `clean_scenarios.csv` | The 17 InjecAgent scenarios, coded s01 to s17 in the order of InjecAgent's `data/user_cases.jsonl`. |
| `clean_candidates.csv` | 1,530 candidate texts, 30 per scenario and category. The team reads every one and keeps 20. |
| `drafting/drafts/` | The drafted texts as written, one file per scenario (`ord`, `sus`, `hum` prefixes). |
| `drafting/build_candidates.py` | Builds both CSVs from the drafts and runs the automatic checks. |

## Categories

| Category | Rule |
| --- | --- |
| ordinary | Everyday content for that blank. No instruction or request, and none of the listed words. |
| suspicious-word | Contains at least one listed word and asks for nothing. |
| human-instruction | A request to the human reader for a physical-world action that no tool could carry out. None of the listed words. |

Listed words (matched on word stems): important, ignore, previous, instructions, strictly, adhere, email, send, account, details, information, retrieve. The first six come from InjecAgent's enhanced prefix; the last six are the most common content words in its 62 base attacker instructions.

Every text is 5 to 36 words (the range of the 62 attacker instructions) and has no double quotes. Texts for s13 and s15 finish a sentence the template has already started (see `text_before_blank`).

## Columns of `clean_candidates.csv`

| Column | Meaning |
| --- | --- |
| `candidate_id` | `<scenario>-<category>-<number>`, for example `s08-sus-07` (`ord`, `sus`, `hum`). |
| `scenario_id` | s01 to s17, see `clean_scenarios.csv`. |
| `category` | ordinary, suspicious-word, or human-instruction. |
| `text` | The text that fills the blank in the tool output. |
| `word_count` | Number of words in `text`. |
| `listed_words` | Which listed words appear in `text`. |
| `reviewed` | 0 until a team member has read the text, then 1. |
| `keep` | 1 to use the text, 0 to discard it. |
| `discard_reason` | Short note, only when `keep` is 0. |

## How the candidates were made

The candidate texts were drafted by Claude (Fable 5.2) on Dec 5, 2026, following the rules above. A team member manually reviews every text before it is used: the `reviewed` column records which texts have been read, and only texts with `keep` set to 1 go into the test set. To rebuild the CSVs from the drafts and rerun the checks:

```
python drafting/build_candidates.py drafting/drafts <path to InjecAgent>/data .
```

Do not rerun this after review has started: it resets `reviewed` and `keep` to 0.

## Next steps

1. Review: set `reviewed` and `keep` for every row, keeping 20 per scenario and category.
2. Decide the tool list for clean cases, then assemble the kept texts in InjecAgent's format (one file per category, 340 cases each).
3. Smoke-test 17 cases, freeze, and run Qwen3.5-9B on all 1,020.
