# Shared helpers for the Ethan L14-L16 generators (content lives in gen_L14.py, gen_L15.py, gen_L16.py).
import json, os, re
from fractions import Fraction
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
PW = "https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/"
NAVY, BLUE, GOLD, GRAY = "#0A1F3D", "#2E86DE", "#C9A84C", "#5b6578"
def c(n): return f"{n:,}"
def F(q, ans, why, no, hint=None, ph=None, vis=None):
    if not isinstance(ans, (list, tuple)): ans = [ans]
    d = {"type": "fill", "q": q, "answers": [str(a) for a in ans], "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if vis: d["visual"] = vis
    return d
def M(q, right, wrongs, pos, why, vis=None):
    """right = correct choice text; wrongs = [(choice, why it is wrong), ...]; pos = index of the correct choice."""
    ch = [w[0] for w in wrongs]; no = [w[1] for w in wrongs]
    ch.insert(pos, right); no.insert(pos, None)
    d = {"q": q, "choices": ch, "a": pos, "why": why, "no": no}
    if vis: d["visual"] = vis
    return d
def N(do=None, say=None, ask=None, listen=None):
    return {k: v for k, v in (("do", do), ("say", say), ("ask", ask), ("listen", listen)) if v}
def W(word, pos, meaning, example, emoji): return {"word": word, "pos": pos, "meaning": meaning, "example": example, "emoji": emoji}
def steps(*a): return [{"text": t} for t in a]
def passage(t): return {"kind": "passage", "text": t}
def big(t, sub): return {"kind": "bigtext", "text": t, "sub": sub}
def small(label): return f'<span style="font-size:15px;color:{GRAY}">{label}</span><br>'
NUM = "Type a number"
def plan(rows):
    """rows = [(minutes, label, do)] -> teacher.plan with exact times, 9:30 start, 60 minutes."""
    out, t = [], 0
    for m, label, do in rows:
        a, b = t, t + m
        clock = f"{9 + (30 + a) // 60}:{(30 + a) % 60:02d}"
        out.append({"time": f"{a // 60}:{a % 60:02d}–{b // 60}:{b % 60:02d}", "block": f"{clock} · {label}", "do": do}); t = b
    assert t == 60, t
    return out
def clock(rows, i):
    t = sum(r[0] for r in rows[:i]); return f"{9 + (30 + t) // 60}:{(30 + t) % 60:02d}"
def mixed(fr):
    fr = Fraction(fr); w, r = divmod(fr.numerator, fr.denominator)
    if r == 0: return str(w)
    return (f"{w} " if w else "") + f"{r}/{fr.denominator}"
def miles(fr):
    """every accepted way to type a distance"""
    fr = Fraction(fr); m = mixed(fr); out = [m]
    dec = fr.numerator / fr.denominator
    if fr.denominator in (1, 2, 4, 5, 10) and fr.denominator != 1:
        ds = ("%g" % dec); out += [ds]
        if " " in m: out += [m.replace(" ", "-"), m.replace(" ", " and ")]
    out2 = list(out)
    for u in ("miles", "mile", "mi"): out2 += [f"{x} {u}" for x in out]
    return out2
def pair(x, y): return [f"({x}, {y})", f"{x}, {y}", f"({x},{y})", f"{x} {y}"]
# ---------- SVG: boxes in oblique projection ----------
def _svg(w, h, body): return f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;display:block;margin:auto" font-family="Fredoka,Arial,sans-serif">{body}</svg>'
def _box(ox, oy, s, x0, z0, l, w, h, cubes, cf, ct, cs):
    dx, dy = 0.5 * s, 0.36 * s
    def P(x, y, z): return (ox + x * s + y * dx, oy - z * s - y * dy)
    def poly(pts, fill): return '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="{fill}" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>'
    def ln(a, b): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{NAVY}" stroke-width="1"/>'
    o = poly([P(x0, 0, z0), P(x0 + l, 0, z0), P(x0 + l, 0, z0 + h), P(x0, 0, z0 + h)], cf)
    o += poly([P(x0, 0, z0 + h), P(x0 + l, 0, z0 + h), P(x0 + l, w, z0 + h), P(x0, w, z0 + h)], ct)
    o += poly([P(x0 + l, 0, z0), P(x0 + l, w, z0), P(x0 + l, w, z0 + h), P(x0 + l, 0, z0 + h)], cs)
    if cubes:
        for i in range(1, l):
            o += ln(P(x0 + i, 0, z0), P(x0 + i, 0, z0 + h)) + ln(P(x0 + i, 0, z0 + h), P(x0 + i, w, z0 + h))
        for k in range(1, h):
            o += ln(P(x0, 0, z0 + k), P(x0 + l, 0, z0 + k)) + ln(P(x0 + l, 0, z0 + k), P(x0 + l, w, z0 + k))
        for j in range(1, w):
            o += ln(P(x0, j, z0 + h), P(x0 + l, j, z0 + h)) + ln(P(x0 + l, j, z0), P(x0 + l, j, z0 + h))
    return o, P
def T(x, y, t, size=16, fill=NAVY, anchor="middle"): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}">{t}</text>'
PEACH = ("#FFD9B8", "#FFEBD9", "#F2B98C")
def cubes_svg(l, w, h, s, caption, labels=None):
    W_, H_ = 480, int(h * s + w * 0.36 * s + 96)
    ox = (W_ - (l * s + w * 0.5 * s)) / 2; oy = H_ - 62
    o, P = _box(ox, oy, s, 0, 0, l, w, h, True, *PEACH)
    lab = labels or (f"{l} cubes long", f"{w} wide", f"{h} layers")
    a = P(l / 2, 0, 0); o += T(a[0], a[1] + 20, lab[0])
    a = P(l, w / 2, 0); o += T(a[0] + 10, a[1] + 14, lab[1], anchor="start")
    a = P(0, 0, h / 2); o += T(a[0] - 8, a[1] + 5, lab[2], anchor="end")
    o += T(W_ / 2, H_ - 10, caption, 18, GRAY)
    return {"kind": "svg", "svg": _svg(W_, H_, o)}
def box_svg(dl, dw, dh, s, labels, caption):
    W_, H_ = 480, int(dh * s + dw * 0.36 * s + 96)
    ox = (W_ - (dl * s + dw * 0.5 * s)) / 2; oy = H_ - 62
    o, P = _box(ox, oy, s, 0, 0, dl, dw, dh, False, *PEACH)
    a = P(dl / 2, 0, 0); o += T(a[0], a[1] + 20, labels[0])
    a = P(dl, dw / 2, 0); o += T(a[0] + 10, a[1] + 14, labels[1], anchor="start")
    a = P(0, 0, dh / 2); o += T(a[0] - 8, a[1] + 5, labels[2], anchor="end")
    o += T(W_ / 2, H_ - 10, caption, 18, GRAY)
    return {"kind": "svg", "svg": _svg(W_, H_, o)}
def steps_svg(A, B, s, labA, labB, caption):
    """A = (l, w, h) drawn units for the bottom prism, B = (l, w, h) for the top prism sitting on the left end of A."""
    W_, H_ = 480, int((A[2] + B[2]) * s + A[1] * 0.36 * s + 100)
    ox = (W_ - (A[0] * s + A[1] * 0.5 * s)) / 2; oy = H_ - 66
    o, P = _box(ox, oy, s, 0, 0, A[0], A[1], A[2], False, *PEACH)
    o2, _ = _box(ox, oy, s, 0, A[2], B[0], B[1], B[2], False, "#CFE4FA", "#E6F1FD", "#A9CBEF")
    o += o2
    a = P(A[0] / 2, 0, A[2] / 2); o += T(a[0] + (B[0] * s / 4 if B[0] < A[0] else 0), a[1] + 6, "A", 22)
    a = P(B[0] / 2, 0, A[2] + B[2] / 2); o += T(a[0], a[1] + 7, "B", 22)
    o += T(W_ / 2, H_ - 34, labA, 16) + T(W_ / 2, H_ - 12, labB, 16, "#1B5FA8")
    o = T(W_ / 2, 18, caption, 17, GRAY) + o
    return {"kind": "svg", "svg": _svg(W_, H_, o)}
# ---------- SVG: coordinate grid ----------
def grid_svg(pts=(), xmax=10, ymax=10, cell=34, caption=None, segs=(), xname="x", yname="y", mx=1, my=1, fixed=None, font=15):
    """pts = [(x, y, label, pos)] in GRID units (pos: ne, nw, se, sw). mx, my = what one grid line counts by on each axis."""
    L, B_, Tm, R = 50, 46, 20, 26
    W_ = L + xmax * cell + R; H_ = Tm + ymax * cell + B_ + (26 if caption else 0)
    X = lambda x: L + x * cell; Y = lambda y: Tm + (ymax - y) * cell
    o = ""
    for i in range(xmax + 1):
        o += f'<line x1="{X(i)}" y1="{Y(0)}" x2="{X(i)}" y2="{Y(ymax)}" stroke="{"#0A1F3D" if i == 0 else "#C7CED9"}" stroke-width="{3 if i == 0 else 1}"/>'
        o += T(X(i), Y(0) + font + 8, str(i * mx), font)
    for j in range(ymax + 1):
        o += f'<line x1="{X(0)}" y1="{Y(j)}" x2="{X(xmax)}" y2="{Y(j)}" stroke="{"#0A1F3D" if j == 0 else "#C7CED9"}" stroke-width="{3 if j == 0 else 1}"/>'
        if j: o += T(X(0) - 13, Y(j) + font * 0.35, str(j * my), font, anchor="end")
    o += T(X(xmax) + 14, Y(0) + 5, xname, font + 2, BLUE) + T(X(0) + 14, Y(ymax) - 4, yname, font + 2, BLUE)
    for (a, b) in segs:
        o += f'<line x1="{X(a[0])}" y1="{Y(a[1])}" x2="{X(b[0])}" y2="{Y(b[1])}" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/>'
    for p in pts:
        x, y, lab = p[0], p[1], p[2]; pos = p[3] if len(p) > 3 else "ne"
        ddx = 10 if "e" in pos else -10; ddy = -9 if "n" in pos else font + 5
        o += f'<circle cx="{X(x)}" cy="{Y(y)}" r="6.5" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.5"/>'
        if lab: o += f'<text x="{X(x) + ddx}" y="{Y(y) + ddy}" text-anchor="{"start" if "e" in pos else "end"}" font-size="{font + 3}" font-weight="bold" fill="{NAVY}" stroke="#fff" stroke-width="4" paint-order="stroke">{lab}</text>'
    if caption: o += T(W_ / 2, H_ - 8, caption, font + 2, GRAY)
    if fixed:  # packet: fixed print size
        return f'<svg viewBox="0 0 {W_} {H_}" width="{fixed[0]}" height="{fixed[1]}" font-family="Arial,sans-serif">{o}</svg>'
    return {"kind": "svg", "svg": _svg(W_, H_, o)}
def boxes(items, h, cols="1fr 1fr", fs=15):
    cells = "".join(f'<div class="bx" style="height:{h}in;padding:4px 8px;font-size:{fs}px">{t}</div>' for t in items)
    return {"type": "fill", "text": f'<div style="display:grid;grid-template-columns:{cols};gap:10px;font-weight:normal">{cells}</div>', "lines": 0}
def pfill(t): return {"type": "fill", "text": t, "lines": 0}
OPT = "<b>OPTIONAL and self-paced.</b> This is not part of your class lessons and your teacher does not teach it. Do it on your own if you want to, one week at a time. Aim for 85 or more so the next week opens. If it is locked, type 1111."
def save(L):
    n = L["n"]; p = os.path.normpath(os.path.join(OUT, f"ethan_L{n:02d}.json"))
    txt = json.dumps(L, ensure_ascii=False, indent=1)
    assert "—" not in txt, "em dash"
    open(p, "w").write(txt + "\n"); print("wrote", p, len(txt))
def selfcheck(L):
    """extra checks beyond validate.py"""
    P = []
    ts = L["teach"]["slides"]
    for r in L["teacher"]["plan"]:
        for a, b in re.findall(r"Class slides? (\d+)(?:–(\d+))?", r["do"]):
            for k in (a, b):
                if k and not 1 <= int(k) <= len(ts): P.append("bad slide ref " + r["do"][:40])
    refs = []
    for r in L["teacher"]["plan"]:
        for a, b in re.findall(r"Class slides? (\d+)(?:–(\d+))?", r["do"]): refs += list(range(int(a), int(b or a) + 1))
    if refs != list(range(1, len(ts) + 1)): P.append(f"plan slide refs {refs} vs {len(ts)} slides")
    def walk(o, path=""):
        if isinstance(o, dict):
            if "choices" in o:
                if len(o["choices"]) != len(o.get("no", o["choices"])): P.append("no len " + o["q"][:30])
                if o.get("no") and o["no"][o["a"]] is not None: P.append("no[a] not None " + o["q"][:30])
            for k, v in o.items(): walk(v, path + "/" + k)
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, path + f"[{i}]")
    walk(L)
    qs = []
    def collect(o):
        if isinstance(o, dict):
            if "q" in o and ("answers" in o or "choices" in o): qs.append(o["q"])
            for v in o.values(): collect(v)
        elif isinstance(o, list):
            for v in o: collect(v)
    collect(L)
    import collections
    for q, n in collections.Counter(qs).items():
        if n > 1: P.append(f"repeated question x{n}: {q[:60]}")
    items = sum(len(s["items"]) for pg in L["packet"]["pages"] for s in pg)
    print("selfcheck:", P or "clean", "| teach", len(ts), "slides", len(L["slides"]), "practice", len(L["practice"]["questions"]), "packet key", len(L["teacher"]["packet_key"]))
def pgrid(n=7, cell=17, font=9):
    """small blank grid for the printed packet (fixed size, numbers on both axes)"""
    L, B_, Tm, R = 20, 16, 8, 12
    W_, H_ = L + n * cell + R, Tm + n * cell + B_
    X = lambda x: L + x * cell; Y = lambda y: Tm + (n - y) * cell
    o = ""
    for i in range(n + 1):
        o += f'<line x1="{X(i)}" y1="{Y(0)}" x2="{X(i)}" y2="{Y(n)}" stroke="{"#000" if i == 0 else "#999"}" stroke-width="{1.6 if i == 0 else 0.6}"/>'
        o += f'<text x="{X(i)}" y="{Y(0) + 11}" text-anchor="middle" font-size="{font}">{i}</text>'
        o += f'<line x1="{X(0)}" y1="{Y(i)}" x2="{X(n)}" y2="{Y(i)}" stroke="{"#000" if i == 0 else "#999"}" stroke-width="{1.6 if i == 0 else 0.6}"/>'
        if i: o += f'<text x="{X(0) - 5}" y="{Y(i) + 3}" text-anchor="end" font-size="{font}">{i}</text>'
    o += f'<text x="{X(n) + 7}" y="{Y(0) + 3}" font-size="{font + 1}" text-anchor="middle">x</text><text x="{X(0)}" y="{Y(n) - 2}" font-size="{font + 1}" text-anchor="middle">y</text>'
    return f'<svg viewBox="0 0 {W_} {H_}" width="{W_}" height="{H_}" style="display:block;margin:2px auto 0" font-family="Arial,sans-serif">{o}</svg>', H_
