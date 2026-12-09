import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/ethan_L11_13")
from lib import *

TITLE = "Market Morning in Honolulu and Frost Watch"
PH_D, PH_N, PH_F = "Example: 2.5", "Type a number", "Example: 1/8"
def Q(a, b):
    a = str(a).replace(",", ""); q = D(a) / D(str(b)); assert q * D(str(b)) == D(a); return q
def ans(q, *units, money=False):
    s = f"{q:.2f}" if money else dstr(q)
    return [s] + [f"{s} {u}" for u in units]

def dw(a, d, q=None, units=(), lead=""):
    """decimal ÷ whole, exact with the digits given."""
    quo = Q(a, d); whole = int(str(a).replace(".", "")); est = round(float(a)) // d
    q = q or f"{lead}<b>{a} ÷ {d} = ____</b>"
    return F(q, ans(quo, *units),
        f"Divide as if there were no decimal point: {whole} ÷ {d} = {whole // d}. Put the decimal point straight above the one in the dividend: <b>{dstr(quo)}</b>. Check: {dstr(quo)} × {d} = {a}.",
        f"Divide the digits the usual way. Then put the decimal point in the quotient straight above the decimal point in {a}. Estimate first: {a} is about {round(float(a))}.",
        f"{whole} ÷ {d} = {whole // d}.", PH_D)
def ph(h, d, lead=""):
    """0.0h-type placeholder zero: h hundredths ÷ d."""
    a = D(h) / 100; quo = Q(a, d); k = h // d; assert h % d == 0 and k < 10
    return F(f"{lead}<b>{a:.2f} ÷ {d} = ____</b>", ans(quo),
        f"{a:.2f} is {h} hundredths. {h} hundredths ÷ {d} = {k} hundredths = <b>{quo:.2f}</b>. The 0 in the tenths place is a placeholder zero. Check: {quo:.2f} × {d} = {a:.2f}.",
        f"Think of {a:.2f} as {h} hundredths. Divide, then write the answer in HUNDREDTHS. A zero has to hold the tenths place.",
        f"{h} ÷ {d} = {k}, so {k} hundredths.", PH_D)
def wz(a, d, q=None, units=(), lead="Write a zero and keep dividing. "):
    """one-decimal dividend that needs an extra zero."""
    quo = Q(a, d); t = int(str(a).replace(".", "")); first = t // d; rem = t % d; assert rem and (rem * 10) % d == 0
    q = q or f"{lead}<b>{a} ÷ {d} = ____</b>"
    return F(q, ans(quo, *units),
        f"{t} tenths ÷ {d} = {first} tenths with {rem} tenth{'s' if rem > 1 else ''} left over. Do not stop: write {a} as {a}0. {rem} tenth{'s' if rem > 1 else ''} = {rem*10} hundredths, and {rem*10} ÷ {d} = {rem*10//d} hundredths. <b>{dstr(quo)}</b>. Check: {dstr(quo)} × {d} = {a}.",
        f"There is something left over after the tenths. Do not write a remainder. Write {a} as {a}0 and keep dividing.",
        f"{a} = {a}0.", PH_D)
def p10(a, p, lead="", extra=""):
    quo = Q(a, p); places = len(str(p)) - 1; names = {1: "one place", 2: "two places", 3: "three places"}[places]
    ps = f"{p:,}"
    return F(f"{lead}<b>{a} ÷ {ps} = ____</b>{extra}", ans(quo),
        f"Dividing by {ps} moves every digit {names} to the right ({ps} has {places} zero{'s' if places > 1 else ''}). <b>{a} ÷ {ps} = {dstr(quo)}</b>" + (". Zeros fill the empty places." if str(dstr(quo)).startswith("0.0") else "."),
        f"How many zeros are in {ps}? Move every digit that many places to the right. Fill empty places with zeros.",
        f"Move the digits {names}.", PH_D)
def missdiv(a, p):
    quo = Q(a, p); ps = f"{p:,}"; places = len(str(p)) - 1
    return F(f"Type the missing divisor (10, 100 or 1,000): <b>{a} ÷ ____ = {dstr(quo)}</b>", [str(p), ps],
        f"Every digit moved {places} place{'s' if places > 1 else ''} to the right, so the divisor has {places} zero{'s' if places > 1 else ''}: <b>{ps}</b>.",
        "Count how many places each digit moved to the right. That is the number of zeros in the divisor.", f"The digits moved {places} place{'s' if places > 1 else ''}.", PH_N)
def price(total, n, q, rule="Unit price = total ÷ how many."):
    quo = Q(total, n); est = round(float(total))
    return F(q, ans(quo, money=True),
        f"{rule} ${total} ÷ {n} = <b>${quo:.2f}</b>. Check: ${quo:.2f} × {n} = ${total}.",
        f"The unit price is the cost of ONE. Divide ${total} by {n}. Line up the decimal point, and write a zero if you need to keep dividing.",
        f"Estimate: about ${est} ÷ {n}.", "Example: 2.50")
def metric(n, small, big, per, q):
    quo = Q(n, per); ns = f"{n:,}"; ab = {"meters": "m", "kilograms": "kg", "liters": "L", "centimeters": "cm"}[big]
    return F(q, ans(quo, ab, big, big[:-1]),
        f"Small unit to big unit: divide. There are {per:,} {small} in 1 {big[:-1]}, so {ns} ÷ {per:,} = <b>{dstr(quo)}</b> {big}.",
        f"{small.capitalize()} are smaller than {big}, so divide. How many {small} make 1 {big[:-1]}?",
        f"{ns} ÷ {per:,}.", PH_D)
def two(a, d, q, unit="liter"):
    s1 = Q(a, d); s2 = s1 / 10
    return F(q, ans(s2, "L", "liter", "liters"),
        f"Step 1: {a} ÷ {d} = {dstr(s1)} liters in each pitcher. Step 2: {dstr(s1)} ÷ 10 = <b>{dstr(s2)}</b> liter in each cup. Check backward: {dstr(s2)} × 10 = {dstr(s1)}, and {dstr(s1)} × {d} = {a}.",
        f"Two divisions. First share {a} liters among {d} pitchers. Then divide ONE pitcher by 10.",
        f"{a} ÷ {d} = {dstr(s1)}.", PH_D)

def pv_chart(n):
    cols = ["Hundreds", "Tens", "Ones", "", "Tenths", "Hundredths", "Thousandths"]
    th = 'style="font-size:12px;line-height:1.15;padding:5px 4px"'
    h = '<div style="overflow-x:auto"><table class="pv"><tr><th ' + th + '></th>' + "".join(f'<th {th}>{c}</th>' for c in cols) + "</tr>"
    s = str(n); assert len(s) == 3
    for lab, sh in ((str(n), 0), ("÷ 10", 1), ("÷ 100", 2), ("÷ 1,000", 3)):
        cells = [""] * 6
        for i, ch in enumerate(s): cells[i + sh] = ch
        if sh == 3: cells[2] = "0"
        row = cells[:3] + ["." if sh else ""] + cells[3:]
        h += f'<tr><td style="font-size:15px;padding:4px 8px;border:none;text-align:right;white-space:nowrap">{lab}</td>' + "".join(
            f'<td style="font-size:24px;padding:5px 8px;min-width:22px' + (';border:none' if k == 3 else '') + f'">{x or "&nbsp;"}</td>' for k, x in enumerate(row)) + "</tr>"
    return SVG(h + "</table></div>")

# ---------- vocabulary ----------
MW = [W("place value", "noun", "What a digit is worth because of where it sits in a number.", "In 5.17, the 1 is in the tenths place. Its <b>place value</b> is 1 tenth.", "🔢"),
      W("placeholder zero", "noun", "A zero that holds an empty place so the other digits stay in the right places.", "In 0.04, the 0 in the tenths place is a <b>placeholder zero</b>.", "0️⃣"),
      W("unit price", "noun", "The cost of ONE item. You find it by dividing the total cost by the number of items.", "4 pineapples cost $27.00, so the <b>unit price</b> is $6.75.", "🏷️")]
RW = [W("script", "noun", "The written text of a play: every line the characters say and every stage direction.", "Each actor gets a copy of the <b>script</b>.", "📜"),
      W("playwright", "noun", "A person who writes plays. It ends in -wright, an old word for a maker.", "The <b>playwright</b> of Frost Watch is Lorena Vance.", "✍️"),
      W("cast of characters", "noun", "The list at the start of a play that names every character.", "The <b>cast of characters</b> says that Teo is Paloma’s brother, age 8.", "📋"),
      W("act", "noun", "One of the big sections of a play.", "The freeze night is <b>Act</b> One. The next morning is Act Two.", "🎭"),
      W("scene", "noun", "A smaller part of an act. A new time or a new place starts a new scene.", "<b>Scene</b> 1 is in the kitchen. Scene 2 is in the field.", "🎬"),
      W("stage directions", "noun", "Notes in (parentheses) that tell actors how to move or how to say a line. Actors do not say them out loud.", "<b>Stage directions</b>: (TEO pulls his hand back.)", "🎯"),
      W("prose", "noun", "The ordinary writing of stories, in sentences and paragraphs, with a narrator.", "A chapter book is written in <b>prose</b>. A play is written as a script.", "📖")]
WORDS = [w["word"] for w in MW + RW]

def sc(head, body): return f"<span style=\"font-size:15px;color:#5b6578\">{head}</span><br>" + body
SUN = sc("A new scene for the play Frost Watch (the Delgado family’s strawberry farm near Plant City, Florida)",
 "<b>ACT TWO, Scene 1</b><br><i>(The strawberry field at sunrise. Every plant is coated in clear ice. The sprinklers still hiss. PALOMA writes in her notebook. TEO pokes an icy leaf with one finger.)</i><br>"
 "<b>TEO:</b> <i>(grinning)</i> Strawberry popsicles! Can I snap one off?<br>"
 "<b>PALOMA:</b> <i>(sharply)</i> Don’t touch! If you crack the ice, you crack the flower.<br>"
 "<i>(TEO pulls his hand back and tucks it under his arm.)</i><br>"
 "<b>ABUELA CARMEN:</b> <i>(rubbing her tired eyes)</i> She is right, Teo. We wait for the sun.<br>"
 "<i>(MR. PRYOR walks up the row with a thermos and four cups.)</i><br>"
 "<b>MR. PRYOR:</b> <i>(gruffly)</i> Brought cocoa. Don’t make a fuss about it.<br>"
 "<b>TEO:</b> <i>(whispering to PALOMA)</i> He says that, but he brought marshmallows too.<br>"
 "<i>(PALOMA laughs for the first time all night. She closes her notebook.)</i><br>"
 "<b>PALOMA:</b> Thirty-three degrees and rising. Abuela, I think we saved them.<br>"
 "<i>(ABUELA CARMEN puts one arm around each child. The lights rise slowly, like a sunrise.)</i>")
STAND = sc("Another new scene for Frost Watch",
 "<b>ACT TWO, Scene 2</b><br><i>(The Delgado farm stand, Saturday morning. Baskets of red strawberries cover the table. A sign reads FROST-SAVED BERRIES. TEO stacks baskets into a tall tower.)</i><br>"
 "<b>PALOMA:</b> <i>(counting coins)</i> Forty baskets. If we sell them all, we can fix the pump for good.<br>"
 "<b>TEO:</b> <i>(adding one more basket)</i> Watch this. Customers love a tower.<br>"
 "<i>(The tower wobbles. PALOMA catches the top basket just in time.)</i><br>"
 "<b>PALOMA:</b> <i>(through her teeth)</i> Teo. One layer. Like Abuela showed us.<br>"
 "<i>(MR. PRYOR stops at the table. He frowns at the sign.)</i><br>"
 "<b>MR. PRYOR:</b> Frost-saved? Who thought of that?<br>"
 "<b>TEO:</b> <i>(pointing at himself with both thumbs)</i> Me.<br>"
 "<b>MR. PRYOR:</b> <i>(after a long pause)</i> Hm. I’ll take six baskets.<br>"
 "<i>(He drops a bill on the table and walks away before PALOMA can make change.)</i><br>"
 "<b>PALOMA:</b> <i>(calling after him)</i> Mr. Pryor! You gave us too much!<br>"
 "<b>MR. PRYOR:</b> <i>(without turning around)</i> No, I didn’t.")
GLOVE = sc("Script 1", "<b>Scene 3</b><br><i>(The barn, late afternoon. ABUELA CARMEN searches a shelf. TEO hides one hand behind his back.)</i><br>"
 "<b>ABUELA CARMEN:</b> Has anyone seen my left work glove?<br><b>TEO:</b> <i>(staring at the ceiling)</i> What glove?<br>"
 "<i>(A brown glove drops from behind TEO’s back onto the floor.)</i><br><b>TEO:</b> <i>(quickly)</i> I only borrowed it. For a puppet show.<br>"
 "<b>ABUELA CARMEN:</b> <i>(trying not to smile)</i> Then the puppet can help me pull weeds.")
PHONE = sc("Script 2", "<b>Scene 4</b><br><i>(The Delgado kitchen, evening. A phone rings. PALOMA grabs it before the second ring.)</i><br>"
 "<b>PALOMA:</b> <i>(standing very straight)</i> Delgado Farm. This is Paloma.<br><i>(She listens. Her eyes get wide. She covers the phone with her hand.)</i><br>"
 "<b>PALOMA:</b> <i>(whispering to ABUELA CARMEN)</i> The grocery store wants fifty baskets. Every week!<br>"
 "<b>ABUELA CARMEN:</b> <i>(calmly, drying a plate)</i> Tell them yes. Then tell them the price.<br><b>PALOMA:</b> <i>(into the phone, in her grown-up voice)</i> Yes, we can do that.")
CROW = sc("Script 3", "<b>Scene 5</b><br><i>(The edge of the field, noon. A scarecrow leans to one side. MR. PRYOR holds a hammer. TEO holds a floppy straw hat.)</i><br>"
 "<b>MR. PRYOR:</b> <i>(grumbling)</i> Birds ate half a row. This fellow is no use.<br><b>TEO:</b> He just needs a scarier hat. <i>(He sets the hat on the scarecrow.)</i><br>"
 "<i>(MR. PRYOR straightens the pole with three hard taps of the hammer. He steps back and almost smiles.)</i><br>"
 "<b>MR. PRYOR:</b> <i>(clearing his throat)</i> Hold it steady, then. I’ll fix his arm too.<br><b>TEO:</b> <i>(giving two thumbs up)</i> Yes, sir!")

# =============== CLASS LESSON ===============
teach = [
S("hello", title=TITLE, text="Leilani is helping at a Saturday farmers market in Honolulu, Hawaiʻi. Juice goes into pitchers, fruit goes into baskets, and every price has to be fair. Every job is a <b>decimal division</b> job. Then you read a <b>play</b> about a family that saves its strawberry farm on a freezing night.",
  visual=EM("🍍🧃💵🎭"),
  notes=notes(do="Before class: check his Lesson 11 Show What You Know score and his Pathways Week 16 Math and Reading scores (Formspree). Set out the grid-paper squares and strips, the digit cards and place-value strip, 10 blank index cards, the whiteboard and a marker. Math runs 9:30–10:05 (35 min); reading runs 10:05–10:30 (25 min).",
    say="Two jobs today. First 35 minutes: dividing decimals at the market. Last 25 minutes: how to read a play.",
    ask="In Lesson 4 you multiplied decimals. What does the decimal point separate?", listen="The ones from the tenths: whole numbers on the left, parts of one on the right.")),
S("talk", kick="Math Talk", title="Four pineapples", text="At Tutu Mahina’s fruit stand, a box of <b>4 pineapples</b> costs <b>$27.00</b>. Leilani wants to know the price of ONE pineapple.",
  visual=BT("$27.00 ÷ 4", "more than $6? more than $7?"),
  prompts=["Is one pineapple more than $6 or less than $6? How do you know?", "Is it more than $7 or less than $7?", "4 × $6 = $24. There are $3 left over. How could 4 people share 3 dollars?"],
  starters=["It is more than $6 because 4 × 6 is …", "It is less than $7 because 4 × 7 is …", "I could change the 3 dollars into …"],
  notes=notes(do="2 minutes. Do not solve it yet; you come back to it at 9:53. Write $27.00 ÷ 4 on the whiteboard.",
    ask="What could you trade 3 dollar bills for so that 4 people can share them?", listen="Quarters or dimes: 12 quarters, 3 each, so 75 cents. He is already writing zeros to keep dividing, without knowing it.")),
S("tap", kick="Warm-up", title="Lesson 11 first: unit fractions", text="Ask: what do I HAVE? Paper first, then type.", items=[
  F("Lesson 11 skill (share it): <b>1/8 ÷ 5 = ____</b>", ["1/40"], "Keep the 1 on top and multiply the denominator: 8 × 5 = 40. <b>1/40</b>. Check: 1/40 × 5 = 5/40 = 1/8.", "You are sharing 1/8 five ways. The answer is a smaller fraction: multiply the denominator.", "8 × 5 = 40.", PH_F),
  F("Lesson 11 skill (how many fit): <b>5 ÷ 1/7 = ____</b>", ["35"], "Each whole has 7 sevenths, and there are 5 wholes: 5 × 7 = <b>35</b>.", "Count how many sevenths fit in 5 wholes. The answer is bigger than 5.", "5 × 7 = 35.", PH_N),
  F("Tutu Mahina shares <b>1/3 pound</b> of dried mango equally among <b>4</b> neighbors. What fraction of a pound does each neighbor get?", ["1/12", "1/12 pound", "1/12 lb"], "She HAS 1/3 and shares it 4 ways: 1/3 ÷ 4 = <b>1/12</b> pound.", "She has a fraction and shares it. Keep the 1 on top and multiply the denominator.", "3 × 4 = 12.", PH_F),
  F("Bridge to today (Lesson 4): in <b>8.52</b>, the digit 5 is in the ____ place.", ["tenths", "tenth", "tenths place"], "The first place after the decimal point is the <b>tenths</b> place. The 2 is in the hundredths place.", "It is the first place to the right of the decimal point.", "It ends in -ths.")],
  notes=notes(do="His misses first. He answers out loud, writes on paper, then types. If his Lesson 11 score was under 85, do one more of the kind he missed (a share or a count) on the whiteboard.",
    say="Last week: equal parts with fractions. Today: the same equal-parts thinking with decimals.", ask="Why is 5 ÷ 1/7 bigger than 5?", listen="Sevenths are small pieces. 7 of them fit in every whole.")),
S("vocab", kick="Word Power", title="Math words for today", text="Tap each card to flip it. Read the word, the meaning and the example out loud.", words=MW,
  notes=notes(do="He reads each card aloud, then covers it and says the meaning in his own words. He writes each word on the front of an index card.",
    say="Dividend, divisor and quotient still mean what they meant in Lesson 2 and Lesson 11. Estimate is back too.", ask="In 0.04, why do we need the first zero after the point?", listen="Without it the number would be 0.4, four tenths. The zero keeps the 4 in the hundredths place.")),
S("learn", kick="Hands-on", title="A decimal divided by a whole number", text="Mr. Haddad has <b>3.6 liters</b> of pineapple juice and <b>3</b> empty pitchers. Each pitcher gets the same amount. Dividing a decimal means the same thing as always: equal shares.",
  visual=BT("3.6 ÷ 3 = 1.2", "3 ones ÷ 3 = 1 one · 6 tenths ÷ 3 = 2 tenths"),
  steps=[{"text": "<b>Build it.</b> 3 big squares are 3 ones. 6 strips are 6 tenths. Deal them into 3 piles: each pile gets 1 square and 2 strips. <b>3.6 ÷ 3 = 1.2.</b>"},
    {"text": "<b>Now long division: 8.52 ÷ 4.</b> Estimate first: 8 ÷ 4 = 2, so the answer is a little more than 2."},
    {"text": "<b>Divide as if there were no decimal point.</b> 8 ÷ 4 = 2. Bring down the 5: 5 ÷ 4 = 1 R1. Bring down the 2: 12 ÷ 4 = 3.", "visual": ldiv("8.52", 4)},
    {"text": "<b>Put the decimal point straight up.</b> It goes in the quotient right above the decimal point in the dividend: <b>2.13</b>."},
    {"text": "<b>Check by multiplying:</b> 2.13 × 4 = 8.52. ✅ And 2.13 is a little more than 2, just like the estimate."}],
  tip="Estimate. Divide. Point straight up. Check by multiplying.",
  notes=notes(do="Hands-on: he deals the 3 grid-paper squares and 6 strips into 3 piles and says what is in each pile. Then he does 8.52 ÷ 4 on paper while the steps come up, and writes the decimal point in the quotient FIRST, straight above the other one.",
    say="The only new thing is the decimal point. It goes straight up. Everything else is your Lesson 2 long division.",
    ask="If the answer came out as 21.3, how would your estimate catch it?", listen="8 ÷ 4 is about 2, so 21.3 is ten times too big.")),
S("tap", kick="Your turn", title="Divide it", text="Estimate first. Put the decimal point straight up.", items=[
  dw("7.35", 5),
  dw("8.4", 6, "Mr. Haddad pours <b>8.4 liters</b> of guava juice equally into <b>6</b> pitchers. How many liters go in each pitcher?", ("L", "liters")),
  M("Estimate, then choose. Which is the correct quotient for <b>25.2 ÷ 7</b>?", "3.6",
    [("36", "Estimate: 25.2 is close to 28, and 28 ÷ 7 = 4. 36 is far too big. The decimal point is missing."), ("0.36", "Estimate: 28 ÷ 7 = 4. 0.36 is far too small. The decimal point is one place too far left."), ("3.1", "The size is right, but check: 3.1 × 7 = 21.7, not 25.2.")], 2,
    "Estimate: 28 ÷ 7 = 4. 252 ÷ 7 = 36, and the decimal point goes straight up: <b>3.6</b>. Check: 3.6 × 7 = 25.2.")],
  notes=notes(do="He writes an estimate next to each problem before he divides.", ask="For 7.35 ÷ 5, what was your estimate?", listen="About 1 (5 ÷ 5) or a bit more; 1.47 fits. Watch for 14.7 or 147 (no decimal point).")),
S("learn", kick="Learn", title="Two tricky cases", text="Two things can go wrong when you divide a decimal. Zeros fix both of them.",
  visual=BT("0.36 ÷ 9 = 0.04 · 7.4 ÷ 4 = 1.85", "a placeholder zero · write a zero and keep dividing"),
  steps=[{"text": "<b>Case 1: the placeholder zero.</b> 0.36 ÷ 9. There are 36 hundredths, and 36 hundredths ÷ 9 = 4 hundredths. Write <b>0.04</b>. The 0 in the tenths place holds the spot.", "visual": ldiv("0.36", 9)},
    {"text": "<b>Check it:</b> 0.04 × 9 = 0.36. ✅ If you wrote 0.4, the check gives 3.6. Too big!"},
    {"text": "<b>Case 2: write a zero and keep going.</b> 7.4 ÷ 4 gives 1.8 with 2 tenths left over. Do NOT write a remainder."},
    {"text": "<b>7.4 is the same as 7.40.</b> The 2 tenths become 20 hundredths, and 20 ÷ 4 = 5. <b>7.4 ÷ 4 = 1.85.</b>", "visual": ldiv("7.40", 4)},
    {"text": "<b>Check:</b> 1.85 × 4 = 7.40. ✅ Decimals never need “R.” Just write a zero."}],
  tip="A zero can hold a place (0.04) or give you one more place to divide (7.40).",
  notes=notes(do="He works both on paper. For 7.4 ÷ 4 he says “2 tenths left, so I write a zero: 20 hundredths.”",
    say="In Lesson 2 you wrote remainders. With decimals you keep going instead.", ask="Is 7.40 more than 7.4?", listen="No, they are the same amount: 7 and 4 tenths. The zero adds nothing.")),
S("tap", kick="Your turn", title="Zeros to the rescue", text="Placeholder zero, or write a zero and keep going?", items=[
  ph(27, 3), wz("8.7", 6), ph(48, 8, "Watch for the placeholder zero. ")],
  notes=notes(do="He checks each one by multiplying on paper.", ask="How do you know 0.27 ÷ 3 is not 0.9?", listen="0.9 × 3 = 2.7, not 0.27. Watch for 1.4 R3 on 8.7 ÷ 6.")),
S("learn", kick="Hands-on", title="Dividing by 10, 100 and 1,000", text="Caleb pours <b>517 milliliters</b> of juice into 10 cups, then tries 100 cups, then 1,000 drops. Each share is 10 times smaller than the one before.",
  visual=pv_chart(517),
  steps=steps("<b>÷ 10:</b> every digit moves ONE place to the right, to a place worth 10 times less. 517 ÷ 10 = <b>51.7</b>.",
    "<b>÷ 100:</b> every digit moves TWO places. 517 ÷ 100 = <b>5.17</b>.",
    "<b>÷ 1,000:</b> every digit moves THREE places. 517 ÷ 1,000 = <b>0.517</b>.",
    "<b>Count the zeros.</b> 10 has 1 zero, 100 has 2, and 1,000 has 3. That is how many places the digits move.",
    "<b>Fill empty places with zeros.</b> 6.2 ÷ 100 = <b>0.062</b>. The 6 lands in the hundredths place, so a 0 holds the tenths place.",
    "<b>Math writers</b> sometimes write 100 as 10² and 1,000 as 10³. The small number tells how many places."),
  tip="The digits move. The decimal point stays put.",
  notes=notes(do="Hands-on: he lays the digit cards 5, 1, 7 on the place-value strip and slides all three one place right for ÷ 10, then again and again. For 6.2 ÷ 100 he needs the 0 cards.",
    say="Lesson 4 taught you that multiplying by 10 moves digits left. Dividing by 10 moves them right.", ask="What is 517 ÷ 10 ÷ 10?", listen="5.17, the same as 517 ÷ 100. Watch for him adding zeros (5,170): that is multiplying.")),
S("tap", kick="Your turn", title="Move the digits", text="Count the zeros. Move every digit that many places to the right.", items=[
  p10("83.4", 10), p10("6.2", 100, extra=" Fill the empty place with a zero."), p10("48", 1000), missdiv("39.6", 100)],
  notes=notes(do="He uses the digit cards for the first two, then works in his head.", ask="Where did the 4 in 48 land when you divided by 1,000?", listen="In the hundredths place: 0.048. Watch for 0.48 (two places) and 4.8 (one place).")),
S("learn", kick="Learn", title="Money and metric units", text="Tutu Mahina’s fruit stand needs two kinds of decimal division: the price of one item, and changing small metric units into big ones.",
  visual=BT("$27.00 ÷ 4 = $6.75", "unit price: the cost of ONE pineapple"),
  steps=[{"text": "<b>Unit price = total cost ÷ number of items.</b> Estimate: $28 ÷ 4 = $7, so one pineapple is a little less than $7."},
    {"text": "<b>Divide.</b> 27 ÷ 4 = 6 with 3 left over. Write 27 as 27.00 and keep going: 30 tenths ÷ 4 = 7 R2, and 20 hundredths ÷ 4 = 5. <b>$6.75</b>.", "visual": ldiv("27.00", 4)},
    {"text": "<b>Check:</b> $6.75 × 4 = $27.00. ✅"},
    {"text": "<b>Metric: small unit → big unit means divide.</b> (Lesson 9!) Metric units change by 10, 100 or 1,000, so just move the digits."},
    {"text": "centimeters → meters: <b>÷ 100</b> (475 cm = 4.75 m) · millimeters → centimeters: <b>÷ 10</b> (68 mm = 6.8 cm)"},
    {"text": "grams → kilograms: <b>÷ 1,000</b> (620 g = 0.62 kg) · milliliters → liters: <b>÷ 1,000</b> (2,350 mL = 2.35 L)"}],
  tip="Does it make sense? A kilogram is big, so the number of kilograms is small.",
  notes=notes(do="Go back to $27.00 ÷ 4 on the whiteboard from the Math Talk. He finishes it on paper and checks with 6.75 × 4.",
    say="Money always has two decimal places. That is why we write $27.00.", ask="620 grams: is that more or less than 1 kilogram?", listen="Less, because 1 kilogram is 1,000 grams. So 0.62 kg makes sense and 6.2 kg does not.")),
S("tap", kick="Your turn", title="Prices and labels", text="Unit price: divide the total. Small unit to big unit: divide by 10, 100 or 1,000.", items=[
  price("18.75", 5, "A bag of <b>5 papayas</b> costs <b>$18.75</b>. What is the unit price, the cost of one papaya? <b>$____</b>"),
  metric(475, "centimeters", "meters", 100, "The rope that ties down Tutu Mahina’s tent is <b>475 centimeters</b> long. How many meters is that? <b>____ meters</b>"),
  metric(620, "grams", "kilograms", 1000, "A bag of macadamia nuts has a mass of <b>620 grams</b>. What is its mass in kilograms? <b>____ kilograms</b>")],
  notes=notes(do="He says “small to big, so I divide by ___” before each metric one.", ask="Why is the rope 4.75 meters and not 47.5?", listen="100 centimeters make 1 meter, so the digits move two places.")),
S("learn", kick="Learn", title="Two steps: Read, Estimate, Divide, Check", text="At the juice tent, Mr. Haddad fills big pitchers first. Then he pours each pitcher into small cups. That is two divisions in a row. Use the same four steps every time.",
  visual=BT("14.4 L ÷ 6 = 2.4 L → 2.4 L ÷ 10 = 0.24 L", "pitchers first, then cups"),
  steps=steps("<b>1. Read.</b> 14.4 liters of juice go equally into 6 pitchers. Each pitcher is then poured equally into 10 cups. The question asks: how much is in each CUP?",
    "<b>2. Estimate.</b> 14.4 ÷ 6 is a bit more than 2 liters in a pitcher. A cup holds much less than a pitcher.",
    "<b>3. Divide, one step at a time.</b> 14.4 ÷ 6 = 2.4 liters in each pitcher. Then 2.4 ÷ 10 = <b>0.24 liter</b> in each cup.",
    "<b>4. Check backward.</b> 0.24 × 10 = 2.4, and 2.4 × 6 = 14.4. ✅ And the unit is liters, just what the question asked for."),
  tip="Read, Estimate, Divide, Check. The check goes backward with multiplication.",
  notes=notes(do="He writes R, E, D, C down the side of his paper and fills in each step.", say="Pathways calls these multi-step problems. The second division is often by 10, 100 or 1,000.",
    ask="What would you get if you stopped after the first division?", listen="2.4 liters, the amount in a PITCHER. The question asked about a cup.")),
S("tap", kick="Your turn", title="Two-step market jobs", text="Write R, E, D, C on your paper.", items=[
  two("22.5", 9, "<b>22.5 liters</b> of lilikoʻi juice are poured equally into <b>9</b> pitchers. Each pitcher is then poured equally into <b>10</b> cups. How many liters are in each cup?"),
  F("A box of <b>6 mangoes</b> costs <b>$9.60</b>. A box of <b>4 mangoes</b> costs <b>$6.80</b>. How much MORE does one mango cost in the box of 4? <b>$____</b>", ["0.10", "0.1", ".10", "10 cents"],
    "Step 1: $9.60 ÷ 6 = $1.60 for one mango. Step 2: $6.80 ÷ 4 = $1.70 for one mango. Step 3: $1.70 − $1.60 = <b>$0.10</b> more.", "Find the unit price for each box. Then subtract.", "$9.60 ÷ 6 = $1.60.", "Example: 0.25")],
  notes=notes(do="Hands off. He writes every step.", ask="Which box is the better buy? How do you know?", listen="The box of 6: its unit price ($1.60) is lower than $1.70.")),
S("tap", kick="Find the mistake", title="Be the checker", text="Each one has a mistake. Find it.", items=[
  M("Mako says <b>9.36 ÷ 3 = 31.2</b>. What went wrong?", "The decimal point is in the wrong place. It goes straight up: 3.12.",
    [("Nothing. 31.2 × 3 = 9.36.", "31.2 × 3 = 93.6, not 9.36. Estimate: 9 ÷ 3 = 3, so the answer is close to 3."), ("The answer should be 312, because 936 ÷ 3 = 312.", "The digits are right, but 312 is far bigger than 9.36. The decimal point goes straight up."), ("The answer should be 0.312. Move the point three places.", "Estimate: 9 ÷ 3 = 3. 0.312 is too small.")], 0,
    "Estimate: 9 ÷ 3 = 3, so the answer is close to 3. The decimal point goes straight above the one in 9.36: <b>3.12</b>. Check: 3.12 × 3 = 9.36."),
  M("Nalani says <b>0.28 ÷ 4 = 0.7</b>. What went wrong?", "She left out the placeholder zero. 28 hundredths ÷ 4 = 7 hundredths = 0.07.",
    [("Nothing. 0.28 ÷ 4 = 0.7.", "Check: 0.7 × 4 = 2.8, not 0.28."), ("She should multiply instead: 0.28 × 4 = 1.12.", "The problem is division. Her digit 7 is right, but it is in the wrong place."), ("The answer should be 7, because 28 ÷ 4 = 7.", "0.28 is less than 1, so a share of it cannot be 7.")], 3,
    "0.28 is 28 hundredths. 28 hundredths ÷ 4 = 7 hundredths = <b>0.07</b>. The check proves it: 0.07 × 4 = 0.28."),
  M("Caleb says <b>5.8 ÷ 4 = 1.4 remainder 2</b>, and he stops. What should he do?", "Write 5.8 as 5.80 and keep dividing. The answer is 1.45.",
    [("Put the remainder after the decimal: 1.42.", "The 2 left over is 2 tenths, not 2 hundredths. Trade it for 20 hundredths and divide by 4."), ("Drop the remainder. The answer is 1.4.", "1.4 × 4 = 5.6, not 5.8. Something is still left to share."), ("Nothing. A remainder is fine with decimals.", "With decimals you never stop at a remainder. Write a zero and keep dividing.")], 1,
    "2 tenths are left. Write 5.8 as 5.80: 20 hundredths ÷ 4 = 5 hundredths. <b>5.8 ÷ 4 = 1.45</b>. Check: 1.45 × 4 = 5.80.")],
  notes=notes(do="He proves each one with an estimate or a multiplication check.", say="These are the three big decimal-division mistakes: the point in the wrong place, a missing placeholder zero, and stopping at a remainder.",
    ask="Which check is fastest for Nalani’s answer?", listen="Multiply back: 0.7 × 4 = 2.8, which is not 0.28.")),
S("tap", kick="Exit ticket", title="Math check", text="On your own. Paper first, then type.", items=[
  wz("9.1", 2, lead="Type the exact quotient. "), ph(56, 7, "Type the quotient. "),
  price("26.40", 6, "Leilani and five friends buy shave ice for <b>$26.40</b> in all. The <b>6</b> friends split the cost equally. How much does each one pay? <b>$____</b>", "Equal shares: total ÷ how many people.")],
  notes=notes(do="Hands off. Note his first answers. Then switch to reading (10:05).", listen="4.55, 0.08 and $4.40. All three right on the first try means he is ready for Pathways Week 17 Math (Saturday on his task list). Watch for 4.5 R1, 0.8 and 44.")),
S("vocab", kick="Word Power", title="Reading words for today", text="Tap each card. Read the word, the meaning and the example out loud.", words=RW,
  notes=notes(do="He reads each card aloud and covers it. Extra time on playwright: Pathways asks him to TYPE it, and it is not spelled “playwrite.”",
    say="Now we switch to drama. A play is a story written to be acted on a stage. In Lesson 6 you punctuated dialogue in a story. A script shows dialogue in a different way.",
    ask="Why would a playwright start a new scene?", listen="The time or the place changes.")),
S("learn", kick="Learn", title="How a play is built", text="A play has no narrator. You learn everything from what the characters say and do. Here is the same moment written two ways.",
  visual=P("<b>In a SCRIPT (a play):</b><br><b>TEO:</b> <i>(grinning)</i> Strawberry popsicles!<br><br><b>In PROSE (a story):</b><br>Teo grinned. “Strawberry popsicles!” he said.<br><br><b>Mixed up (do not do this):</b><br>TEO: “Strawberry popsicles!” he said, grinning."),
  steps=steps("<b>Cast of characters:</b> the list at the very start that names everyone in the play.",
    "<b>Acts and scenes:</b> a play is split into big acts. Each act is split into smaller scenes. A new time or place starts a new scene.",
    "<b>Setting:</b> the time and place. You find it in the stage directions at the start of each scene.",
    "<b>Stage directions:</b> the notes in <i>(parentheses)</i>. They tell actors how to move or how to say a line. Nobody says them out loud.",
    "<b>Dialogue in a script:</b> the speaker’s name, a colon, then the words. NO quotation marks and NO tags like “he said.”",
    "<b>Dialogue in prose:</b> quotation marks and a tag, the way you wrote it in Lesson 6. A narrator tells the actions and can tell a character’s private thoughts."),
  tip="Read the stage directions as carefully as the lines. One word like (gruffly) changes how a line sounds.",
  notes=notes(do="On the whiteboard he turns one prose sentence into a script line: Paloma sighed. “We wait for the sun,” she said. → PALOMA: (sighing) We wait for the sun.",
    say="Script: name, colon, words. Prose: quotation marks and a tag. Never mix them.", ask="Where do the quotation marks go in a script?", listen="Nowhere. The name and the colon show who is talking.")),
S("tap", kick="Read", title="Frost Watch: the morning after", text="Read the scene out loud. You are Teo and Mr. Pryor. Your teacher is Paloma and Abuela Carmen. Do what the stage directions say, but do not read them out loud.", visual=P(SUN), items=[
  F("What time of day is it in this scene? Find it in the first stage direction: ____", ["sunrise", "morning", "dawn", "early morning", "at sunrise", "sunup"], "The first stage direction gives the setting: “The strawberry field at <b>sunrise</b>.”", "Read the stage direction right under the scene heading. It gives the place and the time.", "The sun is just coming up."),
  M("Which stage direction shows that Teo <b>listens</b> to his sister?", "(TEO pulls his hand back and tucks it under his arm.)",
    [("(grinning)", "That tells how Teo says his first line. He has not heard Paloma’s warning yet."), ("(PALOMA laughs for the first time all night.)", "That is about Paloma, later in the scene."), ("(MR. PRYOR walks up the row with a thermos and four cups.)", "That brings a new character on stage. It is not about Teo listening.")], 1,
    "Right after Paloma says “Don’t touch!”, the stage direction shows Teo <b>pulling his hand back</b>. His action shows he listens."),
  F("The words in parentheses tell actors what to do. Actors do NOT say them out loud. They are called stage ____.", ["directions", "direction"], "They are stage <b>directions</b>.", "They direct the actors.", "It starts with d-i-r.")],
  notes=notes(do="Before you read, he points to every stage direction and to each speaker’s name. Then read it aloud together in parts; he acts out his stage directions. Then he answers.",
    ask="Scene 1 of Act One was in the kitchen at night. Why is this a new scene?", listen="A new time (sunrise) and a new place (the field).")),
S("tap", kick="Think", title="What kind of person?", text="A play has no narrator, so use four clues: <b>what</b> a character says, <b>how</b> they say it (the stage direction), what they <b>do</b>, and how <b>others react</b>.", visual=P(SUN), items=[
  M("MR. PRYOR: <i>(gruffly)</i> Brought cocoa. Don’t make a fuss about it. What do his words AND actions reveal about him?", "He sounds grumpy, but he is kind: he walked over at sunrise with cocoa for everyone.",
    [("He is angry at the family and wants them to leave.", "He brought four cups of cocoa. That is a kind thing to do."), ("He is shy and afraid of Abuela Carmen.", "Gruffly means in a rough voice, not a scared one. And he walked right up the row."), ("He does not like cocoa.", "Nothing in the scene says that. He brought it to share.")], 2,
    "(gruffly) tells HOW he talks: rough and short. But what he DOES is bring cocoa, and Teo notices the marshmallows. He is <b>kind under a grumpy voice</b>."),
  M("PALOMA: <i>(sharply)</i> Don’t touch! What does the stage direction tell the actor, and what does it show about Paloma?", "Say it fast and firmly. She is serious about protecting the flowers.",
    [("Say it in a sleepy voice. She is too tired to care.", "Sharply means quick and firm, not sleepy."), ("Say it with a laugh. She thinks Teo is funny.", "She does not laugh until the end of the scene."), ("Whisper it. She does not want Abuela to hear.", "Sharply is not a whisper. She wants Teo to stop right now.")], 0,
    "(sharply) means quick and firm. Then she explains: crack the ice and you crack the flower. She is <b>careful and protective</b> of the crop."),
  M("Which one turns this script line into PROSE correctly? <b>TEO:</b> <i>(whispering to PALOMA)</i> He brought marshmallows too.", "Teo whispered to Paloma, “He brought marshmallows too.”",
    [("TEO: “He brought marshmallows too,” he whispered.", "That mixes the two. Prose has no speaker name and colon."), ("(whispering to Paloma) Teo: He brought marshmallows too.", "That is still a script, with the parts moved around."), ("Teo whispered to Paloma, He brought marshmallows too.", "Prose needs quotation marks around the spoken words.")], 3,
    "In prose, a narrator tells the action (Teo whispered to Paloma) and the spoken words go inside <b>quotation marks</b>.")],
  notes=notes(do="He points to the line or stage direction that proves each answer.", say="Mr. Pryor is the best example: listen to how he talks, then look at what he does.",
    ask="What could a prose narrator tell us about Mr. Pryor that this script cannot?", listen="His private thoughts, for example that he was worried about his neighbors all night.")),
S("tap", kick="Exit ticket", title="Words from memory", text="No word list. Type the answer. Spelling counts.", items=[
  F("A person who writes plays is called a ____.", ["playwright", "a playwright"], "A <b>playwright</b>. It ends in -wright, an old word for a maker.", "It is not spelled “playwrite.” Think of a maker of plays.", "play + wright."),
  F("The written text of a play, with every line and every stage direction, is called the ____.", ["script", "the script"], "It is the <b>script</b>.", "Each actor gets a copy to learn their lines.", "It starts with s-c-r."),
  F("A play is divided into acts. Each act is divided into smaller parts called ____.", ["scenes", "scene"], "They are <b>scenes</b>. A new time or place starts a new scene.", "Scene 1, Scene 2 …", "It starts with s-c-e.")],
  notes=notes(do="No peeking at the vocab slides. A missed word is said three times, spelled out loud, then typed again.", listen="Spelling counts on Pathways: p-l-a-y-w-r-i-g-h-t, s-c-e-n-e-s.")),
S("learn", kick="Wrap-up", title="Two big skills", text="You divided decimals five ways, and you read a play like an actor.",
  steps=steps("<b>Decimal ÷ whole number:</b> estimate, divide, put the decimal point straight up, check by multiplying.",
    "<b>Zeros:</b> a placeholder zero holds a place (0.04). Write a zero to keep dividing (7.40). No remainders.",
    "<b>÷ 10, 100, 1,000:</b> count the zeros and move every digit that many places to the right.",
    "<b>Two steps:</b> Read, Estimate, Divide, Check.",
    "<b>Plays:</b> acts, scenes, cast, stage directions and dialogue. No narrator, so the clues are what characters say and do."),
  tip="Before you type a decimal: does it match my estimate?",
  notes=notes(do="Open the course page together and read this week’s task list, one day at a time.",
    say="Tonight: the after-class lesson and Show What You Know. Thursday: Pathways Week 17 Reading. Friday: Practice, Packet page 1 and your index cards. Saturday: Pathways Week 17 Math. Sunday: Packet page 2. Monday is your retake day, and Tuesday is the Practice set again.",
    ask="Without looking: what is 0.36 ÷ 9, and why?", listen="0.04: 36 hundredths ÷ 9 = 4 hundredths, with a placeholder zero.")),
]

# =============== AFTER-CLASS LESSON ===============
def check_sets():
    s1 = [dw("9.48", 4, lead="Estimate, then divide. "), ph(63, 9, "Type the quotient. "),
      M("Tori says <b>7.5 ÷ 6 = 1.2 remainder 3</b>, and she stops. What should she do?", "Write 7.5 as 7.50 and keep dividing. The answer is 1.25.",
        [("Put the remainder after the decimal: 1.23.", "The 3 left over is 3 tenths. Trade it for 30 hundredths and divide by 6."), ("Drop the remainder. The answer is 1.2.", "1.2 × 6 = 7.2, not 7.5."), ("Nothing. Decimals can have remainders.", "With decimals, write a zero and keep dividing.")], 2,
        "3 tenths are left. Write 7.5 as 7.50: 30 hundredths ÷ 6 = 5 hundredths. <b>7.5 ÷ 6 = 1.25</b>."),
      p10("64.8", 100, "Move the digits. "),
      price("22.50", 6, "A box of <b>6 jars</b> of guava jam costs <b>$22.50</b>. What is the unit price, the cost of one jar? <b>$____</b>"),
      two("13.5", 5, "<b>13.5 liters</b> of mango juice are poured equally into <b>5</b> pitchers. Each pitcher is then poured equally into <b>10</b> cups. How many liters are in each cup?"),
      M("In Script 1, what do Teo’s line “What glove?” and the stage direction <i>(staring at the ceiling)</i> reveal about him?", "He is hiding something and does not want to look at Abuela.",
        [("He really has no idea where the glove is.", "He is holding it behind his back. The first stage direction says he hides one hand."), ("He is angry that Abuela lost her glove.", "Nothing shows anger. He looks away because he feels caught."), ("He is looking for the glove on the ceiling.", "Staring at the ceiling is how he avoids her eyes.")], 0,
        "He hides a hand behind his back and looks away. His words say one thing, but his actions show he is <b>hiding the glove</b>.", P(GLOVE)),
      F("Where does Script 1 take place? Find the setting in the first stage direction: the ____.", ["barn", "the barn", "in the barn"], "“The <b>barn</b>, late afternoon.” The first stage direction gives the place and the time.", "Read the stage direction right under “Scene 3.”", "It is a farm building.", visual=P(GLOVE)),
      M("ABUELA CARMEN: <i>(trying not to smile)</i> Then the puppet can help me pull weeds. What does this stage direction tell the actor to do, and what does it show?", "Hold back a smile. She thinks it is funny and is not really angry.",
        [("Frown and shout. She is furious about the glove.", "Trying not to smile is the opposite of furious."), ("Cry a little. She misses her glove.", "Nothing here is sad. She is hiding a smile."), ("Read the words “trying not to smile” out loud.", "Actors never say stage directions. They do them.")], 3,
        "The actor <b>holds back a smile</b>. It shows Abuela is amused, and she gives Teo a job instead of a scolding.", P(GLOVE)),
      F("A person who writes plays, like the author of Frost Watch, is called a ____.", ["playwright", "a playwright"], "A <b>playwright</b>.", "It ends in -wright, a maker. It is not “playwrite.”", "play + wright.")]
    s2 = [dw("8.61", 3, lead="Estimate first. "), wz("6.9", 2, lead="Write a zero to keep dividing. Type the exact quotient. "),
      M("Kai says <b>0.45 ÷ 9 = 0.5</b>. What went wrong?", "He left out the placeholder zero. 45 hundredths ÷ 9 = 5 hundredths = 0.05.",
        [("Nothing. 0.45 ÷ 9 = 0.5.", "Check: 0.5 × 9 = 4.5, not 0.45."), ("The answer should be 5, because 45 ÷ 9 = 5.", "0.45 is less than 1, so a share of it cannot be 5."), ("He should write a remainder: 0.5 R0.", "There is no remainder. The 5 is in the wrong place.")], 1,
        "0.45 is 45 hundredths. 45 hundredths ÷ 9 = 5 hundredths = <b>0.05</b>. Check: 0.05 × 9 = 0.45."),
      p10("86", 1000, "Fill the empty place with a zero. "),
      metric(925, "grams", "kilograms", 1000, "A tub of poke has a mass of <b>925 grams</b>. What is its mass in kilograms? <b>____ kilograms</b>"),
      two("25.2", 7, "<b>25.2 liters</b> of coconut water are poured equally into <b>7</b> pitchers. Each pitcher is then poured equally into <b>10</b> cups. How many liters are in each cup?"),
      M("In Script 2, Paloma grabs the phone before the second ring and stands very straight. What do these stage directions reveal about her?", "She takes the farm’s business seriously and wants to sound grown-up.",
        [("She is scared of the phone.", "She grabs it fast. That is eager, not scared."), ("She does not want anyone else to talk to her friends.", "It is a business call. She answers “Delgado Farm.”"), ("She is bored and has nothing else to do.", "Bored people do not jump for the phone or stand up straight.")], 3,
        "She hurries, stands straight and uses her grown-up voice. Her actions show she is <b>serious and responsible</b> about the farm.", P(PHONE)),
      F("When does Script 2 take place? Find the time of day in the first stage direction: ____.", ["evening", "the evening", "in the evening", "night"], "“The Delgado kitchen, <b>evening</b>.” The first stage direction gives the place and the time.", "Read the stage direction right under “Scene 4.”", "It comes after the afternoon.", visual=P(PHONE)),
      M("Which one turns this script line into PROSE correctly? <b>ABUELA CARMEN:</b> <i>(calmly)</i> Tell them yes.", "“Tell them yes,” Abuela Carmen said calmly.",
        [("ABUELA CARMEN: “Tell them yes,” she said calmly.", "That mixes the two. Prose has no speaker name and colon."), ("Abuela Carmen said calmly tell them yes.", "Prose needs quotation marks around the spoken words, and a comma."), ("(calmly) Tell them yes, Abuela Carmen.", "That is still a stage direction, and it makes Abuela sound like the listener.")], 0,
        "In prose, the spoken words go inside <b>quotation marks</b>, and a tag (Abuela Carmen said calmly) tells who spoke and how.", P(PHONE)),
      F("The written text of a play, with every line and every stage direction, is the ____.", ["script", "the script"], "It is the <b>script</b>.", "Actors learn their lines from it.", "It starts with s-c-r.")]
    s3 = [dw("7.92", 6, lead="Estimate, then find the quotient. "), ph(54, 6, "Watch the places. "),
      M("Which is the exact quotient for <b>5.1 ÷ 6</b>?", "0.85",
        [("0.8 R3", "Do not stop at a remainder. Write 5.1 as 5.10 and keep dividing."), ("8.5", "Estimate: 5.1 is less than 6, so the quotient is less than 1."), ("0.805", "The 3 tenths left over become 30 hundredths. 30 ÷ 6 = 5 hundredths, with no extra zero.")], 1,
        "51 tenths ÷ 6 = 8 tenths with 3 tenths left. Write 5.10: 30 hundredths ÷ 6 = 5 hundredths. <b>0.85</b>. Check: 0.85 × 6 = 5.10."),
      p10("5.6", 100, "Zeros fill empty places. "),
      price("25.20", 8, "Tutu Mahina sells a tray of <b>8 lilikoʻi tarts</b> for <b>$25.20</b>. What is the unit price, the cost of one tart? <b>$____</b>"),
      two("18.4", 4, "<b>18.4 liters</b> of pineapple juice are poured equally into <b>4</b> pitchers. Each pitcher is then poured equally into <b>10</b> cups. How many liters are in each cup?"),
      M("In Script 3, Mr. Pryor grumbles that the scarecrow “is no use.” Then he straightens the pole and offers to fix its arm. What does this reveal about him?", "He complains, but he is helpful and likes working with Teo.",
        [("He wants to throw the scarecrow away.", "He fixes it instead: he straightens the pole and offers to fix the arm."), ("He is afraid of birds.", "Nothing shows fear. He is annoyed that birds ate the berries."), ("He thinks Teo’s hat is a bad idea.", "He almost smiles and tells Teo to hold it steady.")], 2,
        "His words grumble, but his actions help: he fixes the pole, almost smiles and stays to fix the arm. He is <b>gruff but helpful</b>.", P(CROW)),
      F("Which character holds a hammer at the start of Script 3? Type the name: ____", ["Mr. Pryor", "Mr Pryor", "Pryor", "Mister Pryor"], "The first stage direction says “<b>MR. PRYOR</b> holds a hammer.”", "Read the stage direction right under “Scene 5.”", "He is the neighbor.", visual=P(CROW)),
      M("Dana says the actor who plays Mr. Pryor should say the words “clearing his throat” out loud. Is she right?", "No. Stage directions tell the actor what to DO. He clears his throat, then says the line.",
        [("Yes. Every word in a script is spoken.", "Stage directions are never spoken. They are instructions for the actors."), ("Yes, but only in a whisper.", "Not even in a whisper. The actor does the action."), ("No. Stage directions are only for the people who build the stage.", "Actors use them too: they tell how to move and speak.")], 0,
        "Stage directions are <b>instructions</b>. The actor clears his throat and then says, “Hold it steady, then.”", P(CROW)),
      F("Each act of a play is divided into smaller parts. A new time or a new place starts a new ____.", ["scene", "scenes"], "A new <b>scene</b>.", "Scene 1, Scene 2 …", "It starts with s-c-e.")]
    return [s1, s2, s3]

slides = [
S("hello", title="Market Morning in Honolulu: On Your Own", text="In class you divided decimals at Leilani’s market and read a new scene from the play Frost Watch. Now you do it on your own. Keep paper and a pencil next to you. Estimate before you divide, and check by multiplying.", visual=EM("🍍🧃💵🎭")),
S("talk", kick="Say it", title="Explain it out loud", text="Say these to a grown-up, or say them out loud to yourself.",
  prompts=["Where does the decimal point go in the quotient? How does an estimate help?", "Why is 0.36 ÷ 9 equal to 0.04 and not 0.4?", "What do you do when a decimal division has something left over?", "How is a script different from a story written in prose?"],
  starters=["The decimal point goes … and my estimate tells me …", "36 hundredths ÷ 9 is … so …", "I write a … and keep …", "A script has … but prose has …"]),
S("vocab", kick="Word Power", title="Review your words", text="Say the meaning out loud first. Then flip the card to check yourself.", words=MW + RW),
S("learn", kick="Remember", title="Estimate, divide, point straight up, check", text="<b>9.24 ÷ 4</b>", visual=ldiv("9.24", 4),
  steps=steps("<b>Estimate:</b> 8 ÷ 4 = 2, so the answer is a bit more than 2.",
    "<b>Divide and put the point straight up:</b> 9.24 ÷ 4 = <b>2.31</b>. Check: 2.31 × 4 = 9.24.",
    "<b>Zeros:</b> 0.32 ÷ 4 = 0.08 (a placeholder zero). 6.2 ÷ 4 = 1.55 (write 6.20 and keep going).",
    "<b>÷ 10, 100, 1,000:</b> count the zeros and move every digit that many places to the right. 460 ÷ 100 = 4.6. 3 ÷ 1,000 = 0.003.",
    "<b>Two steps:</b> Read, Estimate, Divide, Check."),
  tip="cm → m: ÷ 100 · g → kg: ÷ 1,000 · mL → L: ÷ 1,000 · mm → cm: ÷ 10"),
S("tap", kick="Try it", title="Divide it", text="Estimate first. Point straight up.", items=[
  dw("9.75", 3, lead="Find the quotient: "),
  dw("9.5", 5, "Tutu Mahina packs <b>9.5 kilograms</b> of mangoes equally into <b>5</b> baskets. How many kilograms go in each basket?", ("kg", "kilograms")),
  M("Estimate, then choose. Which is the correct quotient for <b>17.6 ÷ 8</b>?", "2.2",
    [("22", "Estimate: 16 ÷ 8 = 2. 22 is far too big. The decimal point is missing."), ("0.22", "Estimate: 16 ÷ 8 = 2. 0.22 is far too small."), ("2.02", "Check: 2.02 × 8 = 16.16, not 17.6.")], 3,
    "Estimate: 16 ÷ 8 = 2. 176 ÷ 8 = 22, and the decimal point goes straight up: <b>2.2</b>. Check: 2.2 × 8 = 17.6.")]),
S("tap", kick="Try it", title="Zeros to the rescue", text="A placeholder zero, or write a zero and keep going?", items=[
  ph(18, 6), wz("2.7", 2), ph(40, 8, "Careful with the places. "), wz("3.9", 6)]),
S("tap", kick="Try it", title="Move the digits", text="Count the zeros in the divisor.", items=[
  p10("12.5", 10), p10("905", 1000), p10("0.7", 100, extra=" Fill the empty places with zeros."), missdiv("57.1", 10)]),
S("tap", kick="Try it", title="Prices and labels", text="Unit price: divide the total. Small unit to big unit: divide.", items=[
  price("13.80", 4, "A pack of <b>4 coconuts</b> costs <b>$13.80</b>. What is the unit price, the cost of one coconut? <b>$____</b>"),
  metric(85, "centimeters", "meters", 100, "The pole that holds up the price sign is <b>85 centimeters</b> long. How many meters is that? <b>____ meters</b>"),
  metric(3600, "milliliters", "liters", 1000, "Mr. Haddad’s juice cooler holds <b>3,600 milliliters</b>. How many liters is that? <b>____ liters</b>")]),
S("tap", kick="Try it", title="Two-step jobs", text="Read, Estimate, Divide, Check.", items=[
  two("27.6", 6, "<b>27.6 liters</b> of guava juice are poured equally into <b>6</b> pitchers. Each pitcher is then poured equally into <b>10</b> cups. How many liters are in each cup?"),
  F("A bag of <b>3 pineapples</b> costs <b>$19.50</b>. A box of <b>5 pineapples</b> costs <b>$31.25</b>. How much LESS does one pineapple cost in the box of 5? <b>$____</b>", ["0.25", ".25", "25 cents"],
    "Step 1: $19.50 ÷ 3 = $6.50 for one. Step 2: $31.25 ÷ 5 = $6.25 for one. Step 3: $6.50 − $6.25 = <b>$0.25</b> less.", "Find the unit price for the bag and for the box. Then subtract.", "$19.50 ÷ 3 = $6.50.", "Example: 0.10")]),
S("tap", kick="Read", title="Frost Watch: the farm stand", text="Read the scene. Read the stage directions as carefully as the lines.", visual=P(STAND), items=[
  F("Where does this scene take place? Find the setting in the first stage direction: the Delgado farm ____.", ["stand", "farm stand"], "“The Delgado farm <b>stand</b>, Saturday morning.” A new place and time, so it is a new scene.", "Read the stage direction right under the scene heading.", "It is where they sell the berries."),
  M("Which stage direction shows the PROBLEM with Teo’s idea?", "(The tower wobbles. PALOMA catches the top basket just in time.)",
    [("(counting coins)", "That shows what Paloma is doing. It is not about the tower."), ("(MR. PRYOR stops at the table. He frowns at the sign.)", "That brings Mr. Pryor into the scene. The tower problem came earlier."), ("(pointing at himself with both thumbs)", "That shows Teo is proud of the sign.")], 2,
    "Teo’s tower of baskets almost falls. The stage direction <b>(The tower wobbles …)</b> shows the problem."),
  M("Mr. Pryor pays too much and says, “No, I didn’t.” What do his words and actions reveal?", "He wants to help the family but does not want to be thanked.",
    [("He is bad at counting money.", "He says “No, I didn’t” without even looking. He did it on purpose."), ("He thinks the berries cost too much.", "He bought six baskets and left extra money."), ("He is angry about the sign.", "He frowns at first, but then he buys six baskets.")], 0,
    "He leaves before Paloma can make change and will not turn around. He is <b>generous in a quiet, gruff way</b>.")]),
S("tap", kick="Try it", title="Script or prose?", text="Script: name, colon, words. Prose: a narrator, quotation marks and a tag.", visual=P(STAND), items=[
  M("Which one turns this script line into PROSE correctly? <b>TEO:</b> <i>(pointing at himself with both thumbs)</i> Me.", "Teo pointed at himself with both thumbs. “Me,” he said.",
    [("TEO: “Me,” he said, pointing at himself.", "That mixes the two. Prose has no speaker name and colon."), ("Teo pointed at himself with both thumbs. Me, he said.", "Prose needs quotation marks around the spoken word."), ("(pointing) Teo said me.", "That keeps the stage direction and drops the quotation marks.")], 1,
    "A narrator tells the action in a sentence, and the spoken word goes inside <b>quotation marks</b> with a tag."),
  M("What can a prose narrator do that a script usually CANNOT do?", "Tell a character’s private thoughts directly.",
    [("Show the words a character speaks.", "Both can do that. A script uses the name and a colon."), ("Tell where the scene takes place.", "Both can. A script does it in the stage directions."), ("Have more than one character.", "Both can have many characters.")], 3,
    "A narrator can write “Paloma wondered why he paid so much.” In a script, we only know a <b>thought</b> if a character says it or shows it."),
  F("In a script, the speaker’s name is followed by a punctuation mark. Type its name: ____", ["colon", "a colon", ":"], "A <b>colon</b> ( : ) comes after the speaker’s name. A script uses no quotation marks.", "Look at “PALOMA:” in the scene. What is the mark after her name?", "It looks like two dots.")]),
S("tap", kick="Word Power", title="Use your words", text="Type the word from memory.", items=[
  F("A box of 4 pineapples costs $27.00, so ONE pineapple costs $6.75. The cost of one item is its unit ____.", ["price", "unit price"], "The cost of one item is the unit <b>price</b>.", "It is what you pay for ONE.", "It starts with p-r."),
  F("In 0.07, the 0 in the tenths place holds the spot so the 7 stays in the hundredths place. It is a ____ zero.", ["placeholder", "place holder", "placeholder zero"], "It is a <b>placeholder</b> zero.", "It holds a place.", "It starts with p-l-a-c-e."),
  F("The list at the start of a play that names every character is the ____ of characters.", ["cast", "cast of characters"], "It is the <b>cast</b> of characters.", "The actors in a play are also called the ____.", "It has 4 letters."),
  F("A chapter book tells its story in sentences and paragraphs, with a narrator. That kind of writing is called ____.", ["prose"], "Ordinary story writing is <b>prose</b>.", "It is not a script and not a poem.", "It starts with p-r-o.")]),
S("recall", kick="Remember", title="Lessons 9 and 11", text="Keep these skills sharp.", items=[
  F("Lesson 11 (share it): <b>1/6 ÷ 7 = ____</b>", ["1/42"], "Keep the 1 on top and multiply the denominator: 6 × 7 = 42. <b>1/42</b>", "A share is a smaller fraction. Multiply the denominator.", "6 × 7 = 42.", PH_F),
  F("Lesson 11 (how many fit): <b>4 ÷ 1/9 = ____</b>", ["36"], "Each whole has 9 ninths, and there are 4 wholes: 4 × 9 = <b>36</b>.", "Count the ninths in 4 wholes.", "4 × 9.", PH_N),
  F("Lesson 9: <b>5 pounds = ____ ounces</b>", ["80", "80 oz"], "Big unit to small unit: multiply. 5 × 16 = <b>80</b> ounces.", "1 pound = 16 ounces. Multiply.", "5 × 16.", PH_N)]),
S("check", title="Show What You Know", sets=check_sets()),
]

# =============== PRACTICE ===============
practice = {"intro": "Three tries on each one. Only your first try counts. Estimate first, put the decimal point straight up, and check by multiplying.", "questions": [
  F("Lesson 11 review. <b>1/7 ÷ 4 = ____</b>", ["1/28"], "Keep the 1 on top and multiply the denominator: 7 × 4 = 28. <b>1/28</b>", "A share is a smaller fraction. Multiply the denominator.", "7 × 4 = 28.", PH_F),
  F("Lesson 11 review. <b>6 ÷ 1/8 = ____</b>", ["48"], "Each whole has 8 eighths, and there are 6 wholes: 6 × 8 = <b>48</b>.", "Count the eighths in 6 wholes.", "6 × 8.", PH_N),
  dw("8.76", 4), ph(16, 2), wz("8.6", 4), p10("730", 100), missdiv("2,480", 1000),
  price("44.10", 7, "Caleb buys <b>7 bags</b> of dried pineapple for <b>$44.10</b>. Each bag costs the same. What is the price of one bag? <b>$____</b>"),
  metric(2350, "milliliters", "liters", 1000, "A glass jug holds <b>2,350 milliliters</b> of lemonade. How many liters is that? <b>____ liters</b>"),
  two("16.8", 8, "<b>16.8 liters</b> of orange juice are poured equally into <b>8</b> pitchers. Each pitcher is then poured equally into <b>10</b> cups. How many liters are in each cup?"),
  M("A script says: <b>NOOR:</b> <i>(slamming her book shut)</i> Fine. I’ll go. What does the stage direction show?", "Noor is upset, even though her words say “Fine.”",
    [("Noor is happy to go.", "Slamming a book shows she is upset."), ("Noor has finished reading her book.", "Slamming it shut shows a feeling, not a finished book."), ("The actor should say “slamming her book shut.”", "Actors do stage directions. They do not say them.")], 1,
    "Her words say “Fine,” but her action (slamming the book) shows she is <b>upset</b>. Read the stage directions as carefully as the lines."),
  F("In a play, the notes in parentheses that tell actors how to move or speak are called ____ directions.", ["stage", "stage directions"], "They are <b>stage</b> directions.", "They tell what happens on the ____.", "It starts with s-t-a.")]}

# =============== PACKET ===============
packet = {"title": TITLE, "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.", "items": [
   {"type": "bank", "words": ["unit price", "placeholder zero", "script", "playwright", "stage directions", "scene"]},
   {"type": "fill", "text": "1. The cost of ONE item is its ____________________.", "lines": 0},
   {"type": "fill", "text": "2. In 0.04, the 0 in the tenths place is a ____________________.", "lines": 0},
   {"type": "fill", "text": "3. The written text of a play is called the ____________________.", "lines": 0},
   {"type": "fill", "text": "4. A ____________________ is a person who writes plays.", "lines": 0},
   {"type": "fill", "text": "5. Notes in (parentheses) that tell actors what to do are ____________________.", "lines": 0}]},
 {"title": "Part 2: Divide decimals", "directions": "Estimate first. Put the decimal point straight up. Check by multiplying.", "items": [
   {"type": "fill", "text": "6. 51.6 ÷ 10 = ______&nbsp;&nbsp;&nbsp;&nbsp;7. 51.6 ÷ 100 = ______&nbsp;&nbsp;&nbsp;&nbsp;8. 9 ÷ 1,000 = ______", "lines": 0},
   boxes(["<b>9.</b> Use long division: <b>9.28 ÷ 4</b><br><br><br><br><br>9.28 ÷ 4 = ______&nbsp;&nbsp;Check: ______ × 4 = ______",
          "<b>10.</b> Write a zero and keep dividing: <b>9.4 ÷ 4</b><br><br><br><br><br>9.4 ÷ 4 = ______&nbsp;&nbsp;Check: ______ × 4 = ______"], "2.0"),
   {"type": "choice", "text": "11. Circle the correct quotient for 0.72 ÷ 8.", "options": ["0.9", "0.09", "9", "0.009"]},
   {"type": "write", "text": "12. Mako says 8.52 ÷ 4 = 21.3. Use an estimate to explain why he is wrong. Then write the right quotient.", "lines": 3}]}],
 [{"title": "Part 3: Leilani's market jobs", "directions": "Show your work in each box. Read, Estimate, Divide, Check.", "items": [
   boxes(["<b>13.</b> A box of 6 mangoes costs $10.50. What is the unit price?<br><br><br>$________",
          "<b>14.</b> The market banner is 385 centimeters long. How many meters is that?<br><br><br>________ meters",
          "<b>15.</b> 17.4 liters of juice go equally into 6 pitchers. Each pitcher fills 10 cups. How much is in each cup?<br>________ liter",
          "<b>16.</b> Change the units.<br><br>780 g = ________ kg<br><br>4,050 mL = ________ L"], "1.3")]},
  {"title": "Part 4: Read the script", "directions": "<b>Scene 6</b> <i>(The packing shed, morning. PALOMA tapes a box shut. TEO draws a face on it.)</i><br><b>PALOMA:</b> <i>(sighing)</i> Those are for the grocery store, Teo.<br><b>TEO:</b> <i>(still drawing)</i> Everybody likes a happy box.<br><i>(ABUELA CARMEN studies the face and nods.)</i> <b>ABUELA CARMEN:</b> Draw one on every box.", "items": [
   {"type": "fill", "text": "17. Setting. Place: ____________________&nbsp;&nbsp;Time: ______________", "lines": 0},
   {"type": "fill", "text": "18. Copy the stage direction that tells HOW Paloma says her line: ______________", "lines": 0},
   {"type": "choice", "text": "19. Abuela’s nod and her line show that she …", "options": ["is angry at Teo", "likes Teo’s idea", "wants a new box"]},
   {"type": "write", "text": "20. Rewrite Paloma’s line and Teo’s line as PROSE (a story). Tell the actions in sentences. Use quotation marks and tags like <i>said</i> or <i>sighed</i>.", "lines": 5}]}]]}

# =============== TEACHER ===============
teacher = {
 "objective": "Math (35 min): Ethan warms up with Lesson 11 (dividing with unit fractions), then divides a decimal by a whole number with grid-paper ones and tenths (3.6 ÷ 3 = 1.2) and with long division (8.52 ÷ 4 = 2.13: estimate, divide, decimal point straight up, check by multiplying), uses a placeholder zero (0.36 ÷ 9 = 0.04) and writes a zero to keep dividing instead of stopping at a remainder (7.4 ÷ 4 = 1.85), divides by 10, 100 and 1,000 by moving every digit one, two or three places on a place-value strip, finds a unit price ($27.00 ÷ 4 = $6.75), changes small metric units to big ones (Lesson 9), and solves Pathways-style two-step problems with the same four steps each time (Read, Estimate, Divide, Check). Reading (25 min): he names the parts of a play (script, playwright, cast of characters, act, scene, setting, stage directions, dialogue), reads a new scene from Frost Watch aloud in parts, uses what characters say, how they say it and what they do to tell what they are like, turns a script line into prose and back (building on the dialogue punctuation of Lesson 6), and types the reading words from memory.",
 "materials": ["The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
   "Grid paper, cut before class: 3 squares that are 10 by 10 (ones) and 6 strips that are 1 by 10 (tenths), for 3.6 ÷ 3 at 9:38",
   "A place-value strip (a sheet of paper turned sideways with six boxes labeled hundreds, tens, ones, tenths, hundredths, thousandths and a dot drawn between ones and tenths) and 5 digit cards cut from index cards: 5, 1, 7, 0, 0 (9:49)",
   "10 blank index cards (Word Power: he writes the words in class and finishes the meanings on Friday)",
   "Whiteboard and marker ($27.00 ÷ 4 at 9:30 and again at 9:53; one prose sentence turned into a script line at 10:08)",
   "Pencil and paper"],
 "plan": plan([
   (2, "MATH (35 min) · Hello + four pineapples", "Class slides 1–2. Is one pineapple more than $6? More than $7? Write $27.00 ÷ 4 on the whiteboard and leave it up."),
   (4, "Warm-up: his misses first (Lesson 11)", "Class slide 3. 1/8 ÷ 5, 5 ÷ 1/7, the dried-mango share (1/12 pound), then the tenths place in 8.52. One extra of any kind he missed on Lesson 11."),
   (2, "Math words", "Class slide 4. Place value, placeholder zero, unit price. He writes each word on an index card."),
   (6, "Hands-on: a decimal ÷ a whole number", "Class slides 5–6. Deal 3 squares and 6 strips into 3 piles (1.2). Long division for 8.52 ÷ 4 with the decimal point straight up. Then 7.35 ÷ 5, the guava juice (1.4) and the estimate for 25.2 ÷ 7."),
   (5, "Two tricky cases", "Class slides 7–8. Placeholder zero (0.36 ÷ 9 = 0.04) and write a zero (7.4 ÷ 4 = 1.85). Then 0.27 ÷ 3, 8.7 ÷ 6 and 0.48 ÷ 8, each checked by multiplying."),
   (4, "Dividing by 10, 100 and 1,000", "Class slides 9–10. Digit cards 5, 1, 7 slide right on the place-value strip. Then 83.4 ÷ 10, 6.2 ÷ 100, 48 ÷ 1,000 and the missing divisor."),
   (4, "Money and metric units", "Class slides 11–12. Finish $27.00 ÷ 4 = $6.75 from the whiteboard. Small unit to big unit: divide. Then the papayas ($3.75), the rope (4.75 m) and the nuts (0.62 kg)."),
   (3, "Two steps: Read, Estimate, Divide, Check", "Class slides 13–14. 14.4 L into 6 pitchers, then 10 cups (0.24 L). Then the lilikoʻi juice (0.25 L) and the two mango boxes ($0.10)."),
   (2, "Find the mistake", "Class slide 15. 9.36 ÷ 3 is not 31.2, 0.28 ÷ 4 is not 0.7, and 5.8 ÷ 4 does not stop at a remainder."),
   (3, "Math exit ticket", "Class slide 16 on his own: 9.1 ÷ 2, 0.56 ÷ 7 and the shave ice ($4.40). Note his first answers."),
   (3, "READING (25 min) · Reading words", "Class slide 17. Script, playwright, cast of characters, act, scene, stage directions, prose. He spells playwright out loud."),
   (4, "How a play is built", "Class slide 18. Script next to prose next to the mixed-up version. He turns one prose sentence into a script line on the whiteboard."),
   (7, "Read: Frost Watch, the morning after", "Class slide 19. Read the scene aloud in parts (he is Teo and Mr. Pryor). He does the stage directions and does not read them aloud. Then the three questions."),
   (5, "What kind of person?", "Class slide 20. Four clues: what they say, how they say it, what they do, how others react. Mr. Pryor, Paloma, and one line turned into prose."),
   (3, "Words from memory", "Class slide 21. Playwright, script and scenes typed with no peeking."),
   (3, "Wrap-up + task list", "Class slide 22. He explains 0.36 ÷ 9. Open the course page and read the task list together.")]),
 "watch": [
   "<b>The decimal point:</b> 8.52 ÷ 4 = 21.3 or 213. He writes the point in the quotient FIRST, straight above the one in the dividend, and compares with his estimate (8 ÷ 4 = 2).",
   "<b>Missing placeholder zero:</b> 0.27 ÷ 3 = 0.9. He says the dividend in hundredths (27 hundredths ÷ 3 = 9 hundredths) and checks by multiplying: 0.9 × 3 = 2.7.",
   "<b>Stopping at a remainder:</b> 7.4 ÷ 4 = 1.8 R2. Decimals never take a remainder: he writes a zero (7.40) and keeps dividing. Lesson 2 habits come back here.",
   "<b>Dividing by 10, 100, 1,000:</b> moving the wrong number of places, or adding zeros (48 ÷ 1,000 = 48,000). The digits move RIGHT, one place for each zero, and zeros fill empty places (0.048).",
   "<b>Metric direction:</b> small unit to big unit is division (620 g = 0.62 kg). He asks, “Is the new unit bigger? Then the number gets smaller.”",
   "<b>Pathways Week 17 Math:</b> it opens with a unit-fraction warm-up, gives only 2 tries, and only the first try earns points. Money answers go in the box after the $ sign; “write a zero to keep dividing” questions want the exact quotient (1.35, not 1.3 R2); missing-divisor questions want 10, 100 or 1,000. Its <b>Fix the Sentence</b> rounds want the same words in the same order with only capitals, punctuation or one grammar mistake fixed (quotation marks around a question, its and it’s, commas in a series, verbs that agree, capitals for Honolulu and Hawaii).",
   "<b>Script and prose:</b> he puts quotation marks or “he said” in a script line, or forgets them in prose. Script: name, colon, words, with the action in a stage direction. Prose: a narrator, quotation marks and a tag (Lesson 6).",
   "<b>Stage directions:</b> he reads them aloud as if they were lines, or skips them. They are instructions. One word, like (gruffly) or (sharply), changes what a line means.",
   "<b>Pathways Week 17 Reading:</b> it reads two scenes of Frost Watch (Act One) and a prose version of one scene, asks what lines and stage directions reveal about each character, compares the play with the prose version (what the prose adds and leaves out), and has him retype sentences and turn script lines into story sentences with quotation marks. He types playwright, script and scenes, and spelling counts. Our class scenes are new ones (Act Two), so nothing on Pathways is given away."],
 "packet_key": [
   {"item": "1", "answer": "unit price"}, {"item": "2", "answer": "placeholder zero"}, {"item": "3", "answer": "script"}, {"item": "4", "answer": "playwright"}, {"item": "5", "answer": "stage directions (scene is the extra choice)"},
   {"item": "6", "answer": "5.16"}, {"item": "7", "answer": "0.516"}, {"item": "8", "answer": "0.009"},
   {"item": "9", "answer": "2.32 (928 ÷ 4 = 232, decimal point straight up). Check: 2.32 × 4 = 9.28."},
   {"item": "10", "answer": "2.35 (9.4 = 9.40; 94 tenths ÷ 4 = 23 tenths with 2 tenths left; 20 hundredths ÷ 4 = 5 hundredths). Check: 2.35 × 4 = 9.40."},
   {"item": "11", "answer": "0.09 (72 hundredths ÷ 8 = 9 hundredths)"},
   {"item": "12", "answer": "8.52 is about 8, and 8 ÷ 4 = 2, so the quotient must be close to 2. 21.3 is about ten times too big: the decimal point is in the wrong place. The right quotient is 2.13."},
   {"item": "13", "answer": "$1.75 ($10.50 ÷ 6; check 1.75 × 6 = 10.50)"},
   {"item": "14", "answer": "3.85 meters (385 ÷ 100)"},
   {"item": "15", "answer": "0.29 liter (17.4 ÷ 6 = 2.9 liters in a pitcher; 2.9 ÷ 10 = 0.29)"},
   {"item": "16", "answer": "0.78 kg (780 ÷ 1,000) and 4.05 L (4,050 ÷ 1,000)"},
   {"item": "17", "answer": "Place: the packing shed. Time: morning."},
   {"item": "18", "answer": "(sighing)"},
   {"item": "19", "answer": "likes Teo’s idea"},
   {"item": "20", "answer": "Any correct prose version with a narrator, quotation marks and tags, and no speaker names with colons. For example: Paloma sighed as she taped the box shut. “Those are for the grocery store, Teo,” she said. Teo kept drawing. “Everybody likes a happy box,” he said."}],
 "notes": "<b>For you only (do not share with Ethan):</b> dividing decimals rests on three earlier lessons: long division (Lesson 2), decimal places (Lesson 4) and metric conversions (Lesson 9). The warm-up reviews Lesson 11 (dividing with unit fractions): before class, check his Lesson 11 Show What You Know score and his Pathways Week 16 scores; if Lesson 11 is under 85, do one extra share and one extra count on the whiteboard and ask “What do I HAVE?”; if a Pathways Week 16 score is under 85, add a retake to the Monday line of his task list. His long-division habit of writing a remainder is the thing most likely to cost him points this week, so the second tricky case (write a zero and keep going) gets the most practice, and every answer is checked by multiplying. The reading block is drama. Reading is a strength, and reading a script aloud in parts is the fastest way in: give him the two liveliest parts (Teo and Mr. Pryor). The scenes in class, in the after-class lesson, in Practice and in Show What You Know are new KCE scenes with the Frost Watch family (Act Two and after), so the Pathways scenes stay fresh for Thursday. Typed answers and words from memory are still his weak spots, so most items are typed and the 10 Word Power words go on index cards on Friday. All 10 are new to him. <b>Finish:</b> if all three math exit-ticket problems are right on the first try, he is ready for Pathways Week 17 Math (Saturday on his task list, aim for 85). Pathways Week 17 Reading is on Thursday. Monday is his retake day for either Pathways lesson under 85. The family prints the Packet at home on Friday. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). If he scores under 85, open the Formspree missed list at the start of your next lesson together: a decimal point in the wrong place means estimating out loud before three more divisions; a missing placeholder zero means saying the dividend in hundredths; a remainder means writing the zero in a different color; a miss on 10, 100 or 1,000 means the digit cards; a missed drama question means reading one short script aloud and naming each part. The Optional Math Foundations and Social Studies links are self-paced and never block his next lesson. Promotion skill this lesson moves: divide decimals (MA.5.NSO.2.3, 2.4, 2.5)."}

L = {"student": "ethan", "n": 12, "title": TITLE,
 "goal": "I can divide a decimal by a whole number, use zeros to finish a division, divide by 10, 100 and 1,000, and solve money and metric problems. I can read a play and use its scenes, stage directions and dialogue to understand the characters.",
 "card": {"desc": "You help Leilani at a Saturday farmers market in Honolulu: you <b>divide decimals</b> by whole numbers (8.52 ÷ 4 = 2.13), use a <b>placeholder zero</b> (0.36 ÷ 9 = 0.04), write a zero to keep dividing (7.4 ÷ 4 = 1.85), divide by 10, 100 and 1,000, and find a <b>unit price</b>. Then you read new scenes from the play Frost Watch and learn how <b>scenes</b>, <b>stage directions</b> and <b>dialogue</b> show what characters are like (Pathways Week 17)."},
 "win": "Every pitcher poured evenly, every price fair, and every stage direction followed. Take a bow!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": task_list(12, 17, WORDS,
   "Estimate first, put the decimal point straight up, write a zero instead of a remainder, and check by multiplying.",
   "Use what you learned in class: scenes, stage directions, dialogue, and the difference between a script and prose."),
 "also": [
  {"label": "Pathways Week 17 Math: Market Morning in Honolulu", "url": PW + "week17/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Estimate first, put the decimal point straight up, write a zero instead of a remainder, and check by multiplying. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "Pathways Week 17 Reading: Frost Watch", "url": PW + "week17/reading.html", "how": "Do this on Thursday (it is on your task list). You read new Frost Watch scenes in class, so you already know the family. Read the stage directions as carefully as the lines, and read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "Decimal Depot, Lesson 7: Decimal Word Problems", "url": "https://kingcretot.github.io/KCE_Math_Foundations/World%204%20-%20Decimal%20Depot/MathFoundations_DecimalDepot_Lesson7.html", "how": "Optional. Use it if decimal word problems still feel shaky. If it is locked, type 1111."},
  {"label": "OPTIONAL · Social Studies Week 11: Westward Expansion and Indigenous Removal", "url": PW + "week11/socialstudies.html", "how": OPT}]}
save(L)
