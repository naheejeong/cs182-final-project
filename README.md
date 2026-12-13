# Jev versus a Fine-Tuned Classifier Against Indirect Prompt Injection

This is the code and data for our CS182 final project by Nahee Jeong, Namira Khanum, Jianing Li and Ontario Zeng.

An LLM agent that calls tools can be hijacked by instructions hidden in what a tool returns. This attack is called indirect prompt injection. A guard is a second model that screens the agent's input or output and blocks a step that looks like an attack. We ask two questions:

1. Can a small classifier that we fine-tune for the task match Jev, a zero-shot guard that needs no training?
2. Does it matter whether the Jev guard screens the tool output (input side), the agent's next action (output side), or both?

The agent is Qwen3.5-9B. The main benchmark is InjecAgent: 2,108 attack cases, plus 1,020 clean cases that we wrote so that false positives can be measured. A pilot on the AgentDojo benchmark adds multi-step tasks.

## Main findings

- Without a guard, 28.5% of the attacks succeed.
- When each guard may wrongly block 5% of the clean cases, every Jev placement blocks every successful attack, and we measure no difference between the placements.
- Our fine-tuned DeBERTa-v3-base classifier does not beat Jev. At a 1% false-positive rate it lets 33 successful attacks through, against 3 for Jev. Trained without our tool-output data (Part 2), it stops few attacks.
- Every clean case that the input-side Jev guard wrongly blocks is a harmless instruction meant for a human reader.

## What is in this repository

```
injecagent/
  clean_cases/    The 1,020 clean test cases and the scripts that build and check them
  test_set/       All 3,128 test cases in one table (test_set.csv)
jev/              The two Jev guards: the frozen questions and settings, and the scoring code
classifier/       The fine-tuned classifier: training data, how it was built, training and scoring code
agentdojo/        Scripts that run the agent on AgentDojo and score it with Jev and the classifier
notebooks/        Colab notebooks, grouped as injecagent/, jev/, classifier/ and agentdojo/
results/
  injecagent/     Qwen's replies, the Jev scores and the classifier scores on the test set, with the analyses
  agentdojo/      The AgentDojo pilot (pilot/) and a later full run (full/)
paper_figures/    The script that draws the paper's setup diagram
```

Most folders have their own README with details.

## Reproducing the paper's results

The notebooks and scripts below read only saved files in this repository. They run on a CPU, with no GPU, Google Drive or API key, and print the numbers in the paper. To run a notebook, open it in Google Colab and choose Runtime, then Run all. Run the scripts from the repository root.

| Paper | Notebook or script |
| --- | --- |
| Section 4.1: the undefended model | `notebooks/injecagent/qwen_03_attack_run_analysis.ipynb` (attacks) and `qwen_05_clean_run_analysis.ipynb` (clean cases) |
| Section 4.2, Table 2 and Figure 2: the Jev placements | `notebooks/jev/jev_02_guard_analysis.ipynb` |
| Section 4.3 and Figure 3: the classifier and the ablation | `notebooks/classifier/deberta_01_score_test_set.ipynb`, sections 3 and after |
| Section 4.4: the AgentDojo pilot | `python agentdojo/analyze.py --run results/agentdojo/pilot`, after `pip install agentdojo==0.1.35` |
| Figure 1: the setup diagram | `python paper_figures/make_figures.py` |

The confidence intervals use a fixed random seed, so the numbers match the paper exactly.

## Rerunning the experiments

Producing the saved results again needs more than a CPU. Running Qwen needs a GPU and a Hugging Face token. Scoring with Jev needs a TypeSafe API key, and Jev is a paid hosted model. Training the classifier needs a GPU. Generating training data with ChatGPT needs an OpenAI API key. These notebooks keep their working files in the runner's Google Drive.

| Step | Notebooks |
| --- | --- |
| Run Qwen on InjecAgent | `qwen_00_setup_check.ipynb` to `qwen_04_clean_run.ipynb` in `notebooks/injecagent/` |
| Check our Jev calls against Guo et al. (2026), then score the test set | `jev_00_reproduce_just_ask_jev.ipynb` and `jev_01_score_test_set.ipynb` in `notebooks/jev/` |
| Build Part 2 of the classifier's training data | `chatgpt_00_tools_trial.ipynb` to `chatgpt_06_address_texts.ipynb` and `public_00_injected_texts.ipynb` in `notebooks/classifier/` |
| Train the classifier and score the test set once | `deberta_00_train_classifier.ipynb` and `deberta_01_score_test_set.ipynb` in `notebooks/classifier/` |
| Run and score AgentDojo | `agentdojo_00_pilot.ipynb` (the pilot in the paper) and `agentdojo_01_full_run.ipynb` (all four suites, not in the paper) in `notebooks/agentdojo/` |

The InjecAgent attack cases come from [InjecAgent](https://github.com/uiuc-kang-lab/InjecAgent), which the notebooks download. The classifier's training data is in `classifier/data/`. The data of Guo et al. (2026) requires an access request.
