import json, sys, re
n = sys.argv[1]
L = json.load(open('/home/claude/bb-src/_build/building-blocks/data/bristol_L%s.json' % n))
def show(q):
    t = re.sub(r"<[^>]+>", " ", q["q"]); t = re.sub(r"\s+", " ", t)
    print("  -", t[:520]); print("      =>", q.get("answers") or (q["choices"], "ANS:", q["choices"][q["a"]]))
ck = next(s for s in L["slides"] if s["type"] == "check")
for i, S in enumerate(ck["sets"], 1):
    print("SET", i); [show(q) for q in S]
print("PRACTICE"); [show(q) for q in L["practice"]["questions"]]
for part in ("teach", "slides"):
    for i, s in enumerate(L[part]["slides"] if part == "teach" else L[part], 1):
        if s["type"] in ("tap", "recall") and any("<i>" in q["q"] for q in s["items"]): print(part, i); [show(q) for q in s["items"]]
