import json

BASE = "/home/claude/bb-src/_build/building-blocks/data/"
RF_URL = "https://readingfoundations.kingcretot.com/KCE_RF_U6L1_AIAY.html"
PROMO = "Promotion skill this lesson moves: Stories: setting, events, problem, characters."
BOX = ('<span style="display:block;border:2px solid #9aa3b2;border-radius:10px;padding:8px 12px;'
       'margin:6px 0 2px;font-size:17px;line-height:1.5">')


def F(q, answers, why, no, hint=None, ph="Type the word", visual=None):
    d = {"type": "fill", "q": q, "answers": answers if isinstance(answers, list) else [answers],
         "why": why, "no": no}
    if hint:
        d["hint"] = hint
    d["placeholder"] = ph
    if visual:
        d["visual"] = visual
    return d


def M(q, choices, why, visual=None):
    """choices = [(text, None if correct else 'why it is wrong'), ...]"""
    a = [i for i, c in enumerate(choices) if c[1] is None]
    assert len(a) == 1, q
    d = {"q": q, "choices": [c[0] for c in choices], "a": a[0], "why": why,
         "no": [c[1] for c in choices]}
    if visual:
        d["visual"] = visual
    return d


def IO(story, ans, why, say=False, hint=None):
    """Is the teller in the story or out of the story?"""
    verb = "Say" if say else "Type"
    q = f"<i>{story}</i><br>Is the teller <b>in</b> the story or <b>out</b> of the story? {verb} <b>in</b> or <b>out</b>. ____"
    answers = ["in", "in the story", "inside"] if ans == "in" else ["out", "out of the story", "outside"]
    return F(q, answers, why,
             "Look for the clue words. I, me, my, we: in. He, she, they: out.",
             hint or "Does the teller say I, me, my or we? Then the teller is in the story.",
             ph="in or out")


def P(text):
    return {"kind": "passage", "text": text}


def SP(emoji_q, word, why, no, hint, ph="Type the word"):
    return F(emoji_q, [word], why, no, hint, ph)


# Spelling items with letter frames (Lessons 25 and 26), reused with different sentences
SPELL = {
    "rain": ("<b>rain</b>: the <b>ai</b> team is in the middle. It says long a.", "The missing letters are a vowel team that says long a.", "In the middle of a word, long a is <b>ai</b>."),
    "wait": ("<b>wait</b>: the <b>ai</b> team is in the middle. It says long a.", "The missing letters are a vowel team that says long a.", "In the middle of a word, long a is <b>ai</b>."),
    "tail": ("<b>tail</b>: the <b>ai</b> team is in the middle. It says long a.", "The missing letters are a vowel team that says long a.", "In the middle of a word, long a is <b>ai</b>."),
    "play": ("<b>play</b>: the <b>ay</b> team is at the end. It says long a.", "The missing letters are a vowel team that says long a.", "At the end of a word, long a is <b>ay</b>."),
    "stay": ("<b>stay</b>: the <b>ay</b> team is at the end. It says long a.", "The missing letters are a vowel team that says long a.", "At the end of a word, long a is <b>ay</b>."),
    "today": ("<b>today</b>: to + day. The <b>ay</b> team is at the end.", "Say it in two parts: to, day.", "At the end of a word, long a is <b>ay</b>."),
}


def S(q, word, ph="Type the word"):
    why, no, hint = SPELL[word]
    return F(q, [word], why, no, hint, ph)


def save(L):
    p = f"{BASE}bristol_L{L['n']}.json"
    with open(p, "w") as f:
        json.dump(L, f, ensure_ascii=False, indent=1)
    print("wrote", p)
