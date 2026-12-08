import json, re

OUT = "/home/claude/bb-src/_build/building-blocks/data/"
RP = "https://readingpower.kingcretot.com/"
BOOK = "<i>How to Train Your Dragon</i>"
SKILL = "Promotion skill this lesson moves: Use context clues for new words."

DEF = ["definition", "definitions", "a definition", "definition clue", "defanition", "definiton"]
EX = ["example", "examples", "an example", "example clue"]
SYN = ["synonym", "synonyms", "a synonym", "restatement", "synonym clue", "synonym or restatement", "restate", "synonym/restatement"]
ANT = ["antonym", "antonyms", "an antonym", "opposites", "contrast", "opposite", "antonym clue", "antonym or contrast", "antonym/contrast"]
KIND_NO = "Look for the signal word. Is it telling, giving examples, saying it again, or showing the opposite?"
KIND_HINT = "The four kinds: definition, example, synonym, antonym."

SPELL = ["uncomfortable", "disappear", "misplaced", "reusable", "preheat", "thoughtful", "carelessness", "excitement"]
SPELL_WHY = {
    "uncomfortable": "<b>un + comfort + able</b> = uncomfortable. It means not feeling at ease.",
    "disappear": "<b>dis + appear</b> = disappear. One s, two p's. It means to go out of sight.",
    "misplaced": "<b>mis + placed</b> = misplaced. One s. It means put in the wrong spot.",
    "reusable": "<b>re + use + able</b> = reusable. Drop the e in <i>use</i> before -able. It means able to be used again.",
    "preheat": "<b>pre + heat</b> = preheat. It means to heat ahead of time.",
    "thoughtful": "<b>thought + ful</b> = thoughtful. The suffix -ful has one l. It means full of care for others.",
    "carelessness": "<b>care + less + ness</b> = carelessness. Two s's, then two more. It means not taking care.",
    "excitement": "<b>excite + ment</b> = excitement. Keep the e in <i>excite</i>. It means a happy, stirred-up feeling.",
}
SPELL_NO = {
    "uncomfortable": "Spell it part by part: un + comfort + able.",
    "disappear": "Spell it part by part: dis + appear. One s, two p's.",
    "misplaced": "Spell it part by part: mis + placed. Only one s.",
    "reusable": "Spell it part by part: re + us(e) + able. Drop the e in use.",
    "preheat": "Spell it part by part: pre + heat.",
    "thoughtful": "Spell it part by part: thought + ful. Only one l at the end.",
    "carelessness": "Spell it part by part: care + less + ness.",
    "excitement": "Spell it part by part: excite + ment. Keep the e.",
}


def F(q, answers, why, no, hint=None, visual=None, placeholder=None):
    d = {"type": "fill", "q": q, "answers": answers if isinstance(answers, list) else [answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    if placeholder: d["placeholder"] = placeholder
    if visual: d["visual"] = visual
    return d


def M(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices), q
    assert no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    d = {"q": q, "choices": choices, "a": a, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d


def SP(word, clue, parts=None):
    """spelling fill item"""
    q = clue + (f" &nbsp; ({parts})" if parts else "")
    return F(q, [word], SPELL_WHY[word], SPELL_NO[word], hint="It starts with <b>" + word[:3] + "</b>.")


def KIND(sentence, answers, why, lead="Which kind of context clue is this?"):
    return F(f"<i>{sentence}</i><br>{lead} ____", answers, why, KIND_NO, hint=KIND_HINT, placeholder="definition, example, synonym or antonym")


def P(text):
    return {"kind": "passage", "text": text}


def save(L):
    name = f"{OUT}bailey_L{L['n']:02d}.json"
    json.dump(L, open(name, "w"), ensure_ascii=False, indent=1)
    # self-checks
    txt = json.dumps(L, ensure_ascii=False)
    for bad in ["sister", "Bristol", "Viking", "Hiccup", "Toothless", "Berk"]:
        if bad in txt: print("WARNING: found", bad)
    for k, QS in enumerate(next(s for s in L["slides"] if s["type"] == "check")["sets"], 1):
        print(f"set {k}: fills {sum(q.get('type')=='fill' for q in QS)}/10, mcq positions {[q['a'] for q in QS if q.get('type')!='fill']}")
    pq = L["practice"]["questions"]
    print("practice", len(pq), "fills", sum(q.get("type") == "fill" for q in pq))
    print("teach slides", len(L["teach"]["slides"]), "after slides", len(L["slides"]))
    # packet key covers items
    nums = re.findall(r'"text": "(\d+)\.', json.dumps(L["packet"], ensure_ascii=False))
    keys = [k["item"] for k in L["teacher"]["packet_key"]]
    if nums != keys: print("WARNING packet key mismatch", nums, keys)
    # all question texts unique
    qs = []
    def walk(o):
        if isinstance(o, dict):
            if "q" in o and ("answers" in o or "choices" in o): qs.append(o["q"])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(L)
    dup = {q for q in qs if qs.count(q) > 1}
    if dup: print("WARNING duplicate questions:", dup)
    print("wrote", name, len(txt))
