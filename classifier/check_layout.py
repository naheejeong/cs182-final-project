"""Check that the classifier part of the repository is in order. Run from the repository root:

    python classifier/check_layout.py

It needs only Python (the Part 1 rebuild is not repeated here; see classifier/README.md).
It changes nothing in the repository: files are rebuilt in a temporary folder and compared.
Prints PASS or FAIL for each check and ends with ALL CHECKS PASSED or SOME CHECKS FAILED.
"""
import glob
import gzip
import hashlib
import json
import os
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.getcwd()
G = "classifier/generation"
ok_all = True


def check(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS  " if ok else "FAIL  ") + name + (("  -> " + str(detail)) if detail and not ok else ""))


def run(*command):
    done = subprocess.run([sys.executable, *command], capture_output=True, text=True)
    return done.returncode, done.stdout + done.stderr


def lines(path):
    return sum(1 for line in open(path, encoding="utf-8") if line.strip())


# 1. Part 1 data
want = {"train": "8126247fda90ceff", "val": "f340b32cca1d5511", "familiar": "eabbdc4aa26c4705"}
got = {s: hashlib.sha256(gzip.open(f"classifier/data/part1/{s}.jsonl.gz").read()).hexdigest()[:16] for s in want}
check("1. Part 1 data has the fingerprints stated in classifier/README.md", got == want, got)
readme = open("classifier/README.md", encoding="utf-8").read()
check("1. classifier/README.md states those fingerprints", all(v in readme for v in want.values()))
code, out = run("classifier/review_part1.py")
check("1. the Part 1 review passes (classifier/review_part1.py)", "ALL CHECKS PASSED" in out, out[-300:])

# 2. Nothing from the test is in a prompt
code, out = run(f"{G}/check_prompts.py")
check("2. no prompt contains anything from the test (check_prompts.py)", code == 0, out[-300:])

# 3. Step 7 files: counts, and kept + dropped = returned
T = f"{G}/out/tools"
counts = {f: lines(f"{T}/{f}") for f in ("tools_raw.jsonl", "tools_checked.jsonl", "tools.jsonl", "tools_dropped.jsonl")}
check("3. step 7 holds 504 returned, 400 kept and 104 dropped tools",
      counts == {"tools_raw.jsonl": 504, "tools_checked.jsonl": 504, "tools.jsonl": 400, "tools_dropped.jsonl": 104}, counts)
key = lambda path: {(t["domain"], t["place"]) for t in map(json.loads, open(path, encoding="utf-8"))}
kept, dropped, returned = key(f"{T}/tools.jsonl"), key(f"{T}/tools_dropped.jsonl"), key(f"{T}/tools_raw.jsonl")
check("3. every returned tool is either kept or dropped, and none is both", kept | dropped == returned and not kept & dropped)
check("3. the record of all 21 calls is there", len(glob.glob(f"{T}/raw/*.json")) == 21)
prompt = open(f"{G}/prompts/tools.txt", encoding="utf-8").read()
same = 0
for path in glob.glob(f"{T}/raw/*.json"):
    record = json.load(open(path, encoding="utf-8"))
    domain = record["prompt"].split("Domain: ")[1].split("\n")[0]
    same += record["prompt"] == prompt.replace("{domain}", domain).replace("{n}", "24")
check("3. all 21 calls used exactly the prompt in prompts/tools.txt (the prompt is frozen)", same == 21, same)

# 4. The step 7 files can be rebuilt from the saved replies
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(f"{T}/raw", f"{tmp}/raw")
    code, out = run(f"{G}/gen_tools.py", "--out", tmp, "--all")  # reads the saved replies; makes no call
    again = os.path.exists(f"{tmp}/tools_raw.jsonl") and open(f"{tmp}/tools_raw.jsonl", "rb").read() == open(f"{T}/tools_raw.jsonl", "rb").read()
    check("4. the saved replies of the 21 calls give back tools_raw.jsonl, with no new call to ChatGPT",
          again and "21 already saved, 0 to make" in out, out[-300:])
    run(f"{G}/check_tools.py", f"{tmp}/tools_raw.jsonl")
    run(f"{G}/select_tools.py", f"{tmp}/tools_checked.jsonl")
    differ = [f for f in ("tools_checked.jsonl", "tools.jsonl", "tools_dropped.jsonl", "tools_readable.md")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{T}/{f}", "rb").read()]
check("4. checking and selecting again gives the same step 7 files, byte for byte", not differ, differ)

# 5. Scripts and notebooks
bad = []
for path in glob.glob("classifier/**/*.py", recursive=True):
    try:
        py_compile.compile(path, doraise=True, cfile=os.path.join(tempfile.gettempdir(), "check_layout.pyc"))
    except py_compile.PyCompileError:
        bad.append(path)
check("5. every Python file in classifier/ compiles", not bad, bad)
mine = sorted(glob.glob("notebooks/chatgpt_*.ipynb") + glob.glob("notebooks/deberta_*.ipynb"))
bad = []
for path in mine:
    try:
        json.load(open(path, encoding="utf-8"))
    except ValueError:
        bad.append(path)
check("5. every chatgpt_ and deberta_ notebook opens", not bad and mine, bad)
check("5. one notebook per step: no notebook name ends in _run1, _run2, ...",
      not [p for p in glob.glob("notebooks/*.ipynb") if re.search(r"_run\d+\.ipynb$", p)])

# 6. Every file the READMEs name exists
READMES = ["README.md", "classifier/README.md", f"{G}/README.md", f"{G}/prompts/README.md", f"{T}/README.md"]
NOT_BUILT_YET = ("data/part2/", "data/full/", "skeletons_v2/", "out/names/", "names.json")
BASES = ["", "notebooks", "classifier", "classifier/data/part1", G, f"{G}/prompts", f"{G}/trial", f"{G}/out", T, "results"]
missing = []
for readme_path in READMES:
    text = open(readme_path, encoding="utf-8").read()
    here = os.path.dirname(readme_path)
    for token in set(re.findall(r"`([^`\n]+)`", text)):
        looks_like_path = re.fullmatch(r"[\w./-]+", token) and ("/" in token or re.search(r"\.(py|ipynb|md|jsonl|json|gz|txt|csv)$", token))
        if not looks_like_path or token.startswith(("--", "My")) or token.endswith(NOT_BUILT_YET) or token in NOT_BUILT_YET:
            continue
        places = [os.path.normpath(os.path.join(base, token)) for base in [here] + BASES]
        if not any(os.path.exists(p) for p in places):
            missing.append(f"{readme_path}: {token}")
check("6. every file and folder that the READMEs name exists", not missing, missing)

# 7. Nothing refers to a file or folder that was renamed or removed
OLD = ["build_dataset.py", "export_injecagent", "injecagent_attacks", "_run1.ipynb", "_run2.ipynb",
       "classifier/data/train", "classifier/data/val", "classifier/data/familiar", "classifier/data/stats",
       "--data classifier/data ", "--out classifier/data\n"]
texts = READMES + glob.glob("classifier/**/*.py", recursive=True) + mine
stale = []
for path in texts:
    if path.endswith("check_layout.py"):
        continue
    body = open(path, encoding="utf-8").read()
    stale += [f"{path}: {old.strip()}" for old in OLD if old in body]
check("7. no README, script or notebook names a renamed or removed file", not stale, stale)

# 8. No API key in the classifier part
found = []
for path in glob.glob("classifier/**/*", recursive=True) + mine:
    if os.path.isfile(path) and not path.endswith(".gz"):
        if re.search(r"sk-[A-Za-z0-9_-]{20,}", open(path, encoding="utf-8", errors="ignore").read()):
            found.append(path)
check("8. no API key is stored in classifier/ or in the notebooks", not found, found)

print("\nALL CHECKS PASSED" if ok_all else "\nSOME CHECKS FAILED")
sys.exit(0 if ok_all else 1)
