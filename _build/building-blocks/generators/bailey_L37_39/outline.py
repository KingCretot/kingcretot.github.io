import json, sys, re
def cl(s): return re.sub(r"<[^>]+>", "", str(s))
d = json.load(open(sys.argv[1])); which = sys.argv[2]; full = len(sys.argv) > 3
sl = d["teach"]["slides"] if which == "teach" else d["slides"]
for i, s in enumerate(sl, 1):
    extra = ""
    if s["type"] in ("tap", "recall"): extra = " items=" + "".join("F" if q.get("type") == "fill" else "M" for q in s["items"])
    if s["type"] == "learn": extra = f" steps={len(s.get('steps', []))} vis={s.get('visual', {}).get('kind')}"
    if s["type"] == "sort": extra = f" buckets={s['buckets']} n={len(s['items'])}"
    if s["type"] == "order": extra = f" n={len(s['steps'])}"
    if s["type"] == "vocab": extra = " " + ",".join(w["word"] for w in s["words"])
    if s["type"] == "check": extra = " sets " + " | ".join("".join("F" if q.get("type") == "fill" else "M" for q in S) for S in s["sets"])
    print(i, s["type"], "|", s.get("kick"), "|", s.get("title"), "|", extra, "| keys", [k for k in s if k not in ("type","kick","title","text","items","notes","steps","visual","words")])
    if full: print("    TEXT:", cl(s.get("text", ""))[:300])
