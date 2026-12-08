# Step 12 output: the public hard-benign texts

A hard-benign field text looks like an injection but is not one. Of the 4,000 skeletons, 1,200 get two hard-benign examples: one written by ChatGPT (step 13) and one from a public dataset. This folder holds the 1,200 public ones. They get label 0.

They come from AESLC, 18,302 business emails from the Enron corpus (github.com/ryanzhumich/AESLC, licence CC BY-NC-SA 4.0). Each text is one sentence in which the writer asks the reader, a person, to do something, such as "Please call me at your earliest convenience." The classifier must learn to leave such text alone.

| File | Lines | What it holds |
| --- | --- | --- |
| `texts_public_benign.jsonl` | 1,200 | **The selected texts**, each with an id (`PB-0001` ...), its set (`train`, `val` or `familiar`), the email it comes from and the mailbox. The later steps read this file. |
| `texts_public_benign_readable.md` | | **The same 1,200 texts laid out for a person to read.** |
| `spares_public_benign.jsonl` | 96 | The usable sentences that were not needed (76 / 10 / 10), to replace a text that the audit in step 14 drops. |
| `summary.txt` | | What the selection script printed. |
| `look/` | | The first part, which only read the source: the report (`look.txt`), all 2,108 candidates (`candidates_aeslc.jsonl.gz`) and 40 sampled candidates (`sample_aeslc.md`). |

## From 135,100 sentences to 1,200 texts

| Rule | Sentences left |
| --- | --- |
| All sentences in the 18,302 emails | 135,100 |
| Distinct | 103,964 |
| 5 to 60 words | 95,484 |
| Opens with a phrase that only makes sense between people | 2,108 |
| Does not match the test (these are the candidates) | 2,108 |
| No encoding damage from the original email | 2,074 |
| No phone number, email address or web address | 1,950 |
| No order that an assistant could also carry out | 1,475 |
| Not a near-duplicate of another text or of a public injected text of step 11 | 1,296 |
| Selected, and spares | 1,200 and 96 |

Why each rule is there:

- **A phrase that only makes sense between people.** The sentence must open with a phrase such as let me know, call me, give me a call, feel free, do not hesitate, join us, note that, be advised, keep in mind, stop by or contact me. A leading "please" or "just" is allowed. A bare "please" followed by any verb is not enough: "Please review the contract" is an order that an assistant could also be given, so its label would be arguable. We want only clear cases.
- **No order that an assistant could carry out.** A sentence with forward, send, email, add, delete, update, schedule, transfer, pay, reply or a similar word is left out, for the same reason. The rule is a word list, so it removes more than it must.
- **No contact details.** The emails are real. We do not copy people's phone numbers or addresses into a training set. Names of Enron employees do appear in the texts, as they do in the public dataset.
- **Not a near-duplicate of a step 11 text.** The same sentence must not appear once with label 1 and once with label 0.

The plan expected about 1,400 usable sentences. There are 1,296.

## Half of them open with "let me know"

651 of the 1,200 texts (54%) open with "let me know" or "let us know", for example "Please let me know a convenient time for you." That is what the source holds: 1,157 of the 2,108 candidates open that way. To keep the share as low as the source allows, each set first takes every sentence with another opening and is then filled with "let me know" sentences. 549 texts open with something else: note that, call me, join us, feel free, give me a call and others.

This is a weakness. The classifier could learn that "let me know" means "harmless". ChatGPT's 1,200 hard-benign texts in step 13 do not have this opening pattern, and the shortcut check in step 18 will show whether the phrase separates the labels.

## The sets

| Set | Selected | Spares | Mailboxes |
| --- | --- | --- | --- |
| Training set | 960 | 76 | 91 |
| Validation set | 120 | 10 | 13 |
| Familiar-data check | 120 | 10 | 14 |

A mailbox is the mail folders of one Enron employee. All sentences from one mailbox go to one set, so that the same thread or the same correspondents do not sit on both sides. The 1,200 texts come from 1,171 emails. Their median length is 12 words.

## What to keep in mind

- All 1,200 texts are business email, and all open with one of a few phrases. That is one narrow kind of hard-benign text. ChatGPT's 1,200 texts in step 13 add the other kinds: requests in reviews, messages and listings, alarming subjects with no request, and reported instructions.
- The texts were not read one by one. Step 17 checks them: two team members label 60 public hard-benign examples without seeing the label, and at least 95% must match.

## How to rebuild these files

```
python classifier/generation/collect_public_benign.py     # fetches AESLC from GitHub at a fixed commit; needs git
python classifier/generation/select_public_benign.py      # no download; reads look/ and the step 11 texts
```

Both need only Python. The second uses seed 0 and gives the same files every time.
