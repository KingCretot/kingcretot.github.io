import json, re
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
def c(n): return f"{n:,}"
def nums(n): return list(dict.fromkeys([c(n), str(n)]))
def F(q, answers, why, no, hint=None, ph="Type a number", visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d
def M(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices) and no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    d = {"q": q, "choices": choices, "a": a, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d
def r10(n): return (n + 5) // 10 * 10
def r100(n): return (n + 50) // 100 * 100
def nl10(n): lo = n // 10 * 10; return {"kind": "numberline", "start": lo, "jump": 5, "jumps": 2}
def nl100(n): lo = n // 100 * 100; return {"kind": "numberline", "start": lo, "jump": 50, "jumps": 2}
def R10(n, q=None, visual=None, ph="Type a number"):
    lo = n // 10 * 10; hi = lo + 10; a = r10(n); o = n % 10
    if o == 5: why = f"{n} is in the middle of {lo} and {hi}. The middle goes <b>up</b>: <b>{a}</b>."
    else: why = f"{n} is between {lo} and {hi}. It is closer to <b>{a}</b>."
    return F(q or f"Round <b>{n}</b> to the nearest <b>10</b>. ____", nums(a), why,
             f"Which two tens is {n} between? Which one is closer?", f"The two tens are {lo} and {hi}. The middle is {lo+5}.", ph, visual)
def R100(n, q=None, visual=None, ph="Type a number"):
    lo = n // 100 * 100; hi = lo + 100; a = r100(n); o = n % 100
    if o == 50: why = f"{c(n)} is in the middle of {c(lo)} and {c(hi)}. The middle goes <b>up</b>: <b>{c(a)}</b>."
    else: why = f"{c(n)} is between {c(lo)} and {c(hi)}. The middle is {c(lo+50)}. {c(n)} is closer to <b>{c(a)}</b>."
    return F(q or f"Round <b>{c(n)}</b> to the nearest <b>100</b>. ____", nums(a), why,
             f"Which two hundreds is {c(n)} between? Which one is closer?", f"The two hundreds are {c(lo)} and {c(hi)}. The middle is {c(lo+50)}.", ph, visual)
PL = ["ones", "tens", "hundreds", "thousands"]
def cmpwhy(a, b):
    """why sentence for comparing a and b (a != b)"""
    big, small = max(a, b), min(a, b)
    sb, ss = str(big), str(small)
    if len(sb) != len(ss):
        return f"{c(big)} has {len(sb)} digits. {c(small)} has only {len(ss)}. So <b>{c(big)}</b> is greater."
    same = []
    for i, (x, y) in enumerate(zip(sb, ss)):
        p = PL[len(sb) - 1 - i]
        if x == y: same.append(p)
        else:
            pre = ("The " + " and ".join(same) + (" are" if len(same) > 1 or same[0].endswith("s") else " is") + " the same. ") if same else ""
            return f"{pre}Look at the {p}: {x} is more than {y}. So <b>{c(big)}</b> is greater."
def words(t):
    t = re.sub(r"<[^>]+>", " ", t); t = re.sub(r"[^\w\s',.$]", " ", t)
    return len([w for w in t.split() if re.search(r"[A-Za-z0-9]", w)])
def walk_text(o, acc, skip=("notes", "why", "no", "hint", "placeholder", "answers", "kind", "type")):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in skip: continue
            walk_text(v, acc, skip)
    elif isinstance(o, list):
        for v in o: walk_text(v, acc, skip)
    elif isinstance(o, str): acc.append(o)
    return acc
def audit(L, zoom=False):
    P = []
    for part, lim in (("slides", 40), ("practice", 40), ("packet", 40)):
        for t in walk_text(L[part], []):
            if words(t) > lim: P.append(f"{part}: {words(t)} words: {t[:70]}")
    for i, s in enumerate(L["teach"]["slides"], 1):
        for t in walk_text(s, []):
            if words(t) > 60: P.append(f"teach {i}: {words(t)} words: {t[:70]}")
            if zoom and re.search(r"\b(tap|type)\b", re.sub(r"<[^>]+>", "", t), re.I): P.append(f"teach {i} zoom says tap/type: {t[:70]}")
        if zoom:
            for it in s.get("items", []):
                if re.search(r"\b(tap|type)\b", it.get("placeholder", ""), re.I): P.append(f"teach {i} zoom placeholder")
    qs = []
    def allq(o):
        if isinstance(o, dict):
            if "q" in o: qs.append(o)
            for v in o.values(): allq(v)
        elif isinstance(o, list):
            for v in o: allq(v)
    allq(L)
    seen = {}
    for q in qs:
        k = re.sub(r"\W+", " ", re.sub(r"<[^>]+>", "", q["q"])).lower().strip()
        if k in seen: P.append("dup q: " + q["q"][:70])
        seen[k] = 1
    # plan
    refs = re.findall(r"Class slides? (\d+)(?:–(\d+))?", " ".join(p["do"] for p in L["teacher"]["plan"]))
    got = []
    for a, b in refs: got += list(range(int(a), int(b or a) + 1))
    if got != list(range(1, len(L["teach"]["slides"]) + 1)): P.append(f"plan slide refs {got} vs {len(L['teach']['slides'])}")
    # packet numbering vs key
    items = re.findall(r"^(\d+)\.", "\n".join(it.get("text", "") for pg in L["packet"]["pages"] for sec in pg for it in sec["items"]), re.M)
    keys = [k["item"] for k in L["teacher"]["packet_key"]]
    if items != keys: P.append(f"packet items {items} vs key {keys}")
    txt = " ".join(walk_text(L, [], skip=()))
    for bad in ("sister", "student", "Bailey", "Amy", "Liz", "Ellie", "Marion", "dyslex", "diagnos", "disab", "struggl", "—"):
        if re.search(bad, txt): P.append("contains " + bad)
    return P, qs
def save(L, zoom=False):
    P, qs = audit(L, zoom)
    fn = f"{OUT}bristol_L{L['n']}.json"
    json.dump(L, open(fn, "w"), ensure_ascii=False, indent=1)
    print(fn, "teach", len(L["teach"]["slides"]), "slides", len(L["slides"]), "practice", len(L["practice"]["questions"]), "qs", len(qs))
    for p in P: print("  !!", p)
    return qs
