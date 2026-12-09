# Shared helpers for Bristol Lessons 40-42 (Pet Care Guide week 4: Write the Guide, how-to paragraphs).
# Every paragraph question is built from BANK; every math answer is computed in the lesson scripts.
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = '/home/claude/bb-src/_build/building-blocks/data/'

def F(q, answers, why, no, hint=None, ph="Type a number", visual=None):
    assert "____" in q or "?" in q, q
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
def cap(s): return s[0].upper() + s[1:]
def nodot(s): return s.rstrip(".!")

# ---------- the how-to bank: about, topic sentence T, 3 steps, closing C, X (does not belong), W (weak topic), N (a new step, not a closing) ----------
B = {}
def _b(k, about, T, s, C, X, W, N): B[k] = dict(about=about, T=T, s=s, C=C, X=X, W=W, N=N)
_b("feed", "feeding River and Cam", "It is easy to feed River and Cam.", ["put 2 scoops of food in River's bowl.", "put 3 scoops of food in Cam's bowl.", "fill the water bowl with cool, fresh water."],
   "Now the dogs are ready to eat!", "Paws and Tails opens at 9.", "River and Cam eat dog food.", "Then, get one more scoop.")
_b("bath", "giving Cam a bath", "Here is how to give Cam a bath.", ["wet his fur with warm water.", "rub in the dog shampoo.", "rinse him and dry him with a towel."],
   "Now Cam is clean!", "The park has a slide.", "Bath day is Saturday.", "Then, get more shampoo.")
_b("bowls", "washing the dog bowls", "You can wash the dog bowls in three steps.", ["dump out the old food.", "scrub each bowl with soap.", "dry the bowls with a towel."],
   "Now the bowls are clean for the next meal.", "Cam likes to chase a ball.", "The dog bowls are in the kitchen.", "Then, get a new sponge.")
_b("walkready", "getting River ready for a walk", "Here is how to get River ready for a walk.", ["call River to the door.", "clip the leash on her collar.", "open the door and go."],
   "Now River is ready for her walk!", "The store sells dog food.", "River is a girl dog.", "Then, look for her collar.")
_b("toys", "putting away the dog toys", "It is easy to put away the dog toys.", ["pick up all the toys in the yard.", "sort them into big toys and small toys.", "put them in the toy box."],
   "Now the yard is neat.", "River eats 2 scoops a day.", "The dogs have a lot of toys.", "Then, pick up one more toy.")
_b("sit", "teaching a dog to sit", "You can teach a dog to sit in three steps.", ["hold a treat up high.", "say Sit one time.", "give the treat when the dog sits."],
   "Soon your dog will sit each time you ask.", "Bath day is Saturday.", "Dogs can do tricks.", "Then, hold up one more treat.")
_b("tub", "filling the food tub", "Here is how to fill the food tub.", ["open the new bag of food.", "pour the food into the tub.", "shut the lid tight."],
   "Now the food will stay fresh.", "Dr. Reyes is the vet.", "The food tub is big.", "Then, open one more bag.")
_b("brush", "brushing Cam", "It is easy to brush Cam.", ["let Cam sniff the brush.", "brush his back with soft strokes.", "brush his legs and his tail."],
   "Now Cam's coat is neat.", "A toy is $4 at the store.", "Cam has a brush.", "Then, brush his ears.")
_b("water", "giving the dogs fresh water", "Here is how to give the dogs fresh water.", ["pour out the old water.", "wash the bowl.", "fill the bowl with cool water."],
   "Now River and Cam have a fresh drink.", "Grandma has a red car.", "Dogs drink water.", "Then, get a new bowl.")
_b("treat", "giving River a treat", "Here is how to give River a treat.", ["tell River to sit.", "hold the treat in your flat hand.", "let her take it and say Good girl."],
   "River loves treat time!", "The park is not far.", "River likes treats.", "Then, get one more treat.")
_b("parkbag", "packing a bag for the park", "You can pack a bag for the park in three steps.", ["get the bag by the door.", "put in a ball and a water bowl.", "zip the bag shut."],
   "Now you are ready for the park.", "Cam eats 3 scoops a day.", "The park has a lot of grass.", "Then, put in a towel.")
_b("shop", "shopping at Paws and Tails", "Here is how to shop at Paws and Tails.", ["make a list at home.", "find each thing on your list at the store.", "pay and count your change."],
   "Now the dogs have all they need.", "River likes to nap in the sun.", "Paws and Tails is a pet store.", "Then, look at the fish.")
_b("bed", "making River's bed", "It is easy to make River's bed.", ["shake out the blanket.", "lay the blanket flat in the bed.", "put her toy on top."],
   "Now River has a soft spot to sleep.", "Treats come in bags of 24.", "River has a bed.", "Then, add one more blanket.")
_b("paws", "cleaning muddy paws", "Here is how to clean muddy paws.", ["stop the dog on the mat by the door.", "wipe each paw with a towel.", "let the dog come in."],
   "Now the floor will stay clean.", "Mom likes tea in the morning.", "Mud is wet dirt.", "Then, wipe the dog's nose.")
_b("fetch", "playing fetch with Cam", "Here is how to play fetch with Cam.", ["show Cam the ball.", "throw the ball across the yard.", "clap when he brings it back."],
   "Fetch is a fun way for Cam to run!", "Shampoo is $5 a bottle.", "Cam has a ball.", "Then, get a new ball.")
_b("afterwalk", "coming home from a walk", "Here is what to do after a walk.", ["take off the leash.", "hang the leash on the hook by the door.", "give the dogs fresh water."],
   "Now the dogs can rest.", "A bowl is $8 at the store.", "The dogs walk 2 times a day.", "Then, go for one more walk.")
_b("list", "making a shopping list", "It is easy to make a shopping list.", ["look at what the dogs have left.", "write down each thing you need.", "write the price next to each thing."],
   "Now you are ready to shop.", "Cam is a boy dog.", "A list is on paper.", "Then, write one more thing.")
_b("draw", "drawing River", "You can draw River in three steps.", ["draw a big oval for her body.", "add her head, her legs and her tail.", "color her fur."],
   "Now you have a picture of River!", "The dogs walk 2 times a day.", "River is a dog.", "Then, draw a sun.")
_b("card", "making a thank-you card for Dr. Reyes", "You can make a thank-you card for Dr. Reyes in three steps.", ["fold a sheet of paper in half.", "draw River and Cam on the front.", "write Thank you on the inside."],
   "Now your card is ready to give.", "A leash is $9 at the store.", "Dr. Reyes is the vet.", "Then, add a sticker.")
OW = ["First", "Next", "Last"]
def steps(k): return [OW[i] + ", " + B[k]["s"][i] for i in range(3)]
def para(k, hide=None, blank=None, extra=None, swap=None):
    """One how-to paragraph as text. hide='T' or 'C' leaves a blank line for that sentence; blank=i hides the order word of step i;
    extra=i puts the does-not-belong sentence after step i; swap=(i,j) trades the two step bodies (order words stay)."""
    b = B[k]; body = list(b["s"])
    if swap: i, j = swap; body[i], body[j] = body[j], body[i]
    st = [("____" if blank == i else OW[i]) + ", " + body[i] for i in range(3)]
    out = ["<b>________</b>" if hide == "T" else b["T"]]
    for i in range(3):
        out.append(st[i])
        if extra == i: out.append(b["X"])
    out.append("<b>________</b>" if hide == "C" else b["C"])
    return " ".join(out)
def pbox(k, **kw): return "<br><i>" + para(k, **kw) + "</i>"

USED = []   # (kind, key) pairs, so no paragraph question is built twice in Lessons 40-42
LESSON = [0]
def reg(*key):
    key = repr(key)
    for f in os.listdir(HERE):
        if f.startswith("used_") and f != "used_%d.json" % LESSON[0]:
            assert key not in json.load(open(os.path.join(HERE, f))), ("already used in " + f, key)
    assert key not in USED, ("used twice in this lesson", key)
    USED.append(key)

def q_topic(k, a, wrongk, say=False):
    reg("topic", k); b = B[k]
    return M("This how-to paragraph needs a <b>topic sentence</b>. Which one fits best?" + pbox(k, hide="T"), [b["T"], B[wrongk]["T"], b["W"]], a,
             f"<b>{b['T']}</b> It names the job that the three steps teach.",
             ["That names a different job. Read the steps again. What job do they teach?", "That does not tell what you will learn to do. A topic sentence names the job."])
def q_close(k, a, say=False):
    reg("close", k); b = B[k]
    return M("This how-to paragraph needs a <b>closing sentence</b>. Which one fits best?" + pbox(k, hide="C"), [b["C"], b["N"], b["X"]], a,
             f"<b>{b['C']}</b> It wraps up the job. It does not add a new step.",
             ["That is a new step. A closing sentence wraps it up. It does not add a step.", "That is not about this job. The closing sentence must fit the topic."])
WANS = [["first", "1st"], ["next", "then", "second", "2nd"], ["last", "then", "finally", "third", "3rd"]]
def q_word(k, i, say=False, bare=False):
    reg("word", k, i)
    tip = ["It starts the very first step. It starts with F.", "It starts a middle step. It starts with N.", "It starts the final step. It starts with L."][i]
    return F(("" if bare else ("Say" if say else "Type") + " the missing <b>order word</b>.") + pbox(k, blank=i), WANS[i],
             f"<b>{OW[i]}</b> starts step {i + 1}. The order words are First, Next, Last.", "Look at the other order words. Which one is missing?", tip, "Word" if say else "Type the word")
def q_first(k, a, say=False):
    reg("first", k); b = B[k]; s = b["s"]
    return M(f"Bristol has three steps for <b>{b['about']}</b>. Which step comes <b>first</b>?", [cap(s[0]), cap(s[1]), cap(s[2])], a,
             f"<b>First, {s[0]}</b> You must do that before the other two steps.",
             [f"Do the job in your head. Can you do that before you {nodot(s[0])}?"] * 2)
def q_num(k, perm, which=0, say=False):
    """perm = the order the three steps are shown in (step indexes). which=0 asks for the first step, 2 for the last step."""
    reg("num", k, which); b = B[k]; assert sorted(perm) == [0, 1, 2] and perm != [0, 1, 2]
    lines = "".join(f"<br>{n + 1}. {cap(b['s'][i])}" for n, i in enumerate(perm)); ans = perm.index(which) + 1
    w = "first" if which == 0 else "last"
    return F(f"The steps for <b>{b['about']}</b> are mixed up. Which step comes <b>{w}</b>? " + ("Say" if say else "Type") + f" 1, 2 or 3. ____{lines}", [ans],
             f"Step {ans} comes {w}: <b>{cap(b['s'][which])}</b>", "Do the job in your head, one step at a time.", f"Find this step: {cap(b['s'][which])}", "Say it" if say else "Type a number")
def q_not(k, a, pos, say=False):
    reg("not", k); b = B[k]
    return M("One sentence does <b>not</b> belong in this how-to paragraph. Which one?" + pbox(k, extra=pos), [b["X"], steps(k)[1], b["C"]], a,
             f"<b>{b['X']}</b> That is not about {b['about']}. Every sentence must stay on the topic.",
             ["That is a step for this job. It belongs. Look for a sentence about something else.", "That is the closing sentence. It wraps up this job. Look for a sentence about something else."])
WR = ["The steps are out of order.", "It has no topic sentence.", "It has no closing sentence."]
def q_wrong(k, kind, a, who="Dad", say=False):
    """kind 0: two steps traded; 1: no topic sentence; 2: no closing sentence."""
    reg("wrong", k); b = B[k]
    if kind == 0: body = para(k, swap=(0, 2)); why = f"He put the last step first. You can not {nodot(b['s'][2])} before you {nodot(b['s'][0])}."
    elif kind == 1: body = " ".join(steps(k) + [b["C"]]); why = f"It starts with a step. It needs a topic sentence, like: <b>{b['T']}</b>"
    else: body = " ".join([b["T"]] + steps(k)); why = f"It stops after the last step. It needs a closing sentence, like: <b>{b['C']}</b>"
    others = [w for i, w in enumerate(WR) if i != kind]
    fb = {0: "Do the steps in your head. Can you do them in this order?", 1: "Read the first sentence. Does it name the job?", 2: "Read the last sentence. Is it a step, or does it wrap up the job?"}
    no = [("Look again. " + ("The first sentence names the job." if o == WR[1] else "The last sentence wraps it up." if o == WR[2] else "The steps are in an order that works.") + " " + fb[kind]) for o in others]
    return M(f"{who} wrote this how-to paragraph. He made a mistake on purpose. What is wrong?<br><i>{body}</i>", [WR[kind]] + others, a, why, no)
def q_part(v, say=False):
    t = "Say" if say else "Type"
    Q = [("The first sentence of a how-to paragraph tells what you will learn to do. It is the ____ sentence.", ["topic", "topic sentence"], "The <b>topic</b> sentence comes first. It names the job.", "It starts with t. It names the job.", "t o p i c"),
         ("The last sentence of a how-to paragraph wraps it up. It is the ____ sentence.", ["closing", "closing sentence"], "The <b>closing</b> sentence comes last. It wraps it up.", "It starts with c. Think of closing a door at the end.", "c l o s i n g"),
         ("The ____ sentence names the job, like: Here is how to walk River and Cam.", ["topic", "topic sentence"], "The <b>topic</b> sentence names the job. It comes first.", "It starts with t. It comes first.", "t o p i c"),
         ("<i>Now the dogs can rest.</i> This sentence comes at the end. It adds no new step. It is the ____ sentence.", ["closing", "closing sentence"], "The <b>closing</b> sentence comes last. It wraps it up.", "It starts with c. It comes last.", "c l o s i n g"),
         ("A how-to paragraph has a topic sentence, a closing sentence, and how many <b>steps</b> in the middle? ____", ["3", "three"], "Our how-to paragraphs have <b>3</b> steps: First, Next, Last.", "Count the order words: First, Next, Last.", "First, Next, Last. How many is that?"),
         ("<i>It is easy to make River's bed.</i> This sentence comes first. It names the job. It is the ____ sentence.", ["topic", "topic sentence"], "The <b>topic</b> sentence comes first. It names the job.", "It starts with t. It comes first.", "t o p i c"),
         ("Every step in a how-to paragraph starts with an ____ word, like First, Next or Last.", ["order"], "First, Next and Last are <b>order</b> words. They tell which step comes when.", "These words put the steps in ____.", "o r d e r"),
         ("<i>Now you are ready to shop.</i> This sentence wraps up the paragraph. It is the ____ sentence.", ["closing", "closing sentence"], "The <b>closing</b> sentence comes last. It wraps it up.", "It starts with c. It comes last.", "c l o s i n g"),
         ("The steps in a how-to paragraph must be in the right ____, or the reader will get mixed up.", ["order"], "The steps go in <b>order</b>: First, Next, Last.", "First, Next and Last are ____ words.", "o r d e r"),
         ("<i>You can wash the dog bowls in three steps.</i> This sentence names the job. It is the ____ sentence.", ["topic", "topic sentence"], "The <b>topic</b> sentence comes first. It names the job.", "It starts with t. It comes first.", "t o p i c"),
         ("<i>First</i>, <i>Next</i> and <i>Last</i> tell the reader which step comes when. They are ____ words.", ["order"], "First, Next and Last are <b>order</b> words.", "These words put the steps in ____.", "o r d e r"),
         ("<i>Now Cam is clean!</i> This sentence comes after the last step. It is the ____ sentence.", ["closing", "closing sentence"], "The <b>closing</b> sentence comes last. It wraps it up.", "It starts with c. It comes last.", "c l o s i n g")][v]
    reg("part", v)
    return F(Q[0], Q[1], Q[2], Q[3], Q[4], "Word" if say else "Type the word")

# ---------- spelling (or) and when ----------
OR = {"short": ("📏", "sh _ _ t", "sh"), "more": ("➕", "m _ _ e", "m"), "store": ("🏪", "st _ _ e", "st"), "morning": ("🌅", "m _ _ ning", "m"), "for": ("🎁", "f _ _", "f"), "sort": ("🗂️", "s _ _ t", "s")}
def spell(word, sentence, frame=True, say=False):
    em, fr, st = OR[word]; assert "____" in sentence
    e = " The <b>e</b> at the end is silent." if word in ("more", "store") else ""
    return F(em + " " + sentence + (f" <i>({fr})</i>" if frame else ""), [word], f"<b>{word}</b>: the letters <b>or</b> say the sound you hear in <b>corn</b>." + e,
             "Say the word slowly. You hear <b>or</b>, like in corn. Which two letters make that sound?",
             "The missing letters are o and r." if frame else f"It starts with <b>{st}</b>. Then put in <b>or</b>." + (" It ends with a silent e." if e else ""), "Word" if say else "Type the word")
def when(sentence, say=False):
    assert "____" in sentence
    return F(sentence + (" Say" if say else " Type") + " the word that tells <b>when</b>.", ["when"], "<b>when</b> tells the time that something happens. It joins the two parts.",
             "Which word tells the time something happens? It starts with w.", "w h e n", "Word" if say else "Type the word")
def when_right(good, bad1, bad2, a, fb1, fb2):
    return M("Which one is written the <b>right</b> way?", [good, bad1, bad2], a, f"<b>{good}</b>", [fb1, fb2])

def save(L):
    n = L["n"]; p = OUT + "bristol_L%02d.json" % n
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    json.dump(USED, open(os.path.join(HERE, "used_%d.json" % n), "w"), indent=0)
    print("wrote", p, "| paragraph questions registered:", len(USED))
PARTS = [{"text": "🟢 <b>Topic sentence.</b> It comes first. It names the job."}, {"text": "🔢 <b>3 steps in order.</b> Each step starts with an order word: <b>First</b>, <b>Next</b>, <b>Last</b>."},
         {"text": "🔴 <b>Closing sentence.</b> It comes last. It wraps it up."}]

# ---------- added after restart: key allocation, notes, plan builder ----------
KEYS = [k for k in B if k not in ("feed", "bath")]          # feed and bath are the class models
ROT = {"topic": 0, "close": 3, "word": 6, "num": 9, "not": 12, "wrong": 15, "first": 1}
_cnt = {}
def take(kind):
    li = LESSON[0] - 40; r = KEYS[ROT[kind]:] + KEYS[:ROT[kind]]; sl = r[li * 6:(li + 1) * 6]
    i = _cnt.get(kind, 0); _cnt[kind] = i + 1
    assert i < len(sl), ("out of paragraphs for", kind)
    return sl[i]
def far(k): return KEYS[(KEYS.index(k) + 8) % len(KEYS)]
def T_(a, say=False): k = take("topic"); return q_topic(k, a, far(k), say)
def C_(a, say=False): return q_close(take("close"), a, say)
def W_(i, say=False): return q_word(take("word"), i, say)
def N_(perm, which=0, say=False): return q_num(take("num"), perm, which, say)
def X_(a, pos, say=False): return q_not(take("not"), a, pos, say)
def R_(kind, a, who="Dad", say=False): return q_wrong(take("wrong"), kind, a, who, say)
def F_(a, say=False): return q_first(take("first"), a, say)
def N(do=None, say=None, ask=None, listen=None):
    return {k: v for k, v in (("do", do), ("say", say), ("ask", ask), ("listen", listen)) if v}
def plan(rows):
    """rows = (minutes, block, number of class slides, text). Times and slide numbers are computed."""
    out = []; t = 0; s = 1
    for m, block, ns, text in rows:
        f = lambda x: "%d:%02d" % (x // 60, x % 60)
        ref = "Class slide %d. " % s if ns == 1 else "Class slides %d–%d. " % (s, s + ns - 1)
        out.append({"time": f(t) + "–" + f(t + m), "block": block, "do": ref + text}); t += m; s += ns
    assert t == 60, t
    return out, s - 1
MODEL = para("feed")

def wstart(good, a, stem="The <b>when</b> part comes first. Which one is written the <b>right</b> way?"):
    """when at the start: comma after the when part"""
    g = good; i = g.index(","); nocomma = g[:i] + g[i + 1:]; first, rest = g[:i], g[i + 2:]
    wrongplace = first.replace("When ", "When, ", 1) + " " + rest
    return M(stem, [g, nocomma, wrongplace], a,
             f"<b>{g}</b> The comma comes at the end of the when part.",
             ["It needs a comma. Where does the when part stop?", "The comma is in the wrong spot. It goes at the end of the when part, not after the word When."])
