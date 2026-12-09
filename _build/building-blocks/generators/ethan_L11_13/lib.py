# Shared helpers for Ethan Lessons 11-13 generators.
import json, math, re
from fractions import Fraction as Fr
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
PW = "https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/"
NAVY, BLUE, GOLD, GRAY, RED, GREEN = "#0A1F3D", "#2E86DE", "#C9A84C", "#5b6578", "#C0392B", "#10AC84"
OPT = "<b>OPTIONAL and self-paced.</b> This is not part of your class lessons and your teacher does not teach it. Do it on your own if you want to, one week at a time. Aim for 85 or more so the next week opens. If it is locked, type 1111."

def F(q, answers, why, no, hint=None, ph=None, visual=None):
    if isinstance(answers, str): answers = [answers]
    answers = [str(a) for a in answers]
    assert all(len(a) <= 30 for a in answers), answers
    assert "____" in q or "?" in q, q
    d = {"type": "fill", "q": q, "answers": answers, "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d

def M(q, right, wrongs, pos, why, visual=None):
    """right = correct choice text; wrongs = [(text, why-not), ...]; pos = index of the correct choice."""
    ch = [w[0] for w in wrongs]; no = [w[1] for w in wrongs]
    ch.insert(pos, right); no.insert(pos, None)
    assert len(set(ch)) == len(ch) and len(ch) >= 3 and all(n for i, n in enumerate(no) if i != pos), q
    d = {"q": q}
    if visual: d["visual"] = visual
    d.update({"choices": ch, "a": pos, "why": why, "no": no})
    return d

def P(text): return {"kind": "passage", "text": text}
def BT(text, sub=None):
    d = {"kind": "bigtext", "text": text}
    if sub: d["sub"] = sub
    return d
def EM(t): return {"kind": "emoji", "text": t}
def SVG(s): return {"kind": "svg", "svg": s}
def W(word, pos, meaning, example, emoji): return {"word": word, "pos": pos, "meaning": meaning, "example": example, "emoji": emoji}
def notes(do=None, say=None, ask=None, listen=None):
    return {k: v for k, v in (("do", do), ("say", say), ("ask", ask), ("listen", listen)) if v}
def S(type_, **kw):
    d = {"type": type_}; d.update({k: v for k, v in kw.items() if v is not None}); return d
def steps(*t): return [{"text": x} for x in t]

def svg_open(h, w=480): return f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;display:block;margin:auto" font-family="Fredoka,Arial,sans-serif">'
def T(x, y, s, size=16, fill=NAVY, anchor="middle", bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"' + (' font-weight="bold"' if bold else '') + f'>{s}</text>'
def LN(x1, y1, x2, y2, c=NAVY, w=2.5, dash=None):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def RC(x, y, w, h, fill="#FFFFFF", c=NAVY, sw=1.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>'

def tape(den, n, thing="pan", caption=None):
    """1/den of a whole shared among n: whole bar cut into den parts; first part cut into n shares."""
    x0, wd, y = 20, 440, 34; pw = wd / den; s = svg_open(150)
    s += T(240, 20, f"1 whole {thing}", 15, GRAY)
    for i in range(den):
        s += RC(x0 + i * pw, y, pw, 54, "#FFFFFF")
        if i: s += T(x0 + i * pw + pw / 2, y + 32, f"1/{den}", 15, GRAY)
    sw = pw / n
    for j in range(n):
        s += RC(x0 + j * sw, y, sw, 54, BLUE if j == 0 else "#BBD9F5")
    for i in range(den):
        if i:
            for j in range(1, n): s += LN(x0 + i * pw + j * sw, y, x0 + i * pw + j * sw, y + 54, "#9aa5b5", 1, "4 3")
    s += T(x0 + pw / 2, y + 74, f"1/{den} cut into {n} shares", 14, NAVY)
    s += T(240, 138, caption or f"The whole {thing} now has {den} × {n} = {den*n} equal pieces. One share = 1/{den*n}.", 15, GRAY)
    return SVG(s + "</svg>")

def numline(whole, den, unit="", caption=None):
    """0..whole with ticks every 1/den and a jump arc for every piece."""
    x0, x1, y = 26, 454, 70; n = whole * den; st = (x1 - x0) / n; s = svg_open(140)
    s += LN(x0, y, x1, y, NAVY, 3)
    for i in range(n + 1):
        x = x0 + i * st; big = i % den == 0
        s += LN(x, y - (12 if big else 6), x, y + (12 if big else 6), NAVY, 2.5 if big else 1.5)
        if big: s += T(x, y + 32, f"{i//den}{unit}", 16)
        if i < n: s += f'<path d="M {x:.1f} {y-8} Q {x+st/2:.1f} {y-34} {x+st:.1f} {y-8}" fill="none" stroke="{BLUE}" stroke-width="2"/>'
    for k in range(whole):
        s += T(x0 + (k + 0.5) * den * st, 22, f"{den} jumps", 14, BLUE)
    s += T(240, 130, caption or f"Each jump is 1/{den}. {whole} × {den} = {n} jumps from 0 to {whole}.", 15, GRAY)
    return SVG(s + "</svg>")

def fr(fs, *units):
    out = [fs]
    for u in units: out.append(f"{fs} {u}")
    return out
def dec(x, *units, money=False):
    """Acceptable typed forms for a decimal answer."""
    s = f"{x:.2f}" if money else (("%f" % x).rstrip("0").rstrip("."))
    out = [s]
    for u in units: out.append(f"{s} {u}")
    return out

def task_list(n, wk, words, math_tip, read_tip):
    nn = f"{n:02d}"
    return [
     f'Wednesday (after class): do the <a href="lesson-{nn}.html">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.',
     f'Thursday: do <a href="{PW}week{wk}/reading.html" target="_blank">Pathways Week {wk} Reading</a>. {read_tip} Read every choice before you pick. Aim for 85. If it is locked, type 1111.',
     f'Friday: do the <a href="practice-{nn}.html">Practice</a> set. Then print the <a href="packet-{nn}.html">Packet</a> and do <b>page 1</b>. On your index cards, write what these {len(words)} words mean from memory: <b>{", ".join(words)}</b>. Check your cards on the Word Power slide.',
     f'Saturday: do <a href="{PW}week{wk}/math.html" target="_blank">Pathways Week {wk} Math</a>. {math_tip} Aim for 85. If it is locked, type 1111.',
     f'Sunday: do <b>page 2</b> of the <a href="packet-{nn}.html">Packet</a>.',
     f'Monday is your retake day: if Pathways Week {wk} Math or Reading is under 85, retake it (you get new questions). If both are 85 or more, take Monday off.',
     f'Tuesday: do the <a href="practice-{nn}.html">Practice</a> set again. You get a new set of questions.']

def plan(rows):
    """rows = [(minutes, block title, do)]; builds 0:00-1:00 with clock labels from 9:30."""
    out = []; t = 0
    for m, block, do in rows:
        a, b = t, t + m
        clock = f"{9 + (30 + a) // 60}:{(30 + a) % 60:02d}"
        out.append({"time": f"{a//60}:{a%60:02d}–{b//60}:{b%60:02d}", "block": f"{clock} · {block}", "do": do}); t = b
    assert t == 60, t
    return out

def boxes(items, h):
    """Packet work boxes in a 2-column grid (same markup as the exemplar packets)."""
    s = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;font-weight:normal">'
    for it in items: s += f'<div class="bx" style="height:{h}in;padding:4px 8px;font-size:15px">{it}</div>'
    return {"type": "fill", "text": s + "</div>", "lines": 0}

def save(L):
    n = L["n"]; p = f"{OUT}ethan_L{n:02d}.json"
    # sanity: class slide count, check sets
    chk = [s for s in L["slides"] if s["type"] == "check"][0]
    for k, QS in enumerate(chk["sets"], 1):
        assert len(QS) == 10, (k, len(QS))
        assert sum(q.get("type") == "fill" for q in QS) >= 5, k
    qs = []
    def walk(o):
        if isinstance(o, dict):
            if "q" in o and ("answers" in o or "choices" in o): qs.append(o["q"])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(L)
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, dup
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    print("wrote", p, len(json.dumps(L, ensure_ascii=False)), "chars; class slides:", len(L["teach"]["slides"]), "after-class slides:", len(L["slides"]), "practice:", len(L["practice"]["questions"]))

# ---------- decimals (Lesson 12) ----------
from decimal import Decimal as D
def dstr(x):
    s = format(D(str(x)).normalize(), "f")
    return s
def ldiv(dividend, divisor):
    """Monospace long division for a decimal dividend (string, may carry extra zeros) ÷ whole divisor, exact."""
    ds = str(dividend); pt = ds.index(".") if "." in ds else None
    digs = ds.replace(".", ""); off = len(str(divisor)) + 1
    c = off + pt if pt is not None else None
    def place(txt, end, minus=False):
        # txt's last char sits in pointless column end-1; shift columns at/after the point by one
        row = {}
        for k, ch in enumerate(txt):
            col = end - len(txt) + k
            row[col + (1 if c is not None and col >= c else 0)] = ch
        if minus: row[min(row) - 1] = "-"
        return "".join(row.get(x, " ") for x in range(max(row) + 1))
    rows = []; q = ""; r = 0; started = False
    for i, ch in enumerate(digs):
        cur = r * 10 + int(ch); qd = cur // divisor; q += str(qd)
        if qd or started:
            started = True; prod = qd * divisor; end = off + i + 1
            rows.append(place(str(prod), end, True)); r = cur - prod
            if i + 1 < len(digs): rows.append(place((str(r) if r else "") + digs[i + 1], end + 1))
            else: rows.append(place(str(r), end))
        else: r = cur
    assert r == 0, (dividend, divisor)
    ip = pt if pt is not None else len(digs)
    qs = q[:ip].lstrip("0") or "0"
    qtxt = " " * (len(q[:ip]) - len(qs)) + qs + ("." + q[ip:] if pt is not None else "")
    lines = [" " * off + qtxt, f"{divisor})" + ds] + rows
    return {"kind": "longdiv", "text": "\n".join(x.rstrip() for x in lines)}
