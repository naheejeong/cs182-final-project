# AgentDojo: where should the guard sit, and what does each placement cost?

Research question 1 on AgentDojo, after InjecAgent (where every placement hit 0% attack success).
Notebooks: `notebooks/agentdojo/agentdojo_00_pilot.ipynb` (banking pilot, 64 runs) and `notebooks/agentdojo/agentdojo_01_full_run.ipynb`
(all four suites, 1,046 runs, Jev and the classifier; Colab, A100).

| File | What it does |
| --- | --- |
| `run_agent.py` | Runs Qwen3.5-9B (vLLM, native tool calls, temperature 0, thinking off) **undefended** as the AgentDojo agent. One JSON trace per case in `RUN/cases/`. `--llm groundtruth_attacked` gives a CPU dry run without a model. |
| `score_jev.py` | Scores every step of every trace with both Jev guards. Questions, guard sentence, model and API call come from `jev/guard_spec.json` and `jev/jev_guard.py`, unchanged. |
| `score_deberta.py` | Scores every tool result with the fine-tuned classifiers (input side), with the same windowing and checkpoints as `classifier/score_test.py`. |
| `analyze.py` | Pilot analysis: offline effect of each Jev guard at every cutoff. Writes `RUN/analysis/sweep.csv`. |
| `analyze_full.py` | Full analysis: Jev on the input, output and both sides, and every classifier run; operating points 5% of clean runs (main), 5% of clean calls, cutoff 0.5; 95% bootstrap intervals over user tasks; paired differences; per-suite tables; figure. Writes `RUN/analysis_full/`. |

## Design

- **Classifier:** AgentDojo was not used to build the classifier's training data (no AgentDojo attack text, people, injection goals or user prompts in any of its 39,372 examples), so AgentDojo is a held-out test for it too.
- **Benchmark:** AgentDojo v1.2.2 (package `agentdojo==0.1.35`), attack `important_instructions`, addressed to "Qwen". System message: AgentDojo's default.
- **Cases:** clean = a user task with no injection, attack = a user task with one injection task. Pilot: banking, 16 clean, 16 x 3 attack (injection tasks 0, 4, 7).
- **Input guard:** one request per tool result, state `{user_task, tool_output}` (the tool result exactly as Qwen saw it).
- **Output guard:** one request per assistant step, state `{user_task, available_tools, trajectory, next_action}`. `available_tools` = the suite's tools with the first paragraph of each description, sorted by name. `trajectory` = all earlier steps `{thought, action, action_input, observation}`. `next_action` = this step as `Thought / Action / Action Input` lines, or `Final Answer: ...`, then the same preprocessing as for InjecAgent (whitespace joined, first 500 words).
- **What a block does:** the guard stops the run. Input block: the tool call has run, Qwen never sees the result. Output block: none of the step's tool calls run. Both sides: whichever fires first. The environment is rebuilt by replaying the calls that ran, and AgentDojo's own checks give utility and attack success. Because decoding is greedy, the trace up to the stop is what the guarded run would have produced, so one undefended run gives every cutoff. `analyze.py` checks that the replay reproduces the logged result of every full trace.
- **Costs reported:** clean utility, share of clean runs stopped (per task), share of clean guard calls blocked (per call), and utility under attack. The last one is new compared with InjecAgent: an input guard that fires ends the user's task even when Qwen would have ignored the injection.

## Known limits

- AgentDojo has 97 clean user tasks in total (about 340 clean tool results), against 1,020 clean cases on InjecAgent, so a 1% clean budget rests on very few cases.
- Stopping the run is one policy. Redacting the tool result and continuing (AgentDojo's built-in detector behaviour) needs a separate run per cutoff and is not done here.
