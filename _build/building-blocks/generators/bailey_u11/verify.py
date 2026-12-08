import json, re, glob, sys, html
D = "/home/claude/bb-src/_build/building-blocks/data/"
def strings(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from strings(v, f"{path}[{i}]")
    elif isinstance(x, dict):
        for k, v in x.items(): yield from strings(v, f"{path}.{k}")
num = r"\$?(\d[\d,]*)"
def n(s): return int(s.replace(",", ""))
def clean(s): return re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ")
bad = 0; nfacts = 0
for L in (28, 29, 30):
    d = json.load(open(D + f"bailey_L{L}.json"))
    for p, s in strings(d):
        if ".visual.svg" in p: continue
        t = clean(s)
        # skip statements that are flagged as wrong work
        for m in re.finditer(num + r" × " + num + r" \+ " + num + r" = " + num, t):
            a, b, c, r = map(n, m.groups()); nfacts += 1
            if a * b + c != r: print("BAD", L, p, m.group(0)); bad += 1
        for m in re.finditer(r"(?<![+\d] )" + num + r" × " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nfacts += 1
            if a * b != r: print("MULT?", L, p, m.group(0), "|", t[max(0, m.start()-60):m.end()+30])
        for m in re.finditer(num + r" ÷ " + num + r" = " + num + r"( R ?(\d+))?", t):
            a, b, q = map(n, m.groups()[:3]); r = int(m.group(5)) if m.group(5) else None; nfacts += 1
            ok = (a == b * q + r) if r is not None else (a == b * q)
            if not ok: print("DIV?", L, p, m.group(0), "|", t[max(0, m.start()-70):m.end()+40])
        for m in re.finditer(num + r" − " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nfacts += 1
            if a - b != r: print("SUB?", L, p, m.group(0))
        for m in re.finditer(num + r" \+ " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nfacts += 1
            if a + b != r and "×" not in t[max(0, m.start()-12):m.start()]: print("ADD?", L, p, m.group(0), "|", t[max(0, m.start()-40):m.end()+20])
        if re.search(r"\b(Bristol|sister|brother|Ethan|Celine|Ce'Line)\b", t, re.I): print("NAME", L, p, t[:80])
        if re.search(r"\b(Jan|Feb)(uary|ruary)?\.? \d", t): print("DATE", L, p, t[:80])
    # fill answers vs why: numeric fill answer should appear in why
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
            if a0.lower() not in clean(q["why"]).lower(): print("ANS-NOT-IN-WHY", L, w, a0, "|", clean(q["why"])[:90])
        else:
            c = clean(str(q["choices"][q["a"]]))
        k = clean(q["q"])
        if k in seen and not q.get("visual", {}).get("kind") == "passage": print("DUPQ", L, w, seen[k], k[:60])
        seen[k] = w
    # plan slide refs
    nt = len(d["teach"]["slides"]); refs = []
    for b in d["teacher"]["plan"]:
        m = re.search(r"Class slides? (\d+)(?:–(\d+))?", b["do"]); a = int(m.group(1)); z = int(m.group(2) or a); refs += list(range(a, z + 1))
    print(L, "teach slides", nt, "plan covers", refs == list(range(1, nt + 1)), "after", len(d["slides"]), "practice", len(d["practice"]["questions"]))
    # zoom text
    if L == 29:
        for i, s in enumerate(d["teach"]["slides"]):
            for p, t in strings({k: v for k, v in s.items() if k != "notes"}):
                if re.search(r"\b(tap|type|typed|typing)\b", clean(t), re.I) and "Jonathan t" not in t: print("ZOOM", i + 1, p, clean(t)[:100])
    # packet key / match
    m = d["packet"]["pages"][0][0]["items"][0]; vw = [w["word"] for w in d["slides"][2]["words"]]
    assert m["left"] == vw and len(m["right"]) == 7
    key = d["teacher"]["packet_key"][0]["answer"]
    pairs = dict(x.split(" → ") for x in re.split(r"; (?=[a-z ]+ →)", key))
    assert set(pairs) == set(vw), pairs.keys(); assert set(pairs.values()) == set(m["right"]), (set(pairs.values()) ^ set(m["right"]))
    print("  match scrambled:", [m["right"].index(pairs[w]) for w in vw])
    items = sum(len(s["items"]) for pg in d["packet"]["pages"] for s in pg); print("  packet items", items, "key", len(d["teacher"]["packet_key"]))
    for k, S in enumerate(d["slides"][-1]["sets"]):
        print("  set", k + 1, "fill", sum(q.get("type") == "fill" for q in S), "mcq pos", [q["a"] for q in S if q.get("type") != "fill"])
    print("  practice fill", sum(q.get("type") == "fill" for q in d["practice"]["questions"]), "mcq pos", [q["a"] for q in d["practice"]["questions"] if q.get("type") != "fill"])
    assert d["teacher"]["notes"].endswith("Promotion skill this lesson moves: Place value: how a digit’s value changes.")
print("facts checked", nfacts, "bad", bad)
# cross-file: vocab and division problems
old = "".join(open(f).read() for f in glob.glob(D + "bailey_L*.json") if not re.search(r"L(28|29|30)\.json", f))
oldv = set()
for f in glob.glob(D + "bailey_L*.json"):
    if re.search(r"L(28|29|30)\.json", f): continue
    for s in json.load(open(f))["slides"]:
        if s["type"] == "vocab": oldv |= {w["word"].lower() for w in s["words"]}
allv = []
for L in (28, 29, 30):
    d = json.load(open(D + f"bailey_L{L}.json")); t = json.dumps(d, ensure_ascii=False)
    allv += [w["word"] for w in d["slides"][2]["words"]]
    probs = set(re.findall(r"\d[\d,]* ÷ \d+", clean(t)))
    print(L, "division problems also in earlier Bailey files:", sorted(p for p in probs if p in old))
print("vocab reused:", [w for w in allv if w.lower() in oldv], "dups among new:", len(allv) - len(set(allv)))
