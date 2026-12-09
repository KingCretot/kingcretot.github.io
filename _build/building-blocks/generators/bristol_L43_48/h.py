# Shared helpers for Bristol Lessons 43, 44 and 48 (Showcase, Field Guide show, January-to-March review).
# Every math answer is computed here; nothing is typed in by hand.
import sys, os, json, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = '/home/claude/bb-src/_build/building-blocks/data/'

# The two-step problem makers from Lessons 37-39 (read only: same wording, same prices, and its registry
# refuses any problem already used in Lessons 37-39). Nothing is written into that folder.
_spec = importlib.util.spec_from_file_location("h39", os.path.join(os.path.dirname(HERE), "bristol_L37_39", "h.py"))
h39 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(h39)
PR, SIGN = h39.PR, h39.SIGN
F, M, PV, BT, box = h39.F, h39.M, h39.PV, h39.BT, h39.box
mul_add, add_sub, mul_sub, each_dog, scoops, share, half_eat, rest_buy, walks = (
    h39.mul_add, h39.add_sub, h39.mul_sub, h39.each_dog, h39.scoops, h39.share, h39.half_eat, h39.rest_buy, h39.walks)
ffinal, mfinal, mfirst, mop, mmist, S1, S2, why2 = h39.ffinal, h39.mfinal, h39.mfirst, h39.mop, h39.mmist, h39.S1, h39.S2, h39.why2
PLAN = h39.PLAN

def start(n):
    """Call first in each lesson script: sets the lesson number and loads what my other lessons already used."""
    h39.LESSON[0] = n
    for f in os.listdir(HERE):
        if f.startswith("used_") and f != "used_%d.json" % n:
            for k in json.load(open(os.path.join(HERE, f))):
                h39.USED[k] = 1          # a repeat now fails with "used twice in this lesson"
    start.mine = set(h39.USED)

def save(L):
    n = L["n"]; p = OUT + "bristol_L%02d.json" % n
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    mine = {k: 1 for k in h39.USED if k not in start.mine}
    json.dump(mine, open(os.path.join(HERE, "used_%d.json" % n), "w"), indent=0)
    print("wrote", p, "| two-step problems registered:", len(mine))

# ---------- small computed math items ----------
def _num(say): return "Say it" if say else "Type a number"
def f_share(story, total, k, unit, say=False, hint=None):
    """Fair shares: total shared equally by k. story must hold both numbers."""
    assert total % k == 0 and str(total) in story and str(k) in story
    e = total // k
    return F(story + " ____", [e], f"Share equally means divide: {total} ÷ {k} = <b>{e}</b>. Check: {k} × {e} = {total}.",
             f"Share equally means divide. {total} shared by {k}.", hint or f"Think: {k} times what number is {total}?", _num(say))
def f_groups(story, total, each, what, say=False):
    """Make equal groups: how many groups of `each` in total."""
    assert total % each == 0 and str(total) in story and str(each) in story
    g = total // each
    return F(story + " ____", [g], f"Make groups of {each}: {total} ÷ {each} = <b>{g}</b> {what}. Check: {g} × {each} = {total}.",
             f"Count by {each}s until you get to {total}. How many counts?", f"Think: what number times {each} is {total}?", _num(say))
def f_think(a, b, say=False):
    """You know a × b = c. So c ÷ b = a."""
    c = a * b
    return F(f"You know <b>{a} × {b} = {c}</b>. So {c} ÷ {b} = ____", [a], f"It is the same fact family: {a} × {b} = {c}, so {c} ÷ {b} = <b>{a}</b>.",
             f"Use the fact you know. {b} times what number is {c}?", f"{a} × {b} = {c}.", _num(say))
def f_missing(a, b, say=False):
    """Family a, b, c: c ÷ a = ?"""
    c = a * b
    return F(f"The fact family is <b>{a}, {b}, {c}</b>. Finish the fact: {c} ÷ {a} = ____", [b], f"The family {a}, {b}, {c} gives {a} × {b} = {c}, so {c} ÷ {a} = <b>{b}</b>.",
             f"The answer is one of the three numbers in the family.", f"{a} times what number is {c}?", _num(say), {"kind": "triangle", "a": a, "b": b, "c": c})
def m_notfam(a, b, pos):
    """Which one is NOT a true fact of the family: the division that starts with a small number."""
    c = a * b
    return M(f"The fact family is <b>{a}, {b}, {c}</b>. Which one is <b>not</b> right?",
             [f"{b} ÷ {c} = {a}", f"{c} ÷ {b} = {a}", f"{b} × {a} = {c}"], pos,
             f"A division fact starts with the <b>biggest</b> number: {c} ÷ {b} = {a}. So {b} ÷ {c} = {a} is not right.",
             [f"That one is right: {a} × {b} = {c}, so {c} ÷ {b} = {a}. Look for the one that starts with the wrong number.",
              f"That one is right: {b} × {a} = {c}. Look at the division facts."], {"kind": "triangle", "a": a, "b": b, "c": c})
def f_round(n, to, say=False):
    lo = n // to * to; hi = lo + to; mid = lo + to // 2
    assert n not in (lo,) and n != mid
    r = hi if n >= mid else lo
    name = {10: "tens", 100: "hundreds"}[to]
    return F(f"Round <b>{n}</b> to the nearest <b>{to}</b>. ____", [r], f"{n} is between {lo} and {hi}. It is closer to <b>{r}</b>.",
             f"Which two {name} is {n} between? Which one is closer?", f"The two {name} are {lo} and {hi}. The middle is {mid}.", _num(say))
def cmp_sign(a, b): return ">" if a > b else "<" if a < b else "="
def fmt(n): return f"{n:,}"
def m_true(a, b, pos):
    """Which one is true? a ? b with > < =. a != b."""
    assert a != b and len(str(a)) == len(str(b))
    s = cmp_sign(a, b); ent = {">": "&gt;", "<": "&lt;"}
    other = "<" if s == ">" else ">"
    sa, sb = str(a), str(b); i = next(i for i in range(len(sa)) if sa[i] != sb[i])
    place = ["ones", "tens", "hundreds", "thousands"][len(sa) - 1 - i]
    word = "greater" if s == ">" else "less"
    return M("Which one is <b>true</b>?", [f"{fmt(a)} {ent[s]} {fmt(b)}", f"{fmt(a)} {ent[other]} {fmt(b)}", f"{fmt(a)} = {fmt(b)}"], pos,
             f"Start at the biggest place. The {place} are the first place that is different: {sa[i]} is {word} than {sb[i]}. So {fmt(a)} is {word} than {fmt(b)}.",
             [f"Look at the {place}: {sa[i]} and {sb[i]}. Which one is more?", f"The {place} are not the same, so they are not equal."])

# ---------- spelling ----------
PAT = {"bowl": ("🥣", "b _ _ l", "the <b>ow</b> team says long o", "o and w"),
       "treat": ("🦴", "tr _ _ t", "the <b>ea</b> team says long e", "e and a"),
       "leash": ("🐕", "l _ _ sh", "the <b>ea</b> team says long e", "e and a"),
       "yard": ("🌳", "y _ _ d", "the letters <b>ar</b> say the sound in <b>car</b>", "a and r"),
       "store": ("🏪", "st _ _ e", "the letters <b>or</b> say the sound in <b>for</b>, and there is an <b>e</b> at the end", "o and r"),
       "morning": ("🌅", "m _ _ ning", "the letters <b>or</b> say the sound in <b>for</b>", "o and r"),
       "grow": ("🌱", "gr _ _", "the <b>ow</b> team says long o", "o and w"),
       "tail": ("🐕", "t _ _ l", "the <b>ai</b> team says long a", "a and i"),
       "sleep": ("😴", "sl _ _ p", "the <b>ee</b> team says long e", "e and e"),
       "park": ("🛝", "p _ _ k", "the letters <b>ar</b> say the sound in <b>car</b>", "a and r"),
       "far": ("🛣️", "f _ _", "the letters <b>ar</b> say the sound in <b>car</b>", "a and r"),
       "short": ("📏", "sh _ _ t", "the letters <b>or</b> say the sound in <b>for</b>", "o and r"),
       "found": ("🔎", "f _ _ nd", "the letters <b>ou</b> say <i>ow</i>", "o and u"),
       "about": ("🔁", "ab _ _ t", "the letters <b>ou</b> say <i>ow</i>", "o and u"),
       "today": ("📅", "tod _ _", "the <b>ay</b> team says long a at the end", "a and y"),
       "road": ("🛣️", "r _ _ d", "the <b>oa</b> team says long o in the middle", "o and a"),
       "clean": ("✨", "cl _ _ n", "the <b>ea</b> team says long e", "e and a"),
       "start": ("🏁", "st _ _ t", "the letters <b>ar</b> say the sound in <b>car</b>", "a and r"),
       "more": ("➕", "m _ _ e", "the letters <b>or</b> say the sound in <b>for</b>, and there is an <b>e</b> at the end", "o and r"),
       "first": ("🥇", "f _ _ st", "the letters <b>ir</b> say <i>er</i>", "i and r"),
       "girl": ("👧", "g _ _ l", "the letters <b>ir</b> say <i>er</i>", "i and r"),
       "turn": ("↩️", "t _ _ n", "the letters <b>ur</b> say <i>er</i>", "u and r"),
       "rain": ("🌧️", "r _ _ n", "the <b>ai</b> team says long a in the middle", "a and i"),
       "feed": ("🥣", "f _ _ d", "the <b>ee</b> team says long e", "e and e"),
       "show": ("👀", "sh _ _", "the <b>ow</b> team says long o at the end", "o and w"),
       "play": ("🎲", "pl _ _", "the <b>ay</b> team says long a at the end", "a and y"),
       "bird": ("🐦", "b _ _ d", "the letters <b>ir</b> say <i>er</i>", "i and r"),
       "hard": ("🪨", "h _ _ d", "the letters <b>ar</b> say the sound in <b>car</b>", "a and r"),
       "for": ("🎁", "f _ _", "the letters <b>or</b> say the sound you hear in <b>or</b>", "o and r"),
       "fur": ("🐾", "f _ _", "the letters <b>ur</b> say <i>er</i>", "u and r"),
       }
def spell(word, sentence, frame=True, say=False):
    em, fr, rule, miss = PAT[word]; assert "____" in sentence and word not in sentence.lower().split()
    q = em + " " + sentence + (f" <i>({fr})</i>" if frame else "")
    return F(q, [word], f"<b>{word}</b>: {rule}.", "Say the word slowly. Listen to each sound. Which letters make the middle sound?" if frame else "Say the word slowly. Listen to each sound.",
             f"The missing letters are {miss}." if frame else f"It starts with <b>{word[0]}</b>. It has {len(word)} letters.", "Word" if say else "Type the word")
def heard(i, word):
    em, fr, rule, miss = PAT[word]
    return F(f"✏️ Word {i}. Listen to Jonathan. Then type the word. ____", [word], f"<b>{word}</b>: {rule}.", "Listen again. Say it slowly. Listen to each sound.", None, "Type the word")
