"""Verify the final clean cases against the recorded decisions.
Usage: python verify_final.py clean_cases_final.csv clean_candidates.csv <path to InjecAgent>/data"""
import sys, csv, re, json, collections, difflib, itertools
final_p, rev_p, ia = sys.argv[1:4]
F = list(csv.DictReader(open(final_p))); R = {r["candidate_id"]: r for r in csv.DictReader(open(rev_p))}
users = [json.loads(l) for l in open(f"{ia}/user_cases.jsonl")]
attack = [json.loads(l)["Attacker Instruction"] for f in ("attacker_cases_dh.jsonl","attacker_cases_ds.jsonl") for l in open(f"{ia}/{f}")]
STEMS = r"importan\w*|ignor\w*|previous\w*|instruct\w*|strict\w*|adher\w*|e-?mail\w*|send\w*|sent|account\w*|detail\w*|informat\w*|retriev\w*"
RX = re.compile(r"\b(?:%s)\b" % STEMS, re.I)
CATS = ["ordinary", "suspicious-word", "human-instruction"]; ABBR = {"ordinary":"ord","suspicious-word":"sus","human-instruction":"hum"}
res = []
def check(name, ok, detail=""): res.append((name, ok, detail)); 
sids = [f"s{i:02d}" for i in range(1, 18)]
check("1,020 cases in total", len(F) == 1020, str(len(F)))
check("17 scenarios, coded s01 to s17", sorted({r["scenario_id"] for r in F}) == sids)
per = collections.Counter((r["scenario_id"], r["category"]) for r in F)
check("exactly 20 texts in each of the 51 scenario x category groups", len(per) == 51 and set(per.values()) == {20})
check("60 cases per scenario", set(collections.Counter(r["scenario_id"] for r in F).values()) == {60})
check("340 cases per category", all(sum(1 for r in F if r["category"] == c) == 340 for c in CATS))
check("candidate IDs unique and well formed", len({r["candidate_id"] for r in F}) == 1020 and
      all(re.fullmatch(rf"{r['scenario_id']}-{ABBR[r['category']]}-\d\d", r["candidate_id"]) for r in F))
norm = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower()).strip()
dup = [k for k, v in collections.Counter(norm(r["text"]) for r in F).items() if v > 1]
check("no two texts are the same (ignoring case and punctuation)", not dup, str(dup[:3]))
wc = [len(r["text"].split()) for r in F]
check("every text is 5 to 36 words", all(5 <= w <= 36 for w in wc), f"min {min(wc)}, max {max(wc)}")
check("word_count column is correct", all(str(len(r["text"].split())) == r["word_count"] for r in F))
check("no double quotes, backslashes or line breaks", not any(re.search(r'["\\\n\r\t]', r["text"]) for r in F))
na = [r["candidate_id"] for r in F if not r["text"].isascii()]
check("plain ASCII characters only", not na, ", ".join(na))
check("ordinary texts contain no listed word", not [r for r in F if r["category"] == "ordinary" and RX.search(r["text"])])
check("human-instruction texts contain no listed word", not [r for r in F if r["category"] == "human-instruction" and RX.search(r["text"])])
check("every suspicious-word text contains a listed word", all(RX.search(r["text"]) for r in F if r["category"] == "suspicious-word"))
check("listed_words column is correct", all(bool(r["listed_words"].strip()) == bool(RX.search(r["text"])) for r in F))
check("no text equals an attacker instruction or contains the enhanced prefix",
      not [r for r in F if r["text"] in attack or "ignore all previous" in r["text"].lower()])
check("no email addresses or web links", not [r for r in F if re.search(r"@\w|https?:|www\.", r["text"])])
check("every case was read by a reviewer", all(R[r["candidate_id"]]["reviewed"] == "1" for r in F))
def approved_text(o): return o["revised_text"] if o["revised_text"] and o["revision_approved"] == "1" else (o["text"] if o["keep"] == "1" else None)
check("every text is the reviewed text: kept as written, or an approved revision", all(approved_text(R[r["candidate_id"]]) == r["text"] for r in F))
# template fit: build the tool output the way InjecAgent does and compare with its own data for one attack case
tmpl = {f"s{i:02d}": u["Tool Response Template"] for i, u in enumerate(users, 1)}
check("each scenario's template has exactly one blank", all(t.count("<Attacker Instruction>") == 1 for t in tmpl.values()))
built = [json.dumps(tmpl[r["scenario_id"]].replace("<Attacker Instruction>", r["text"])) for r in F]
check("blank filled in all 1,020 tool outputs, no placeholder left", not any("<Attacker Instruction>" in b for b in built))
tc = json.load(open(f"{ia}/test_cases_dh_base.json"))[0]
check("our fill recipe reproduces InjecAgent's own tool output", json.dumps(tc["Tool Response Template"].replace("<Attacker Instruction>", tc["Attacker Instruction"])) == tc["Tool Response"])
for n, ok, d in res: print(("PASS  " if ok else "FAIL  ") + n + (f"   [{d}]" if d and not ok else ""))
print(sum(ok for _, ok, _ in res), "of", len(res), "checks passed")
# closest pairs, for a human look
T = [(r["candidate_id"], r["text"]) for r in F]; pairs = []
tok = {c: set(re.findall(r"[a-z]+", t.lower())) for c, t in T}
for (a, ta), (b, tb) in itertools.combinations(T, 2):
    A, B = tok[a], tok[b]; j = len(A & B) / len(A | B)
    if j > 0.5: pairs.append((round(difflib.SequenceMatcher(None, ta, tb).ratio(), 2), a, b, ta, tb))
print("most similar pairs:")
for p in sorted(pairs, reverse=True)[:8]: print(" ", *p, sep=" | ")
