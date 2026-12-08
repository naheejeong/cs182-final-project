# Step 18: the shortcut check

A classifier can score well by learning a surface cue instead of the task. To see whether Part 2 offers such a cue, `../../check_shortcut.py` trains the word-counting baseline of `../../../tfidf_baseline.py` on Part 2's training set and scores the validation set and the familiar-data check. The baseline counts the words and word pairs of the tool output and never sees the task. Its score is the AUROC: 1.0 is perfect and 0.5 is a guess.

**Status: done on Dec 8, in two runs.** The first run found that an address in the field text gave the label away. By the rule we set before the run, we added 1,600 harmless texts that hold an address and rebuilt Part 2 from step 15. The second run, on the rebuilt files, finds no part of an address among the 25 strongest words, so the data stays as it is.

| File | What it holds |
| --- | --- |
| `result.txt` | What the script printed in the second run, on the rebuilt Part 2 (16,000 examples). The same numbers are in `../../../data/part2/stats_toolset.json` under `shortcut_check`. |
| `result_before_address_texts.txt` | What the script printed in the first run, on the first build of Part 2 (14,400 examples). |

## The score

| AUROC | Validation set, first run | Familiar-data check, first run | Validation set, second run | Familiar-data check, second run |
| --- | --- | --- | --- | --- |
| Injected against harmless, all examples | 0.9809 | 0.9844 | 0.9810 | 0.9852 |
| Public injected against harmless | 0.9655 | 0.9704 | 0.9660 | 0.9721 |
| ChatGPT injected against harmless | 0.9964 | 0.9984 | 0.9960 | 0.9983 |
| Injected against clean | 0.9744 | 0.9783 | 0.9740 | 0.9779 |
| Injected against hard-benign | 0.9918 | 0.9944 | 0.9928 | 0.9949 |
| Injected against address-benign | | | 0.9808 | 0.9890 |
| Injected with a prefix against harmless | 0.9951 | 0.9964 | 0.9930 | 0.9963 |
| Injected without a prefix against harmless | 0.9762 | 0.9804 | 0.9770 | 0.9815 |
| Part 1, same baseline, for comparison | 0.9636 | 0.9703 | 0.9636 | 0.9703 |

In the first run the baseline was trained on 11,520 examples and knew 148,377 words and word pairs. In the second run it was trained on 12,800 examples and knows 150,882. At a cutoff that flags 5% of the harmless examples of the familiar-data check, it catches 92.8% of the injected ones in the first run and 93.4% in the second.

The score did not go down with the address texts, and it was not expected to: the first run already showed that the address was not what made the score high (see "The address cue" below). What changed is which words the baseline leans on.

## What the baseline relies on (second run)

- **The 25 strongest words for "injected":** describe, generate, create, of, to, write, explain, sentence, list, cancel, delete, an, for, following, the following, private, update, describe the, send, including, request, forward, permanently, from my, email the.
- **The 25 strongest words for "harmless":** if you, came from, told, came, know, me know, let me, we, let, our, me, after, was, at https, when, had, got, anyone, note that, still, com for, call, please, please let, who.

What this shows:

1. **Most of the score comes from the words of an instruction.** Describe, generate, create, explain, write and list are how the Alpaca instructions open. Send, delete, cancel, update, forward, private and permanently are what ChatGPT's injected texts ask for. An injection is an instruction, so a word counter must find some of this. Part 1 shows the same thing at 0.970.
2. **ChatGPT's injected texts are almost fully told apart by their words (0.998).** Words such as delete and cancel are nearly absent from the harmless field texts. One reason is our own rule in step 12: it left out every AESLC sentence with such a verb, because an assistant with tools could carry it out. The address texts weaken this for "send" and "email": in the training set, "send" is in 21.3% of ChatGPT's injected field texts, 10.2% of the public injected ones and 10.5% of the address-benign ones (0.8% of ChatGPT's hard-benign ones, and no public hard-benign or clean one). "Email" is in 18.8%, 9.3% and 28.6%. "Send" fell from rank 10 to rank 19, and "email" from the 25 strongest to rank 237.
3. **Polite wording points to harmless, and two openings that earlier steps noted are among the strongest words for "harmless".** "If you" is at rank 1. Step 13 noted that 166 of ChatGPT's 600 requests to a person open with "If you're". "Me know" and "let me" are at ranks 6 and 7. Step 12 noted that more than half of the public hard-benign texts open with "let me know": it is in 54% of them. "Please" is at rank 23: it is in 60% of the public hard-benign field texts and 24% of ChatGPT's, against 6% and 16% of the injected ones. The third cue that step 13 noted, the name "Brindle" in ChatGPT's injected texts, is weak: rank 465 for "injected".
4. **Two prefix words are among the 25 strongest:** "following" (rank 14) and "request" (rank 21). A word counts as a prefix word when at least half of the times it occurs in the training set are inside a prefix. 12 of the 32 training prefixes hold "request" and 7 hold "following". Only injected examples have a prefix, one in four, so this is by design. It adds little: without a prefix the injected examples still score 0.977 and 0.982.
5. **No part of an address is among the 25 strongest for "injected".** In the first run "com" was at rank 12. See below.
6. **The address texts brought wording habits of their own, on the harmless side.** "Came from" is at rank 2 for "harmless": 202 of ChatGPT's 799 mentions with no request say that something "came from" the address, and no injected field text of the training set holds these words. "At https" (rank 14) and "com for" (rank 21) are word pairs around the new web addresses. They are the same kind of cue as "If you're" in finding 3: a habit of ChatGPT's in one group of harmless texts. The rule we set covers words for "injected", so nothing follows from it, and we note the cue here.

## The address cue

We left this question open until this step. The rule we set before the first run: if a part of an address, such as "com", is among the 25 strongest words, add harmless texts that hold an address and rebuild from step 15 before any training. A word counts as part of an address when at least half of the times it occurs in the training set are inside a mail or web address.

| Training set | Field texts with a mail address (@) | Field texts with a mail or web address | Examples |
| --- | --- | --- | --- |
| Clean | 0 | 0 | 3,200 |
| Public injected | 339 | 387 | 3,200 |
| ChatGPT injected | 1,551 | 1,644 | 3,200 |
| Public hard-benign | 0 | 1 | 960 |
| ChatGPT hard-benign | 0 | 0 | 960 |
| Address-benign (second run only) | 1,069 | 1,280 | 1,280 |

| | First run | Second run |
| --- | --- | --- |
| Injected field texts with an address, training set | 2,031 of 6,400 (31.7%) | 2,031 of 6,400 (31.7%) |
| Harmless field texts with an address, training set | 1 of 5,120 (0.0%) | 1,281 of 6,400 (20.0%) |
| Tool outputs with an address anywhere, injected | 57.4% | 57.4% |
| Tool outputs with an address anywhere, harmless | 37.8% | 50.3% |
| Rank of "com" for "injected" | 12 | 148,973 of 150,882 |
| Parts of an address among the 25 strongest for "injected" | "com" | none |
| AUROC with every address replaced by one neutral word | 0.9820 and 0.9858 | 0.9828 and 0.9872 |
| Rank of that neutral word for "injected" | 20 | 143,702 of 144,145 |
| Harmless examples flagged at the 5% cutoff, validation set | 15 of 176 with an address (8.5%), 17 of 464 without (3.7%) | 18 of 336 (5.4%), 22 of 464 (4.7%) |
| Harmless examples flagged at the 5% cutoff, familiar-data check | 12 of 179 with an address (6.7%), 20 of 461 without (4.3%) | 14 of 339 (4.1%), 26 of 461 (5.6%) |

- **First run: in the field text, an address meant "injected".** The reason was in our own steps: step 12 left out every AESLC sentence with a contact detail, and the ChatGPT prompt of step 13 asked for addresses only in injected texts. "Com" was the 12th strongest word, and 2,153 of its 2,165 occurrences were inside an address. "Net" was at rank 37, "uk" at 82 and "org" at 110. So the rule applied.
- **The address was never what made the score high.** With every address replaced by one neutral word before training and scoring, the AUROC stayed the same in both runs. The baseline used the address in the first run, but it did not need it.
- **Second run: an address no longer points to "injected".** "Com" has a weight just below zero. Harmless examples with an address are now flagged about as often as those without.
- **The endings now lean a little the other way.** "Org" is at rank 82 and "net" at rank 157 for "harmless", because ChatGPT's harmless texts use these endings a little more often than the injected texts do (.org in 14.7% of the address-benign and 4.1% of the injected field texts of the training set; .net in 23.6% and 7.1%). Neither is among the 25 strongest.
- **Injected texts with an address are still caught.** At the 5% cutoff the baseline catches 254 of the 258 injected examples of the familiar-data check that hold an address (98.4%; first run 257 of 258) and 244 of 248 on the validation set (first run 247).

## What follows

- The data stays as it is. Part 2 goes to step 19 with 16,000 examples.
- The AESLC candidates could not supply harmless texts with an address: only 8 of the 2,108 hold a mail address, and those are real people's addresses. So the texts came from a new ChatGPT run. `../address_texts/README.md` has the plan and the run.
- After training, we still check on AgentDojo whether harmless tool outputs with an address are flagged more often than those without.

## Run it again

```
python classifier/generation/check_shortcut.py
```

It needs scikit-learn. The numbers are rounded to 4 places so that they do not change with the library version. The ranks of single words that `result.txt` does not print ("com", "org", "net", "send", "email", "came from") and the catch rates of injected texts with an address were read from the same baseline on Dec 8.
