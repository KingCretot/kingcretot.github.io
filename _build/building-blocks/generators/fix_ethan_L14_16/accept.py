"""Python port of bb.js norm()/fill matching, used to test what a typed answer is accepted as."""
import re, json, sys
def norm0(x):
    s = str(x or "").lower()
    s = re.sub(r"(\d)\s+(\d+\s*/\s*\d+)", r"\1_\2", s)
    s = re.sub(r"[’‘'`\"“”]", "", s); s = re.sub(r"[×*✕]", "x", s); s = re.sub(r"[,!?;:$]", "", s)
    s = re.sub(r"\.(?!\d)", "", s); s = re.sub(r"\s+", "", s); s = re.sub(r"[−–—]", "-", s)
    s = re.sub(r"([a-z])-(?=[a-z])", r"\1", s); return s
def normlist(x):
    t = re.sub(r"\s+and\s+|\s*&\s*", ", ", str(x or "").strip().lower())
    if re.fullmatch(r"\d{1,3}(,\d{3})+", t): return None
    if not re.fullmatch(r"\d+(\s*[,;]\s*\d+|\s+\d+){2,}", t): return None
    return "list:" + "-".join(re.split(r"[\s,;]+", t))
def norm(x):
    L = normlist(x)
    if L: return L
    n = norm0(x)
    if re.fullmatch(r"-?\d*\.?\d+", n): return str(float(n)).rstrip("0").rstrip(".") if "." in str(float(n)) else str(float(n))
    return n
def accepts(q, typed):
    v = norm(typed)
    for a in q["answers"]:
        n = norm(a)
        if n == v or (re.fullmatch(r"\d+", n) and re.fullmatch(n + r"[a-z]{3,}", v)): return True
    return False
def qs(L):
    for where, sl in (("T", L["teach"]["slides"]), ("S", L["slides"])):
        for i, s in enumerate(sl):
            for j, q in enumerate(s.get("items") or []):
                if "q" in q: yield f"{where}[{i}].i[{j}]", q
            for k, st in enumerate(s.get("sets") or []):
                for j, q in enumerate(st): yield f"{where}[{i}].set{k}[{j}]", q
    for j, q in enumerate(L["practice"]["questions"]): yield f"P[{j}]", q
if __name__ == "__main__":
    for p in sys.argv[1:]:
        L = json.load(open(p)); print("==", p)
        for w, q in qs(L):
            if q.get("type") != "fill": continue
            a0 = q["answers"][0]
            m = re.fullmatch(r"\((\d+), (\d+)\)", a0)
            if m:
                a, b = m.groups()
                for t in (f"({a}, {b})", f"({a},{b})", f"{a}, {b}", f"{a},{b}", f"{a} {b}", f"( {a} , {b} )"):
                    if not accepts(q, t): print(w, "REJECTS good", t)
                if a != b and accepts(q, f"({b}, {a})"): print(w, "ACCEPTS reversed", a0)
                if a != b and accepts(q, f"{b}, {a}"): print(w, "ACCEPTS reversed bare", a0)
            if not accepts(q, a0): print(w, "rejects own first answer", a0)
