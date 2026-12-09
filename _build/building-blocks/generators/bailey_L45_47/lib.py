"""Helpers for Bailey Lessons 45-47 (Summarizing). Texts are numbered sentence by sentence so that
every 'which sentence proves it' item quotes the text itself."""
import json, re
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
PROMO = "Promotion skill this lesson moves: Summarize what she read."
ZP = "Say it. Jonathan types."
BOOKNOTE = "In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i>; ask what she is reading now."
NUMWORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen"}

def strip(s): return re.sub(r"<[^>]+>", "", s)
def F(q, answers, why, no, hint=None, ph=None, visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    assert "____" in q or "?" in q, q
    assert all(len(a) <= 30 for a in d["answers"]), q
    assert d["answers"][0].lower() in strip(why).lower(), ("answer not in why", q)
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
def EM(text): return {"kind": "emoji", "text": text}

class Text:
    """A numbered text. s(i) quotes sentence i as it is printed."""
    def __init__(self, title, sents, sub=None, pre="", post=""):
        self.title, self.sents, self.sub, self.pre, self.post = title, sents, sub, pre, post
    @property
    def html(self):
        head = f"<b>{self.title}</b>" + (f" ({self.sub})" if self.sub else "") + "<br>"
        return head + self.pre + " ".join(f"({i}) {s}" for i, s in enumerate(self.sents, 1)) + self.post
    @property
    def vis(self): return P(self.html)
    def s(self, i): return f"({i}) {strip(self.sents[i - 1])}"
    @property
    def words(self): return len(strip(" ".join(self.sents)).split())
    def inline(self):
        """the text inside a question, for short check items"""
        return "<i>" + " ".join(f"({i}) {s}" for i, s in enumerate(self.sents, 1)) + "</i>"

def proof(q, T, a, order, why, nos, vis=True):
    """multiple choice whose choices are sentences of the text; order = sentence numbers as shown"""
    assert a in order and set(nos) == set(order) - {a}, q
    ch = [T.s(i) for i in order]
    no = [None if i == a else nos[i] for i in order]
    return M(q, ch, order.index(a), why, no, T.vis if vis else None)
def numq(q, T, i, why, no, hint=None, z=False, vis=True):
    """typed answer: the number of a sentence"""
    assert 1 <= i <= len(T.sents) and "____" in q
    d = F(q, [str(i), f"sentence {i}", NUMWORD[i], f"number {i}"], why, no, hint, visual=T.vis if vis else None)
    d["placeholder"] = ZP if z else "a number"
    return d
def best(q, good, bads, pos, why, T=None):
    """'which summary is best': bads = [(text, the nameable reason it is wrong)]"""
    ch = [b[0] for b in bads]; ch.insert(pos, good)
    no = [b[1] for b in bads]; no.insert(pos, None)
    return M(q, ch, pos, why, no, T.vis if T else None)
def withvis(items, T):
    for it in items:
        if "visual" not in it: it["visual"] = T.vis
    return items
def zoom(items):
    for it in items:
        if it.get("type") == "fill": it["placeholder"] = ZP
    return items

# ---- spelling: roots struct (build), spect (look), rupt (break) ----
SPELL = {
 "structure": ("struct + ure", "<i>struct</i> means build", "stru", "something that has been built, or the way the parts of something are put together"),
 "construct": ("con + struct", "<i>con</i> means together and <i>struct</i> means build", "con", "to build something by putting parts together"),
 "inspect": ("in + spect", "<i>in</i> means into and <i>spect</i> means look", "ins", "to look at something closely and carefully"),
 "spectator": ("spect + ator", "<i>spect</i> means look and <i>-ator</i> means a person who does it", "spec", "a person who watches a game or a show"),
 "rupture": ("rupt + ure", "<i>rupt</i> means break", "rup", "to break or burst open; a break or a burst"),
 "interrupt": ("inter + rupt", "<i>inter</i> means between and <i>rupt</i> means break", "inter", "to break into what someone is saying or doing"),
 "erupt": ("e + rupt", "<i>e</i> means out and <i>rupt</i> means break", "er", "to break out suddenly"),
 "respect": ("re + spect", "<i>re</i> means back or again and <i>spect</i> means look", "res", "to think highly of someone, or to treat something with care"),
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
    return M(q or f"Which word means <i>{W[word]['short']}</i>?", ch, pos, f"<i>{word[0].upper() + word[1:]}</i> means: {W[word]['short']}.", no)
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
    chk = next(s for s in L["slides"] if s["type"] == "check")
    for S in chk["sets"]:
        assert len(S) == 10 and sum(q.get("type") == "fill" for q in S) >= 5
    pq = L["practice"]["questions"]
    assert 10 <= len(pq) <= 12 and sum(q.get("type") == "fill" for q in pq) * 2 >= len(pq)
    assert len(L["teacher"]["packet_key"]) == sum(len(s["items"]) for pg in L["packet"]["pages"] for s in pg)
    json.dump(L, open(OUT + f"bailey_L{L['n']}.json", "w"), ensure_ascii=False, indent=1)
    print("saved", L["n"], "teach", len(L["teach"]["slides"]), "after", len(L["slides"]), "practice", len(pq))
