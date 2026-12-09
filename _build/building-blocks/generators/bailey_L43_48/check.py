# Independent checks for Bailey Lessons 43, 44, 48: python3 check.py 43 [44 48]
import json, re, sys, glob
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
OLD = set()
for f in glob.glob(D + "bailey_L*.json"):
    k = int(re.search(r"L(\d+)", f).group(1))
    if k not in (43, 44, 48):
        d = json.load(open(f))
        for s in d["slides"] + d["teach"]["slides"]:
            if s["type"] == "vocab": OLD |= {w["word"].lower() for w in s["words"]}
mine = {}
for L in map(int, sys.argv[1:]):
    d = json.load(open(D + f"bailey_L{L}.json")); nfacts = 0
    for p, s in strings(d):
        if ".visual.svg" in p or ".visual.text" in p and "\n" in s: continue
        t = clean(s)
        wrong_ok = bool(re.search(r"Zoe|Nora|Lena|Maya|friend says|mistake|wrong|slip", t)) or ".choices" in p or ".no" in p
        for m in re.finditer(r"(?<![+−\d] )" + num + r" × " + num + r" = " + num, t):
            a, b, r = map(n, m.groups()); nfacts += 1
            if a * b != r and not wrong_ok: print("MULT?", L, p, m.group(0), "|", t[max(0, m.start()-60):m.end()+30])
        for m in re.finditer(num + r" ÷ " + num + r" = " + num + r"( R ?(\d+))?", t):
            a, b, q = map(n, m.groups()[:3]); r = int(m.group(5)) if m.group(5) else None; nfacts += 1
            ok = (a == b * q + r and r < b) if r is not None else (a == b * q)
            if not ok and not wrong_ok: print("DIV?", L, p, m.group(0), "|", t[max(0, m.start()-70):m.end()+40])
        for m in re.finditer(num + r" − " + num + r"(?: − " + num + r")? = " + num, t):
            g = [n(x) for x in m.groups() if x]; nfacts += 1
            if g[0] - sum(g[1:-1]) != g[-1] and not wrong_ok: print("SUB?", L, p, m.group(0))
        for m in re.finditer(r"(?<![×÷−] )" + num + r"((?: \+ \$?\d[\d,]*)+) = " + num, t):
            parts = [n(m.group(1))] + [n(x) for x in re.findall(r"\d[\d,]*", m.group(2))]; nfacts += 1
            if sum(parts) != n(m.group(3)) and not wrong_ok: print("ADD?", L, p, m.group(0), "|", t[max(0, m.start()-40):m.end()+20])
        if re.search(r"\b(Bristol|sisters?|brother|Ethan|Celine|Ce'Line|Hiccup|Toothless)\b", t, re.I): print("NAME", L, p, t[:120])
        if "—" in t: print("EMDASH", L, p)
        if re.search(r"\b(parent|Tia|Jerry)\b", t): print("PARENT-MENTION", L, p, t[max(0,re.search(r"\b(parent|Tia|Jerry)\b", t).start()-60):][:140])
        if re.search(r"\b(Jan|Feb|Mar)(uary|ruary|ch)?\.? \d", t) and not p.startswith((".teacher", ".tasks", ".card")) and ".notes" not in p: print("DATE", L, p, t[:80])
        if re.search(r"\d\.\d\d\b|\bcents?\b", t): print("DECIMAL", L, p, t[:80])
        if re.search(r"\baudio\b|read-aloud|\bclip\b", t, re.I): print("AUDIO", L, p, t[:80])
        if "Dragon" in t and ".notes" not in p: print("BOOK NAMED OUTSIDE NOTE", L, p)
        if re.search(r"\bprint(ed)?\b", t) and ".materials" in p and "family prints" not in t: print("PRINT in materials?", L, p, t[:90])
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
            if a0.lower() not in clean(q["why"]).lower().replace("$", ""): print("ANS-NOT-IN-WHY", L, w, a0, "|", clean(q["why"])[:110])
        else:
            if len(q["no"]) != len(q["choices"]): print("NO LEN", L, w)
        k = clean(q["q"])
        if k in seen and not (q.get("visual") or {}).get("kind") == "passage": print("DUPQ", L, w, seen[k], k[:60])
        seen[k] = w
        mine.setdefault(k, []).append((L, w))
    nt = len(d["teach"]["slides"])
    print(L, "teach slides", nt, "after", len(d["slides"]), "practice", len(d["practice"]["questions"]), "facts", nfacts)
    zoomL = d["teacher"]["materials"][0].startswith("Zoom")
    if zoomL:
        for i, s in enumerate(d["teach"]["slides"]):
            for p, t in strings({k: v for k, v in s.items() if k not in ("notes", "type")}):
                if re.search(r"\b(tap|taps|tapped|type|types|typed|typing)\b", clean(t), re.I) and "Jonathan t" not in t: print("ZOOM", i + 1, p, clean(t)[:100])
            for q in s.get("items", []) if s["type"] in ("tap", "recall") else []:
                if isinstance(q, dict) and q.get("type") == "fill" and q.get("placeholder") != "Say it. Jonathan types.": print("ZOOM placeholder missing", i + 1, clean(q["q"])[:50])
    vw = [w["word"] for w in next(s for s in d["slides"] if s["type"] == "vocab")["words"]]
    tw = [w["word"] for w in next(s for s in d["teach"]["slides"] if s["type"] == "vocab")["words"]]
    assert vw == tw and len(vw) == 7
    for w in vw:
        if w.lower() in OLD: print("VOCAB REPEAT", L, w)
    m = d["packet"]["pages"][0][0]["items"][0]; assert m["left"] == vw and len(m["right"]) == 7
    items = sum(len(s["items"]) for pg in d["packet"]["pages"] for s in pg); print("  packet items", items, "key", len(d["teacher"]["packet_key"]), [len(pg) for pg in d["packet"]["pages"]])
    chk = next(s for s in d["slides"] if s["type"] == "check")
    for k, S in enumerate(chk["sets"]):
        print("  set", k + 1, "".join("F" if q.get("type") == "fill" else "M" for q in S), "mcq pos", [q["a"] for q in S if q.get("type") != "fill"])
    pq = d["practice"]["questions"]
    print("  practice", "".join("F" if q.get("type") == "fill" else "M" for q in pq), "mcq pos", [q["a"] for q in pq if q.get("type") != "fill"])
    allm = [q["a"] for w, q in qs(d) if q.get("type") != "fill"]; print("  all mcq positions", {i: allm.count(i) for i in range(4)})
    print("  tasks", len(d["tasks"]), "also", [a["label"] for a in d.get("also", [])], "size", len(json.dumps(d, ensure_ascii=False)))
for k, v in mine.items():
    if len({x[0] for x in v}) > 1: print("CROSS-LESSON DUP", v, k[:70])
