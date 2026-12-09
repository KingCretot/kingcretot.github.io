"""Audit a generated lesson: overlap with earlier Ethan lessons and with the Pathways pages. Usage: audit.py N week [week...]"""
import json, re, sys, html, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
n = int(sys.argv[1]); weeks = sys.argv[2:]
def qs(o, acc):
    if isinstance(o, dict):
        if "q" in o and ("answers" in o or "choices" in o): acc.append(o["q"])
        for v in o.values(): qs(v, acc)
    elif isinstance(o, list):
        for v in o: qs(v, acc)
    return acc
clean = lambda t: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html.unescape(t))).strip().lower()
mine = [clean(q) for q in qs(json.load(open(f"{ROOT}/data/ethan_L{n:02d}.json")), [])]
old = set()
for f in glob.glob(f"{ROOT}/data/ethan_L*.json"):
    if f.endswith(f"L{n:02d}.json"): continue
    old |= {clean(q) for q in qs(json.load(open(f)), [])}
print("same question text as another Ethan lesson:", [q for q in mine if q in old])
pw = ""
for w in weeks:
    for f in glob.glob(f"/home/claude/kingcretot/kce_pathways_curriculum/grade4-5/week{w}/*.html"):
        if "science" in f or "social" in f: continue
        s = open(f, encoding="utf8").read(); s = re.sub(r"<(style|script).*?</\1>", "", s, flags=re.S)
        pw += " " + clean(s)
pwn = re.sub(r"\s+", "", pw)
ex = set()
for q in mine:
    for m in re.finditer(r"\d[\d /]*\s*[×÷+−]\s*\d[\d /]*\d|\d[\d,]*\s(?:feet|foot|yards?|inches|pounds|ounces|tons|gallons|quarts|pints|cups|meters|kilometers|kilograms|grams|liters|milliliters|hours?|minutes)", q):
        ex.add(m.group(0).strip())
hit = sorted(e for e in ex if re.sub(r"\s+", "", e) in pwn)
print("expressions that also appear in Pathways weeks", weeks, ":", hit)
# 6-word phrases shared with Pathways (copied sentences)
L = json.load(open(f"{ROOT}/data/ethan_L{n:02d}.json")); txt = clean(json.dumps(L, ensure_ascii=False).replace("\\n", " "))
words = re.findall(r"[a-z’']+", txt); pww = " ".join(re.findall(r"[a-z’']+", pw)); shared = set()
for i in range(len(words) - 7):
    g = " ".join(words[i:i + 8])
    if g in pww: shared.add(g)
print("8-word runs shared with Pathways:", len(shared)); [print("   ", g) for g in sorted(shared)[int(os.environ.get("SKIP","0")):][:400]]
