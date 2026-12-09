import json, re, glob, sys
D = "/home/claude/bb-src/_build/building-blocks/data/"
LESSONS = [int(x) for x in sys.argv[1:]] or [31, 32, 33]
ZOOM = {32}
def strings(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from strings(v, f"{path}[{i}]")
    elif isinstance(x, dict):
        for k, v in x.items(): yield from strings(v, f"{path}.{k}")
num = r"\$?(\d[\d,]*)"
def n(s): return int(s.replace(",", ""))
def clean(s): return re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ")
nf = 0
for Ln in LESSONS:
    d = json.load(open(D + f"bailey_L{Ln}.json"))
    for p, s in strings(d):
        if ".visual.svg" in p or p.endswith(".svg"): continue
        t = clean(s)
        for m in re.finditer(num + r" × " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nf += 1
            if a * b != r: print("MULT?", Ln, p, m.group(0), "|", t[max(0, m.start()-60):m.end()+30])
        for m in re.finditer(num + r" ÷ " + num + r" = " + num, t):
            a, b, q = map(n, m.groups()); nf += 1
            if a != b * q: print("DIV?", Ln, p, m.group(0))
        for m in re.finditer(num + r" − " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nf += 1
            if a - b != r: print("SUB?", Ln, p, m.group(0))
        for m in re.finditer(r"(?<![+×] )" + num + r"((?: \+ \$?\d[\d,]*)+) = " + num, t):
            xs = [n(m.group(1))] + [n(x) for x in re.findall(r"\d[\d,]*", m.group(2))]; r = n(m.group(3)); nf += 1
            if sum(xs) != r: print("ADD?", Ln, p, m.group(0), "|", t[max(0, m.start()-50):m.end()+20])
        if re.search(r"\b(Bristol|sister|brother|Ethan|Celine|Ce'Line|Hiccup|Toothless|Viking)\b", t, re.I): print("NAME", Ln, p, t[:90])
        if re.search(r"\b(Jan|Feb|Mar)(uary|ruary|ch)?\.? \d", t): print("DATE", Ln, p, t[:90])
        if re.search(r"\bsession|\bprint(ed)? (it|the|a copy)", t, re.I) and p.startswith(".teacher.materials"): print("PRINT-IN-MATERIALS", Ln, p, t[:120])
        if "How to Train" in t and "Book Talk" not in json.dumps(d["teach"]["slides"][1]) : pass
        if re.search(r"\d\.\d\d\b|\bcents?\b", t): print("DECIMAL?", Ln, p, t[:90])
    # book only in book-talk teacher note / materials
    for p, s in strings(d):
        if "How to Train" in s and not (p.startswith(".teach.slides[1].notes") or p.startswith(".teacher.materials")): print("BOOK NAMED", Ln, p)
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
        if q.get("type") == "fill":
            a0 = q["answers"][0]
            if a0.lower() not in clean(q["why"]).lower(): print("ANS-NOT-IN-WHY", Ln, w, a0, "|", clean(q["why"])[:90])
            m = re.search(r"<b>(\d+) × (\d+)</b> = ____", q["q"])
            if m and int(m.group(1)) * int(m.group(2)) != n(a0): print("WRONG PRODUCT", Ln, w)
        else:
            if q["no"][q["a"]] is not None: print("NO for right answer", Ln, w)
        k = clean(q["q"])
        if k in seen and not (q.get("visual") or {}).get("kind") == "passage": print("DUPQ", Ln, w, seen[k], k[:60])
        seen[k] = w
    nt = len(d["teach"]["slides"]); refs = []
    for b in d["teacher"]["plan"]:
        m = re.search(r"Class slides? (\d+)(?:–(\d+))?", b["do"]); a = int(m.group(1)); z = int(m.group(2) or a); refs += list(range(a, z + 1))
    print(Ln, "teach slides", nt, "plan covers all in order:", refs == list(range(1, nt + 1)), "| after", len(d["slides"]), "| practice", len(d["practice"]["questions"]), "| size", len(json.dumps(d, ensure_ascii=False)))
    # notes that point at other class slides
    for i, s in enumerate(d["teach"]["slides"]):
        for m in re.finditer(r"Class slide (\d+)", json.dumps(s.get("notes", {}))):
            print("   note on slide", i + 1, "points to Class slide", m.group(1), "=", d["teach"]["slides"][int(m.group(1)) - 1].get("title"))
    for m in re.finditer(r"Class slide (\d+)", d["teacher"]["notes"]): print("   teacher.notes points to Class slide", m.group(1), "=", d["teach"]["slides"][int(m.group(1)) - 1].get("title"))
    if Ln in ZOOM:
        for i, s in enumerate(d["teach"]["slides"]):
            for p, t in strings({k: v for k, v in s.items() if k != "notes"}):
                if re.search(r"\b(tap|type|typed|typing)\b", clean(t), re.I) and "Jonathan t" not in t: print("ZOOM", i + 1, p, clean(t)[:110])
            for q in s.get("items", []):
                if q.get("type") == "fill" and q.get("placeholder") != "Say it. Jonathan types.": print("ZOOM placeholder missing", i + 1, clean(q["q"])[:50])
    m = d["packet"]["pages"][0][0]["items"][0]; vw = [w["word"] for w in d["slides"][2]["words"]]
    tv = [w["word"] for s in d["teach"]["slides"] if s["type"] == "vocab" for w in s["words"]]
    assert m["left"] == vw == tv and len(m["right"]) == 7, (m["left"], vw, tv)
    key = d["teacher"]["packet_key"][0]["answer"]
    pairs = dict(x.split(" → ") for x in re.split(r"; (?=[a-z -]+ →)", key))
    assert set(pairs) == set(vw) and set(pairs.values()) == set(m["right"])
    print("   match scrambled:", [m["right"].index(pairs[w]) for w in vw])
    items = sum(len(s["items"]) for pg in d["packet"]["pages"] for s in pg); print("   packet items", items, "key", len(d["teacher"]["packet_key"]))
    for k, S in enumerate(d["slides"][-1]["sets"]):
        print("   set", k + 1, "fill", sum(q.get("type") == "fill" for q in S), "mcq pos", [q["a"] for q in S if q.get("type") != "fill"])
    print("   practice fill", sum(q.get("type") == "fill" for q in d["practice"]["questions"]), "mcq pos", [q["a"] for q in d["practice"]["questions"] if q.get("type") != "fill"])
    assert d["teacher"]["notes"].endswith("Promotion skill this lesson moves: Multiply large numbers the standard way.")
    sp = [re.split("[–-]", x["time"]) for x in d["teacher"]["plan"]]; print("   plan", sp[0][0], "→", sp[-1][1], len(sp), "blocks; tasks", len(d["tasks"]), "; also", len(d.get("also", [])))
print("facts checked", nf)
oldv = {}
for f in glob.glob(D + "bailey_L*.json"):
    k = int(re.search(r"L(\d+)\.json", f).group(1))
    if k in LESSONS: continue
    for s in json.load(open(f))["slides"]:
        if s["type"] == "vocab":
            for w in s["words"]: oldv[w["word"].lower()] = k
allv = []
for Ln in LESSONS:
    d = json.load(open(D + f"bailey_L{Ln}.json")); allv += [w["word"] for w in d["slides"][2]["words"]]
print("vocab reused from other Bailey files:", [(w, oldv[w.lower()]) for w in allv if w.lower() in oldv], "| dups among new:", len(allv) - len(set(allv)))
