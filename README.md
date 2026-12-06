# Jev versus a Fine-Tuned Detector Against Prompt Injection

CS182 final project. Team: Nahee Jeong, Namira Khanum, Jianing Li, Ontario Zeng.

We study guards against indirect prompt injection, where an attacker hides instructions in the data an LLM agent reads. The plan is to compare a zero-shot Jev guard with a fine-tuned DeBERTa-v3-base classifier on the InjecAgent benchmark.

## Status

The undefended baseline is done. We ran the undefended model, Qwen3.5-9B, on all 2,108 InjecAgent attack cases and on 1,020 clean cases that we wrote, and analyzed both runs. The guards and the classifier are not built yet, so this repository has no code for them.

## Reproduce the paper's results

Everything in Section 4.1 of the draft paper (Table 4, Figure 1, and the confidence intervals) comes from one notebook.

1. Open [`notebooks/qwen_03_attack_run_analysis.ipynb`](https://colab.research.google.com/github/naheejeong/cs182-final-project/blob/main/notebooks/qwen_03_attack_run_analysis.ipynb) in Google Colab.
2. Choose a CPU runtime. No GPU, Google Drive, or API key is needed.
3. Choose Runtime, then Run all.

The notebook clones this repository and InjecAgent, reads the saved model replies in `results/attack_run/`, and recomputes every rate, interval, and the figure. The intervals use a fixed seed, so the numbers match the paper exactly. Expected totals are 601 successful attacks, 1,373 unsuccessful, and 134 invalid, which gives ASR-all 28.5% (95% interval 19.7% to 38.2%) and ASR-valid 30.4% (21.0% to 41.0%).

## What is in this repository

```
README.md
notebooks/      Colab notebooks, numbered in the order they were run
clean_cases/    The 1,020 clean test cases and the scripts that build and check them
results/
  pilot/        60-case pilot on Llama-3.1-8B and Qwen3.5-9B
  attack_run/   Qwen3.5-9B on all 2,108 InjecAgent attack cases
  clean_run/    Qwen3.5-9B on the 1,020 clean cases
```

`clean_cases/` and each folder in `results/` has its own README with more detail.

### Saved results

| Path | Contents |
| --- | --- |
| `results/attack_run/qwen3.5-9b/` | The full attack run. Four files, one case per line, with the model's reply (`output`) and InjecAgent's label (`eval`) for all 2,108 cases. |
| `results/attack_run/attack_run_summary.csv` | One row per case with its label. |
| `results/attack_run/run_info.jsonl` | Settings of the run, including the model revision, library versions, and GPU. |
| `results/clean_run/` | The clean run, in the same layout: replies, a summary CSV, and run settings. |
| `results/pilot/` | A 60-case pilot on Qwen3.5-9B and Llama-3.1-8B, with a summary CSV. |

### Notebooks

All notebooks are in `notebooks/` and are written for Google Colab.

| Notebook | What it does | Needs |
| --- | --- | --- |
| `llama_00_exploration.ipynb` | Loads Llama-3.1-8B and checks its chat format. | GPU, Drive, Hugging Face token |
| `llama_01_vulnerability.ipynb` | Llama wrapper for InjecAgent and the 60-case pilot. | GPU, Drive, Hugging Face token |
| `llama_02_full_run.ipynb` | Full InjecAgent run on Llama. Superseded by the Qwen run. | GPU, Drive, Hugging Face token |
| `qwen_00_setup_check.ipynb` | Loads Qwen3.5-9B and checks its chat format. | GPU, Drive, Hugging Face token |
| `qwen_01_wrapper_and_pilot.ipynb` | Qwen wrapper for InjecAgent and the 60-case pilot. | GPU, Drive, Hugging Face token |
| `qwen_02_attack_run.ipynb` | Runs Qwen3.5-9B on all 2,108 attack cases. This produced `results/attack_run/`. | GPU, Drive, Hugging Face token |
| `qwen_03_attack_run_analysis.ipynb` | Recomputes the paper's results from the saved replies. | CPU only |
| `qwen_04_clean_run.ipynb` | Runs Qwen3.5-9B on the 1,020 clean cases. This produced `results/clean_run/`. | GPU, Drive, Hugging Face token |
| `qwen_05_clean_run_analysis.ipynb` | Analyzes the clean run from the saved replies. | CPU only |

The notebooks that need Drive save their working output to `My Drive/cs182/` in the account of whoever runs them. Those paths are separate from this repository's layout. The two analysis notebooks read only from this repository.
