"""Helpers for Bailey Lessons 40-42 (Project week 4: Writing to inform from more than one source).
Every number a student sees is computed here or in the lesson scripts; verify.py re-checks the files."""
import json, math, re
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
PROMO = "Promotion skill this lesson moves: Write to inform, using more than one source."
ZP = "Say it. Jonathan types."
BOOKNOTE = "In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i>; ask what she is reading now."

# ---- fixed project facts (from the Feb-Mar brief; do not change) ----
BUDGET = 900
GUESTS, PLATE = 14, 23
FAMILY, MUSEUM, GOLF = 6, 18, 13
PAGES, PER_PAGE = 24, 16
PACK, PACK_PRICE = 50, 12
BOX, BOX_PRICE = 12, 28
PASTA, GRILL = 19, 32                        # the other two plates on the Rosa's Kitchen menu (Lesson 31)
DINNER = GUESTS * PLATE
BOXES = math.ceil(GUESTS / BOX)
CUPCAKES = BOXES * BOX_PRICE
FRIDAY = DINNER + CUPCAKES
MUS = FAMILY * MUSEUM
GLF = FAMILY * GOLF
SATURDAY = MUS + GLF
PHOTOS = PAGES * PER_PAGE
PACKS = math.ceil(PHOTOS / PACK)
PRINTS = PACKS * PACK_PRICE
TOTAL = FRIDAY + SATURDAY + PRINTS
LEFT = BUDGET - TOTAL
assert (DINNER, BOXES, CUPCAKES, FRIDAY, MUS, GLF, SATURDAY, PHOTOS, PACKS, PRINTS, TOTAL, LEFT) == \
       (322, 2, 56, 378, 108, 78, 186, 384, 8, 96, 660, 240)
COOKIE_BAGS, COOKIES = 14, 15                # Grandma's text (Lesson 32)
PHOTO_BOXES, PER_BOX = 12, 48                # Grandpa's boxes of photos (Lesson 32)
DIAZ_GUESTS, DIAZ_BOXES = 36, 3              # Mrs. Diaz's review (Lesson 33)
assert DIAZ_BOXES * BOX == DIAZ_GUESTS

# ---- the five sources, word for word as they appear in Lessons 31-35 ----
MENU_S = ["We cook for parties of 10 to 40 guests and bring the food to your home.",
          f"Family Dinner plate: roasted chicken, rice, green beans and a roll, ${PLATE} a plate.",
          f"Pasta plate: baked pasta, salad and garlic bread, ${PASTA} a plate.",
          f"Grill plate: steak, potatoes and corn, ${GRILL} a plate.",
          "Because every guest gets the same plate, you pay for one plate for each guest.",
          "When you order one week early, we bring the forks and napkins for free.",
          f"Cupcakes come {BOX} to a box and cost ${BOX_PRICE} a box."]
REVIEW_S = ["Rosa's Kitchen cooked for my son's graduation party last month.",
            f"We had {DIAZ_GUESTS} guests, and every guest got the Family Dinner plate at ${PLATE}.",
            "Because we ordered early, the forks and napkins came free.",
            "When the food arrived, it was still hot.",
            f"The cupcakes were the happiest surprise: we bought {DIAZ_BOXES} boxes of {BOX}, and not one cupcake was left.",
            "I would order from Rosa's Kitchen again."]
AD_S = ["Planning a family day? Come explore three floors of hands-on science!",
        f"Tickets are ${MUSEUM} for each visitor.",
        "Children and adults pay the same price.",
        "The space show is part of your ticket, so you do not pay extra for it.",
        "Although the museum is big, most families see it all in about three hours.",
        "If you come on Saturday, you can build and launch a paper rocket."]
FLYER_S = [f"Play all 18 holes for ${GOLF} a player.",
           "Each player gets a club, a ball and a scorecard.",
           "If it rains, your game moves to another day at no extra cost.",
           "Although the course looks short, most groups need about an hour to finish.",
           "Big groups are welcome: we have room for 25 players at a time."]
GRAN_S = ["Hi Bailey! Grandpa and I will pull into your driveway on Friday evening.",
          "Because I love to bake, I made a bag of pecan cookies for every guest at the welcome dinner.",
          f"There are {COOKIE_BAGS} bags, and each bag holds {COOKIES} cookies.",
          f"Grandpa is bringing {PHOTO_BOXES} boxes of old family photos, with {PER_BOX} photos in each box.",
          "When we get there, you can pick your favorites to print for the album.",
          "We enjoyed planning this trip, and we will head home on Sunday after brunch."]
MUSREV_S = ["I took 32 fifth graders to the museum last week.",
            f"Each ticket was ${MUSEUM}, so I estimated the cost before we went.",
            "Although my estimate was $600, the real total was a little less.",
            "The kids liked the rocket room best.",
            "If you go, save an hour for the space show."]
def num(S): return " ".join(f"({i}) {s}" for i, s in enumerate(S, 1))
def src(title, S, sub=None): return f"<b>{title}</b>" + (f" {sub}" if sub else "") + "<br>" + num(S)
MENU = src("Source: Rosa's Kitchen Party Menu", MENU_S)
REVIEW = src("Source: A customer review of Rosa's Kitchen", REVIEW_S, "★★★★★ from Mrs. Diaz, a neighbor")
AD = src("Source: Science Museum ad, Saturday Family Day", AD_S)
FLYER = src("Source: Mini-Golf Family Fun Flyer", FLYER_S)
GRAN = src("Source: A text from Grandma", GRAN_S)
MUSREV = src("A review of the science museum", MUSREV_S, "(Mom found it online)")
def both(a, b): return a + "<br><br>" + b
def S(label, L, i): return f"{label} ({i}) {L[i - 1]}"

def c(n): return f"{n:,}"
def N(n, *extra):
    s = f"{n:,}"; out = [s]
    if "," in s: out.append(str(n))
    return out + [str(e) for e in extra]
def D(n, *extra): return N(n, f"{n} dollars", *extra)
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
def SN(q, k, why, no, hint=None):
    """type the number of a sentence"""
    return F(q, [str(k), f"sentence {k}"], why, no, hint, ph="Type a number")
def P(text): return {"kind": "passage", "text": text}
def BT(text, sub=None):
    d = {"kind": "bigtext", "text": text}
    if sub: d["sub"] = sub
    return d
def LD(text): return {"kind": "longdiv", "text": text}
def EM(text): return {"kind": "emoji", "text": text}
def blank(a, b):
    Dv = str(a); off = len(str(b)) + 3
    return "\n" + " " * (off - 1) + "_" * (len(Dv) + 1) + "\n" + f"{b} ) {Dv}"
def mrows(a, b):
    """the two rows of the standard algorithm, as an explanation"""
    o, t = b % 10, b // 10 * 10
    return f"{a} × {o} = {c(a * o)}. {a} × {t} = {c(a * t)}. {c(a * o)} + {c(a * t)} = <b>{c(a * b)}</b>."
def setup(a, b): return LD(f"   {a}\n × {b}\n -----")
def passage_items(items, text):
    for it in items: it["visual"] = P(text)
    return items
def zoom(items):
    for it in items:
        if it.get("type") == "fill": it["placeholder"] = ZP
    return items

# ---- spelling: Latin roots vis, aud, scrib/script, dict ----
SPELL = {
 "visitor": ("visit + or", "<i>vis</i> means see, and <i>-or</i> means a person who", "vis", "a person who comes to see a place or a person"),
 "vision": ("vis + ion", "<i>vis</i> means see", "vis", "the power to see"),
 "audience": ("aud + ience", "<i>aud</i> means hear", "aud", "the people who listen to or watch something"),
 "audible": ("aud + ible", "<i>aud</i> means hear, and <i>-ible</i> means can be", "aud", "loud enough to be heard"),
 "describe": ("de + scribe", "<i>scribe</i> means write", "de", "to tell what something is like"),
 "inscription": ("in + script + ion", "<i>script</i> means write", "ins", "words written in or on something, like the first page of a book"),
 "dictate": ("dict + ate", "<i>dict</i> means say", "dic", "to say words out loud for someone to write down"),
 "predict": ("pre + dict", "<i>pre</i> means before, and <i>dict</i> means say", "pre", "to say what will happen before it happens"),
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
    for i, s in enumerate(L["teach"]["slides"]): assert s.get("notes"), i
    json.dump(L, open(OUT + f"bailey_L{L['n']}.json", "w"), ensure_ascii=False, indent=1)
    print("saved", L["n"], "teach", len(L["teach"]["slides"]), "after", len(L["slides"]), "practice", len(L["practice"]["questions"]))
