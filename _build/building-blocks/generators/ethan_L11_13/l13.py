import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/ethan_L11_13")
from lib import *
from math import cos, sin, radians

TITLE = "The Capital Street Survey and The Lot on Linden Street"
PH_N, PH_D = "Type a number", "Example: 2.5"
def deg(n): return [str(n), f"{n}°"]
def pt(cx, cy, r, a): return cx + r * cos(radians(a)), cy - r * sin(radians(a))

# ---------- figures ----------
def fig_lsr(kind, n1, n2):
    """line / segment / ray through two named points (one clear answer: arrows and endpoints are drawn)."""
    s = svg_open(86); y = 46; x1, x2 = 150, 330
    def arrow(x, d): return f'<polygon points="{x},{y} {x-12*d},{y-7} {x-12*d},{y+7}" fill="{NAVY}"/>'
    a = 60 if kind == "line" else x1; b = 420 if kind in ("line", "ray") else x2
    s += LN(a, y, b, y, NAVY, 3.5)
    if kind == "line": s += arrow(48, -1)
    if kind in ("line", "ray"): s += arrow(432, 1)
    for x, n in ((x1, n1), (x2, n2)):
        s += f'<circle cx="{x}" cy="{y}" r="6" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.5"/>' + T(x, y - 16, n, 20, NAVY, bold=True)
    cap = {"line": "arrows on both ends", "segment": "two endpoints, no arrows", "ray": f"one endpoint ({n1}), one arrow"}[kind]
    return SVG(s + T(240, 80, cap, 14, GRAY) + "</svg>")
def fig_three():
    s = svg_open(190)
    def arrow(x, y, d): return f'<polygon points="{x},{y} {x-12*d},{y-7} {x-12*d},{y+7}" fill="{NAVY}"/>'
    rows = [("line BC", "line", "B", "C", "no endpoints · forever both ways"), ("line segment DE", "segment", "D", "E", "2 endpoints · you can measure it"), ("ray FG", "ray", "F", "G", "1 endpoint · forever one way")]
    for i, (name, kind, n1, n2, cap) in enumerate(rows):
        y = 28 + i * 60; x1, x2 = 60, 170
        a = 20 if kind == "line" else x1; b = 210 if kind != "segment" else x2
        s += LN(a, y, b, y, NAVY, 3.5)
        if kind == "line": s += arrow(10, y, -1)
        if kind != "segment": s += arrow(220, y, 1)
        for x, n in ((x1, n1), (x2, n2)):
            s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.5"/>' + T(x, y - 12, n, 17, NAVY, bold=True)
        s += T(240, y - 2, name, 17, NAVY, "start", True) + T(240, y + 18, cap, 13, GRAY, "start")
    return SVG(s + "</svg>")
def fig_map(names=("a", "b", "c", "d"), flip=False):
    """Two parallel lines, one perpendicular to both (square corners marked), one slanted."""
    A, B, C, Dn = names; s = svg_open(200)
    def sq(x, y): return f'<rect x="{x}" y="{y}" width="13" height="13" fill="none" stroke="{RED}" stroke-width="2"/>'
    if not flip:
        s += LN(30, 55, 450, 55, NAVY, 4) + LN(30, 145, 450, 145, NAVY, 4) + LN(150, 10, 150, 190, BLUE, 4) + LN(250, 190, 420, 10, GOLD, 4)
        s += sq(150, 42) + sq(150, 132)
        s += T(18, 60, A, 20, NAVY, bold=True) + T(18, 150, B, 20, NAVY, bold=True) + T(150, 204 - 6, "", 1) + T(136, 24, C, 20, BLUE, bold=True) + T(436, 24, Dn, 20, "#9a7b1c", bold=True)
    else:
        s += LN(120, 10, 120, 190, NAVY, 4) + LN(250, 10, 250, 190, NAVY, 4) + LN(30, 120, 450, 120, BLUE, 4) + LN(300, 190, 440, 20, GOLD, 4)
        s += sq(120, 107) + sq(250, 107)
        s += T(106, 26, A, 20, NAVY, bold=True) + T(236, 26, B, 20, NAVY, bold=True) + T(40, 112, C, 20, BLUE, bold=True) + T(452, 34, Dn, 20, "#9a7b1c", bold=True)
    return SVG(s + "</svg>")
def protractor(theta, base="right", show=None):
    """theta = direction of the second ray, counterclockwise from the right end. base='right' -> read the inner (red) scale = theta;
    base='left' -> read the outer (blue) scale = 180 - theta."""
    assert theta % 10 == 0
    cx, cy, R = 240, 232, 196; s = svg_open(282)
    s += f'<path d="M {cx-R} {cy} A {R} {R} 0 0 1 {cx+R} {cy} Z" fill="#F3F8FF" stroke="{NAVY}" stroke-width="2"/>'
    tk = f'<g stroke="{NAVY}" stroke-width="1.3">'; ob = f'<g font-size="12" font-weight="bold" text-anchor="middle" fill="{BLUE}">'; ib = f'<g font-size="12" font-weight="bold" text-anchor="middle" fill="{RED}">'
    for a in range(0, 181, 5):
        big = a % 10 == 0; x1, y1 = pt(cx, cy, R, a); x2, y2 = pt(cx, cy, R - (12 if big else 7), a)
        tk += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>'
        if big:
            xo, yo = pt(cx, cy, R - 25, a); xi, yi = pt(cx, cy, R - 47, a)
            up = 9 if a in (0, 180) else 0
            ob += f'<text x="{xo:.0f}" y="{yo+4-up:.0f}">{180-a}</text>'; ib += f'<text x="{xi:.0f}" y="{yi+4-up:.0f}">{a}</text>'
    s += tk + "</g>" + ob + "</g>" + ib + "</g>"
    s += f'<circle cx="{cx}" cy="{cy}" r="4" fill="{NAVY}"/>'
    bx = cx + R + 30 if base == "right" else cx - R - 30
    s += LN(cx, cy, bx, cy, GREEN, 4)
    # the second ray leaves the number band clear so both rows stay readable where it crosses
    xa, ya = pt(cx, cy, R - 60, theta); s += LN(cx, cy, xa, ya, GREEN, 4)
    xb, yb = pt(cx, cy, R, theta); x2, y2 = pt(cx, cy, R + 28, theta); s += LN(xb, yb, x2, y2, GREEN, 4)

    if show is not None:
        xm, ym = pt(cx, cy, 70, theta / 2 if base == "right" else (180 + theta) / 2); s += T(xm, ym, f"{show}°", 22, NAVY, bold=True)
    s += T(240, 258, "outer numbers are blue · inner numbers are red", 14, GRAY)
    zero = "red 0 (right side)" if base == "right" else "blue 0 (left side)"
    s += T(240, 276, f"The base ray passes through the {zero}.", 14, GRAY)
    return SVG(s + "</svg>")
def prot_q(theta, base, lead="Read the protractor."):
    m = theta if base == "right" else 180 - theta; other = 180 - m
    scale = "red (inner)" if base == "right" else "blue (outer)"
    kind = "acute" if m < 90 else "obtuse"
    return F(f"{lead} Find the 0 that the base ray passes through. Then type the angle’s measure: <b>____°</b>", deg(m),
        f"The base ray passes through the {scale.split()[0]} 0, so read the {scale} numbers: <b>{m}°</b>. Check: the angle is {'narrower' if m < 90 else 'wider'} than a square corner, so it is {kind}. {m}° makes sense, and {other}° does not.",
        f"Find the 0 on the base ray first. Is it red or blue? Read ONLY that color where the other ray crosses the scale.",
        f"The 0 on the base ray is {scale.split()[0]}.", PH_N, protractor(theta, base))
def rays_fig(dirs, arcs, square=None, names=None, h=210, cy=None, cap=None):
    """Rays from one vertex. dirs = directions (deg, counterclockwise from east). arcs = [(a_from, a_to, label, radius)]."""
    cx = 240; cy = cy or h - 46; R = 150; s = svg_open(h)
    for a1, a2, lab, r in arcs:
        if a2 - a1 == 90 and lab == "□":
            x0, y0 = pt(cx, cy, 20, a1); x1, y1 = pt(cx, cy, 28.3, a1 + 45); x2, y2 = pt(cx, cy, 20, a2)
            s += f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" fill="none" stroke="{RED}" stroke-width="2.5"/>'; continue
        x0, y0 = pt(cx, cy, r, a1); x1, y1 = pt(cx, cy, r, a2); big = 1 if a2 - a1 > 180 else 0
        s += f'<path d="M {x0:.1f} {y0:.1f} A {r} {r} 0 {big} 0 {x1:.1f} {y1:.1f}" fill="none" stroke="{GOLD}" stroke-width="3"/>'
        xm, ym = pt(cx, cy, r + 22, (a1 + a2) / 2); s += T(xm, ym + 6, lab, 20, RED if lab == "?" else NAVY, bold=True)
    for i, a in enumerate(dirs):
        x, y = pt(cx, cy, R, a); s += LN(cx, cy, x, y, NAVY, 3.5)
        xa, ya = pt(cx, cy, R, a); x1, y1 = pt(cx, cy, R - 12, a + 3.5); x2, y2 = pt(cx, cy, R - 12, a - 3.5)
        s += f'<polygon points="{xa:.1f},{ya:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="{NAVY}"/>'
        if names and names[i]:
            xn, yn = pt(cx, cy, R + 14, a); s += T(xn, yn + 6, names[i], 17, GRAY, bold=True)
    s += f'<circle cx="{cx}" cy="{cy}" r="5" fill="{BLUE}" stroke="{NAVY}" stroke-width="1.5"/>'
    if cap: s += T(240, h - 8, cap, 14, GRAY)
    return SVG(s + "</svg>")
def fig_split(a, b, ask="whole"):
    """Ray BC splits angle ABD into a (lower) and b (upper)."""
    arcs = [(0, a, f"{a}°" if ask != "a" else "?", 62), (a, a + b, f"{b}°" if ask != "b" else "?", 86)]
    return rays_fig([0, a, a + b], arcs, names=["D", "C", "A"], h=230, cap="Ray BC splits angle ABD into two parts. B is the vertex.")
def fig_line(known):
    """A ray stands on a straight line: known angle on the right, ? on the left."""
    return rays_fig([0, 180, known], [(0, known, f"{known}°", 60), (known, 180, "?", 60)], h=200, cap="The two angles sit on a straight line.")
def fig_right(parts):
    """A right angle split by rays. parts = known parts from the bottom; the last part is the ?."""
    dirs = [0, 90]; arcs = [(0, 90, "□", 0)]; t = 0
    for i, p in enumerate(parts):
        arcs.append((t, t + p, f"{p}°", 70 + 22 * (i % 2))); t += p; dirs.append(t)
    arcs.append((t, 90, "?", 70 + 22 * (len(parts) % 2)))
    return rays_fig(dirs, arcs, h=230, cap="The small square shows a right angle.")
def fig_around(a, b):
    """Three angles fill the space around a point: a, b and ?."""
    return rays_fig([90, 90 - a + 360 if a > 90 else 90 - a, 90 + b], [((90 - a), 90, f"{a}°", 44), (90, 90 + b, f"{b}°", 44), (90 + b, 360 + 90 - a, "?", 44)], h=320, cy=160, cap="Three angles fill the space all the way around the point.")
def fig_types():
    s = svg_open(150)
    for i, (a, name, sub) in enumerate([(40, "acute", "less than 90°"), (90, "right", "exactly 90°"), (125, "obtuse", "between 90° and 180°"), (180, "straight", "exactly 180°")]):
        cx = 62 + i * 120 if a < 180 else 62 + i * 120; cy = 86; r = 50
        if a == 125: cx += 14
        x1, y1 = pt(cx, cy, r, 0); x2, y2 = pt(cx, cy, r, a)
        s += LN(cx, cy, x1, y1, NAVY, 3) + LN(cx, cy, x2, y2, NAVY, 3)
        if a == 90: s += f'<rect x="{cx}" y="{cy-11}" width="11" height="11" fill="none" stroke="{RED}" stroke-width="2"/>'
        elif a < 180:
            xa, ya = pt(cx, cy, 20, 0); xb, yb = pt(cx, cy, 20, a); s += f'<path d="M {xa:.1f} {ya:.1f} A 20 20 0 0 0 {xb:.1f} {yb:.1f}" fill="none" stroke="{GOLD}" stroke-width="3"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="4" fill="{BLUE}"/>'
        px = 62 + i * 120
        s += T(px, 112, f"{name}: {a}°", 15, NAVY, bold=True) + T(px, 130, sub, 11.5, GRAY)
    return SVG(s + "</svg>")
def fig_city():
    s = svg_open(210)
    for y in (40, 100, 160): s += LN(20, y, 460, y, "#9aa5b5", 6)
    for x in (90, 200, 310, 420): s += LN(x, 10, x, 190, "#9aa5b5", 6)
    s += LN(40, 190, 400, 10, GOLD, 7)
    s += f'<rect x="90" y="27" width="13" height="13" fill="none" stroke="{RED}" stroke-width="2.5"/>' + T(124, 32, "90°", 15, RED, bold=True)
    s += T(268, 92, "27°", 15, NAVY, bold=True) + T(196, 92, "153°", 15, NAVY, bold=True)
    return SVG(s + T(240, 206, "Gray streets make a grid. The gold avenue cuts across it.", 13, GRAY) + "</svg>")

# ---------- auto-checked item builders ----------
def miss_line(known, lead="The two angles sit on a straight line. Find the missing angle:"):
    m = 180 - known
    return F(f"{lead} <b>____°</b>", deg(m), f"Whole: a straight angle is 180°. Subtract the part you know: 180 − {known} = <b>{m}°</b>. Check: {known} + {m} = 180.",
        "What is the WHOLE here: 90°, 180° or 360°? A straight line is a straight angle. Subtract the part you know.", f"180 − {known}.", PH_N, fig_line(known))
def miss_right(parts, lead="The small square shows a right angle. Find the missing angle:"):
    m = 90 - sum(parts); assert m > 0; add = " + ".join(map(str, parts))
    return F(f"{lead} <b>____°</b>", deg(m), f"Whole: a right angle is 90°. " + (f"Add the parts you know: {add} = {sum(parts)}. " if len(parts) > 1 else "") + f"Subtract: 90 − {sum(parts)} = <b>{m}°</b>. Check: {add} + {m} = 90.",
        "What is the WHOLE here: 90°, 180° or 360°? The square marks a right angle. Subtract the parts you know.", f"90 − {sum(parts)}.", PH_N, fig_right(parts))
def miss_around(a, b, lead="Three angles fill the space all the way around a point. Find the missing angle:"):
    m = 360 - a - b; assert m > 0
    return F(f"{lead} <b>____°</b>", deg(m), f"Whole: all the way around a point is 360°. Add the parts you know: {a} + {b} = {a+b}. Subtract: 360 − {a+b} = <b>{m}°</b>. Check: {a} + {b} + {m} = 360.",
        "What is the WHOLE here: 90°, 180° or 360°? All the way around is a full turn. Add the two parts you know, then subtract.", f"{a} + {b} = {a+b}.", PH_N, fig_around(a, b))
def add_split(a, b, lead="Ray BC splits angle ABD into two parts."):
    return F(f"{lead} What is the measure of the whole angle ABD? <b>____°</b>", deg(a + b), f"The whole angle is the sum of its parts: {a} + {b} = <b>{a+b}°</b>.", "The parts do not overlap, so add them.", f"{a} + {b}.", PH_N, fig_split(a, b))
def clock(hr, lead=""):
    sp = min(hr, 12 - hr); m = sp * 30
    return F(f"{lead}A clock shows exactly <b>{hr}:00</b>. What is the smaller angle between the hour hand and the minute hand? <b>____°</b>", deg(m),
        f"A clock is a full turn, 360°, split into 12 equal spaces: 360 ÷ 12 = 30° for each space. At {hr}:00 the hands are {sp} space{'s' if sp > 1 else ''} apart: {sp} × 30 = <b>{m}°</b>.",
        "Step 1: how many degrees from one clock number to the next? (360 ÷ 12) Step 2: count the spaces between the hands and multiply.", f"The hands are {sp} space{'s' if sp > 1 else ''} apart.", PH_N)
def turn(num, den, lead="", what="A full turn is 360°."):
    m = Fr(360 * num, den); assert m.denominator == 1; m = int(m)
    how = f"360 ÷ {den} = <b>{m}°</b>" if num == 1 else f"360 ÷ {den} = {360//den}, and {num} × {360//den} = <b>{m}°</b>"
    return F(f"{lead}{what} How many degrees is <b>{num}/{den}</b> of a full turn? <b>____°</b>", deg(m), f"Find {num}/{den} of 360: {how}.", f"A full turn is 360°. Find {num}/{den} of 360" + (": divide by the denominator." if num == 1 else ": divide by the denominator, then multiply by the numerator."), f"360 ÷ {den} = {360//den}.", PH_N)
def avenue(k, q):
    other = 180 - k; assert other % 2 == 0
    return F(q, deg(other // 2), f"Step 1: the two angles on that side make a straight angle. 180 − {k} = {other}°. Step 2: the signpost line splits it into two equal angles: {other} ÷ 2 = <b>{other//2}°</b>. Check: {k} + {other//2} + {other//2} = 180.",
        "Two steps. First find the OTHER angle on the straight street (the whole is 180°). Then split it into two equal parts.", f"180 − {k} = {other}.", PH_N)
def clicks(per, right, back, q):
    net = right - back; m = per * net
    return F(q, deg(m), f"Step 1: {right} clicks one way and {back} back leaves {right} − {back} = {net} clicks. Step 2: {net} × {per} = <b>{m}°</b>.", "Two steps. First find how many clicks it is from the start. Then multiply by the degrees in one click.", f"{right} − {back} = {net} clicks.", PH_N)
def fig_q(kind, n1, n2, lead="Look at the figure."):
    a = {"line": ["line", "a line", f"line {n1}{n2}"], "segment": ["line segment", "segment", "a line segment", f"line segment {n1}{n2}"], "ray": ["ray", "a ray", f"ray {n1}{n2}"]}[kind]
    why = {"line": "It has arrows on both ends and no endpoints, so it goes on forever both ways. It is a <b>line</b>.", "segment": "It has two endpoints and no arrows, so it has a length you can measure. It is a <b>line segment</b>.", "ray": f"It has one endpoint ({n1}) and one arrow, so it goes on forever one way. It is a <b>ray</b>."}[kind]
    return F(f"{lead} Is it a line, a line segment or a ray? Type your answer: ____", a, why, "Count the endpoints and the arrows. Two arrows: line. Two endpoints: line segment. One of each: ray.", "Count the arrows.", "line, line segment or ray", fig_lsr(kind, n1, n2))

# ---------- vocabulary ----------
MW = [W("line segment", "noun", "A part of a line with two endpoints. It has a length you can measure.", "A crosswalk stripe from curb to curb is a <b>line segment</b>.", "📏"),
      W("ray", "noun", "A part of a line with one endpoint. It goes on forever in one direction. Name the endpoint first.", "A beam from a flashlight is like a <b>ray</b>.", "🔦"),
      W("parallel lines", "noun", "Lines that are always the same distance apart. They never meet.", "The two rails of a train track are <b>parallel lines</b>.", "🛤️"),
      W("perpendicular lines", "noun", "Lines that meet to make right angles (square corners).", "On a grid, a numbered street is <b>perpendicular</b> to a lettered street.", "➕"),
      W("vertex", "noun", "The point where the two rays of an angle meet.", "Put the center hole of the protractor on the <b>vertex</b>.", "📍"),
      W("acute angle", "noun", "An angle that is less than 90°. It is narrower than a square corner.", "A 40° corner is an <b>acute angle</b>.", "🔻"),
      W("obtuse angle", "noun", "An angle that is more than 90° but less than 180°. It is wider than a square corner.", "A 125° corner is an <b>obtuse angle</b>.", "🪭")]
RW = [W("claim", "noun", "The main opinion a writer wants you to accept. People could disagree with it.", "Marcus’s <b>claim</b>: the city should make a play street.", "📣"),
      W("reason", "noun", "A statement that tells WHY the writer believes the claim.", "<b>Reason</b>: kids on our block need room to move.", "💭"),
      W("counterclaim", "noun", "The other side’s opinion. A fair writer states it without calling names.", "<b>Counterclaim</b>: some shop owners say customers need to drive up.", "↔️"),
      W("rebuttal", "noun", "An answer to the counterclaim. It shows why the writer’s claim is still stronger.", "<b>Rebuttal</b>: however, the parking lot would stay open.", "🛡️")]
WORDS = [w["word"] for w in MW + RW]

PLAY = ("<b>A Play Street for Linden Street</b><br><i>an opinion letter by Marcus Reed, fifth grader</i><br>"
 "(1) Dear Members of the City Council: Linden Street in Detroit has shops, a bus stop and busy sidewalks, but it has no safe place to play. My claim is this: the city should close one block of Linden Street to cars every Saturday morning in the summer and make it a play street.<br>"
 "(2) First, kids on our block need room to move. The nearest park is more than a mile away, and 46 children live on our block.<br>"
 "(3) Second, a play street brings neighbors together. Mr. Ortiz, the gym teacher at Ash Avenue Elementary, says he would lead games there, and “parents would finally get to meet each other.”<br>"
 "(4) Some shop owners argue that closing the street will keep customers away. That is a fair worry. However, the street would close only from 9:00 to noon, and the parking lot behind the shops would stay open.<br>"
 "(5) For these reasons, I urge you to vote yes on the Linden Street play street.")
OPEN = ("<span style=\"font-size:15px;color:#5b6578\">A letter from the other side</span><br><b>Keep Linden Street Open</b><br><i>an opinion letter by Harold Lin, owner of Lin’s Hardware</i><br>"
 "(1) Dear Members of the City Council: I own Lin’s Hardware. I believe Linden Street should stay open to cars on Saturday mornings.<br>"
 "(2) My main reason is that Saturday morning is our busiest time. Last Saturday, 63 of my 90 customers came before noon.<br>"
 "(3) Deliveries are another reason. A truck brings lumber to my store every Saturday at 10:00, and it cannot unload a block away.<br>"
 "(4) I know that children need a place to play, and I like the idea of a play street. Still, playing is fun, but work matters more.<br>"
 "(5) Please keep Linden Street open.")
def para(head, body): return f"<span style=\"font-size:15px;color:#5b6578\">{head}</span><br>" + body
BENCH = para("Argument 1", "<b>Benches for the Bus Stop</b><br>(1) The city should put two benches at the Linden Street bus stop. (2) First, many riders need a place to rest. (3) On Monday morning, I counted 14 people waiting, and 5 of them were more than 70 years old. (4) Some people say that benches cost too much. (5) However, Lin’s Hardware has offered to build both benches for free. (6) Benches would make our bus stop kinder for everyone.")
MURAL = para("Argument 2", "<b>A Mural for the Wall</b><br>(1) The blank wall beside Lin’s Hardware should become a mural painted by students. (2) First, a mural would make the street more welcoming. (3) Second, it would cut down on graffiti. (4) After a mural went up on Ash Avenue, the owner there had to clean off graffiti only 2 times in a year instead of 11. (5) Some neighbors argue that paint costs too much. (6) However, the art teacher, Mr. Dale, says a paint store has promised to give 20 gallons.")
SLOW = para("Argument 3", "<b>Slow Down on Linden Street</b><br>(1) The city should lower the speed limit on Linden Street to 20 miles per hour. (2) My main reason is that children cross this street every day. (3) Ash Avenue Elementary is one block away, and a crossing guard counted 96 students walking across Linden Street in one morning. (4) Some drivers say a lower limit will make them late. (5) However, the street is only four blocks long, so driving slower adds less than one minute. (6) Please vote for a safer street.")

# =============== CLASS LESSON ===============
teach = [
S("hello", title=TITLE, text="Imani is 11. She lives in Washington, D.C. This week she helps her uncle, Mr. Adeyemi, a land surveyor who measures streets and corners for the city. Every corner is a geometry lesson: <b>lines</b>, <b>rays</b> and <b>angles</b>. Then you read letters from neighbors in Detroit who are trying to win an <b>argument</b> the fair way.",
  visual=EM("🏛️📐🧭⚖️"),
  notes=notes(do="Before class: check his Lesson 12 Show What You Know score and his Pathways Week 17 Math and Reading scores (Formspree). Set out the protractor, the ruler, the three angle cards (A, B, C), plain paper, an index card for a square corner, 11 blank index cards, the whiteboard and a marker. Math runs 9:30–10:05 (35 min); reading runs 10:05–10:30 (25 min).",
    say="Two jobs today. First 35 minutes: lines and angles on the streets of Washington, D.C. Last 25 minutes: how a strong argument is built.",
    ask="Where do you see a square corner in this room?", listen="A book, the table, the door, the laptop screen. Any real square corner.")),
S("talk", kick="Math Talk", title="A city planned with lines", text="In 1791, Pierre L’Enfant drew a plan for the new capital. Most streets make a <b>grid</b>. Then wide avenues cut across the grid on a slant. Surveyors Andrew Ellicott and Benjamin Banneker, a self-taught Black astronomer and mathematician, helped measure the city’s boundary lines.",
  visual=fig_city(),
  prompts=["Which streets on the map will never meet, no matter how far they go?", "Where a gray street crosses another gray street, what kind of corner do you see?", "Where the gold avenue crosses a street, are the corners all the same size?"],
  starters=["These streets never meet because …", "The corners are … like the corner of a …", "One corner is narrow and the one next to it is …"],
  notes=notes(do="2 minutes. He traces streets on the screen with a finger. Do not teach the words yet.", ask="The narrow corner is 27° and the wide one next to it is 153°. What do you notice when you add them?", listen="180. He does not need to know why yet; it comes back at 9:56.")),
S("tap", kick="Warm-up", title="Lesson 12 first: dividing decimals", text="Estimate first. Paper, then type.", items=[
  F("Lesson 12 skill: <b>7.44 ÷ 3 = ____</b>", ["2.48"], "Estimate: 6 ÷ 3 = 2. 744 ÷ 3 = 248, and the decimal point goes straight up: <b>2.48</b>. Check: 2.48 × 3 = 7.44.", "Divide the digits, then put the decimal point straight above the one in 7.44.", "744 ÷ 3 = 248.", PH_D),
  F("Lesson 12 skill: <b>5.3 ÷ 100 = ____</b>", ["0.053"], "Dividing by 100 moves every digit two places to the right. A zero fills the tenths place: <b>0.053</b>.", "100 has two zeros. Move every digit two places to the right and fill the empty place with a zero.", "The 5 lands in the hundredths place.", PH_D),
  F("Lesson 12 skill: <b>0.35 ÷ 7 = ____</b>", ["0.05"], "35 hundredths ÷ 7 = 5 hundredths = <b>0.05</b>. The 0 in the tenths place is a placeholder zero.", "Think of 0.35 as 35 hundredths. Write the answer in hundredths.", "35 ÷ 7 = 5, so 5 hundredths.", PH_D),
  F("Eight surveyors share the cost of a box of marking flags. The box costs <b>$19.60</b>. How much does each one pay? <b>$____</b>", ["2.45"], "$19.60 ÷ 8: 19 ÷ 8 = 2 R3, 36 tenths ÷ 8 = 4 R4, 40 hundredths ÷ 8 = 5. <b>$2.45</b>. Check: $2.45 × 8 = $19.60.", "Divide $19.60 by 8. Line up the decimal point and keep dividing until nothing is left.", "Estimate: $16 ÷ 8 = $2, so a bit more than $2.", "Example: 2.50")],
  notes=notes(do="His misses first. He writes an estimate, works on paper, then types. If his Lesson 12 score was under 85, do one more of the kind he missed on the whiteboard (a placeholder zero or “write a zero and keep going”).",
    say="Keep 360 ÷ 12 in your pocket. You will need a little division for the clock later.", ask="How did you know 0.35 ÷ 7 is not 0.5?", listen="0.5 × 7 = 3.5, not 0.35.")),
S("vocab", kick="Word Power", title="Math words for today", text="Tap each card to flip it. Read the word, the meaning and the example out loud.", words=MW,
  notes=notes(do="He reads each card aloud, then covers it and says the meaning in his own words. He writes each word on the front of an index card.",
    say="Seven words, but they come in pairs: segment and ray, parallel and perpendicular, acute and obtuse. Vertex stands alone.",
    ask="Which is wider, an acute angle or an obtuse angle?", listen="Obtuse. Acute is small and sharp; obtuse is wide.")),
S("learn", kick="Hands-on", title="Points, lines, line segments and rays", text="A <b>point</b> is an exact spot. It gets a dot and a capital letter. Everything else in geometry is built from points.",
  visual=fig_three(),
  steps=steps("<b>Line:</b> perfectly straight, and it goes on forever in both directions. Draw arrows on both ends.",
    "<b>Line segment:</b> the part of a line between two endpoints. It stops, so you can measure its length.",
    "<b>Ray:</b> one endpoint, then on forever in one direction. Name the endpoint first: ray FG, not ray GF.",
    "<b>Parallel lines</b> never meet. They stay the same distance apart, like the two lettered streets on Imani’s map.",
    "<b>Perpendicular lines</b> meet at right angles (square corners). A small square in a corner means “this is a right angle.”",
    "<b>Intersecting lines</b> cross. If they do not cross at square corners, they are intersecting but NOT perpendicular."),
  tip="Two arrows: line. Two endpoints: line segment. One of each: ray.",
  notes=notes(do="Hands-on with the ruler: on plain paper he draws and labels a line PQ, a line segment RS exactly 4 inches long, and a ray TU. Then he draws two parallel lines along both edges of the ruler and one line perpendicular to them, using the corner of the index card to make the square corner.",
    say="Only one of the three has a length. Which one?", ask="Why can’t you measure the length of a ray?", listen="It never ends on one side. Only the line segment has two endpoints.")),
S("tap", kick="Your turn", title="Name it", text="Count the endpoints and the arrows.", items=[
  fig_q("ray", "J", "K"),
  M("Look at the street map. A small red square marks each right angle. Which pair of lines is <b>perpendicular</b>?", "a and c",
    [("a and b", "Lines a and b never meet. They are parallel."), ("a and d", "Lines a and d cross, but there is no square corner. They are intersecting, not perpendicular."), ("c and d", "Lines c and d would cross on a slant, not at a square corner.")], 1,
    "Line c crosses line a at a <b>square corner</b> (the small red square), so a and c are perpendicular.", fig_map()),
  F("Two steps: <b>4</b> parallel streets run east and west. <b>1</b> street crosses all four, and it is perpendicular to each of them. How many right angles are made in all? ____", ["16"], "Step 1: there are 4 crossings. Step 2: every perpendicular crossing makes 4 right angles. 4 × 4 = <b>16</b>.", "Sketch it. Count the crossings first. Then count the square corners at ONE crossing.", "Each crossing has 4 corners.", PH_N)],
  notes=notes(do="For the last one he sketches the streets on paper and marks each square corner.", ask="How many right angles are at ONE crossing?", listen="4. Watch for 4 (one per crossing) or 8 (only the corners on one side).")),
S("learn", kick="Hands-on", title="Angles and their names", text="An <b>angle</b> is made of two rays that share an endpoint. That endpoint is the <b>vertex</b>. Angles are measured in <b>degrees</b> (°). A full turn, all the way around, is 360°.",
  visual=fig_types(),
  steps=steps("<b>Right angle:</b> exactly 90°. A square corner, like the corner of an index card.",
    "<b>Acute angle:</b> less than 90°. It is narrower than the square corner.",
    "<b>Obtuse angle:</b> more than 90° but less than 180°. It is wider than the square corner.",
    "<b>Straight angle:</b> exactly 180°. The two rays make a straight line.",
    "<b>The index-card test:</b> put the corner of the card on the vertex and one edge along a ray. If the other ray hides under the card, the angle is acute. If it sticks out past the card, it is obtuse."),
  tip="89° is acute. 90° is right. 91° is obtuse. One degree changes the name.",
  notes=notes(do="Hands-on: he tests angle cards A, B and C with the corner of the index card and says acute or obtuse for each BEFORE he measures anything (A is acute, B is obtuse, C is acute).",
    say="Naming first protects you later. If you know an angle is acute, you will never write 140° for it.", ask="Is a 180° angle obtuse?", listen="No. Obtuse stops before 180°. Exactly 180° is a straight angle.")),
S("sort", kick="Sort it", title="Acute, right, obtuse or straight?", text="Tap a measure, then tap its name.", buckets=["Acute", "Right", "Obtuse", "Straight"], items=[
  {"text": "89°", "b": 0, "why": "89° is less than 90°, so it is acute.", "hint": "Is it less than 90°?"},
  {"text": "91°", "b": 2, "why": "91° is more than 90° and less than 180°, so it is obtuse.", "hint": "It is just past a square corner."},
  {"text": "90°", "b": 1, "why": "Exactly 90° is a right angle.", "hint": "A square corner."},
  {"text": "180°", "b": 3, "why": "Exactly 180° is a straight angle.", "hint": "The rays make a straight line."},
  {"text": "15°", "b": 0, "why": "15° is less than 90°, so it is acute.", "hint": "Very narrow."},
  {"text": "179°", "b": 2, "why": "179° is still less than 180°, so it is obtuse.", "hint": "Almost a straight line, but not quite."},
  {"text": "1/4 of a full turn", "b": 1, "why": "1/4 of 360° is 90°, a right angle.", "hint": "360 ÷ 4."},
  {"text": "1/2 of a full turn", "b": 3, "why": "1/2 of 360° is 180°, a straight angle.", "hint": "360 ÷ 2."}],
  done="Less than 90°: acute. Exactly 90°: right. Between 90° and 180°: obtuse. Exactly 180°: straight.",
  notes=notes(do="He says the rule out loud before each tap.", ask="Why is 1/4 of a full turn a right angle?", listen="A full turn is 360°, and 360 ÷ 4 = 90.")),
S("learn", kick="Hands-on", title="Reading a protractor", text="A protractor has two rows of numbers. One row starts at 0 on the right. The other starts at 0 on the left. Use the same four steps every time: <b>Center, Base, Zero, Read.</b>",
  visual=protractor(50, "right", 50),
  steps=steps("<b>1. Center.</b> Put the center hole of the protractor exactly on the vertex.",
    "<b>2. Base.</b> Line up the protractor’s base line with one ray of the angle.",
    "<b>3. Zero.</b> Find the 0 that this ray passes through. Use ONLY the row of numbers that starts at that 0.",
    "<b>4. Read.</b> Read the number where the other ray crosses that row. Here the base ray passes through the red 0, so read red: <b>50°</b>.",
    "<b>Check.</b> The blue row says 130 at the same spot. But this angle is narrower than a square corner, so it is acute. 50° makes sense, and 130° does not."),
  tip="Center, Base, Zero, Read. Then ask: acute or obtuse? Does my number match?",
  notes=notes(do="Hands-on with the real protractor: he measures angle cards A, B and C and writes each measure on the card (A = 40°, B = 125°, C = 70°). Card C opens to the left, so its base ray passes through the other 0. If a ray is too short to reach the numbers, he makes it longer with the ruler.",
    say="The protractor never lies, but it has two rows. The 0 on your base ray tells you which row to read.", ask="On card B you could read 125 or 55. How do you know which one is right?", listen="B is wider than a square corner (obtuse), so it has to be 125°. And the base ray passes through the 0 of the row that says 125.")),
S("tap", kick="Your turn", title="Read the protractor", text="Center, Base, Zero, Read. Then check: acute or obtuse?", items=[
  prot_q(130, "right"),
  prot_q(140, "left", "This time the base ray points LEFT."),
  M("Callie measures an <b>acute</b> angle and writes <b>140°</b>. What went wrong?", "She read the wrong row of numbers. An acute angle is less than 90°, so it is 40°.",
    [("Nothing. Acute angles can be 140°.", "Acute means less than 90°. 140° is obtuse."), ("She put the center hole on the vertex.", "That is the right first step, not a mistake."), ("She should add the two rows: 140 + 40 = 180°.", "The two rows always add to 180 at the same spot. Only one of them is the measure.")], 2,
    "The two rows show 140 and 40 at the same spot. An acute angle is less than 90°, so the measure is <b>40°</b>. She read the row that did not start at 0 on her base ray."),],
  notes=notes(do="He points to the 0 on the base ray before he reads each one.", ask="In the second picture, why is the answer 40° and not 140°?", listen="The base ray points left and passes through the blue 0, so read blue: 40. The angle is narrow, so 40° makes sense.")),
S("learn", kick="Hands-on", title="Draw an angle. Angles are turns.", text="Ms. Ruiz, the street designer, needs a bike lane that leaves the curb at a <b>70°</b> angle. Imani draws it with a protractor and a ruler.",
  visual=protractor(70, "right", 70),
  steps=steps("<b>1.</b> Use the ruler to draw a ray. Its endpoint will be the vertex.",
    "<b>2.</b> Put the center hole on the endpoint and the base line along the ray.",
    "<b>3.</b> Find 70 on the row that starts at 0 on your ray. Make a small dot there.",
    "<b>4.</b> Take the protractor away. Use the ruler to draw a ray from the vertex through the dot.",
    "<b>Check:</b> 70° is acute, so it should look narrower than a square corner. If it looks wide, you used the other row and drew 110°.",
    "<b>Angles are turns.</b> A full turn is 360°. 1/4 turn = 360 ÷ 4 = 90°. 1/2 turn = 180°. 1/3 turn = 360 ÷ 3 = 120°. 1/6 turn = 60°.",
    "<b>A clock is a full turn</b> split into 12 equal spaces: 360 ÷ 12 = <b>30°</b> from one number to the next. At 1:00 the hands are 1 space apart: 30°."),
  tip="A fraction of a turn is that fraction of 360.",
  notes=notes(do="Hands-on with the protractor and ruler: he draws a 70° angle on plain paper, labels it, and tests it with the index-card corner (it should hide under the card). If there is time he draws 110° on the same base ray to see the “wrong row” twin.",
    say="Drawing is measuring backward: the same four steps, and then you make the dot.", ask="How many degrees do the clock hands make at 2:00?", listen="60°: two spaces of 30°.")),
S("tap", kick="Your turn", title="Turns and clocks", text="A full turn is 360°. A clock has 12 spaces of 30°.", items=[
  turn(1, 3, "A street sweeper spins. "),
  clock(10, "Two steps: "),
  M("Imani meant to draw a <b>70°</b> angle, but she made her dot at 70 on the wrong row of numbers. What angle did she really draw?", "110°",
    [("20°", "20 is 90 − 70. The two rows of a protractor add to 180 at every spot, not 90."), ("70°", "She used the wrong row, so her angle is not 70°."), ("290°", "290 is 360 − 70. The two rows of a protractor add to 180.")], 0,
    "At every spot, the two rows add to 180. 180 − 70 = <b>110°</b>. Her angle looks wide (obtuse), which is the clue that something went wrong.")],
  notes=notes(do="For the clock he sketches a clock face and counts the spaces between the hands.", ask="At 10:00, why is the answer not 300°?", listen="The question asks for the SMALLER angle: 2 spaces, 60°. 300° is the long way around.")),
S("learn", kick="Learn", title="Angle addition and missing angles", text="When rays split an angle into parts that do not overlap, the whole angle is the <b>sum of the parts</b>. To find a missing part, use the same four steps every time: <b>Whole, Add, Subtract, Check.</b>",
  visual=fig_split(40, 25),
  steps=[{"text": "<b>Adding:</b> ray BC splits angle ABD into 40° and 25°. The whole angle ABD is 40 + 25 = <b>65°</b>."},
    {"text": "<b>1. Whole.</b> What do all the parts make? A right angle: <b>90°</b>. A straight line: <b>180°</b>. All the way around a point: <b>360°</b>."},
    {"text": "<b>2. Add</b> the parts you know. <b>3. Subtract</b> from the whole. <b>4. Check:</b> all the parts must add up to the whole."},
    {"text": "<b>On a straight line:</b> a slanted avenue meets a straight street. One angle is 112°. Whole = 180. 180 − 112 = <b>68°</b>. Check: 112 + 68 = 180. ✅", "visual": fig_line(112)},
    {"text": "<b>Around a point:</b> three paths meet at a fountain. Two angles are 130° and 85°. Whole = 360. 130 + 85 = 215, and 360 − 215 = <b>145°</b>. ✅", "visual": fig_around(130, 85)},
    {"text": "<b>Remember the map?</b> 27° + 153° = 180°. The avenue and the street made two angles on a straight line."}],
  tip="Whole, Add, Subtract, Check. The whole is 90°, 180° or 360°.",
  notes=notes(do="He writes W, A, S, C down the side of his paper and works the straight-line and fountain examples as the steps come up.",
    say="You do not need a protractor for these. You need to know the whole.", ask="A ray splits a right angle. One part is 30°. What is the other part?", listen="60°, because 90 − 30 = 60. If he says 150°, he used 180 as the whole: point to the square corner.")),
S("tap", kick="Your turn", title="Find the angle", text="Whole, Add, Subtract, Check.", items=[
  add_split(35, 48), miss_line(124), miss_right([52]),
  avenue(54, "Two steps: a slanted avenue crosses a straight east–west street. On the north side of the street, the avenue makes a <b>54°</b> angle with the street. A signpost line splits the OTHER angle on the north side into two equal angles. What does each of the two equal angles measure? <b>____°</b>")],
  notes=notes(do="Hands off. He names the whole out loud (90, 180 or 360) before each one. For the last one he sketches the street, the avenue and the signpost line.", ask="In the avenue problem, what did you find first?", listen="The other angle on the straight street: 180 − 54 = 126°. Then 126 ÷ 2 = 63°.")),
S("tap", kick="Find the mistake", title="Be the checker", text="Each one has a mistake. Find it.", items=[
  M("A ray stands on a straight line. One angle is 75°. Luis says the other angle is <b>15°</b>. What went wrong?", "He used 90° as the whole. A straight line is 180°, so the angle is 105°.",
    [("Nothing. 75 + 15 = 90.", "The sum is right, but the whole is not 90°. The angles sit on a straight line."), ("He should use 360°: the angle is 285°.", "360° is all the way around a point. A straight line is half of that."), ("The two angles must be equal, so it is 75°.", "Two angles on a line are equal only when both are 90°.")], 1,
    "Angles on a straight line add to <b>180°</b>, not 90°. 180 − 75 = <b>105°</b>. Check: 75 + 105 = 180."),
  M("Mia says the three angles around a point are <b>150°, 120° and 100°</b>. How do you know she made a mistake?", "They add to 370°, and the angles around a point must add to 360°.",
    [("None of the angles is a right angle.", "Angles around a point do not have to include a right angle."), ("Three angles around a point must all be equal.", "They can be different sizes. Only the total is fixed."), ("They add to 370°, and the total must be 180°.", "The sum is right, but all the way around a point is 360°, not 180°.")], 3,
    "150 + 120 + 100 = 370. All the way around a point is exactly <b>360°</b>, so one of her measures is 10° too big.")],
  notes=notes(do="He proves each one with a quick sum on paper.", say="The two big mistakes: choosing the wrong whole, and forgetting to check that the parts add up.", ask="What question catches both mistakes?", listen="“What is the whole: 90, 180 or 360?” and then “Do my parts add up to it?”")),
S("tap", kick="Exit ticket", title="Math check", text="On your own. Paper first, then type.", items=[
  prot_q(120, "left", "Exit ticket."), miss_around(140, 95, "Three paths meet at a statue. The three angles between the paths fill the whole circle around it. Find the missing angle:")],
  notes=notes(do="Hands off. Note his first answers. Then switch to reading (10:05).", listen="60° and 125°. Both right on the first try means he is ready for Pathways Week 18 Math (Saturday on his task list). Watch for 120° (wrong row) and 235 (added but did not subtract).")),
S("vocab", kick="Word Power", title="Reading words for today", text="Tap each card. Read the word, the meaning and the example out loud.", words=RW,
  notes=notes(do="He reads each card aloud and covers it. He writes each word on the front of an index card.",
    say="Now we switch to argument. You met persuasive writing and evidence in Lesson 2. Today you learn every part of a strong argument. An argument in writing is not a fight. It is a careful plan to persuade a reader.",
    ask="What is the difference between a claim and a counterclaim?", listen="The claim is the writer’s opinion. The counterclaim is what the OTHER side thinks.")),
S("learn", kick="Learn", title="The parts of an argument", text="A strong writer states a claim, backs it up with reasons, proves each reason with evidence, and then answers the other side.",
  visual=BT("claim → reasons → evidence → counterclaim → rebuttal", "the plan of a strong argument"),
  steps=steps("<b>Claim:</b> the main opinion. People could disagree with it. “Every school should have a garden.”",
    "<b>Reason:</b> WHY the writer thinks so. Signal words: First, Second, Finally. “First, a garden teaches science.”",
    "<b>Evidence:</b> proof for a reason. Facts, numbers, examples, or the words of an expert. Evidence can be checked. “Our class grew 30 pounds of beans last spring.”",
    "<b>Evidence must be a fact, not another opinion.</b> “Gardens are beautiful” is an opinion. It cannot prove anything. Ask: could I check this?",
    "<b>Counterclaim:</b> the other side’s opinion, stated fairly. “Some people say a garden costs too much.”",
    "<b>Rebuttal:</b> an answer to the counterclaim, best with evidence. Signal word: However. “However, a seed company gave us the seeds for free.”",
    "<b>Comma rules:</b> put a comma after an introductory word (First, However, Finally,). In a list of three or more, put a comma after each item except the last (soil, seeds, and water)."),
  tip="Ask what job the sentence does: big opinion, why, proof, the other side, or the answer to the other side.",
  notes=notes(do="Write the five parts on the whiteboard as a ladder. He gives the signal word for each (First / For example or a number / Some people say / However).",
    say="The counterclaim is not a weakness. Stating the other side fairly, and then answering it, makes an argument stronger.", ask="“Gardens are fun.” Is that evidence? Why or why not?", listen="No. It is an opinion; nobody can check it. Evidence is a fact, a number, an example or an expert’s words.")),
S("tap", kick="Read", title="A Play Street for Linden Street", text="Read the letter out loud. Find the claim, each reason, the evidence, and how the writer answers the other side.", visual=P(PLAY), items=[
  F("Marcus’s claim is that the city should close one block of Linden Street on Saturday mornings and make it a ____ street.", ["play", "play street"], "Paragraph 1 states the claim: make it a <b>play</b> street.", "Look for “My claim is this” in paragraph 1.", "It is the opposite of work."),
  M("Which sentence from the letter is EVIDENCE, not a reason or the claim?", "The nearest park is more than a mile away, and 46 children live on our block.",
    [("First, kids on our block need room to move.", "That is a reason. It tells WHY, and it starts with First."), ("Second, a play street brings neighbors together.", "That is the second reason."), ("I urge you to vote yes on the Linden Street play street.", "That is the conclusion. It asks the reader to act.")], 2,
    "A distance and a count are <b>facts that can be checked</b>. They prove the reason “kids on our block need room to move.”"),
  F("In paragraph 4, “Some shop owners argue that closing the street will keep customers away” tells what the other side thinks. This part of an argument is the ____.", ["counterclaim", "counter claim", "the counterclaim", "counter-claim"], "The other side’s opinion is the <b>counterclaim</b>. The sentence that starts with However is the rebuttal.", "It is the claim of the OTHER side.", "counter + claim.")],
  notes=notes(do="He reads aloud and labels each paragraph out loud: claim, reason 1 with evidence, reason 2 with evidence, counterclaim and rebuttal, conclusion.",
    ask="How does Marcus answer the shop owners? Is his rebuttal a fact or an opinion?", listen="Facts: the street closes only from 9:00 to noon, and the parking lot behind the shops stays open. Both can be checked.")),
S("sort", kick="Name that part", title="What job does it do?", text="A neighbor wants the Linden Street library open on Saturdays. Tap a sentence, then tap its job.", buckets=["Claim", "Reason", "Evidence", "Counterclaim", "Rebuttal"], items=[
  {"text": "The Linden Street library should stay open on Saturdays.", "b": 0, "why": "It is the big opinion the writer wants you to accept.", "hint": "Is this the main opinion?"},
  {"text": "First, Saturday is the only day many families can visit.", "b": 1, "why": "It tells WHY. First is a signal word for a reason.", "hint": "Does it tell why?"},
  {"text": "A sign-up sheet showed that 58 families would come on Saturdays.", "b": 2, "why": "A number from a sign-up sheet can be checked. It proves the reason.", "hint": "Can it be checked?"},
  {"text": "Second, students need a quiet place to do homework.", "b": 1, "why": "A second reason. It tells why again.", "hint": "Second is a signal word."},
  {"text": "The librarian says the homework tables are full every afternoon.", "b": 2, "why": "The words of an expert who works there are evidence.", "hint": "Who is speaking, and would she know?"},
  {"text": "Some people say that staying open costs too much.", "b": 3, "why": "It tells what the other side thinks.", "hint": "Whose opinion is this?"},
  {"text": "However, volunteers have offered to run the front desk for free.", "b": 4, "why": "It answers the counterclaim with a fact. However is the signal word.", "hint": "It starts with However."}],
  done="Claim: the big opinion. Reason: why. Evidence: proof you can check. Counterclaim: the other side. Rebuttal: the answer.",
  notes=notes(do="He says WHY before each tap.", ask="What makes the librarian’s words evidence and not just an opinion?", listen="She is an expert on her own library, and what she says (the tables are full) can be checked.")),
S("tap", kick="Exit ticket", title="Words from memory", text="No word list. Type the answer.", items=[
  F("The main opinion a writer wants you to accept is the ____.", ["claim", "the claim"], "It is the <b>claim</b>.", "It is what the writer claims is true.", "It starts with c-l."),
  F("A writer answers the other side with a ____. It often starts with However.", ["rebuttal", "a rebuttal"], "It is a <b>rebuttal</b>.", "It answers the counterclaim.", "It starts with r-e-b."),
  F("An angle that is more than 90° but less than 180° is an ____ angle.", ["obtuse", "obtuse angle"], "It is an <b>obtuse</b> angle.", "It is wider than a square corner.", "It starts with o-b."),
  F("Lines that meet at right angles are ____ lines.", ["perpendicular", "perpendicular lines"], "They are <b>perpendicular</b> lines.", "Think of the plus sign.", "It starts with p-e-r-p.")],
  notes=notes(do="No peeking at the vocab slides. A missed word is said three times, spelled out loud, then typed again.", listen="Spelling counts on Pathways: p-e-r-p-e-n-d-i-c-u-l-a-r, r-e-b-u-t-t-a-l.")),
S("learn", kick="Wrap-up", title="Two big skills", text="You named and measured lines and angles like a surveyor, and you took an argument apart.",
  steps=steps("<b>Lines:</b> a line has two arrows, a line segment has two endpoints, a ray has one of each. Parallel lines never meet. Perpendicular lines make right angles.",
    "<b>Angles:</b> acute is less than 90°, right is 90°, obtuse is between 90° and 180°, straight is 180°.",
    "<b>Protractor:</b> Center, Base, Zero, Read. Then check: acute or obtuse?",
    "<b>Missing angles:</b> Whole (90°, 180° or 360°), Add, Subtract, Check.",
    "<b>Arguments:</b> claim, reasons, evidence, counterclaim, rebuttal. Evidence is a fact, not another opinion."),
  tip="Before you type an angle: does the number match how wide it looks?",
  notes=notes(do="Open the course page together and read this week’s task list, one day at a time. Remind him to keep the protractor and ruler with his Packet.",
    say="Tonight: the after-class lesson and Show What You Know. Thursday: Pathways Week 18 Reading. Friday: Practice, Packet page 1 and your index cards. Saturday: Pathways Week 18 Math. Sunday: Packet page 2. Monday is your retake day, and Tuesday is the Practice set again.",
    ask="Without looking: what are the four protractor steps?", listen="Center, Base, Zero, Read.")),
]

# =============== AFTER-CLASS LESSON ===============
def ev_q(text, passage, right, wrongs, pos, why): return M(text, right, wrongs, pos, why, P(passage))
def check_sets():
    s1 = [fig_q("ray", "M", "N", "Set 1 figure."),
      M("Which list shows only <b>obtuse</b> angles?", "95°, 130°, 179°", [("90°, 130°, 160°", "90° is a right angle, not obtuse."), ("60°, 100°, 140°", "60° is acute."), ("120°, 150°, 180°", "180° is a straight angle, not obtuse.")], 2, "Obtuse angles are more than 90° and less than 180°: <b>95°, 130°, 179°</b>."),
      prot_q(110, "left", "Set 1 protractor."),
      clock(8, "Two steps. "),
      miss_line(67, "A slanted avenue meets a straight street. The two angles sit on a straight line. Find the missing angle:"),
      avenue(48, "Two steps: on the north side of a straight street, a slanted avenue makes a <b>48°</b> angle with the street. A signpost line splits the OTHER angle on the north side into two equal angles. What does each equal angle measure? <b>____°</b>"),
      ev_q("In Argument 1, which sentence is EVIDENCE for the reason in sentence 2?", BENCH, "(3) On Monday morning, I counted 14 people waiting, and 5 of them were more than 70 years old.",
        [("(1) The city should put two benches at the Linden Street bus stop.", "That is the claim, the main opinion."), ("(6) Benches would make our bus stop kinder for everyone.", "That is the conclusion. It is an opinion, so it cannot be evidence."), ("(4) Some people say that benches cost too much.", "That is the counterclaim, the other side’s opinion.")], 1,
        "A count that can be checked is <b>evidence</b>. It proves that many riders need a place to rest."),
      F("In Argument 1, sentence 4 tells what the other side thinks. This part of an argument is the ____.", ["counterclaim", "counter claim", "the counterclaim", "counter-claim"], "The other side’s opinion is the <b>counterclaim</b>.", "It is the claim of the OTHER side.", "counter + claim.", visual=P(BENCH)),
      M("Which new sentence would be the strongest EVIDENCE for “many riders need a place to rest”?", "The bus comes only every 25 minutes, so riders stand for a long time.",
        [("Benches are the best thing a city can build.", "That is an opinion. Nobody can check “best.”"), ("I think standing is boring.", "That is a feeling, not a fact."), ("Everyone loves a nice bench.", "“Everyone loves” cannot be checked. It is an opinion.")], 0,
        "The bus schedule is a <b>fact that can be checked</b>, and it shows why riders need to sit."),
      F("The main opinion that a writer wants readers to accept is called the ____.", ["claim", "the claim"], "It is the <b>claim</b>.", "The writer claims it is true.", "It starts with c-l.")]
    s2 = [fig_q("segment", "P", "Q", "Set 2 figure."),
      M("Which list shows only <b>acute</b> angles?", "12°, 45°, 89°", [("30°, 60°, 90°", "90° is a right angle, not acute."), ("10°, 80°, 91°", "91° is obtuse."), ("45°, 75°, 100°", "100° is obtuse.")], 0, "Acute angles are less than 90°: <b>12°, 45°, 89°</b>."),
      prot_q(140, "right", "Set 2 protractor."),
      clock(11, "Two steps. "),
      miss_around(145, 120, "Three walking paths meet at a fountain. The three angles fill the space all the way around it. Find the missing angle:"),
      clicks(9, 8, 3, "Two steps: Mr. Adeyemi’s surveying tool turns in equal clicks. Each click turns it exactly <b>9°</b>. He turns it <b>8 clicks</b> to the right, then <b>3 clicks</b> back to the left. How many degrees is the tool now turned from where it started? <b>____°</b>"),
      ev_q("In Argument 2, which sentence is EVIDENCE for the reason in sentence 3?", MURAL, "(4) After a mural went up on Ash Avenue, the owner there had to clean off graffiti only 2 times in a year instead of 11.",
        [("(2) First, a mural would make the street more welcoming.", "That is the first reason. It is not proof."), ("(1) The blank wall beside Lin’s Hardware should become a mural.", "That is the claim."), ("(5) Some neighbors argue that paint costs too much.", "That is the counterclaim.")], 3,
        "The numbers 2 and 11 can be checked. They are <b>evidence</b> that a mural cuts down on graffiti."),
      F("In Argument 2, sentence 6 answers the other side. It starts with However. This part of an argument is the ____.", ["rebuttal", "the rebuttal", "a rebuttal"], "An answer to the counterclaim is a <b>rebuttal</b>.", "It answers the counterclaim in sentence 5.", "It starts with r-e-b.", visual=P(MURAL)),
      M("Which sentence is an OPINION that could NOT be used as evidence for the mural?", "Murals are the prettiest kind of art.",
        [("The wall is 40 feet long and 12 feet tall.", "A measurement is a fact. It can be checked."), ("Twenty-three students signed up to paint.", "A count is a fact. It can be checked."), ("The paint store promised to give 20 gallons.", "A promise that was made can be checked.")], 1,
        "“Prettiest” is what someone feels. Nobody can check it, so it is an <b>opinion</b>, not evidence."),
      F("Facts, numbers, examples and the words of an expert that prove a reason are called ____.", ["evidence", "the evidence"], "They are <b>evidence</b>.", "A detective collects it, and so does a writer.", "It starts with e-v-i.")]
    s3 = [fig_q("line", "V", "W", "Set 3 figure."),
      M("Which statement is true?", "Perpendicular lines meet to make right angles.", [("Parallel lines meet at exactly one point.", "Parallel lines never meet."), ("A ray has two endpoints.", "A ray has ONE endpoint. A line segment has two."), ("A line segment goes on forever in both directions.", "A line segment stops at its two endpoints. A line goes on forever.")], 3, "<b>Perpendicular</b> lines cross at square corners: right angles."),
      prot_q(150, "left", "Set 3 protractor."),
      clock(7, "Two steps. "),
      miss_right([25, 38], "The small square shows a right angle. Two rays split it into three parts. Find the missing angle:"),
      avenue(76, "Two steps: on the south side of a straight street, a slanted avenue makes a <b>76°</b> angle with the street. A bike-lane line splits the OTHER angle on the south side into two equal angles. What does each equal angle measure? <b>____°</b>"),
      ev_q("In Argument 3, which sentence is EVIDENCE for the reason in sentence 2?", SLOW, "(3) A crossing guard counted 96 students walking across Linden Street in one morning.",
        [("(1) The city should lower the speed limit on Linden Street.", "That is the claim."), ("(6) Please vote for a safer street.", "That is the conclusion. It asks the reader to act."), ("(4) Some drivers say a lower limit will make them late.", "That is the counterclaim.")], 2,
        "A count by a crossing guard can be checked. It is <b>evidence</b> that children cross here every day."),
      F("In Argument 3, sentence 2 tells WHY the writer wants a lower speed limit. This part of an argument is a ____.", ["reason", "a reason", "the reason"], "A sentence that tells why is a <b>reason</b>. “My main reason is” is the signal.", "It answers the question “Why?”", "It starts with r-e-a.", visual=P(SLOW)),
      M("What makes sentence 5 of Argument 3 a strong rebuttal?", "It answers the drivers’ worry with a fact that can be checked.",
        [("It calls the drivers a rude name.", "It does not, and name-calling never makes an argument stronger."), ("It repeats the claim in the same words.", "It says something new: the street is only four blocks long."), ("It agrees that drivers will be very late.", "It shows the opposite: less than one minute.")], 0,
        "The street is four blocks long, so slowing down adds less than a minute. A <b>fact</b> answers the other side best."),
      F("The other side’s opinion, which a fair writer states and then answers, is called the ____.", ["counterclaim", "counter claim", "the counterclaim", "counter-claim"], "It is the <b>counterclaim</b>.", "It goes against the writer’s claim.", "counter + claim.")]
    return [s1, s2, s3]

slides = [
S("hello", title="The Capital Street Survey: On Your Own", text="In class you named lines and angles, read a protractor, found missing angles and took an argument apart. Now you do it on your own. Keep paper, a pencil, your protractor and your ruler next to you. Every angle on the screen can be read from the picture, so you do not need to measure the screen.", visual=EM("🏛️📐🧭⚖️")),
S("talk", kick="Say it", title="Explain it out loud", text="Say these to a grown-up, or say them out loud to yourself.",
  prompts=["How are a line, a line segment and a ray different?", "A protractor has two rows of numbers. How do you know which row to read?", "What are the four steps for a missing angle?", "What is the difference between a reason and evidence?"],
  starters=["A line has … a line segment has … a ray has …", "I find the 0 that …", "Whole, then …", "A reason tells … but evidence …"]),
S("vocab", kick="Word Power", title="Review your words", text="Say the meaning out loud first. Then flip the card to check yourself.", words=MW + RW),
S("learn", kick="Remember", title="Center, Base, Zero, Read", text="The base ray passes through the blue 0, so read the blue numbers.", visual=protractor(120, "left", 60),
  steps=steps("<b>Protractor:</b> Center on the vertex. Base line on one ray. Find the Zero on that ray. Read that row: <b>60°</b>.",
    "<b>Check:</b> the angle is narrower than a square corner, so it is acute. 60° makes sense. 120° does not.",
    "<b>Missing angle:</b> Whole (90°, 180° or 360°), Add the parts you know, Subtract, Check.",
    "<b>Turns:</b> a full turn is 360°. A clock has 12 spaces of 30°."),
  tip="Acute: less than 90°. Right: 90°. Obtuse: between 90° and 180°. Straight: 180°."),
S("tap", kick="Try it", title="Lines and rays", text="Count the endpoints and the arrows.", items=[
  fig_q("segment", "S", "T", "Try this one."),
  M("Look at the street map. A small red square marks each right angle. Which pair of lines is <b>parallel</b>?", "p and q",
    [("p and r", "Lines p and r meet at a square corner. They are perpendicular."), ("q and s", "Lines q and s would cross on a slant. They are intersecting."), ("r and s", "Lines r and s cross on a slant. They are intersecting.")], 0,
    "Lines p and q are both perpendicular to line r. They stay the same distance apart and never meet: <b>parallel</b>.", fig_map(("p", "q", "r", "s"), True)),
  F("Two steps: <b>3</b> parallel streets run north and south. <b>2</b> parallel streets run east and west and cross all three. Every crossing is perpendicular. How many right angles are made in all? ____", ["24"], "Step 1: 3 × 2 = 6 crossings. Step 2: each crossing makes 4 right angles. 6 × 4 = <b>24</b>.", "Sketch it. Count the crossings first. Each crossing has 4 square corners.", "There are 6 crossings.", PH_N)]),
S("tap", kick="Try it", title="Name the angle. Turn the angle.", text="Less than 90°, exactly 90°, between 90° and 180°, or exactly 180°?", items=[
  M("Imani draws a <b>165°</b> angle. Which description should match her drawing?", "Much wider than a square corner, almost a straight line.",
    [("A little narrower than a square corner.", "That would be an acute angle, like 80°."), ("Exactly a square corner.", "A square corner is 90°."), ("Narrow, like a slice of pizza.", "That is a small acute angle.")], 2,
    "165° is obtuse and only 15° short of a straight angle (180°), so it is <b>very wide</b>."),
  turn(1, 6, "A traffic camera turns. "),
  turn(3, 8, "A crossing gate swings. ", "Remember: a full turn is 360°."),
  clock(1, "Two steps: ")]),
S("tap", kick="Try it", title="Read the protractor", text="Center, Base, Zero, Read. Then check: acute or obtuse?", items=[
  prot_q(80, "right", "Protractor 1."), prot_q(30, "left", "Protractor 2. The base ray points LEFT."),
  M("Dev meant to draw a <b>25°</b> angle, but he made his dot at 25 on the wrong row of numbers. What angle did he really draw?", "155°",
    [("65°", "65 is 90 − 25. The two rows of a protractor add to 180, not 90."), ("25°", "He used the wrong row, so the angle is not 25°."), ("335°", "335 is 360 − 25. The two rows add to 180.")], 1,
    "At every spot, the two rows add to 180. 180 − 25 = <b>155°</b>, a very wide angle.")]),
S("tap", kick="Try it", title="Missing angles", text="Whole, Add, Subtract, Check.", items=[
  add_split(52, 29, "Look at the two parts of angle ABD."), miss_line(143, "A ray stands on a straight line. Find the missing angle:"), miss_right([61], "A ray splits a right angle into two parts. Find the missing angle:"), miss_around(110, 135)]),
S("tap", kick="Try it", title="Two-step survey jobs", text="Read the question twice. What is the whole?", items=[
  avenue(62, "Two steps: on the north side of a straight street, a slanted avenue makes a <b>62°</b> angle with the street. A crosswalk line splits the OTHER angle on the north side into two equal angles. What does each equal angle measure? <b>____°</b>"),
  clicks(18, 7, 2, "Two steps: a surveying tool turns in equal clicks. Each click turns it exactly <b>18°</b>. Mr. Adeyemi turns it <b>7 clicks</b> to the right, then <b>2 clicks</b> back to the left. How many degrees is the tool now turned from where it started? <b>____°</b>")]),
S("tap", kick="Read", title="Keep Linden Street Open", text="Marcus wants a Saturday play street. Mr. Lin, who owns the hardware store, wrote back. Read his letter. Then answer.", visual=P(OPEN), items=[
  F("Mr. Lin’s claim is that Linden Street should stay ____ to cars on Saturday mornings.", ["open"], "Paragraph 1 states his claim: the street should stay <b>open</b>.", "Read paragraph 1 again. It starts with “I believe.”", "It is the opposite of closed."),
  M("Which sentence from Mr. Lin’s letter is an OPINION, not evidence?", "Still, playing is fun, but work matters more.",
    [("Last Saturday, 63 of my 90 customers came before noon.", "A count of customers can be checked. It is evidence."), ("A truck brings lumber to my store every Saturday at 10:00.", "A delivery time can be checked. It is evidence."), ("I own Lin’s Hardware.", "That is a fact about the writer. It can be checked.")], 3,
    "“Work matters more” is what Mr. Lin <b>feels</b>. Nobody can check it, so it cannot prove his claim."),
  M("Which fact would be the best REBUTTAL to Mr. Lin’s reason about deliveries?", "The lumber company says it can deliver on Friday afternoons instead.",
    [("Kids like to play outside.", "That is true for many kids, but it does not answer the delivery problem."), ("Lumber is heavy.", "That supports Mr. Lin’s side. It does not answer it."), ("Mr. Lin should stop complaining.", "That is name-calling, not a rebuttal. It gives no fact.")], 0,
    "A strong rebuttal answers the other side’s reason with a <b>fact</b>: the truck can come on a different day.")]),
S("tap", kick="Try it", title="Name the part. Place the comma.", text="What job does the sentence do?", items=[
  M("Which sentence could be a CLAIM, an opinion that people could argue about?", "Every neighborhood should have a play street.",
    [("Linden Street is in Detroit.", "That is a fact. Nobody could argue about it."), ("The street would close from 9:00 to noon.", "That is a detail that can be checked, not an opinion."), ("Forty-six children live on the block.", "That is a count, a fact.")], 1,
    "“Should” signals an opinion. People could disagree, so it can be a <b>claim</b>."),
  F("“First, kids on our block need room to move.” This sentence tells WHY Marcus wants a play street. It is a ____.", ["reason", "a reason"], "A sentence that tells why is a <b>reason</b>. First is the signal word.", "It answers the question “Why?”", "It starts with r-e-a."),
  F("One comma is missing: <b>However the parking lot behind the shops would stay open.</b> Type the word that needs a comma right after it: ____", ["However", "However,"], "Put a comma after an introductory word: “<b>However,</b> the parking lot behind the shops would stay open.”", "Which word introduces the sentence?", "It is the first word."),
  F("“Mr. Ortiz, the gym teacher, says he would lead games there.” The words of an expert are one kind of ____. They help prove a reason.", ["evidence"], "Facts, numbers, examples and an expert’s words are all <b>evidence</b>.", "It is the proof for a reason.", "It starts with e-v-i.")]),
S("tap", kick="Word Power", title="Use your words", text="Type the word from memory.", items=[
  F("The point where the two rays of an angle meet is called the ____.", ["vertex", "the vertex"], "It is the <b>vertex</b>.", "You put the center hole of the protractor on it.", "It starts with v-e-r."),
  F("Two streets run side by side and never meet. They are ____ lines.", ["parallel", "parallel lines"], "They are <b>parallel</b> lines.", "Think of train tracks.", "It starts with p-a-r."),
  F("An angle that measures less than 90° is an ____ angle.", ["acute", "acute angle"], "It is an <b>acute</b> angle.", "It is small and sharp.", "It starts with a-c."),
  F("A part of a line with ONE endpoint that goes on forever in one direction is a ____.", ["ray", "a ray"], "It is a <b>ray</b>.", "Think of a beam of light.", "It has 3 letters.")]),
S("recall", kick="Remember", title="Lessons 11 and 12", text="Keep these skills sharp.", items=[
  F("Lesson 12: <b>9.3 ÷ 6 = ____</b> Write a zero and keep dividing.", ["1.55"], "93 tenths ÷ 6 = 15 tenths with 3 tenths left. Write 9.30: 30 hundredths ÷ 6 = 5 hundredths. <b>1.55</b>. Check: 1.55 × 6 = 9.30.", "Do not stop at a remainder. Write 9.3 as 9.30 and keep dividing.", "9.3 = 9.30.", PH_D),
  F("Lesson 12: <b>74 ÷ 1,000 = ____</b>", ["0.074"], "Dividing by 1,000 moves every digit three places to the right. A zero fills the tenths place: <b>0.074</b>.", "1,000 has three zeros. Move every digit three places to the right.", "The 7 lands in the hundredths place.", PH_D),
  F("Lesson 11: <b>1/9 ÷ 5 = ____</b>", ["1/45"], "A share is a smaller fraction. Keep the 1 on top and multiply the denominator: 9 × 5 = 45. <b>1/45</b>", "Keep the 1 on top. Multiply the denominator by 5.", "9 × 5 = 45.", "Example: 1/8")]),
S("check", title="Show What You Know", sets=check_sets()),
]

# =============== PRACTICE ===============
practice = {"intro": "Three tries on each one. Only your first try counts. For angles: what is the whole? Does the number match how wide the angle looks?", "questions": [
  F("Lesson 12 review. <b>7.8 ÷ 4 = ____</b>", ["1.95"], "78 tenths ÷ 4 = 19 tenths with 2 tenths left. Write 7.80: 20 hundredths ÷ 4 = 5 hundredths. <b>1.95</b>. Check: 1.95 × 4 = 7.80.", "Do not stop at a remainder. Write 7.8 as 7.80 and keep dividing.", "7.8 = 7.80.", PH_D),
  F("Lesson 12 review. <b>0.6 ÷ 100 = ____</b>", ["0.006"], "Dividing by 100 moves every digit two places to the right. Zeros fill the empty places: <b>0.006</b>.", "100 has two zeros. Move the 6 two places to the right and fill the empty places with zeros.", "The 6 lands in the thousandths place.", PH_D),
  fig_q("line", "X", "Y", "Practice figure."),
  M("Which list has ONLY <b>obtuse</b> angles in it?", "100°, 145°, 170°", [("90°, 100°, 145°", "90° is a right angle."), ("80°, 120°, 160°", "80° is acute."), ("100°, 170°, 180°", "180° is a straight angle.")], 3, "Obtuse angles are more than 90° and less than 180°: <b>100°, 145°, 170°</b>."),
  prot_q(100, "right", "Practice protractor."),
  turn(2, 3, "A merry-go-round turns. "),
  F("A clock shows exactly <b>6:00</b>. The two hands point in opposite directions. What kind of angle do they make: acute, right, obtuse or straight? ____", ["straight", "a straight angle", "straight angle"], "At 6:00 the hands are 6 spaces apart: 6 × 30 = 180°. Exactly 180° is a <b>straight</b> angle.", "Count the spaces between the hands and multiply by 30. What is the name for that measure?", "6 × 30 = 180."),
  miss_right([47], "A ramp line splits a right angle into two parts. Find the missing angle:"),
  miss_around(125, 155, "Three bike paths meet at a tree. The three angles fill the space all the way around it. Find the missing angle:"),
  M("“Our block should plant ten street trees.” What part of an argument is this sentence?", "A claim",
    [("Evidence", "Evidence is a fact that can be checked. This is an opinion with the word should."), ("A counterclaim", "A counterclaim is the OTHER side’s opinion. This is the writer’s own."), ("A rebuttal", "A rebuttal answers the other side. This sentence starts the argument.")], 1,
    "“Should” signals the writer’s main opinion. It is the <b>claim</b>."),
  F("“However, the city gives street trees to neighborhoods for free.” This sentence answers the other side. It is the ____.", ["rebuttal", "the rebuttal", "a rebuttal"], "An answer to the counterclaim is the <b>rebuttal</b>.", "It starts with However and answers the worry about cost.", "It starts with r-e-b."),
  F("“A city worker measured the shade under a street tree and found it was 10 degrees cooler.” This sentence is evidence, not an opinion, because it is a fact that can be ____.", ["checked", "check", "proven", "proved", "measured", "tested"], "Evidence is a fact, a number, an example or an expert’s words. It can be <b>checked</b>.", "An opinion is what someone feels. A fact can be ____.", "It starts with c-h.")]}

# =============== PACKET ===============
def psvg(theta, h="1.15in", flip=False):
    cx, cy, R = (40, 118, 150) if not flip else (200, 118, 150)
    a2 = theta if not flip else 180 - theta; a1 = 0 if not flip else 180
    x1, y1 = pt(cx, cy, R, a1); x2, y2 = pt(cx, cy, R, a2)
    return (f'<svg viewBox="0 0 240 130" style="height:{h};display:block;margin:2px auto"><line x1="{cx}" y1="{cy}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#000" stroke-width="2"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="3" fill="#000"/></svg>')
packet = {"title": TITLE, "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.", "items": [
   {"type": "bank", "words": ["ray", "line segment", "parallel", "perpendicular", "vertex", "counterclaim"]},
   {"type": "fill", "text": "1. A ____________________ has one endpoint and goes on forever one way.", "lines": 0},
   {"type": "fill", "text": "2. ____________________ lines never meet.", "lines": 0},
   {"type": "fill", "text": "3. ____________________ lines meet at right angles.", "lines": 0},
   {"type": "fill", "text": "4. The point where the two rays of an angle meet is the ____________________.", "lines": 0},
   {"type": "fill", "text": "5. In an argument, the other side’s opinion is the ____________________.", "lines": 0}]},
 {"title": "Part 2: Measure and draw", "directions": "Use your protractor and ruler. If a ray is too short to read, make it longer with the ruler.", "items": [
   {"type": "fill", "text": "6. 35° is ______________&nbsp;&nbsp;&nbsp;7. 142° is ______________&nbsp;&nbsp;&nbsp;8. 90° is ______________", "lines": 0},
   boxes(["<b>9.</b> Measure this angle. Is it acute or obtuse? ____________" + psvg(55) + "Measure: ________°",
          "<b>10.</b> Draw a <b>70°</b> angle. Draw the first ray with your ruler. Mark the vertex with a dot."], "2.0"),
   {"type": "choice", "text": "11. Circle every OBTUSE angle.", "options": ["89°", "91°", "118°", "175°", "180°"]},
   {"type": "write", "text": "12. Callie measured a narrow angle and wrote 140°. Explain her mistake and tell the real measure.", "lines": 3}]}],
 [{"title": "Part 3: Imani's survey", "directions": "Whole (90°, 180° or 360°), Add, Subtract, Check. Sketch each one in its box.", "items": [
   boxes(["<b>13.</b> A slanted avenue meets a straight street. One angle is 127°. What is the other angle on that side?<br><br>________°",
          "<b>14.</b> A ray splits a right angle into two parts. One part is 61°. What is the other part?<br><br><br>________°",
          "<b>15.</b> Three paths meet at a fountain. Two of the angles are 135° and 115°. What is the third angle?<br><br>________°",
          "<b>16.</b> A gate swings 1/5 of a full turn. How many degrees is that?<br><br><br>________°"], "1.3")]},
  {"title": "Part 4: Take the argument apart", "directions": "Read the paragraph.<br>(1) Our school should add a second recess. (2) First, students pay attention better after they move. (3) Our teacher timed us last week: after a ten-minute break, our class finished a math page four minutes faster. (4) Some people say that recess takes time away from learning. (5) However, ten minutes is less than the time we lose when students cannot sit still.", "items": [
   {"type": "fill", "text": "17. The claim is sentence ______. The evidence is sentence ______.", "lines": 0},
   {"type": "fill", "text": "18. Sentence 4 is the ____________________.", "lines": 0},
   {"type": "choice", "text": "19. Sentence 5 is the …", "options": ["reason", "rebuttal", "claim"]},
   {"type": "write", "text": "20. Write an argument (4 to 6 sentences): Should fifth graders have weekend homework? Give a claim, a reason with evidence, a counterclaim, and a rebuttal that starts with <i>However,</i>", "lines": 5}]}]]}

# =============== TEACHER ===============
teacher = {
 "objective": "Math (35 min): Ethan warms up with Lesson 12 (dividing decimals), then names and draws points, lines, line segments and rays with a ruler, tells parallel, perpendicular and intersecting lines apart, names angles by size (acute, right, obtuse, straight) with an index-card corner, measures angles with a protractor using the same four steps each time (Center, Base, Zero, Read) and checks the measure against acute or obtuse, draws a 70° angle with a protractor and ruler, treats angles as turns (a fraction of 360°; 30° for each space on a clock), and finds whole and missing angles with the same four steps each time (Whole, Add, Subtract, Check: 90°, 180° or 360°), including Pathways-style two-step problems. Reading (25 min): he names the parts of an argument (claim, reason, evidence, counterclaim, rebuttal), tells evidence (a fact that can be checked) from opinion, finds each part in a new opinion letter about Linden Street, sorts the sentences of a second argument by their jobs, places a comma after an introductory word, and types the reading words from memory.",
 "materials": ["The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
   "A <b>protractor</b> (clear plastic, with two rows of numbers) for Ethan to use and take home for the Packet",
   "A <b>ruler</b> (12 inches) for Ethan to use and take home for the Packet",
   "3 angle cards drawn before class with your protractor on half sheets of paper, each with rays at least 4 inches long and a dot at the vertex: card A = 40° (opens to the right), card B = 125° (opens to the right), card C = 70° (opens to the LEFT, so the base ray points left). Do not write the measures on the cards",
   "3 sheets of plain paper (9:37 a line, a line segment exactly 4 inches long, a ray, two parallel lines and one perpendicular; 9:51 his 70° angle)",
   "1 index card to use as a square corner (the right-angle tester), plus 11 blank index cards (Word Power: he writes the words in class and finishes the meanings on Friday)",
   "Whiteboard and marker (W, A, S, C at 9:56; the five parts of an argument as a ladder at 10:07)",
   "Pencil and paper"],
 "plan": plan([
   (2, "MATH (35 min) · Hello + a city planned with lines", "Class slides 1–2. He traces streets that never meet, square corners, and the narrow and wide corners on the avenue (27° and 153°)."),
   (3, "Warm-up: his misses first (Lesson 12)", "Class slide 3. 7.44 ÷ 3, 5.3 ÷ 100, 0.35 ÷ 7 and the marking flags ($2.45). One extra of any kind he missed on Lesson 12."),
   (2, "Math words", "Class slide 4. Line segment, ray, parallel lines, perpendicular lines, vertex, acute angle, obtuse angle. One word per index card."),
   (4, "Hands-on: lines, line segments and rays", "Class slides 5–6. With the ruler he draws and labels a line, a 4-inch line segment and a ray, then two parallel lines and one perpendicular. Then the ray, the perpendicular pair on the map and the 16 right angles."),
   (4, "Angles and their names", "Class slides 7–8. Index-card corner test on angle cards A, B and C (acute, obtuse, acute). Then sort eight measures into acute, right, obtuse and straight."),
   (6, "Hands-on: reading a protractor", "Class slides 9–10. Center, Base, Zero, Read. He measures cards A (40°), B (125°) and C (70°, base ray pointing left) with the real protractor. Then the two on-screen protractors (130° and 40°) and Callie’s mistake."),
   (5, "Draw an angle; angles are turns", "Class slides 11–12. He draws a 70° angle with the protractor and ruler and tests it with the card. Turns: 1/4, 1/2, 1/3, 1/6 of 360°; a clock has 12 spaces of 30°. Then 1/3 turn, 10:00 and the wrong-row 70°."),
   (5, "Angle addition and missing angles", "Class slides 13–14. Whole, Add, Subtract, Check: 40° + 25°, 180 − 112, 360 − (130 + 85). Then 35° + 48°, 180 − 124, 90 − 52 and the two-step avenue (63°)."),
   (2, "Find the mistake", "Class slide 15. The wrong whole (15° should be 105°) and angles around a point that add to 370°."),
   (2, "Math exit ticket", "Class slide 16 on his own: the protractor with the base ray pointing left (60°) and the statue (125°). Note his first answers."),
   (2, "READING (25 min) · Reading words", "Class slide 17. Claim, reason, counterclaim, rebuttal. Four more index cards. Evidence and persuade are review from Lessons 2 and 3."),
   (5, "The parts of an argument", "Class slide 18. Claim, reasons, evidence, counterclaim, rebuttal on the whiteboard as a ladder, with a signal word for each. Fact or opinion? The two comma rules."),
   (7, "Read: A Play Street for Linden Street", "Class slide 19. He reads the letter aloud and names the job of each paragraph. Then the claim, the evidence sentence and the counterclaim."),
   (5, "Name that part", "Class slide 20. Seven library sentences into claim, reason, evidence, counterclaim and rebuttal. He says why before each tap."),
   (3, "Words from memory", "Class slide 21. Claim, rebuttal, obtuse and perpendicular typed with no peeking."),
   (3, "Wrap-up + task list", "Class slide 22. He says the four protractor steps. Open the course page and read the task list together. The protractor and ruler go home with him.")]),
 "watch": [
   "<b>Reading the wrong row:</b> 130° for a narrow angle or 40° for a wide one. He finds the 0 on the base ray FIRST and reads only that row. Then he checks: acute or obtuse? The two rows always add to 180 at the same spot.",
   "<b>The center hole:</b> he lines up the bottom edge of the plastic instead of the base line, or puts the end of the base line on the vertex. The center hole (or cross) goes exactly on the vertex.",
   "<b>Short rays:</b> a ray that does not reach the numbers. He makes it longer with the ruler; the angle does not change.",
   "<b>Line, line segment, ray:</b> he counts arrows and endpoints. A ray is named endpoint first (ray FG starts at F).",
   "<b>Perpendicular or just intersecting:</b> lines that cross on a slant are intersecting, not perpendicular. He looks for the square corner (the small square, or the index-card test).",
   "<b>The wrong whole:</b> subtracting from 90 when the angles sit on a straight line, or from 180 around a point. He says the whole out loud (90, 180 or 360) before he subtracts, and checks that the parts add up.",
   "<b>Clock angles:</b> he counts the numbers instead of the spaces, or gives the long way around. 30° for each space, and the question asks for the SMALLER angle.",
   "<b>Every on-screen angle has one clear answer:</b> the protractor pictures land on a labeled ten, the base ray’s 0 is named under the picture, and every other figure shows its degrees. He never has to hold a protractor to the screen. Real measuring happens on paper: your three angle cards in class and item 9 of the Packet (55°; accept 53° to 57°).",
   "<b>Pathways Week 18 Math:</b> it opens with a dividing-decimals warm-up, gives only 2 tries, and only the first try earns points. He types line, line segment or ray, reads protractor pictures with a blue outer row and a red inner row, finds clock angles, fractions of a turn and missing angles, and solves two-step problems. Its Pre/Post sheet asks for a protractor. Its <b>Fix the Sentence</b> rounds want the same words in the same order with only capitals, punctuation or one grammar mistake fixed.",
   "<b>Evidence or opinion:</b> “jobs are more important” or “gardens are nice” cannot prove a claim. He asks, “Could I check this?” An expert’s words about her own work count as evidence.",
   "<b>Counterclaim and rebuttal:</b> he mixes them up. The counterclaim is the other side talking (Some people say …). The rebuttal is the writer’s answer (However, …).",
   "<b>Pathways Week 18 Reading:</b> it reads two letters about an empty lot on Linden Street (a garden or parking), asks for the claim, reasons, evidence, counterclaim and rebuttal by name (typed, so spelling counts), asks which evidence is stronger, and has him fix commas after introductory words and in a series. Our letters are about a different question on the same street (a Saturday play street), so nothing on Pathways is given away."],
 "packet_key": [
   {"item": "1", "answer": "ray"}, {"item": "2", "answer": "parallel"}, {"item": "3", "answer": "perpendicular"}, {"item": "4", "answer": "vertex"}, {"item": "5", "answer": "counterclaim (line segment is the extra choice)"},
   {"item": "6", "answer": "acute"}, {"item": "7", "answer": "obtuse"}, {"item": "8", "answer": "right (a right angle)"},
   {"item": "9", "answer": "Acute. 55° (accept 53° to 57°). The rays are short on purpose: he may need to make them longer with the ruler."},
   {"item": "10", "answer": "A 70° angle: check it with your protractor (accept 68° to 72°). It should be narrower than a square corner. If it measures 110°, he used the wrong row of numbers."},
   {"item": "11", "answer": "91°, 118° and 175°. (89° is acute; 180° is a straight angle.)"},
   {"item": "12", "answer": "She read the wrong row of numbers (the one that did not start at 0 on her base ray). A narrow angle is acute, less than 90°. The two rows add to 180, so the real measure is 40°."},
   {"item": "13", "answer": "53° (180 − 127)"}, {"item": "14", "answer": "29° (90 − 61)"}, {"item": "15", "answer": "110° (135 + 115 = 250; 360 − 250)"}, {"item": "16", "answer": "72° (360 ÷ 5)"},
   {"item": "17", "answer": "Claim: sentence 1. Evidence: sentence 3."}, {"item": "18", "answer": "counterclaim"}, {"item": "19", "answer": "rebuttal"},
   {"item": "20", "answer": "Any 4 to 6 sentences with a clear claim (for example, “Fifth graders should not have weekend homework.”), one reason with evidence that can be checked (a number, an example or an expert’s words, not another opinion), a counterclaim stated fairly (Some people say …), and a rebuttal that starts with However and a comma."}],
 "notes": "<b>For you only (do not share with Ethan):</b> this is the first geometry lesson of the course, so almost every word is new, and it is the most hands-on lesson so far: the protractor and the ruler stay in his hands for most of the math block. Bring both, and send both home with him, because Packet items 9 and 10 need them (the family prints the Packet at home on Friday). Draw the three angle cards before class with your own protractor and do not write the measures on them: A = 40°, B = 125°, C = 70° opening to the left. Card C is there on purpose so he has to find the other 0. The warm-up reviews Lesson 12 (dividing decimals): before class, check his Lesson 12 Show What You Know score and his Pathways Week 17 scores; if Lesson 12 is under 85, do one extra placeholder-zero problem and one extra “write a zero” problem on the whiteboard; if a Pathways Week 17 score is under 85, add a retake to the Monday line of his task list. No angle on the screen has to be measured with a real protractor: each protractor picture lands on a labeled ten with its 0 named, and every other figure shows its degrees, so each question has one clear answer. Long procedures are a weak spot, so the two procedures each have four named steps that never change: Center, Base, Zero, Read for the protractor, and Whole, Add, Subtract, Check for missing angles. The reading block builds on Lesson 2 (persuasive writing, evidence and reasoning) and adds the names claim, reason, counterclaim and rebuttal; reading is a strength, so it moves fast and ends with typed words. The 11 Word Power words go on index cards on Friday; all 11 are new as vocabulary words. <b>Finish:</b> if both math exit-ticket problems are right on the first try, he is ready for Pathways Week 18 Math (Saturday on his task list, aim for 85). Pathways Week 18 Reading is on Thursday. Monday is his retake day for either Pathways lesson under 85. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). If he scores under 85, open the Formspree missed list at the start of your next lesson together: a wrong-row protractor answer means three more angle cards and the question “acute or obtuse?” before each one; a missing-angle miss means saying the whole out loud and writing W, A, S, C; a clock miss means sketching the clock and counting spaces; a missed argument question means sorting five sentences into claim, reason, evidence, counterclaim and rebuttal out loud; a missed word means index-card practice. The Optional Social Studies link is self-paced and never blocks his next lesson. Promotion skill this lesson moves: lines and angles (MA.5.GR.1.1), with argument (ELA.5.R.2.4, ELA.5.C.1.3) in reading."}

L = {"student": "ethan", "n": 13, "title": TITLE,
 "goal": "I can name lines, line segments, rays and angles, measure and draw angles with a protractor, and find missing angles. I can find the claim, reasons, evidence, counterclaim and rebuttal in an argument.",
 "card": {"desc": "You help Imani and her uncle survey the streets of Washington, D.C.: you name <b>lines, line segments and rays</b>, tell <b>parallel</b> from <b>perpendicular</b>, measure and draw angles with a <b>protractor</b> and a ruler, and find missing angles on a line (180°) and around a point (360°). Then you read opinion letters from Linden Street and find the <b>claim</b>, <b>reasons</b>, <b>evidence</b>, <b>counterclaim</b> and <b>rebuttal</b> (Pathways Week 18)."},
 "win": "Every corner measured and every argument taken apart. Mr. Adeyemi says you are ready for your own survey crew!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": task_list(13, 18, WORDS,
   "Keep your protractor and ruler next to you. For a protractor picture, find the 0 on the base ray first. For a missing angle, say the whole (90°, 180° or 360°) before you subtract.",
   "Use what you learned in class: claim, reasons, evidence, counterclaim and rebuttal. Evidence is a fact that can be checked."),
 "also": [
  {"label": "Pathways Week 18 Math: The Capital Street Survey", "url": PW + "week18/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Keep your protractor and ruler next to you. Find the 0 on the base ray before you read a protractor, and say the whole (90°, 180° or 360°) before you find a missing angle. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "Pathways Week 18 Reading: The Lot on Linden Street", "url": PW + "week18/reading.html", "how": "Do this on Thursday (it is on your task list). You took apart arguments about Linden Street in class with different letters, so use what you learned: claim, reasons, evidence, counterclaim and rebuttal. Read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "OPTIONAL · Social Studies Week 12: Mexico, the Southwest and the Gold Rush", "url": PW + "week12/socialstudies.html", "how": OPT}]}
save(L)
