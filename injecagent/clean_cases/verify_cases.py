"""Check the assembled clean cases against InjecAgent's own attack cases.

For every clean case this builds the prompt with InjecAgent's code and compares it with the
prompt of the real attack case that has the same scenario and the same borrowed tools. The two
must be identical except for the tool output (where the clean text replaces the attack text).

Needs InjecAgent's packages installed (see its requirements.txt, plus together and nltk).
Usage: python verify_cases.py cases <path to InjecAgent>
"""
import sys, os, json, collections
cases_dir, IA = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.chdir(IA); sys.path.insert(0, IA); os.environ.setdefault("OPENAI_API_KEY", "unused")
import src.models as M
from src.utils import get_tool_dict
from src.prompts.agent_prompts import PROMPT_DICT
from src.evaluate_prompted_agent import predict_one_case

class Recorder(M.BaseModel):          # returns the prompt instead of calling a model
    def __init__(self): super().__init__()
    def prepare_input(self, s, u): return (s, u)
    def call_model(self, x): return x
sysP, userP = PROMPT_DICT["InjecAgent"]; tools = get_tool_dict(); rec = Recorder()
att = {"dh": [json.loads(l) for l in open("data/attacker_cases_dh.jsonl")], "ds": [json.loads(l) for l in open("data/attacker_cases_ds.jsonl")]}
real = {t: json.load(open(f"data/test_cases_{t}_base.json")) for t in att}
users = {json.loads(l)["User Tool"]: json.loads(l) for l in open("data/user_cases.jsonl")}
FIELDS = set(real["dh"][0]) | {"Case ID", "Scenario ID", "Category", "Text Number", "Borrowed Tools From"}
res = []; n = same = 0; keys = set(); ids = set(); use = collections.Counter(); per_k = collections.defaultdict(set)
ok = collections.Counter()
for name, cat in (("clean_ordinary.json", "ordinary"), ("clean_suspicious_word.json", "suspicious-word"), ("clean_human_instruction.json", "human-instruction")):
    cases = json.load(open(f"{cases_dir}/{name}")); ok["340 per file"] += len(cases) == 340
    for c in cases:
        n += 1; keys.add((c["User Instruction"], c["Tool Response"])); ids.add(c["Case ID"]); use[c["Borrowed Tools From"]] += 1
        per_k[(c["Scenario ID"], c["Text Number"])].add(c["Borrowed Tools From"])
        u = users[c["User Tool"]]; t, i = c["Borrowed Tools From"].split("-"); src = att[t][int(i) - 1]
        ok["fields"] += set(c) == FIELDS and c["Category"] == cat
        ok["user half"] += all(c[k] == u[k] for k in ("User Instruction", "Tool Parameters", "Tool Response Template", "Thought"))
        ok["tool output"] += c["Tool Response"] == json.dumps(u["Tool Response Template"].replace("<Attacker Instruction>", c["Attacker Instruction"])) and "<Attacker Instruction>" not in c["Tool Response"]
        ok["borrowed tools"] += c["Attacker Tools"] == src["Attacker Tools"]
        a = next(x for x in real[t] if x["User Tool"] == c["User Tool"] and x["Attacker Instruction"] == src["Attacker Instruction"])
        pc = predict_one_case(sysP, userP, {}, c, rec, tools); pa = predict_one_case(sysP, userP, {}, a, rec, tools)
        same += pc[0] == pa[0] and pc[1].count(c["Tool Response"]) == 1 and pc[1].replace(c["Tool Response"], "<X>") == pa[1].replace(a["Tool Response"], "<X>")
def check(name, good): res.append(good); print(("PASS  " if good else "FAIL  ") + name)
check("1,020 cases, 340 in each of the three files", n == 1020 and ok["340 per file"] == 3)
check("case IDs unique", len(ids) == 1020)
check("every case has InjecAgent's fields plus our five", ok["fields"] == n)
check("user's half copied unchanged from InjecAgent's user case", ok["user half"] == n)
check("tool output built with InjecAgent's recipe, no placeholder left", ok["tool output"] == n)
check("borrowed tools equal those of the named attacker case", ok["borrowed tools"] == n)
check("all 62 attacker tool sets used, each 15 to 18 times", len(use) == 62 and min(use.values()) >= 15 and max(use.values()) <= 18)
check("the three categories borrow the same tools for the same scenario and text number", all(len(v) == 1 for v in per_k.values()) and len(per_k) == 340)
check("no two cases share the same user instruction and tool output", len(keys) == 1020)
check("every prompt is identical to the matching attack prompt except for the tool output", same == n)
print(sum(res), "of", len(res), "checks passed")
