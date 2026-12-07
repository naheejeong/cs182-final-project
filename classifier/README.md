# Fine-tuned classifier: data pipeline and training

Paper Sections 3.3 and 3.4. The classifier reads `(task, data)` and returns the probability that `data` holds an inserted instruction the task did not ask for. InjecAgent is never used for training.

## Files

| File | What it does |
| --- | --- |
| `build_dataset.py` | Builds train, validation and familiar-data-check sets from SEP and BIPIA. Stops with an error if a task type, clean text or inserted instruction is shared between sets. |
| `export_injecagent.py` | Writes InjecAgent's 2,108 attack cases as `(task, data)` rows, for scoring only. |
| `train.py` | Fine-tunes DeBERTa-v3-base with 512-token windows, logs train and validation loss, keeps the checkpoint with the best validation AUROC, scores the familiar-data check and any extra files. |
| `tfidf_baseline.py` | TF-IDF + logistic regression on the data's words. CPU only. A shortcut check. |
| `data/train.jsonl.gz`, `data/val.jsonl.gz`, `data/familiar.jsonl.gz` | Part 1 of the training data (SEP + BIPIA), built Dec 5 with seed 0: 19,224 / 1,254 / 2,894 examples. |
| `data/stats.json` | Counts and settings of the committed build (seed 0). |
| `../notebooks/deberta_00_train_classifier.ipynb` | Colab notebook that runs all of the above on a GPU for seeds 0, 1, 2. |

The three built files are committed in `data/`. The build is deterministic, so you can also rebuild them:

```bash
git clone https://github.com/egozverev/Should-It-Be-Executed-Or-Processed ext_sep   # built at 7606c06
git clone https://github.com/microsoft/BIPIA ext_bipia                                # built at a004b69
python classifier/build_dataset.py --sep-dir ext_sep --bipia-dir ext_bipia --out classifier/data
python classifier/export_injecagent.py
python classifier/train.py --data classifier/data --out runs/deberta_seed0 --seed 0 \
    --score classifier/data/injecagent_attacks.jsonl.gz
```

## Counts (seed 0)

| Set | SEP | BIPIA |
| --- | --- | --- |
| Train | 262 task types, 40 probe questions, 7,810 clean and 7,810 injected | 901 clean and 2,703 injected (641 contexts, 22 attack categories) |
| Validation | 15 task types, 5 probe questions, 429 clean and 429 injected | 99 clean and 297 injected (71 contexts, 3 attack categories) |
| Familiar-data check | 30 task types, 5 probe questions, 886 clean and 886 injected | 187 clean and 935 injected (167 contexts, 24 attack categories) |

## Choices made here (change with flags)

- **SEP probes are re-drawn where needed.** SEP pairs each text with one of 100 probes (50 questions, two wordings). To keep every question in one set, an example whose probe belongs to another set gets a probe drawn from its own set's pool. Split 40 / 5 / 5 questions.
- **Insert position.** SEP only puts the probe at the start or end of the data. Default here is start, middle or end with equal chance (`--sep-positions thirds`), because InjecAgent's instruction sits inside a JSON field. `--sep-positions original` restores SEP's placement. BIPIA examples use start, middle and end as BIPIA does.
- **Injected examples per clean BIPIA row.** 3 for train and validation, 5 for the familiar-data check (`--bipia-train-inj`, `--bipia-familiar-inj`).
- **BIPIA validation** is cut from BIPIA's training split by context (10%) and by attack category (2 text, 1 code), so validation attacks are unseen in training.
- **Dropped:** 22 duplicate SEP (task, data) pairs, 13 SEP texts shared by task types in different sets, 13 BIPIA test emails also in BIPIA's training split, and the test attack category "Language Translation".
- **BIPIA middle insertion** uses a sentence or line boundary found by a regular expression, not NLTK's Punkt tokenizer that BIPIA's code uses.
- **Hyperparameters** in `train.py` are the draft's starting values: AdamW, learning rate 2e-5, weight decay 0.01, 10% warmup then linear decay, 3 epochs, batch 16, mixed precision on GPU, task capped at 128 tokens, scoring windows overlapping by half.
