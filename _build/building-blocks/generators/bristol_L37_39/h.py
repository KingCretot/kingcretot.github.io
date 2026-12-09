# Shared helpers for Bristol Lessons 37-39 (Pet Care Guide week 3: Two-Step Supply Problems).
# Every number in a generated problem is computed here from the fixed project prices.
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = '/home/claude/bb-src/_build/building-blocks/data/'
PR = {"toy": 4, "shampoo": 5, "treats": 6, "brush": 7, "bowl": 8, "leash": 9, "food": 18}
NM = {"toy": ("toy", "toys"), "shampoo": ("bottle of shampoo", "bottles of shampoo"), "treats": ("bag of treats", "bags of treats"),
      "brush": ("brush", "brushes"), "bowl": ("bowl", "bowls"), "leash": ("leash", "leashes"), "food": ("bag of food", "bags of food")}
SHE = {"Bristol": "she", "Mom": "she", "Dad": "he", "Grandma": "she", "Grandpa": "he", "Jade": "she", "Mia": "she", "June": "she", "Kate": "she", "Jonathan": "he"}
HER = {"she": "her", "he": "his"}
SIGN = "<b>🐾 Paws and Tails</b><br>toy $4 · shampoo $5 · bag of treats $6 · brush $7<br>bowl $8 · leash $9 · bag of food $18"
def sg(a): return NM[a][0]
def pl(a): return NM[a][1]
def price(a): return "A " + sg(a) + " is <b>$" + str(PR[a]) + "</b>."
def cap(s): return s[0].upper() + s[1:]

def F(q, answers, why, no, hint=None, ph="Type a number", visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in (answers if isinstance(answers, list) else [answers])], "why": why, "no": no}
    if hint: d["hint"] = hint
    d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d
def M(q, choices, a, why, no, visual=None):
    """choices[0] is the correct one; it is moved to index a. no = feedback for the wrong ones, in order."""
    assert len(no) == len(choices) - 1, q
    ch = list(choices[1:]); nn = list(no)
    ch.insert(a, choices[0]); nn.insert(a, None)
    assert len(set(ch)) == len(ch), ("duplicate choices", q, ch)
    d = {"q": q, "choices": ch, "a": a, "why": why, "no": nn}
    if visual: d["visual"] = visual
    return d
def PV(t): return {"kind": "passage", "text": t}
def BT(t, sub=None):
    d = {"kind": "bigtext", "text": t}
    if sub: d["sub"] = sub
    return d
def box(t): return '<span style="display:block;border:2px solid #9aa3b2;border-radius:10px;padding:8px 12px;margin:6px 0 2px;font-size:17px;line-height:1.5">' + t + '</span>'

# ---------- registry: no problem (same kind, same numbers) is used twice in Lessons 37-39 ----------
USED = {}
def reg(key, n):
    key = repr(key)
    for f in os.listdir(HERE):
        if f.startswith("used_") and f != "used_%d.json" % n:
            other = json.load(open(os.path.join(HERE, f)))
            assert key not in other, ("already used in " + f, key)
    assert key not in USED, ("used twice in this lesson", key)
    USED[key] = 1
LESSON = [0]
class Prob(dict):
    __getattr__ = dict.get

def _mk(key, **kw):
    reg(key, LESSON[0]); p = Prob(kw); p["key"] = key
    seen = set(); ws = []
    for w in p["wrongs"]:                      # wrong answers must be different from the right answer and from each other
        if w[0] != p["ans"] and w[0] not in seen: seen.add(w[0]); ws.append(w)
    assert len(ws) >= 2, key
    p["wrongs"] = ws; return p

def mul_add(who, n, a, b):
    s = SHE[who]; x = n * PR[a]; y = x + PR[b]; one = PR[a] + PR[b]
    assert n >= 2 and a != b and a != "food" and len({x, y, one}) == 3
    return _mk(("mul_add", n, a, b), who=who, unit="$", x=x, ans=y, op1="Multiply", op2="Add",
        q=f"{who} buys <b>{n} {pl(a)}</b> and <b>1 {sg(b)}</b> at Paws and Tails. {price(a)} {price(b)} How much does {s} pay?",
        s1=f"{n} × {PR[a]} = {x}", s2=f"{x} + {PR[b]} = {y}",
        first=f"what the {n} {pl(a)} cost", ask1=f"What do the {n} {pl(a)} cost?",
        notfirst=[(f"what 1 {sg(b)} costs", f"The story tells you that: ${PR[b]}. What do you still need to find?"),
                  ("what all the things cost", "That is the last step. What number do you need first?")],
        nudge=f"First find what the {n} {pl(a)} cost. Then add the {sg(b)}.",
        wrongs=[(x, f"${x} is just the {pl(a)}. Add the {sg(b)} too.", f"stopped after Step 1 and did not add the {sg(b)}"),
                (one, f"${one} is 1 {sg(a)} and 1 {sg(b)}. {cap(s)} buys {n} {pl(a)}.", f"forgot that there are {n} {pl(a)}")])

def add_sub(who, pay, a, b):
    s = SHE[who]; t = PR[a] + PR[b]; left = pay - t
    assert left > 0 and a != b and t != left
    return _mk(("add_sub", pay, tuple(sorted((a, b)))), who=who, unit="$", x=t, ans=left, op1="Add", op2="Subtract",
        q=f"{who} has <b>${pay}</b>. {cap(s)} buys <b>1 {sg(a)}</b> and <b>1 {sg(b)}</b>. {price(a)} {price(b)} How much money does {s} have left?",
        s1=f"{PR[a]} + {PR[b]} = {t}", s2=f"{pay} − {t} = {left}",
        first="what the two things cost together", ask1="What do the two things cost together?",
        notfirst=[(f"how much money {s} has at the start", f"The story tells you that: ${pay}. What do you still need to find?"),
                  ("how much money is left", "That is the last step. What number do you need first?")],
        nudge=f"First find what the two things cost together. Then take that away from ${pay}.",
        wrongs=[(t, f"${t} is what the two things cost. The question asks what is <b>left</b>.", f"stopped after Step 1 and did not subtract from ${pay}"),
                (pay + t, f"Money left must be less than ${pay}. Subtract in Step 2.", "added in Step 2, but Step 2 is subtract"),
                (pay - PR[a], f"That takes away just the {sg(a)}. Take away the {sg(b)} too.", f"took away just the {sg(a)}")])

def mul_sub(who, pay, n, a):
    s = SHE[who]; x = n * PR[a]; left = pay - x
    assert n >= 2 and left > 0 and a != "food" and x != left
    return _mk(("mul_sub", pay, n, a), who=who, unit="$", x=x, ans=left, op1="Multiply", op2="Subtract",
        q=f"{who} has <b>${pay}</b>. {cap(s)} buys <b>{n} {pl(a)}</b>. {price(a)} How much money does {s} have left?",
        s1=f"{n} × {PR[a]} = {x}", s2=f"{pay} − {x} = {left}",
        first=f"what the {n} {pl(a)} cost", ask1=f"What do the {n} {pl(a)} cost?",
        notfirst=[(f"how much money {s} has at the start", f"The story tells you that: ${pay}. What do you still need to find?"),
                  ("how much money is left", "That is the last step. What number do you need first?")],
        nudge=f"First find what the {n} {pl(a)} cost. Then take that away from ${pay}.",
        wrongs=[(x, f"${x} is what the {pl(a)} cost. The question asks what is <b>left</b>.", f"stopped after Step 1 and did not subtract from ${pay}"),
                (pay - PR[a], f"That takes away just 1 {sg(a)}. {cap(s)} buys {n}.", f"took away just 1 {sg(a)}, not {n}"),
                (pay + x, f"Money left must be less than ${pay}. Subtract in Step 2.", "added in Step 2, but Step 2 is subtract")])

def each_dog(who, a, b):
    s = SHE[who]; t = PR[a] + PR[b]; y = 2 * t; w2 = 2 * PR[a] + PR[b]
    assert t <= 12 and a != b and len({t, y, w2}) == 3
    return _mk(("each_dog", tuple(sorted((a, b)))), who=who, unit="$", x=t, ans=y, op1="Add", op2="Multiply",
        q=f"{who} buys <b>1 {sg(a)}</b> and <b>1 {sg(b)}</b> for River. {cap(s)} buys the same two things for Cam. {price(a)} {price(b)} How much does {s} pay for both dogs?",
        s1=f"{PR[a]} + {PR[b]} = {t}", s2=f"2 × {t} = {y}",
        first="what the two things for one dog cost", ask1="What do the two things for one dog cost?",
        notfirst=[("how many dogs there are", "You know that: 2 dogs. What do you still need to find?"),
                  ("what all the things cost", "That is the last step. What number do you need first?")],
        nudge="First find what the two things for one dog cost. Then make it 2 dogs.",
        wrongs=[(t, f"${t} is for one dog. There are 2 dogs.", "found the cost for just one dog"),
                (w2, f"That is 2 {pl(a)} but just 1 {sg(b)}. Cam gets a {sg(b)} too.", f"got 2 {pl(a)} but just 1 {sg(b)}")])

def scoops(d):
    assert 2 <= d <= 10
    return _mk(("scoops", d), who="Bristol", unit="", x=5, ans=5 * d, op1="Add", op2="Multiply",
        q=f"River eats <b>2</b> scoops of food a day. Cam eats <b>3</b> scoops a day. How many scoops do the two dogs eat in <b>{d} days</b>?",
        s1="2 + 3 = 5", s2=f"{d} × 5 = {5 * d}",
        first="how many scoops the two dogs eat in one day", ask1="How many scoops do the two dogs eat in one day?",
        notfirst=[("how many days there are", f"The story tells you that: {d} days. What do you still need to find?"),
                  (f"how many scoops they eat in {d} days", "That is the last step. What number do you need first?")],
        nudge="First find the scoops for one day. Then find the scoops for all the days.",
        wrongs=[(5, f"5 is the scoops for one day. Now find {d} days.", "found the scoops for just one day"),
                (5 + d, "That adds all three numbers. Each day is 5 scoops. That is equal groups.", "added all three numbers"),
                (2 * d, f"{2 * d} is just River. Cam eats too.", "left out Cam")])

def share(k, whom):
    r = 24 - k; e = r // 2
    assert r % 2 == 0 and 0 < k < 24 and e != r
    return _mk(("share", k), who="Bristol", unit="", x=r, ans=e, op1="Subtract", op2="Divide",
        q=f"A bag has <b>24</b> treats. Bristol gives <b>{k}</b> treats to {whom}. River and Cam share the rest equally. How many treats does each dog get?",
        s1=f"24 − {k} = {r}", s2=f"{r} ÷ 2 = {e}",
        first="how many treats are left in the bag", ask1="How many treats are left in the bag?",
        notfirst=[("how many treats are in a full bag", "The story tells you that: 24. What do you still need to find?"),
                  ("how many treats each dog gets", "That is the last step. What number do you need first?")],
        nudge=f"First take away the {k} treats. Then share the rest with 2 dogs.",
        wrongs=[(r, f"{r} is how many are left. Now share them with 2 dogs.", "stopped after Step 1 and did not share the treats"),
                (12, f"12 is half of a full bag. Take away the {k} treats first.", f"did not take away the {k} treats first")])

def half_eat(dog, e):
    hs = "her" if dog == "River" else "his"; sh = "she" if dog == "River" else "he"
    assert 0 < e < 12
    return _mk(("half_eat", e), who="Bristol", unit="", x=12, ans=12 - e, op1="Divide", op2="Subtract",
        q=f"River and Cam share a bag of <b>24</b> treats equally. By the end of the week, {dog} has eaten <b>{e}</b> of {hs} treats. How many treats does {dog} have left?",
        s1="24 ÷ 2 = 12", s2=f"12 − {e} = {12 - e}",
        first="how many treats each dog gets", ask1="How many treats does each dog get at the start?",
        notfirst=[("how many treats are in the bag", "The story tells you that: 24. What do you still need to find?"),
                  (f"how many treats {dog} has left", "That is the last step. What number do you need first?")],
        nudge=f"First share the bag with 2 dogs. Then take away the {e} treats {dog} ate.",
        wrongs=[(12, f"12 is what {dog} gets at the start. Then take away the {e} {sh} ate.", f"stopped after Step 1 and did not take away the {e} treats"),
                (24 - e, f"Share the bag first. {dog} gets just half of it.", "did not share the bag first")])

def rest_buy(who, pay, a, b):
    s = SHE[who]; r = pay - PR[a]; k = r // PR[b]
    assert r % PR[b] == 0 and k >= 2 and a != b and len({r, k, PR[b]}) == 3
    return _mk(("rest_buy", pay, a, b), who=who, unit="", x=r, ans=k, op1="Subtract", op2="Divide",
        q=f"{who} has <b>${pay}</b>. {cap(s)} buys <b>1 {sg(a)}</b>. {price(a)} {cap(s)} spends all the rest on {pl(b)}. {price(b)} How many {pl(b)} does {s} get?",
        s1=f"{pay} − {PR[a]} = {r}", s2=f"{r} ÷ {PR[b]} = {k}",
        first=f"how much money is left after the {sg(a)}", ask1=f"How much money is left after the {sg(a)}?",
        notfirst=[(f"what 1 {sg(b)} costs", f"The story tells you that: ${PR[b]}. What do you still need to find?"),
                  (f"how many {pl(b)} {s} gets", "That is the last step. What number do you need first?")],
        nudge=f"First find the money left after the {sg(a)}. Then see how many {pl(b)} that buys.",
        wrongs=[(r, f"{r} is the dollars left. Now find how many {pl(b)} that buys.", "stopped after Step 1 and gave the money that is left"),
                (pay // PR[b] if pay % PR[b] == 0 and pay // PR[b] != k else r + PR[b], f"Take away the {sg(a)} first. Then see how many {pl(b)} the rest buys.", f"did not take away the {sg(a)} first")])

def walks(d, r):
    x = 2 * d
    assert 0 < r < x and len({x, x - r, d - r, x + r}) == 4
    return _mk(("walks", d, r), who="Bristol", unit="", x=x, ans=x - r, op1="Multiply", op2="Subtract",
        q=f"River and Cam go on <b>2</b> walks a day. In <b>{d} days</b>, it rained on <b>{r}</b> of the walks. How many walks had no rain?",
        s1=f"{d} × 2 = {x}", s2=f"{x} − {r} = {x - r}",
        first=f"how many walks there are in {d} days", ask1=f"How many walks are there in {d} days?",
        notfirst=[("how many walks had rain", f"The story tells you that: {r}. What do you still need to find?"),
                  ("how many walks had no rain", "That is the last step. What number do you need first?")],
        nudge=f"First find all the walks in {d} days. Then take away the walks with rain.",
        wrongs=[(x, f"{x} is all the walks. Take away the {r} walks with rain.", "stopped after Step 1 and did not take away the walks with rain"),
                (x + r, f"The walks with no rain must be fewer than {x}. Subtract.", "added in Step 2, but Step 2 is subtract")])

# ---------- question builders ----------
def u(p, v): return (p.unit or "") + str(v)
def why2(p): return f"Step 1: {p.s1}. Step 2: {p.s2}. The answer is <b>{u(p, p.ans)}</b>."
def ffinal(p, say=False, visual=None, pre=""):
    return F(pre + p.q, [p.ans], why2(p), "This one takes two steps. " + p.nudge, f"Step 1: {p.s1}. Now do Step 2.", "Say it" if say else "Type a number", visual)
def fstep1(p, say=False, visual=None):
    return F(p.q + f"<br><b>Do just Step 1.</b> {p.ask1} ____", [p.x], f"Step 1: {p.s1}. Write it down. You need it for Step 2.",
             "Do not do it all yet. Just find the first number you need.", "Step 1 is " + p.s1.split(" = ")[0] + ".", "Say it" if say else "Type a number", visual)
def fstep2(p, say=False, visual=None):
    return F(f"<b>Step 2.</b> You wrote down <b>{p.x}</b> from Step 1. Now finish: {p.s2.split(' = ')[0]} = ____", [p.ans], f"Step 2: {p.s2}. The answer is <b>{u(p, p.ans)}</b>.",
             "Use the number you wrote down in Step 1.", p.nudge, "Say it" if say else "Type a number", visual)
def mfinal(p, a, visual=None):
    w = p.wrongs[:2]
    return M(p.q, [u(p, p.ans)] + [u(p, x[0]) for x in w], a, why2(p), [x[1] for x in w], visual)
def mfirst(p, a, visual=None, bare=False):
    return M(("" if bare else p.q + "<br>") + "What do you find <b>first</b>?", [cap(p.first)] + [cap(x[0]) for x in p.notfirst], a,
             f"Step 1 is {p.first}: {p.s1}. You need that number for Step 2.", [x[1] for x in p.notfirst], visual)
OPS = ["Multiply", "Add", "Subtract", "Divide"]
def mop(p, a, visual=None, bare=False):
    others = [p.op2] + [o for o in OPS if o not in (p.op1, p.op2)][:1]
    no = [f"That is Step 2. First find {p.first}.", f"Read it again. First find {p.first}. Which operation does that?"]
    return M(("" if bare else p.q + "<br>") + "Which operation is <b>Step 1</b>?", [p.op1] + others, a, f"Step 1 is {p.first}: {p.s1}. So first you <b>{p.op1.lower()}</b>.", no, visual)
def mmist(p, wi, a, checker="Grandpa", visual=None, bare=False):
    hs = SHE[checker]; w = p.wrongs[wi]; o = p.wrongs[1 - wi] if wi < 2 else p.wrongs[0]
    return M(("" if bare else p.q + "<br>") + f"{checker} says the answer is <b>{u(p, w[0])}</b>. What went wrong?",
             [f"{cap(hs)} {w[2]}.", f"{cap(hs)} {o[2]}.", f"Nothing. {checker} is right."], a,
             f"{checker} {w[2]}. Do it right: {p.s1}, then {p.s2}. The answer is <b>{u(p, p.ans)}</b>.",
             [f"That mistake gives {u(p, o[0])}, not {u(p, w[0])}. Look at what {hs} did.", f"Do both steps: {p.s1}, then {p.s2}. Is that what {checker} got?"], visual)

# ---------- spelling (ar) and because ----------
AR = {"bark": ("🐶", "b _ _ k"), "yard": ("🌳", "y _ _ d"), "park": ("🛝", "p _ _ k"), "start": ("🏁", "st _ _ t"), "far": ("🛣️", "f _ _"), "hard": ("🪨", "h _ _ d")}
def spell(word, sentence, frame=True, say=False, hint=None):
    em, fr = AR[word]; assert "____" in sentence
    q = em + " " + sentence + (f" <i>({fr})</i>" if frame else "")
    return F(q, [word], f"<b>{word}</b>: the letters <b>ar</b> say the sound you hear in <b>car</b>.",
             "Say the word slowly. You hear <b>ar</b>, like in car. Which two letters make that sound?",
             hint or ("The missing letters are a and r." if frame else f"It starts with <b>{word[0] if word != 'start' else 'st'}</b>. Then put in <b>ar</b>."),
             "Word" if say else "Type the word")

def save(L):
    n = L["n"]
    p = OUT + "bristol_L%02d.json" % n
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    json.dump(USED, open(os.path.join(HERE, "used_%d.json" % n), "w"), indent=0)
    print("wrote", p, "| problems registered:", len(USED))

# ---------- class-slide helpers: one step at a time ----------
def lhs(s): return s.split(" = ")[0]
def S1(p, say=False):
    return F(f"<b>Step 1.</b> {p.ask1}<br>{lhs(p.s1)} = ____", [p.x], f"Step 1: <b>{p.s1}</b>. Write it down! You need it for Step 2.",
             "Look at the story again. " + p.nudge.split(". ")[0] + ".", f"Work out {lhs(p.s1)}.", "Say it" if say else "Type a number")
def S2(p, say=False):
    return F(f"<b>Step 2.</b> Use the number you wrote down.<br>{lhs(p.s2)} = ____", [p.ans], f"Step 2: <b>{p.s2}</b>. The answer is <b>{u(p, p.ans)}</b>.",
             "Use the number from Step 1. " + p.nudge.split(". ")[1], f"Work out {lhs(p.s2)}.", "Say it" if say else "Type a number")
def because(sentence, say=False):
    assert "____" in sentence
    return F(sentence + (" Say" if say else " Type") + " the word that tells <b>why</b>.", ["because", "because."], "<b>because</b> tells why. It joins what happened and why it happened.",
             "Which word tells why? It starts with b.", "b e c a u s e", "Word" if say else "Type the word")
PLAN = [{"text": "<b>Read it.</b> What does it ask?"}, {"text": "<b>Step 1.</b> Find the number you need first. <b>Write it down.</b>"},
        {"text": "<b>Step 2.</b> Use that number to get the answer."}, {"text": "<b>Check.</b> Does my answer make sense?"}]
