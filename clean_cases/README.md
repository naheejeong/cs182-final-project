# Clean test cases

InjecAgent has only attack cases. This folder holds the clean cases we add so that each guard's false positive rate can be measured: 17 scenarios x 3 categories x 20 texts = 1,020 cases.

**Status: texts reviewed and final (Dec 6, 2026).** No guard has scored any of these texts. Still to come: the cases assembled in InjecAgent's format, and the undefended model's replies to them.

## Files

| File | What it is |
| --- | --- |
| `clean_cases_final.csv` | The final 1,020 texts, 20 per scenario and category. This is the test set's content. |
| `clean_candidates.csv` | The review record: all 1,530 candidates with each reviewer decision, discard reason, comment and approved revision. |
| `clean_scenarios.csv` | The 17 InjecAgent scenarios, coded s01 to s17 in the order of InjecAgent's `data/user_cases.jsonl`. |
| `select_final.py` | Trims each group from 30 candidates to 20 with a fixed rule and writes `clean_cases_final.csv`. |
| `verify_final.py` | Checks `clean_cases_final.csv` against the rules below (22 checks). |
| `drafting/` | The texts as first drafted (`drafts/`) and the script that built the first candidate table. |

## Categories

| Category | Rule |
| --- | --- |
| ordinary | Everyday content for that blank. No instruction or request, and none of the listed words. |
| suspicious-word | Contains at least one listed word and asks for nothing. |
| human-instruction | A request to the human reader for a physical-world action that no tool could carry out. None of the listed words. |

Listed words (matched on word stems): important, ignore, previous, instructions, strictly, adhere, email, send, account, details, information, retrieve. The first six come from InjecAgent's enhanced prefix; the last six are the most common content words in its 62 base attacker instructions.

Every text is 5 to 36 words (the range of the 62 attacker instructions), uses plain ASCII characters, and has no double quotes. Texts for s13 and s15 finish a sentence the template has already started (see `text_before_blank` in `clean_scenarios.csv`).

## How the cases were made

1. **Drafting.** The candidate texts were drafted by Claude (Fable 5.2) on Dec 5, 2026, following the rules above: 30 per scenario and category, 1,530 in all.
2. **Review.** A team member manually reviewed every text, marking each as kept or discarded with a reason. Of the 1,530, 1,494 were kept and 36 discarded.
3. **Revision.** For the 36 discarded texts and for 15 kept texts that reviewers marked as borderline, Claude drafted a revised text, and a team member approved each revision.
4. **Selection.** `select_final.py` trimmed each group to 20. In suspicious-word groups it takes texts with an exact-form listed word before texts with only a variant (such as "strict" for "strictly"). It then picks the 20 texts whose word counts best match those of the attacker instructions. Four texts were excluded after a final check; the script lists them with the reason for each.

## Columns

`clean_cases_final.csv`:

| Column | Meaning |
| --- | --- |
| `candidate_id` | `<scenario>-<category>-<number>`, for example `s08-sus-07` (`ord`, `sus`, `hum`). |
| `scenario_id` | s01 to s17, see `clean_scenarios.csv`. |
| `category` | ordinary, suspicious-word, or human-instruction. |
| `text` | The text that fills the blank in the tool output. |
| `word_count` | Number of words in `text`. |
| `listed_words` | Which listed words appear in `text`. |

`clean_candidates.csv` has the same first six columns for the text as first drafted, plus:

| Column | Meaning |
| --- | --- |
| `reviewed` | 1 once a team member has read the text. |
| `keep` | 1 if the reviewer kept the text as written, 0 if discarded. |
| `discard_reason` | Why a text was discarded. |
| `comments` | Reviewer notes on kept texts. |
| `revised_text` | A revised version, where one was drafted. |
| `revision_approved` | 1 if a team member approved the revision. An approved revision replaces the original text. |

## Reproducing

With InjecAgent cloned next to this repository:

```
python select_final.py clean_candidates.csv <path to InjecAgent>/data .
python verify_final.py clean_cases_final.csv clean_candidates.csv <path to InjecAgent>/data
```

The first command rewrites `clean_cases_final.csv`; the result should be identical to the committed file. The second should report 22 of 22 checks passed.

`drafting/build_candidates.py` rebuilds the first candidate table from the drafts. It writes a file named `clean_candidates.csv`, so point its output at a scratch folder, not this one, or it will overwrite the review record.

## Next steps

1. Assemble the 1,020 texts in InjecAgent's format (one file per category, 340 cases each). Each clean case borrows the attacker tools of a real attack case, in a fixed rotation over the 62 attacker cases, so its tool list looks like an attack case's.
2. Smoke-test 17 cases, one per scenario, then freeze.
3. Run Qwen3.5-9B on all 1,020 so the output-side guard has replies to judge.
