#!/usr/bin/env python3
# Ethan, Lesson 15 (Wed Mar 24, 2027) = Pathways Grades 4-5 Week 20, Checkpoint 4: review of Weeks 16-19. First lesson after spring break.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from decimal import Decimal as D
FR = "Example: 1/8"; DEC = "Example: 0.25"

# ---------------- math item builders (every answer is computed) ----------------
def share(q, d, n):
    return F(f"Week 16. {q} <b>1/{d} ÷ {n} = ____</b>", [f"1/{d*n}"],
             f"Sharing a unit fraction: keep the 1 and multiply the denominator. {d} × {n} = {d*n}, so 1/{d} ÷ {n} = <b>1/{d*n}</b>. Check: 1/{d*n} × {n} = {n}/{d*n} = 1/{d}. ✔",
             f"Each share must be SMALLER than 1/{d}. Keep the 1 on top and multiply the denominator by {n}.", f"{d} × {n} = {d*n}.", FR)
def howmany(q, n, d, ask, minus=0, unit=""):
    tot = n * d
    if minus:
        return F(f"Week 16. {q}", str(tot - minus), f"Step 1, how many fit: {n} ÷ 1/{d} = {n} × {d} = {tot}. Step 2: {tot} − {minus} = <b>{tot-minus}{unit}</b>.",
                 f"Two steps. First find how many 1/{d}s fit in {n}: multiply {n} by {d}. Then read the question again and subtract.", f"{n} × {d} = {tot}.", NUM)
    return F(f"Week 16. {q}", str(tot), f"How many fit: each whole holds {d} pieces of 1/{d}, so {n} ÷ 1/{d} = {n} × {d} = <b>{tot}{unit}</b>. Check: {tot} × 1/{d} = {tot}/{d} = {n}. ✔",
             f"You are counting small pieces, so the answer is BIGGER than {n}. Multiply {n} by the denominator.", f"{n} × {d} = {tot}.", NUM)
def ddiv(a, n, lead="Week 17. ", money=False, why_extra=""):
    q = D(a) / D(n); assert q * D(n) == D(a); qs = format(q.normalize(), "f")
    if money: qs = f"{q:.2f}"
    est = ""
    ans = [qs] + ([qs.lstrip("0")] if qs.startswith("0.") else [])
    return q, qs, ans
def dec(a, n, lead="Week 17. "):
    q, qs, ans = ddiv(a, n)
    return F(f"{lead}<b>{a} ÷ {n} = ____</b>", ans, f"Divide as if there were no decimal point, and put the decimal point in the quotient straight above the one in {a}. {a} ÷ {n} = <b>{qs}</b>." + (" The 0 in the tenths place is a placeholder zero." if qs.startswith("0.0") else "") + f" Check: {qs} × {n} = {a}. ✔",
             "Line up the decimal point, and use a 0 to hold any empty place. Then check by multiplying back.", f"{str(a).replace('.', '').lstrip('0')} ÷ {n} = {int(D(str(a).replace('.', '').lstrip('0'))/n)}.", DEC)
def angle(q, whole, parts, lead="Week 18. "):
    s = sum(parts); name = {90: "A right angle is 90°", 180: "A straight line is 180°", 360: "A full turn is 360°"}[whole]
    why = f"{name}. " + (f"{' + '.join(map(str, parts))} = {s}, and " if len(parts) > 1 else "") + f"{whole} − {s} = <b>{whole-s}°</b>."
    return F(f"{lead}{q}", str(whole - s), why, "Missing angle = whole − the parts you know. Is the whole 90°, 180° or 360°?", f"The whole is {whole}°.", NUM)
def lwh(q, l, w, h, u, lead="Week 19. "):
    return F(f"{lead}{q}", c(l*w*h), f"V = l × w × h. {l} × {w} = {l*w}, and {l*w} × {h} = <b>{c(l*w*h)} cubic {u}</b>.", "Multiply all three measurements. Do not add them.", f"{l} × {w} = {l*w}.", NUM)
def missing(q, V, l, w, u, lead="Week 19. "):
    assert V % (l*w) == 0; h = V // (l*w)
    return F(f"{lead}{q}", str(h), f"Base: {l} × {w} = {l*w}. Divide: {c(V)} ÷ {l*w} = <b>{h} {u}</b>. Check: {l} × {w} × {h} = {c(V)}. ✔", "Base, divide, check. Multiply the two measurements you know, then divide the volume by that number.", f"{l} × {w} = {l*w}.", NUM)
def comp(q, A, B, u, lead="Week 19. "):
    a = A[0]*A[1]*A[2]; b = B[0]*B[1]*B[2]
    return F(f"{lead}{q}", c(a+b), f"Split, find, add. Prism A: {A[0]} × {A[1]} × {A[2]} = {a}. Prism B: {B[0]} × {B[1]} × {B[2]} = {b}. {a} + {b} = <b>{c(a+b)} cubic {u}</b>.", "Find each prism's volume, then ADD the two volumes.", f"Prism A is {a} cubic {u}.", NUM)
def fit(q, L, Wd, H, e, lead="Week 19. "):
    a, b, d = L//e, Wd//e, H//e; assert a*e == L and b*e == Wd and d*e == H
    return F(f"{lead}{q}", str(a*b*d), f"One direction at a time: {L} ÷ {e} = {a}, {Wd} ÷ {e} = {b}, {H} ÷ {e} = {d}. {a} × {b} × {d} = <b>{a*b*d} crates</b>. Check: {c(L*Wd*H)} ÷ {e**3} = {a*b*d}. ✔", f"Find how many crates fit along the length, the width and the height. Then multiply those three numbers.", f"{L} ÷ {e} = {a} crates long.", NUM)
def left(q, L, Wd, H, t, lead="Week 19. "):
    V = L*Wd*H
    return F(f"{lead}{q}", c(V-t), f"Step 1: {L} × {Wd} × {H} = {c(V)} cubic feet. Step 2: {c(V)} − {t} = <b>{c(V-t)} cubic feet</b>.", "Two steps. Find the volume of the whole room, then subtract the space that is already used.", f"The whole room is {c(V)} cubic feet.", NUM)
def metric(q, a, n, big_u, small_u, lead="Two skills. "):
    qv = D(a) / D(n); assert qv * n == D(a); sm = int(qv * 1000); assert D(sm) == qv * 1000
    qs = format(qv.normalize(), "f")
    return F(f"{lead}{q}", [c(sm), f"{sm} {small_u}"], f"Step 1, divide: {a} ÷ {n} = {qs} {big_u}. Step 2, convert: {qs} × 1,000 = <b>{c(sm)} {small_u}</b>.", f"Two steps. Divide first. Then change your answer to {small_u}: multiply by 1,000.", f"{a} ÷ {n} = {qs}.", NUM)
def volfrac(q, l, w, h, d, lead="Two skills. "):
    V = l*w*h
    return F(f"{lead}{q}", c(V*d), f"Step 1, volume: {l} × {w} × {h} = {V} cubic feet. Step 2, how many fit: {V} ÷ 1/{d} = {V} × {d} = <b>{c(V*d)} boxes</b>.", f"Two steps. Find the volume first. Then ask how many 1/{d}s fit: multiply by {d}.", f"The volume is {V} cubic feet.", NUM)

# ---------------- reading texts (all original, or Aesop retold in new words) ----------------
LOG = "<b>From Noor's storm notebook</b>, Norman, Oklahoma<br>(1) After the storm, Wyatt looked through Ms. Nwosu's <b>telescope</b> at the far end of the valley. A line of trees had been knocked flat.<br>(2) The damage was <b>extensive</b>: fences, sheds and three bridges were all broken.<br>(3) Ms. Nwosu wanted to <b>transport</b> the weather tools to higher ground, so the cousins carried them up the hill in a wagon.<br>(4) Noor was calm, but Wyatt was still <b>jittery</b>, and he jumped at every rumble."
SCENE = "<b>From <i>Frost Watch</i></b> • a new scene<br>(Scene 4. The packing shed, the next evening. Crates of strawberries are stacked to the ceiling. TEO sits on an upturned bucket.)<br><b>TEO:</b> (rubbing his eyes) I'm not tired. I could stay up all night again.<br><b>ABUELA CARMEN:</b> (draping a blanket over his shoulders) Of course you could.<br><b>PALOMA:</b> (holding up her notebook) Two hundred and twelve crates. That's twelve more than last year!<br><b>MR. PRYOR:</b> (from the doorway, looking at his boots) Good work. All of you."
LETTER = "<b>A letter to the parks department</b> by Andre Bell, Linden Street neighbor<br>(1) The garden gate should stay open until eight o'clock on summer evenings. First, many neighbors work until six and cannot visit before the gate closes at five. In June, I counted 23 people who came to the locked gate after five.<br>(2) Some people say a later closing time will bring noise. However, the garden's own rules already ban music and loud games. Gardens are the nicest places on earth."
DOG = "<b>The Dog and His Reflection</b>, an Aesop fable, retold<br>A Dog was trotting home across a bridge with a bone in his mouth. He looked down and saw another dog in the water, carrying a bone that looked even bigger. He snapped at it. His own bone fell into the stream and sank, and the other dog was gone too.<br><b>Moral:</b> Grab for more, and you may lose what you have."
SCENE2 = small("Week 17 skill: a new scene") + "<b>From <i>Frost Watch</i></b><br>(Scene 7. The Delgado porch, one week later. A blue ribbon hangs on the door.)<br><b>MR. PRYOR:</b> (holding out a pie, looking at the porch floor) My wife made too many. Take it.<br><b>ABUELA CARMEN:</b> (smiling) Too many. Of course. Thank you.<br><b>TEO:</b> (whispering to PALOMA) He only has one pie."
LETTER2 = small("Week 18 skill: an argument") + "<b>A letter to the city</b><br>(1) The city should add bike racks at the Linden Street garden. Right now, riders chain their bikes to the fence, and last month two fence boards broke.<br>(2) Some people say bike racks take up garden space. However, four racks fit on the strip of gravel by the gate, where nothing grows."
CROWFOX = small("Week 19 skill: a fable") + "<b>The Fox and the Crow</b>, an Aesop fable, retold<br>A Crow sat in a tree with a piece of cheese in her beak. A Fox wanted it. “What a beautiful voice you must have,” he called. “Please sing for me!” The proud Crow opened her beak to caw, and the cheese fell straight to the Fox.<br><b>Moral:</b> Do not trust flatterers."
def P_(label, t): return passage(small(label) + t)
S1 = P_("Week 17: a scene", "(Scene 5. The farm stand. A handmade sign reads FIRST BERRIES. PALOMA arranges baskets.)<br><b>TEO:</b> (grabbing a basket, then putting it back) I wasn't going to eat them.<br><b>PALOMA:</b> (without looking up) You have juice on your chin.")
S2 = P_("Week 17: a scene", "(Scene 2. The field at midnight. Wind rattles the sprinkler pipes.)<br><b>MR. PRYOR:</b> (checking the thermometer, frowning) Thirty-three. It's dropping fast.<br><b>ABUELA CARMEN:</b> (calmly, pulling on her gloves) Then we start the water now.")
S3 = P_("Week 17: a scene", "(Scene 6. The kitchen at dawn. Muddy boots by the door.)<br><b>PALOMA:</b> (yawning, still writing) Just one more number.<br><b>ABUELA CARMEN:</b> (gently closing the notebook) The numbers will be there after breakfast.")
A1 = P_("Week 18: an argument", "Our school should add a second water fountain by the gym. After P.E. last Tuesday, 31 students stood in line for the only fountain. Water is the best drink in the world. Some people say a new fountain costs too much. However, the parent club has offered to pay for it.")
A2 = P_("Week 18: an argument", "The town pool should open at 7:00 a.m. for lap swimmers. In a sign-up last month, 64 adults asked for morning hours. Some people say lifeguards will not want to work that early. However, six lifeguards have already volunteered for the morning shift.")
A3 = P_("Week 18: an argument", "The crosswalk on Linden Street should be repainted this spring. The white lines have faded so much that drivers cannot see them at night. Last year, the city counted 9 near-misses at this corner. Some people say new paint can wait another year.")
T1 = P_("Week 19: a fable", "<b>The Fox and the Grapes</b>, an Aesop fable, retold<br>A hungry Fox saw ripe grapes hanging high on a vine. He jumped and jumped, but he could not reach them. At last he walked away with his nose in the air. “Those grapes are sour anyway,” he said.<br><b>Moral:</b> It is easy to scorn what you cannot get.")
T2 = P_("Week 19: a short story", "Lena practiced her spelling words for ten minutes every night. Her brother Max studied for two hours the night before the spelling bee, and not one minute before that. On stage, Lena spelled every word. Max forgot half of his.")
T3 = P_("Week 19: a fable", "<b>The Boy Who Cried Wolf</b>, an Aesop fable, retold<br>A shepherd boy shouted “Wolf!” twice as a joke, and the villagers ran to help both times. The third time, a real wolf came. The boy shouted, but no one believed him, and the wolf scattered his sheep.<br><b>Moral:</b> No one believes a liar, even when he tells the truth.")

WORDS = [
 W("placeholder zero", "noun", "A zero that holds an empty place so the other digits stay in the right places.", "0.45 ÷ 9 = 0.05. The <b>placeholder zero</b> in the tenths place keeps the 5 in the hundredths place.", "0️⃣"),
 W("perpendicular", "adjective", "Meeting or crossing at a right angle (90°), like the corner of a square.", "The two streets are <b>perpendicular</b>: they cross and make four right angles.", "➕"),
 W("obtuse angle", "noun", "An angle that is more than 90° and less than 180°.", "A 125° corner is an <b>obtuse angle</b>. It is wider than a square corner.", "📐"),
 W("stage directions", "noun", "The words in a script, usually in parentheses, that tell the actors what to do or how to say a line. They are not spoken out loud.", "(rubbing his eyes) is a <b>stage direction</b>. It shows that Teo is tired.", "🎭"),
 W("counterclaim", "noun", "The opinion of the OTHER side in an argument.", "“Some people say a later closing time will bring noise” is the <b>counterclaim</b>.", "↔️"),
 W("rebuttal", "noun", "The writer's answer to the counterclaim. It often starts with However.", "“However, the garden's rules already ban loud games” is the <b>rebuttal</b>.", "🛡️"),
 W("context clue", "noun", "A hint in the words or sentences around a new word that helps you figure out what it means.", "“Noor was calm, but Wyatt was still jittery.” The word calm is a <b>context clue</b>: jittery is its opposite.", "🔦"),
]
SEVEN = "placeholder zero, perpendicular, obtuse angle, stage directions, counterclaim, rebuttal, context clue"

ROWS = [
 (4, "Welcome back + spring break reading", "Class slide 1. Welcome him back. He tells you about one thing he read over spring break (title, who or what it was about, one thing that happened). Then he names one thing he remembers from each of Lessons 11 to 14."),
 (3, "Warm-up: his Lesson 14 misses first", "Class slide 2. Volume after two weeks away: 8 by 7 by 5, the missing height of a 270-cubic-inch box, and steps made of two prisms."),
 (2, "What the Checkpoint checks", "Class slide 3. Four weeks, eight skills, plus two-skill questions. He names his strongest and shakiest week; write the shakiest on the whiteboard."),
 (3, "Word Power", "Class slide 4. Seven review words. He writes one on the front of each index card."),
 (4, "MATH (23 min) · Week 16: dividing with unit fractions", "Class slides 5–6. How much in each share (1/4 ÷ 3 = 1/12) and how many fit (5 ÷ 1/3 = 15), each checked by multiplying; then divide and convert (1/2 hour ÷ 5 = 6 minutes). Then 1/6 ÷ 2, 4 ÷ 1/5 and the 24 bags with 9 sold."),
 (4, "Week 17: dividing decimals", "Class slides 7–8. 9.36 ÷ 4 = 2.34 by place value, the placeholder zero (0.45 ÷ 9), writing a zero to keep going (6.6 ÷ 4), and ÷ 100. Then 8.52 ÷ 6, 0.72 ÷ 8 and 37.4 ÷ 100."),
 (4, "Week 18: lines and angles", "Class slides 9–10. Acute, right, obtuse, straight; missing angle = whole − known parts with 90°, 180° and 360°; parallel and perpendicular; a fraction of a full turn. Then 180 − 131, 360 − 145 − 125, and 1/3 of a turn."),
 (3, "Week 19: volume", "Class slides 11–12. The formulas, base-divide-check, split-find-add, and how many fit. Then the 10 by 4 by 4 space with 2-foot crates and the room with 85 cubic feet of shelves."),
 (5, "Two skills at once", "Class slides 13–14. 3.6 kg ÷ 8 in grams, a 20-cubic-foot bin into 1/2-cubic-foot boxes, and 6 paths around a fountain. He leads 4.2 L ÷ 6 in milliliters, the 24-cubic-foot crate into 1/3-cubic-foot boxes, and the 10-spoke wheel."),
 (3, "Find the mistake", "Class slide 15. 8 ÷ 1/4 = 2, 0.48 ÷ 6 = 0.8, 90 − 70 on a straight line, and 12 × 5 + 3. He names the week and proves each one with a check."),
 (2, "READING (25 min) · Four skills", "Class slide 16. One question to ask for each week's reading skill. He says each question back."),
 (4, "Week 16: word parts and context clues", "Class slide 17. He reads Noor's notebook aloud and circles the clue words. Tele means far, the example clue for extensive, and the opposite of jittery."),
 (4, "Week 17: a new scene", "Class slide 18. He reads the scene aloud with you, one part each, and reads the stage directions in a different voice. What Teo's direction reveals, the name for words in parentheses, and script to story."),
 (5, "Weeks 18 and 19: a letter and a fable", "Class slide 19. Highlight the claim in one color and the evidence in the other. The evidence, the counterclaim, then the theme and the best summary of the fable."),
 (3, "Sort the parts of an argument", "Class slide 20. Eight cards into claim, reason, evidence, counterclaim, rebuttal. He says the clue before each tap."),
 (3, "Words from memory", "Class slide 21. Placeholder, perpendicular and rebuttal typed with no peeking."),
 (4, "Wrap-up + task list", "Class slide 22. The Checkpoint game plan. Open the course page and read the task list together; the Checkpoint is Monday."),
]
assert sum(r[0] for r in ROWS[:10]) == 35

teach = [
 {"type": "hello", "title": "Welcome Back: Unit 4 Review",
  "text": "Welcome back from spring break! <b>First:</b> tell me about one thing you read over the break. <b>Then:</b> we review every Unit 4 skill: dividing with unit fractions, dividing decimals, lines and angles, and volume, plus four reading skills. There are no new skills today. By the end of the lesson you will know exactly what the <b>Unit 4 Checkpoint</b> asks, and how to get 85 or more.",
  "visual": {"kind": "emoji", "text": "🍎🍍📐🍑"},
  "notes": N("Before class: check his Lesson 14 Show What You Know score (Formspree) and his Pathways Week 19 Math and Reading scores, and note what he missed. It has been two weeks since Lesson 14 (no lesson on March 17, spring break). Set out the whiteboard and marker, the bag of 24 small cubes, grid paper, 7 index cards, two highlighters, pencil and paper. The welcome, the warm-up, the plan and the words run 9:30–9:42; the math review runs 9:42–10:05; reading runs 10:05–10:30.",
             "Welcome back! Two weeks is a long time, so today is all review. Nothing new. We are getting every skill right on the FIRST try.",
             "What did you read over the break? Who or what was it about, and what is one thing that happened?",
             "Any real answer. If he gives a string of events, ask for the two most important ones in order: that is a summary, the Week 19 skill. If he did not read, do not make it a problem; ask what he did and move on.")},
 {"type": "learn", "kick": "The plan", "title": "What the Checkpoint checks", "text": "The Unit 4 Checkpoint has one math skill and one reading skill from each week, plus questions that use two skills at once.",
  "visual": big("4 weeks · 8 skills", "Weeks 16, 17, 18 and 19"),
  "steps": steps("<b>Week 16:</b> dividing with unit fractions (Apple Harvest in the Blue Ridge) · <b>word parts and context clues</b> (The Storm Watchers of Norman).",
                 "<b>Week 17:</b> dividing decimals (Market Morning in Honolulu) · <b>reading drama</b> (Frost Watch).",
                 "<b>Week 18:</b> lines, rays and angles (The Capital Street Survey) · <b>opinion and argument</b> (the lot on Linden Street).",
                 "<b>Week 19:</b> volume of rectangular prisms (The Peach Packing House) · <b>theme and summarizing</b> (Softer Than the Wind).",
                 "<b>Two skills at once:</b> divide and then convert, volume and then fractions, a full turn split into equal parts. These are worth the most points!"),
  "tip": "On the Checkpoint you get only 2 tries, and only a first-try answer earns points. Work every math problem on paper before you type.",
  "notes": N("Point to the four Pathways weeks on the course page as you read each step.", "There are no new skills today. Everything here is something you have already learned.", "Which week do you feel strongest in? Which one feels shakiest?", "Write his shakiest week on the whiteboard and spend an extra minute there. After two weeks off, many students name dividing decimals or unit fractions.")},
 {"type": "tap", "kick": "Warm-up", "title": "Lesson 14 first", "text": "Volume, after two weeks away. Paper first, then type.",
  "items": [lwh("A peach bin is <b>8 feet</b> long, <b>7 feet</b> wide and <b>5 feet</b> tall. What is its volume in cubic feet?", 8, 7, 5, "feet", "Lesson 14 skill: "),
            missing("A box holds <b>270 cubic inches</b>. It is <b>9 inches</b> long and <b>6 inches</b> wide. How tall is it? Type the number of inches.", 270, 9, 6, "inches", "Lesson 14 skill: "),
            comp("Dock steps are made of two prisms. Prism A is 6 feet by 5 feet by 2 feet. Prism B is 3 feet by 5 feet by 4 feet. What is the total volume in cubic feet?", (6, 5, 2), (3, 5, 4), "feet", "Lesson 14 skill: ")],
  "notes": N("He answers out loud, writes on paper, then types. If his Lesson 14 score was under 85, build one layer with the cubes first (3 by 2, then 4 layers) and have him say “one layer, then how many layers.”",
             "Volume is the newest skill, so it comes first. We will see it again in the Week 19 review.", "What are the three steps for a missing measurement?", "Base, divide, check. And for a composite figure: split, find, add. If these are quick and right, give Week 19 less time later and give the minute to his shakiest week.")},
 {"type": "vocab", "kick": "Word Power", "title": "Seven words for review day", "text": "Tap each card to flip it. Read the word, the meaning and the example out loud.", "words": WORDS,
  "notes": N("He reads each card aloud, then covers it and says the meaning in his own words. Hand him the 7 index cards: he writes one word on the front of each and finishes the backs at home on Friday.", "Three math words and four reading words. The Checkpoint asks him to TYPE several of these.", "Which comes first in a letter, the counterclaim or the rebuttal?", "The counterclaim (the other side), then the rebuttal that answers it. Have him spell perpendicular and rebuttal out loud.")},
 {"type": "learn", "kick": "Week 16", "title": "Two kinds of division with unit fractions", "text": "Silas's orchard skill. Ask first: is it <b>how much in each share</b>, or <b>how many fit</b>?",
  "visual": big("1/4 ÷ 3 = 1/12 &nbsp;·&nbsp; 5 ÷ 1/3 = 15", "a share gets smaller · a count gets bigger"),
  "steps": steps("<b>How much in each share?</b> Ms. Dunbar shares 1/4 of a pie among 3 pickers. Keep the 1 and multiply the denominator: 4 × 3 = 12. <b>1/4 ÷ 3 = 1/12</b> of the pie each.",
                 "<b>Check with multiplication:</b> 1/12 × 3 = 3/12 = 1/4. ✔ And 1/12 is smaller than 1/4, so it makes sense.",
                 "<b>How many fit?</b> Mr. Barrera packs 5 pounds of apple chips into 1/3-pound bags. Each pound holds 3 bags: 5 × 3 = 15. <b>5 ÷ 1/3 = 15 bags</b>. Check: 15 × 1/3 = 15/3 = 5. ✔",
                 "<b>Order matters.</b> 1/3 ÷ 5 = 1/15, but 5 ÷ 1/3 = 15. Start with what you HAVE.",
                 "<b>Divide, then keep going.</b> Silas has 1/2 hour to wash 5 bins. 1/2 ÷ 5 = 1/10 hour. 1/10 of 60 minutes is 60 ÷ 10 = <b>6 minutes</b> for each bin."),
  "tip": "Sharing a unit fraction makes a smaller fraction. Counting how many fit makes a bigger whole number.",
  "notes": N("On the whiteboard he draws a tape diagram for 1/4 ÷ 3 (a bar in fourths, one fourth cut in 3) and a number line from 0 to 5 with jumps of 1/3 for the first whole only.", ask="Without working it out: is 6 ÷ 1/2 bigger or smaller than 6? Why?", listen="Bigger: 12, because there are 2 halves in every whole. “Dividing always makes it smaller” is the mistake to listen for.")},
 {"type": "tap", "kick": "Your turn", "title": "Week 16 on paper", "text": "Share or fit? Write the equation, then check by multiplying.",
  "items": [share("Grandma Lucinda splits 1/6 of a crate of apples equally into 2 baskets. What fraction of the crate is in each basket?", 6, 2),
            howmany("The orchard trail is <b>4 miles</b> long, with a marker every <b>1/5 mile</b>. How many 1/5-mile sections is that? <b>4 ÷ 1/5 = ____</b>", 4, 5, "", unit=" sections"),
            howmany("Mr. Barrera packs <b>6 pounds</b> of apple chips into <b>1/4-pound</b> bags. He sells <b>9 bags</b> before lunch. How many bags are left?", 6, 4, "", minus=9, unit=" bags")],
  "notes": N("Hands off. He says “share” or “fit” before each one and writes the check.", ask="For the apple chips, what did you find first?", listen="24 bags (6 ÷ 1/4), then 24 − 9 = 15. Watch for 1/3 on the first one (6 ÷ 2) and for stopping at 24.")},
 {"type": "learn", "kick": "Week 17", "title": "Divide decimals: line up the point", "text": "Leilani's market skill. Divide like whole numbers, and put the decimal point in the quotient straight above the one in the dividend.",
  "visual": big("9.36 ÷ 4 = 2.34", "check: 2.34 × 4 = 9.36"),
  "steps": steps("<b>Estimate.</b> 9.36 is a little more than 8, and 8 ÷ 4 = 2. The answer should be a little more than 2.",
                 "<b>Divide place by place.</b> 9 ones ÷ 4 = 2 ones, 1 left over. 13 tenths ÷ 4 = 3 tenths, 1 left over. 16 hundredths ÷ 4 = 4 hundredths. <b>2.34</b>. Check: 2.34 × 4 = 9.36. ✔",
                 "<b>Placeholder zero.</b> 0.45 ÷ 9: 45 hundredths ÷ 9 = 5 hundredths = <b>0.05</b>, not 0.5. Check: 0.05 × 9 = 0.45. ✔",
                 "<b>Write a zero to keep going.</b> 6.6 ÷ 4 gives 1.6 with 2 tenths left over. Write 6.6 as 6.60: 20 hundredths ÷ 4 = 5 hundredths. <b>1.65</b>. Never stop with a remainder.",
                 "<b>÷ 10, 100, 1,000.</b> Every digit moves 1, 2 or 3 places to the right. 82.5 ÷ 100 = <b>0.825</b>. That is how grams become kilograms: 750 g = 0.75 kg."),
  "tip": "Estimate first. Line up the point. Check by multiplying back.",
  "notes": N("He works 9.36 ÷ 4 on grid paper, one digit in each square, so the decimal points line up in one column.", ask="How do you know 0.45 ÷ 9 is not 0.5?", listen="Check: 0.5 × 9 = 4.5, not 0.45. Or: 45 hundredths ÷ 9 is 5 hundredths, and hundredths are two places after the point.")},
 {"type": "tap", "kick": "Your turn", "title": "Week 17 on paper", "text": "Estimate. Divide on grid paper. Check by multiplying.",
  "items": [dec("8.52", 6), dec("0.72", 8), F("Week 17. <b>37.4 ÷ 100 = ____</b>", ["0.374", ".374"], "Dividing by 100 moves every digit 2 places to the right: 37.4 → <b>0.374</b>.", "100 has two zeros, so every digit moves two places to the right.", "It is less than 1.", DEC)],
  "notes": N("Hands off. He writes the estimate before each long division.", ask="Where does the 9 go in 0.72 ÷ 8? Why?", listen="In the hundredths place: 72 hundredths ÷ 8 = 9 hundredths = 0.09. Watch for 0.9 and for 3.74 (one place instead of two).")},
 {"type": "learn", "kick": "Week 18", "title": "Angles: whole minus the parts you know", "text": "Imani's street survey skill. Know the three wholes by heart.",
  "visual": big("90° · 180° · 360°", "square corner · straight line · full turn"),
  "steps": steps("<b>Kinds of angles.</b> Acute: less than 90°. Right: exactly 90°. Obtuse: between 90° and 180°. Straight: 180°.",
                 "<b>Missing angle = whole − known parts.</b> Two angles on a straight line, and one is 115°: 180 − 115 = <b>65°</b>.",
                 "<b>Around a point.</b> Three angles fill the whole turn. Two are 160° and 110°: 160 + 110 = 270, and 360 − 270 = <b>90°</b>.",
                 "<b>Lines.</b> Parallel lines never meet. <b>Perpendicular</b> lines cross at right angles. A ray has one endpoint and goes on forever in one direction.",
                 "<b>Angles as turns.</b> A full turn is 360°. A 1/4 turn is 360 ÷ 4 = 90°. A 1/6 turn is 360 ÷ 6 = <b>60°</b>."),
  "tip": "Ask first: is the whole a square corner (90°), a straight line (180°) or a full turn (360°)?",
  "notes": N("He stands up and turns: a 1/4 turn, a 1/2 turn, a full turn, saying the degrees each time. On the whiteboard he sketches a straight line with a ray and labels 115° and the missing angle.", ask="A right angle is split into two parts. One is 40°. What is the other, and which whole did you use?", listen="50°, from 90. Choosing the wrong whole (180 or 360) is the main mistake.")},
 {"type": "tap", "kick": "Your turn", "title": "Week 18 on paper", "text": "Name the whole first: 90°, 180° or 360°.",
  "items": [angle("A diagonal avenue meets a straight street. The two angles on one side of the street sit on a straight line. One is <b>131°</b>. The other is ____ degrees.", 180, [131]),
            angle("Three paths meet at a statue and make three angles all the way around it. Two of the angles are <b>145°</b> and <b>125°</b>. The third angle is ____ degrees.", 360, [145, 125]),
            F("Week 18. A cyclist makes <b>1/3 of a full turn</b>. How many degrees is that?", "120", "A full turn is 360°. 360 ÷ 3 = <b>120°</b>.", "Find 1/3 of 360: divide 360 by 3.", "360 ÷ 3.", NUM)],
  "notes": N("Hands off. He writes the whole (180 or 360) before he subtracts.", ask="Is 131° acute, right or obtuse? What about the 49° angle next to it?", listen="131° is obtuse and 49° is acute. Watch for 229 (360 − 131) on the first one.")},
 {"type": "learn", "kick": "Week 19", "title": "Volume: multiply all three", "text": "Makena's packing house skill. You just warmed up with it, so this one is quick.",
  "visual": big("V = l × w × h &nbsp;·&nbsp; V = B × h", "cubic units"),
  "steps": steps("<b>The formulas.</b> V = l × w × h, or V = B × h (the area of the base × the height). The answer is in <b>cubic</b> units.",
                 "<b>Missing measurement: base, divide, check.</b> 270 cubic inches, 9 long, 6 wide: 9 × 6 = 54, and 270 ÷ 54 = 5 inches tall.",
                 "<b>Composite figure: split, find, add.</b> 60 + 60 = 120 cubic feet. Add the volumes. Never multiply them.",
                 "<b>How many fit?</b> One direction at a time. A space 8 by 4 by 4 feet holds 2-foot crates 4 long, 2 wide and 2 tall: 4 × 2 × 2 = <b>16 crates</b>.",
                 "<b>Read the question twice.</b> A volume, a missing measurement, a number of boxes, or what is LEFT?"),
  "tip": "A 2-foot crate takes up 2 × 2 × 2 = 8 cubic feet, not 2.",
  "notes": N("If the warm-up was shaky, rebuild a 4 by 2 by 2 box with 16 cubes and let each cube stand for one crate.", ask="Why can't you divide the volume of the space by 2 to count 2-foot crates?", listen="Each crate is 2 feet in every direction, so it fills 8 cubic feet. 8 × 4 × 4 = 128, and 128 ÷ 8 = 16.")},
 {"type": "tap", "kick": "Your turn", "title": "Week 19 on paper", "text": "Underline what the question asks for.",
  "items": [fit("A space in the truck is <b>10 feet</b> long, <b>4 feet</b> wide and <b>4 feet</b> tall. How many crates with <b>2-foot</b> edges fit?", 10, 4, 4, 2),
            left("A cold room is <b>12 feet</b> long, <b>8 feet</b> wide and <b>10 feet</b> tall. Metal shelves take up <b>85 cubic feet</b>. How many cubic feet are left for peach boxes?", 12, 8, 10, 85)],
  "notes": N("Hands off. Two problems only.", listen="20 crates and 875 cubic feet. Watch for 80 (160 ÷ 2) and for 960 typed without subtracting the shelves.")},
 {"type": "learn", "kick": "Two skills at once", "title": "Divide, then keep going", "text": "The Checkpoint's biggest questions use two weeks at once. Slow down and do one step at a time.",
  "visual": big("3.6 kg ÷ 8 = 0.45 kg = 450 g", "divide, then convert"),
  "steps": steps("<b>Divide, then convert.</b> Tutu Mahina splits 3.6 kilograms of macadamia nuts equally into 8 bags. How many GRAMS are in each bag? Step 1: 3.6 ÷ 8 = 0.45 kilogram. Step 2: 0.45 × 1,000 = <b>450 grams</b>.",
                 "<b>Volume, then “how many fit.”</b> A bin is 5 feet by 2 feet by 2 feet. Step 1: 5 × 2 × 2 = 20 cubic feet. Each small box holds 1/2 cubic foot. Step 2: 20 ÷ 1/2 = 20 × 2 = <b>40 boxes</b>.",
                 "<b>A full turn in equal parts.</b> 6 paths leave a fountain, evenly spaced all the way around. 360 ÷ 6 = <b>60°</b> between two paths that are next to each other.",
                 "<b>Skip one.</b> The angle between two paths with exactly one path between them is two of those gaps: 60 + 60 = <b>120°</b>.",
                 "<b>Read the question again after step 1.</b> Does it want a different unit, a count, or what is left?"),
  "tip": "After step 1, read the question again. You are usually not done.",
  "notes": N("He underlines GRAMS, boxes and “one path between them” before he starts each one. For the fountain he draws 6 spokes on the whiteboard.", "Pathways calls these Putting Skills Together and the Boss Challenge. Each one is two small problems you already know.", "In the bin problem, why do we multiply by 2 in step 2?", "Dividing by 1/2 asks how many halves fit, and every cubic foot holds 2 half-cubic-foot boxes.")},
 {"type": "tap", "kick": "You lead", "title": "Two-step problems", "text": "Underline what the question asks for. Then work it on paper.",
  "items": [metric("Mr. Haddad pours <b>4.2 liters</b> of guava juice equally into <b>6</b> pitchers. How many MILLILITERS are in each pitcher? (1 liter = 1,000 milliliters)", "4.2", 6, "liter", "milliliters"),
            volfrac("A crate is <b>6 feet</b> long, <b>2 feet</b> wide and <b>2 feet</b> tall. The peaches in it are packed into small boxes that each hold <b>1/3 cubic foot</b>. How many small boxes can be filled?", 6, 2, 2, 3),
            F("Two skills. A cart wheel has <b>10 spokes</b>, evenly spaced all the way around. What is the angle between two spokes that have exactly <b>one spoke between them</b>? Type the number of degrees.", str(360//10*2), f"Step 1: 360 ÷ 10 = {360//10}° between spokes that are next to each other. Step 2: one spoke between them means 2 gaps: {360//10} × 2 = <b>{360//10*2}°</b>.", "Two steps. Find the angle between neighbors first: 360 ÷ 10. Then count the gaps.", "360 ÷ 10 = 36.", NUM)],
  "notes": N("He leads; you only ask “what does the question want?” after his first step.", listen="700 milliliters, 72 boxes, 72°. Watch for 0.7 (stopped before converting), 8 boxes (24 ÷ 3) and 36° (one gap).")},
 {"type": "tap", "kick": "Find the mistake", "title": "Be the checker: one from each week", "text": "Each one has a mistake. Find it.",
  "items": [
   M("Week 16. Rafael says <b>8 ÷ 1/4 = 2</b>, because 8 ÷ 4 = 2. What went wrong?", "He divided by 4 instead of 1/4. Each whole has 4 fourths, so 8 ÷ 1/4 = 32.",
     [("Nothing. 8 ÷ 1/4 = 2.", "Check it: 2 × 1/4 = 2/4, not 8."), ("He should get 1/32, because 1 ÷ (8 × 4) = 1/32.", "1/32 is the answer to 1/4 ÷ 8: one fourth shared 8 ways. Here 8 wholes are being cut into fourths."), ("He should get 8 1/4, because you add the 1/4.", "Dividing is not adding. Count how many fourths fit in 8 wholes.")], 2,
     "How many fourths fit in 8 wholes? 8 × 4 = <b>32</b>. Check: 32 × 1/4 = 32/4 = 8. ✔"),
   M("Week 17. Kiana says <b>0.48 ÷ 6 = 0.8</b>. What went wrong?", "She left out the placeholder zero. 48 hundredths ÷ 6 = 8 hundredths = 0.08.",
     [("Nothing. 0.48 ÷ 6 = 0.8.", "Check it: 0.8 × 6 = 4.8, not 0.48."), ("The answer should be 8, because 48 ÷ 6 = 8.", "0.48 is less than 1, so a share of it cannot be 8."), ("She should multiply instead: 0.48 × 6 = 2.88.", "The problem is division. Her digits are right, but the 8 is in the wrong place.")], 0,
     "48 hundredths ÷ 6 = 8 hundredths, and hundredths are two places after the point: <b>0.08</b>. Check: 0.08 × 6 = 0.48. ✔"),
   M("Week 18. Two angles sit on a straight line. One is 70°. Imani says the other is <b>20°</b>, because 90 − 70 = 20. What went wrong?", "She used the wrong whole. A straight line is 180°, so the other angle is 180 − 70 = 110°.",
     [("Nothing. 20° is correct.", "70 + 20 = 90, which makes a square corner, not a straight line."), ("She should add: 90 + 70 = 160°.", "A missing angle is the whole minus the part you know, and the whole here is 180°."), ("She should use 360 − 70 = 290°.", "360° is a full turn around a point. A straight line is 180°.")], 3,
     "The whole is a straight line: 180°. 180 − 70 = <b>110°</b>. Check: 70 + 110 = 180. ✔"),
   M("Week 19. A box has a base that is 12 inches by 5 inches, and it is 3 inches tall. Mateo writes <b>12 × 5 + 3 = 63 cubic inches</b>. What should he fix?", "Multiply by the height too: 12 × 5 × 3 = 180 cubic inches.",
     [("Add all three: 12 + 5 + 3 = 20 cubic inches.", "Volume multiplies all three measurements."), ("Divide by the height: 60 ÷ 3 = 20 cubic inches.", "Dividing finds a missing measurement. Here all three are known."), ("Nothing. 63 cubic inches is correct.", "The base, 60, is one layer. There are 3 layers, so multiply by 3.")], 1,
     f"The base is 12 × 5 = 60 square inches: one layer. Three layers: 60 × 3 = <b>{12*5*3} cubic inches</b>.")],
  "notes": N("He names the week for each mistake and proves it with a check: multiply back for the divisions, add back for the angle, layers for the volume.", "Each of these is the number one mistake for its week.", "Which of these four mistakes do you think is the easiest to make? How will you catch it on the Checkpoint?", "Any honest answer with a check attached: “I will multiply back,” “I will say the whole first.”")},
 {"type": "learn", "kick": "Reading", "title": "Four reading skills, four questions", "text": "For each reading skill, there is one question to ask yourself.",
  "visual": big("parts · stage · proof · message", "one question for each week"),
  "steps": steps("<b>Week 16, word parts and context clues:</b> What do the <b>parts</b> of the word mean, and what clue is in the words around it? (A definition, a synonym, an antonym, an example, or an inference.)",
                 "<b>Week 17, drama:</b> What do the line AND the <b>stage direction</b> show about this character? There is no narrator in a play.",
                 "<b>Week 18, argument:</b> What is the claim, and is the support a fact that can be <b>checked</b>? The counterclaim is the other side. The rebuttal answers it.",
                 "<b>Week 19, theme and summary:</b> What is the <b>message</b> about life, in a full sentence? A summary tells what happens. A theme tells what it means.",
                 "<b>For every reading question:</b> go back to the text and put your finger on the proof."),
  "tip": "Read every choice before you pick. The wrong ones are sneaky.",
  "notes": N("Write the four words on the whiteboard: parts, stage, proof, message. He says the question for each one back to you.", ask="In a play, how do you learn what a character is feeling if there is no narrator?", listen="From what the character says (the dialogue) and from the stage directions in parentheses.")},
 {"type": "tap", "kick": "Read", "title": "Week 16 skill: Noor's notebook", "text": "Read it out loud. Circle the clue words near each bold word.", "visual": passage(LOG),
  "items": [
   F("<b>telescope</b> = tele + scope (a tool for looking). Wyatt uses it to see the FAR end of the valley. The Greek root <b>tele</b> means ________.", ["far", "far away", "distant", "far off"], "<b>Tele</b> means far: a telescope lets you see far, and a telephone carries sound far.", "Read sentence 1 again. Where is Wyatt looking?", "It is the opposite of near."),
   M("In sentence 2, which kind of context clue helps you figure out <b>extensive</b>?", "An example clue: the list of fences, sheds and three bridges",
     [("An antonym clue: a word that means the opposite", "No opposite is given in sentence 2."), ("A definition clue: the meaning right after a comma", "The sentence does not define the word. It lists what was broken."), ("There is no clue in the sentence.", "Look after the colon: three things are listed.")], 1,
     "The list after the colon gives examples of the damage. So much was broken that <b>extensive</b> must mean large and widespread."),
   F("In sentence 4, <b>jittery</b> is contrasted with its opposite: “Noor was ____, but Wyatt was still jittery.” Type the word that is the antonym clue.", ["calm"], "The word <b>but</b> signals a contrast. Noor was <b>calm</b>, so jittery means nervous and jumpy.", "Look for the word but. What was Noor?", "It starts with c-a.")],
  "notes": N("He reads aloud and circles far, the list after the colon, carried, and calm.", ask="Transport is trans (across) plus port. What do you think port means? What clue in sentence 3 helps?", listen="Port means carry: “the cousins carried them up the hill.” A portable radio can be carried, too.")},
 {"type": "tap", "kick": "Read", "title": "Week 17 skill: a new scene", "text": "Read the scene out loud. Read the stage directions in a different voice.", "visual": passage(SCENE),
  "items": [
   M("What do Teo's line and his stage direction <b>(rubbing his eyes)</b> reveal about him?", "He is worn out, but he does not want to admit it.",
     [("He is wide awake and ready to work all night.", "That is what he SAYS. The stage direction shows something different."), ("He is angry at Paloma for counting the crates.", "Nothing in his line or his direction shows anger."), ("He is crying because the berries froze.", "The crates are full: the berries were saved. Rubbing his eyes shows he is sleepy.")], 3,
     "He SAYS he is not tired, but the stage direction shows him rubbing his eyes. In a play, what a character does can tell more than what he says."),
   F("<b>(draping a blanket over his shoulders)</b> is not spoken out loud. Words like these are called stage ________.", ["directions", "direction", "stage directions"], "They are stage <b>directions</b>: they tell the actor what to do.", "They direct the actors.", "It starts with d-i-r."),
   M("Which story sentence turns Paloma's line into prose correctly?", "Paloma held up her notebook and said, “Two hundred and twelve crates.”",
     [("PALOMA: “Two hundred and twelve crates,” she said.", "A story sentence drops the NAME and colon. That format belongs to a script."), ("Paloma held up her notebook and said, Two hundred and twelve crates.", "A story needs quotation marks around the spoken words."), ("Paloma said, “(holding up her notebook) Two hundred and twelve crates.”", "The stage direction is not spoken, so it cannot go inside the quotation marks.")], 0,
     "A script uses NAME + colon and no quotation marks. A story uses a tag, a comma and quotation marks, and the stage direction becomes part of the sentence.")],
  "notes": N("Read the scene together, one part each; he reads the stage directions in a flat “narrator” voice so he hears the difference.", ask="What does Mr. Pryor's stage direction (looking at his boots) tell you about how he feels giving praise?", listen="He is shy or uncomfortable saying something kind. His words are short, and he does not look at anyone.")},
 {"type": "tap", "kick": "Read", "title": "Week 18 and 19 skills: a letter and a fable", "text": "Read both. Highlight the claim in one color and the evidence in the other.", "visual": passage(LETTER + "<br><br>" + DOG),
  "items": [
   M("In the letter, which sentence is <b>EVIDENCE</b>: a fact that can be checked?", "In June, I counted 23 people who came to the locked gate after five.",
     [("The garden gate should stay open until eight o'clock on summer evenings.", "That is the claim: the writer's main opinion."), ("Gardens are the nicest places on earth.", "That is an opinion. Nobody can check it."), ("Some people say a later closing time will bring noise.", "That is the counterclaim: the other side's opinion.")], 2,
     "A count of 23 people in June is a fact someone could check. It proves the reason that neighbors cannot visit before five."),
   F("Type one word: “Some people say a later closing time will bring noise” tells the other side's opinion. It is the ________.", ["counterclaim", "counter claim", "counter-claim", "the counterclaim"], "The other side's opinion is the <b>counterclaim</b>. The next sentence, which starts with However, is the rebuttal.", "It is the claim of the other side.", "It starts with c-o-u-n-t-e-r."),
   M("Which sentence states a <b>theme</b> of The Dog and His Reflection?", "Being greedy can cost you what you already have.",
     [("A dog and a bone", "That is the topic, in a few words."), ("The Dog dropped his bone into the stream.", "That is an event from the fable."), ("Do not look into the water.", "That is a command, and it misses the message about greed.")], 1,
     "The Dog has a bone, wants a bigger one, and ends up with none. The message is about greed: <b>grab for more, and you may lose what you have</b>."),
   M("Which is the <b>best summary</b> of The Dog and His Reflection?", "A dog carrying a bone sees his reflection and thinks it is another dog with a bigger bone. When he snaps at it, he drops his own bone and loses it.",
     [("I think the Dog was silly, and this fable is my favorite.", "Those are opinions. A summary leaves them out."), ("A Dog trots across a bridge. The water is in a stream.", "It lists small details and leaves out the problem and the ending."), ("Two dogs fight over a bone on a bridge until both bones fall in.", "There is only one dog. A summary never changes the events.")], 0,
     "Main character, problem and ending, in order, in new words, with no opinions.")],
  "notes": N("He highlights the claim (sentence 1 of the letter) and the evidence (the count of 23). Then he reads the fable and says its topic in two words before he answers.", ask="Which sentence in the letter is the rebuttal? How do you know?", listen="“However, the garden's own rules already ban music and loud games.” It answers the counterclaim, and it starts with However.")},
 {"type": "sort", "kick": "Week 18", "title": "Sort the parts of an argument", "text": "The topic is <b>a reading break after lunch</b>. Tap a card, then tap its job.",
  "buckets": ["Claim", "Reason", "Evidence", "Counterclaim", "Rebuttal"],
  "items": [
   {"text": "Every class should have a ten-minute reading break after lunch.", "b": 0, "why": "It is the writer's main opinion: the claim.", "hint": "Which card says what the writer wants?"},
   {"text": "First, a quiet break helps students calm down and focus.", "b": 1, "why": "It tells WHY the writer believes the claim.", "hint": "Does it tell why?"},
   {"text": "In Room 12, students finished 18 more books this year after the break began.", "b": 2, "why": "A number that can be checked: evidence.", "hint": "Could someone check this fact?"},
   {"text": "Some teachers say there is no time for a break.", "b": 3, "why": "It gives the other side's opinion.", "hint": "Whose opinion is this?"},
   {"text": "However, ten minutes is less time than classes lose settling down after lunch.", "b": 4, "why": "It answers the other side. However is the clue.", "hint": "However is a clue."},
   {"text": "Second, it gives every student time to read a book they chose.", "b": 1, "why": "Another WHY: a second reason.", "hint": "Second is a clue."},
   {"text": "A school survey found that 4 out of 5 students wanted more reading time.", "b": 2, "why": "A survey result can be checked: evidence.", "hint": "Is it a fact with a number?"},
   {"text": "Some people say students will just talk instead of reading.", "b": 3, "why": "The other side again: a counterclaim.", "hint": "Some people say is a clue."}],
  "done": "Claim = the main opinion. Reasons tell why. Evidence can be checked. The counterclaim is the other side, and the rebuttal answers it.",
  "notes": N("He says the clue word or the reason before each tap.", ask="What is the difference between a reason and evidence?", listen="A reason tells why the writer believes the claim. Evidence is the fact, number or example that proves the reason and can be checked.")},
 {"type": "tap", "kick": "Exit ticket", "title": "Words from memory", "text": "No peeking. Type the word.",
  "items": [
   F("In 0.45 ÷ 9 = 0.05, the 0 in the tenths place keeps the 5 in the hundredths place. That 0 is called a ________ zero.", ["placeholder", "place holder", "placeholder zero"], "It is a <b>placeholder</b> zero.", "It holds a place.", "It starts with p-l-a-c-e."),
   F("Two streets that cross at right angles are ________.", ["perpendicular"], "They are <b>perpendicular</b>.", "Not parallel. Parallel lines never meet.", "It starts with p-e-r-p."),
   F("In an argument, the sentence that answers the other side, often starting with However, is the ________.", ["rebuttal", "the rebuttal"], "It is the <b>rebuttal</b>.", "It answers the counterclaim.", "It starts with r-e-b.")],
  "notes": N("No peeking at the vocab slide. A missed word is said three times, spelled out loud, then typed again.", listen="Spelling counts on the Checkpoint: p-e-r-p-e-n-d-i-c-u-l-a-r, r-e-b-u-t-t-a-l (two t's).")},
 {"type": "learn", "kick": "Wrap-up", "title": "Your Checkpoint game plan", "text": "You reviewed all eight Unit 4 skills.",
  "steps": steps("<b>Before you start:</b> print the Pre/Post sheet and do page 1. Have paper, a pencil and grid paper next to you.",
                 "<b>Math:</b> work every problem on paper. Check divisions by multiplying back. Say the whole (90°, 180° or 360°) before you subtract. Multiply all three for volume.",
                 "<b>Two-step problems:</b> after step 1, read the question again. A different unit? A count? What is left?",
                 "<b>Reading:</b> go back to the text and find the proof. Read every choice. Check the spelling of every word you type."),
  "tip": "Only your first try earns points. Slow is fast.",
  "notes": N("Open the course page together and read this week's task list, one day at a time. The Checkpoint is on Monday, after the after-class lesson, the Practice set and both Packet pages.",
             "Tonight: the after-class lesson and Show What You Know. Thursday: Practice. Friday: Packet page 1 and your index cards. Saturday: Packet page 2. Sunday: Practice again. Monday: the Unit 4 Checkpoint. Tuesday: only if you need a retake.",
             "Tell me one check you will use on the Checkpoint for each math week.", "Week 16: multiply back. Week 17: estimate and multiply back. Week 18: add the angles back to the whole. Week 19: multiply back or count layers.")},
]

# ---------------- after-class lesson ----------------
SET1 = [share("Ms. Dunbar has 1/3 of a pan of apple crisp left. She cuts it into 4 equal pieces. What fraction of the WHOLE pan is each piece?", 3, 4),
        howmany("Mr. Barrera packs <b>5 pounds</b> of apple chips into <b>1/4-pound</b> bags. He sells <b>6 bags</b>. How many bags are left?", 5, 4, "", minus=6, unit=" bags"),
        dec("7.56", 4), angle("Two angles sit on a straight line. One is <b>138°</b>. The other is ____ degrees.", 180, [138]),
        comp("A loading step is made of two prisms. Prism A is 9 feet by 5 feet by 2 feet. Prism B is 4 feet by 5 feet by 3 feet. What is the total volume in cubic feet?", (9, 5, 2), (4, 5, 3), "feet"),
        metric("Tutu Mahina splits <b>5.4 kilograms</b> of mangoes equally into <b>9</b> bags. How many GRAMS are in each bag? (1 kilogram = 1,000 grams)", "5.4", 9, "kilogram", "grams"),
        F("Week 16. <b>Thermometer</b> = therm + meter (measure). A <b>thermos</b> keeps soup hot. The Greek root <b>therm</b> means ________.", ["heat", "hot", "warm", "warmth"], "<b>Therm</b> means heat: a thermometer measures heat, and a thermos holds heat in.", "What does a thermos do for soup?", "It starts with h."),
        M("What do Teo's line and stage directions reveal?", "He has been eating the berries and is trying to hide it.",
          [("He does not like strawberries.", "He grabs a basket, and he has juice on his chin."), ("He is angry at Paloma for making the sign.", "Nothing in his line or directions shows anger."), ("He wants to sell every basket by himself.", "He grabs the basket to eat, not to sell.")], 1,
          "He SAYS he was not going to eat them, but he grabbed a basket, and Paloma sees juice on his chin. His actions give him away.", S1),
        M("Which sentence is an <b>OPINION</b> that cannot be checked?", "Water is the best drink in the world.",
          [("After P.E. last Tuesday, 31 students stood in line for the only fountain.", "That is a count someone could check: evidence."), ("However, the parent club has offered to pay for it.", "That is a fact that can be checked, and it is the rebuttal."), ("Some people say a new fountain costs too much.", "That reports the other side: the counterclaim. You could check that people say it.")], 3,
          "“Best” is a judgment nobody can measure or check. It is an opinion, so it is weak support.", A1),
        M("Which sentence states a <b>theme</b> of the fable?", "People sometimes pretend they never wanted what they could not get.",
          [("A fox and some grapes", "That is the topic, in a few words."), ("The Fox jumped for the grapes.", "That is an event from the fable."), ("Do not eat sour grapes.", "That is a command, and the grapes were never sour.")], 0,
          "The Fox wants the grapes, fails, and then says they were sour anyway. The moral says it: it is easy to scorn what you cannot get.", T1)]
SET2 = [share("Grandma Lucinda has 1/5 of a jug of cider. She pours it equally into 3 cups. What fraction of the WHOLE jug is in each cup?", 5, 3),
        F("Week 16. Silas has <b>1/2 hour</b> to wash <b>6</b> apple bins, with the same time for each. How many MINUTES does he have for each bin? (1 hour = 60 minutes)", "5", f"Step 1, divide: 1/2 ÷ 6 = 1/12 hour. Step 2, convert: 1/12 of 60 minutes is 60 ÷ 12 = <b>{60//12} minutes</b>.", "Two steps. Divide first: 1/2 ÷ 6. Then find that fraction of 60 minutes.", "1/2 ÷ 6 = 1/12.", NUM),
        dec("0.42", 7), angle("Three angles meet at a point and fill the whole turn around it. Two of them are <b>155°</b> and <b>110°</b>. The third angle is ____ degrees.", 360, [155, 110]),
        fit("A space is <b>14 feet</b> long, <b>6 feet</b> wide and <b>4 feet</b> tall. How many crates with <b>2-foot</b> edges fit?", 14, 6, 4, 2),
        volfrac("A bin is <b>3 feet</b> long, <b>2 feet</b> wide and <b>2 feet</b> tall. Its peaches are packed into small boxes that each hold <b>1/4 cubic foot</b>. How many small boxes can be filled?", 3, 2, 2, 4),
        F("Week 16. <b>Predict</b> = pre (before) + dict. To <b>dictate</b> a note is to say it out loud for someone to write down. The Latin root <b>dict</b> means ________.", ["say", "speak", "to say", "tell", "to speak", "talk"], "<b>Dict</b> means say: to predict is to say what will happen before it happens.", "What do you do when you dictate a note?", "It starts with s."),
        M("What do Abuela Carmen's line and stage direction reveal about her?", "She stays steady and takes charge when there is trouble.",
          [("She is too frightened to decide what to do.", "The stage direction says “calmly,” and she gives a clear order."), ("She does not believe Mr. Pryor's thermometer.", "She acts on his reading right away."), ("She wants to go inside and wait until morning.", "She pulls on her gloves and says they start the water NOW.")], 2,
          "The stage direction says <b>calmly</b>, she pulls on her gloves, and her line is a clear decision. She is steady and in charge.", S2),
        M("Which sentence is the <b>REBUTTAL</b>?", "However, six lifeguards have already volunteered for the morning shift.",
          [("The town pool should open at 7:00 a.m. for lap swimmers.", "That is the claim."), ("In a sign-up last month, 64 adults asked for morning hours.", "That is evidence for the claim."), ("Some people say lifeguards will not want to work that early.", "That is the counterclaim: the other side.")], 0,
          "The rebuttal answers the counterclaim about lifeguards. <b>However</b> is the clue.", A2),
        M("Which sentence states a <b>theme</b> of the short story?", "A little practice every day works better than cramming at the last minute.",
          [("Spelling bees", "That is the topic, in two words."), ("Lena spelled every word on stage.", "That is an event from the story."), ("Study harder.", "That is a command. A theme is a statement about life.")], 3,
          "Ten minutes a night beats two hours the night before. The message is about steady practice.", T2)]
SET3 = [share("Silas has 1/2 of a pie. He shares it equally among 7 pickers. What fraction of the WHOLE pie does each picker get?", 2, 7),
        howmany("Ms. Dunbar pours <b>8 cups</b> of apple butter into jars that each hold <b>1/3 cup</b>. She gives away <b>5 jars</b>. How many jars are left?", 8, 3, "", minus=5, unit=" jars"),
        F("Week 17. A bag of <b>5</b> mangoes costs <b>$13.25</b>. What is the unit price: the cost of ONE mango?", ["2.65", "$2.65"], "Estimate: $15 ÷ 5 = $3, so a bit less. 13.25 ÷ 5 = <b>$2.65</b>. Check: 2.65 × 5 = 13.25. ✔", "Unit price = total cost ÷ the number of items. Line up the decimal point.", "1325 ÷ 5 = 265.", "Example: 2.50"),
        angle("A right angle is split into two parts by a ray. One part is <b>37°</b>. The other part is ____ degrees.", 90, [37]),
        left("A cold room is <b>20 feet</b> long, <b>10 feet</b> wide and <b>8 feet</b> tall. Cooling units take up <b>240 cubic feet</b>. How many cubic feet are left for peach boxes?", 20, 10, 8, 240),
        F("Two skills. The 12 numbers on a clock are evenly spaced all the way around. What is the smaller angle between the hour hand and the minute hand at exactly <b>4:00</b>? Type the number of degrees.", str(360//12*4), f"Step 1: 360 ÷ 12 = {360//12}° from one number to the next. Step 2: from 12 to 4 is 4 gaps: {360//12} × 4 = <b>{360//12*4}°</b>.", "Two steps. Find the angle between two numbers that are next to each other: 360 ÷ 12. Then count the gaps from 12 to 4.", "360 ÷ 12 = 30.", NUM),
        F("Week 16. A <b>portable</b> radio can go anywhere, and to <b>transport</b> tools is to move them across town. The Latin root <b>port</b> means ________.", ["carry", "to carry", "carried", "carrying"], "<b>Port</b> means carry: portable means able to be carried.", "What can you do with a portable radio that you cannot do with one bolted to the wall?", "It starts with c-a."),
        M("Which story sentence turns Abuela Carmen's line into prose correctly?", "Abuela Carmen gently closed the notebook and said, “The numbers will be there after breakfast.”",
          [("ABUELA CARMEN: “The numbers will be there after breakfast,” she said.", "A story drops the NAME and colon. That format belongs to a script."), ("Abuela Carmen gently closed the notebook and said, The numbers will be there after breakfast.", "The spoken words need quotation marks."), ("Abuela Carmen said, “(gently closing the notebook) The numbers will be there after breakfast.”", "A stage direction is not spoken, so it cannot go inside the quotation marks.")], 1,
          "A story uses a tag, a comma and quotation marks, with the end mark inside. The stage direction becomes part of the sentence.", S3),
        M("Which sentence is the <b>CLAIM</b>?", "The crosswalk on Linden Street should be repainted this spring.",
          [("The white lines have faded so much that drivers cannot see them at night.", "That is a reason: it tells why."), ("Last year, the city counted 9 near-misses at this corner.", "That is evidence: a count that can be checked."), ("Some people say new paint can wait another year.", "That is the counterclaim: the other side.")], 2,
          "The claim is the writer's main opinion: what the writer wants to happen. <b>Should</b> is a clue.", A3),
        M("Which is the <b>best summary</b> of the fable?", "A shepherd boy tricks the villagers twice by shouting that a wolf is coming. When a real wolf comes, nobody believes him, and his sheep are scattered.",
          [("I think the boy was mean, and the villagers should have helped anyway.", "Those are opinions. A summary leaves them out."), ("A boy is a shepherd. He shouts. The villagers run.", "It leaves out the trick, the real wolf and the ending."), ("A wolf chases the villagers away, and the boy saves his sheep.", "That is not what happens. A summary never changes the events.")], 0,
          "Main character, what he does, the turning point and the ending, in order, in new words, with no opinions.", T3)]
for S in (SET1, SET2, SET3): assert len(S) == 10

slides = [
 {"type": "hello", "title": "Unit 4 Review: On Your Own", "text": "In class you reviewed all of Unit 4. Now you practice each skill on your own. Keep paper, a pencil and grid paper next to you. Work every math problem on paper first.", "visual": {"kind": "emoji", "text": "🍎🍍📐🍑"}},
 {"type": "talk", "kick": "Say it", "title": "Explain it out loud", "text": "Say these to a grown-up, or say them out loud to yourself.",
  "prompts": ["Why is 1/4 ÷ 3 smaller than 1/4, but 5 ÷ 1/3 is bigger than 5?", "How do you know 0.45 ÷ 9 is 0.05 and not 0.5?", "What are the three wholes for missing angles, and what are the three steps for a missing measurement in a box?"],
  "starters": ["Sharing a fraction makes … but counting how many fit …", "I can check by multiplying …", "The wholes are … and the steps are …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Review your words", "text": "Say the meaning out loud first. Then flip the card to check yourself.", "words": WORDS},
 {"type": "learn", "kick": "Remember", "title": "One rule for each week", "text": "Before you start, read the rule for each week out loud.", "visual": big("share · point · whole · cubic", "Weeks 16, 17, 18 and 19"),
  "steps": steps("<b>Week 16:</b> a unit fraction ÷ a whole number: keep the 1, multiply the denominator (1/4 ÷ 3 = 1/12). A whole number ÷ a unit fraction: multiply by the denominator (5 ÷ 1/3 = 15). Check by multiplying.",
                 "<b>Week 17:</b> put the decimal point in the quotient straight above the one in the dividend. Use a placeholder zero (0.45 ÷ 9 = 0.05). Never stop with a remainder: write a zero and keep going.",
                 "<b>Week 18:</b> missing angle = whole − known parts. The whole is 90°, 180° or 360°.",
                 "<b>Week 19:</b> V = l × w × h, in cubic units. Missing measurement: base, divide, check. Composite figure: split, find, add.",
                 "<b>Two steps:</b> after step 1, read the question again."),
  "tip": "Only your first try counts. Paper first."},
 {"type": "tap", "kick": "Try it", "title": "Weeks 16 and 17: divide", "text": "Paper first. Then type.",
  "items": [share("Ms. Dunbar splits 1/8 of a pound of nutmeg equally into 3 jars. What fraction of a pound is in each jar?", 8, 3),
            howmany("Silas has <b>7 crates</b> of apples. Each basket holds <b>1/6 of a crate</b>. How many baskets can he fill? <b>7 ÷ 1/6 = ____</b>", 7, 6, "", unit=" baskets"),
            dec("7.45", 5)]},
 {"type": "tap", "kick": "Try it", "title": "Weeks 17 and 18: points and angles", "text": "Estimate. Name the whole.",
  "items": [dec("0.63", 9), angle("A right angle is split into two parts. One part is <b>34°</b>. The other part is ____ degrees.", 90, [34]),
            F("Week 18. A robot makes <b>3/4 of a full turn</b>. How many degrees is that?", "270", "A 1/4 turn is 360 ÷ 4 = 90°. Three of them: 90 × 3 = <b>270°</b>.", "Find 1/4 of 360 first. Then multiply by 3.", "360 ÷ 4 = 90.", NUM)]},
 {"type": "tap", "kick": "Try it", "title": "Week 19: volume", "text": "Multiply all three. Read the question twice.",
  "items": [missing("A cooler holds <b>630 cubic inches</b>. It is <b>10 inches</b> long and <b>9 inches</b> wide. How tall is it? Type the number of inches.", 630, 10, 9, "inches"),
            F("Week 19. A shed is made of two prisms. Its total volume is <b>340 cubic feet</b>. Prism A is 8 feet by 5 feet by 5 feet. What is the volume of Prism B?", str(340-8*5*5), f"Prism A: 8 × 5 × 5 = {8*5*5} cubic feet. Subtract: 340 − {8*5*5} = <b>{340-8*5*5} cubic feet</b>.", "Work backward. Find Prism A, then subtract it from the total.", "Prism A is 200 cubic feet.", NUM),
            M("Week 19. Which pair of lines <b>both</b> give the volume of a box that is 7 feet by 4 feet by 3 feet?", "7 × 4 × 3 and 28 × 3",
              [("7 + 4 + 3 and 28 + 3", "Both of those add. Volume multiplies."), ("7 × 4 and 4 × 3", "Each of those is the area of only one face."), ("7 × 4 × 3 and 84 × 3", "84 is already the volume. Multiplying by 3 again counts the height twice.")], 1, f"V = l × w × h = 7 × 4 × 3, and V = B × h = 28 × 3. Both equal <b>{7*4*3} cubic feet</b>.")]},
 {"type": "tap", "kick": "Two skills at once", "title": "Two-step problems", "text": "Underline what the question asks for. Then work it on paper.",
  "items": [metric("Caleb cuts <b>2.8 meters</b> of ribbon into <b>4</b> equal pieces. How many MILLIMETERS long is each piece? (1 meter = 1,000 millimeters)", "2.8", 4, "meter", "millimeters"),
            volfrac("A wooden bin is <b>4 feet</b> long, <b>3 feet</b> wide and <b>3 feet</b> tall. Its peaches are packed into small boxes that each hold <b>1/2 cubic foot</b>. How many small boxes can be filled?", 4, 3, 3, 2)]},
 {"type": "tap", "kick": "Find the mistake", "title": "Be the checker", "text": "Each one has a mistake. Find it.",
  "items": [
   M("Week 16. Esme says <b>1/5 ÷ 2 = 2/5</b>. What went wrong?", "She multiplied the numerator. Sharing 1/5 two ways makes smaller pieces: 1/5 ÷ 2 = 1/10.",
     [("Nothing. 1/5 ÷ 2 = 2/5.", "2/5 is bigger than 1/5. A share cannot be bigger than what you started with."), ("She should get 10, because 5 × 2 = 10.", "10 would be 2 ÷ 1/5: counting fifths. Here a fifth is being shared."), ("She should get 1/7, because 5 + 2 = 7.", "Multiply the denominator by 2. Do not add.")], 3,
     "Keep the 1 and multiply the denominator: 5 × 2 = 10. <b>1/10</b>. Check: 1/10 × 2 = 2/10 = 1/5. ✔"),
   M("Week 17. Caleb says <b>6.6 ÷ 4 = 1.6 remainder 2</b>, and he stops. What should he do?", "Write 6.6 as 6.60 and keep dividing. The answer is 1.65.",
     [("Put the remainder after the decimal: 1.62.", "A remainder is not a digit of the answer. Keep dividing the 2 tenths as 20 hundredths."), ("Drop the remainder. The answer is 1.6.", "Then 1.6 × 4 = 6.4, not 6.6. The leftover still has to be shared."), ("Nothing. A remainder is the best answer for decimals.", "With decimals you can always write a zero and keep going.")], 0,
     "2 tenths are left over. Write a zero: 20 hundredths ÷ 4 = 5 hundredths. <b>1.65</b>. Check: 1.65 × 4 = 6.6. ✔")]},
 {"type": "tap", "kick": "Read", "title": "Week 17 skill: a new scene", "text": "Read the scene. Then answer.", "visual": passage(SCENE2),
  "items": [
   M("What do Mr. Pryor's line and stage direction reveal about him?", "He wants to do something kind, but he is shy about showing it.",
     [("He is upset that his wife baked too much.", "Teo's whisper tells us there is only one pie. “Too many” is an excuse."), ("He wants the Delgados to pay for the pie.", "He says “Take it.” It is a gift."), ("He does not like Abuela Carmen.", "He walked over with a pie for her family.")], 2,
     "He looks at the floor and makes up an excuse, but he brought his only pie. His actions show kindness that his words try to hide."),
   F("The list at the very beginning of a play that names every character is called the cast of ________.", ["characters", "character"], "It is the cast of <b>characters</b>.", "It lists the people in the play.", "It starts with c-h-a-r."),
   M("Which part of the scene tells <b>where and when</b> it happens?", "(Scene 7. The Delgado porch, one week later. A blue ribbon hangs on the door.)",
     [("MR. PRYOR: My wife made too many. Take it.", "That is dialogue: words Mr. Pryor speaks."), ("TEO: He only has one pie.", "That is dialogue: words Teo speaks."), ("(whispering to PALOMA)", "That stage direction tells HOW Teo speaks, not where or when.")], 1,
     "The stage direction that opens a scene gives the setting: the place and the time.")]},
 {"type": "tap", "kick": "Read", "title": "Week 18 and 19 skills: a letter and a fable", "text": "Read both. Then answer.", "visual": passage(LETTER2 + "<br><br>" + CROWFOX),
  "items": [
   F("Type one word: in the letter, the sentence that begins with <b>However</b> answers the other side. It is the ________.", ["rebuttal", "the rebuttal"], "The answer to the other side is the <b>rebuttal</b>.", "It comes right after the counterclaim.", "It starts with r-e-b."),
   M("In the letter, which words are <b>EVIDENCE</b> that can be checked?", "last month two fence boards broke",
     [("The city should add bike racks", "That is the claim: what the writer wants."), ("Some people say bike racks take up garden space", "That is the counterclaim."), ("bike racks are the best", "Those words are not in the letter, and “best” is an opinion.")], 3,
     "Two broken fence boards last month is a fact someone could go and check."),
   M("Which sentence states a <b>theme</b> of The Fox and the Crow?", "People who praise you too much may want something from you.",
     [("A fox, a crow and some cheese", "That is the topic."), ("The Crow dropped her cheese.", "That is an event."), ("Never sing in a tree.", "That is a command, and it misses the message about flattery.")], 0,
     "The Fox flatters the Crow only to get her cheese. The moral warns us about flatterers."),
   F("“A fox tricks a crow into singing, and she drops her cheese.” Is that sentence a <b>summary</b> or a <b>theme</b>? Type the word.", ["summary", "a summary"], "It tells what HAPPENS, so it is a <b>summary</b>. A theme tells what it means.", "Does it tell what happens, or what it means?", "It starts with s-u-m.")]},
 {"type": "tap", "kick": "Word Power", "title": "Use your words", "text": "Type the word from memory.",
  "items": [
   F("An angle of 140° is wider than a square corner and smaller than a straight line. It is an ________ angle.", ["obtuse", "obtuse angle"], "It is an <b>obtuse</b> angle.", "Acute is small. This one is wide.", "It starts with o-b-t."),
   F("In a script, (whispering) and (smiling) are not spoken out loud. They are ________ directions.", ["stage", "stage directions"], "They are <b>stage</b> directions.", "Actors stand on one.", "It starts with s-t-a."),
   F("“Some people say the garden is too noisy.” In an argument, the other side's opinion is the ________.", ["counterclaim", "counter claim", "counter-claim", "the counterclaim"], "It is the <b>counterclaim</b>.", "It goes against the claim.", "It starts with c-o-u-n-t-e-r."),
   F("“The road was impassable, so the truck had to turn back.” The words around a new word that help you figure it out are called ________ clues.", ["context", "context clues"], "They are <b>context</b> clues.", "The words around a word are its …", "It starts with c-o-n-t.")]},
 {"type": "check", "title": "Show What You Know", "sets": [SET1, SET2, SET3]},
]

practice = {"intro": "Three tries on each one. Only your first try counts. Every question has its week on it. Work every math problem on paper first.",
 "questions": [
  share("Mr. Barrera has 1/4 of a box of apple chips. He shares it equally among 5 pickers. What fraction of the WHOLE box does each picker get?", 4, 5),
  howmany("Ms. Dunbar has <b>9 cups</b> of applesauce. Each jar holds <b>1/2 cup</b>. How many jars can she fill? <b>9 ÷ 1/2 = ____</b>", 9, 2, "", unit=" jars"),
  dec("9.72", 3),
  F("Week 17. Leilani changes <b>460 grams</b> to kilograms. 460 ÷ 1,000 = ____ kilogram", ["0.46", ".46", "0.460"], "Dividing by 1,000 moves every digit 3 places to the right: 460 → <b>0.46</b>. 460 grams is less than 1 kilogram, so it makes sense.", "1,000 has three zeros, so every digit moves three places to the right.", "It is less than 1.", DEC),
  angle("Three angles sit on a straight line. Two of them are <b>48°</b> and <b>67°</b>. The third angle is ____ degrees.", 180, [48, 67]),
  M("Week 18. On a map, line m and line n never meet. Line p crosses both of them at right angles. Which statement is true?", "m and n are parallel, and p is perpendicular to both.",
    [("m and n are perpendicular, and p is parallel to both.", "Lines that never meet are parallel, not perpendicular."), ("m, n and p are all parallel.", "p crosses the other two, so it cannot be parallel to them."), ("p is a ray, so it cannot cross m or n.", "p is called a line, and it does cross both.")], 2,
    "Lines that never meet are <b>parallel</b>. A line that crosses them at right angles is <b>perpendicular</b> to both."),
  lwh("A stack of boxes is <b>11 feet</b> long, <b>6 feet</b> wide and <b>4 feet</b> tall. What is its volume in cubic feet?", 11, 6, 4, "feet"),
  missing("A box holds <b>336 cubic inches</b>. It is <b>12 inches</b> long and <b>7 inches</b> wide. How tall is it? Type the number of inches.", 336, 12, 7, "inches"),
  metric("Mr. Haddad pours <b>7.2 liters</b> of pineapple juice equally into <b>8</b> pitchers. How many MILLILITERS are in each pitcher? (1 liter = 1,000 milliliters)", "7.2", 8, "liter", "milliliters"),
  M("Week 17. What do Paloma's line and stage direction reveal about her?", "She wants to keep working even though she is worn out.",
    [("She is bored with the numbers and wants to stop.", "She asks for “just one more number.” She wants to keep going."), ("She is angry at Abuela Carmen.", "Nothing in her line or direction shows anger."), ("She has finished all her work.", "She is still writing.")], 0,
    "She is yawning (tired), but she is still writing and asks for one more number. She does not want to stop.", S3),
  M("Week 18. Which sentence is <b>EVIDENCE</b> that can be checked?", "In a sign-up last month, 64 adults asked for morning hours.",
    [("The town pool should open at 7:00 a.m. for lap swimmers.", "That is the claim: the writer's opinion."), ("Some people say lifeguards will not want to work that early.", "That is the counterclaim."), ("Morning is the best time to swim.", "That is not in the letter, and “best” is an opinion.")], 1,
    "A sign-up sheet with 64 names is a fact someone could check.", A2),
  F("Week 19. “Patience” is one word, so it is only a topic. A full sentence that tells a text's message about life is its ________.", ["theme", "the theme"], "A full-sentence message about life is the <b>theme</b>.", "Topic is a word or two. This is the full sentence.", "It starts with t-h-e.")]}

READP = "<div class=\"bx\" style=\"padding:6px 10px;font-weight:normal;font-size:15px;line-height:1.45\"><b>The Milkmaid and Her Pail</b> (an Aesop fable, retold). A milkmaid walked to market with a pail of milk on her head. “I will sell this milk and buy eggs,” she thought. “The eggs will hatch, I will sell the chickens, and I will buy a fine blue dress.” She tossed her head proudly, and the pail fell. All the milk spilled on the road. <b>Moral:</b> Do not count your chickens before they hatch.</div>"
packet = {"title": "Unit 4 Review: Getting Ready for the Checkpoint", "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.",
  "items": [{"type": "bank", "words": ["placeholder zero", "perpendicular", "obtuse angle", "stage directions", "counterclaim", "rebuttal"]},
            pfill("1. Two streets that cross at right angles are ____________________."),
            pfill("2. In 0.36 ÷ 9 = 0.04, the 0 in the tenths place is a ____________________."),
            pfill("3. (yawning) and (pulling on her gloves) are ____________________."),
            pfill("4. “Some people say it costs too much” is the ____________________."),
            pfill("5. “However, the parent club will pay for it” is the ____________________.")]},
 {"title": "Part 2: One problem from each week", "directions": "Show your work in the box. Check each answer. Use grid paper if you need more room.",
  "items": [boxes(["<b>6. Week 16:</b> 1/3 ÷ 5 = ________<br>Check: ______ × 5 = ______",
                   "<b>7. Week 17:</b> 8.76 ÷ 6 = ________<br>Check: ______ × 6 = ______",
                   "<b>8. Week 18:</b> Three angles fill the whole turn around a point. Two are 135° and 140°. The third is ________°",
                   "<b>9. Week 19:</b> A box holds 432 cubic inches. It is 9 inches long and 6 inches wide. It is ________ inches tall."], 1.85),
            pfill("10. Kind of angle:&nbsp;&nbsp; 35° ________&nbsp;&nbsp; 90° ________&nbsp;&nbsp; 150° ________&nbsp;&nbsp; 180° ________")]}],
 [{"title": "Part 3: Two skills at once", "directions": "For 11 and 12: Tutu Mahina splits 4.8 kilograms of papayas equally into 6 bags. Work in the boxes.",
   "items": [boxes(["Work for 11 and 12", "Work for 13", "Work for 14"], 1.15, "1fr 1fr 1fr", 14) | {"text": boxes(["Work for 11 and 12", "Work for 13", "Work for 14"], 1.15, "1fr 1fr 1fr", 14)["text"].replace("font-size:14px", "font-size:14px;color:#5b6578")},
             pfill("11. Each bag holds ____________ kilogram.&nbsp;&nbsp;&nbsp;12. That is ____________ grams."),
             pfill("13. A bin is 4 ft by 2 ft by 2 ft. Its peaches go into boxes that hold 1/4 cubic foot each. How many boxes? ________"),
             {"type": "write", "text": "14. 8 evenly spaced paths leave a fountain. Angle between neighbors? Explain.", "lines": 1}]},
  {"title": "Part 4: Reading", "directions": "Read the fable. Then answer.",
   "items": [{"type": "write", "text": READP, "lines": 0},
             {"type": "choice", "text": "15. Which is the theme?", "options": ["A milkmaid and her milk", "Do not plan on having something before you really have it.", "The milkmaid spilled her milk."]},
             {"type": "write", "text": "16. Write a summary of the fable in 1 or 2 sentences.", "lines": 2},
             {"type": "write", "text": "17. The base word and the suffix of <i>proudly</i>: ____________ + ____________", "lines": 0},
             {"type": "choice", "text": "18. In a play of this fable, <i>(tossing her head)</i> would be:", "options": ["dialogue", "a stage direction", "a claim", "evidence"]}]}]]}
q7 = D("8.76") / 6; assert q7 * 6 == D("8.76")
key = [("1", "perpendicular"), ("2", "placeholder zero"), ("3", "stage directions"), ("4", "counterclaim"), ("5", "rebuttal (obtuse angle is the extra choice)"),
 ("6", "1/15 (keep the 1; 3 × 5 = 15). Check: 1/15 × 5 = 5/15 = 1/3."), ("7", f"{q7} (check: {q7} × 6 = 8.76)"), ("8", f"{360-135-140}° (135 + 140 = 275; 360 − 275 = {360-275})"),
 ("9", f"{432//54} inches (base: 9 × 6 = 54; 432 ÷ 54 = {432//54}; check: 9 × 6 × {432//54} = 432)"), ("10", "35° acute, 90° right, 150° obtuse, 180° straight"),
 ("11", f"{D('4.8')/6} kilogram (4.8 ÷ 6)"), ("12", f"{int(D('4.8')/6*1000)} grams (0.8 × 1,000)"), ("13", f"{4*2*2*4} boxes (4 × 2 × 2 = 16 cubic feet; 16 ÷ 1/4 = 16 × 4 = {4*2*2*4})"),
 ("14", f"{360//8}°. A full turn is 360°, and 8 equal angles fill it: 360 ÷ 8 = {360//8}."),
 ("15", "Do not plan on having something before you really have it. (The first choice is the topic; the last is an event.)"),
 ("16", "Any 1 or 2 sentences in his own words with the main character, her plan and the ending, and no opinions. For example: “A milkmaid carrying milk to market daydreams about everything she will buy with it. She tosses her head, the pail falls, and she loses the milk and her plans.”"),
 ("17", "proud + -ly"), ("18", "a stage direction")]
assert 432 % 54 == 0 and D("4.8") / 6 == D("0.8")

L = {"student": "ethan", "n": 15, "title": "Unit 4 Review and the Checkpoint",
 "goal": "I can use every Unit 4 skill (dividing with unit fractions, dividing decimals, lines and angles, volume and four reading skills) to get ready for the Unit 4 Checkpoint.",
 "card": {"desc": "Welcome back from spring break! You review all of Unit 4 (Pathways Weeks 16–19): <b>dividing with unit fractions</b>, <b>dividing decimals</b>, missing angles, and <b>volume</b>, plus two-step problems that use two weeks at once. In reading you review word parts and context clues, drama, argument, and <b>theme and summary</b>. There are no new skills. It gets you ready for the Pathways <b>Unit 4 Checkpoint</b> (Week 20)."},
 "win": "Welcome back, and well done: you reviewed all eight Unit 4 skills. You're ready for the Checkpoint!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet,
 "teacher": {
  "objective": "First lesson back after spring break (no lesson on March 17). Ethan tells about one thing he read over the break, then warms up with his newest skill, volume (Lesson 14). Math review (23 min): dividing a unit fraction by a whole number and a whole number by a unit fraction, each checked by multiplying (Week 16); dividing decimals with the decimal point lined up, placeholder zeros, writing a zero to keep dividing, and dividing by 100 (Week 17); kinds of angles, missing angle = whole − known parts with 90°, 180° and 360°, and fractions of a full turn (Week 18); volume, missing measurements, composite figures and how many crates fit (Week 19); and two-skill problems: divide and then convert, volume and then a unit-fraction division, and a full turn split into equal parts. Reading review (25 min): word parts and context clues, what lines and stage directions reveal in a scene, the parts of an argument (claim, reason, evidence, counterclaim, rebuttal), and theme and summary. He reviews 7 words (placeholder zero, perpendicular, obtuse angle, stage directions, counterclaim, rebuttal, context clue) and leaves with a plan for the Pathways Unit 4 Checkpoint on Monday.",
  "materials": ["The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
   f"Whiteboard and marker (his shakiest week at {clock(ROWS, 2)}; the tape diagram and number line at {clock(ROWS, 4)}; the straight-line sketch at {clock(ROWS, 6)}; the 6 fountain paths at {clock(ROWS, 8)}; parts, stage, proof, message at {clock(ROWS, 10)})",
   f"Grid paper (9.36 ÷ 4 with one digit in each square at {clock(ROWS, 5)})",
   "The bag of 24 small cubes from Lesson 14: sugar cubes, dice or centimeter cubes (only if the volume warm-up is shaky)",
   "7 index cards (Word Power words; he finishes them Friday)",
   "Two highlighters or colored pencils (the claim in one color, the evidence in the other)", "Pencil and paper"],
  "plan": plan(ROWS),
  "watch": [
   "<b>Two weeks away:</b> expect the first answers to be slower than in Lesson 14. That is normal after a break; do not read it as lost learning. Use the warm-up and the first tap of each week to find what needs the extra minute.",
   "<b>Which division is it (Week 16)?</b> “How much in each share” makes a smaller fraction (1/4 ÷ 3 = 1/12); “how many fit” makes a bigger whole number (5 ÷ 1/3 = 15). “Dividing always makes it smaller” is the mistake behind 8 ÷ 1/4 = 2. He checks every quotient by multiplying.",
   "<b>The decimal point (Week 17):</b> 0.45 ÷ 9 is 0.05, not 0.5; 6.6 ÷ 4 is 1.65, not “1.6 remainder 2”; dividing by 100 moves every digit TWO places. Estimating first and multiplying back catch all three.",
   "<b>The whole (Week 18):</b> he says 90°, 180° or 360° out loud before he subtracts. Using 90 for a straight line is the common slip.",
   "<b>Volume (Week 19):</b> multiply all three; divide by the whole base area for a missing measurement; ADD the prisms of a composite figure; a 2-foot crate fills 8 cubic feet.",
   "<b>Two-step problems:</b> after step 1 he reads the question again. Stopping at 0.45 kilogram when the question asks for grams is the most common Checkpoint miss.",
   "<b>Reading:</b> a stage direction can show the opposite of what a character says; evidence must be a fact that can be checked (“the best” and “the nicest” are opinions); a theme is a full sentence, never one word or a command; a summary has no opinions.",
   "<b>The Pathways Unit 4 Checkpoint:</b> most answers are typed, there are only 2 tries, and only the first try earns points. Every section has a week tag. Its writing rounds ask him to fix a sentence by retyping it (capitals, commas after introductory words and in a series, quotation marks, its and it's, a verb that matches its subject), to spell words with suffixes, to turn a script line into a story sentence, and to write a short opinion paragraph with a claim, a reason and evidence."],
  "packet_key": [{"item": a, "answer": b} for a, b in key],
  "notes": "<b>For you only (do not share with Ethan):</b> this is his first lesson back after spring break (no lesson on March 17), so it opens with a welcome back and a short talk about what he read; his task list asked only for 15 minutes of reading a day, so there is nothing to collect. Then, as always, his misses come first: the warm-up is volume from Lesson 14. The rest of the hour is review, with no new skill, and the Checkpoint goes on Monday of his task list (Mon, Mar 29), after the after-class lesson, Practice and both Packet pages. If he is clearly ready (Lesson 14 at 85 or more, and the find-the-mistake round and two-skill problems right on the first try), you can let him start the Checkpoint at the end of class instead and keep Monday as his retake day. Reading is his strength; his weak spots are long multi-step procedures, TYPED answers and words from memory, so most review items are typed, every skill keeps the same named steps he learned in Lessons 11 to 14 (share or fit, then check; estimate, line up the point, check; name the whole; base, divide, check; split, find, add), and the 7 Word Power words come back on Friday's index cards. The 7 words are review words chosen because the Checkpoint asks him to type or use them. Before class, check his Lesson 14 Show What You Know score and his Pathways Week 19 scores: if any is under 85, start the warm-up with the cubes. All the passages here (Noor's notebook, the new Frost Watch scenes, the Linden Street letters, The Dog and His Reflection and the other fables) are KCE texts written for this lesson, not the Checkpoint's passages, and all the numbers are new. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes); it ends with Show What You Know (10 questions: 6 math and 4 reading, one item for each Unit 4 skill plus a two-skill problem; 3 different sets for retakes; he needs 85). If he scores under 85, look at the Formspree missed list: the questions are labeled Week 16, Week 17, Week 18, Week 19 and Two skills, so review that week's part of the after-class lesson with him before he retakes. <b>The Checkpoint:</b> it sends its own Formspree report with a percentage for each week. If his total is under 85, his Tuesday task is to review the lowest week and retake it; look at the week breakdown at the start of Lesson 16 (Wed, Mar 31). The Checkpoint also has a paper Pre-Lesson Warm-Up and Post-Lesson Challenge (the Pre/Post sheet); his task list tells him to print it first, and a protractor is useful for it if the family has one."},
 "tasks": [
  'Wednesday (after class): do the <a href="lesson-15.html">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.',
  'Thursday: do the <a href="practice-15.html">Practice</a> set. Work every problem on paper and check it.',
  f'Friday: print the <a href="packet-15.html">Packet</a> and do <b>page 1</b>. Then, on your index cards, write these 7 words and what they mean from memory: <b>{SEVEN}</b>. Check your cards on the Word Power slide.',
  'Saturday: do <b>page 2</b> of the <a href="packet-15.html">Packet</a>. Sunday: do the <a href="practice-15.html">Practice</a> set again. You get a new set of questions. Try to get every one right on the first try.',
  f'Monday: do the <a href="{PW}week20/checkpoint.html" target="_blank">Pathways Unit 4 Checkpoint</a>. Print the Pre/Post sheet and do page 1 before you start. Work every math problem on paper and check every typed answer. Aim for 85. If it is locked, type 1111.',
  'Tuesday: if your Checkpoint score is under 85, look at which week was lowest, redo that part of the <a href="lesson-15.html">after-class lesson</a>, then retake the Checkpoint. If you got 85 or more, take Tuesday off. You earned it!'],
 "also": [
  {"label": "Pathways Week 20: Unit 4 Checkpoint", "url": PW + "week20/checkpoint.html", "how": "Do this on Monday (it is on your task list), after the after-class lesson, the Practice set and both Packet pages. Print the Pre/Post sheet and do page 1 first. Work each problem on paper and check every typed answer. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "OPTIONAL · Social Studies Week 14: Reconstruction and Building the Nation (1865–1877)", "url": PW + "week14/socialstudies.html", "how": OPT}]}
assert teach[1]["kick"] == "The plan" and teach[2]["kick"] == "Warm-up"
teach[1], teach[2] = teach[2], teach[1]  # welcome back, then his misses first, then the plan
selfcheck(L); save(L)
