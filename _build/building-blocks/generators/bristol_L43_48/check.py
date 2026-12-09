# Independent checks for my lessons: python3 check.py 43 [44 48]
import json, re, glob, sys
D = '/home/claude/bb-src/_build/building-blocks/data/'
ZOOM = {44}; MINE = [int(x) for x in sys.argv[1:]]
bad = 0
def err(*a):
    global bad; bad += 1; print("PROBLEM:", *a)
def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, list):
        for i, x in enumerate(o): yield from strings(x, f"{path}[{i}]")
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, f"{path}.{k}")
EQ = re.compile(r"(?<![\d$_,])(?<!= )(?<![×+−÷] )(\d+) ([×+−÷]) (\d+) = (\d+)(?! [×+−÷])")
def qs(L):
    for part, sl in (("teach", L["teach"]["slides"]), ("slides", L["slides"])):
        for i, s in enumerate(sl, 1):
            for q in s.get("items", []) if s["type"] in ("tap", "recall") else []: yield f"{part}{i}", q
            if s["type"] == "check":
                for k, S in enumerate(s["sets"], 1):
                    for q in S: yield f"check{k}", q
    for q in L["practice"]["questions"]: yield "practice", q
strip = lambda t: re.sub(r"<[^>]+>", "", t).strip()
allq = {}
for n in MINE:
    L = json.load(open(D + f"bristol_L{n}.json")); neq = 0
    for path, s in strings(L):
        for a, op, b, c in EQ.findall(s):
            a, b, c = int(a), int(b), int(c); neq += 1
            if {"×": a * b, "+": a + b, "−": a - b, "÷": a / b}[op] != c:
                if ".choices" in path or ".watch" in path or "not right" in s: continue
                err(n, path, f"{a} {op} {b} = {c}", s[:80])
        if re.search(r"\bsister|\bsession|\bBailey", s, re.I): err(n, path, "banned word", s[:80])
        if "—" in s: err(n, path, "em dash")
    if n in ZOOM:
        for i, s in enumerate(L["teach"]["slides"], 1):
            for path, t in strings({k: v for k, v in s.items() if k not in ("notes", "type")}):
                if path.endswith((".type", ".kind", ".placeholder")): continue
                if re.search(r"\b(tap|taps|tapping|type|types|typing|click)\b", t, re.I): err(n, "zoom class slide", i, path, t[:90])
    for where, q in qs(L):
        key = strip(q["q"]) + "|" + strip(json.dumps(q.get("visual", ""), ensure_ascii=False))[:60]
        if where.startswith(("check", "practice")):
            if key in allq: err(n, where, "same question as", allq[key], key[:70])
            allq[key] = (n, where)
        if q.get("type") != "fill":
            if q["no"][q["a"]] is not None or sum(x is None for x in q["no"]) != 1: err(n, where, "no[] does not match answer", key[:60])
        else:
            for a in q["answers"]:
                if a != a.strip(): err(n, where, "answer space")
    nums = []
    for b in L["teacher"]["plan"]:
        m = re.match(r"Class slides? (\d+)(?:–(\d+))?", b["do"])
        if not m: err(n, "plan block without slide ref", b["block"]); continue
        nums += list(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
    if nums != list(range(1, len(L["teach"]["slides"]) + 1)): err(n, "plan slide refs", nums, len(L["teach"]["slides"]))
    for path, s in strings(L["teach"]):                       # "Class slide N" mentions inside notes must exist
        for m in re.finditer(r"Class slides? (\d+)", s):
            if int(m.group(1)) > len(L["teach"]["slides"]): err(n, path, "slide ref too big")
    items = set()
    for pg in L["packet"]["pages"]:
        for sec in pg:
            for it in sec["items"]:
                for m in re.finditer(r"(?:^|&nbsp; ?)(\d+)\. ", it.get("text", "")): items.add(m.group(1))
    keys = {k["item"] for k in L["teacher"]["packet_key"]}
    if items != keys: err(n, "packet items vs key", sorted(items, key=int), sorted(keys, key=int))
    if "Promotion skill this lesson moves:" not in L["teacher"]["notes"][-300:]: err(n, "notes ending")
    if L.get("ra_noq") is not True: err(n, "ra_noq")
    ck = next(s for s in L["slides"] if s["type"] == "check")
    for k, S in enumerate(ck["sets"], 1):
        pos = [q["a"] for q in S if q.get("type") != "fill"]
        print("   set", k, "fill", sum(q.get("type") == "fill" for q in S), "mc positions", pos)
    print(n, "equations checked:", neq, "| class slides:", len(L["teach"]["slides"]), "| after-class slides:", len(L["slides"]),
          "| practice:", len(L["practice"]["questions"]), "fill", sum(q.get("type") == "fill" for q in L["practice"]["questions"]), "| packet items:", len(items), "| tasks:", len(L["tasks"]))
old = {}
for f in sorted(glob.glob(D + "bristol_L*.json")):
    m = int(re.search(r"L(\d+)", f).group(1))
    if m in MINE: continue
    for where, q in qs(json.load(open(f))): old[strip(q["q"])] = m
for k, v in allq.items():
    if k.split("|")[0] in old and len(k.split("|")[0]) > 25: err("repeats a question from Lesson", old[k.split("|")[0]], v, k[:80])
print("ALL CHECKS PASSED" if not bad else f"{bad} PROBLEM(S)")
