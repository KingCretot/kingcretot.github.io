# independent arithmetic check of every equation in the three lesson files
import json, re, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EQ = re.compile(r"(\d+) ([×÷+−]) (\d+) = (\d+)")
OP = {"×": lambda a, b: a * b, "÷": lambda a, b: a / b, "+": lambda a, b: a + b, "−": lambda a, b: a - b}
def true(m): a, o, b, c = m; return OP[o](int(a), int(b)) == int(c)
def qs(L):
    for part, sl in (("teach", L["teach"]["slides"]), ("slides", L["slides"])):
        for s in sl:
            for q in s.get("items", []) if s["type"] in ("tap", "recall") else []: yield part, q
            for S in s.get("sets", []):
                for q in S: yield "check", q
    for q in L["practice"]["questions"]: yield "practice", q
for n in (34, 35, 36):
    L = json.load(open(os.path.join(ROOT, "data", f"bristol_L{n}.json"))); bad = 0; cnt = 0; truewrong = []
    for part, q in qs(L):
        for m in EQ.findall(q["why"]):
            cnt += 1
            if not true(m): bad += 1; print("FALSE in why:", part, q["q"][:50], m)
        if q.get("type") == "fill":
            m = re.search(r"(\d+) ([×÷+−]) (\d+) = ____", re.sub(r"<[^>]+>", "", q["q"]))
            if m:
                cnt += 1; v = OP[m.group(2)](int(m.group(1)), int(m.group(3)))
                if str(int(v)) != q["answers"][0]: bad += 1; print("FILL MISMATCH", q["q"], q["answers"])
            for pat, f in ((r"____ × (\d+) = (\d+)", lambda a, b: b / a), (r"(\d+) × ____ = (\d+)", lambda a, b: b / a), (r"____ ÷ (\d+) = (\d+)", lambda a, b: a * b), (r"(\d+) ÷ ____ = (\d+)", lambda a, b: a / b)):
                m = re.search(pat, q["q"])
                if m:
                    cnt += 1
                    if str(int(f(int(m.group(1)), int(m.group(2))))) != q["answers"][0]: bad += 1; print("MISSING MISMATCH", q["q"], q["answers"])
        else:
            wrongpick = any(w in q["q"] for w in ("<b>wrong</b>", "<b>not</b>"))
            for i, c in enumerate(q["choices"]):
                for m in EQ.findall(c):
                    cnt += 1
                    if i == q["a"] and true(m) == wrongpick and "<b>not</b>" not in q["q"]: bad += 1; print("RIGHT CHOICE truth problem:", q["q"][:60], c)
                    if i != q["a"] and true(m) and not wrongpick: truewrong.append((q["q"][:60], c))
    for sl in L["teach"]["slides"] + L["slides"]:
        for st in sl.get("steps", []) if sl["type"] == "learn" else []:
            for m in EQ.findall(st["text"]):
                cnt += 1
                if not true(m): bad += 1; print("FALSE in learn step", st["text"])
        for it in sl.get("items", []) if sl["type"] == "sort" else []:
            for m in EQ.findall(it["text"]):
                cnt += 1
                if not true(m): bad += 1; print("FALSE in sort", it["text"])
    for k in L["teacher"]["packet_key"]:
        for m in EQ.findall(k["answer"]):
            cnt += 1
            if not true(m): bad += 1; print("FALSE in key", k)
    txt = json.dumps(L["teacher"], ensure_ascii=False) + json.dumps([s["notes"] for s in L["teach"]["slides"]], ensure_ascii=False)
    for m in EQ.findall(txt):
        cnt += 1
        if not true(m): print("  (teacher text has a false equation, check it is a named mistake):", m)
    print(f"L{n}: {cnt} equations checked, {bad} problems; wrong choices that are true equations (must be 'true but not the answer'):")
    for t in truewrong: print("    ", t)
