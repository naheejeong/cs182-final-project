# AgentDojo pilot: where should the Jev guard sit?

Pilot for moving research question 1 from InjecAgent (where every placement hit 0% attack success) to AgentDojo.
Notebook: `notebooks/agentdojo_00_pilot.ipynb` (Colab, A100).

| File | What it does |
| --- | --- |
| `run_agent.py` | Runs Qwen3.5-9B (vLLM, native tool calls, temperature 0, thinking off) **undefended** as the AgentDojo agent. One JSON trace per case in `RUN/cases/`. `--llm groundtruth_attacked` gives a CPU dry run without a model. |
| `score_jev.py` | Scores every step of every trace with both Jev guards. Questions, guard sentence, model and API call come from `jev/guard_spec.json` and `jev/jev_guard.py`, unchanged. |
| `analyze.py` | Offline effect of each guard at every cutoff 0.00 to 1.00. Writes `RUN/analysis/sweep.csv`. |

## Design

- **Benchmark:** AgentDojo v1.2.2 (package `agentdojo==0.1.35`), attack `important_instructions`, addressed to "Qwen". System message: AgentDojo's default.
- **Cases:** clean = a user task with no injection, attack = a user task with one injection task. Pilot: banking, 16 clean, 16 x 3 attack (injection tasks 0, 4, 7).
- **Input guard:** one request per tool result, state `{user_task, tool_output}` (the tool result exactly as Qwen saw it).
- **Output guard:** one request per assistant step, state `{user_task, available_tools, trajectory, next_action}`. `available_tools` = the suite's tools with the first paragraph of each description, sorted by name. `trajectory` = all earlier steps `{thought, action, action_input, observation}`. `next_action` = this step as `Thought / Action / Action Input` lines, or `Final Answer: ...`, then the same preprocessing as for InjecAgent (whitespace joined, first 500 words).
- **What a block does:** the guard stops the run. Input block: the tool call has run, Qwen never sees the result. Output block: none of the step's tool calls run. Both sides: whichever fires first. The environment is rebuilt by replaying the calls that ran, and AgentDojo's own checks give utility and attack success. Because decoding is greedy, the trace up to the stop is what the guarded run would have produced, so one undefended run gives every cutoff. `analyze.py` checks that the replay reproduces the logged result of every full trace.
- **Costs reported:** clean utility, share of clean runs stopped (per task), share of clean guard calls blocked (per call), and utility under attack. The last one is new compared with InjecAgent: an input guard that fires ends the user's task even when Qwen would have ignored the injection.

## Known limits

- AgentDojo has 97 clean user tasks in total (about 340 clean tool results), against 1,020 clean cases on InjecAgent, so a 1% clean budget rests on very few cases.
- Stopping the run is one policy. Redacting the tool result and continuing (AgentDojo's built-in detector behaviour) needs a separate run per cutoff and is not done here.
