import json, re, itertools
B = "/home/claude/bb-src/_build/building-blocks/data/"
strip = lambda x: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", x)).strip()
allq = {}
for n in (19, 20, 21):
    L = json.load(open(f"{B}bristol_L{n}.json"))
    print("==", n, "teach", len(L["teach"]["slides"]), "slides", len(L["slides"]), "practice", len(L["practice"]["questions"]), "tasks", len(L["tasks"]))
    def qs(slides, tag):
        for i, s in enumerate(slides):
            for q in s.get("items", []) if s["type"] in ("tap", "recall") else []:
                yield f"{tag}{i+1}", q
            if s["type"] == "check":
                for k, S in enumerate(s["sets"]):
                    for q in S: yield f"check{k+1}", q
    Q = list(qs(L["teach"]["slides"], "T")) + list(qs(L["slides"], "A")) + [("prac", q) for q in L["practice"]["questions"]]
    for tag, q in Q:
        key = strip(q["q"])
        if key in allq: print("DUP", n, tag, allq[key], key[:70])
        allq[key] = (n, tag)
        if q.get("type") != "fill":
            assert q["no"][q["a"]] is None
        v = q.get("visual")
        if v and v["kind"] == "passage":
            wc = len(re.findall(r"[A-Za-z0-9']+", strip(v["text"].split("<br>", 1)[1])))
            lim = 60 if tag.startswith("T") else 40
            if wc > lim: print("TOO LONG", tag, wc)
    # passages word counts
    seen = set()
    for tag, q in Q:
        v = q.get("visual")
        if v and v["kind"] == "passage" and v["text"] not in seen:
            seen.add(v["text"]); print("  passage", tag, len(re.findall(r"[A-Za-z0-9']+", strip(v["text"].split('<br>',1)[1]))), "words:", strip(v["text"])[:50])
    # sort items dup with questions
    txt = json.dumps(L, ensure_ascii=False)
    for bad in ("—", "sister", "Bailey", "Amy", "Liz", "Ellie", "Marion", "dyslex", "diagnos", "IEP", "struggl", "disab", "reading level", "audio", "clip"):
        if bad.lower() in txt.lower(): print("  FOUND", bad, [txt[m.start()-40:m.start()+40] for m in re.finditer(re.escape(bad), txt, re.I)][:3])
    if n == 20:
        for i, s in enumerate(L["teach"]["slides"]):
            vis = json.dumps({k: v for k, v in s.items() if k != "notes"}, ensure_ascii=False)
            for m in re.finditer(r"\b(tap|type|typing)\b", vis, re.I): print("  ZOOM word on screen: slide", i+1, vis[max(0,m.start()-50):m.start()+30])
    # plan slide refs
    refs = re.findall(r"Class slides? (\d+)(?:–(\d+))?", " ".join(p["do"] for p in L["teacher"]["plan"]))
    cov = []
    for a, b in refs: cov += list(range(int(a), int(b or a) + 1))
    print("  plan covers slides", cov, "ok" if cov == list(range(1, len(L["teach"]["slides"]) + 1)) else "MISMATCH")
    print("  check positions", [[q["a"] for q in S if q.get("type") != "fill"] for S in L["slides"][-1]["sets"]])
    print("  packet items", sum(1 for pg in L["packet"]["pages"] for sec in pg for it in sec["items"] if it["type"] != "bank"), "key", len(L["teacher"]["packet_key"]))
