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
    return M(f"Look at <b>{fmt(a)}</b> and <b>{fmt(b)}</b>. Which one is <b>true</b>?", [f"{fmt(a)} {ent[s]} {fmt(b)}", f"{fmt(a)} {ent[other]} {fmt(b)}", f"{fmt(a)} = {fmt(b)}"], pos,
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

# ---------- main idea (first look in Lesson 44; taught in Lessons 45-47) ----------
class TX:
    def __init__(s, title, em, sents, main, small, off):
        s.title, s.em, s.sents, s.main, s.small, s.off = title, em, sents, main, small, off
    def vis(s): return PV(f"<b>{s.em} {s.title}</b><br>" + " ".join(s.sents))
def mi_main(t, pos, bare=False):
    """main = the main idea as a whole sentence; small = one detail from the text; off = a sentence the text does not say."""
    for x in (t.main, t.small, t.off): assert x[-1] in ".!" and x[0].isupper(), x
    return M(("" if bare else f"Read <b>{t.title}</b>. ") + "What is the <b>main idea</b>? What is it <b>mostly</b> about?", [t.main, t.small, t.off], pos,
             f"All the sentences tell more about it: <b>{t.main}</b> That is the main idea.",
             ["That is in the text, but it is one small detail. What is the whole text about?", "The text does not say that. What do all the sentences tell about?"], None if bare else t.vis())
def mi_kind(t, i, say=False, bare=False):
    """Is sentence i of the text the main idea (i == 0) or a detail?"""
    ans = "main idea" if i == 0 else "detail"
    verb = "Say" if say else "Type"
    why = ("It tells what the whole text is about. It is the <b>main idea</b>." if i == 0 else "It tells one small thing more about the main idea. It is a <b>detail</b>.")
    return F(("" if bare else f"Read <b>{t.title}</b>. ") + f"Look at this sentence: <b>{t.sents[i]}</b><br>Is it the <b>main idea</b> or a <b>detail</b>? {verb} <b>main idea</b> or <b>detail</b>. ____",
             [ans, "a " + ans, "the " + ans] + (["main"] if i == 0 else ["details"]), why,
             "The main idea is what the whole text is mostly about. A detail tells one small thing more.", "Ask: do all the other sentences tell about this one?", "main idea or detail", None if bare else t.vis())

# ---------- used by the January-to-March review (Lesson 48) ----------
PAT["her"] = ("👧", "h _ _", "the letters <b>er</b> say <i>er</i>", "e and r")
class HT:
    """How-to paragraph: topic sentence, three steps with First / Next / Last, closing sentence."""
    words = ["First", "Next", "Last"]
    def __init__(s, title, em, topic, steps, closing): s.title, s.em, s.topic, s.steps, s.closing = title, em, topic, steps, closing
    def sents(s): return [s.topic] + [f"{w}, {t[0].lower() + t[1:]}" for w, t in zip(s.words, s.steps)] + [s.closing]
    def para(s): return PV(f"<b>{s.em} {s.title}</b><br>" + " ".join(s.sents()))
def ht_word(p, order, ask):
    """Steps shown with no order words, in the mixed order given (step indexes). ask = index of the step she names the order word for."""
    lab = "ABC"; shown = "<br>".join(f"<b>{lab[i]}.</b> {p.steps[k]}" for i, k in enumerate(order))
    L = lab[order.index(ask)]; w = p.words[ask].lower()
    return F(f"These steps for <b>{p.title}</b> are mixed up.<br>{shown}<br>Which order word goes with step <b>{L}</b>? Type <b>first</b>, <b>next</b> or <b>last</b>. ____", [w, w + ","],
             "In order: " + " ".join(p.sents()[1:4]) + f" Step {L} gets <b>{w}</b>.",
             "Put the three steps in order in your head. What do you have to do before the others?", f"Step {lab[order.index(0)]} comes first.", "first, next or last")
def ht_part(p, which, pos):
    st = p.sents(); name = {0: "topic sentence", 4: "closing sentence"}[which]
    others = [st[2], st[4 - which]]
    return M(f"Read <b>{p.title}</b>. Which sentence is the <b>{name}</b>?", [st[which]] + others, pos,
             (f"The topic sentence comes first. It tells what the whole paragraph is about: <b>{st[0]}</b>" if which == 0 else f"The closing sentence comes last. It wraps up the paragraph: <b>{st[4]}</b>"),
             ["That is one of the steps. Look at the " + ("start" if which == 0 else "end") + " of the paragraph.",
              "That is the " + ("closing sentence. It comes at the end." if which == 0 else "topic sentence. It comes first.")], p.para())
def sent_piece(text, missing):
    assert missing in ("who", "what")
    why = ("It does not tell <b>who</b> did it. " if missing == "who" else "It names a who, but it does not tell <b>what</b> happens. ") + "A whole sentence needs a who and a what."
    return F(f"<b>{text}</b><br>This is not a whole sentence. Which part is missing: the <b>who</b> or the <b>what</b>? Type <b>who</b> or <b>what</b>. ____",
             [missing, "the " + missing] + (["what happens"] if missing == "what" else []), why, "A whole sentence has a who and a what happens. Which one can you not find?", "Ask: who did it? What happened? Which one has no answer?", "who or what")
def cr(n, to, bigger, pos):
    """One true statement about n: the right rounding. Wrong: rounding the other way; a wrong comparison."""
    lo = n // to * to; hi = lo + to; mid = lo + to // 2; assert n != mid and n != lo and bigger > n
    r, w = (hi, lo) if n > mid else (lo, hi)
    return M(f"Think about <b>{fmt(n)}</b>. Which one is <b>true</b>?", [f"To the nearest {to}, it rounds to {fmt(r)}.", f"To the nearest {to}, it rounds to {fmt(w)}.", f"{fmt(n)} &gt; {fmt(bigger)}"], pos,
             f"{fmt(n)} is between {fmt(lo)} and {fmt(hi)}. The middle is {fmt(mid)}, so it is closer to <b>{fmt(r)}</b>.",
             [f"The middle of {fmt(lo)} and {fmt(hi)} is {fmt(mid)}. Which side is {fmt(n)} on?", f"The sign &gt; means greater than. Is {fmt(n)} greater than {fmt(bigger)}? Start at the biggest place."])
def pov(text, ans):
    assert ans in ("in", "out")
    return F(f"<i>{text}</i><br>Who tells this? Type <b>in</b> if the teller is in the story. Type <b>out</b> if the teller is out of the story. ____", [ans, ans + " the story" if ans == "in" else "out of the story", ans + "side"],
             ("The clue words <b>I</b>, <b>me</b>, <b>my</b> or <b>we</b> are there. The teller is <b>in</b> the story." if ans == "in" else "The clue words are <b>he</b>, <b>she</b> or <b>they</b>. A narrator <b>out</b> of the story tells it."),
             "Look for the clue words. I, me, my, we mean in. He, she, they mean out.", "Is the word I, my or we in it?", "in or out")
class ST:
    def __init__(s, title, em, text, lesson, small, other): s.title, s.em, s.text, s.lesson, s.small, s.other = title, em, text, lesson, small, other
    def vis(s): return PV(f"<b>{s.em} {s.title}</b><br>{s.text}")
def theme(t, pos, bare=False):
    return M(("" if bare else f"Read <b>{t.title}</b>. ") + "What is the <b>lesson</b> of the story?", [t.lesson, t.small, t.other], pos,
             f"Ask: did, happened, learned. The lesson is for all of us: <b>{t.lesson}</b>",
             ["That is true in the story, but it is a small part. What did the character learn?", "That is the lesson of a different story. What happened in this one?"], None if bare else t.vis())
