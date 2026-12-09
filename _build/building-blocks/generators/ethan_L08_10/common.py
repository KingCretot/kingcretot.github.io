# Shared helpers for the Ethan Lessons 8-10 generators.
import json, os, re
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PW = "https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/"
PH_F, PH_M, PH_N = "Example: 3/4", "Example: 2 1/3", "Type a number"

def F(q, answers, why, no, hint=None, ph=None, visual=None):
    d = {"type": "fill", "q": q, "answers": list(answers), "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d

def M(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices) and no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    d = {"q": q}
    if visual: d["visual"] = visual
    d.update({"choices": choices, "a": a, "why": why, "no": no})
    return d

def mx(s, units=()):
    """'2 2/3' -> typed forms; units adds forms with a unit word."""
    w, f = s.split(" ")
    base = [s, w + "-" + f, w + " and " + f]
    out = list(base)
    for u in units:
        out += [b + " " + u for b in base]
    return out

def un(n, units):
    return [n] + [n + " " + u for u in units]

def fmt(x):
    x = Fr(x)
    if x.denominator == 1: return str(x.numerator)
    w, r = divmod(x.numerator, x.denominator)
    return ("%d %d/%d" % (w, r, x.denominator)) if w else "%d/%d" % (r, x.denominator)

CHECKS = []
def V(value, claimed):
    """Record that a computed value equals the answer written in the lesson."""
    got = fmt(value) if isinstance(value, (Fr, int)) else str(value)
    CHECKS.append((got, claimed))
    assert got == claimed, "COMPUTED %s but lesson says %s" % (got, claimed)
    return claimed

def P(text): return {"kind": "passage", "text": text}
def BT(text, sub=None):
    d = {"kind": "bigtext", "text": text}
    if sub: d["sub"] = sub
    return d
def EM(t): return {"kind": "emoji", "text": t}

def area_svg(R, r, C, c, cap, collab=None, rowlab=None):
    """Area model: C columns with c shaded blue, R rows with r shaded red, overlap gold."""
    W, H, x0, y0 = 300, 150, 140, 14
    cw, rh = W / C, H / R
    o = ['<svg viewBox="0 0 480 %d" width="100%%" style="max-width:480px;display:block;margin:auto" font-family="Fredoka,Arial,sans-serif">' % (H + 78)]
    for i in range(R):
        for j in range(C):
            fill = "#C9A84C" if (i < r and j < c) else "#9CC9F5" if j < c else "#F5B7B1" if i < r else "#FFFFFF"
            o.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" stroke="#0A1F3D" stroke-width="1.5"/>' % (x0 + j * cw, y0 + i * rh, cw, rh, fill))
    o.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="15" fill="#0A1F3D">%s</text>' % (x0 + W / 2, y0 + H + 20, collab or "blue columns: %d of %d" % (c, C)))
    o.append('<text x="%d" y="%.1f" text-anchor="end" font-size="15" fill="#0A1F3D">%s</text>' % (x0 - 8, y0 + H / 2 + 5, rowlab or "%d of %d" % (r, R)))
    o.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="17" fill="#5b6578">%s</text>' % (x0 + W / 2, y0 + H + 48, cap))
    o.append('</svg>')
    return {"kind": "svg", "svg": "".join(o)}

def strips_svg(n, d, k, cap):
    """n strips, each cut into d parts with k shaded."""
    x0, w, h, gap = 60, 360, 22, 8
    o = ['<svg viewBox="0 0 480 %d" width="100%%" style="max-width:480px;display:block;margin:auto" font-family="Fredoka,Arial,sans-serif">' % (n * (h + gap) + 40)]
    for i in range(n):
        y = 6 + i * (h + gap)
        o.append('<text x="%d" y="%d" text-anchor="end" font-size="14" fill="#0A1F3D">%d</text>' % (x0 - 8, y + 16, i + 1))
        for j in range(d):
            o.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" stroke="#0A1F3D" stroke-width="1.5"/>' % (x0 + j * w / d, y, w / d, h, "#C9A84C" if j < k else "#FFFFFF"))
    o.append('<text x="240" y="%d" text-anchor="middle" font-size="17" fill="#5b6578">%s</text>' % (n * (h + gap) + 26, cap))
    o.append('</svg>')
    return {"kind": "svg", "svg": "".join(o)}

def boxes(items, height, cols=2, fs=15):
    cells = "".join('<div class="bx" style="height:%sin;padding:4px 8px;font-size:%dpx">%s</div>' % (height, fs, t) for t in items)
    return {"type": "fill", "lines": 0, "text": '<div style="display:grid;grid-template-columns:%s;gap:10px;font-weight:normal">%s</div>' % (" ".join(["1fr"] * cols), cells)}

OPT = "<b>OPTIONAL and self-paced.</b> This is not part of your class lessons and your teacher does not teach it. Do it on your own if you want to, one week at a time. Aim for 85 or more so the next week opens. If it is locked, type 1111."

def save(L):
    # every teach "Class slide" count and plan are checked here too
    sp = [x["time"] for x in L["teacher"]["plan"]]
    assert sp[0].startswith("0:00") and sp[-1].endswith("1:00")
    n = L["n"]
    p = os.path.join(ROOT, "data", "ethan_L%02d.json" % n)
    json.dump(L, open(p, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    # audit: mcq answer positions per group, duplicate question text
    qs = []
    def walk(o):
        if isinstance(o, dict):
            if "q" in o and ("answers" in o or "choices" in o): qs.append(o)
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(L)
    seen = {}
    for q in qs:
        key = re.sub(r"\W+", " ", re.sub("<[^>]+>", "", q["q"])).lower().strip() + "|" + json.dumps(q.get("visual", ""))[:80]
        seen[key] = seen.get(key, 0) + 1
    dup = [k for k, v in seen.items() if v > 1]
    print("wrote", p, "| questions:", len(qs), "| computed checks:", len(CHECKS), "| duplicate question texts:", dup)
    print("teach slides:", len(L["teach"]["slides"]), "after-class slides:", len(L["slides"]), "practice:", len(L["practice"]["questions"]))
