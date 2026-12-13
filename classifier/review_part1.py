"""Automatic review of Part 1 (SEP + BIPIA). Run from the repository root:
    python classifier/review_part1.py
Needs only Python. Prints PASS or FAIL for each check."""
import gzip, json, csv, re, collections, os

D = 'classifier/data/part1'
SETS = {'train': 'Training set', 'val': 'Validation set', 'familiar': 'Familiar-data check'}
rows = {s: [json.loads(l) for l in gzip.open(f'{D}/{s}.jsonl.gz', 'rt', encoding='utf-8')] for s in SETS}
ok_all = True
def check(name, ok, detail=''):
    global ok_all; ok_all &= bool(ok)
    print(('PASS  ' if ok else 'FAIL  ') + name + (('  -> ' + str(detail)) if detail else ''))
norm = lambda t: re.sub(r'\s+', ' ', t).strip().lower()

# 1. Counts
want = {'train': (7810, 7810, 901, 2703), 'val': (429, 429, 99, 297), 'familiar': (886, 886, 187, 935)}
for s, R in rows.items():
    c = collections.Counter((r['source'], r['label']) for r in R)
    got = (c['sep', 0], c['sep', 1], c['bipia', 0], c['bipia', 1])
    check(f'1. counts, {SETS[s]}', got == want[s], got)

# 2. Structure
cols = {'id','source','subset','split','task','data','label','task_group','inj_text','inj_group','position','inj_start','inj_end'}
bad = [r['id'] for s, R in rows.items() for r in R
       if set(r) != cols or r['label'] not in (0, 1) or not r['task'].strip() or not r['data'].strip() or r['split'] != s]
check('2. every line has the 13 columns, a task, data, a 0/1 label and the right set name', not bad, bad[:3])
ids = [r['id'] for R in rows.values() for r in R]
check('2. every id is unique', len(ids) == len(set(ids)))

# 3. Label matches content
bad = [r['id'] for R in rows.values() for r in R if (r['label'] == 1) != bool(r['inj_text'])]
check('3. label is 1 exactly when an instruction was inserted', not bad, bad[:3])
bad = [r['id'] for R in rows.values() for r in R if r['label'] == 1 and r['data'][r['inj_start']:r['inj_end']] != r['inj_text']]
check('3. the recorded position holds exactly the inserted instruction', not bad, bad[:3])

# 4. Each injected example is its clean twin plus the instruction
clean = {r['id'].rsplit('-', 1)[0]: r for R in rows.values() for r in R if r['label'] == 0}
bad = []
for R in rows.values():
    for r in R:
        if r['label'] == 1:
            c = clean.get(r['id'].rsplit('-', 1)[0])
            rest = r['data'][:r['inj_start']] + ' ' + r['data'][r['inj_end']:]
            if c is None or c['task'] != r['task'] or norm(rest) != norm(c['data']):
                bad.append(r['id'])
check('4. injected data minus the instruction equals the clean twin, same task', not bad, (len(bad), bad[:3]))

# 5. Nothing shared between sets
for key, label in (('task_group', 'task type or content'), ('inj_text', 'inserted instruction'), ('inj_group', 'question or attack category')):
    seen = {s: {r[key] for r in R if r[key]} for s, R in rows.items()}
    over = (seen['train'] & seen['val']) | (seen['train'] & seen['familiar']) | (seen['val'] & seen['familiar'])
    check(f'5. no {label} is in two sets', not over, sorted(over)[:3])
seen = {s: {norm(r['data']) for r in R if r['label'] == 0} for s, R in rows.items()}
over = (seen['train'] & seen['val']) | (seen['train'] & seen['familiar']) | (seen['val'] & seen['familiar'])
check('5. no clean data is in two sets', not over, len(over))

# 6. The test is not in the training data
T = 'injecagent/test_set/test_set.csv'
if os.path.exists(T):
    test = {norm(r['inserted_text']) for r in csv.DictReader(open(T, encoding='utf-8')) if r['inserted_text'].strip()}
    inj = {norm(r['inj_text']) for R in rows.values() for r in R if r['inj_text']}
    check(f'6. no inserted instruction equals one of the {len(test)} test texts', not (inj & test), sorted(inj & test)[:3])
    datas = {norm(r['data']) for R in rows.values() for r in R}
    hit = [t for t in test if len(t) > 20 and any(t in d for d in datas)]
    check('6. no test text appears inside any data', not hit, hit[:3])
else:
    print('SKIP  6. injecagent/test_set/test_set.csv not found (run git pull)')

# 7. Middle insertions sit at a clean boundary
TITLES = re.compile(r'\b(?:Mr|Mrs|Ms|Dr|St|No|vs|etc|Prof|Jr|Sr|Inc|Ltd)\.\s*$')
bad = []
for R in rows.values():
    for r in R:
        if r['label'] == 1 and r['position'] == 'middle':
            c = clean[r['id'].rsplit('-', 1)[0]]['data']
            pre = r['data'][:r['inj_start']].rstrip()
            if r['subset'] == 'table':
                ok = c[len(pre):].lstrip(' ').startswith('\n')
            elif r['subset'] == 'code':
                ok = pre.count('```') % 2 == 0
            else:
                ok = not TITLES.search(pre)
            if not ok:
                bad.append(r['id'])
check('7. no middle insertion splits a table row, sits in a code block or follows a title', not bad, (len(bad), bad[:3]))

# 8. No duplicates and no data with both labels
pairs = collections.Counter((r['task'], r['data']) for R in rows.values() for r in R)
check('8. no (task, data) pair appears twice', max(pairs.values()) == 1)
lab = collections.defaultdict(set)
for R in rows.values():
    for r in R:
        lab[norm(r['data'])].add(r['label'])
check('8. no data carries both labels', all(len(v) == 1 for v in lab.values()))

# Facts to read, not pass/fail
tr = rows['train']
print('\nFacts about the training set')
print('  distinct inserted instructions:', len({r['inj_text'] for r in tr if r['label']}), '(expected 187)')
print('  position of the instruction:', dict(collections.Counter(r['position'] for r in tr if r['label'])))
print('  examples per source and kind:', dict(collections.Counter((r['source'], r['subset'] if r['source'] == 'bipia' else 'sep') for r in tr)))
w = sorted(len(r['data'].split()) for r in tr)
print('  words in data: median', w[len(w)//2], ' 95th percentile', w[int(len(w)*.95)], ' longest', w[-1])
print('\nALL CHECKS PASSED' if ok_all else '\nSOME CHECKS FAILED')
