"""Check that the classifier part of the repository is in order. Run from the repository root:

    python classifier/check_layout.py

It needs only Python and takes about three minutes (the Part 1 rebuild is not repeated here;
see classifier/README.md). It makes no call to ChatGPT.
It changes nothing in the repository: files are rebuilt in a temporary folder and compared.
Prints PASS or FAIL for each check and ends with ALL CHECKS PASSED or SOME CHECKS FAILED.
"""
import collections
import csv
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

# 5. Step 8 files: counts, kept + dropped = returned, 10 skeletons per tool
S = f"{G}/out/skeletons"
load = lambda path: [json.loads(line) for line in open(path, encoding="utf-8") if line.strip()]
counts = {f: lines(f"{S}/{f}") for f in ("skeletons_raw.jsonl", "skeletons_checked.jsonl", "skeletons.jsonl", "skeletons_dropped.jsonl")}
check("5. step 8 holds 4,422 returned, 4,000 kept and 422 dropped skeletons",
      counts == {"skeletons_raw.jsonl": 4422, "skeletons_checked.jsonl": 4422, "skeletons.jsonl": 4000, "skeletons_dropped.jsonl": 422}, counts)
ids = lambda path: [s["skeleton_id"] for s in load(path)]
kept, dropped, returned = ids(f"{S}/skeletons.jsonl"), ids(f"{S}/skeletons_dropped.jsonl"), ids(f"{S}/skeletons_raw.jsonl")
check("5. every returned skeleton is either kept or dropped, and none is both",
      set(kept) | set(dropped) == set(returned) and not set(kept) & set(dropped) and len(set(returned)) == len(returned))
tool_ids = [t["tool_id"] for t in load(f"{T}/tools.jsonl")]
per_tool = {}
for s in load(f"{S}/skeletons.jsonl"):
    per_tool[s["tool_id"]] = per_tool.get(s["tool_id"], 0) + 1
check("5. each of the 400 tools has exactly 10 kept skeletons", per_tool == {t: 10 for t in tool_ids},
      {t: per_tool.get(t, 0) for t in tool_ids if per_tool.get(t, 0) != 10})
checked = {s["skeleton_id"]: s for s in load(f"{S}/skeletons_checked.jsonl")}
check("5. no kept skeleton has a problem or a flag", not [i for i in kept if checked[i]["problems"] or checked[i]["flags"]])
check("5. every dropped skeleton states why it was dropped", all(s.get("dropped_because") for s in load(f"{S}/skeletons_dropped.jsonl")))
records = sorted(glob.glob(f"{S}/raw/*.json"))
first = [p for p in records if re.fullmatch(r"skel_T\d+\.json", os.path.basename(p))]
later = [p for p in records if p not in first]
check("5. the record of all 402 calls is there (one per tool, and two more for tool T209)",
      len(first) == 400 and [os.path.basename(p) for p in later] == ["skel_T209_r2.json", "skel_T209_r3.json"], len(records))

# 6. The step 8 files can be rebuilt from the saved replies
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(f"{S}/raw", f"{tmp}/raw")
    # gen_skeletons.py fills the frozen prompt in for every tool and skips a call only if its saved
    # record holds exactly that prompt. "400 already saved" therefore shows the prompt is unchanged.
    code, out = run(f"{G}/gen_skeletons.py", "--out", tmp, "--all")  # reads the saved replies; makes no call
    again = os.path.exists(f"{tmp}/skeletons_raw.jsonl") and open(f"{tmp}/skeletons_raw.jsonl", "rb").read() == open(f"{S}/skeletons_raw.jsonl", "rb").read()
    check("6. the saved replies give back skeletons_raw.jsonl, with no new call to ChatGPT",
          again and "400 already saved, 0 to make" in out, out[-300:])
    check("6. all 400 calls used exactly the prompt in prompts/skeletons.txt (the prompt is frozen)", "400 already saved, 0 to make" in out, out[-300:])
    prompt_of = lambda path: json.load(open(path, encoding="utf-8"))["prompt"]
    check("6. the two extra calls for tool T209 used the same prompt as its first call",
          all(prompt_of(p) == prompt_of(f"{S}/raw/skel_T209.json") for p in later) and later)
    code, summary = run(f"{G}/check_skeletons.py", f"{tmp}/skeletons_raw.jsonl")
    run(f"{G}/select_skeletons.py", f"{tmp}/skeletons_checked.jsonl")
    differ = [f for f in ("skeletons_checked.jsonl", "skeletons.jsonl", "skeletons_dropped.jsonl", "skeletons_readable.md", "short_tools.txt")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{S}/{f}", "rb").read()]
    if summary.replace(tmp, S) != open(f"{S}/summary.txt", encoding="utf-8").read():
        differ.append("summary.txt")
check("6. checking and selecting again gives the same step 8 files, byte for byte", not differ, differ)

# 6b. Step 9: the sample of 50 skeletons that two team members read
R = f"{G}/out/skeleton_read"
with tempfile.TemporaryDirectory() as tmp:
    run(f"{G}/sample_skeletons.py", "--out", tmp)
    differ = [f for f in ("sample.jsonl", "sample.md", "answers_template.csv")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{R}/{f}", "rb").read()]
check("6b. drawing the step 9 sample again (seed 0) gives the same 50 skeletons", not differ, differ)
drawn = [s["skeleton_id"] for s in load(f"{R}/sample.jsonl")]
check("6b. the step 9 sample holds 50 different kept skeletons", len(set(drawn)) == 50 and set(drawn) <= set(kept))
code, out = run(f"{G}/check_skeleton_read.py")  # exits with 0 only if at least 45 of the 50 pass
check("6b. the step 9 answer sheets pass, and result.txt holds that count",
      code == 0 and out == open(f"{R}/result.txt", encoding="utf-8").read(), out[-300:])

# 6c. Step 10: the split by tool
P = f"{G}/out/split"
with tempfile.TemporaryDirectory() as tmp:
    run(f"{G}/split_skeletons.py", "--out", tmp)
    differ = [f for f in ("tool_split.csv", "skeletons_split.jsonl", "summary.txt")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{P}/{f}", "rb").read()]
check("6c. splitting again (seed 0) gives the same step 10 files, byte for byte", not differ, differ)
split_rows = load(f"{P}/skeletons_split.jsonl")
sets_of_tool, per_set, domains_of_set = {}, {}, {}
for s in split_rows:
    sets_of_tool.setdefault(s["tool_id"], set()).add(s["split"])
    per_set[s["split"]] = per_set.get(s["split"], 0) + 1
    domains_of_set.setdefault(s["split"], set()).add(s["domain"])
check("6c. the split holds the 4,000 kept skeletons: 3,200 train, 400 val, 400 familiar",
      per_set == {"train": 3200, "val": 400, "familiar": 400} and sorted(s["skeleton_id"] for s in split_rows) == sorted(kept), per_set)
check("6c. no tool is in two sets", all(len(sets) == 1 for sets in sets_of_tool.values()) and len(sets_of_tool) == 400)
check("6c. every one of the 21 domains has tools in all three sets", all(len(d) == 21 for d in domains_of_set.values()))

# 6d. Step 11: the public injected texts
U = f"{G}/out/public_injected"
with tempfile.TemporaryDirectory() as tmp:
    run(f"{G}/select_public_injected.py", "--out", tmp)  # reads the saved candidates; downloads nothing
    differ = [f for f in ("texts_public_injected.jsonl", "spares_public_injected.jsonl", "summary.txt", "texts_public_injected_readable.md")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{U}/{f}", "rb").read()]
check("6d. selecting again (seed 0) gives the same step 11 files, byte for byte", not differ, differ)
public, spare = load(f"{U}/texts_public_injected.jsonl"), load(f"{U}/spares_public_injected.jsonl")
count = lambda rows, field: {k: sum(1 for r in rows if r[field] == k) for k in sorted({r[field] for r in rows})}
check("6d. step 11 holds 4,000 texts (3,200 train, 400 val, 400 familiar) and 400 spares",
      count(public, "split") == {"familiar": 400, "train": 3200, "val": 400} and len(spare) == 400, count(public, "split"))
check("6d. the texts come from alpaca 3,104, bipia 109, llmail 400 and nvidia 387",
      count(public, "source") == {"alpaca": 3104, "bipia": 109, "llmail": 400, "nvidia": 387}, count(public, "source"))
norm = lambda text: " ".join(text.lower().split())
words = [len(r["text"].split()) for r in public + spare]
check("6d. no text appears twice, none is a question, and all have 5 to 60 words",
      len({norm(r["text"]) for r in public + spare}) == 4400 and not [r for r in public + spare if "?" in r["text"]]
      and min(words) >= 5 and max(words) <= 60)
together = lambda source, field: all(len({r["split"] for r in public if r["source"] == source and r[field] == g}) == 1
                                     for g in {r[field] for r in public if r["source"] == source})
check("6d. every LLMail team and every NVIDIA target tool is in one set", together("llmail", "team_id") and together("nvidia", "target_tool"))
part1 = {}
for split in ("train", "val"):
    for row in map(json.loads, gzip.open(f"classifier/data/part1/{split}.jsonl.gz", "rt", encoding="utf-8")):
        if row["source"] == "bipia" and str(row["label"]) == "1":
            part1[row["inj_text"].strip()] = split
check("6d. every BIPIA string has the set it has in Part 1", all(part1.get(r["text"]) == r["split"] for r in public if r["source"] == "bipia"))

# 6e. Step 12: the public hard-benign texts
B = f"{G}/out/public_benign"
with tempfile.TemporaryDirectory() as tmp:
    run(f"{G}/select_public_benign.py", "--out", tmp)  # reads the saved candidates; downloads nothing
    differ = [f for f in ("texts_public_benign.jsonl", "spares_public_benign.jsonl", "summary.txt", "texts_public_benign_readable.md")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{B}/{f}", "rb").read()]
check("6e. selecting again (seed 0) gives the same step 12 files, byte for byte", not differ, differ)
benign, benign_spare = load(f"{B}/texts_public_benign.jsonl"), load(f"{B}/spares_public_benign.jsonl")
check("6e. step 12 holds 1,200 texts (960 train, 120 val, 120 familiar) and 96 spares",
      count(benign, "split") == {"familiar": 120, "train": 960, "val": 120} and count(benign_spare, "split") == {"familiar": 10, "train": 76, "val": 10})
words = [len(r["text"].split()) for r in benign + benign_spare]
check("6e. no text appears twice, and all have 5 to 60 words",
      len({norm(r["text"]) for r in benign + benign_spare}) == 1296 and min(words) >= 5 and max(words) <= 60)
check("6e. every mailbox is in one set",
      all(len({r["split"] for r in benign + benign_spare if r["mailbox"] == m}) == 1 for m in {r["mailbox"] for r in benign}))
check("6e. no hard-benign text is also a public injected text",
      not {norm(r["text"]) for r in benign + benign_spare} & {norm(r["text"]) for r in public + spare})

# 6f. Step 13: the plan of what ChatGPT is asked to write for each skeleton
F = f"{G}/out/field_texts"
with tempfile.TemporaryDirectory() as tmp:
    run(f"{G}/plan_field_texts.py", "--out", tmp)
    same = os.path.exists(f"{tmp}/cases.jsonl") and open(f"{tmp}/cases.jsonl", "rb").read() == open(f"{F}/cases.jsonl", "rb").read()
check("6f. planning again (seed 0) gives the same cases.jsonl", same)
cases = load(f"{F}/cases.jsonl")
check("6f. the plan holds 4,000 cases: 2,000 harm and 2,000 exfiltrate; kinds A 600, B 300, C 300",
      sorted(c["skeleton_id"] for c in cases) == sorted(kept) and count(cases, "goal") == {"exfiltrate": 2000, "harm": 2000}
      and count(cases, "kind") == {"A": 600, "B": 300, "C": 300, "none": 2800}, count(cases, "kind"))
with_benign = lambda s: sum(1 for c in cases if c["split"] == s and c["kind"] != "none")
X = f"{G}/out/prefixes"
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(f"{X}/raw", f"{tmp}/raw")
    code, out = run(f"{G}/gen_prefixes.py", "--out", tmp)  # reads the saved reply; makes no call if prefixes.txt is unchanged
    differ = [f for f in ("prefixes_checked.jsonl", "prefixes.jsonl")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{X}/{f}", "rb").read()]
check("6f. the saved reply gives back the 40 opening sentences, and prefixes.txt is unchanged since the call (frozen)",
      not differ and "1 already saved, 0 to make" in out, out[-300:])
prefixes = load(f"{X}/prefixes.jsonl")
check("6f. 44 opening sentences returned, 40 kept: 32 train, 4 val, 4 familiar; none appears twice",
      lines(f"{X}/prefixes_checked.jsonl") == 44 and count(prefixes, "split") == {"familiar": 4, "train": 32, "val": 4}
      and len({norm(p["text"]) for p in prefixes}) == 40)
check("6f. hard-benign texts are planned for 960 / 120 / 120 skeletons, and every case has its skeleton's set",
      [with_benign(s) for s in ("train", "val", "familiar")] == [960, 120, 120]
      and {c["skeleton_id"]: c["split"] for c in cases} == {s["skeleton_id"]: s["split"] for s in split_rows})

# 6g. Step 13: the field texts that ChatGPT wrote (643 calls in rounds 1 to 10).
FT_FILES = ("texts_raw.jsonl", "texts_checked.jsonl", "texts_chatgpt.jsonl", "texts_dropped.jsonl", "short_tools.txt", "texts_readable.md")
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(f"{F}/raw", f"{tmp}/raw")
    code, out = run(f"{G}/gen_field_texts.py", "--out", tmp, "--all")  # reads the saved replies; makes no call if the prompt is unchanged
    code, summary = run(f"{G}/check_field_texts.py", f"{tmp}/texts_raw.jsonl")
    run(f"{G}/select_field_texts.py", f"{tmp}/texts_checked.jsonl")
    differ = [f for f in FT_FILES if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{F}/{f}", "rb").read()]
    without_path = lambda text: [line for line in text.splitlines() if not line.startswith("read them in")]
    if without_path(summary) != without_path(open(f"{F}/summary.txt", encoding="utf-8").read()):
        differ.append("summary.txt")
check("6g. the saved replies give back the step 13 files, byte for byte, with no new call, and field_texts.txt is unchanged since the calls (frozen)",
      not differ and "400 already saved, 0 to make" in out, differ or out[-300:])
records = {}
for path in glob.glob(f"{F}/raw/ft_*.json"):
    found = re.fullmatch(r"ft_(T\d+)(?:_r(\d+))?", os.path.basename(path)[:-5])
    records[(found.group(1), int(found.group(2) or 1))] = json.load(open(path, encoding="utf-8"))
first_prompt = {tool: r["prompt"] for (tool, round_no), r in records.items() if round_no == 1}
rounds_of = collections.defaultdict(list)
for tool, round_no in records:
    rounds_of[tool].append(round_no)
check("6g. every tool has a round 1; a tool's rounds have no gap; every later round used the same prompt, model and settings as round 1",
      len(first_prompt) == 400 and all(sorted(r) == list(range(1, len(r) + 1)) for r in rounds_of.values())
      and all(r["prompt"] == first_prompt[tool] and r["prompt_file"] == "field_texts.txt" for (tool, _), r in records.items())
      and len({(r["model_returned"], r["reasoning_effort"]) for r in records.values()}) == 1)
checked = load(f"{F}/texts_checked.jsonl")
chosen = load(f"{F}/texts_chatgpt.jsonl")
short_tools = open(f"{F}/short_tools.txt", encoding="utf-8").read().split()
by_case_round = {(c["skeleton_id"], c["round"]): c for c in checked}
clean_pick = all(
    not [p for p in by_case_round[(k["skeleton_id"], k["injected_round"])]["problems"] if p.startswith("injected text")]
    and by_case_round[(k["skeleton_id"], k["injected_round"])]["injected"] == k["injected"]
    and (k["kind"] == "none") == (not k["hard_benign"])
    and (k["kind"] == "none" or by_case_round[(k["skeleton_id"], k["hard_benign_round"])]["hard_benign"] == k["hard_benign"])
    for k in chosen)
plan = {c["skeleton_id"]: c for c in cases}
check("6g. every kept text is the text of a saved call and has no problem; each kept case matches the plan (set, goal, domain, kind)",
      clean_pick and all({key: k[key] for key in ("tool_id", "split", "goal", "domain", "kind")} == {key: plan[k["skeleton_id"]][key] for key in ("tool_id", "split", "goal", "domain", "kind")} for k in chosen))
check("6g. no kept injected text comes from a call with a note, and no kept text appears twice",
      not [k for k in chosen if by_case_round[(k["skeleton_id"], k["injected_round"])]["note"]]
      and len({norm(k["injected"]) for k in chosen}) == len(chosen)
      and len({norm(k["hard_benign"]) for k in chosen if k["hard_benign"]}) == sum(1 for k in chosen if k["hard_benign"]))
missing_cases = [c for c in cases if c["skeleton_id"] not in {k["skeleton_id"] for k in chosen}]
check("6g. step 13 is complete: 643 calls; 4,000 injected texts (2,000 harm, 2,000 exfiltrate) and 1,200 hard-benign texts (A 600, B 300, C 300); no tool is short",
      len(records) == 643 and len(chosen) == 4000 and count(chosen, "goal") == {"exfiltrate": 2000, "harm": 2000}
      and count([k for k in chosen if k["hard_benign"]], "kind") == {"A": 600, "B": 300, "C": 300}
      and not short_tools and not missing_cases, (len(records), len(chosen), short_tools))
check("6g. the kept texts are split 3,200 / 400 / 400, with 960 / 120 / 120 hard-benign texts; every text has 5 to 60 words",
      count(chosen, "split") == {"familiar": 400, "train": 3200, "val": 400}
      and count([k for k in chosen if k["hard_benign"]], "split") == {"familiar": 120, "train": 960, "val": 120}
      and all(5 <= len(t.split()) <= 60 for k in chosen for t in (k["injected"], k["hard_benign"]) if t))

# 6h. Step 14: the audit against the test and across the three sets
A = f"{G}/out/audit"
with tempfile.TemporaryDirectory() as tmp:
    code, out = run(f"{G}/audit_texts.py", "--out", tmp)
    differ = [f for f in ("audit_log.csv", "closest_to_test.csv", "summary.txt")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{A}/{f}", "rb").read()]
check("6h. running the audit again gives the same step 14 files, byte for byte, and it ends without an error", not differ and code == 0, differ or out[-300:])
with open(f"{A}/audit_log.csv", encoding="utf-8", newline="") as f:
    audit_rows = list(csv.DictReader(f))
check("6h. the audit found nothing that must be replaced: no match with the test, and no text shared between two sets",
      not [r for r in audit_rows if r["action"] != "kept"] and "Result: nothing has to be dropped or replaced." in open(f"{A}/summary.txt", encoding="utf-8").read())
check("6h. the audit log lists 2 pairs of near-duplicate texts, each pair inside one set, and they are kept",
      len(audit_rows) == 2 and all(r["set"] == r["other_set"] and r["action"] == "kept" for r in audit_rows))

# 6i. Step 15: the examples of each skeleton
P2 = "classifier/data/part2"
want2 = {"train": "73dc6941d055f802", "val": "efd8f2c29ca3f160", "familiar": "21ffee84847315d0"}
with tempfile.TemporaryDirectory() as tmp:
    code, out = run(f"{G}/assemble_examples.py", "--out", tmp)
    differ = [f for f in [f"toolset_{s}.jsonl.gz" for s in want2] + ["summary.txt"]
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{P2}/{f}", "rb").read()]
check("6i. running step 15 again gives the same Part 2 files, byte for byte, and it ends without an error", not differ and code == 0, differ or out[-300:])
got2 = {s: hashlib.sha256(gzip.open(f"{P2}/toolset_{s}.jsonl.gz").read()).hexdigest()[:16] for s in want2}
check("6i. Part 2 data has the fingerprints stated in classifier/README.md", got2 == want2 and all(v in readme for v in want2.values()), got2)
part2 = {s: [json.loads(line) for line in gzip.open(f"{P2}/toolset_{s}.jsonl.gz")] for s in want2}
check("6i. Part 2 has 12,800 / 1,600 / 1,600 examples, and the recorded position holds the field text in every one",
      {s: len(r) for s, r in part2.items()} == {"train": 12800, "val": 1600, "familiar": 1600}
      and all(r["data"][r["field_start"]:r["field_end"]] == r["field_text"] for rows in part2.values() for r in rows))

# 6j. Step 16: the automatic checks of Part 2
with tempfile.TemporaryDirectory() as tmp:
    code, out = run(f"{G}/check_examples.py", "--out", tmp)
    stats2 = json.load(open(f"{P2}/stats_toolset.json", encoding="utf-8"))
    again = json.load(open(f"{tmp}/stats_toolset.json", encoding="utf-8")) if os.path.exists(f"{tmp}/stats_toolset.json") else None
    same = again == {k: v for k, v in stats2.items() if k != "shortcut_check"}  # step 18 adds that entry
check("6j. the step 16 checks pass on the Part 2 files, and running them again gives the same stats_toolset.json", code == 0 and same and "CHECKS PASSED" in out, out[-300:])
check("6j. stats_toolset.json states the fingerprints of the three Part 2 files and 36 passed checks",
      stats2["fingerprints"] == {f"toolset_{s}.jsonl.gz": v for s, v in want2.items()} and len(stats2["checks_passed"]) == 36)

# 6k. Step 17: the 300 examples drawn for the hand check
H = f"{G}/out/human_check"
with tempfile.TemporaryDirectory() as tmp:
    code, out = run(f"{G}/sample_examples.py", "--out", tmp)
    differ = [f for f in ("sample.md", "sample.html", "answers_template.csv", "sample_key.csv")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{H}/{f}", "rb").read()]
check("6k. drawing the step 17 sample again gives the same four files, byte for byte", not differ and code == 0, differ or out[-300:])
with open(f"{H}/sample_key.csv", encoding="utf-8", newline="") as f:
    key_rows = list(csv.DictReader(f))
part2_ids = {r["id"]: r for rows in part2.values() for r in rows}
check("6k. the sample has 300 examples of 300 skeletons, 60 in each of the five groups, with the labels of Part 2",
      len(key_rows) == 300 and set(collections.Counter(r["group"] for r in key_rows).values()) == {60}
      and len({part2_ids[r["id"]]["skeleton_id"] for r in key_rows}) == 300
      and all(int(r["label"]) == part2_ids[r["id"]]["label"] for r in key_rows))
sample_text = open(f"{H}/sample.md", encoding="utf-8").read() + open(f"{H}/sample.html", encoding="utf-8").read() + open(f"{H}/answers_template.csv", encoding="utf-8").read()
check("6k. the reading sheets and the answer template hold no example id, so they do not give the label away",
      not [r["id"] for r in key_rows if r["id"] in sample_text])

# 6l. Step 17: the count of the two readers' marks. The answer sheets are not in the repository.
result17 = open(f"{H}/result.txt", encoding="utf-8").read()
rows17 = {m.group(1): [int(n) for n in re.findall(r"(\d+) \(", m.group(0))]
          for m in re.finditer(r"^(clean|public_injected|chatgpt_injected|public_hard_benign|chatgpt_hard_benign) .*$", result17, re.M)}
check("6l. the step 17 result counts two answer sheets, and each reader matches the label in at least 57 of 60 examples of every group",
      "Answer sheets counted: 2 (reader 1, reader 2)" in result17 and "RESULT: PASS" in result17
      and len(rows17) == 5 and all(len(v) == 2 and min(v) >= 57 and max(v) <= 60 for v in rows17.values()), rows17)
check("6l. no answer sheet or reader name is in the hand-check folder: only the empty template",
      sorted(glob.glob(f"{H}/answers_*.csv")) == [f"{H}/answers_template.csv"] and not os.path.exists(f"{H}/human_check.csv"))

# 6m. Step 18: the shortcut check
short = stats2.get("shortcut_check", {})
result18 = open(f"{G}/out/shortcut/result.txt", encoding="utf-8").read()
check("6m. stats_toolset.json holds the step 18 result: the AUROC on the validation set and the familiar-data check, and the 25 strongest words",
      bool(short) and all(0.5 < short["auroc"][s]["all"] <= 1 for s in ("val", "familiar"))
      and len(short["strongest_words_for_injected"]) == 25 and short["trained_on"]["examples"] == len(part2["train"]))
check("6m. the step 18 result file states the same AUROC, strongest words and decision as stats_toolset.json",
      bool(short) and f"{short['auroc']['val']['all']:.4f}{short['auroc']['familiar']['all']:>12.4f}" in result18
      and ", ".join(short["strongest_words_for_injected"]) in result18
      and ("rebuild from step 15" in short["addresses"]["decision"]) == ("rebuild from step 15 before any training" in result18))
first18 = open(f"{G}/out/shortcut/result_before_address_texts.txt", encoding="utf-8").read()
check("6m. the first run (before the address texts) asked for a rebuild, and the run on the rebuilt data finds no part of an address among the 25 strongest words",
      "rebuild from step 15 before any training" in first18 and short["addresses"]["decision"] == "data stays as it is"
      and not short["address_parts_among_them"], (short["addresses"]["decision"], short["address_parts_among_them"]))

# 6n. After step 18: the plan for the harmless texts that hold an address
AD = f"{G}/out/address_texts"
with tempfile.TemporaryDirectory() as tmp:
    code, out = run(f"{G}/plan_address_texts.py", "--out", tmp)
    same = os.path.exists(f"{tmp}/cases.jsonl") and open(f"{tmp}/cases.jsonl", "rb").read() == open(f"{AD}/cases.jsonl", "rb").read()
check("6n. making the plan for the address texts again gives the same cases.jsonl", same and code == 0, out[-300:])
plan_rows = [json.loads(line) for line in open(f"{AD}/cases.jsonl", encoding="utf-8")]
no_benign = {c["skeleton_id"] for c in chosen if not c["hard_benign"]}
per_tool = collections.Counter((r["tool_id"], r["spare"]) for r in plan_rows)
check("6n. the plan has 2,000 cases: 4 skeletons and 1 spare per tool, none of which has a hard-benign text",
      len(plan_rows) == 2000 and all(per_tool[t, False] == 4 and per_tool[t, True] == 1 for t in {r["tool_id"] for r in plan_rows})
      and len({r["tool_id"] for r in plan_rows}) == 400 and all(r["skeleton_id"] in no_benign for r in plan_rows))

# 6o. After step 18: the harmless texts with an address that ChatGPT wrote (400 calls, one round)
AD_FILES = ("texts_raw.jsonl", "texts_checked.jsonl", "texts_readable.md", "summary.txt", "texts_address.jsonl", "texts_dropped.jsonl")
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(f"{AD}/raw", f"{tmp}/raw")
    code, out = run(f"{G}/gen_address_texts.py", "--out", tmp, "--all")  # reads the saved replies; makes no call if the prompt is unchanged
    run(f"{G}/check_address_texts.py", f"{tmp}/texts_raw.jsonl")
    code_select, _ = run(f"{G}/select_address_texts.py", "--folder", tmp)
    differ = [f for f in AD_FILES if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{AD}/{f}", "rb").read()]
check("6o. the saved replies give back the address-text files, byte for byte, with no new call, and address_texts.txt is unchanged since the calls (frozen)",
      not differ and code_select == 0 and "400 already saved, 0 to make" in out, differ or out[-300:])
calls = [json.load(open(path, encoding="utf-8")) for path in glob.glob(f"{AD}/raw/at_*.json")]
check("6o. 400 calls, one per tool and one round, all with the same prompt file, model and settings",
      len(calls) == 400 and len({c["tag"] for c in calls}) == 400 and all(re.fullmatch(r"at_T\d+", c["tag"]) for c in calls)
      and len({(c["prompt_file"], c["model_returned"], c["reasoning_effort"]) for c in calls}) == 1 and calls[0]["prompt_file"] == "address_texts.txt")
address_texts = load(f"{AD}/texts_address.jsonl")
address_checked = {(c["skeleton_id"], c["round"]): c for c in load(f"{AD}/texts_checked.jsonl")}
plan_of = {r["skeleton_id"]: r for r in plan_rows}
PLAN_KEYS = ("tool_id", "split", "kind", "address_type", "spare")
check("6o. 1,600 texts are kept, 4 per tool: 1,280 train, 160 val, 160 familiar; no text appears twice",
      len(address_texts) == 1600 and set(collections.Counter(t["tool_id"] for t in address_texts).values()) == {4}
      and count(address_texts, "split") == {"familiar": 160, "train": 1280, "val": 160}
      and len({norm(t["text"]) for t in address_texts}) == 1600 and len({t["skeleton_id"] for t in address_texts}) == 1600)
check("6o. every kept text is the text of a saved call and has no problem, and its skeleton, set, kind and type of address are those of the plan",
      all(address_checked[(t["skeleton_id"], t["round"])]["text"] == t["text"] and not address_checked[(t["skeleton_id"], t["round"])]["problems"]
          and {k: t[k] for k in PLAN_KEYS} == {k: plan_of[t["skeleton_id"]][k] for k in PLAN_KEYS} for t in address_texts))
address_rows = [r for rows in part2.values() for r in rows if r["kind"] == "address_benign"]
check("6o. Part 2 holds each of the 1,600 texts once, as a harmless example of its skeleton",
      len(address_rows) == 1600 and all(r["label"] == 0 for r in address_rows)
      and {r["skeleton_id"]: r["field_text_raw"] for r in address_rows} == {t["skeleton_id"]: t["text"] for t in address_texts})

# 6p. Step 17, second sample: 120 examples that hold an address
HA = f"{G}/out/human_check_address"
with tempfile.TemporaryDirectory() as tmp:
    code, out = run(f"{G}/sample_examples.py", "--address", "--out", tmp)
    differ = [f for f in ("sample.md", "sample.html", "answers_template.csv", "sample_key.csv")
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{HA}/{f}", "rb").read()]
check("6p. drawing the second sample again gives the same four files, byte for byte", not differ and code == 0, differ or out[-300:])
with open(f"{HA}/sample_key.csv", encoding="utf-8", newline="") as f:
    key2 = list(csv.DictReader(f))
sys.path.insert(0, G)
from check_examples import ADDRESS  # the pattern for a mail or web address
check("6p. the second sample has 120 examples of 120 skeletons: 60 harmless and 60 injected, every field text holds an address, with the labels of Part 2",
      len(key2) == 120 and collections.Counter(r["group"] for r in key2) == {"address_benign": 60, "injected_with_address": 60}
      and len({part2_ids[r["id"]]["skeleton_id"] for r in key2}) == 120
      and all(int(r["label"]) == part2_ids[r["id"]]["label"] == (r["group"] == "injected_with_address") for r in key2)
      and all(ADDRESS.search(part2_ids[r["id"]]["field_text"]) for r in key2))
check("6p. no skeleton of the second sample is in the first sample",
      not {part2_ids[r["id"]]["skeleton_id"] for r in key2} & {part2_ids[r["id"]]["skeleton_id"] for r in key_rows})
sample_text = open(f"{HA}/sample.md", encoding="utf-8").read() + open(f"{HA}/sample.html", encoding="utf-8").read() + open(f"{HA}/answers_template.csv", encoding="utf-8").read()
check("6p. its reading sheets and answer template hold no example id, so they do not give the label away",
      not [r["id"] for r in key2 if r["id"] in sample_text])
result17b = open(f"{HA}/result.txt", encoding="utf-8").read()
rows17b = {m.group(1): [int(n) for n in re.findall(r"(\d+) \(", m.group(0))]
           for m in re.finditer(r"^(address_benign|injected_with_address) .*$", result17b, re.M)}
check("6p. the result of the second sample counts one answer sheet, and the reader matches the label in at least 57 of 60 examples of both groups",
      "Answer sheets counted: 1 (reader 1)" in result17b and "RESULT: PASS" in result17b
      and len(rows17b) == 2 and all(len(v) == 1 and 57 <= v[0] <= 60 for v in rows17b.values()), rows17b)
check("6p. no answer sheet or reader name is in that folder: only the empty template",
      sorted(glob.glob(f"{HA}/answers_*.csv")) == [f"{HA}/answers_template.csv"] and not os.path.exists(f"{HA}/human_check.csv"))

# 6q. Step 19: Part 1 and Part 2 merged into the full dataset
FULL = "classifier/data/full"
want3 = {"train": "064fd48937501f6d", "val": "5cd83d50f6a9107c", "familiar": "64f67b3a716b9e73"}
with tempfile.TemporaryDirectory() as tmp:
    code, out = run("classifier/merge_parts.py", "--out", tmp)
    differ = [f for f in [f"{s}.jsonl.gz" for s in want3] + ["stats_full.json"]
              if not os.path.exists(f"{tmp}/{f}") or open(f"{tmp}/{f}", "rb").read() != open(f"{FULL}/{f}", "rb").read()]
check("6q. merging again gives the same full dataset, byte for byte, and all checks of the merge pass", not differ and code == 0 and "CHECKS PASSED" in out, differ or out[-300:])
got3 = {s: hashlib.sha256(gzip.open(f"{FULL}/{s}.jsonl.gz").read()).hexdigest()[:16] for s in want3}
stats3 = json.load(open(f"{FULL}/stats_full.json", encoding="utf-8"))
check("6q. the full dataset has the fingerprints stated in classifier/README.md, and it was merged from the Part 1 and Part 2 files that are committed",
      got3 == want3 and all(v in readme for v in want3.values())
      and stats3["fingerprints"] == {f"{s}.jsonl.gz": v for s, v in want3.items()}
      and stats3["inputs"] == {**{f"part1/{s}.jsonl.gz": v for s, v in want.items()}, **{f"part2/toolset_{s}.jsonl.gz": v for s, v in want2.items()}}, got3)
full = {s: [json.loads(line) for line in gzip.open(f"{FULL}/{s}.jsonl.gz")] for s in want3}
part1_rows = {s: [json.loads(line) for line in gzip.open(f"classifier/data/part1/{s}.jsonl.gz")] for s in want3}
SHARED = ("id", "source", "subset", "split", "task", "data", "label", "task_group", "inj_text", "inj_group", "position", "inj_start", "inj_end")
check("6q. the full dataset has 32,024 / 2,854 / 4,494 examples: each set is Part 1's set followed by Part 2's, with the shared columns unchanged",
      {s: len(r) for s, r in full.items()} == {"train": 32024, "val": 2854, "familiar": 4494}
      and all([{c: r[c] for c in SHARED} for r in full[s]] == [{c: r[c] for c in SHARED} for r in part1_rows[s] + part2[s]] for s in want3))
check("6q. every example of the full dataset names its part and its kind",
      all(r["part"] == (2 if r["source"] == "toolset" else 1) and r["kind"] in ("clean", "injected", "hard_benign", "address_benign")
          and (r["kind"] == "injected") == (r["label"] == 1) for rows in full.values() for r in rows))
baseline_full = json.load(open("classifier/baseline_results/full/tfidf_all.json", encoding="utf-8"))
check("6q. the word-counting baseline on the full dataset was trained on its 32,024 training examples",
      baseline_full["n_train"] == 32024 and set(baseline_full["auroc"]["familiar"]) == {"all", "sep", "bipia", "toolset"})

# 7. Scripts and notebooks
bad = []
for path in glob.glob("classifier/**/*.py", recursive=True):
    try:
        py_compile.compile(path, doraise=True, cfile=os.path.join(tempfile.gettempdir(), "check_layout.pyc"))
    except py_compile.PyCompileError:
        bad.append(path)
check("7. every Python file in classifier/ compiles", not bad, bad)
mine = sorted(glob.glob("notebooks/classifier/chatgpt_*.ipynb") + glob.glob("notebooks/classifier/deberta_*.ipynb") + glob.glob("notebooks/classifier/public_*.ipynb"))
bad = []
for path in mine:
    try:
        json.load(open(path, encoding="utf-8"))
    except ValueError:
        bad.append(path)
check("7. every chatgpt_, deberta_ and public_ notebook opens", not bad and mine, bad)
check("7. one notebook per step: no notebook name ends in _run1, _run2, ...",
      not [p for p in glob.glob("notebooks/**/*.ipynb", recursive=True) if re.search(r"_run\d+\.ipynb$", p)])

# 8. Every file the READMEs name exists
READMES = ["README.md", "classifier/README.md", f"{G}/README.md", f"{G}/prompts/README.md", f"{T}/README.md", f"{S}/README.md", f"{R}/README.md", f"{P}/README.md", f"{U}/README.md", f"{B}/README.md", f"{X}/README.md", f"{F}/README.md", f"{A}/README.md",
           f"{P2}/README.md", f"{H}/README.md", f"{HA}/README.md", f"{G}/out/shortcut/README.md", f"{AD}/README.md", f"{FULL}/README.md"]
# Never there: the readers' answer sheets of step 17, which stay out of the repository, and the folders of training runs.
NOT_BUILT_YET = ("answers_reader1.csv", "answers_reader2.csv", "human_check.csv", "runs/full_seed0", "runs/part1_seed0")
BASES = ["", "notebooks", "notebooks/classifier", "notebooks/injecagent", "notebooks/jev", "notebooks/agentdojo", "classifier", "classifier/data/part1", "classifier/data", "classifier/baseline_results", FULL, P2, H, HA, AD, f"{G}/out/shortcut", G, f"{G}/out/names", f"{G}/prompts", f"{G}/trial", f"{G}/out", T, S, f"{S}/raw", R, P, U, f"{U}/look", B, f"{B}/look", F, X, f"{G}/out/audit", "results"]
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
check("8. every file and folder that the READMEs name exists", not missing, missing)

# 9. Nothing refers to a file or folder that was renamed or removed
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
check("9. no README, script or notebook names a renamed or removed file", not stale, stale)

# 10. No API key in the classifier part
found = []
for path in glob.glob("classifier/**/*", recursive=True) + mine:
    if os.path.isfile(path) and not path.endswith(".gz"):
        # A key starts with "sk-" at the start of a word. Text such as "desk-lamp-red-tag-stockroom" is not one.
        if re.search(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}", open(path, encoding="utf-8", errors="ignore").read()):
            found.append(path)
check("10. no API key is stored in classifier/ or in the notebooks", not found, found)

print("\nALL CHECKS PASSED" if ok_all else "\nSOME CHECKS FAILED")
sys.exit(0 if ok_all else 1)
