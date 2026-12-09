# Independent checks for bristol_L37-39: math in every string, Zoom wording, duplicates, plan/slide references, packet keys.
import json, re, glob, os, html
D = '/home/claude/bb-src/_build/building-blocks/data/'
bad = 0
def err(*a):
    global bad; bad += 1; print("PROBLEM:", *a)
def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, list):
        for i, x in enumerate(o): yield from strings(x, f"{path}[{i}]")
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, f"{path}.{k}")
EQ = re.compile(r"(?<![\d$_])(\d+) ([×+−÷]) (\d+) = (\d+)")
def qs(L):
    for part, sl in (("teach", L["teach"]["slides"]), ("slides", L["slides"])):
        for i, s in enumerate(sl, 1):
            for q in s.get("items", []) if s["type"] in ("tap", "recall") else []: yield f"{part}{i}", q
            if s["type"] == "check":
                for k, S in enumerate(s["sets"], 1):
                    for q in S: yield f"check{k}", q
    for q in L["practice"]["questions"]: yield "practice", q
allq = {}
for n in (40, 41, 42):
    L = json.load(open(D + f"bristol_L{n}.json")); neq = 0
    for path, s in strings(L):
        for a, op, b, c in EQ.findall(s):
            a, b, c = int(a), int(b), int(c); neq += 1
            r = {"×": a * b, "+": a + b, "−": a - b, "÷": a / b}[op]
            if r != c: err(n, path, f"{a} {op} {b} = {c}")
        if re.search(r"\bsister|\bJanuary|\bFebruary|\bMarch \d|\bsession", s, re.I): err(n, path, "banned word", s[:80])
        if "—" in s: err(n, path, "em dash")
    # Zoom wording: Lesson 38 class slides, student-facing text only
    if n == 41:
        for i, s in enumerate(L["teach"]["slides"], 1):
            for path, t in strings({k: v for k, v in s.items() if k not in ("notes", "type")}):
                if path.endswith(".type") or path.endswith(".kind"): continue
                if re.search(r"\b(tap|taps|tapping|type|types|typing|click)\b", t, re.I): err(41, "class slide", i, path, t[:90])
    # questions: answers, duplicates, positions
    for where, q in qs(L):
        key = re.sub(r"<[^>]+>", "", q["q"]).strip()
        if where.startswith(("check", "practice")):
            if key in allq: err(n, where, "same question text as", allq[key], key[:70])
            allq[key] = (n, where)
        if q.get("type") != "fill":
            if q["no"][q["a"]] is not None or sum(x is None for x in q["no"]) != 1: err(n, where, "no[] does not match answer", key[:60])
    # plan covers every class slide once, in order
    nums = []
    for b in L["teacher"]["plan"]:
        m = re.match(r"Class slides? (\d+)(?:–(\d+))?", b["do"])
        if not m: err(n, "plan block without slide ref", b["block"]); continue
        nums += list(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
    if nums != list(range(1, len(L["teach"]["slides"]) + 1)): err(n, "plan slide refs", nums, len(L["teach"]["slides"]))
    # packet: every numbered item has a key
    items = set()
    for pg in L["packet"]["pages"]:
        for sec in pg:
            for it in sec["items"]:
                for m in re.finditer(r"(?:^|&nbsp; )(\d+)\. ", it.get("text", "")): items.add(m.group(1))
    keys = {k["item"] for k in L["teacher"]["packet_key"]}
    if items != keys: err(n, "packet items vs key", sorted(items, key=int), sorted(keys, key=int))
    if not L["teacher"]["notes"].rstrip().endswith("Promotion skill this lesson moves: Write a paragraph that explains a topic."): err(n, "notes ending")
    if L.get("ra_noq") is not True: err(n, "ra_noq")
    ck = next(s for s in L["slides"] if s["type"] == "check")
    print(n, "equations checked:", neq, "| class slides:", len(L["teach"]["slides"]), "| after-class slides:", len(L["slides"]),
          "| practice:", len(L["practice"]["questions"]), "| check:", [len(S) for S in ck["sets"]], "| packet items:", len(items), "| tasks:", len(L["tasks"]))
# against her earlier lessons: no repeated check/practice question text
old = {}
for f in sorted(glob.glob(D + "bristol_L*.json")):
    m = int(re.search(r"L(\d+)", f).group(1))
    if m in (40, 41, 42): continue
    for where, q in qs(json.load(open(f))): old[re.sub(r"<[^>]+>", "", q["q"]).strip()] = m
for k, v in allq.items():
    if k in old: err("repeats a question from Lesson", old[k], k[:70])
print("ALL CHECKS PASSED" if not bad else f"{bad} PROBLEM(S)")
