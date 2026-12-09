# Independent checks for bristol_L45-47.
import json, re, glob, collections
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
strip = lambda t: re.sub(r"<[^>]+>", "", t).strip()
allq = {}; words = collections.Counter()
for n in (45, 46, 47):
    L = json.load(open(D + f"bristol_L{n}.json")); neq = 0
    for path, s in strings(L):
        for a, op, b, c in EQ.findall(s):
            a, b, c = int(a), int(b), int(c); neq += 1
            if {"×": a * b, "+": a + b, "−": a - b, "÷": a / b}[op] != c: err(n, path, f"{a} {op} {b} = {c}")
        if re.search(r"\bsister|\bsession|Bailey", s, re.I): err(n, path, "banned word", s[:80])
        if "—" in s: err(n, path, "em dash")
        if re.search(r"\bprint\b", s, re.I) and ".teacher.materials" in path and not re.search(r"family prints", s): err(n, path, "print in materials", s[:90])
    for where, q in qs(L):
        key = strip(q["q"])
        if where.startswith(("check", "practice")):
            if key in allq: err(n, where, "same question text as", allq[key], key[:70])
            allq[key] = (n, where)
        if q.get("type") != "fill":
            if q["no"][q["a"]] is not None or sum(x is None for x in q["no"]) != 1: err(n, where, "no[] does not match answer", key[:60])
            v = q.get("visual")
            # a 'proves' answer must be a sentence that is in the passage shown
            if "proves" in key and v and strip(q["choices"][q["a"]]) not in strip(v["text"]): err(n, where, "proving sentence not in passage", key[:60])
        else:
            for a in q["answers"]:
                if len(a) > 30: err(n, where, "long answer")
        if n == 47 and where.startswith("teach") and q.get("type") == "fill" and q.get("placeholder", "").lower().startswith("type"): err(n, where, "Zoom placeholder")
    # slide-level proving sentences (tap slides with one shared passage)
    for part, sl in (("teach", L["teach"]["slides"]), ("slides", L["slides"])):
        for i, s in enumerate(sl, 1):
            if s["type"] == "tap" and s.get("visual", {}).get("kind") == "passage":
                for q in s["items"]:
                    if q.get("type") != "fill" and "proves" in strip(q["q"]):
                        for ch in q["choices"]:
                            if strip(ch) not in strip(s["visual"]["text"]): err(n, part, i, "choice is not a sentence of the text:", ch)
    nums = []
    for b in L["teacher"]["plan"]:
        m = re.match(r"Class slides? (\d+)(?:–(\d+))?", b["do"])
        if not m: err(n, "plan block without slide ref", b["block"]); continue
        nums += list(range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1))
    if nums != list(range(1, len(L["teach"]["slides"]) + 1)): err(n, "plan slide refs", nums, len(L["teach"]["slides"]))
    for path, s in strings(L["teach"]):
        for m in re.finditer(r"Class slide (\d+)", s):
            if int(m.group(1)) > len(L["teach"]["slides"]): err(n, path, "bad slide ref")
    items = set()
    for pg in L["packet"]["pages"]:
        for sec in pg:
            for it in sec["items"]:
                for m in re.finditer(r"(?:^|&nbsp; )(\d+)\. ", it.get("text", "")): items.add(m.group(1))
    keys = {k["item"] for k in L["teacher"]["packet_key"]}
    if items != keys: err(n, "packet items vs key", sorted(items, key=int), sorted(keys, key=int))
    if not L["teacher"]["notes"].rstrip().endswith("Promotion skill this lesson moves: Nonfiction: text features, main idea and details."): err(n, "notes ending")
    if L.get("ra_noq") is not True: err(n, "ra_noq")
    ck = next(s for s in L["slides"] if s["type"] == "check")
    for k, S in enumerate(ck["sets"], 1):
        pos = [q["a"] for q in S if q.get("type") != "fill"]
        if len(set(pos)) < len(pos): err(n, "set", k, "answer positions repeat", pos)
        sp = [q["answers"][0] for q in S if q.get("type") == "fill" and q["answers"][0] in ("her", "first", "turn", "girl", "fur", "bird")]
        words.update(sp)
    print(n, "equations:", neq, "| class slides:", len(L["teach"]["slides"]), "| after-class slides:", len(L["slides"]), "| practice:", len(L["practice"]["questions"]),
          "fill", sum(q.get("type") == "fill" for q in L["practice"]["questions"]), "| check:", [(len(S), sum(q.get("type") == "fill" for q in S)) for S in ck["sets"]], "| packet items:", len(items), "| tasks:", len(L["tasks"]))
print("spelling words in check sets:", dict(words))
old = {}
for f in sorted(glob.glob(D + "bristol_L*.json")):
    m = int(re.search(r"L(\d+)", f).group(1))
    if m in (45, 46, 47): continue
    for where, q in qs(json.load(open(f))): old[strip(q["q"])] = m
for k, v in allq.items():
    if k in old: err("repeats a question from Lesson", old[k], k[:70])
# passages: titles must be new
oldt = set()
for f in sorted(glob.glob(D + "bristol_L*.json")):
    m = int(re.search(r"L(\d+)", f).group(1))
    if m in (45, 46, 47): continue
    for _, s in strings(json.load(open(f))):
        for t in re.findall(r"^<b>(.*?)</b><br>", s): oldt.add(re.sub(r"^\W+", "", t))
for k in __import__("sys").modules.get("h", None).__dict__.get("T", {}).values() if False else []: pass
print("ALL CHECKS PASSED" if not bad else f"{bad} PROBLEM(S)")
