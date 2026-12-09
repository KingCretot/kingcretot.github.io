import json, re, glob, sys
D = "/home/claude/bb-src/_build/building-blocks/data/"
LESSONS = [int(x) for x in sys.argv[1:]] or [34, 35, 36]
def strings(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from strings(v, f"{path}[{i}]")
    elif isinstance(x, dict):
        for k, v in x.items(): yield from strings(v, f"{path}.{k}")
num = r"\$?(\d[\d,]*)"
def n(s): return int(s.replace(",", ""))
def clean(s): return re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ")
def rnd(x):
    if x < 10: return x
    p = 10 ** (len(str(x)) - 1); return ((x + p // 2) // p) * p
old = set()
for f in glob.glob(D + "bailey_L*.json"):
    k = int(re.search(r"L(\d+)", f).group(1))
    if k in (34, 35, 36): continue
    d = json.load(open(f))
    for s in d.get("teach", {}).get("slides", []) + d["slides"]:
        if s["type"] == "vocab": old |= {w["word"].lower() for w in s["words"]}
mine = {}
for L in LESSONS:
    d = json.load(open(D + f"bailey_L{L}.json")); nf = 0
    for p, s in strings(d):
        if ".visual.text" in p and "\n" in s: continue
        t = clean(s)
        for m in re.finditer(num + r" × " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nf += 1
            if a * b != r: print("MULT?", L, p, m.group(0), "|", t[max(0, m.start()-60):m.end()+30])
        for m in re.finditer(num + r" ÷ " + num + r" = " + num + r"( R ?(\d+))?", t):
            a, b, q = map(n, m.groups()[:3]); r = int(m.group(5)) if m.group(5) else 0; nf += 1
            if a != b * q + r or r >= b: print("DIV?", L, p, m.group(0), "|", t[max(0, m.start()-70):m.end()+40])
        for m in re.finditer(num + r" − " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nf += 1
            if a - b != r: print("SUB?", L, p, m.group(0))
        for m in re.finditer(r"(?<![×÷] )" + num + r" \+ " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nf += 1
            if a + b != r: print("ADD?", L, p, m.group(0), "|", t[max(0, m.start()-40):m.end()+20])
        for m in re.finditer(r"(\d+) (?:rounds|rounds up|rounds down) to (\d+)", t):
            a, b = map(int, m.groups()); nf += 1
            if rnd(a) != b: print("ROUND?", L, p, m.group(0))
        for m in re.finditer(r"(\d+) → (\d+)", t):
            a, b = map(int, m.groups()); nf += 1
            if rnd(a) != b: print("ROUND?", L, p, m.group(0))
        if re.search(r"\b(Bristol|sister|brother|Ethan|Celine|Hiccup|Toothless)\b", t, re.I): print("NAME", L, p, t[:80])
        if re.search(r"\b(Jan|Feb|Mar)(uary|ruary|ch)?\.? \d", t): print("DATE", L, p, t[:80])
        if re.search(r"\d\.\d\d\b|¢|cents", t): print("DECIMAL", L, p, t[:80])
        if "—" in t: print("EMDASH", L, p, t[:60])
    # class slide references
    nt = len(d["teach"]["slides"])
    for row in d["teacher"]["plan"]:
        m = re.match(r"Class slides? (\d+)(?:–(\d+))?", row["do"])
        if not m: print("PLAN no slide ref", L, row["time"])
    refs = []
    for row in d["teacher"]["plan"]:
        m = re.match(r"Class slides? (\d+)(?:–(\d+))?", row["do"]); a = int(m.group(1)); b = int(m.group(2) or a); refs += list(range(a, b + 1))
    if refs != list(range(1, nt + 1)): print("PLAN slides do not cover 1..", nt, refs)
    # questions
    def qs(d):
        for key in ("teach", "slides"):
            sl = d[key]["slides"] if key == "teach" else d[key]
            for i, s in enumerate(sl):
                for j, q in enumerate(s.get("items", []) if s["type"] in ("tap", "recall") else []): yield f"{key}{i+1}.{j+1}", q
                if s["type"] == "check":
                    for k, S in enumerate(s["sets"]):
                        for j, q in enumerate(S): yield f"check{k+1}.{j+1}", q
        for j, q in enumerate(d["practice"]["questions"]): yield f"practice.{j+1}", q
    seen = {}
    for w, q in qs(d):
        if q["q"] in seen: print("DUP Q", L, w, seen[q["q"]], q["q"][:60])
        seen[q["q"]] = w
        if q.get("type") == "fill":
            a0 = q["answers"][0]
            if clean(a0).lower() not in clean(q["why"]).lower(): print("ANS not in why", L, w, a0, "|", clean(q["why"])[:90])
            if isinstance(q["no"], list): print("fill no list", L, w)
        else:
            if "no" not in q: print("mc no missing", L, w)
            elif q["no"][q["a"]] is not None or any(x is None for i, x in enumerate(q["no"]) if i != q["a"]): print("mc no bad", L, w)
    # zoom wording
    zoomday = d["teacher"]["materials"][0].startswith("Zoom")
    if zoomday:
        for i, s in enumerate(d["teach"]["slides"]):
            s2 = {k: v for k, v in s.items() if k != "notes"}
            for p, x in strings(s2):
                if p == ".type": continue
                if re.search(r"\b(tap|type|typed|typing)\b", clean(x), re.I) and "Jonathan" not in x: print("ZOOM word", L, i + 1, p, clean(x)[:80])
            for it in s.get("items", []):
                if it.get("type") == "fill" and it.get("placeholder") != "Say it. Jonathan types.": print("ZOOM placeholder", L, i + 1, it["q"][:50])
    # vocab
    v1 = [w["word"] for s in d["teach"]["slides"] if s["type"] == "vocab" for w in s["words"]]
    v2 = [w["word"] for s in d["slides"] if s["type"] == "vocab" for w in s["words"]]
    if v1 != v2: print("VOCAB differ", L)
    for w in v1:
        if w.lower() in old: print("VOCAB reused from earlier lesson", L, w)
        if w.lower() in mine: print("VOCAB reused in", mine[w.lower()], w)
        mine[w.lower()] = L
    left = d["packet"]["pages"][0][0]["items"][0]["left"]
    if left != v1: print("PACKET vocab differs", L, left, v1)
    keys = [k["item"] for k in d["teacher"]["packet_key"]]
    items = [re.match(r"(\d+)\.", it["text"]).group(1) for pg in d["packet"]["pages"] for sec in pg for it in sec["items"]]
    if keys != items: print("PACKET key mismatch", L, keys, items)
    if not d["teacher"]["notes"].rstrip().endswith("Promotion skill this lesson moves: Multiply large numbers the standard way."): print("PROMO line", L)
    pk = [sum(len(clean(json.dumps(sec, ensure_ascii=False))) for sec in pg) for pg in d["packet"]["pages"]]
    print(f"L{L}: {nf} facts checked; teach {nt}, after {len(d['slides'])}, practice {len(d['practice']['questions'])}, vocab {len(v1)}, tasks {len(d['tasks'])}, packet chars {pk}, size {len(json.dumps(d, ensure_ascii=False))}")
for L in (28, 29, 30):
    d = json.load(open(D + f"bailey_L{L}.json"))
    print("exemplar", L, [sum(len(clean(json.dumps(sec, ensure_ascii=False))) for sec in pg) for pg in d["packet"]["pages"]])
