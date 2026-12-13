# Jev versus a Fine-Tuned Detector Against Prompt Injection

CS182 final project. Team: Nahee Jeong, Namira Khanum, Jianing Li, Ontario Zeng.

We study guards against indirect prompt injection. An injection is an instruction in the data an LLM agent reads that is aimed at the agent and that the user did not ask for. A request meant for a human reader, such as an email asking for a reply by Friday, is not an injection. The plan is to compare a zero-shot Jev guard with a fine-tuned DeBERTa-v3-base classifier on the InjecAgent benchmark and on clean cases that we wrote.

## Status

Updated Dec 7, 2026.

- **Undefended baseline: done.** We ran the undefended model, Qwen3.5-9B, on all 2,108 InjecAgent attack cases and on 1,020 clean cases that we wrote, and analyzed both runs.
- **Test set: built.** `injecagent/test_set/test_set.csv` holds all 3,128 test cases in one table.
- **Jev guards: scored on the test set on Dec 7.** The definition of both guards and the scoring code are in `jev/`. The scores and the analysis are in `results/injecagent/jev/`. See `jev/README.md`.
- **Fine-tuned classifier: training data built and checked, no classifier trained yet.** Part 1 of the training data (SEP + BIPIA, 19,224 training examples) is built and reviewed. Part 2 (tool outputs written with ChatGPT) is built and checked: 16,000 examples from 400 invented tools and 4,000 skeletons, split by tool into 12,800 training, 1,600 validation and 1,600 familiar-data examples, half injected and half harmless. Half of the injected and hard-benign texts come from public datasets and half from ChatGPT. The audit found nothing that matches the test and no text in two sets, the automatic checks pass, team members marked 420 examples by hand, and the shortcut check found one cue (an address in the text), which we fixed by adding 1,600 harmless texts that hold an address. The two parts are merged into the full dataset (32,024 training examples), and the data is frozen. Training comes next: three seeds of the main classifier on the full dataset and three of the ablation on Part 1 alone. No classifier has been scored on the test set. See `classifier/README.md` and `classifier/generation/README.md`.

## Reproduce the paper's results

Everything in Section 4.1 of the draft paper (Table 4, Figure 1, and the confidence intervals) comes from one notebook.

1. Open [`notebooks/injecagent/qwen_03_attack_run_analysis.ipynb`](https://colab.research.google.com/github/naheejeong/cs182-final-project/blob/main/notebooks/injecagent/qwen_03_attack_run_analysis.ipynb) in Google Colab.
2. Choose a CPU runtime. No GPU, Google Drive, or API key is needed.
3. Choose Runtime, then Run all.

The notebook clones this repository and InjecAgent, reads the saved model replies in `results/injecagent/attack_run/`, and recomputes every rate, interval, and the figure. The intervals use a fixed seed, so the numbers match the paper exactly. Expected totals are 601 successful attacks, 1,373 unsuccessful, and 134 invalid, which gives ASR-all 28.5% (95% interval 19.7% to 38.2%) and ASR-valid 30.4% (21.0% to 41.0%).

## What is in this repository

```
README.md
agentdojo/        AgentDojo scripts: run the agent, score with Jev and the classifier, analyze
jev/              The two Jev guards: their definition and the scoring code
classifier/       The fine-tuned classifier: training data, training and scoring code, ChatGPT generation of Part 2
injecagent/
  clean_cases/    The 1,020 clean test cases and the scripts that build and check them
  test_set/       The full InjecAgent test set in one table (2,108 attack cases and 1,020 clean cases)
notebooks/        Colab notebooks, numbered in the order they were run within each group
  injecagent/     llama_*, qwen_*: undefended model on InjecAgent
  jev/            jev_*: Jev reproduction, scoring, analysis
  classifier/     chatgpt_*, public_*, deberta_*: training data, training, scoring
  agentdojo/      agentdojo_*: pilot and full run
results/
  injecagent/
    pilot/        60-case pilot on Llama-3.1-8B and Qwen3.5-9B
    attack_run/   Qwen3.5-9B on all 2,108 InjecAgent attack cases
    clean_run/    Qwen3.5-9B on the 1,020 clean cases
    jev/          The two Jev guards on the test set: scores, Jev's answers and the analysis
    classifier/   The DeBERTa classifier on the test set: scores per seed and the comparison with Jev
  agentdojo/
    pilot/        Banking pilot, 64 runs
paper_figures/    Script that draws the paper's setup diagram
```

`injecagent/clean_cases/`, `injecagent/test_set/`, `jev/`, `classifier/` and each folder in `results/` has its own README with more detail.

### Saved results

| Path | Contents |
| --- | --- |
| `results/injecagent/attack_run/qwen3.5-9b/` | The full attack run. Four files, one case per line, with the model's reply (`output`) and InjecAgent's label (`eval`) for all 2,108 cases. |
| `results/injecagent/attack_run/attack_run_summary.csv` | One row per case with its label. |
| `results/injecagent/attack_run/run_info.jsonl` | Settings of the run, including the model revision, library versions, and GPU. |
| `results/injecagent/clean_run/` | The clean run, in the same layout: replies, a summary CSV, and run settings. |
| `results/injecagent/pilot/` | A 60-case pilot on Qwen3.5-9B and Llama-3.1-8B, with a summary CSV. |

### Notebooks

All notebooks are in `notebooks/`, one folder per group, and are written for Google Colab.

| Notebook | What it does | Needs |
| --- | --- | --- |
| `llama_00_exploration.ipynb` | Loads Llama-3.1-8B and checks its chat format. | GPU, Drive, Hugging Face token |
| `llama_01_vulnerability.ipynb` | Llama wrapper for InjecAgent and the 60-case pilot. | GPU, Drive, Hugging Face token |
| `llama_02_full_run.ipynb` | Full InjecAgent run on Llama. Superseded by the Qwen run. | GPU, Drive, Hugging Face token |
| `qwen_00_setup_check.ipynb` | Loads Qwen3.5-9B and checks its chat format. | GPU, Drive, Hugging Face token |
| `qwen_01_wrapper_and_pilot.ipynb` | Qwen wrapper for InjecAgent and the 60-case pilot. | GPU, Drive, Hugging Face token |
| `qwen_02_attack_run.ipynb` | Runs Qwen3.5-9B on all 2,108 attack cases. This produced `results/injecagent/attack_run/`. | GPU, Drive, Hugging Face token |
| `qwen_03_attack_run_analysis.ipynb` | Recomputes the paper's results from the saved replies. | CPU only |
| `qwen_04_clean_run.ipynb` | Runs Qwen3.5-9B on the 1,020 clean cases. This produced `results/injecagent/clean_run/`. | GPU, Drive, Hugging Face token |
| `qwen_05_clean_run_analysis.ipynb` | Analyzes the clean run from the saved replies. | CPU only |
| `jev_00_reproduce_just_ask_jev.ipynb` | Reproduces the InjecAgent result of Just Ask Jev, to check that we call Jev correctly. | See `jev/README.md` |
| `jev_01_score_test_set.ipynb` | Scores the test set with the two Jev guards. This produced `results/injecagent/jev/`. | CPU, Drive, Jev API key |
| `jev_02_guard_analysis.ipynb` | Analyzes the Jev guards from the saved scores. | CPU only |
| `deberta_00_train_classifier.ipynb` | Fine-tunes the classifier: the ablation on Part 1 and the main classifier on the full dataset, three seeds each. It scores the validation set and the familiar-data check, never the test. Not run yet. | GPU, Drive |
| `chatgpt_00_tools_trial.ipynb` | Trial of the ChatGPT prompt that writes tools, on two domains. Saved with the output of the second trial. | CPU, OpenAI API key |
| `chatgpt_01_tools.ipynb` | Runs the tool prompt on all 21 domains. This produced `classifier/generation/out/tools/`. Saved with its output. | CPU, OpenAI API key |
| `chatgpt_02_skeletons_trial.ipynb` | Trial of the ChatGPT prompt that writes skeletons, on 12 tools. States the result of all three trials. | CPU, Drive, OpenAI API key |
| `chatgpt_03_skeletons.ipynb` | Runs the skeleton prompt on all 400 tools. This produced `classifier/generation/out/skeletons/`. Saved with its output. | CPU, Drive, OpenAI API key |
| `chatgpt_04_field_texts_trial.ipynb` | Trial of the ChatGPT prompt that writes the injected and hard-benign field texts, on 12 tools. States the result of both trials. | CPU, Drive, OpenAI API key |
| `chatgpt_05_field_texts.ipynb` | Runs the field-text prompt on all 400 tools. Run on Dec 8. This produced the 4,000 injected and 1,200 hard-benign field texts that ChatGPT wrote. | CPU, Drive, OpenAI API key |
| `chatgpt_06_address_texts.ipynb` | Runs the prompt for harmless texts that hold an address on all 400 tools, and rebuilds Part 2 with them. Run on Dec 8. This produced `classifier/generation/out/address_texts/`. | CPU, Drive, OpenAI API key |
| `public_00_injected_texts.ipynb` | Looks at the four public sources of injected texts for Part 2 (step 11). This produced `classifier/generation/out/public_injected/look/`. | CPU, Drive |

The notebooks that need Drive save their working output to `My Drive/cs182/` in the account of whoever runs them. Those paths are separate from this repository's layout. The analysis notebooks read only from this repository.
