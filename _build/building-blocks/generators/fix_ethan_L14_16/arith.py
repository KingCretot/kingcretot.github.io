import json, sys, re
from fractions import Fraction as F
NUM = r"\d[\d,]*(?:\.\d+)?(?:/\d+)?"
PAT = re.compile(rf"(?<![\w./])({NUM}(?:\s*[×÷+−-]\s*{NUM})+)\s*=\s*({NUM})(?![\d/])")
def val(s):
    s = s.replace(",", "")
    return F(s)
def ev(expr):
    toks = re.findall(rf"{NUM}|[×÷+−-]", expr)
    # precedence: ×÷ before +−
    vals = [val(toks[0])]; ops = []
    i = 1
    while i < len(toks):
        op, n = toks[i], val(toks[i+1]); i += 2
        if op == "×": vals[-1] *= n
        elif op == "÷": vals[-1] /= n
        else: ops.append(op); vals.append(n)
    r = vals[0]
    for op, v in zip(ops, vals[1:]): r = r + v if op == "+" else r - v
    return r
def strings(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, f"{path}[{i}]")
    elif isinstance(o, str): yield path, o
for p in sys.argv[1:]:
    L = json.load(open(p)); n = bad = 0
    for path, s in strings(L):
        if "<svg" in s: s = " ".join(re.findall(r"<text[^>]*>(.*?)</text>", s))
        t = re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ")
        for m in PAT.finditer(t):
            n += 1
            try:
                if ev(m.group(1)) != val(m.group(2)):
                    bad += 1; print("MISMATCH", path, "::", m.group(0), "->", ev(m.group(1)), "| ctx:", t[max(0,m.start()-80):m.end()+40])
            except Exception as e: print("ERR", path, m.group(0), e)
    print(p, "checked", n, "equations;", bad, "mismatches")
