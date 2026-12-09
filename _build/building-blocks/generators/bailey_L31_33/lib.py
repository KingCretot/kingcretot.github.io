"""Shared helpers for Bailey Lessons 31-33 (Project week 1: Two-Digit x Two-Digit)."""
import json, re, glob
ROOT = "/home/claude/bb-src/_build/building-blocks/"
OUT = ROOT + "data/"
PROMO = "Promotion skill this lesson moves: Multiply large numbers the standard way."
ZP = "Say it. Jonathan types."
BOOK = "In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i> by Cressida Cowell; ask what she is reading now."

# ---------- fixed project facts (never change) ----------
BUDGET = 900; GUESTS = 14; PLATE = 23; FAMILY = 6; MUSEUM = 18; GOLF = 13
PAGES = 24; PHOTOS = 16; PACK = 50; PACK_COST = 12; BOX = 12; BOX_COST = 28
DINNER = GUESTS * PLATE            # 322
CUP_BOXES = -(-GUESTS // BOX)      # 2 boxes (1 box of 12 is not enough for 14)
CUPCAKES = CUP_BOXES * BOX_COST    # 56
FRIDAY = DINNER + CUPCAKES         # 378
LEFT = BUDGET - FRIDAY             # 522
assert (DINNER, CUP_BOXES, CUPCAKES, FRIDAY, LEFT) == (322, 2, 56, 378, 522)
FIXED = {(14, 23), (16, 24)}

# ---------- products already used in earlier Bailey lessons ----------
def _earlier():
    s = set()
    for f in glob.glob(OUT + "bailey_L*.json"):
        if int(re.search(r"L(\d+)\.json", f).group(1)) > 30: continue
        t = re.sub(r"<[^>]+>", "", open(f).read())
        for a, b in re.findall(r"\b(\d\d) × (\d\d)\b", t): s.add(tuple(sorted((int(a), int(b)))))
    return s
EARLIER = _earlier()
USED = {}
COLL = []
DUPS = []
def use(a, b, where=""):
    """Register a main two-digit x two-digit problem; it must be new for Bailey."""
    k = tuple(sorted((a, b)))
    if not (k in FIXED or k not in EARLIER): COLL.append((a, b, where))
    prev = USED.setdefault(k, [])
    if k not in FIXED and prev and any(w[:3] != where[:3] for w in prev): DUPS.append((a, b, prev[0], where))
    prev.append(where)
    return a * b

# ---------- question builders ----------
def N(n, *extra):
    s = f"{n:,}"; out = [s]
    if "," in s: out.append(str(n))
    return out + list(extra)
def F(q, answers, why, no, hint=None, ph=None, visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d
def M(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices) and no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    assert len(set(choices)) == len(choices), q
    d = {"q": q, "choices": choices, "a": a, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d
def P(text): return {"kind": "passage", "text": text}
def BT(text, sub=None):
    d = {"kind": "bigtext", "text": text}
    if sub: d["sub"] = sub
    return d
def LD(text): return {"kind": "longdiv", "text": text}
def passage_items(items, text):
    for it in items: it["visual"] = P(text)
    return items
def zoom(items):
    for it in items:
        if it.get("type") == "fill": it["placeholder"] = ZP
    return items
def c(n): return f"{n:,}"
def tn(t): return f"{t} ten" if t == 1 else f"{t} tens"

# ---------- the standard algorithm ----------
def parts(a, b):
    """a on top, b below. Returns ones digit, tens digit, ones row, tens row, product."""
    o, t = b % 10, b // 10
    return o, t, o * a, t * 10 * a, a * b
def carry_of(a, d):
    """the small number carried when digit d multiplies the ones digit of a"""
    return (d * (a % 10)) // 10
def V(a, b, rows=None, total=None, carry=None, stage=None):
    """Vertical layout in monospace (rendered by the 'longdiv' visual, which is a plain <pre> box).
    stage: 'blank' | 'r1' | 'zero' | 'r2' | 'all'. rows/total override what is written (for wrong work).
    carry: a small digit shown above the tens column of the top number."""
    o, t, r1, r2, p = parts(a, b)
    if stage:
        rows = {"blank": [], "r1": [r1], "zero": [r1, "0"], "r2": [r1, r2], "all": [r1, r2]}[stage]
        if stage == "all": total = p
    rows = [r if isinstance(r, str) else str(r) for r in (rows or [])]
    tot = None if total is None else str(total)
    w = max([len(str(a)), len(str(b)) + 2, len(str(p))] + [len(r) for r in rows] + ([len(tot)] if tot else [])) + 1
    L = []
    if carry: L.append((str(carry) + " ").rjust(w))
    L.append(str(a).rjust(w))
    L.append(("× " + str(b)).rjust(w))
    L.append(" " + "-" * (w - 1))
    for r in rows: L.append(r.rjust(w))
    if tot is not None:
        L.append(" " + "-" * (w - 1)); L.append(tot.rjust(w))
    return "\n".join(L)
def VV(a, b, **k): return LD(V(a, b, **k))
def ones_talk(a, d, place="ones"):
    """Sentence that walks through digit d times a (two-digit a), with the carried number."""
    x, y = a % 10, a // 10
    p1 = d * x; cy = p1 // 10; p2 = d * y
    if cy:
        return f"{d} × {x} = {p1}: write {p1 % 10}, carry {cy}. {d} × {y} = {p2}, plus the {cy} you carried = {p2 + cy}."
    return f"{d} × {x} = {p1}: write {p1}. {d} × {y} = {p2}: write {p2}."
def why(a, b, short=False):
    o, t, r1, r2, p = parts(a, b)
    assert o and t
    if short: return f"Ones row: {o} × {a} = {c(r1)}. Tens row: {t}0 × {a} = {c(r2)}. Add: {c(r1)} + {c(r2)} = <b>{c(p)}</b>."
    return (f"Ones row: {o} × {a} = {c(r1)}. Tens row: {t}0 × {a} = {c(r2)} (the 0 holds the ones place). "
            f"Add the rows: {c(r1)} + {c(r2)} = <b>{c(p)}</b>.")
def no_placeholder(a, b):
    """The classic mistake: second row written without the 0."""
    o, t, r1, r2, p = parts(a, b)
    return t * a, r1 + t * a
def no_carry(a, b):
    """Mistake: the carried number in the ones row is never added. Returns wrong ones row, wrong total."""
    o, t, r1, r2, p = parts(a, b)
    x, y = a % 10, a // 10
    assert carry_of(a, o), "no carry in this ones row"
    wrong = (o * y) * 10 + (o * x) % 10
    return wrong, wrong + r2
def Q(a, b, where="", blank=True, lead="Multiply the standard way: ", hint=True, z=False):
    """Typed two-digit x two-digit problem."""
    o, t, r1, r2, p = parts(a, b); use(a, b, where)
    d = F(f"{lead}<b>{a} × {b}</b> = ____", N(p), why(a, b),
          "Two rows. Do the ones row first. Then write a 0 and do the tens row. Add the two rows.",
          f"The ones row is {o} × {a} = {c(r1)}." if hint else None,
          visual=VV(a, b, stage="blank") if blank else None)
    if z: d["placeholder"] = ZP
    return d
def QROW(a, b, row, where="", z=False):
    """Typed: what is the ones row / the tens row?"""
    o, t, r1, r2, p = parts(a, b); use(a, b, where)
    if row == "ones":
        d = F(f"In <b>{a} × {b}</b>, what number goes in the <b>ones row</b> (the first row)? ____", N(r1),
              f"The ones row is {o} × {a} = <b>{c(r1)}</b>. " + ones_talk(a, o),
              f"The ones row is the ones digit of {b} times {a}. Which digit of {b} is in the ones place?",
              f"{o} × {a} = ?")
    else:
        d = F(f"In <b>{a} × {b}</b>, what number goes in the <b>tens row</b> (the second row)? ____", N(r2),
              f"The {t} in {b} is {tn(t)}, so the tens row is {t}0 × {a} = <b>{c(r2)}</b>. Write the 0 first, then {t} × {a} = {c(t * a)}.",
              f"The {t} in {b} means {t}0. Write a 0 in the ones place first. Then multiply {t} × {a}.",
              f"{t} × {a} = {c(t * a)}. Now put the 0 after it.")
    if z: d["placeholder"] = ZP
    return d
def QFIX(name, a, b, where="", z=False):
    """Typed: someone left out the placeholder zero. Fix it."""
    o, t, r1, r2, p = parts(a, b); use(a, b, where)
    bad_row, bad = no_placeholder(a, b)
    d = F(f"{name} multiplied <b>{a} × {b}</b> and got <b>{c(bad)}</b>. The rows were {c(r1)} and {c(bad_row)}. Fix it. {a} × {b} = ____", N(p),
          f"The second row is {t}0 × {a}, so it must be {c(r2)}, not {c(bad_row)}. {c(r1)} + {c(r2)} = <b>{c(p)}</b>.",
          f"Look at the second row. The {t} in {b} is {tn(t)}. What is missing from {c(bad_row)}?",
          f"The second row should be {c(r2)}.")
    if z: d["placeholder"] = ZP
    return d
def QZERO(a, b, pos):
    """Multiple choice: why does the tens row end in 0?"""
    o, t, r1, r2, p = parts(a, b)
    right = f"Because the {t} in {b} is {tn(t)}, so that row is {t}0 × {a}, and the 0 holds the ones place."
    wrong = [("Because every answer to a times problem ends in 0.", f"Not true: the answer here is {c(p)}."),
             (f"Because {a} has a 0 in it.", f"There is no 0 in {a}. Look at the place of the {t} in {b}."),
             ("Because you always add a zero to the second number you write.", f"A 0 is not added for no reason. It holds the ones place because you are multiplying by {tn(t)}.")]
    ch = [w[0] for w in wrong]; no = [w[1] for w in wrong]
    ch.insert(pos, right); no.insert(pos, None)
    return M(f"In <b>{a} × {b}</b>, the tens row is <b>{c(r2)}</b>. Why does it end in 0?", ch, pos,
             f"The {t} stands for {t}0. {t}0 × {a} = {c(r2)}. The 0 in the ones place shows you multiplied by tens.", no)
def BOX4(a, b, show=True):
    """Four-box area model: a across the top (tens, ones), b down the side (tens row on top, ones row below)."""
    A = [a // 10 * 10, a % 10]; B = [b // 10 * 10, b % 10]
    col = ["#E3F0FF", "#FFF4D6"]
    h = '<table class="area"><tr><th></th>' + "".join(f"<th>{x}</th>" for x in A) + "</tr>"
    for i, y in enumerate(B):
        h += f"<tr><th>{y}</th>"
        for x in A:
            h += f'<td style="background:{col[i]}">' + (f"{x} × {y}<br><b>{c(x * y)}</b>" if show else "?") + "</td>"
        h += "</tr>"
    return {"kind": "svg", "svg": h + "</table>"}

# ---------- spelling: the y-to-i rule ----------
SPELL = {
 "carried": ("carry", "ed", "carr", "change", "It means took from one place to another."),
 "tried": ("try", "ed", "tri", "change", "It means made an effort."),
 "happiest": ("happy", "est", "happ", "change", "It means the most happy of all."),
 "families": ("family", "es", "famil", "change", "It means more than one family."),
 "easier": ("easy", "er", "eas", "change", "It means more easy."),
 "replied": ("reply", "ed", "repl", "change", "It means answered."),
 "studying": ("study", "ing", "stud", "ing", "It means learning about something."),
 "enjoyed": ("enjoy", "ed", "enjo", "vowel", "It means liked doing something."),
}
WRONG = {"carried": "carryed", "tried": "tryed", "happiest": "happyest", "families": "familys", "easier": "easyer",
         "replied": "replyed", "studying": "studing", "enjoyed": "enjoied"}
WORDS = list(SPELL)
def _rule(word):
    b, s, st, kind, extra = SPELL[word]
    if kind == "change": return f"A consonant comes before the y in <i>{b}</i>, so change the y to i, then add -{s}."
    if kind == "ing": return f"The suffix is -ing, so keep the y. Never write two i's in a row."
    return f"A vowel (o) comes before the y in <i>{b}</i>, so keep the y and add -{s}."
def _nudge(word):
    b, s, st, kind, extra = SPELL[word]
    if kind == "change": return f"Start with <i>{b}</i>. Change the y to i. Then add -{s}."
    if kind == "ing": return f"Start with <i>{b}</i>. Keep the y, because the suffix is -ing. Then add -ing."
    return f"Start with <i>{b}</i>. A vowel comes before the y, so keep the y. Then add -{s}."
def SW(word, clue=None, show_parts=True, z=False, fix=False):
    b, s, st, kind, extra = SPELL[word]
    w = f"<b>{b} + {s}</b> = {word}. {_rule(word)} {extra}"
    if fix:
        d = F(f"This spelling word has a mistake: <b>{WRONG[word]}</b>. Type it correctly: ____", [word], w,
              "Say the base word and the suffix out loud. What happens to the y?", f"{b} + {s}: " + _nudge(word).split(". ", 1)[1])
    else:
        d = F(clue + (f" &nbsp; ({b} + {s})" if show_parts else ""), [word], w, _nudge(word), f"It starts with <b>{st}</b>.")
    if z: d["placeholder"] = ZP
    return d

def save(L):
    assert not COLL, f"used in an earlier Bailey lesson: {COLL}"
    assert not DUPS, f"same problem in two of this week's lessons: {DUPS}"
    p = OUT + f"bailey_L{L['n']}.json"
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    return p

def key_match(V_, right):
    """packet key line for the match item; also checks that the right column is scrambled"""
    short = dict(V_)
    words = list(short)
    assert sorted(right) == sorted(short.values())
    assert [right.index(short[w]) for w in words] != list(range(len(words)))
    return "; ".join(f"{w} → {short[w]}" for w in words)

PW6 = "https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/week6/math.html"

def QFIXC(name, a, b, where="", z=False):
    """Typed: the carried number in the ones row was never added. Fix it."""
    o, t, r1, r2, p = parts(a, b); use(a, b, where)
    w1, wt = no_carry(a, b); cy = carry_of(a, o)
    d = F(f"{name} multiplied <b>{a} × {b}</b> and got <b>{c(wt)}</b>. The rows were {c(w1)} and {c(r2)}. Fix it. {a} × {b} = ____", N(p),
          f"The ones row is {o} × {a}. " + ones_talk(a, o) + f" So the ones row is {c(r1)}, not {c(w1)}. {c(r1)} + {c(r2)} = <b>{c(p)}</b>.",
          f"Check the ones row: {o} × {a}. Was the carried {cy} added?", f"The ones row should be {c(r1)}.")
    if z: d["placeholder"] = ZP
    return d
def QDIAG(name, a, b, kind, order=(0, 1, 2, 3), where="", visual=False):
    """Multiple choice: look at the rows and say what went wrong. kind: zero | carry | add."""
    o, t, r1, r2, p = parts(a, b); use(a, b, where)
    if kind == "zero":
        rows = [r1, t * a]; tot = r1 + t * a
        no = [None, f"The ones row is right: {o} × {a} = {c(r1)}.", f"{c(r1)} + {c(t * a)} really is {c(tot)}. The trouble is in a row.", f"{t}0 × {a} alone is {c(r2)}, so {c(tot)} is too small."]
        w = f"The {t} in {b} is {tn(t)}, so the second row must be {t}0 × {a} = {c(r2)}, not {c(t * a)}. The right answer is {c(p)}."
    elif kind == "carry":
        w1, tot = no_carry(a, b); rows = [w1, r2]
        no = [f"The second row, {c(r2)}, ends in 0 and is right: {t}0 × {a} = {c(r2)}.", None, f"{c(w1)} + {c(r2)} really is {c(tot)}. The trouble is in a row.", f"Check the ones row: {o} × {a} is {c(r1)}, not {c(w1)}."]
        w = ones_talk(a, o) + f" The ones row must be {c(r1)}, not {c(w1)}. The right answer is {c(p)}."
    else:
        tot = kind; rows = [r1, r2]; assert tot != p
        no = [f"The second row, {c(r2)}, ends in 0 and is right.", f"The ones row is right: {o} × {a} = {c(r1)}.", None, f"{c(r1)} + {c(r2)} is {c(p)}, not {c(tot)}."]
        w = f"Both rows are right, but {c(r1)} + {c(r2)} = {c(p)}, not {c(tot)}. Line up the columns and add again."
    ch = ["The 0 is missing in the second row.", "A carried number was not added in the ones row.", "The two rows were added wrong.", "Nothing. The answer is correct."]
    ans = {"zero": 0, "carry": 1}.get(kind, 2)
    ch2 = [ch[i] for i in order]; no2 = [no[i] for i in order]
    q = f"{name} multiplied <b>{a} × {b}</b>. The rows were <b>{c(rows[0])}</b> and <b>{c(rows[1])}</b>, and the answer was <b>{c(tot)}</b>. What went wrong?"
    return M(q, ch2, order.index(ans), w, no2, visual=VV(a, b, rows=rows, total=tot) if visual else None)
def QROWS(a, b, pos):
    o_, t_, a1, a2, pr = parts(a, b)
    right = f"{c(a1)} and {c(a2)}"
    wrong = [(f"{c(a1)} and {c(t_ * a)}", f"The second row has no 0. The {t_} in {b} is {tn(t_)}, so the row is {c(a2)}."),
             (f"{c(a1 * 10)} and {c(t_ * a)}", f"The 0 is on the wrong row. The ones row is {o_} × {a} = {c(a1)}. The tens row gets the 0."),
             (f"{c(o_ * (a % 10))} and {c(t_ * 10 * (a // 10 * 10))}", f"That is only two of the four boxes: {o_} × {a % 10} and {t_}0 × {a // 10 * 10}. Each row multiplies the whole number {a}.")]
    ch = [w[0] for w in wrong]; no = [w[1] for w in wrong]
    ch.insert(pos, right); no.insert(pos, None)
    return M(f"Which two rows belong to <b>{a} × {b}</b>?", ch, pos, f"Ones row: {o_} × {a} = {c(a1)}. Tens row: {t_}0 × {a} = {c(a2)}.", no)
def Q0(a, b, where="", z=False):
    """Typed: one factor ends in 0, so one row is enough. a x b with b a multiple of 10 (or a, then turn it around)."""
    use(a, b, where)
    if b % 10: a2, b2 = b, a
    else: a2, b2 = a, b
    t = b2 // 10; p = a * b
    turn = f"Turn it around: {a2} × {b2}. " if (a2, b2) != (a, b) else ""
    d = F(f"<b>{a} × {b}</b> = ____", N(p), turn + f"{b2} is {tn(t)} and 0 ones, so one row is enough. Write the 0, then {t} × {a2} = {c(t * a2)}: <b>{c(p)}</b>.",
          f"One factor ends in 0. Write a 0 in the ones place, then multiply by the {t}.", f"{t} × {a2} = {c(t * a2)}. Now put the 0 after it.")
    if z: d["placeholder"] = ZP
    return d
