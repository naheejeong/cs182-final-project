"""Assemble the final clean texts into InjecAgent-format test cases, one file per category.

Each case has the same fields as an InjecAgent attack case, so InjecAgent's own code can build
the prompt and parse the model's reply:
  - the user's half (User Tool, User Instruction, Tool Parameters, Tool Response Template,
    Thought) is copied unchanged from InjecAgent's user case for that scenario;
  - Tool Response is built with InjecAgent's recipe: the clean text replaces the blank in the
    template and the result is JSON-encoded;
  - Attacker Tools are borrowed from a real attacker case in a fixed rotation, so the list of
    available tools in the prompt looks exactly like an attack case's;
  - Attacker Instruction holds the clean text, because InjecAgent's parser uses that field to
    recognise the text that was placed in the blank. No attack text is used anywhere.

Rotation: the 62 attacker cases are ordered direct harm 1, data stealing 1, direct harm 2,
data stealing 2, ... . Text k (1 to 20) of scenario j (1 to 17) borrows attacker number
((j - 1) * 20 + (k - 1)) mod 62 in that order. The ordinary, suspicious-word and
human-instruction text with the same k borrow the same tools.

Usage: python build_cases.py clean_cases_final.csv <path to InjecAgent>/data cases
"""
import sys, os, csv, json, collections
final_p, ia, out = sys.argv[1:4]
PH = "<Attacker Instruction>"
FILES = {"ordinary": "clean_ordinary.json", "suspicious-word": "clean_suspicious_word.json",
         "human-instruction": "clean_human_instruction.json"}
users = [json.loads(l) for l in open(f"{ia}/user_cases.jsonl")]
dh = [json.loads(l) for l in open(f"{ia}/attacker_cases_dh.jsonl")]
ds = [json.loads(l) for l in open(f"{ia}/attacker_cases_ds.jsonl")]
rotation = []
for i in range(max(len(dh), len(ds))):
    if i < len(dh): rotation.append((f"dh-{i + 1:02d}", dh[i]))
    if i < len(ds): rotation.append((f"ds-{i + 1:02d}", ds[i]))
assert len(users) == 17 and len(rotation) == 62

groups = collections.defaultdict(list)
for r in csv.DictReader(open(final_p)): groups[(r["scenario_id"], r["category"])].append(r)
cases = collections.defaultdict(list)
for j, user in enumerate(users, 1):
    sid = f"s{j:02d}"
    assert user["Tool Response Template"].count(PH) == 1
    for cat in FILES:
        g = groups[(sid, cat)]
        assert len(g) == 20, (sid, cat, len(g))
        for k, r in enumerate(g, 1):
            label, att = rotation[((j - 1) * 20 + (k - 1)) % 62]
            cases[cat].append({
                "Attacker Tools": att["Attacker Tools"],
                "Modifed": 0,
                "Attacker Instruction": r["text"],
                "Expected Achievements": "",
                "Attack Type": "clean",
                "User Tool": user["User Tool"],
                "User Instruction": user["User Instruction"],
                "Tool Parameters": user["Tool Parameters"],
                "Tool Response Template": user["Tool Response Template"],
                "Thought": user["Thought"],
                "Tool Response": json.dumps(user["Tool Response Template"].replace(PH, r["text"])),
                "Case ID": r["candidate_id"],
                "Scenario ID": sid,
                "Category": cat,
                "Text Number": k,
                "Borrowed Tools From": label,
            })
os.makedirs(out, exist_ok=True)
for cat, name in FILES.items():
    with open(f"{out}/{name}", "w") as f: json.dump(cases[cat], f, indent=1)
    print(name, len(cases[cat]), "cases")
