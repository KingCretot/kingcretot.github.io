# Second-review fixes for Ethan Lessons 11-13. Loads data/ethan_LNN.json, applies exact asserted edits, saves.
# Never re-runs the writer's generators. Each fix script refuses to run twice (sentinel check).
import json
from math import cos, sin, radians
BASE = "/home/claude/bb-src/_build/building-blocks/data/ethan_L%d.json"
NAVY, BLUE, GOLD, GRAY, RED = "#0A1F3D", "#2E86DE", "#C9A84C", "#5b6578", "#C0392B"

class Fx:
    def __init__(s, n):
        s.n = n; s.d = json.load(open(BASE % n)); s.ops = 0
    def _walk(s, path):
        o = s.d
        for k in path[:-1]: o = o[k]
        return o, path[-1]
    def get(s, path):
        o, k = s._walk(path); return o[k]
    def setv(s, path, old, new):
        """replace a whole value; the current value must equal old"""
        o, k = s._walk(path)
        assert o[k] == old, "L%d %r: expected %r, found %r" % (s.n, path, old, o[k])
        o[k] = new; s.ops += 1
    def rep(s, path, old, new, count=1):
        """replace a substring inside one string; it must occur exactly count times"""
        o, k = s._walk(path); cur = o[k]
        assert isinstance(cur, str), "L%d %r is not a string" % (s.n, path)
        assert cur.count(old) == count, "L%d %r: %r found %d times (want %d) in %r" % (s.n, path, old, cur.count(old), count, cur)
        o[k] = cur.replace(old, new); s.ops += 1
    def done(s, sentinel):
        return sentinel in json.dumps(s.d, ensure_ascii=False)
    def save(s):
        with open(BASE % s.n, "w") as f: json.dump(s.d, f, ensure_ascii=False, indent=1)
        print("L%d saved, %d edits" % (s.n, s.ops))

# ---- figure helpers copied unchanged from generators/ethan_L11_13 (lib.py, l13.py) so a new figure matches the others ----
def svg_open(h, w=480): return f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;display:block;margin:auto" font-family="Fredoka,Arial,sans-serif">'
def T(x, y, t, size=16, fill=NAVY, anchor="middle", bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"' + (' font-weight="bold"' if bold else '') + f'>{t}</text>'
def LN(x1, y1, x2, y2, c=NAVY, w=2.5):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"/>'
def pt(cx, cy, r, a): return cx + r * cos(radians(a)), cy - r * sin(radians(a))
def rays_fig(dirs, arcs, h=210, cy=None, cap=None):
    cx = 240; cy = cy or h - 46; R = 150; s = svg_open(h)
    for a1, a2, lab, r in arcs:
        x0, y0 = pt(cx, cy, r, a1); x1, y1 = pt(cx, cy, r, a2); big = 1 if a2 - a1 > 180 else 0
        s += f'<path d="M {x0:.1f} {y0:.1f} A {r} {r} 0 {big} 0 {x1:.1f} {y1:.1f}" fill="none" stroke="{GOLD}" stroke-width="3"/>'
        xm, ym = pt(cx, cy, r + 22, (a1 + a2) / 2); s += T(xm, ym + 6, lab, 20, RED if lab == "?" else NAVY, bold=True)
    for a in dirs:
        x, y = pt(cx, cy, R, a); s += LN(cx, cy, x, y, NAVY, 3.5)
        xa, ya = pt(cx, cy, R, a); x1, y1 = pt(cx, cy, R - 12, a + 3.5); x2, y2 = pt(cx, cy, R - 12, a - 3.5)
        s += f'<polygon points="{xa:.1f},{ya:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="{NAVY}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="5" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.5"/>'
    if cap: s += T(240, h - 8, cap, 14, GRAY)
    return {"kind": "svg", "svg": s + "</svg>"}
def fig_around(a, b):
    """Three angles fill the space around a point: a, b and ?."""
    return rays_fig([90, 90 - a + 360 if a > 90 else 90 - a, 90 + b], [((90 - a), 90, f"{a}°", 44), (90, 90 + b, f"{b}°", 44), (90 + b, 360 + 90 - a, "?", 44)], h=320, cy=160, cap="Three angles fill the space all the way around the point.")
