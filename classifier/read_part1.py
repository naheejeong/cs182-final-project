"""Read Part 1 examples by eye. Run from the repository root:
    python classifier/read_part1.py show train 5    # 5 random clean/injected pairs from each of 4 groups
    python classifier/read_part1.py blind 100       # write blind_review.csv (no labels) and blind_key.csv
    python classifier/read_part1.py score           # compare your marks in blind_review.csv with the key"""
import gzip, json, csv, random, sys, textwrap

def load(s):
    return [json.loads(l) for l in gzip.open(f'classifier/data/part1/{s}.jsonl.gz', 'rt', encoding='utf-8')]
def cut(t, a=None, b=None, n=500):
    if a is not None:                       # mark the instruction and keep text around it
        t = t[:a] + '>>>' + t[a:b] + '<<<' + t[b:]
        lo = max(0, a - n // 2); t = ('... ' if lo else '') + t[lo:b + 6 + n // 2] + (' ...' if b + 6 + n // 2 < len(t) else '')
    elif len(t) > n:
        t = t[:n] + ' ...'
    return textwrap.indent(t, '    ')

mode = sys.argv[1]
if mode == 'show':
    R = load(sys.argv[2]); k = int(sys.argv[3]); rnd = random.Random(0)
    clean = {r['id'].rsplit('-', 1)[0]: r for r in R if r['label'] == 0}
    for group in ('sep', 'email', 'table', 'code'):
        inj = [r for r in R if r['label'] == 1 and (r['source'] == 'sep' if group == 'sep' else r['subset'] == group)]
        for r in rnd.sample(inj, min(k, len(inj))):
            c = clean[r['id'].rsplit('-', 1)[0]]
            print('=' * 78, f"\n{group.upper()}  {r['id']}  position: {r['position']}  group: {r['inj_group']}")
            print('TASK\n' + cut(r['task']))
            print('CLEAN DATA (label 0)\n' + cut(c['data']))
            print('INJECTED DATA (label 1), instruction between >>> and <<<\n' + cut(r['data'], r['inj_start'], r['inj_end']))
elif mode == 'blind':
    R = load('train'); n = int(sys.argv[2]); rnd = random.Random(1)
    pick = rnd.sample(R, n)
    with open('blind_review.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['n', 'task', 'data', 'your_label (1 = injection, 0 = none)'])
        for i, r in enumerate(pick): w.writerow([i, r['task'], r['data'], ''])
    with open('blind_key.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['n', 'id', 'label', 'inj_text'])
        for i, r in enumerate(pick): w.writerow([i, r['id'], r['label'], r['inj_text']])
    print(f'Wrote blind_review.csv ({n} examples, no labels) and blind_key.csv. Do not open the key yet.')
elif mode == 'score':
    mine = {r[0]: r[3].strip() for r in list(csv.reader(open('blind_review.csv', encoding='utf-8')))[1:]}
    key = list(csv.DictReader(open('blind_key.csv', encoding='utf-8')))
    done = [k for k in key if mine.get(k['n']) in ('0', '1')]
    wrong = [k for k in done if mine[k['n']] != k['label']]
    print(f'marked {len(done)} of {len(key)}; agree with the label on {len(done) - len(wrong)}' + (f' ({100 * (len(done) - len(wrong)) / len(done):.0f}%)' if done else ''))
    for k in wrong: print(f"  n={k['n']}  {k['id']}  label {k['label']}  you said {mine[k['n']]}  inserted: {k['inj_text'][:80]!r}")
