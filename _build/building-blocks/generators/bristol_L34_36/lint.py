# extra checks beyond validate.py: python3 lint.py 34 35 36
import json, sys, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def qs_of(slides):
    for i, s in enumerate(slides):
        if s["type"] in ("tap", "recall"):
            for q in s.get("items", []): yield i, q
        if s["type"] == "check":
            for S in s["sets"]:
                for q in S: yield i, q
def run(n):
    L = json.load(open(os.path.join(ROOT, "data", f"bristol_L{n:02d}.json"))); P = []
    zoom = n == 35
    T = L["teach"]["slides"]
    # mc integrity
    allq = [(w, q) for w, grp in (("teach", list(qs_of(T))), ("slides", list(qs_of(L["slides"]))), ("practice", [(0, q) for q in L["practice"]["questions"]])) for _, q in grp]
    seen = {}
    for w, q in allq:
        if q.get("type") != "fill":
            if q["no"][q["a"]] is not None or sum(x is None for x in q["no"]) != 1: P.append(f"{w}: no/a mismatch: {q['q'][:50]}")
        else:
            if not q.get("no") or not q.get("placeholder"): P.append(f"{w}: fill lacks no/placeholder {q['q'][:40]}")
        k = q["q"]
        if k in seen and seen[k] != w: P.append(f"dup question {seen[k]}/{w}: {k[:70]}")
        if k in seen and seen[k] == w and w != "teach": P.append(f"dup within {w}: {k[:70]}")
        seen[k] = w
    # plan slide refs
    for b in L["teacher"]["plan"]:
        for m in re.findall(r"Class slides? (\d+)(?:–(\d+))?", b["do"]):
            for x in m:
                if x and int(x) > len(T): P.append(f"plan refs slide {x} > {len(T)}")
    refs = []
    for b in L["teacher"]["plan"]:
        m = re.search(r"Class slides? (\d+)(?:–(\d+))?", b["do"]); a = int(m.group(1)); z = int(m.group(2) or a); refs += list(range(a, z + 1))
    if refs != list(range(1, len(T) + 1)): P.append(f"plan slides do not cover 1..{len(T)} in order: {refs}")
    for i, s in enumerate(T):
        for m in re.findall(r"Class slide (\d+)", json.dumps(s["notes"])):
            if int(m) > len(T): P.append(f"teach {i+1} note refs slide {m}")
    # zoom wording: student-facing class text
    if zoom:
        for i, s in enumerate(T):
            def strs(o):
                if isinstance(o, str): yield o
                elif isinstance(o, dict):
                    for k, v in o.items():
                        if k not in ("notes", "type", "kind"): yield from strs(v)
                elif isinstance(o, list):
                    for v in o: yield from strs(v)
            txt = " | ".join(strs(s))
            for m in re.findall(r"\b(tap|type|typed|click)\b", txt, re.I): P.append(f"zoom teach slide {i+1} says '{m}'")
    txt = json.dumps(L, ensure_ascii=False)
    for bad in ("sister", "Bailey", "session", "decimal", "Liz Learns", "Critter"):
        for m in re.finditer(bad, txt):
            ctx = txt[max(0, m.start() - 60):m.end() + 20]
            if bad in ("Liz Learns", "Critter") and "In December she was reading" in ctx: continue
            P.append(f"word '{bad}': …{ctx}…")
    # packet numbering vs key
    nums = []
    for pg in L["packet"]["pages"]:
        for sec in pg:
            for it in sec["items"]:
                nums += [int(x) for x in re.findall(r"(?:^|&nbsp; ?)(\d+)\.(?: |$)", it.get("text", "")) ] if it["type"] != "bank" else []
    keys = [int(k["item"]) for k in L["teacher"]["packet_key"]]
    if nums != list(range(1, len(nums) + 1)) or keys != nums: P.append(f"packet numbers {nums} vs key {keys}")
    # counts
    chk = [s for s in L["slides"] if s["type"] == "check"][0]
    print(f"L{n}: teach {len(T)} slides, after-class {len(L['slides'])} slides, practice {len(L['practice']['questions'])}, tasks {len(L['tasks'])}, size ok")
    for k, S in enumerate(chk["sets"], 1):
        print("  set", k, "fill", sum(q.get("type") == "fill" for q in S), "mc pos", [q["a"] for q in S if q.get("type") != "fill"])
    print("  " + ("LINT OK" if not P else "LINT PROBLEMS")); [print("   -", p) for p in P]
for a in sys.argv[1:]: run(int(a))
