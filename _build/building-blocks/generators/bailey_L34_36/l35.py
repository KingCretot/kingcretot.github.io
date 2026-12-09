import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/bailey_L34_36")
from lib import *

FLY = ("<b>Mini-Golf: Family Fun Flyer</b> (Dad picked it up for Saturday)<br>(1) Play all 18 holes for $13 a player. (2) Each player gets a club, a ball and a scorecard. "
       "(3) If it rains, your game moves to another day at no extra cost. (4) Although the course looks short, most groups need about an hour to finish. "
       "(5) Big groups are welcome: we have room for 25 players at a time.")
SLIP = ("<b>Rosa's Kitchen: Order Slip</b> (stuck on the fridge)<br>(1) Welcome dinner for Friday evening: 14 plates. (2) Each plate is $23. "
        "(3) If you add a guest, the price for each plate stays the same. (4) Although we are <b>shopping</b> for fresh food all week, we cook everything on Friday. (5) Thank you for your order!")
VOC = [
 {"word": "mismatch", "pos": "noun", "emoji": "🧩", "meaning": "Two things that should be the same but are not.", "example": "A quotient of 26 when you expected 27 is a <b>mismatch</b>."},
 {"word": "double-check", "pos": "verb", "emoji": "🔁", "meaning": "To check something a second time, in a different way, to be sure it is right.", "example": "I multiplied, and then I divided to <b>double-check</b>."},
 {"word": "reverse", "pos": "verb", "emoji": "↩️", "meaning": "To go backward; to undo what was just done.", "example": "Division can <b>reverse</b> a multiplication and take you back to where you started."},
 {"word": "error", "pos": "noun", "emoji": "❌", "meaning": "A mistake.", "example": "One wrong digit in the first row is an <b>error</b> that changes the whole answer."},
 {"word": "detect", "pos": "verb", "emoji": "🔍", "meaning": "To notice or find something that is hard to see.", "example": "A division check can <b>detect</b> a small mistake that an estimate misses."},
 {"word": "fee", "pos": "noun", "emoji": "💵", "meaning": "The money you pay to do something or to use something.", "example": "The mini-golf <b>fee</b> is $13 for each player."},
 {"word": "receipt", "pos": "noun", "emoji": "🧾", "meaning": "A slip of paper that shows what you bought and how much you paid.", "example": "Mom kept the <b>receipt</b> from the mini-golf course."},
]
def chk(a, b, wrong):
    q, r = divmod(wrong, b); assert r and a * b != wrong; return q, r
def divq2(who, a, b):
    p = a * b
    return F(f"{who} multiplied {a} × {b} and got {c(p)}. Check it with division: <b>{c(p)} ÷ {b}</b> = ____", [a], f"{c(p)} ÷ {b} = <b>{a}</b>. That is the other factor, so {a} × {b} = {c(p)} is right.",
             "Use long division. If the product is right, the quotient is the other factor.", f"What times {b} is close to {str(p)[:2] if int(str(p)[:2]) >= b else str(p)[:3]}?", visual=LD(ld(p, b, blank=True)))
def divq(a, b, lead=None, hint=None):
    """fill: check a × b = p by dividing p ÷ b"""
    p = a * b
    return F((lead or "Check it with division") + f": <b>{c(p)} ÷ {b}</b> = ____", [a], f"{c(p)} ÷ {b} = <b>{a}</b>. That is the other factor, so {a} × {b} = {c(p)} is right.",
             f"Use long division. The quotient should be the other factor.", hint or f"What times {b} is close to {str(p)[:2] if int(str(p)[:2]) >= b else str(p)[:3]}?", visual=LD(ld(p, b, blank=True)))
def exq(a, b, lead="Estimate first. Then multiply on paper"):
    return F(f"{lead}: <b>{a} × {b}</b> = ____", N(a * b),
             f"Estimate: {ES(a, b)}. Then {a} × {b % 10} = {c(a * (b % 10))} and {a} × {b // 10 * 10} = {c(a * (b // 10 * 10))}. {c(a * (b % 10))} + {c(a * (b // 10 * 10))} = <b>{c(a * b)}</b>.",
             f"Your estimate is {c(est(a, b))}. Use the standard algorithm: ones row, then the zero placeholder and the tens row.", "Second row: write the zero placeholder first.")
def which(a, b, pos):
    p = a * b
    ch = [f"{c(p)} ÷ {b}", f"{a} ÷ {b}", f"{c(p)} × {b}", f"{c(p)} − {b}"]
    no = [None, "That divides one factor by the other. Start with the product.", "That multiplies again. To undo multiplying, divide.", "Subtracting once does not undo multiplying. Divide the product by a factor."]
    order = [0, 1, 2, 3]; order.insert(pos, order.pop(0))
    return M(f"Which one checks <b>{a} × {b} = {c(p)}</b>?", [ch[i] for i in order], pos, f"Division undoes multiplication. Divide the product by one factor: {c(p)} ÷ {b} = {a}, the other factor.", [no[i] for i in order])
def means(who, a, b, wrong, pos):
    q, r = chk(a, b, wrong)
    ch = [f"{who}'s product is not right. The quotient should be exactly {a}, with no remainder.", f"{who}'s product is right, because {q} is close to {a}." if q != a else f"{who}'s product is right, because the quotient is {a}.",
          f"The right product is {c(wrong)} + {r}.", f"{who} should have divided by {a} instead."]
    no = [None, "Close is not enough for this check. The quotient must be the other factor exactly, with no remainder." if q != a else f"The quotient is {a}, but there is a remainder. A right product divides with nothing left over.",
          f"The remainder does not tell you how far off the product is in that way. Multiply again: {a} × {b} = {c(a * b)}.", f"Dividing by {a} works too, but it would also leave a remainder, because {c(wrong)} is not {a} × {b}."]
    order = [0, 1, 2, 3]; order.insert(pos, order.pop(0))
    return M(f"{who} says <b>{a} × {b} = {c(wrong)}</b>. To check, she divides: <b>{c(wrong)} ÷ {b} = {q} R {r}</b>. What does that tell her?", [ch[i] for i in order], pos,
             f"If {c(wrong)} were right, {c(wrong)} ÷ {b} would be exactly {a}. It is {q} R {r}, so there is an error. The right product is {c(a * b)}.", [no[i] for i in order])
def estq(a, b):
    return F(f"Round each factor to the nearest ten. Then estimate: <b>{a} × {b}</b> is about ____", N(est(a, b)),
             f"{a} rounds to {rnd(a)} and {b} rounds to {rnd(b)}. {ES(a, b)}.", "Round each factor to the nearest ten first. Then multiply the two round numbers.", f"Multiply {rnd(a)} × {rnd(b)}.")
def spell_q(word, clue): return SW(word, "Type the spelling word: <i>" + clue + "</i>")
assert 24 * 16 == 384 and 134 + 240 == 374 and divmod(374, 16) == (23, 6)
assert divmod(395, 15) == (26, 5) and 27 * 15 == 405

teach = [
 {"type": "hello", "title": "Check It with Division",
  "text": "On Thursday you learned to <b>estimate first</b>. An estimate catches the big mistakes. Today you learn a second check that catches the <b>small</b> ones: <b>division</b>. You already know long division with a two-digit divisor. Today you use it to prove a product is right.",
  "visual": {"kind": "emoji", "text": "✖️↩️➗"},
  "notes": {"do": "Share your screen. Check that she has, next to her: the 8 spelling cards, the sticky notes and her project folder (with My Planning Facts inside) that she took home on Thursday, plus paper, a pencil and her book. She gets these herself. You tap and type everything today; she says her answers and holds paper up to the camera.",
            "say": "“Thursday's check was fast and rough. Today's check is slower and exact. Good planners use both.”",
            "ask": "“How did Thursday night's Show What You Know go? Open your folder to My Planning Facts. What does one museum ticket cost? About how much for 6?” (Check her Lesson 34 score and the weekend work before class.)",
            "listen": "$18, and about $120 (6 × 20). If the sheet is missing, she writes the Saturday facts on paper now while you read them: an outing for 6 people, the science museum at $18 a ticket, then mini-golf at $13 a player."}},
 {"type": "talk", "kick": "Book Talk", "title": "Go back and check", "text": "Think about your chapter book.",
  "prompts": ["Tell what happened in the part you read since Thursday.",
              "On Friday, Saturday and Sunday you estimated how many pages you would read. How close were you? Was your estimate too low or too high?",
              "Finish this sentence about your book: <i>Although … seemed …, …</i>"],
  "starters": ["Since Thursday, …", "I estimated … pages and I read … pages, so my estimate was …", "Although … seemed …, it turned out that …"],
  "notes": {"do": "6 minutes. She holds the book up to the camera. In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i>; ask what she is reading now. Write her <i>Although</i> sentence down exactly as she says it and keep it for Class slide 5.",
            "ask": "“Did something in your book turn out different from what a character expected? How did they find out?”",
            "listen": "A real event from her reading, a comparison of her estimate with what really happened, and a complete thought after the comma in her <i>Although</i> sentence."}},
 {"type": "recall", "kick": "Warm-up", "title": "Skills you will need today", "text": "Say the answer. Jonathan types it.",
  "items": zoom([
   F("Round each factor. <b>28 × 31</b> is about ____", N(est(28, 31)), f"28 rounds to 30 and 31 rounds to 30. {ES(28, 31)}.", "Round 28 and 31 to the nearest ten. Then multiply the round numbers."),
   F("<b>96 ÷ 12</b> = ____", ["8"], "12 × 8 = 96, so 96 ÷ 12 = <b>8</b>.", "Think: 12 times what number is 96?"),
   F("<b>6 × 7 = 42.</b> So <b>42 ÷ 7</b> = ____", ["6"], "Division undoes multiplication. 42 ÷ 7 = <b>6</b>, the other factor.", "Which number times 7 makes 42?"),
  ]),
  "notes": {"do": "Check her Lesson 34 score and weekend work first. She says each answer; you type it.",
            "say": "“Hold on to that last one. 6 × 7 = 42, so 42 ÷ 7 = 6. The whole lesson is that idea with bigger numbers.”",
            "listen": "900, 8 and 6. If she gives 600 for the first one, she rounded 28 down: “Is 28 closer to 20 or to 30?”"}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it out loud",
  "text": "Find the spelling card that fits the clue. Say the base word and the rule. Then turn the card over and spell the whole word out loud. Jonathan types the letters you say.",
  "items": [
   SW("shopping", "Dad went ____ for a new leash for Cam.", z=True),
   SW("estimated", "Bailey ____ the cost of the tickets before she multiplied.", z=True),
   SW("deciding", "Grandma is ____ what to pack for the weekend.", z=True),
   SW("hurried", "Mom ____ home to let River out.", z=True),
  ],
  "notes": {"do": "These are the four words she did not type on Thursday. She says the parts and the rule (“shop, double the p, ing”), turns the card face down, and spells the word letter by letter. Type exactly the letters she says, mistakes included, so she sees the result.",
            "say": "Praise the part she got right first: “Two p's in shopping. Yes!”",
            "listen": "Watch for <i>shoping</i>, <i>estimateed</i>, <i>decideing</i> and <i>hurryed</i>. If one is wrong, she looks at the card, says the rule, and spells it again. Remind her: the spelling check is tomorrow, inside Lesson 36."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Sentence builder: although or if?",
  "text": "Two words can start a complex sentence. <b>Although</b> shows a surprise. <b>If</b> tells what has to happen first. When that part comes first, a <b>comma</b> comes after it.<br><i><b>Although</b> my estimate was close, I checked my answer anyway.</i><br><i><b>If</b> the quotient matches the other factor, my product is right.</i>",
  "items": zoom([
   M("Which word fits best?<br><i>____ the mini-golf course is small, it has 18 holes.</i>", ["If", "Although", "Because"], 1,
     "A small course with 18 holes is a surprise. <b>Although</b> shows a surprise.",
     ["<i>If</i> tells what has to happen first. The course is already small; nothing is waiting to happen.", None, "Being small is not the reason it has 18 holes. The two parts are a surprise together."]),
   F("<i>____ we finish the museum by noon, we will eat lunch before mini-golf.</i><br>Say the word that tells what has to happen first.", ["if", "when"],
     "<b>If</b> tells what has to happen first: finishing by noon. Then lunch comes before mini-golf.", "One part has to happen before the other part can. Is that <i>although</i> or <i>if</i>?", "although or if?"),
  ]),
  "notes": {"do": "After the two items she checks the comma in her <i>Although</i> sentence from the Book Talk, then writes one <i>If</i> sentence on paper about checking her math and holds it up to the camera.",
            "ask": "“Why did you pick that word? Is it a surprise, or is it something that has to happen first?” “Where does the first part end?”",
            "listen": "Although = surprise; if = what has to happen first. Something like: “If my answer has a remainder, I made an error.” Comma after the whole first part, and a complete sentence after it."}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Jonathan flips each card. Read it out loud. Then use the word in your own sentence.", "words": VOC,
  "notes": {"do": "You flip one card at a time; she reads it and makes her own sentence.",
            "say": "“Double-check is the big word today. A double-check is not doing the same thing twice. It is checking in a different way.”",
            "ask": "“If you multiply the same problem again the same way, could you make the same error twice?” “Name one fee on your My Planning Facts sheet.” “What does a receipt tell you?”",
            "listen": "Yes, the same slip can happen twice; that is why the check should be a different operation. A fee is what you pay to do something (a museum ticket, a game of mini-golf). If she says <i>reverse</i> only means driving backward, connect it: “Division drives the multiplication backward.”"}},
 {"type": "learn", "kick": "Learn", "title": "Division undoes multiplication",
  "text": "Multiplication puts equal groups together. Division takes them apart again. So you can use one to <b>check</b> the other.",
  "visual": BT("24 × 16 = 384 &nbsp; → &nbsp; 384 ÷ 16 = 24", "divide the product by one factor; you should get the other factor"),
  "steps": [
   {"text": "Small numbers first: 6 × 7 = 42. So 42 ÷ 7 = 6, and 42 ÷ 6 = 7. You get the <b>other factor</b> back."},
   {"text": "Big numbers work the same way. On Thursday you found that the album holds 24 × 16 = <b>384</b> photos."},
   {"text": "If 384 is right, then <b>384 ÷ 16</b> must be exactly <b>24</b>, with <b>no remainder</b>."},
   {"text": "If you get a different quotient, or a remainder, there is an <b>error</b> somewhere. Go back and look."},
  ],
  "tip": "Product ÷ one factor = the other factor. No remainder.",
  "notes": {"do": "She writes 6 × 7 = 42 on paper, draws an arrow back, and writes 42 ÷ 7 = 6 under it. Then the same two lines for 24 × 16 = 384, with a blank for the quotient. She holds it up.",
            "say": "“Multiplying takes you from 24 and 16 up to 384. Dividing brings you back down. If you land on 24 again, you know the trip up was right.”",
            "ask": "“If 384 is right, what will 384 ÷ 24 be?”",
            "listen": "16. Either factor works as the divisor; the quotient is the other one. She knows fact families from the fall; this is the same idea with a two-digit divisor."}},
 {"type": "learn", "kick": "Watch it", "title": "Check 24 × 16 = 384",
  "text": "Work it on your paper while Jonathan shows each step. Divide <b>384 by 16</b>.",
  "visual": LD(ld(384, 16)),
  "steps": [
   {"text": "<b>What do I expect?</b> The other factor: 24. Write <i>should be 24</i> on a sticky note."},
   {"text": "16 does not fit into 3, so start with <b>38</b>. 16 × 2 = 32. Write <b>2</b> above the 8. Subtract: 38 − 32 = 6."},
   {"text": "Bring down the 4 to make <b>64</b>. 16 × 4 = 64. Write <b>4</b> above the 4. Subtract: 64 − 64 = 0."},
   {"text": "The quotient is <b>24</b> with no remainder. It matches the sticky note. <b>24 × 16 = 384 is right.</b>"},
  ],
  "tip": "Write what you expect before you divide. Then see if you land on it.",
  "notes": {"do": "Hands-on at her table. She writes <i>should be 24</i> on a sticky note first, then does the long division on paper one step at a time as you reveal the steps, and holds the paper up at the end with the sticky note next to the quotient.",
            "say": "Praise each step out loud: “38, not 3. Yes! 16 × 2 is 32. Yes!”",
            "ask": "“How did you know to try 2? What would you do if you got a remainder of 5 at the end?”",
            "listen": "She estimates the digit with round numbers (40 ÷ 20 = 2) the way she learned in January. A remainder would mean the product or the division has an error: check both."}},
 {"type": "tap", "kick": "Guided practice", "title": "Your turn on paper",
  "text": "Write what you expect on a sticky note. Divide on paper and say each step out loud. Hold your paper up to the camera. Then say the answer.",
  "items": zoom([
   F("The welcome dinner on your Page 1 is 14 × 23 = 322. Check it: <b>322 ÷ 14</b> = ____", ["23"], "14 × 2 = 28, and 32 − 28 = 4. Bring down the 2: 42. 14 × 3 = 42. The quotient is <b>23</b>, the other factor, so $322 is right.", "14 does not fit into 3, so start with 32. How many 14s fit into 32?", "The quotient should be the other factor.", visual=LD(ld(322, 14, blank=True))),
   F("On Thursday you found 32 × 18 = 576 for the class trip. Check it: <b>576 ÷ 18</b> = ____", ["32"], "18 × 3 = 54, and 57 − 54 = 3. Bring down the 6: 36. 18 × 2 = 36. The quotient is <b>32</b>, the other factor, so 576 is right.", "18 does not fit into 5, so start with 57. How many 18s fit into 57?", "The quotient should be the other factor.", visual=LD(ld(576, 18, blank=True))),
   M("You check <b>14 × 23 = 322</b> by dividing 322 by 14. Why does a quotient of 23 prove the product is right?",
     ["Because 23 is smaller than 322.", "Because 322 ÷ 14 = 23 means that 14 groups of 23 make exactly 322, which is what 14 × 23 says.", "Because every division gives the other factor.", "Because 23 and 14 are both two-digit numbers."], 1,
     "Division takes the product apart into the same equal groups. 322 splits into 14 groups of exactly 23, so 14 × 23 = 322.",
     ["Being smaller does not prove anything. The quotient has to be the other factor exactly.", None, "Only a correct product gives the other factor. A wrong product gives a different quotient or a remainder.", "The number of digits does not prove the product. Think about what the division shows."]),
  ]),
  "notes": {"do": "She leads on paper and holds it up after each problem; you only ask “Which step is next?” if she stops. You type the answer she says.",
            "say": "Praise each step she gets right, out loud. “You expected 23 and you landed on 23. That is a proof.”",
            "listen": "23 and 32. Before each one she says what she expects. If 14 × 23 = 322 is not on her Page 1 in those words, that is fine: the numbers are on My Planning Facts (14 guests, $23 a plate)."}},
 {"type": "learn", "kick": "Learn", "title": "Two checks, two jobs",
  "text": "Nora multiplied 24 × 16 and got <b>374</b>. She wrote 134 in the first row instead of 144.",
  "visual": BT("24 × 16 → 374 ?", "will the estimate catch it? will division?"),
  "steps": [
   {"text": "<b>Check 1, the estimate:</b> 20 × 20 = 400. Is 374 close to 400? Yes. The estimate does <b>not</b> catch this error."},
   {"text": "<b>Check 2, division:</b> 374 ÷ 16 = 23 R 6. The quotient should be exactly 24 with no remainder. That is a <b>mismatch</b>. Division <b>detects</b> the error.", "visual": LD(ld(374, 16))},
   {"text": "The <b>estimate</b> is fast. It catches big errors: a missing placeholder, an extra zero."},
   {"text": "<b>Division</b> is slower. It catches small errors: one wrong digit, a number you forgot to carry."},
  ],
  "tip": "Estimate before you multiply. Divide after. Two checks, two jobs.",
  "notes": {"do": "Reveal step 1, then stop: ask her whether division will catch 374, and let her predict the quotient before you reveal step 2. Step 2 shows the long division already worked; she reads it out loud line by line.",
            "say": "“The estimate is a smoke alarm: it goes off for big fires. Division is the inspector who looks in every room.”",
            "ask": "“Would the estimate catch 3,840? Would it catch 374? Why not?”",
            "listen": "The estimate catches 3,840 (ten times too big) and misses 374 (only 10 off). She should say <i>23 remainder 6 is not 24</i> in her own words."}},
 {"type": "tap", "kick": "Catch it", "title": "Small error, strong check",
  "text": "Zoe multiplied <b>27 × 15</b> and got <b>395</b>. Her estimate was 30 × 20 = 600, and both factors were rounded up, so she expected less than 600. No alarm. Now use division.",
  "items": zoom([
   F("Divide on paper: <b>395 ÷ 15</b> = ____ &nbsp; (say R for the remainder)", R(26, 5), "15 × 2 = 30, and 39 − 30 = 9. Bring down the 5: 95. 15 × 6 = 90, and 95 − 90 = 5. <b>26 R 5</b>.", "Start with 39. How many 15s fit? Then bring down the 5.", "15 × 6 = 90", visual=LD(ld(395, 15, blank=True))),
   M("Look at the quotient you just found. What does it tell Zoe?", ["Her product is right, because the quotient is close to 27.", "Her product is right, because the remainder is small.", "Her product has an error. The quotient should be exactly 27 with no remainder.", "She should round 395 to 400."], 2,
     "A right product divides back to the other factor exactly. 395 ÷ 15 = 26 R 5, and that is not 27, so 395 has an error.",
     ["Close is not enough for this check. It has to be the other factor exactly.", "Any remainder at all means the product is not right.", None, "Rounding is for the estimate. This check has to be exact."]),
   F("Multiply again, carefully: <b>27 × 15</b> = ____", N(27 * 15), "27 × 5 = 135 and 27 × 10 = 270. 135 + 270 = <b>405</b>. Check: 405 ÷ 15 = 27.", "First row: 27 × 5. Watch the carried number. Second row: zero placeholder, then 27 × 1.", "The first row is 135."),
  ]),
  "notes": {"do": "She divides on paper and holds it up; you type what she says. For the last item she multiplies on paper and then says one sentence about where Zoe probably slipped.",
            "say": "“Zoe's estimate did its job. It just was not built for a small slip. Division was.”",
            "ask": "“Where do you think Zoe slipped?”",
            "listen": "26 R 5, then 405. A likely slip: in the first row 7 × 5 = 35, carry the 3, and Zoe forgot to add the carried 3 or added it wrong. Any sensible idea about the first row is fine."}},
 {"type": "sort", "kick": "Sort it", "title": "Which check catches it?",
  "text": "Each card has a <b>wrong</b> answer. Say the estimate. Would the estimate catch the error, or do you need division? Say the box. Jonathan taps.",
  "buckets": ["🎯 The estimate catches it", "➗ Only division catches it"],
  "items": [
   {"text": "24 × 16 = 3,840", "b": 0, "why": f"{ES(24, 16)}. 3,840 is about ten times too big.", "hint": "What is 20 × 20?"},
   {"text": "28 × 23 = 634", "b": 1, "why": f"{ES(28, 23)}, and 634 looks close. Only division shows it should be {28 * 23}.", "hint": "What is 30 × 20? Is 634 close?"},
   {"text": "45 × 28 = 126", "b": 0, "why": f"{ES(45, 28)}. 126 is about ten times too small.", "hint": "What is 50 × 30?"},
   {"text": "32 × 18 = 586", "b": 1, "why": f"{ES(32, 18)}, and 586 looks close. Only division shows it should be {32 * 18}.", "hint": "What is 30 × 20? Is 586 close?"},
   {"text": "19 × 13 = 2,470", "b": 0, "why": f"{ES(19, 13)}. 2,470 is about ten times too big.", "hint": "What is 20 × 10?"},
   {"text": "52 × 31 = 1,602", "b": 1, "why": f"{ES(52, 31)}, and 1,602 looks close. Only division shows it should be {c(52 * 31)}.", "hint": "What is 50 × 30? Is 1,602 close?"},
  ],
  "done": "Big errors: the estimate. Small errors: division. Use both.",
  "notes": {"do": "She says the two round numbers and the estimate, then the box; you tap the card and the box. No long division here.",
            "say": "Praise the reasoning: “634 is close to 600, so the estimate stays quiet. Right.”",
            "ask": "After the sort: “If you only had time for one check on Page 2 of your plan, which would you pick? Why?”",
            "listen": "Either answer is fine with a reason. The estimate is fast; division is sure. On Tuesday she does both."}},
 {"type": "order", "kick": "Put in order", "title": "The whole routine",
  "text": "Here is every step for <b>17 × 24</b>. Say which step comes next. Jonathan moves it.",
  "steps": [f"Estimate: {ES(17, 24)}.", f"Multiply the ones: 17 × 4 = {17 * 4}.", f"Write the zero placeholder. Multiply the tens: 17 × 20 = {17 * 20}.", f"Add the rows: {17 * 4} + {17 * 20} = {17 * 24}.", f"Compare: {17 * 24} is close to 400.", f"Check with division: {17 * 24} ÷ 24 = 17.", "It matches the other factor with no remainder. The product is right."],
  "why": "Estimate, multiply (ones, then tens, then add), compare, divide to check.", "hint": "The estimate comes before any multiplying. Division comes after you have a product.",
  "notes": {"do": "She says the next step each time; you move it into place. Then she says the four big steps from memory: estimate, multiply, compare, divide.",
            "ask": "“Why does the estimate come first and the division last?”",
            "listen": "The estimate tells her where she is going before she starts; division needs a product to work on. This routine is what she writes on Page 2 tomorrow."}},
 {"type": "learn", "kick": "Real-world reading", "title": "The mini-golf flyer",
  "text": "Dad brought this flyer home. Read it out loud. Look for the facts you need for Saturday.",
  "visual": P(FLY),
  "steps": [{"text": "What is this flyer mostly about? Say it in one sentence."}, {"text": "Find the sentence that starts with <b>If</b> and the one that starts with <b>Although</b>. Where is the comma in each one?"}],
  "tip": "When you answer, read the sentence that proves it.",
  "notes": {"do": "She reads the whole flyer out loud once. Then she finds sentences 3 and 4 and says where each comma is.",
            "ask": "“What is the main idea?” “Which number on the flyer is already on your My Planning Facts sheet?”",
            "listen": "Main idea: the mini-golf course costs $13 a player and welcomes families and big groups. $13 is on her sheet. Comma after <i>rains</i> and after <i>short</i>."}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with the sentence", "text": "Say your answer. Then read the sentence that proves it.",
  "items": zoom(passage_items([
   F("The whole family plays: <b>6 people</b>. What is the exact cost? ____ dollars", D(78), "6 × 13 = <b>78</b>. (The estimate is 6 × 10 = 60, and the exact cost is more because 13 was rounded down.)", "Six players at $13 each: 6 × 13.", "6 × 10 = 60 and 6 × 3 = 18."),
   M("Which sentence <b>proves</b> the price for each player?", ["(1) Play all 18 holes for $13 a player.", "(2) Each player gets a club, a ball and a scorecard.", "(4) Although the course looks short, most groups need about an hour to finish.", "(5) Big groups are welcome: we have room for 25 players at a time."], 0,
     "Sentence 1 says <i>$13 a player</i>.", [None, "Sentence 2 tells what each player gets, not what each player pays.", "Sentence 4 is about how long a game takes.", "Sentence 5 is about how many players fit."]),
   F("Double-check with division. Divide your total by the <b>6</b> players. What quotient do you get? ____", ["13"], "78 ÷ 6 = <b>13</b>. That matches the price in sentence 1, so $78 is right.", "Divide the total you found by 6. The quotient should match the price for one player.", "Look at sentence 1."),
   M("Mom asks, “Do we lose our money if it storms on Saturday?” Which sentence <b>proves</b> the answer is no?", ["(2) Each player gets a club, a ball and a scorecard.", "(4) Although the course looks short, most groups need about an hour to finish.", "(3) If it rains, your game moves to another day at no extra cost.", "(5) Big groups are welcome: we have room for 25 players at a time."], 2,
     "Sentence 3 says the game moves to another day at no extra cost.", ["Sentence 2 is about the club, ball and scorecard.", "Sentence 4 is about how long a game takes.", None, "Sentence 5 is about big groups."]),
   F("A party fills the course with the most players sentence 5 allows. What does that party pay? ____ dollars", D(25 * 13), f"Sentence 5 says 25 players. 25 × 13 = <b>{25 * 13}</b>. Check: {25 * 13} ÷ 13 = 25.", "Find the number of players in sentence 5. Multiply by $13.", "25 × 3 = 75 and 25 × 10 = 250."),
  ], FLY)),
  "notes": {"do": "For each answer she reads the proving sentence out loud. For the last item she estimates first (30 × 10 = 300), multiplies on paper, then divides 325 by 13 to check and holds it up.",
            "say": "“Your own math is not the proof for a reading question. The proof is the sentence on the flyer.”",
            "ask": "“The estimate for 6 players was $60 and the exact cost is $78. Is $78 still reasonable? Why?”",
            "listen": "$78; sentence 1; 13; sentence 3; $325. $78 is reasonable: 13 was rounded down, so the exact cost had to be more than $60. She writes <b>mini-golf for 6: $78</b> on a sticky note and sticks it on My Planning Facts next to Thursday's museum note, for tomorrow."}},
 {"type": "talk", "kick": "Explain your thinking", "title": "Prove a product to Jonathan",
  "text": "Now you choose. Use your paper and pencil.",
  "prompts": ["Pick one: <b>12 boxes of cupcakes at $28 a box</b>, or <b>16 players at mini-golf at $13 a player</b>.",
              "Do the whole routine on paper: estimate, multiply, compare, divide to check. Hold your paper up to the camera.",
              "Say one sentence that starts with <b>Although</b> or <b>If</b> about your check."],
  "starters": ["My estimate is … because …", "I divided … by … and got …, so …", "If the quotient matches the other factor, …"],
  "notes": {"do": "4 minutes. She works alone on paper, then holds it up and talks you through it. Then you make one slip on purpose: “So I can skip the estimate if I am going to divide anyway?” Let her argue.",
            "ask": "“Which check did you trust more? Why do both?”",
            "listen": f"Cupcakes: estimate {ES(12, 28)}, exact 12 × 28 = {12 * 28}, check {12 * 28} ÷ 28 = 12 (or ÷ 12 = 28). Mini-golf: estimate {ES(16, 13)}, exact 16 × 13 = {16 * 13}, check {16 * 13} ÷ 13 = 16 (or ÷ 16 = 13). The estimate still matters: it is fast, and it tells her if the division itself went wrong."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go", "text": "No help this time. Work on paper. Then say your answers.",
  "items": zoom([
   F("Estimate first. Then multiply: <b>36 × 12</b> = ____", N(36 * 12), f"Estimate: {ES(36, 12)}. 36 × 2 = 72 and 36 × 10 = 360. 72 + 360 = <b>{36 * 12}</b>.", "Ones row, then the zero placeholder and the tens row.", "The second row is 360."),
   F("Check it with division. Divide your product by <b>12</b>. What quotient do you get? ____", ["36"], f"{36 * 12} ÷ 12 = <b>36</b>, the other factor. The product is right.", "Divide the product you just found by 12. A right product gives the other factor.", "The quotient should be the other factor."),
   M("Lena says 29 × 21 = 599. She divides to check: <b>599 ÷ 21 = 28 R 11</b>. What should she do?", ["Nothing. 28 is close to 29, so 599 is right.", "Add the remainder: the answer is 599 + 11.", "Round 599 to 600 and stop.", "Multiply again. The quotient should be exactly 29 with no remainder."], 3,
     f"28 R 11 is not 29, so 599 has an error. The right product is {29 * 21}.",
     ["Close is not enough. The quotient must be the other factor exactly.", f"Adding the remainder does not fix a product. Multiply again: 29 × 21 = {29 * 21}.", "Rounding is for estimates. Lena needs the exact product.", None]),
  ]),
  "notes": {"do": "She works alone on paper and says the answers; you type them. Do not help.",
            "listen": "432, 36, and “multiply again.” Note any miss for Tuesday. If the product is right and the division is wrong, the trouble is long division with a two-digit divisor (January's unit), not today's idea."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan before Tuesday",
  "text": "<b>Estimate before. Divide after.</b> Two checks, two jobs. Next is <b>Lesson 36</b>, on Tuesday, in person. You will make <b>Page 2: The Saturday Outing</b>.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and 10 minutes of reading."},
   {"text": "<b>Tuesday night:</b> only page 2 of the Lesson 34 Packet."},
   {"text": "<b>Wednesday:</b> the Lesson 35 Practice and the Lesson 35 Packet."},
  ],
  "tip": "Spelling check tomorrow! Look at your 8 cards one more time tonight. Bring them on Tuesday with your project folder.",
  "notes": {"do": "Share the course page and go through the Lesson 35 task list with her (and with Tia if she is there). Lesson 36 is Tuesday, in person. Remind her to put the project folder and the spelling cards in her bag tonight.",
            "say": "“Tonight is short on purpose: the After-class lesson and 10 minutes of reading. Tomorrow I see you in person, you type your eight spelling words, and you make Page 2 of your plan.”",
            "ask": "“What do you divide by to check a product? What should the quotient be?”"}},
]
assert len(teach) == 18
assert 17 * 4 == 68 and 17 * 20 == 340 and 17 * 24 == 408 and est(17, 24) == 400
assert divmod(599, 21) == (28, 11) and 29 * 21 == 609
assert 28 * 23 == 644 and 32 * 18 == 576 and 52 * 31 == 1612

slides = [
 {"type": "hello", "title": "On Your Own: Check It with Division", "text": "In class you checked products by dividing, and you saw which errors each check catches. Now practice on your own. Have paper and a pencil ready. It takes about 25 minutes and ends with <b>Show What You Know</b>.", "visual": {"kind": "emoji", "text": "✖️➗✅"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone", "text": "Find someone at home. Teach them. Say it out loud before you go on.",
  "prompts": ["Write <b>24 × 16 = 384</b> on paper. Show them how to check it with division. Tell them what quotient you expect before you start.", "Ask them: “If I got 374 instead, would my estimate of 400 catch it?” Tell them which check would.", "Tell them about a time a character in your chapter book had to go back and check something."],
  "starters": ["If 384 is right, then 384 ÷ 16 should be …", "The estimate would not catch it because …", "In my book, … had to check …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": VOC},
 {"type": "learn", "kick": "Remember", "title": "Product ÷ factor = the other factor", "text": "Here is the check for <b>23 × 14 = 322</b>, finished. Read each line and say the step.",
  "visual": LD(ld(322, 14)),
  "steps": [
   {"text": "<b>What do I expect?</b> The other factor: 23."},
   {"text": "14 does not fit into 3. Start with 32: 14 × 2 = 28, and 32 − 28 = 4."},
   {"text": "Bring down the 2 to make 42: 14 × 3 = 42, and 42 − 42 = 0."},
   {"text": "The quotient is <b>23</b> with no remainder. The product is right."},
  ],
  "tip": "A different quotient or a remainder means there is an error. Multiply again."},
 {"type": "order", "kick": "Put in order", "title": "The whole routine for 26 × 31", "text": "Put the steps in order for <b>26 × 31</b>.",
  "steps": [f"Estimate: {ES(26, 31)}.", "Multiply the ones: 26 × 1 = 26.", f"Write the zero placeholder. Multiply the tens: 26 × 30 = {26 * 30}.", f"Add the rows: 26 + {26 * 30} = {26 * 31}.", f"Compare: {26 * 31} is in the same range as 900.", f"Check with division: {26 * 31} ÷ 31 = 26.", "It matches the other factor with no remainder. The product is right."],
  "why": "Estimate, multiply (ones, then tens, then add), compare, divide to check.", "hint": "The estimate comes first. Division comes after you have a product."},
 {"type": "tap", "kick": "Your turn", "title": "Multiply, then check", "text": "Solve on paper. Then type the answer.",
  "items": [
   exq(22, 34),
   F("Now check. Divide your product by <b>34</b>. What quotient shows that your product is right? ____", ["22"], f"{22 * 34} ÷ 34 = <b>22</b>, the other factor, with no remainder.", "Divide the product you just found by 34. A right product gives the other factor.", "The quotient should be the other factor."),
   which(45, 12, 2),
  ]},
 {"type": "tap", "kick": "Your turn", "title": "Is it right?",
  "items": [
   F("Maya says <b>19 × 16 = 294</b>. Divide to check: <b>294 ÷ 16</b> = ____ &nbsp; (use R for the remainder)", R(*divmod(294, 16)), "16 × 1 = 16, and 29 − 16 = 13. Bring down the 4: 134. 16 × 8 = 128, and 134 − 128 = 6. <b>18 R 6</b>.", "Start with 29. Then bring down the 4.", "16 × 8 = 128", ph="like 12 R 3", visual=LD(ld(294, 16, blank=True))),
   M("Look at the quotient you just found. What does it tell Maya?", ["Her product is right, because the quotient is close to 19.", "Her product has an error. The quotient should be exactly 19 with no remainder.", "Her product is right, because 6 is less than 16.", "She should divide by 19 instead."], 1,
     "A right product divides back to the other factor exactly. 294 ÷ 16 = 18 R 6, and that is not 19.",
     ["Close is not enough for this check.", None, "A remainder is always less than the divisor. Any remainder here means an error.", "Dividing by 19 would leave a remainder too, because 294 is not 19 × 16."]),
   F("Fix it. Multiply carefully: <b>19 × 16</b> = ____", N(19 * 16), f"19 × 6 = 114 and 19 × 10 = 190. 114 + 190 = <b>{19 * 16}</b>. Check: {19 * 16} ÷ 16 = 19.", "First row: 19 × 6. Second row: zero placeholder, then 19 × 1.", "The first row is 114."),
  ]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it and build it", "text": "Type each spelling word. No parts to help you this time!",
  "items": [
   SW("planning", "We are ____ a surprise for Grandma."),
   SW("pricing", "The store is ____ all the leashes at $9 this week."),
   SW("copied", "Bailey ____ the address onto the envelope."),
   SW("budgeting", "Good ____ means no surprises at the end of the weekend."),
   M("Which word fits best?<br><i>____ Cam is smaller than River, he pulls harder on the leash.</i>", ["If", "Because", "Although"], 2, "Smaller but pulls harder is a surprise. <b>Although</b> shows a surprise.",
     ["<i>If</i> tells what has to happen first. Cam is already smaller.", "Being smaller is not the reason he pulls harder.", None]),
  ]},
 {"type": "tap", "kick": "Reading proof", "title": "Read the order slip", "text": "Read the order slip. Answer, and find the sentence that proves it.",
  "items": passage_items([
   F("What is the total for the plates on this order? ____ dollars", D(14 * 23), f"14 plates at $23 each: 14 × 23 = <b>{14 * 23}</b>.", "Find the number of plates and the price of one plate. Multiply."),
   M("Which sentence <b>proves</b> that 14 is one of the factors?", ["(1) Welcome dinner for Friday evening: 14 plates.", "(2) Each plate is $23.", "(3) If you add a guest, the price for each plate stays the same.", "(5) Thank you for your order!"], 0,
     "Sentence 1 gives the number of plates: 14.", [None, "Sentence 2 gives the other factor, the price.", "Sentence 3 is about adding a guest.", "Sentence 5 only says thank you."]),
   M("Mom wants to invite two more neighbors. Which sentence <b>proves</b> that each plate will still cost $23?", ["(2) Each plate is $23.", "(4) Although we are shopping for fresh food all week, we cook everything on Friday.", "(1) Welcome dinner for Friday evening: 14 plates.", "(3) If you add a guest, the price for each plate stays the same."], 3,
     "Sentence 3 says the price for each plate stays the same if you add a guest.", ["Sentence 2 gives today's price. It does not say what happens when guests are added.", "Sentence 4 is about when the food is bought and cooked.", "Sentence 1 gives the number of plates.", None]),
   F("With two more neighbors there would be 16 plates. What would 16 plates cost? ____ dollars", D(16 * 23), f"16 × 23 = <b>{16 * 23}</b>. Check: {16 * 23} ÷ 23 = 16.", "16 × 3 = 48 and 16 × 20 = 320. Add the rows."),
  ], SLIP)},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("Round each factor to the nearest ten. <b>42 × 29</b> is about ____", N(est(42, 29)), f"42 rounds to 40 and 29 rounds to 30. {ES(42, 29)}.", "Round 42 and 29. Then multiply the round numbers."),
   F("<b>7,400 ÷ 100</b> = ____", ["74"], "Each digit shifts two places to the right: <b>74</b>.", "÷ 100: each digit shifts two places to the right."),
  ]},
]
assert divmod(294, 16) == (18, 6) and 19 * 16 == 304 and 26 * 31 == 806 and 806 // 31 == 26

def quo(q, total, price, n, who="Bailey"):
    return F(q, [n, f"{n} R 0"], f"{c(total)} ÷ {price} = <b>{n}</b>. The quotient is the other factor, so ${c(total)} is right.", "Division undoes multiplication. Which number did she multiply the price by?")
sets = [
 [exq(24, 32), divq2("Mom", 19, 27), which(37, 15, 1),
  F("What if <b>21 guests</b> come to the welcome dinner at <b>$23</b> a plate? Multiply on paper. The exact cost is ____ dollars.", D(21 * 23), f"21 × 3 = 63 and 21 × 20 = 420. 63 + 420 = <b>{21 * 23}</b>.", "21 plates at $23 each: 21 × 23."),
  quo(f"Bailey gets ${21 * 23} for 21 plates at $23. To double-check, she divides {21 * 23} by 23. What quotient shows that she is right? ____", 21 * 23, 23, 21),
  means("Nora", 18, 26, 458, 0),
  estq(58, 31),
  M("<i>Text from Mom: (1) I paid $78 at the mini-golf course. (2) The price was $13 for each player. (3) If we go again, I will bring sunscreen.</i><br>Which two sentences let you <b>prove</b> that 6 people played?", ["sentences 1 and 3", "sentences 2 and 3", "sentences 1 and 2", "only sentence 2"], 2,
    "Sentence 1 gives the total, $78, and sentence 2 gives the price, $13. 78 ÷ 13 = 6.", ["Sentence 3 is about sunscreen. You need the price for each player.", "Sentence 3 is about sunscreen. You need the total Mom paid.", None, "The price alone cannot tell how many played. You need the total too."]),
  spell_q("shopping", "Dad and I went ____ for paper plates."),
  M("Which word means <i>to check a second time, in a different way</i>?", ["compare", "detect", "reverse", "double-check"], 3, "To <i>double-check</i> is to check again in a different way.", ["To compare is to look at two things side by side.", "To detect is to notice or find something.", "To reverse is to go backward.", None])],
 [exq(33, 21), divq2("Dad", 32, 14), which(28, 19, 3),
  F("A team of <b>17 players</b> goes to mini-golf at <b>$13</b> a player. Multiply on paper. The exact cost is ____ dollars.", D(17 * 13), f"17 × 3 = 51 and 17 × 10 = 170. 51 + 170 = <b>{17 * 13}</b>.", "17 players at $13 each: 17 × 13."),
  quo(f"The coach gets ${17 * 13} for 17 players at $13. To double-check, she divides {17 * 13} by 13. What quotient shows that she is right? ____", 17 * 13, 13, 17),
  means("Zoe", 22, 35, 760, 2),
  estq(49, 22),
  M("<i>Note from Dad: (1) I bought 16 bags of mulch for the yard. (2) Each bag was $12. (3) Although the receipt says $192, I think I was charged too much.</i><br>Which two sentences <b>prove</b> that the receipt is right?", ["sentences 1 and 2", "sentences 1 and 3", "sentences 2 and 3", "only sentence 3"], 0,
    "Sentence 1 gives 16 bags and sentence 2 gives $12 a bag. 16 × 12 = 192, the amount on the receipt.", [None, "You need the price of one bag, and that is in sentence 2.", "You need the number of bags, and that is in sentence 1.", "Sentence 3 gives the total. The proof is the two numbers that make it."]),
  spell_q("estimated", "Mom ____ that the drive would take two hours."),
  M("A slip of paper that shows what you bought and how much you paid is a ____.", ["receipt", "fee", "flyer", "budget"], 0, "A <i>receipt</i> shows what you bought and what you paid.", [None, "A fee is the money you pay, not the slip of paper.", "A flyer is a page that tells about a place or an event.", "A budget is a plan for your money."])],
 [exq(15, 42), divq2("Grandpa", 21, 36), which(46, 13, 0),
  F("A school orders <b>15 boxes</b> of cupcakes at <b>$28</b> a box. Multiply on paper. The exact cost is ____ dollars.", D(15 * 28), f"15 × 8 = 120 and 15 × 20 = 300. 120 + 300 = <b>{15 * 28}</b>.", "15 boxes at $28 each: 15 × 28."),
  quo(f"The school gets ${15 * 28} for 15 boxes at $28. To double-check, the teacher divides {15 * 28} by 28. What quotient shows that the total is right? ____", 15 * 28, 28, 15),
  means("Lena", 31, 24, 754, 1),
  estq(72, 18),
  M("<i>Text from Grandma: (1) I baked 14 trays of cookies for the bake sale. (2) Every tray holds 24 cookies. (3) If my count is right, that is 336 cookies.</i><br>Bailey divides 336 by 24 to check. Which sentence has the number her quotient must match?", ["sentence 2", "sentence 3", "none of them", "sentence 1"], 3,
    "336 ÷ 24 should give the other factor: the 14 trays in sentence 1. It does: 336 ÷ 24 = 14.", ["Sentence 2 has 24, the number she divides by.", "Sentence 3 has 336, the product she is checking.", "One sentence has the other factor. Which number has not been used yet?", None]),
  spell_q("deciding", "We are still ____ which photos go in the album."),
  M("To notice or find something that is hard to see is to ____ it.", ["reverse", "double-check", "detect", "afford"], 2, "To <i>detect</i> is to notice or find something.", ["To reverse is to go backward.", "To double-check is to check a second time. First you have to notice something.", None, "To afford is to have enough money."])],
]
assert divmod(458, 26) == (17, 16) and divmod(760, 35) == (21, 25) and divmod(754, 24) == (31, 10) and 14 * 24 == 336 and 16 * 12 == 192 and 78 // 13 == 6
slides.append({"type": "check", "title": "Show What You Know", "sets": sets})

practice = {"intro": "Three tries on each one, but only your first try counts. Have paper and a pencil. For every product: estimate, multiply, then divide to check.",
 "questions": [
  exq(26, 22), divq2("Grandma", 25, 17), which(34, 16, 1),
  F("A scout troop buys <b>23 tickets</b> to the science museum at <b>$18</b> a ticket. Multiply on paper. The exact cost is ____ dollars.", D(23 * 18), f"23 × 8 = 184 and 23 × 10 = 230. 184 + 230 = <b>{23 * 18}</b>.", "23 tickets at $18 each: 23 × 18."),
  quo(f"The troop leader gets ${23 * 18} for 23 tickets at $18. To double-check, she divides {23 * 18} by 18. What quotient shows that she is right? ____", 23 * 18, 18, 23),
  means("Maya", 27, 13, 341, 3),
  estq(63, 29),
  M("Dad wrote <b>41 × 22 = 9,020</b>. Which check catches this error fastest?", ["Dividing 9,020 by 22 on paper.", "The estimate: 40 × 20 = 800, and 9,020 is about ten times too big.", "Multiplying 41 × 22 again the same way.", "Adding 41 and 22."], 1,
    f"The estimate takes ten seconds: 40 × 20 = 800. 9,020 is far too big. (The right product is {41 * 22}.)", ["Division would catch it, but it is slow. A faster check sees this one.", None, "Doing the same work again can repeat the same error.", "Adding the factors does not check a product."]),
  spell_q("hurried", "We ____ to the car when the rain started."),
  M("Which word means <i>two things that should be the same but are not</i>?", ["receipt", "error", "mismatch", "fee"], 2, "A <i>mismatch</i> is two things that should be the same but are not, like a quotient that is not the other factor.", ["A receipt is the slip of paper that shows what you paid.", "An error is a mistake. This word is about two things that do not match.", None, "A fee is money you pay to do something."]),
  M("Which sentence is written correctly?", ["Although the line was long we got in by ten.", "Although the line was long, we got in by ten.", "Although, the line was long we got in by ten.", "Although the line was long. We got in by ten."], 1, "The <i>although</i> part comes first, so the comma goes after it: after <i>long</i>.", ["The comma is missing after the <i>although</i> part.", None, "The comma goes after the whole <i>although</i> part, not after the word <i>although</i>.", "<i>Although the line was long</i> cannot stand alone, so it cannot end with a period."]),
 ]}
assert divmod(341, 13) == (26, 3) and 41 * 22 == 902

packet = {"title": "Check It with Division", "pages": [[
  {"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [{"type": "match", "text": "1. Match each word to its meaning.",
    "left": ["mismatch", "double-check", "reverse", "error", "detect", "fee", "receipt"],
    "right": ["a mistake", "the money you pay to do something", "to go backward; to undo", "two things that should be the same but are not", "a slip of paper that shows what you paid", "to check a second time, in a different way", "to notice or find something"]}]},
  {"title": "Part 2: Spelling", "directions": "Each word has a mistake. Write it the right way.", "items": [
    {"type": "fill", "text": "2. planing ______________ &nbsp;&nbsp; shoping ______________ &nbsp;&nbsp; priceing ______________", "lines": 0},
    {"type": "fill", "text": "3. estimateed ______________ &nbsp;&nbsp; decideing ______________ &nbsp;&nbsp; copyed ______________", "lines": 0},
    {"type": "fill", "text": "4. hurryed ______________ &nbsp;&nbsp; budgetting ______________", "lines": 0}]},
  {"title": "Part 3: Is the product right?", "directions": "Divide to check. Write yes or no.", "items": [
    {"type": "fill", "text": "5. 23 × 14 = 322. &nbsp; Check: 322 ÷ 14 = ______. &nbsp; Is 322 right? ______", "lines": 0},
    {"type": "fill", "text": "6. 31 × 26 = 816. &nbsp; Check: 816 ÷ 26 = ______ R ______. &nbsp; Is 816 right? ______", "lines": 0}]}],
 [{"title": "Part 4: Read and prove", "directions": "<b>Label on a cupcake box from Rosa's Kitchen:</b> (1) This box holds 12 cupcakes. (2) Each box costs $28. (3) Although the box is light, carry it flat with two hands.", "items": [
    {"type": "problem", "text": "7. A school orders 15 boxes. How many cupcakes is that? Write your product and your division check.", "lines": 1},
    {"type": "problem", "text": "8. Copy the sentence that proves how many cupcakes are in one box.", "lines": 2}]},
  {"title": "Part 5: Multiply, then check", "directions": "Estimate first. Multiply the standard way. Then check with long division.", "items": [
    {"type": "draw", "text": "9. 18 × 25", "height": 1.4},
    {"type": "draw", "text": "10. 13 × 32", "height": 1.4},
    {"type": "write", "text": "11. Write a sentence that starts with <b>Although</b> about checking your work. Remember the comma.", "lines": 2}]}]]}
assert divmod(816, 26) == (31, 10) and 15 * 12 == 180 and 18 * 25 == 450 and 13 * 32 == 416

teacher = {
 "objective": "Bailey checks a two-digit × two-digit product with division: she divides the product by one factor (long division with a two-digit divisor, which she knows) and explains that a correct product gives the other factor exactly, with no remainder. She uses two checks for two jobs: an estimate before she multiplies (catches an answer of the wrong size) and division after (catches a small error the estimate misses), and she decides which check would catch a given error. In a real-world text (a mini-golf flyer) she says the sentence that proves her answer. Workshop: the other four spelling words out loud, and choosing between <b>although</b> and <b>if</b> to start a complex sentence.",
 "materials": [
  "Zoom: share your screen with the <b>Class lesson</b> (teacher code 9110); you tap and type",
  "At Bailey's home: the 8 spelling cards, the sticky notes and her project folder with My Planning Facts, all taken home at Lesson 34",
  "At Bailey's home: paper and a pencil (she gets them herself); she holds her work up to the camera",
  "Her chapter book",
  "Packet (2 pages): it is on Wednesday's line of the task list; the family prints it at home",
  "For tomorrow (Lesson 36, in person): she brings her project folder and the spelling cards; you bring plain paper, a pencil, colored pencils and a spare folder"],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Share your screen. Spelling cards, sticky notes, project folder, paper and pencil at her table. Ask about Thursday night's check; she finds the museum price on My Planning Facts and estimates 6 tickets."},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What happened since Thursday; how close her reading estimates were; her own <i>Although</i> sentence (write it down for slide 5)."},
  {"time": "0:08–0:10", "block": "Warm-up", "do": "Class slide 3. Check her Lesson 34 score and weekend work first. An estimate for 28 × 31, 96 ÷ 12, and 42 ÷ 7 from 6 × 7: she says the answer; you type."},
  {"time": "0:10–0:17", "block": "Word and Sentence Workshop", "do": "Class slides 4–5. She spells shopping, estimated, deciding and hurried out loud; you type her letters. Then although or if; she writes an <i>If</i> sentence and holds it up."},
  {"time": "0:17–0:21", "block": "Word Power", "do": "Class slide 6. You flip each card; her own sentence for each word; a double-check is a different kind of check."},
  {"time": "0:21–0:28", "block": "Division undoes multiplication (hands-on)", "do": "Class slides 7–8. 6 × 7 = 42 and back; then 384 ÷ 16 on paper one step at a time, with <i>should be 24</i> on a sticky note first."},
  {"time": "0:28–0:35", "block": "Your turn on paper", "do": "Class slide 9. 322 ÷ 14 (the welcome dinner) and 576 ÷ 18 on paper, held up to the camera; why the quotient proves the product."},
  {"time": "0:35–0:41", "block": "Two checks, two jobs", "do": "Class slides 10–11. Nora's 374: the estimate misses it, division detects it. Then Zoe's 27 × 15 = 395: divide, read the remainder, multiply again."},
  {"time": "0:41–0:46", "block": "Which check catches it? The whole routine", "do": "Class slides 12–13. Six wrong products sorted by which check catches them; then the steps for 17 × 24 put in order."},
  {"time": "0:46–0:53", "block": "The mini-golf flyer (reading proof)", "do": "Class slides 14–15. Main idea first; $78 for 6 players, proved and double-checked; the rain sentence; a party of 25 players ($325)."},
  {"time": "0:53–0:57", "block": "Prove a product to Jonathan", "do": "Class slide 16. She picks 12 × 28 or 16 × 13, does the whole routine on paper, holds it up and explains; one <i>Although</i> or <i>If</i> sentence."},
  {"time": "0:57–0:59", "block": "Exit ticket", "do": "Class slide 17. 36 × 12, its division check, and what Lena should do about 28 R 11; alone on paper, she says the answers."},
  {"time": "0:59–1:00", "block": "Wrap-up", "do": "Class slide 18. Share the course page: tonight only the After-class lesson and 10 minutes of reading. Lesson 36 is Tuesday, in person; the spelling check and Page 2 are in the lesson."}],
 "watch": [
  "Dividing one factor by the other (24 ÷ 16) instead of the product by a factor. Ask: “Which number did the multiplying make? Start there.”",
  "Not knowing what quotient to expect. Have her write <i>should be __</i> on a sticky note before every division check.",
  "Calling a product right because the quotient is close (26 R 5 for 27). Say: “This check is exact. It lands on the other factor or it does not.”",
  "Trying to fix a wrong product by adding the remainder. The remainder only says there is an error; she multiplies again.",
  "Dropping the estimate now that she has division. Ask: “What if your division has the error? What tells you the size?”",
  "Long-division slips with a two-digit divisor (a first digit that is too big or too small). Have her estimate the digit with round numbers, then multiply to test it, as in January.",
  "Checking by multiplying again the same way. Ask: “Could you make the same slip twice? What is a different way to check?”",
  "Giving her own arithmetic as the proof in the reading questions. Ask: “Which sentence on the flyer tells you that?”",
  "Mixing up although and if. Ask: “Is the first part a surprise, or something that has to happen first?”",
  "“I can't do it” with a three-digit dividend and a two-digit divisor. Ask only for the first digit of the quotient, praise it, then the next step."],
 "packet_key": [
  {"item": "1", "answer": "mismatch → two things that should be the same but are not; double-check → to check a second time, in a different way; reverse → to go backward; to undo; error → a mistake; detect → to notice or find something; fee → the money you pay to do something; receipt → a slip of paper that shows what you paid"},
  {"item": "2", "answer": "planning; shopping; pricing"},
  {"item": "3", "answer": "estimated; deciding; copied"},
  {"item": "4", "answer": "hurried; budgeting"},
  {"item": "5", "answer": "322 ÷ 14 = 23; yes, 322 is right (23 is the other factor, no remainder)"},
  {"item": "6", "answer": f"816 ÷ 26 = 31 R 10; no, 816 is not right (there is a remainder; 31 × 26 = {31 * 26})"},
  {"item": "7", "answer": "180 cupcakes. 15 × 12 = 180; check 180 ÷ 12 = 15 (or 180 ÷ 15 = 12)."},
  {"item": "8", "answer": "This box holds 12 cupcakes."},
  {"item": "9", "answer": f"Estimate {ES(18, 25)}. Exact {18 * 25} (18 × 5 = 90, 18 × 20 = 360). Check: 450 ÷ 25 = 18 (or 450 ÷ 18 = 25)."},
  {"item": "10", "answer": f"Estimate {ES(13, 32)}. Exact {13 * 32} (13 × 2 = 26, 13 × 30 = 390). Check: 416 ÷ 32 = 13 (or 416 ÷ 13 = 32)."},
  {"item": "11", "answer": "Answers vary. Example: Although my estimate was close, I divided to check my product. Check: starts with Although, comma after the first part, and the second part is a complete sentence."}],
 "notes": "Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Tuesday. If she scores under 90, see which part slipped (the product, the long division, or reading what the quotient means) and open Lesson 36 (Tuesday, in person) with 8 minutes on that part, using the mini-golf flyer numbers again; then she retakes Show What You Know (a brand-new question set). Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. Tuesday night (after Lesson 36) has only page 2 of the Lesson 34 Packet; the Lesson 35 Practice and the Lesson 35 Packet (both pages) are on Wednesday. The family prints packets at home. This list has no linked lesson: every Math Foundations and Reading Power lesson that fits is already on an earlier list. Everything she handles today is already at her home: the spelling cards, the sticky notes and the project folder went home on Thursday, and she gets paper and a pencil herself, so no parent needs to prepare anything. If My Planning Facts is missing, she writes the Saturday facts on paper during the hello while you read them. The spelling check for the week is inside Lesson 36 tomorrow; she spelled four words out loud today and typed the other four on Thursday. Tomorrow she makes Page 2: The Saturday Outing; today's flyer gave her the second number for it (mini-golf for 6: $78, double-checked with 78 ÷ 6 = 13). Every price comes from the fixed project facts; the “what if” problems change only the number of people or boxes. " + PROMO}

L = {"student": "bailey", "n": 35, "title": "Check It with Division",
 "goal": "I can check a product two ways: with an estimate before I multiply and with division after, and I can tell what the quotient means.",
 "card": {"desc": "Practice day for Project week 2 of <b>Planning Grandma and Grandpa's Visit</b>, on Zoom. Bailey adds a second check to Thursday's estimate: she <b>divides the product by one factor</b> and looks for the other factor with no remainder. She sees which errors an estimate catches and which ones only division <b>detects</b>, and she puts the whole routine in order: estimate, multiply, compare, divide. She proves answers with sentences from a mini-golf flyer and works out the mini-golf cost for Page 2 of her plan. Workshop: four spelling words out loud and complex sentences with <b>although</b> and <b>if</b>. Seven new words, including <b>double-check</b> and <b>detect</b>. It builds on the estimate from Lesson 34 and on January's long division."},
 "win": "You estimated before and divided after. Two checks, and both agree. That answer is yours to trust!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Monday night: do the <a href=\"lesson-35.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
  "Monday night: read your chapter book for 10 minutes. Look at your 8 spelling cards one more time.",
  "Tuesday night: do page 2 of the <a href=\"packet-34.html\">Lesson 34 Packet</a>. That is all for tonight.",
  "Wednesday: do the <a href=\"practice-35.html\">Lesson 35 Practice</a>. Print the <a href=\"packet-35.html\">Lesson 35 Packet</a> and do both pages.",
  "Lesson 36 is <b>Tuesday, in person</b>. Bring your project folder and your 8 spelling cards. The spelling check is in the lesson."],
 "also": []}
save(L)
