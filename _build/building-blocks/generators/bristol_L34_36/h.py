# Helpers for Bristol Lessons 34-36 (Project week 2: Fact Families). Every math answer is computed here.
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RF = "https://readingfoundations.kingcretot.com/"
BOX = '<span style="display:block;border:2px solid #9aa3b2;border-radius:10px;padding:8px 12px;margin:6px 0 2px;font-size:17px;line-height:1.5">'

# fixed project facts (from the Feb-Mar brief; never change)
RIVER, CAM, WALKS, BAG, WEEK, DOGS = 2, 3, 2, 24, 7, 2
PRICE = {"food": 18, "treats": 6, "leash": 9, "brush": 7, "shampoo": 5, "toy": 4, "bowl": 8}

SPELL = {  # word: (team, pattern, emoji)
 "feed": ("ee", "f _ _ d", "🥣"), "sleep": ("ee", "sl _ _ p", "😴"),
 "treat": ("ea", "tr _ _ t", "🦴"), "clean": ("ea", "cl _ _ n", "✨"),
 "leash": ("ea", "l _ _ sh", "🦮"), "meal": ("ea", "m _ _ l", "🍽️"),
}
WORDS = ["feed", "treat", "sleep", "clean", "leash", "meal"]

def fill(q, answers, why, no, hint=None, ph="Type a number", visual=None):
    assert "____" in q or "?" in q, q
    d = {"type": "fill", "q": q, "answers": [str(a) for a in answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d

def mc(q, right, wrongs, pos, why, visual=None):
    """wrongs = [(text, why it is wrong), ...]; right goes at index pos."""
    ch = [w[0] for w in wrongs]; no = [w[1] for w in wrongs]
    ch.insert(pos, right); no.insert(pos, None)
    assert len(set(ch)) == len(ch), ch
    d = {"q": q, "choices": ch, "a": pos, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d

def sp(word, sentence, ph="Type the word", letters=True):
    team, pat, emo = SPELL[word]
    assert "____" in sentence
    q = f"{emo} {sentence}" + (f" <i>({pat})</i>" if letters else "")
    other = "a" if team == "ea" else "e"
    return fill(q, [word], f"<b>{word}</b>: the <b>{team}</b> team says long e.",
                "Both teams say long e. Does this word use <b>ee</b> or <b>ea</b>?",
                f"The missing letters are e and {other}." if letters else f"It starts with <b>{re.split('e', word)[0]}</b>. The long e team is <b>{team}</b>.", ph)

def count_by(a, c):
    return ", ".join(str(x) for x in range(a, c + 1, a))

def tm(c, a, ph="Type a number", story=None):
    """think multiplication: c ÷ a"""
    assert c % a == 0; b = c // a
    q = (story + "<br>" if story else "") + f"<b>{c} ÷ {a}</b> = ____<br>Think: {a} × ? = {c}"
    return fill(q, [b], f"{a} × {b} = {c}, so {c} ÷ {a} = <b>{b}</b>.",
                f"Think multiplication: {a} times what number is {c}?", f"Count by {a}s: {count_by(a, c)}.", ph)

def miss(a, b, form, ph="Type a number"):
    """missing number in a fact; form in 'x1','x2','d0','d1'"""
    c = a * b
    if form == "x1": q, ans, why = f"____ × {b} = {c}", a, f"{a} × {b} = {c}. The missing number is <b>{a}</b>."
    elif form == "x2": q, ans, why = f"{a} × ____ = {c}", b, f"{a} × {b} = {c}. The missing number is <b>{b}</b>."
    elif form == "d0": q, ans, why = f"____ ÷ {a} = {b}", c, f"{a} × {b} = {c}, so <b>{c}</b> ÷ {a} = {b}."
    else: q, ans, why = f"{c} ÷ ____ = {b}", a, f"{a} × {b} = {c}, so {c} ÷ <b>{a}</b> = {b}."
    no = "Think of the fact family. Which three numbers go together?" if form[0] == "x" else "The first number in a ÷ fact is the biggest one in the family. Multiply to find it." if form == "d0" else "Think of the fact family. Which three numbers go together?"
    hint = {"x1": f"Count by {b}s until you get to {c}. How many jumps?", "x2": f"Count by {a}s until you get to {c}. How many jumps?",
            "d0": f"Multiply the two numbers you see: {a} × {b}.", "d1": f"Think: what times {b} is {c}?"}[form]
    return fill("Find the missing number.<br>" + q, [ans], why, no, hint, ph)

def infam(a, b, pos, kind=0, lead=None):
    c = a * b
    q = lead or f"Which fact is in the <b>same family</b> as <b>{a} × {b} = {c}</b>?"
    right = f"{c} ÷ {a} = {b}"
    W = [[(f"{a} + {b} = {a+b}", "That one adds. This family uses × and ÷ with the same three numbers."),
          (f"{c} − {b} = {c-b}", "That one takes away. Look for ÷ with the same three numbers.")],
         [(f"{b} ÷ {a} = {c}", "The biggest number comes first when you divide."),
          (f"{a} + {b} = {a+b}", "That one adds. This family uses × and ÷ with the same three numbers.")],
         [(f"{c} ÷ {a} = {b+1}", f"Check it: {a} × {b+1} = {a*(b+1)}, not {c}."),
          (f"{c} − {a} = {c-a}", "That one takes away. Look for ÷ with the same three numbers.")]][kind]
    return mc(q, right, W, pos, f"The family is {a}, {b}, {c}. <b>{c} ÷ {a} = {b}</b> uses the same three numbers.")

TQ = ["Which three numbers make a <b>fact family</b> for × and ÷?", "Which three numbers <b>belong together</b> in a × and ÷ fact family?",
      "Pick the three numbers that make a <b>fact family</b> with × and ÷.", "One set of numbers is a × and ÷ <b>fact family</b>. Which one?"]
DQ = ["Which sentence has <b>two describing words</b>?", "Find the sentence with <b>two describing words</b>.",
      "Two describing words make a sentence come alive. Which sentence has <b>two</b>?", "Look for <b>two describing words</b> with a comma between them. Which sentence has them?"]
def three(a, b, pos, kind=0, v=0):
    c = a * b
    near = a * (b + 1) if kind == 0 else a * (b - 1)
    W = [(f"{a}, {b}, {a+b}", f"Those add: {a} + {b} = {a+b}. A fact family here must multiply."),
         (f"{a}, {b}, {near}", f"Check it: {a} × {b} = {c}, not {near}.")]
    if kind: W.reverse()
    return mc(TQ[v], f"{a}, {b}, {c}", W, pos,
              f"{a} × {b} = {c}. So <b>{a}, {b}, {c}</b> go together.")

def tri(a, b):
    return {"kind": "triangle", "a": a, "b": b, "c": a * b}

def four(a, b):
    c = a * b
    return [f"{a} × {b} = {c}", f"{b} × {a} = {c}", f"{c} ÷ {a} = {b}", f"{c} ÷ {b} = {a}"]

def passage(t):
    return {"kind": "passage", "text": t}

def key(pairs):
    return [{"item": str(i), "answer": a} for i, a in pairs]

def save(L):
    n = L["n"]
    L["ra_noq"] = True
    p = os.path.join(ROOT, "data", f"bristol_L{n:02d}.json")
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    print("wrote", p, os.path.getsize(p))

def famq(a, b, ph="Type a number"):
    c = a * b
    return fill(f"The fact family is <b>{a}, {b}, {c}</b>.<br>{c} ÷ {a} = ____", [b],
                f"{a} × {b} = {c}, so {c} ÷ {a} = <b>{b}</b>.", "Look at the three numbers in the family. Which one is left?",
                f"Think: {a} × ? = {c}.", ph)

def desc2(right, one, none, pos, v=0):
    return mc(DQ[v], right,
              [(none, "That one has no describing words. Look for two."), (one, "That one has just one describing word. Look for two.")],
              pos, f"<b>{right}</b> It has two describing words with a comma between them.")

def wrongfact(a, b, pos, lead):
    """pick the wrong fact among three (the wrong one divides small by big)"""
    c = a * b
    return mc(lead, f"{b} ÷ {a} = {c}", [(f"{c} ÷ {b} = {a}", f"That one is right. {b} × {a} = {c}."), (f"{b} × {a} = {c}", "That one is right. It is a times fact in the family.")], pos,
              f"<b>{b} ÷ {a} = {c}</b> is wrong. The biggest number comes first when you divide: {c} ÷ {a} = {b}.")

def shows(name, a, b, pos):
    """name says c ÷ a = b+1 (wrong); which times fact shows the right answer?"""
    c = a * b; bad = b + 1 if b < 9 else b - 1
    return mc(f"{name} says <b>{c} ÷ {a} = {bad}</b>. That is not right. Which times fact shows the right answer?", f"{a} × {b} = {c}",
              [(f"{a} × {bad} = {c}", f"Check it: {a} × {bad} is {a*bad}, not {c}."), (f"{a} + {b} = {a+b}", "That one adds. Use a times fact to check a divide fact.")], pos,
              f"<b>{a} × {b} = {c}</b>, so {c} ÷ {a} = {b}.")

def gives(a, b, pos):
    c = a * b; bad = a + 1 if a * (a + 1) != c and (a + 1) != b else a - 1
    return mc(f"Bristol knows <b>{a} × {b} = {c}</b>. Which divide fact does that give her?", f"{c} ÷ {b} = {a}",
              [(f"{b} ÷ {c} = {a}", "The biggest number comes first when you divide."), (f"{c} ÷ {a} = {bad}", f"Check it: {a} × {bad} = {a*bad}, not {c}.")], pos,
              f"Same family: {a}, {b}, {c}. So <b>{c} ÷ {b} = {a}</b>.")

def rightway(a1, a2, start, thing, pos, v=0):
    """start='Jade has a', thing='kitten' -> which is written the right way"""
    Q = ["Which one is written the <b>right</b> way?", "Two describing words. Which sentence is <b>right</b>?", "Check the comma. Which sentence is <b>right</b>?", "Which sentence puts the two describing words in the <b>right</b> spot?", "Look at the comma and the describing words. Which sentence is <b>right</b>?"][v]
    right = f"{start} {a1}, {a2} {thing}."
    return mc(Q, right, [(f"{start} {a1} {a2}, {thing}.", "The comma goes between the two describing words."), (f"{start} {thing} {a1}, {a2}.", "The describing words go before the thing they tell about.")], pos,
              f"<b>{right}</b> The two describing words come before <b>{thing}</b>, with a comma between them.")

def dozen(q, k, ph="Type a number"):
    return fill(q, [12 * k], f"One dozen is 12. {k} × 12 = <b>{12*k}</b>.", "One dozen is 12. How many 12s do you need?", f"{k} tens is {10*k}. {k} twos is {2*k}. Add them.", ph)

def x12(k, ph="Type a number"):
    return fill(f"<b>{k} × 12</b> = ____", [12 * k], f"{k} tens is {10*k}. {k} twos is {2*k}. {10*k} + {2*k} = <b>{12*k}</b>.", "Do the tens, then the twos, then add.", f"{k} × 10 = {10*k} and {k} × 2 = {2*k}.", ph)

def x11(k, ph="Type a number"):
    assert 2 <= k <= 9
    return fill(f"<b>11 × {k}</b> = ____", [11 * k], f"11 × {k} = <b>{11*k}</b>. The {k} shows up two times.", "Look at the pattern: 22, 33, 44. What does this one look like?", f"{k} tens and {k} ones.", ph)

def famq2(a, b, ph="Type a number"):
    c = a * b
    return fill(f"Three numbers go together: <b>{a}, {b}, {c}</b>.<br>{c} ÷ {b} = ____", [a],
                f"{b} × {a} = {c}, so {c} ÷ {b} = <b>{a}</b>.", "Look at the three numbers. Which one is left?", f"Think: {b} × ? = {c}.", ph)

def spc(word, clue):
    """spelling with a clue and no letters shown"""
    return sp(word, clue, letters=False)

def howmanydozen(q, k):
    words = ["zero", "one", "two", "three", "four"]
    return fill(q, [k, words[k]], f"One dozen is 12. {k} × 12 = {12*k}, so that is <b>{k}</b> dozen.", "One dozen is 12. How many 12s make that number?", "Count by 12s: " + count_by(12, 12 * k) + ".")
