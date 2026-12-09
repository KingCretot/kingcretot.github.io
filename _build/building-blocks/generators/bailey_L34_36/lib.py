import json, re
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
PROMO = "Promotion skill this lesson moves: Multiply large numbers the standard way."
ZP = "Say it. Jonathan types."
def c(n): return f"{n:,}"
def N(n, *extra):
    s = f"{n:,}"; out = [s]
    if "," in s: out.append(str(n))
    return out + [str(x) for x in extra]
def D(n, *extra):
    """dollar answers: number, plus 'N dollars'"""
    return N(n) + [f"{n:,} dollars"] + [str(x) for x in extra]
def R(q, r):
    return [f"{q} R {r}", f"{q}R{r}", f"{q} r {r}", f"{q} r{r}", f"{q} remainder {r}", f"{q} rem {r}"]
def F(q, answers, why, no, hint=None, ph=None, visual=None):
    assert "____" in q or "?" in q, q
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
def rnd(n):
    """round a whole number to its leading place (two-digit -> nearest ten); one-digit stays"""
    if n < 10: return n
    p = 10 ** (len(str(n)) - 1)
    return ((n + p // 2) // p) * p
def est(a, b): return rnd(a) * rnd(b)
def ES(a, b):
    """'30 × 20 = 600'"""
    return f"{c(rnd(a))} × {c(rnd(b))} = {c(est(a, b))}"
def nozero(a, b):
    """the wrong product when the placeholder zero is forgotten (b two-digit)"""
    return a * (b % 10) + a * (b // 10)
def vm(a, b, rows=2, total=True, wrong_second=None):
    """vertical standard-algorithm layout: a on top, b below. rows = partial rows shown."""
    p1 = a * (b % 10); p2 = a * (b // 10) * 10
    if wrong_second is not None: p2 = wrong_second
    tot = p1 + p2
    w = max(len(c(tot)), len(str(a)) + 2, len(str(b)) + 2) + 2
    L = [str(a).rjust(w), ("× " + str(b)).rjust(w), ("-" * (w - 2)).rjust(w)]
    if rows >= 1: L.append(c(p1).rjust(w))
    if rows >= 2: L.append(c(p2).rjust(w))
    if rows >= 2 and total:
        L.append(("-" * (w - 2)).rjust(w)); L.append(c(tot).rjust(w))
    return "\n".join(L)
def ld(dividend, divisor, steps=None, blank=False):
    """long division layout like the exemplars (monospace)."""
    Dd = str(dividend); off = len(str(divisor)) + 3
    head = f"{divisor} ) {Dd}"; bar = " " * (off - 1) + "_" * (len(Dd) + 1)
    if blank: return "\n" + bar + "\n" + head
    first = next(i for i in range(len(Dd)) if int(Dd[:i + 1]) >= divisor)
    lines = []; qd = ""; r = int(Dd[:first]) if first else 0; done = 0
    total = len(Dd) - first
    if steps is None: steps = total
    for i in range(first, len(Dd)):
        cur = r * 10 + int(Dd[i]); end = off + i
        if done >= steps: break
        if i > first: lines.append(str(cur).rjust(end + 1))
        d = cur // divisor; prod = d * divisor; qd += str(d)
        p = "-" + str(prod)
        lines.append(p.rjust(end + 1)); lines.append(("-" * len(p)).rjust(end + 1))
        r = cur - prod; done += 1
        lines.append(str(r).rjust(end + 1)) if (i == len(Dd) - 1 or done >= steps) else None
    ql = " " * (off + first) + qd + ((" R " + str(r)) if (done == total and r) else "")
    return ql + "\n" + bar + "\n" + head + "\n" + "\n".join(lines)
def passage_items(items, text):
    for it in items: it["visual"] = P(text)
    return items
def zoom(items):
    for it in items:
        if it.get("type") == "fill": it["placeholder"] = ZP
    return items
DBL = "It has one short vowel and ends in one consonant, so double that consonant before -{s}."
SPELL = {
 # word: (base, suffix, rule sentence, nudge, start, wrong form)
 "planning": ("plan", "ing", "<i>Plan</i> has one short vowel and ends in one consonant, so <b>double the n</b> before -ing.", "Start with <i>plan</i>. One short vowel, one consonant at the end: double it. Then add -ing.", "plann", "planing"),
 "shopping": ("shop", "ing", "<i>Shop</i> has one short vowel and ends in one consonant, so <b>double the p</b> before -ing.", "Start with <i>shop</i>. One short vowel, one consonant at the end: double it. Then add -ing.", "shopp", "shoping"),
 "pricing": ("price", "ing", "<b>Drop the silent e</b> in <i>price</i> before -ing.", "Start with <i>price</i>. Drop the silent e. Then add -ing.", "pric", "priceing"),
 "estimated": ("estimate", "ed", "<b>Drop the silent e</b> in <i>estimate</i> before -ed. Only one e: the e in -ed.", "Start with <i>estimate</i>. Drop the silent e. Then add -ed.", "estim", "estimateed"),
 "deciding": ("decide", "ing", "<b>Drop the silent e</b> in <i>decide</i> before -ing.", "Start with <i>decide</i>. Drop the silent e. Then add -ing.", "decid", "decideing"),
 "copied": ("copy", "ed", "<i>Copy</i> ends in a consonant and y, so <b>change the y to i</b> before -ed.", "Start with <i>copy</i>. Change the y to i. Then add -ed.", "copi", "copyed"),
 "hurried": ("hurry", "ed", "<i>Hurry</i> ends in a consonant and y, so <b>change the y to i</b> before -ed. Keep both r's.", "Start with <i>hurry</i>. Change the y to i. Then add -ed.", "hurri", "hurryed"),
 "budgeting": ("budget", "ing", "<b>No change</b>: just add -ing. One t. Say <i>BUD-get</i>: the loud part is the first part, so the t is not doubled.", "Start with <i>budget</i>. Nothing changes. Just add -ing. One t.", "budget", "budgetting"),
}
WORDS = list(SPELL)
def SW(word, clue, parts=False, z=False, fix=False):
    b, s, rule, nudge, st, wrong = SPELL[word]
    why = f"<b>{b} + {s}</b> = {word}. {rule}"
    if fix:
        d = F(f"This spelling word has a mistake: <b>{wrong}</b>. Type it correctly: ____", [word], why, "Say the base word and the suffix out loud. Which rule fits: double, drop the e, change y to i, or no change?", f"{b} + {s}. It starts with <b>{st}</b>.")
    else:
        q = clue + (f" &nbsp; ({b} + {s})" if parts else "")
        d = F(q, [word], why, nudge, f"It starts with <b>{st}</b>.")
    if z: d["placeholder"] = ZP
    return d
def save(L):
    json.dump(L, open(OUT + f"bailey_L{L['n']}.json", "w"), ensure_ascii=False, indent=1)
    print("saved", L["n"])
