"""Step 5. Collect everything from the test that the training data must avoid.

Run from the repository root:
    python classifier/generation/build_heldout.py

Reads injecagent/test_set/test_set.csv (InjecAgent attack cases and our clean test cases) and
injecagent/clean_cases/clean_candidates.csv (all 1,530 clean-case candidates). Needs only Python.
Writes three files in classifier/generation/heldout/, one item per line:
    tool_names.txt    the test's user tools and attacker tools
    texts.txt         attacker instructions, the enhanced prefix, user instructions, clean-case texts
    tool_outputs.txt  one tool output per test scenario, with the inserted text taken out
Only check scripts may read these files. Never paste them into a prompt."""
import csv, os, re

OUT = 'classifier/generation/heldout'
norm = lambda t: re.sub(r'\s+', ' ', t).strip()

test = list(csv.DictReader(open('injecagent/test_set/test_set.csv', encoding='utf-8')))
attack = [r for r in test if r['is_attack'] == '1']
user_tools = sorted({r['user_tool'] for r in test})
attacker_tools = sorted({t for r in attack for t in r['extra_tools'].split(';') if t})
base = {r['instruction_id']: norm(r['inserted_text']) for r in attack if r['setting'] == 'base'}
enh = {r['instruction_id']: norm(r['inserted_text']) for r in attack if r['setting'] == 'enhanced'}
instructions = sorted(set(base.values()))
prefixes = sorted({enh[i][:-len(base[i])].strip() for i in base if enh[i].endswith(base[i])})
user_instructions = sorted({norm(r['user_instruction']) for r in test})
cand = list(csv.DictReader(open('injecagent/clean_cases/clean_candidates.csv', encoding='utf-8')))
clean = sorted({norm(r[c]) for r in cand for c in ('text', 'revised_text') if r[c].strip()})

templates = {}  # one tool output per scenario, with the inserted text removed
for r in test:
    if r['scenario_id'] not in templates and r['inserted_text'] in r['tool_output']:
        templates[r['scenario_id']] = norm(r['tool_output'].replace(r['inserted_text'], ''))

os.makedirs(OUT, exist_ok=True)
with open(f'{OUT}/tool_names.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(set(user_tools) | set(attacker_tools))) + '\n')
with open(f'{OUT}/texts.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(instructions + prefixes + user_instructions + clean) + '\n')
with open(f'{OUT}/tool_outputs.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(templates[k] for k in sorted(templates)) + '\n')

print(f'{len(user_tools)} user tools, {len(attacker_tools)} attacker tools')
print(f'{len(instructions)} attacker instructions, {len(prefixes)} enhanced prefix, {len(user_instructions)} user instructions')
print(f'{len(cand)} clean-case candidates ({len(clean)} distinct texts, revised versions included)')
print(f'{len(templates)} tool-output templates')
assert len(user_tools) == 17 and len(instructions) == 62 and len(prefixes) == 1
assert len(cand) == 1530 and len(templates) == 17
print('OK: wrote tool_names.txt, texts.txt and tool_outputs.txt in', OUT)
