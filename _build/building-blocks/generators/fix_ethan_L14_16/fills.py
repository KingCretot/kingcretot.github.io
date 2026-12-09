import json, sys, re
def qs(L):
    for where, sl in (("T", L["teach"]["slides"]), ("S", L["slides"])):
        for i, s in enumerate(sl):
            for j, q in enumerate(s.get("items") or []): yield f"{where}[{i}].i[{j}]", q
            for k, st in enumerate(s.get("sets") or []):
                for j, q in enumerate(st): yield f"{where}[{i}].set{k}[{j}]", q
    for j, q in enumerate(L["practice"]["questions"]): yield f"P[{j}]", q
def clean(s): return re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ")
for p in sys.argv[1:]:
    L = json.load(open(p)); print("==", p)
    for w, q in qs(L):
        if q.get("type") == "fill":
            a0 = q["answers"][0]; why = clean(q["why"]).lower().replace(",", "")
            flag = "" if a0.lower().replace(",", "") in why else "  <<< ans not in why"
            print(w, "|", clean(q["q"])[:230], "=>", q["answers"], flag)
            if flag: print("      why:", clean(q["why"]))
