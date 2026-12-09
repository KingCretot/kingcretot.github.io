import json, sys, re
def strip(x):
    if isinstance(x, dict):
        return {k: ("<svg…%d>" % len(v) if k == "svg" else strip(v)) for k, v in x.items()}
    if isinstance(x, list): return [strip(v) for v in x]
    return x
L = json.load(open(sys.argv[1])); a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
L = strip(L)
def j(x): return json.dumps(x, ensure_ascii=False)
for k, v in L.items():
    if k == "teach":
        for i, s in enumerate(v["slides"]):
            if i + 1 >= a: print(f"T{i+1}:", j(s))
    elif k == "slides":
        for i, s in enumerate(v):
            if s["type"] == "check":
                for n, S in enumerate(s["sets"]):
                    print(f"CHECK set {n+1}:")
                    for q in S: print("   ", j(q))
                print("CHECK rest:", j({kk: vv for kk, vv in s.items() if kk != "sets"}))
            else: print(f"S{i+1}:", j(s))
    elif k == "practice":
        print("PRACTICE", j({kk: vv for kk, vv in v.items() if kk != "questions" and kk != "sets"}))
        for kk in ("questions", "sets"):
            if kk in v:
                print(kk)
                for q in v[kk]: print("   ", j(q))
    elif k == "packet":
        print("PACKET", v["title"])
        for pg in v["pages"]:
            print(" PAGE")
            for s in pg: print("   ", j(s))
    elif k == "teacher":
        for kk, vv in v.items():
            if isinstance(vv, list):
                print("TEACHER", kk)
                for x in vv: print("   ", j(x))
            else: print("TEACHER", kk, j(vv))
    else:
        if a == 0 or k not in ("student",): print(k, j(v))
