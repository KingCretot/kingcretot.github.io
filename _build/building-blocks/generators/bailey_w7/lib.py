import json
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
W = ["zero","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen"]
def PV(t): return {"kind": "passage", "text": t}
ORD = ["", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth", "thirteenth", "fourteenth"]
SUF = {1: "st", 2: "nd", 3: "rd"}
def N(n):
    o = f"{n}{SUF.get(n, 'th')}"
    return [str(n), W[n], f"sentence {n}", f"sentence {W[n]}", f"({n})", f"number {n}", f"number {W[n]}", f"#{n}", ORD[n], o, f"the {ORD[n]}", f"{ORD[n]} sentence", f"the {ORD[n]} sentence", f"{o} sentence"]
def SC(sentence, affix, word, parts):
    return F(f"{sentence} &nbsp;(a spelling word with <b>{affix}</b>)", [word], f"<b>{word}</b> = {parts}.", "Spell the base word first. Then add the word part.", hint=f"The parts are {parts}.", ph="Type the whole word")
def F(q, answers, why, no, hint=None, vis=None, ph=None):
    d = {"type": "fill", "q": q, "answers": answers if isinstance(answers, list) else [answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if vis: d["visual"] = vis
    return d
def M(q, choices, why, vis=None):
    """choices: list of (text, no) ; the correct one has no=None"""
    a = [i for i, c in enumerate(choices) if c[1] is None]
    assert len(a) == 1, q
    d = {"q": q, "choices": [c[0] for c in choices], "a": a[0], "why": why, "no": [c[1] for c in choices]}
    if vis: d["visual"] = vis
    return d
def SP(clue, word, tip):
    return F(clue, [word], f"<b>{word}</b>. {tip}", "Spell the base word first. Then add the word part. " + tip, ph="Type the whole word")
def save(L):
    p = OUT + f"bailey_L{L['n']:02d}.json"
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    print("wrote", p)
SKILL = 'This lesson moves the promotion skill "Nonfiction: main idea and details".'
RP_MAIN = "https://readingpower.kingcretot.com/KCE_RP_U6L1_MainIdea.html"
RP_KEY = "https://readingpower.kingcretot.com/KCE_RP_U7L1_KeyDetails.html"
