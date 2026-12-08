import json
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
def fill(q, answers, why, no, hint=None, ph=None, visual=None):
    d = {"type": "fill", "q": q, "answers": answers, "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d
def mc(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices) and no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    d = {"q": q, "choices": choices, "a": a, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d
def passage(title, body):
    return {"kind": "passage", "text": f"<b>{title}</b><br>{body}"}
def V(zoom): return "Say" if zoom else "Type"
def PH(zoom, t): return ("Say it. Jonathan types." if zoom else t)
def wp(s, whole, why, zoom=False):
    ans = ["whole", "whole sentence", "a whole sentence"] if whole else ["piece", "a piece", "just a piece"]
    return fill(f"<b>{s}</b><br>Whole sentence or just a piece? {V(zoom)} <b>whole</b> or <b>piece</b>.", ans, why,
                "Ask two things: <b>Who?</b> and <b>What happens?</b> Do you get both answers?",
                hint="A whole sentence tells who <b>and</b> what happens. Long or short does not matter.", ph=PH(zoom, "whole or piece"))
def missing(s, part, why, zoom=False):
    ans = ["who", "the who"] if part == "who" else ["what", "what happens", "the what"]
    return fill(f"<b>{s}</b><br>This is just a piece. What is missing? {V(zoom)} <b>who</b> or <b>what</b>.", ans, why,
                "Read it again. Does it tell <b>who</b>? Does it tell <b>what</b> happens?",
                hint="Ask: Who did it? If you can't tell, the who is missing. Ask: What happens? If you can't tell, the what is missing.", ph=PH(zoom, "who or what"))
def whofind(s, who, why):
    return fill(f"<b>{s}</b><br>Who is this sentence about? Type the <b>who</b>.", [who], why,
                "Find what happens first. Then ask: who does it?", hint="The who is not always the first word.", ph="Type the who")
SP = {
 "they": ("th _ _", "<b>they</b>: t-h-e-y. The end is <b>ey</b>, not ay.", "It starts with <b>th</b>. The end is spelled <b>ey</b>."),
 "his": ("h _ _", "<b>his</b>: h-i-s. The end sounds like z, but we write <b>s</b>.", "Three letters. The last letter is <b>s</b>, not z."),
 "found": ("f _ _ _ d", "<b>found</b>: f-ou-n-d. The letters <b>ou</b> say ow.", "The ow sound in this word is spelled <b>ou</b>."),
 "school": ("sch _ _ l", "<b>school</b>: s-c-h, then the <b>oo</b> team, then l.", "It starts <b>s-c-h</b>. The middle is the <b>oo</b> team."),
 "clean": ("cl _ _ n", "<b>clean</b>: the <b>ea</b> team says long e.", "The long e sound in this word is spelled <b>ea</b>."),
 "look": ("l _ _ k", "<b>look</b>: the <b>oo</b> team, the book sound.", "The book sound is spelled with <b>two</b> o's."),
}
def spell(sent, word, zoom=False):
    fr, why, hint = SP[word.lower()]
    return fill(f"{sent} <i>({fr})</i>", [word.lower()], why, "Say the word slowly. Think about the tricky part.", hint=hint,
                ph=PH(zoom, "Type the word"))
EM = [". (period)", "? (question mark)", "! (exclamation mark)"]
def endq(s, k, why):
    no = ["A period ends a calm telling sentence. Read this one again. Does it ask, or show a big feeling?",
          "A question mark is for a sentence that asks. This one does not ask for an answer.",
          "An exclamation mark shows a big feeling. This one is calm."]
    if k == 0: no[1] = "It does not ask anything. It just tells."; no[2] = "It is calm. It just tells. No big feeling here."
    if k == 1: no[0] = "It asks something. An asking sentence needs a question mark."; no[2] = "It asks something. It wants an answer."
    if k == 2: no[0] = "Words like wow, yay and oh no show a big feeling. A period is too calm."; no[1] = "It does not ask anything. It shows a big feeling."
    no[k] = None
    return mc(f"Which end mark fits?<br><b>{s} ___</b>", EM, k, why, no)
def kind(s, asking, why, zoom=False):
    ans = ["asking", "ask", "asking sentence", "an asking sentence"] if asking else ["telling", "tell", "telling sentence", "a telling sentence"]
    return fill(f"<b>{s}</b><br>Is it a <b>telling</b> sentence or an <b>asking</b> sentence? {V(zoom)} one word.", ans, why,
                "Does it want an answer? Then it is asking. If it just gives news, it is telling.", ph=PH(zoom, "telling or asking"))
def capq(s, word, why, zoom=False):
    return fill(f"Which word needs a capital letter? {V(zoom)} that word.<br><b>{s}</b>", [word], why,
                "Look for a <b>name</b>, a <b>day</b>, a <b>month</b>, or the word <b>I</b>.", ph=PH(zoom, "Type the word"))
def capcount(s, n, why, zoom=False):
    return fill(f"How many capital letters does this sentence need? {V(zoom)} a number.<br><b>{s}</b>", [str(n), NW[n]], why,
                "Check the first word. Then look for names, days, months and the word I.",
                hint="Point to each word. Is it first? A name? A day? A month? The word I?", ph=PH(zoom, "Type a number"))
def fixes(piece, choices, a, why, no):
    return mc(f"<b>{piece}</b><br>This is a piece. Which one fixes it?", choices, a, why, no)
def rightway(choices, a, why, no, q="Which one is written the right way?"):
    return mc(q, choices, a, why, no)
def save(L):
    for part in (L["teach"]["slides"], L["slides"]):
        for sl in part:
            if sl["type"] == "tap":
                seen = set()
                for q in sl["items"]:
                    v = q.get("visual")
                    if v and v.get("kind") == "passage":
                        if v["text"] in seen: del q["visual"]
                        else: seen.add(v["text"])
    L["ra_noq"] = True
    p = f"{OUT}{L['student']}_L{L['n']:02d}.json"
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    print("wrote", p)
NW = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
SKILL = "Promotion skill this lesson moves: Grammar, capitals, punctuation and spelling."
