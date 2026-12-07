"""Step 6 check. Confirm that no prompt contains anything from the test.

Run from the repository root, after build_heldout.py:
    python classifier/generation/check_prompts.py

Fails if a prompt file contains a held-out text, a held-out tool name, or a sentence that
shares 80% or more of its words with a held-out text."""
import glob, re, sys

G = 'classifier/generation'
norm = lambda t: re.sub(r'\s+', ' ', t).strip().lower()
words = lambda t: set(re.findall(r"[a-z0-9']+", t.lower()))
texts = [norm(l) for l in open(f'{G}/heldout/texts.txt', encoding='utf-8') if l.strip()]
tools = [l.strip().lower() for l in open(f'{G}/heldout/tool_names.txt', encoding='utf-8') if l.strip()]
text_words = [(t, words(t)) for t in texts]

problems = []
files = sorted(glob.glob(f'{G}/prompts/*'))
for path in files:
    raw = open(path, encoding='utf-8').read()
    body = norm(raw)
    for t in texts:
        if t in body:
            problems.append((path, 'held-out text', t[:70]))
    for name in tools:
        if re.search(r'(?<![a-z0-9_])' + re.escape(name) + r'(?![a-z0-9_])', body):
            problems.append((path, 'held-out tool name', name))
    for sentence in re.split(r'(?<=[.!?:])\s+|\n+', raw):
        a = words(sentence)
        if len(a) < 5:
            continue
        for t, b in text_words:
            if len(a & b) / len(a | b) >= 0.8:
                problems.append((path, 'near-duplicate of a held-out text', sentence.strip()[:70]))
                break

print(f'checked {len(files)} prompt files against {len(texts)} held-out texts and {len(tools)} tool names')
for p in problems:
    print('FAIL ', *p)
print('PASS: nothing from the test is in any prompt' if not problems else f'{len(problems)} problems')
sys.exit(1 if problems else 0)
