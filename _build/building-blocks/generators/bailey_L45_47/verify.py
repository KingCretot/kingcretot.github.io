import json, re, sys, glob, collections
D = "/home/claude/bb-src/_build/building-blocks/data/"
def strings(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from strings(v, f"{path}[{i}]")
    elif isinstance(x, dict):
        for k, v in x.items(): yield from strings(v, f"{path}.{k}")
def clean(s): return re.sub(r"<[^>]+>", "", s).replace("&nbsp;", " ")
OLD = {}
for f in glob.glob(D + "bailey_L*.json"):
    k = int(re.search(r"L(\d+)", f).group(1))
    if k not in (45, 46, 47):
        d = json.load(open(f))
        for s in d["slides"] + d["teach"]["slides"]:
            if s["type"] == "vocab":
                for w in s["words"]: OLD[w["word"].lower()] = k
print("other bailey files seen:", sorted({int(re.search(r'L(\d+)', f).group(1)) for f in glob.glob(D + 'bailey_L*.json')} - {45, 46, 47})[-12:])
mine = {}; allv = []
for L in (45, 46, 47):
    d = json.load(open(D + f"bailey_L{L}.json"))
    for p, s in strings(d):
        t = clean(s)
        if re.search(r"\b(Bristol|sister|brother|Ethan|Celine|Hiccup|Toothless|school|classroom|classmate)\b", t, re.I): print("NAME/SCHOOL", L, p, t[:90])
        if re.search(r"\b(Jan|Feb|Mar|Apr)(uary|ruary|ch|il)?\.? \d", t): print("DATE", L, p, t[:80])
        if re.search(r"\baudio\b|read-aloud|\bclip\b", t, re.I): print("AUDIO", L, p, t[:80])
        if "Dragon" in t and not (".notes" in p and "talk" in json.dumps(d)[:0] + "talk"): pass
        if "Dragon" in t and ".notes.do" not in p: print("BOOK NAMED OUTSIDE NOTE", L, p)
        if re.search(r"\bprint", t) and ".materials" in p and "family prints" not in t: print("PRINT in materials?", L, p, t[:90])
        if re.search(r"\b(parent|Tia|Mom|Dad)\b.{0,40}\b(print|prepare|help you|read .* to you)", t) and ".tasks" in p: print("PARENT?", L, p, t[:90])
        if re.search(r"learning (history|disab)|diagnos|dyslex|ADHD|medical", t, re.I): print("MED", L, p, t[:80])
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
        k = clean(q["q"])
        if k in seen: print("DUPQ", L, w, seen[k], k[:70])
        seen[k] = w; mine.setdefault(k, []).append((L, w))
        if q.get("type") != "fill":
            for c in q["choices"]:
                pass
    zoomL = d["teacher"]["materials"][0].startswith("Zoom")
    if zoomL:
        for i, s in enumerate(d["teach"]["slides"]):
            for p, t in strings({k: v for k, v in s.items() if k not in ("notes", "type")}):
                if re.search(r"\b(tap|taps|tapped|type|types|typed|typing|click)\b", clean(t), re.I) and "Jonathan t" not in t: print("ZOOM", i + 1, p, clean(t)[:110])
            for q in s.get("items", []) if s["type"] in ("tap", "recall") else []:
                if q.get("type") == "fill" and q.get("placeholder") != "Say it. Jonathan types.": print("ZOOM placeholder missing", i + 1, clean(q["q"])[:50])
    vw = [w["word"] for w in next(s for s in d["slides"] if s["type"] == "vocab")["words"]]
    tw = [w["word"] for w in next(s for s in d["teach"]["slides"] if s["type"] == "vocab")["words"]]
    assert vw == tw and len(vw) == 7; allv += vw
    for w in vw:
        if w.lower() in OLD: print("VOCAB REPEAT", L, w, "in L", OLD[w.lower()])
    m = d["packet"]["pages"][0][0]["items"][0]; assert m["left"] == vw and len(m["right"]) == 7
    chk = next(s for s in d["slides"] if s["type"] == "check")
    for k, S in enumerate(chk["sets"]):
        print("  set", k + 1, "".join("F" if q.get("type") == "fill" else "M" for q in S), "mcq pos", [q["a"] for q in S if q.get("type") != "fill"])
    pq = d["practice"]["questions"]
    print("  practice", "".join("F" if q.get("type") == "fill" else "M" for q in pq), "mcq pos", [q["a"] for q in pq if q.get("type") != "fill"])
    allm = [q["a"] for w, q in qs(d) if q.get("type") != "fill"]; print("  all mcq positions", {i: allm.count(i) for i in range(4)})
    for pi, pg in enumerate(d["packet"]["pages"]):
        ch = sum(len(sec["directions"]) + sum(len(it["text"]) for it in sec["items"]) for sec in pg)
        ln = sum(it.get("lines", 0) or 0 for sec in pg for it in sec["items"]); ht = sum(it.get("height", 0) or 0 for sec in pg for it in sec["items"])
        print("  packet page", pi + 1, "chars", ch, "lines", ln, "height", ht)
    print(L, "teach", len(d["teach"]["slides"]), "after", len(d["slides"]), "tasks", len(d["tasks"]), "also", d["also"], "size", len(json.dumps(d, ensure_ascii=False)))
assert len(set(allv)) == 21
for k, v in mine.items():
    if len({x[0] for x in v}) > 1: print("CROSS-LESSON DUP", v, k[:70])
# reference: exemplar packet sizes
for n in (30, 38, 39):
    d = json.load(open(D + f"bailey_L{n}.json"))
    for pi, pg in enumerate(d["packet"]["pages"]):
        ch = sum(len(sec["directions"]) + sum(len(it["text"]) for it in sec["items"]) for sec in pg)
        ln = sum(it.get("lines", 0) or 0 for sec in pg for it in sec["items"]); ht = sum(it.get("height", 0) or 0 for sec in pg for it in sec["items"])
        print("  exemplar", n, "page", pi + 1, "chars", ch, "lines", ln, "height", ht)
# URLs
for L in (45, 46, 47):
    t = open(D + f"bailey_L{L}.json").read()
    print(L, "urls:", sorted(set(re.findall(r'href=\\"([^\\]+)', t))))
