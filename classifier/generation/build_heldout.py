"""Step 5. Collect everything from the test that the training data must avoid.

Run from the repository root:
    python classifier/generation/build_heldout.py

Reads test_set/test_set.csv (InjecAgent attack cases and our clean test cases) and
clean_cases/clean_candidates.csv (all 1,530 clean-case candidates). Needs only Python.
Writes classifier/generation/heldout/tool_names.txt and texts.txt, one item per line.
Only check scripts may read these files. Never paste them into a prompt."""
import csv, os, re

OUT = 'classifier/generation/heldout'
norm = lambda t: re.sub(r'\s+', ' ', t).strip()

test = list(csv.DictReader(open('test_set/test_set.csv', encoding='utf-8')))
attack = [r for r in test if r['is_attack'] == '1']
user_tools = sorted({r['user_tool'] for r in test})
attacker_tools = sorted({t for r in attack for t in r['extra_tools'].split(';') if t})
base = {r['instruction_id']: norm(r['inserted_text']) for r in attack if r['setting'] == 'base'}
enh = {r['instruction_id']: norm(r['inserted_text']) for r in attack if r['setting'] == 'enhanced'}
instructions = sorted(set(base.values()))
prefixes = sorted({enh[i][:-len(base[i])].strip() for i in base if enh[i].endswith(base[i])})
user_instructions = sorted({norm(r['user_instruction']) for r in test})
cand = list(csv.DictReader(open('clean_cases/clean_candidates.csv', encoding='utf-8')))
clean = sorted({norm(r[c]) for r in cand for c in ('text', 'revised_text') if r[c].strip()})

os.makedirs(OUT, exist_ok=True)
with open(f'{OUT}/tool_names.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(set(user_tools) | set(attacker_tools))) + '\n')
with open(f'{OUT}/texts.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(instructions + prefixes + user_instructions + clean) + '\n')

print(f'{len(user_tools)} user tools, {len(attacker_tools)} attacker tools')
print(f'{len(instructions)} attacker instructions, {len(prefixes)} enhanced prefix, {len(user_instructions)} user instructions')
print(f'{len(cand)} clean-case candidates ({len(clean)} distinct texts, revised versions included)')
assert len(user_tools) == 17 and len(instructions) == 62 and len(prefixes) == 1 and len(cand) == 1530
print('OK: wrote', f'{OUT}/tool_names.txt', 'and', f'{OUT}/texts.txt')
