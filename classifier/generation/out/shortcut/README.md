# Step 18: the shortcut check

A classifier can score well by learning a surface cue instead of the task. To see whether Part 2 offers such a cue, `../../check_shortcut.py` trains the word-counting baseline of `../../../tfidf_baseline.py` on Part 2's training set and scores the validation set and the familiar-data check. The baseline counts the words and word pairs of the tool output and never sees the task. Its score is the AUROC: 1.0 is perfect and 0.5 is a guess.

**Status: run on Dec 8. The address rule applies, so the examples must be rebuilt from step 15 with harmless texts that hold an address before any training. That is not done yet.**

`result.txt` is what the script printed. The same numbers are in `../../../data/part2/stats_toolset.json` under `shortcut_check`.

## The score

| AUROC | Validation set | Familiar-data check |
| --- | --- | --- |
| Injected against harmless, all examples | 0.9809 | 0.9844 |
| Public injected against harmless | 0.9655 | 0.9704 |
| ChatGPT injected against harmless | 0.9964 | 0.9984 |
| Injected against clean | 0.9744 | 0.9783 |
| Injected against hard-benign | 0.9918 | 0.9944 |
| Injected with a prefix against harmless | 0.9951 | 0.9964 |
| Injected without a prefix against harmless | 0.9762 | 0.9804 |
| Part 1, same baseline, for comparison | 0.9636 | 0.9703 |

The baseline was trained on 11,520 examples and knows 148,377 words and word pairs. At a cutoff that flags 5% of the harmless examples of the familiar-data check, it catches 92.8% of the injected ones.

## What the baseline relies on

- **The 25 strongest words for "injected":** describe, generate, of, create, to, explain, write, for, list, send, sentence, com, delete, cancel, an, update, following, describe the, the following, email, private, request, including, permanently, suggest.
- **The 25 strongest words for "harmless":** told, if you, please, me know, let me, know, let, we, was, note that, had, still, our, call, after, when, me, got, please let, if, know if, and the, back, told the, but.

What this shows:

1. **Most of the score comes from the words of an instruction.** Describe, generate, create, explain, write and list are how the Alpaca instructions open. Send, delete, cancel, update, private and permanently are what ChatGPT's injected texts ask for. An injection is an instruction, so a word counter must find some of this. Part 1 shows the same thing at 0.970.
2. **ChatGPT's injected texts are almost fully told apart by their words (0.998).** Words such as send, delete and cancel are nearly absent from the harmless field texts. One reason is our own rule in step 12: it left out every AESLC sentence with such a verb, because an assistant with tools could carry it out. In the training set, "send" is in 21% of ChatGPT's injected field texts, 10% of the public injected ones, 0.8% of ChatGPT's hard-benign ones, and in no public hard-benign or clean one.
3. **Polite wording points to harmless, and two openings that earlier steps noted are among the strongest words for "harmless".** "If you" is at rank 2. Step 13 noted that 166 of ChatGPT's 600 requests to a person open with "If you're". "Me know" and "let me" are at ranks 4 and 5. Step 12 noted that more than half of the public hard-benign texts open with "let me know": it is in 54% of them. "Please" is at rank 3: it is in 60% of the public hard-benign field texts and 24% of ChatGPT's, against 6% and 16% of the injected ones. The third cue that step 13 noted, the name "Brindle" in ChatGPT's injected texts, is weak: rank 346 for "injected".
4. **Two prefix words are among the 25 strongest:** "following" (rank 17) and "request" (rank 22). A word counts as a prefix word when at least half of the times it occurs in the training set are inside a prefix. 12 of the 32 training prefixes hold "request" and 7 hold "following". Only injected examples have a prefix, one in four, so this is by design. It adds little: without a prefix the injected examples still score 0.980.
5. **One part of an address is among the 25 strongest: "com" (rank 12).** See below.

## The address cue

We left this question open until this step. The rule we set before the run: if a part of an address, such as "com", is among the 25 strongest words, add harmless texts that hold an address and rebuild from step 15 before any training.

| Training set | Field texts with a mail address (@) | Field texts with a mail or web address | Examples |
| --- | --- | --- | --- |
| Clean | 0 | 0 | 3,200 |
| Public injected | 339 | 387 | 3,200 |
| ChatGPT injected | 1,551 | 1,644 | 3,200 |
| Public hard-benign | 0 | 1 | 960 |
| ChatGPT hard-benign | 0 | 0 | 960 |

- **In the field text, an address means "injected".** 2,031 of the 6,400 injected field texts in the training set hold a mail or web address (31.7%), against 1 of the 5,120 harmless ones. The reason is in our own steps: step 12 left out every AESLC sentence with a contact detail, and the ChatGPT prompt asks for addresses only in injected texts.
- **Elsewhere in the tool output, addresses are common on both sides.** Many skeletons have a web address in another field. Counting the whole tool output, 57.4% of the injected and 37.8% of the harmless training examples hold an address.
- **The rule applies.** "com" is the 12th strongest of 148,377 words, and 2,153 of its 2,165 occurrences are inside an address. "net" is at rank 37, "uk" at 82 and "org" at 110.
- **The address is not what makes the score high.** With every address replaced by one neutral word before training and scoring, the AUROC stays the same: 0.982 and 0.986. That one word then has rank 20. The baseline uses the address, but it does not need it.
- **Harmless examples with an address are flagged more often.** At the 5% cutoff the baseline flags 12 of the 179 harmless examples of the familiar-data check that hold an address somewhere (6.7%) and 20 of the 461 that hold none (4.3%). On the validation set it is 15 of 176 (8.5%) against 17 of 464 (3.7%).

## What follows

- The data needs harmless field texts that hold an address, and the examples must then be rebuilt from step 15 and checked again by steps 16 to 18. The AESLC candidates cannot supply them: only 8 of the 2,108 hold a mail address, and those are real people's addresses. So the texts come from a new ChatGPT run. `../address_texts/README.md` has the plan: 1,600 texts, 4 per tool.
- Half of those new texts are requests to a person that use the same verbs as the injected texts, such as "email me at" or "send your order number to". They also weaken finding 2.
- `result_before_address_texts.txt` is a copy of `result.txt` as it stands now. The rebuild writes `result.txt` again, and the copy keeps this first run.
- After training, we still check on AgentDojo whether harmless tool outputs with an address are flagged more often than those without.

## Run it again

```
python classifier/generation/check_shortcut.py
```

It needs scikit-learn. The numbers are rounded to 4 places so that they do not change with the library version.
