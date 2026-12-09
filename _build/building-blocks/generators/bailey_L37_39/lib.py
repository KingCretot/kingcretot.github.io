"""Helpers for Bailey Lessons 37-39 (Project week 3: Multi-Step Budget Problems).
Every number that a student sees is computed here or asserted in verify.py."""
import json, math
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
PROMO = "Promotion skill this lesson moves: Multi-step word problems, with remainders."
ZP = "Say it. Jonathan types."
BOOKNOTE = "In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i>; ask what she is reading now."

# ---- fixed project facts (from the Feb-Mar brief; do not change) ----
BUDGET = 900
GUESTS, PLATE = 14, 23
FAMILY, MUSEUM, GOLF = 6, 18, 13
PAGES, PER_PAGE = 24, 16
PACK, PACK_PRICE = 50, 12
BOX, BOX_PRICE = 12, 28
DINNER = GUESTS * PLATE                      # 322
BOXES = math.ceil(GUESTS / BOX)              # 2
CUPCAKES = BOXES * BOX_PRICE                 # 56
FRIDAY = DINNER + CUPCAKES                   # 378
MUS = FAMILY * MUSEUM                        # 108
GLF = FAMILY * GOLF                          # 78
SATURDAY = MUS + GLF                         # 186
PHOTOS = PAGES * PER_PAGE                    # 384
PACKS = math.ceil(PHOTOS / PACK)             # 8
PRINTS = PACKS * PACK_PRICE                  # 96
TOTAL = FRIDAY + SATURDAY + PRINTS           # 660
LEFT = BUDGET - TOTAL                        # 240
assert (DINNER, BOXES, CUPCAKES, FRIDAY, MUS, GLF, SATURDAY, PHOTOS, PACKS, PRINTS, TOTAL, LEFT) == \
       (322, 2, 56, 378, 108, 78, 186, 384, 8, 96, 660, 240)
assert TOTAL < BUDGET

def c(n): return f"{n:,}"
def N(n, *extra):
    s = f"{n:,}"; out = [s]
    if "," in s: out.append(str(n))
    return out + [str(e) for e in extra]
def D(n, *extra):
    """dollar answers: 322, 322 dollars (the engine ignores $ and punctuation)"""
    return N(n, f"{n} dollars", *extra)
def RA(q, r):
    return [f"{q} R {r}", f"{q}R{r}", f"{q} r {r}", f"{q} r{r}", f"{q} remainder {r}", f"{q} rem {r}"]
def F(q, answers, why, no, hint=None, ph=None, visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    assert "____" in q or "?" in q, q
    assert all(len(a) <= 30 for a in d["answers"]), q
    return d
def M(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices) and no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    assert len(set(choices)) == len(choices) and 3 <= len(choices) <= 4, q
    d = {"q": q, "choices": choices, "a": a, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d
def P(text): return {"kind": "passage", "text": text}
def BT(text, sub=None):
    d = {"kind": "bigtext", "text": text}
    if sub: d["sub"] = sub
    return d
def LD(text): return {"kind": "longdiv", "text": text}
def EM(text): return {"kind": "emoji", "text": text}
def div(a, b):
    """long division layout, one cycle or more, with the remainder shown"""
    Dv = str(a); off = len(str(b)) + 3
    head = f"{b} ) {Dv}"; bar = " " * (off - 1) + "_" * (len(Dv) + 1)
    first = next(i for i in range(len(Dv)) if int(Dv[:i + 1]) >= b)
    lines = []; qd = ""; r = int(Dv[:first]) if first else 0; last = None
    for i in range(first, len(Dv)):
        cur = r * 10 + int(Dv[i]); end = off + i
        if i > first: lines.append((str(r) + Dv[i]).rjust(end + 1))
        d = cur // b; prod = d * b; qd += str(d); p = "-" + str(prod)
        lines.append(p.rjust(end + 1)); lines.append(("-" * len(p)).rjust(end + 1))
        r = cur - prod; last = end
    lines.append(str(r).rjust(last + 1))
    assert int(qd) == a // b and r == a % b
    ql = " " * (off + first) + qd + (f" R {r}" if r else "")
    return ql + "\n" + bar + "\n" + head + "\n" + "\n".join(lines)
def blank(a, b):
    Dv = str(a); off = len(str(b)) + 3
    return "\n" + " " * (off - 1) + "_" * (len(Dv) + 1) + "\n" + f"{b} ) {Dv}"
def mult(a, b):
    """standard algorithm layout for a two-digit x two-digit product (a on top)"""
    o, t = b % 10, b // 10
    r1, r2 = a * o, a * t * 10
    w = len(str(a * b)) + 2
    L = [str(a).rjust(w), ("× " + str(b)).rjust(w), "-" * w, str(r1).rjust(w), str(r2).rjust(w), "-" * w, str(a * b).rjust(w)]
    return "\n".join(L)
def passage_items(items, text):
    for it in items: it["visual"] = P(text)
    return items
def zoom(items):
    for it in items:
        if it.get("type") == "fill": it["placeholder"] = ZP
    return items

# ---- problem helpers: they compute the answer and write the explanation ----
def packs(need, per):
    q, r = divmod(need, per); n = q + (1 if r else 0)
    return q, r, n
def why_packs(need, per, thing="pack", item=None):
    q, r, n = packs(need, per)
    assert r, "pick numbers with a remainder"
    it = item or "left over"
    pl = thing + ("es" if thing.endswith("x") else "s")
    first = f"1 {thing} is" if q == 1 else f"{q} {pl} are"
    return f"{c(need)} ÷ {per} = {q} R {r}. {first} not enough: {r} {it} still need a {thing}. Round up to <b>{n}</b>."
def why_packs_cost(need, per, price, thing="pack", item=None):
    q, r, n = packs(need, per)
    return why_packs(need, per, thing, item).replace(f"<b>{n}</b>", str(n)) + f" Then {n} × ${price} = <b>${c(n * price)}</b>."

# ---- spelling: Greek and Latin roots ----
SPELL = {
 "transport": ("trans + port", "<i>trans</i> means across and <i>port</i> means carry", "tra", "to carry something from one place to another"),
 "export": ("ex + port", "<i>ex</i> means out and <i>port</i> means carry", "exp", "to send goods out of a country to sell them"),
 "telephone": ("tele + phone", "<i>tele</i> means far and <i>phone</i> means sound", "tele", "a tool that carries sound from far away"),
 "photograph": ("photo + graph", "<i>photo</i> means light and <i>graph</i> means write or draw", "pho", "a picture made with light"),
 "autograph": ("auto + graph", "<i>auto</i> means self and <i>graph</i> means write", "aut", "your own name, written by you"),
 "portable": ("port + able", "<i>port</i> means carry and <i>-able</i> means can be", "port", "easy to carry"),
 "telescope": ("tele + scope", "<i>tele</i> means far and <i>scope</i> means look", "tele", "a tool for looking at things far away"),
 "paragraph": ("para + graph", "<i>para</i> means beside and <i>graph</i> means write", "par", "a group of sentences about one idea"),
}
WORDS = list(SPELL)
def SW(word, clue=None, parts=True, z=False, fix=None):
    pr, roots, st, mean = SPELL[word]
    why = f"<b>{pr}</b> = {word}: {roots}. It means {mean}."
    no = f"Say the parts out loud: {pr}. Spell one part at a time."
    if fix:
        assert fix != word
        return F(f"This spelling word has a mistake: <b>{fix}</b>. Type it correctly: ____", [word], why, no, f"The parts are <b>{pr}</b>.")
    q = clue + (f" &nbsp; ({pr})" if parts else "")
    assert "____" in q
    d = F(q, [word], why, no, f"It starts with <b>{st}</b>.")
    if z: d["placeholder"] = ZP
    return d
def VQ(words, word, others, pos, q=None):
    """vocabulary multiple choice: which word fits the meaning"""
    W = {w["word"]: w for w in words}
    ch = list(others); ch.insert(pos, word)
    no = [None if x == word else f"<i>{x[0].upper() + x[1:]}</i> means: {W[x]['short']}." for x in ch]
    return M(q or f"Which word or phrase means <i>{W[word]['short']}</i>?", ch, pos, f"<i>{word[0].upper() + word[1:]}</i> means: {W[word]['short']}.", no)
def vocab_cards(words):
    return [{k: w[k] for k in ("word", "pos", "emoji", "meaning", "example")} for w in words]
def match(words, order):
    assert sorted(order) == list(range(len(words))) and order != list(range(len(words)))
    left = [w["word"] for w in words]
    right = [words[i]["short"] for i in order]
    key = "; ".join(f"{w['word']} → {w['short']}" for w in words)
    return {"type": "match", "text": "1. Match each word to its meaning.", "left": left, "right": right}, key
def plan_ok(plan, nslides):
    import re
    refs = []; t = 0
    for b in plan:
        a, z = re.split("–", b["time"]); f = lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1])
        assert f(a) == t, b; t = f(z)
        m = re.match(r"Class slides? (\d+)(?:–(\d+))?\.", b["do"]); assert m, b["do"]
        x = int(m.group(1)); y = int(m.group(2) or x); refs += list(range(x, y + 1))
    assert t == 60 and refs == list(range(1, nslides + 1)), (t, refs, nslides)
def save(L):
    plan_ok(L["teacher"]["plan"], len(L["teach"]["slides"]))
    assert L["teacher"]["notes"].endswith(PROMO)
    for key in ("teach",):
        for i, s in enumerate(L[key]["slides"]): assert s.get("notes"), i
    json.dump(L, open(OUT + f"bailey_L{L['n']}.json", "w"), ensure_ascii=False, indent=1)
    print("saved", L["n"], "teach", len(L["teach"]["slides"]), "after", len(L["slides"]), "practice", len(L["practice"]["questions"]))
