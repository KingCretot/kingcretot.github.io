import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/bailey_L34_36")
from lib import *

TXT = ("<b>A text from Grandma</b> (Mom read it out loud at breakfast)<br>(1) Grandpa and I are counting the days until Saturday! (2) We have never played mini-golf, although we watched it on TV once. "
       "(3) If the museum has a space show, Grandpa wants to see it first. (4) Please keep the day simple, because we do not want you to spend too much on us. "
       "(5) Six tickets and six games sound like plenty of fun for one day.")
REV2 = ("<b>A review of the mini-golf course</b> (Dad read it on his phone)<br>(1) Our group of 15 played on Saturday afternoon. (2) We paid $13 for each player, and I checked the receipt twice. "
        "(3) Although the line was long, the game was worth the wait. (4) If you have little kids, ask for the short clubs. (5) We will be back next month.")
LAYOUT = ("<b>Page 2: The Saturday Outing</b> &nbsp; by Bailey<br><i>Who:</i> the whole family, 6 people &nbsp;·&nbsp; <i>First:</i> the science museum, $18 a ticket &nbsp;·&nbsp; <i>Then:</i> mini-golf, $13 a player<br>"
          "<b>Box 1:</b> My estimates<br><b>Box 2:</b> Exact costs<br><b>Box 3:</b> My check<br><b>Box 4:</b> What if?<br><b>Bottom:</b> my two sentences and a drawing with a caption")
VOC = [
 {"word": "layout", "pos": "noun", "emoji": "📐", "meaning": "The way the parts of a page are arranged.", "example": "The <b>layout</b> of Page 2 has a title at the top and four boxes under it."},
 {"word": "schedule", "pos": "noun", "emoji": "🗓️", "meaning": "A plan that tells what will happen and in what order.", "example": "Saturday's <b>schedule</b> is the museum first and mini-golf after."},
 {"word": "grand total", "pos": "noun", "emoji": "🧾", "meaning": "The final amount when every cost has been added together.", "example": "Add the tickets and the games to get the <b>grand total</b> for the outing."},
 {"word": "polished", "pos": "adjective", "emoji": "✨", "meaning": "Finished with care, so nothing is left to fix.", "example": "A <b>polished</b> page has clear numbers, checked math and no spelling mistakes."},
 {"word": "caption", "pos": "noun", "emoji": "🖼️", "meaning": "A few words under a picture that tell what it shows.", "example": "The <b>caption</b> under her drawing says <i>Grandpa at hole 18</i>."},
 {"word": "proofread", "pos": "verb", "emoji": "🔎", "meaning": "To read your own work slowly to find and fix mistakes.", "example": "<b>Proofread</b> your page: check each number, each comma and each spelling word."},
 {"word": "rehearse", "pos": "verb", "emoji": "🎤", "meaning": "To practice something out loud before you do it for other people.", "example": "Bailey will <b>rehearse</b> Page 2 before she presents it."},
]
def estq(a, b):
    return F(f"Round each factor to the nearest ten. Then estimate: <b>{a} × {b}</b> is about ____", N(est(a, b)),
             f"{a} rounds to {rnd(a)} and {b} rounds to {rnd(b)}. {ES(a, b)}.", "Round each factor to the nearest ten first. Then multiply the two round numbers.", f"Multiply {rnd(a)} × {rnd(b)}.")
def exq(a, b, lead="Estimate first. Then multiply on paper"):
    return F(f"{lead}: <b>{a} × {b}</b> = ____", N(a * b),
             f"Estimate: {ES(a, b)}. Then {a} × {b % 10} = {c(a * (b % 10))} and {a} × {b // 10 * 10} = {c(a * (b // 10 * 10))}. {c(a * (b % 10))} + {c(a * (b // 10 * 10))} = <b>{c(a * b)}</b>.",
             f"Your estimate is {c(est(a, b))}. Use the standard algorithm: ones row, then the zero placeholder and the tens row.", "Second row: write the zero placeholder first.")
def divq2(who, a, b):
    p = a * b
    return F(f"{who} multiplied {a} × {b} and got {c(p)}. Check it with division: <b>{c(p)} ÷ {b}</b> = ____", [a], f"{c(p)} ÷ {b} = <b>{a}</b>. That is the other factor, so {a} × {b} = {c(p)} is right.",
             "Use long division. If the product is right, the quotient is the other factor.", f"What times {b} is close to {str(p)[:2] if int(str(p)[:2]) >= b else str(p)[:3]}?", visual=LD(ld(p, b, blank=True)))
def means(who, a, b, wrong, pos):
    q, r = divmod(wrong, b); assert r and a * b != wrong and q != a
    ch = [f"{who}'s product is not right. The quotient should be exactly {a}, with no remainder.", f"{who}'s product is right, because {q} is close to {a}.", f"The right product is {c(wrong)} + {r}.", f"{who}'s product is right, because the remainder is smaller than {b}."]
    no = [None, "Close is not enough for this check. The quotient must be the other factor exactly, with no remainder.", f"Adding the remainder does not fix a product. Multiply again: {a} × {b} = {c(a * b)}.", "A remainder is always smaller than the divisor. Any remainder here means there is an error."]
    order = [0, 1, 2, 3]; order.insert(pos, order.pop(0))
    return M(f"{who} says <b>{a} × {b} = {c(wrong)}</b>. To check, she divides: <b>{c(wrong)} ÷ {b} = {q} R {r}</b>. What does that tell her?", [ch[i] for i in order], pos,
             f"If {c(wrong)} were right, {c(wrong)} ÷ {b} would be exactly {a}. It is {q} R {r}, so there is an error. The right product is {c(a * b)}.", [no[i] for i in order])
def whichcheck(who, a, b, wrong, pos):
    """mc: which check catches this error"""
    e = est(a, b); big = wrong > 3 * e or wrong * 3 < e
    q, r = divmod(wrong, b)
    if big:
        ch = [f"The estimate: {ES(a, b)}, and {c(wrong)} is nowhere near {c(e)}.", f"Only long division: {c(wrong)} ÷ {b}.", f"Multiplying {a} × {b} again the same way.", "Neither check. It looks right."]
        no = [None, "Division would catch it, but it is slow. This error is the wrong size, and a faster check sees that.", "Doing the same work again can repeat the same error.", f"Estimate: {ES(a, b)}. Is {c(wrong)} near that?"]
        why = f"{ES(a, b)}. {c(wrong)} is the wrong size, so the estimate catches it in seconds. (The right product is {c(a * b)}.)"
    else:
        ch = [f"Division: {c(wrong)} ÷ {b} = {q} R {r}, and the quotient should be exactly {a}.", f"The estimate: {ES(a, b)}, and {c(wrong)} is nowhere near {c(e)}.", f"Rounding {c(wrong)} to the nearest ten.", "Neither check. It looks right."]
        no = [None, f"{c(wrong)} is close to {c(e)}, so the estimate stays quiet. This error is small.", "Rounding the answer does not check it.", f"Divide {c(wrong)} by {b}. Do you get exactly {a}?"]
        why = f"{c(wrong)} is close to the estimate, {c(e)}, so the estimate cannot catch it. Division can: {c(wrong)} ÷ {b} = {q} R {r}, not {a}. (The right product is {c(a * b)}.)"
    order = [0, 1, 2, 3]; order.insert(pos, order.pop(0))
    return M(f"{who} wrote <b>{a} × {b} = {c(wrong)}</b>. That is wrong. Which check catches the error?", [ch[i] for i in order], pos, why, [no[i] for i in order])
def spell_q(word, clue): return SW(word, "Type the spelling word: <i>" + clue + "</i>")
assert 6 * 18 == 108 and 6 * 13 == 78 and 108 + 78 == 186 and 18 + 13 == 31 and 6 * 31 == 186 and 14 * 31 == 434 and 120 + 60 == 180
assert 29 * 14 == 406 and 29 * 4 == 116 and 29 * 10 == 290 and 406 // 14 == 29 and est(29, 14) == 300
assert 34 * 19 == 646 and 34 * 9 == 306 and est(34, 19) == 600

teach = [
 {"type": "hello", "title": "Make It: The Saturday Outing",
  "text": "On Thursday you learned to <b>estimate first</b>. Yesterday you learned to <b>check with division</b>. Today you use both for real. You are making <b>Page 2</b> of your plan for Grandma and Grandpa's visit: <b>The Saturday Outing</b>.",
  "visual": {"kind": "emoji", "text": "🚀⛳📝"},
  "notes": {"do": "Set out on the table: plain paper (two sheets, one for a draft), a pencil, colored pencils, her project folder (she brings it; have a spare), her 8 spelling cards face down, and her book. Nothing is printed today. Open the Class lesson; today is in person, so she taps and types her own answers.",
            "say": "“For two lessons you have been getting ready. Today you are the planner. By the end of the hour there will be a real page in your folder, with estimates, exact costs and a check.”",
            "ask": "“How did last night's Show What You Know go?” Then: “Open your folder to My Planning Facts. Read me the Saturday line.” (Check her Lesson 35 score before class.)",
            "listen": "“An outing for the whole family, 6 people: the science museum at $18 a ticket, then mini-golf at $13 a player.” If the sheet or the folder is not here, write that line on plain paper for her and use the spare folder."}},
 {"type": "talk", "kick": "Book Talk", "title": "Plans in your book", "text": "Think about your chapter book.",
  "prompts": ["Tell the most important thing that happened since Monday.",
              "Did a character in your book make a <b>plan</b>? Did they check it before they started? What happened?",
              "Finish this sentence about your book: <i>If … had checked first, …</i>"],
  "starters": ["Since Monday, …", "… planned to … but …", "If … had checked first, …"],
  "notes": {"do": "5 minutes. She holds the book. In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i>; ask what she is reading now. Write her <i>If</i> sentence on paper exactly as she says it and keep it for Class slide 5.",
            "ask": "“What is the difference between a plan and a wish?”",
            "listen": "A real event from her reading and a plan a character made (or should have made). A plan has steps and a check; that is what her page will have."}},
 {"type": "recall", "kick": "Warm-up", "title": "Both checks, one more time", "text": "Type the answer.",
  "items": [
   F("Round each factor. <b>42 × 18</b> is about ____", N(est(42, 18)), f"42 rounds to 40 and 18 rounds to 20. {ES(42, 18)}.", "Round 42 and 18 to the nearest ten. Then multiply the round numbers."),
   F(f"Dad multiplied 42 × 18 and got {42 * 18}. Check it with division: <b>{42 * 18} ÷ 18</b> = ____", ["42"], f"18 × 4 = 72, and 75 − 72 = 3. Bring down the 6: 36. 18 × 2 = 36. The quotient is <b>42</b>, the other factor, so {42 * 18} is right.", "18 does not fit into 7, so start with 75. How many 18s fit into 75?", "The quotient should be the other factor.", visual=LD(ld(756, 18, blank=True))),
  ],
  "notes": {"do": "Check her Lesson 35 score first. She types her own answers and does the division on paper.",
            "say": "“An estimate before, a division after. Those are the two checks that go on your page today.”",
            "listen": "800 and 42. If the division is slow, let her finish it: Page 2 needs two short divisions and one with a two-digit divisor."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spelling check",
  "text": "Cards face down. Listen to the word, read the clue, and type the word. This is this week's spelling check.",
  "items": [
   SW("planning", "Bailey is ____ every part of the weekend."),
   SW("budgeting", "Mom says ____ is easier with a list."),
   SW("pricing", "The museum is ____ every ticket at $18."),
   SW("estimated", "I ____ the cost before I multiplied."),
   SW("copied", "Dad ____ the recipe for Sunday brunch."),
   SW("hurried", "Cam ____ to the gate to meet Grandpa."),
   SW("shopping", "Grandma loves ____ for postcards."),
   SW("deciding", "We are ____ where to eat lunch on Saturday."),
  ],
  "notes": {"do": "This is the week's spelling check, typed by her. Say each word once, clearly, then let her read the clue and type. Do not help. Write down which words she gets on the first try: that is her score out of 8.",
            "say": "“Eight words. Say the base word in your head, look at how it ends, pick the rule, then type.”",
            "listen": "First-try score out of 8 (write it in the Weekly Score Log). For any miss, after all eight she flips the card, says the base word and the rule, and types it again."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Sentence builder: although and if",
  "text": "Your page needs two strong sentences. <b>Although</b> shows a surprise. <b>If</b> tells what has to happen first. When that part comes first, a <b>comma</b> comes after it.",
  "items": [
   M("Which word fits best?<br><i>____ we go to both places, the outing will take most of the day.</i>", ["Although", "If", "Until"], 1,
     "Going to both places has to happen first; then the day is long. <b>If</b> tells what has to happen first.",
     ["<i>Although</i> shows a surprise. A long day is no surprise when you go to two places.", None, "<i>Until</i> tells when something stops. This sentence tells what follows from going to both places."]),
   M("Which sentence is written correctly?",
     ["Although the museum costs more than mini-golf both are on the plan.", "Although, the museum costs more than mini-golf both are on the plan.", "Although the museum costs more than mini-golf. Both are on the plan.", "Although the museum costs more than mini-golf, both are on the plan."], 3,
     "The <i>although</i> part comes first, so the comma goes after that whole part: after <i>mini-golf</i>.",
     ["The comma is missing after the <i>although</i> part.", "The comma goes after the whole <i>although</i> part, not after the word <i>although</i>.", "<i>Although the museum costs more than mini-golf</i> cannot stand alone, so it cannot end with a period.", None]),
  ],
  "notes": {"do": "Then she checks the comma in her <i>If</i> sentence from the Book Talk. Tell her she will write one <i>Although</i> sentence and one <i>If</i> sentence on her page at the end, so she can start thinking about them now.",
            "ask": "“Why did you pick that word? Where does the first part end?”",
            "listen": "Although = surprise; if = what has to happen first. Comma after the whole first part, and a complete sentence after it."}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Tap each card to flip it. Read it out loud. Then use the word in your own sentence.", "words": VOC,
  "notes": {"do": "She taps one card at a time, reads it and makes her own sentence. Keep it quick: these are working words for the page she is about to make.",
            "say": "“Layout, caption, polished: that is how the page looks. Schedule and grand total: that is what the page says. Proofread and rehearse: that is what you do when it is finished.”",
            "ask": "“What is Saturday's schedule?” “Is a grand total an estimate or an exact number?”",
            "listen": "Museum first, then mini-golf. A grand total is exact. If she mixes up <i>proofread</i> and <i>rehearse</i>: proofread is with your eyes, rehearse is with your voice."}},
 {"type": "learn", "kick": "Review", "title": "The whole week in one problem",
  "text": "Here is everything you learned this week, on one product: <b>29 × 14</b>.",
  "visual": LD(vm(29, 14)),
  "steps": [
   {"text": f"<b>Estimate.</b> 29 → 30 and 14 → 10. {ES(29, 14)}."},
   {"text": "<b>Multiply.</b> 29 × 4 = 116. Zero placeholder, then 29 × 1 ten = 290. 116 + 290 = <b>406</b>."},
   {"text": "<b>Compare.</b> 406 is in the hundreds, like 300. It is more than the estimate because 14 was rounded down a lot. Reasonable."},
   {"text": "<b>Check.</b> 406 ÷ 14 = 29, the other factor, with no remainder. The product is right."},
  ],
  "tip": "Estimate before. Divide after. Two checks, two jobs.",
  "notes": {"do": "She reads each step out loud as you reveal it and points to the matching row of the work. Write <b>Estimate · Multiply · Compare · Check</b> on the top corner of her draft sheet.",
            "ask": "“Which check is fast? Which check is sure? Which one catches a missing zero placeholder?”",
            "listen": "The estimate is fast and catches the wrong size; division is sure and catches small slips. Two minutes; this is a reminder, not a new idea."}},
 {"type": "tap", "kick": "Review", "title": "Quick check before you build", "text": "Sticky note or scrap paper first. Then type.",
  "items": [
   estq(34, 19),
   F("Now multiply on paper: <b>34 × 19</b> = ____", N(34 * 19), "34 × 9 = 306 and 34 × 10 = 340. 306 + 340 = <b>646</b>. That is close to 600.", "First row: 34 × 9. Second row: zero placeholder, then 34 × 1.", "The first row is 306."),
   F("Check it with division. Divide your product by <b>19</b>. What quotient shows that your product is right? ____", ["34"], "646 ÷ 19 = <b>34</b>, the other factor, with no remainder.", "Divide the product you just found by 19. A right product gives the other factor.", "The quotient should be the other factor."),
  ],
  "notes": {"do": "She works on the draft sheet and types her answers. This is the last practice before the page; if all three are right on the first try, move on at once.",
            "listen": "600, 646 and 34. If the product is wrong, have her find it herself with the two checks before you say anything."}},
 {"type": "learn", "kick": "Real-world reading", "title": "A text from Grandma",
  "text": "Grandma sent this text. Read it out loud. A good planner listens to the guests.",
  "visual": P(TXT),
  "steps": [{"text": "What is Grandma's text mostly about? Say it in one sentence."}, {"text": "Find the sentence with <b>although</b> and the sentence that starts with <b>If</b>. One of them has no comma. Why?"}],
  "tip": "When you answer, point to the sentence that proves it.",
  "notes": {"do": "She reads the whole text out loud once. Then she finds sentences 2 and 3.",
            "ask": "“What is the main idea?” “Why is there no comma before <i>although</i> in sentence 2?”",
            "listen": "Main idea: Grandma and Grandpa are excited about Saturday and want a simple day that does not cost too much. Sentence 2 has no comma because the <i>although</i> part comes last."}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with the sentence", "text": "Answer. Then prove it with a sentence from the text.",
  "items": passage_items([
   M("Which sentence <b>proves</b> that Bailey must plan for 6 museum tickets <b>and</b> 6 games of mini-golf?",
     ["(1) Grandpa and I are counting the days until Saturday!", "(2) We have never played mini-golf, although we watched it on TV once.", "(5) Six tickets and six games sound like plenty of fun for one day.", "(4) Please keep the day simple, because we do not want you to spend too much on us."], 2,
     "Sentence 5 names both: six tickets and six games.", ["Sentence 1 says they are excited. It gives no numbers.", "Sentence 2 is about mini-golf only, and it gives no number of players.", None, "Sentence 4 is about spending, not about how many tickets or games."]),
   M("At the museum, what should the family do first? Which sentence <b>proves</b> it?",
     ["(3) If the museum has a space show, Grandpa wants to see it first.", "(5) Six tickets and six games sound like plenty of fun for one day.", "(2) We have never played mini-golf, although we watched it on TV once.", "(1) Grandpa and I are counting the days until Saturday!"], 0,
     "Sentence 3 says Grandpa wants to see the space show first.", [None, "Sentence 5 gives the number of tickets and games, not what to do first.", "Sentence 2 is about mini-golf, not the museum.", "Sentence 1 says they are excited."]),
   M("Grandma will be glad that Bailey estimates and checks every cost. Which sentence <b>proves</b> that Grandma cares about the cost?",
     ["(2) We have never played mini-golf, although we watched it on TV once.", "(4) Please keep the day simple, because we do not want you to spend too much on us.", "(3) If the museum has a space show, Grandpa wants to see it first.", "(5) Six tickets and six games sound like plenty of fun for one day."], 1,
     "Sentence 4 says <i>we do not want you to spend too much on us</i>.", ["Sentence 2 is about never having played mini-golf.", None, "Sentence 3 is about the space show.", "Sentence 5 says the day sounds like plenty of fun. It does not talk about money."]),
   F("Sentence 2 has a word that shows a surprise. Type that word: ____", ["although"], "<b>Although</b> shows the surprise: they have never played, yet they have watched it.", "Which starter word from this week shows a surprise?", "It starts with <b>alth</b>."),
  ], TXT),
  "notes": {"do": "For each answer she puts her finger on the sentence and reads it out loud.",
            "say": "“Sentence 5 is your order: six tickets, six games. Sentence 4 is why your checks matter.”",
            "listen": "Sentence 5, sentence 3, sentence 4, and <i>although</i>. She can use sentence 3 for the schedule line or the caption on her page."}},
 {"type": "learn", "kick": "Make it · Step 1", "title": "Set up your page",
  "text": "Take a clean sheet of plain paper. Turn it the tall way. Here is the <b>layout</b>. Copy it in pencil, and keep every word legible.",
  "visual": P(LAYOUT),
  "steps": [
   {"text": "At the top, write the title: <b>Page 2: The Saturday Outing</b>. Write your name."},
   {"text": "Under the title, write the <b>schedule</b> line from My Planning Facts: who is going, what comes first, what comes after, and each price."},
   {"text": "Draw <b>four boxes</b> down the page and label them: My estimates · Exact costs · My check · What if?"},
   {"text": "Leave room at the bottom for two sentences and a small drawing."},
  ],
  "tip": "Pencil first. Color comes at the end, after the math is checked.",
  "notes": {"do": "She sets up the real page now (not the draft sheet): title, name, the schedule line copied from My Planning Facts, four labeled boxes, space at the bottom. Three minutes. Do not let her decorate yet.",
            "say": "“A planner's page has to be read by someone else. Mom and Dad should find every number without asking you.”",
            "ask": "“Which box will you fill in first? Why does the estimate box come before the exact box?”",
            "listen": "Estimates first, because the estimate is the promise the exact answer has to keep. The prices on her schedule line are $18 and $13 for 6 people."}},
 {"type": "tap", "kick": "Make it · Step 2", "title": "Box 1: My estimates",
  "text": "Round each price to the nearest ten. The 6 is a one-digit factor, so it stays. Type each estimate. Then write the whole line in <b>Box 1</b> on your page.",
  "items": [
   F("Museum: <b>6 × $18</b> is about 6 × $20 = ____ dollars", D(120), "18 rounds to 20. 6 × 20 = <b>120</b>.", "6 × 2 = 12. Then shift one place."),
   F("Mini-golf: <b>6 × $13</b> is about 6 × $10 = ____ dollars", D(60), "13 rounds to 10. 6 × 10 = <b>60</b>.", "Six tens."),
   F("Add your two estimates. The whole outing costs about ____ dollars.", D(180), "120 + 60 = <b>180</b>.", "Add the museum estimate and the mini-golf estimate."),
  ],
  "notes": {"do": "After each answer she writes the full line in Box 1 on her page, for example: <i>Museum: 6 × $18 is about 6 × $20 = $120.</i> Three lines in the box.",
            "ask": "“One price was rounded up and one was rounded down. What does that tell you about your total estimate?”",
            "listen": "$120, $60, about $180. One up and one down, so the total estimate should land close to the exact total."}},
 {"type": "tap", "kick": "Make it · Step 3", "title": "Box 2: Exact costs",
  "text": "Now multiply to get the exact costs. Work on your draft sheet. Type each answer. Then write the equations in <b>Box 2</b> on your page.",
  "items": [
   F("Museum tickets: <b>6 × 18</b> = ____", D(108), "6 × 10 = 60 and 6 × 8 = 48. 60 + 48 = <b>108</b>.", "6 × 8 = 48. Write the 8, carry the 4. Then 6 × 1 = 6, plus 4."),
   F("Mini-golf: <b>6 × 13</b> = ____", D(78), "6 × 10 = 60 and 6 × 3 = 18. 60 + 18 = <b>78</b>.", "6 × 3 = 18. Write the 8, carry the 1. Then 6 × 1 = 6, plus 1."),
   F("Add the two exact costs. The <b>grand total</b> for the outing is ____ dollars.", D(186), "108 + 78 = <b>186</b>.", "Line up the ones. 8 + 8 = 16: write the 6, carry the 1."),
   M("Compare your grand total with your total estimate from Box 1. Which sentence is true?",
     ["It is not reasonable, because it does not match the estimate exactly.", "It is reasonable, because it is close to the estimate.", "It is not reasonable, because it is more than the estimate.", "You cannot tell until you multiply again."], 1,
     "The estimate was about $180 and the grand total is $186. They are close, so the grand total is reasonable.",
     ["An estimate almost never matches exactly. Close is what you want.", None, "A little more or a little less is fine. Look at how close they are.", "Comparing with the estimate tells you right now. Dividing will make you sure."]),
  ],
  "notes": {"do": "She writes three equations in Box 2: 6 × $18 = $108, 6 × $13 = $78, and $108 + $78 = $186, and circles the grand total. Then she writes one word next to the box: <i>reasonable</i>.",
            "say": "Praise each line as it goes on the page: “$108. That is exactly what you worked out from the museum ad on Thursday.”",
            "ask": "“Your museum estimate was $120 and the exact cost is $108. Why is the exact cost less?”",
            "listen": "$108, $78, $186, reasonable. The museum cost is less than its estimate because 18 was rounded up; the mini-golf cost is more than its estimate because 13 was rounded down."}},
 {"type": "tap", "kick": "Make it · Step 4", "title": "Box 3: My check",
  "text": "Division undoes multiplication. Check each cost. Then check the grand total a second way. Write each check in <b>Box 3</b>.",
  "items": [
   F("Check the museum cost: <b>108 ÷ 6</b> = ____", ["18"], "108 ÷ 6 = <b>18</b>, the price of one ticket. The museum cost is right.", "6 fits into 10 one time. 10 − 6 = 4. Bring down the 8.", "It should match the ticket price."),
   F("Check the mini-golf cost: <b>78 ÷ 6</b> = ____", ["13"], "78 ÷ 6 = <b>13</b>, the price for one player. The mini-golf cost is right.", "6 fits into 7 one time. 7 − 6 = 1. Bring down the 8.", "It should match the price for one player."),
   F("A second way to check the grand total: one person pays $18 + $13 = $31. So six people pay <b>6 × 31</b> = ____ dollars.", D(186), "6 × 31 = <b>186</b>. It matches the grand total in Box 2.", "6 × 30 = 180 and 6 × 1 = 6."),
  ],
  "notes": {"do": "She writes the three checks in Box 3 with a check mark after each: 108 ÷ 6 = 18 ✓, 78 ÷ 6 = 13 ✓, 6 × $31 = $186 ✓.",
            "say": "“Two different roads, the same $186. Now nobody can argue with your grand total.”",
            "ask": "“What would it mean if 108 ÷ 6 came out to 17 R 6?”",
            "listen": "18, 13 and 186. A remainder would be a mismatch: an error in the product or in the division, and she would multiply again."}},
 {"type": "tap", "kick": "Make it · Step 5", "title": "Box 4: What if?",
  "text": "Mom wonders: <i>What if all 14 dinner guests came on the outing?</i> One person pays $31 for a ticket and a game. Use the <b>whole routine</b>: estimate, multiply, compare, check. Write it in <b>Box 4</b>.",
  "items": [
   F("Estimate. Round each factor: <b>14 × 31</b> is about ____", N(est(14, 31)), f"14 rounds to 10 and 31 rounds to 30. {ES(14, 31)}.", "Round 14 and 31 to the nearest ten. Then multiply the round numbers.", "10 × 30"),
   F("Multiply the standard way: <b>14 × 31</b> = ____", D(14 * 31), "14 × 1 = 14 and 14 × 30 = 420. 14 + 420 = <b>434</b>.", "First row: 14 × 1. Second row: zero placeholder, then 14 × 3.", "The second row is 420."),
   M("Compare. You rounded <b>both</b> factors down. So the exact cost should be ____ your estimate.", ["more than", "less than", "exactly the same as", "half of"], 0,
     "Both factors got smaller when you rounded, so the estimate is too low. The exact cost is more than $300.",
     [None, "Rounding down makes the estimate smaller than the real answer, not bigger.", "An estimate is almost never exactly right.", "Nothing was cut in half. Think about which way each factor was rounded."]),
   F("Check. Divide your product by <b>14</b>. What quotient shows that your product is right? ____", ["31"], "434 ÷ 14 = <b>31</b>, the cost for one person, with no remainder.", "Divide the product you just found by 14. A right product gives the other factor.", "14 × 3 = 42"),
  ],
  "notes": {"do": "This is the week's skill at full size: two-digit × two-digit, with both checks. She does the algorithm and the long division on her draft sheet, then copies four short lines into Box 4: the estimate, the product, <i>more than my estimate (both rounded down)</i>, and the division check.",
            "say": "“This one is only a what-if. Your plan stays at 6 people. But now you can answer Mom in one minute.”",
            "ask": "“Could 14 people go and still stay inside the $900 budget for the whole weekend?” (She does not need to answer with a number today; Page 3 is the whole budget.)",
            "listen": "300, $434, more than, and 31. In the division: 14 × 3 = 42, 43 − 42 = 1, bring down the 4, 14 × 1 = 14."}},
 {"type": "learn", "kick": "Make it · Step 6", "title": "Sentences, a drawing, and a proofread",
  "text": "The math is done and checked. Now finish the page.",
  "steps": [
   {"text": "Write one sentence that starts with <b>Although</b> about the outing. <i>Although the museum costs more than mini-golf, …</i>"},
   {"text": "Write one sentence that starts with <b>If</b> and uses your grand total. <i>If all 6 of us go to both places, …</i>"},
   {"text": "Draw one small picture of Saturday. Write a <b>caption</b> under it."},
   {"text": "<b>Proofread.</b> Touch each number and check it against My Planning Facts. Check both commas. Check your spelling words."},
   {"text": "Now you may add color: trace the title and circle the grand total."},
  ],
  "tip": "A complete sentence starts with a capital letter, ends with a period, and tells a whole thought.",
  "notes": {"do": "Six minutes. She writes the two sentences in pencil at the bottom of the page, draws a small picture with a caption, and proofreads with her finger on each number. Color comes last. Do not write for her; if a sentence is not complete, ask a question and let her fix it.",
            "ask": "“Read me your <i>Although</i> part alone. Can it stand alone? Where does it end?” “Which number on your page did you copy, and which did you work out?”",
            "listen": "Something like: “Although the museum costs more than mini-golf, both fit in our plan.” and “If all 6 of us go to both places, the outing costs $186.” A comma after the first part of each. The copied numbers are 6, $18 and $13; everything else she worked out."}},
 {"type": "talk", "kick": "Rehearse", "title": "Read your page out loud",
  "text": "Stand up. Hold your page. You are presenting to Mom and Dad in a few weeks, so <b>rehearse</b> now.",
  "prompts": ["Read your title and your schedule line.", "Explain <b>one</b> calculation: what you estimated, what the exact cost is, and how you checked it.", "Read your two sentences. Then say your grand total one more time."],
  "starters": ["On Saturday, the whole family …", "I estimated … Then I multiplied and got … I checked it by …", "The grand total for the outing is …"],
  "notes": {"do": "4 minutes. She stands and reads the page to you. Then score it with the one-minute rubric in the teacher notes (three lines: math is right, sentences are complete, she can explain it) and tell her one thing that was strong. The page goes in her project folder.",
            "ask": "One question, as Mom or Dad would ask it: “How do you know $186 is right?”",
            "listen": "She names both checks: the estimate (about $180) and division (108 ÷ 6 = 18, 78 ÷ 6 = 13) or the second way (6 × $31). A loud, clear voice and complete sentences."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan before Thursday",
  "text": "Page 2 is in your folder: <b>estimates, exact costs, and a check</b>. Next is <b>Lesson 37</b>, on Thursday, in person.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and 10 minutes of reading."},
   {"text": "<b>Tonight, from Monday's list:</b> page 2 of the Lesson 34 Packet."},
   {"text": "<b>Wednesday, from Monday's list:</b> the Lesson 35 Practice and the Lesson 35 Packet."},
   {"text": "<b>After Thursday:</b> the Lesson 36 Practice and Packet will be on your next list."},
  ],
  "tip": "Your project folder goes home with you. Bring it back on Thursday with Page 1 and Page 2 inside.",
  "notes": {"do": "Open the course page and go through the Lesson 36 task list with her (and with Tia if she is there). Remind her that Monday's list is still open: page 2 of the Lesson 34 Packet tonight, and the Lesson 35 Practice and Packet on Wednesday. Page 2 goes in the project folder, and the folder goes in her bag.",
            "say": "“Two pages done. On Thursday you start the big one: the whole budget.”",
            "ask": "“What are the three things every cost on your page has?” (An estimate, an exact answer, a check.)"}},
]
assert len(teach) == 18

slides = [
 {"type": "hello", "title": "On Your Own: The Saturday Outing", "text": "In class you made Page 2 of your plan, with estimates, exact costs and a check. Now show that you can do all three on your own. Have paper and a pencil ready. It takes about 25 minutes and ends with <b>Show What You Know</b>.", "visual": {"kind": "emoji", "text": "🚀⛳✅"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Present your page", "text": "Take Page 2 out of your project folder. Find someone at home, or sit down with River and Cam. Say it out loud before you go on.",
  "prompts": ["Read your title, your schedule line and your grand total.", "Explain how you know the grand total is right. Name <b>both</b> checks.", "Tell about a plan that a character made in your chapter book."],
  "starters": ["The Saturday outing is …", "First I estimated … Then I checked by …", "In my book, … planned to …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": VOC},
 {"type": "learn", "kick": "Remember", "title": "Estimate, multiply, compare, check", "text": "Every cost on a plan page gets the same four steps.",
  "visual": BT("estimate → multiply → compare → check"),
  "steps": [
   {"text": "<b>Estimate.</b> Round each two-digit factor to the nearest ten. A one-digit factor stays."},
   {"text": "<b>Multiply.</b> Ones row, zero placeholder, tens row, add."},
   {"text": "<b>Compare.</b> Is the product close to the estimate? Both rounded down: the product is more. Both rounded up: it is less."},
   {"text": "<b>Check.</b> Product ÷ one factor = the other factor, with no remainder."},
  ],
  "tip": "The estimate catches the big errors. Division catches the small ones."},
 {"type": "order", "kick": "Put in order", "title": "13 boxes of cupcakes", "text": "A neighbor orders <b>13 boxes of cupcakes at $28 a box</b>. Put the steps for finding the cost in order.",
  "steps": ["Write what you are finding: the cost of 13 boxes at $28 a box.", f"Estimate: {ES(13, 28)}.", f"Multiply: 13 × 28 = {13 * 28}.", f"Compare: {13 * 28} is in the hundreds, like 300.", f"Check with division: {13 * 28} ÷ 28 = 13.", f"Write a sentence: The cupcakes cost ${13 * 28}.", "Proofread: check each number and each word."],
  "why": "Say what you are finding, estimate, multiply, compare, check, write the answer in a sentence, proofread.", "hint": "The estimate comes before the multiplying. Proofreading comes last."},
 {"type": "tap", "kick": "Reading proof", "title": "Read the review", "text": "Read the review. Answer, and find the sentence that proves it.",
  "items": passage_items([
   F("What did the group pay in all? ____ dollars", D(15 * 13), f"15 players at $13 each: 15 × 13 = <b>{15 * 13}</b>. (15 × 3 = 45 and 15 × 10 = 150.)", "Find the number of players and the price for each player. Multiply."),
   M("Which sentence <b>proves</b> the price for each player?", ["(1) Our group of 15 played on Saturday afternoon.", "(3) Although the line was long, the game was worth the wait.", "(2) We paid $13 for each player, and I checked the receipt twice.", "(4) If you have little kids, ask for the short clubs."], 2,
     "Sentence 2 says <i>we paid $13 for each player</i>.", ["Sentence 1 gives the number of players, not the price.", "Sentence 3 is about the line.", None, "Sentence 4 is about short clubs."]),
   F("The writer checks the receipt with division: the total divided by 13. What quotient shows that the receipt is right? ____", ["15"], "Division undoes multiplication. The total ÷ 13 should be the other factor: the <b>15</b> players in sentence 1.", "Product ÷ one factor = the other factor. Which number is the other factor?"),
   M("Which sentence <b>proves</b> that the writer thinks the wait was worth it?", ["(5) We will be back next month.", "(1) Our group of 15 played on Saturday afternoon.", "(4) If you have little kids, ask for the short clubs.", "(3) Although the line was long, the game was worth the wait."], 3,
     "Sentence 3 says <i>the game was worth the wait</i>.", ["Sentence 5 says they will come back. It does not talk about the wait.", "Sentence 1 tells who played and when.", "Sentence 4 gives a tip about clubs.", None]),
  ], REV2)},
 {"type": "tap", "kick": "Your turn", "title": "Estimate, multiply, check", "text": "Solve on paper. Then type the answer.",
  "items": [
   estq(44, 21),
   F("Now multiply on paper: <b>44 × 21</b> = ____", N(44 * 21), f"44 × 1 = 44 and 44 × 20 = 880. 44 + 880 = <b>{44 * 21}</b>. That is in the same range as 800.", "First row: 44 × 1. Second row: zero placeholder, then 44 × 2.", "The second row is 880."),
   F("Check it. Divide your product by <b>21</b>. What quotient shows that your product is right? ____", ["44"], f"{44 * 21} ÷ 21 = <b>44</b>, the other factor, with no remainder.", "Divide the product you just found by 21. A right product gives the other factor."),
   M("Lena estimates <b>35 × 25</b> as 40 × 30 = 1,200. She rounded both factors up. So the exact answer is ____ 1,200.", ["more than", "exactly", "less than", "twice"], 2,
     f"Both factors got bigger when she rounded, so the estimate is too high. The exact answer is {35 * 25}, which is less than 1,200.",
     ["Rounding up makes the estimate bigger than the real answer.", "An estimate is almost never exactly right.", None, "Nothing was doubled. Think about which way each factor was rounded."]),
  ]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Fix the spelling, build the sentence", "text": "Proofread like a planner. Type each word the right way. Then pick the best sentence.",
  "items": [
   SW("planning", None, fix=True), SW("budgeting", None, fix=True), SW("copied", None, fix=True), SW("shopping", None, fix=True),
   M("Which word fits best?<br><i>____ Grandpa has never played mini-golf, he says he will win.</i>", ["If", "Although", "Because"], 1, "Never played, yet sure he will win: that is a surprise. <b>Although</b> shows a surprise.",
     ["<i>If</i> tells what has to happen first. Grandpa has already never played.", None, "Never having played is not a reason to win."]),
   M("Which sentence is written correctly?", ["If we finish early, we will stop for ice cream.", "If we finish early we will, stop for ice cream.", "If, we finish early we will stop for ice cream.", "If we finish early. We will stop for ice cream."], 0, "The <i>if</i> part comes first, so the comma goes after it: after <i>early</i>.",
     [None, "The <i>if</i> part ends at <i>early</i>. Put the comma there.", "The comma goes after the whole <i>if</i> part, not after the word <i>if</i>.", "<i>If we finish early</i> cannot stand alone, so it cannot end with a period."]),
  ]},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("Use the standard algorithm: <b>45 × 32</b> = ____", N(45 * 32), f"45 × 2 = 90 and 45 × 30 = {c(45 * 30)}. 90 + {c(45 * 30)} = <b>{c(45 * 32)}</b>.", "Ones row first. Then the zero placeholder and the tens row.", "The second row is 1,350."),
   F("<b>4,200 ÷ 6</b> = ____", ["700"], "42 hundreds ÷ 6 = 7 hundreds: <b>700</b>. Both zeros stay in the quotient.", "Think 42 ÷ 6. Then keep the zeros that hold the places."),
  ]},
]
assert 13 * 28 == 364 and 364 // 28 == 13 and est(13, 28) == 300 and 44 * 21 == 924 and 35 * 25 == 875 and 45 * 30 == 1350

def people(n):
    return F(f"<b>{n} friends</b> go on the same outing. One person pays $31 for a museum ticket and a game of mini-golf. What do {n} people pay? ____ dollars", D(n * 31), f"{n} × 31 = <b>{n * 31}</b>. ({n} × 30 = {n * 30} and {n} × 1 = {n}.)", f"Multiply {n} × 31.")
def westq(q, a, b):
    return F(q, D(est(a, b)), f"{a} rounds to {rnd(a)} and {b} rounds to {rnd(b)}. {ES(a, b)}.", "Round each factor to the nearest ten. Then multiply the round numbers.", f"{rnd(a)} × {rnd(b)}")
sets = [
 [estq(46, 32), exq(25, 36), divq2("Dad", 26, 17), whichcheck("Zoe", 31, 42, 13020, 1), people(8), means("Lena", 23, 31, 703, 2),
  westq("What if <b>24 guests</b> came to the welcome dinner at <b>$23</b> a plate? Round each factor. The cost is about ____ dollars.", 24, 23),
  M("<i>Dad's note on the fridge: (1) Saturday: the museum first, then mini-golf. (2) All 6 of us need a ticket and a game. (3) If we leave the house by nine, we will be home before dinner.</i><br>Which sentence <b>proves</b> how many tickets to buy?", ["sentence 1", "sentence 3", "none of them", "sentence 2"], 3,
    "Sentence 2 says all 6 need a ticket and a game.", ["Sentence 1 gives the order of the day, not how many people.", "Sentence 3 is about what time to leave.", "One sentence gives the number of people. Look for the 6.", None]),
  spell_q("pricing", "The shop is ____ all the postcards at one dollar."),
  M("Which word means <i>finished with care, so nothing is left to fix</i>?", ["polished", "layout", "caption", "schedule"], 0, "<i>Polished</i> means finished with care.", [None, "A layout is how the parts of a page are arranged.", "A caption is the words under a picture.", "A schedule tells what happens and in what order."])],
 [estq(27, 44), exq(37, 24), divq2("Mom", 24, 19), whichcheck("Nora", 21, 38, 788, 3), people(9), means("Maya", 36, 22, 782, 0),
  westq("What if a class of <b>27 students</b> went to the science museum at <b>$18</b> a ticket? Round each factor. The cost is about ____ dollars.", 27, 18),
  M("<i>Mom's list for Saturday: (1) Museum tickets: 6 at $18. (2) Mini-golf: 6 players at $13. (3) Although lunch is not on the list yet, we will pack sandwiches from home.</i><br>Bailey says the museum costs more than mini-golf. Which two sentences <b>prove</b> it?", ["sentences 1 and 3", "sentences 1 and 2", "sentences 2 and 3", "only sentence 3"], 1,
    "Sentence 1 gives the museum price and sentence 2 gives the mini-golf price for the same 6 people. $18 is more than $13.", ["Sentence 3 is about lunch. You need the mini-golf price.", None, "Sentence 3 is about lunch. You need the museum price.", "Sentence 3 is about lunch, not about either price."]),
  spell_q("budgeting", "With careful ____, we will have money left over."),
  M("The final amount when every cost has been added together is the ____.", ["schedule", "caption", "grand total", "layout"], 2, "The <i>grand total</i> is the final amount after every cost is added.", ["A schedule tells what happens and in what order.", "A caption is the words under a picture.", None, "A layout is how the parts of a page are arranged."])],
 [estq(53, 28), exq(42, 23), divq2("Grandpa", 22, 18), whichcheck("Maya", 48, 19, 91, 0), people(12), means("Zoe", 16, 43, 678, 1),
  westq("What if <b>33 players</b> came to mini-golf at <b>$13</b> a player? Round each factor. The cost is about ____ dollars.", 33, 13),
  M("<i>Grandpa's text: (1) I have my camera ready for Saturday. (2) Although I have never held a golf club, I plan to win. (3) If I lose, I will buy the ice cream.</i><br>Which sentence puts two ideas together that are a <b>surprise</b>?", ["sentence 1", "sentence 3", "sentence 2", "none of them"], 2,
    "Sentence 2: never held a club, yet he plans to win. <i>Although</i> marks the surprise.", ["Sentence 1 has one idea: the camera is ready.", "Sentence 3 tells what happens if he loses. That is not a surprise; it is a promise.", None, "Look for the sentence that starts with <i>Although</i>."]),
  spell_q("copied", "Bailey ____ each price from her planning sheet."),
  M("To practice something out loud before you do it for other people is to ____.", ["proofread", "rehearse", "detect", "compare"], 1, "To <i>rehearse</i> is to practice out loud first.", ["To proofread is to read your work to find mistakes.", None, "To detect is to notice or find something.", "To compare is to look at two things side by side."])],
]
assert 26 * 17 == 442 and 24 * 19 == 456 and 22 * 18 == 396 and 31 * 42 == 1302 and 21 * 38 == 798 and 48 * 19 == 912
assert divmod(703, 31) == (22, 21) and divmod(782, 22) == (35, 12) and divmod(678, 43) == (15, 33) and divmod(788, 38) == (20, 28)
slides.append({"type": "check", "title": "Show What You Know", "sets": sets})

practice = {"intro": "Three tries on each one, but only your first try counts. Have paper and a pencil. For every cost: estimate, multiply, compare, then check with division.",
 "questions": [
  estq(62, 34), exq(18, 34), divq2("Grandma", 29, 13), whichcheck("Dad", 52, 21, 1082, 2), people(13), means("Nora", 17, 28, 466, 3),
  westq("Rosa's Kitchen bakes <b>38 boxes</b> of cupcakes at <b>$28</b> a box for a wedding. Round each factor. The cost is about ____ dollars.", 38, 28),
  M("You estimate <b>24 × 13</b> as 20 × 10 = 200. How does the exact answer compare with 200?", ["It is less than 200, because both factors were rounded down.", "It is exactly 200.", "You cannot tell without multiplying.", "It is more than 200, because both factors were rounded down."], 3,
    f"Both factors got smaller when you rounded, so the estimate is too low. The exact answer is {24 * 13}, which is more than 200.", ["Rounding down makes the estimate smaller than the real answer, not bigger.", "An estimate is almost never exactly right.", "You can tell which way it leans: look at which way each factor was rounded.", None]),
  spell_q("deciding", "Mom is ____ which photos to print."),
  M("Which word means <i>to read your own work slowly to find and fix mistakes</i>?", ["rehearse", "proofread", "schedule", "caption"], 1, "To <i>proofread</i> is to read your work to find and fix mistakes.", ["To rehearse is to practice out loud.", None, "A schedule tells what happens and in what order.", "A caption is the words under a picture."]),
  M("Which word fits best?<br><i>____ the grand total is under the budget, we can add ice cream.</i>", ["Although", "Until", "If"], 2, "Being under the budget has to be true first. <b>If</b> tells what has to happen first.", ["<i>Although</i> shows a surprise. Adding ice cream when there is money left is no surprise.", "<i>Until</i> tells when something stops.", None]),
 ]}
assert divmod(466, 28) == (16, 18) and 17 * 28 == 476 and 52 * 21 == 1092 and divmod(1082, 21) == (51, 11) and 29 * 13 == 377

packet = {"title": "Make It: The Saturday Outing", "pages": [[
  {"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [{"type": "match", "text": "1. Match each word to its meaning.",
    "left": ["layout", "schedule", "grand total", "polished", "caption", "proofread", "rehearse"],
    "right": ["a few words under a picture", "to practice out loud first", "how the parts of a page are arranged", "the final amount, with every cost added", "to read your work to find mistakes", "a plan that tells what happens and when", "finished with care"]}]},
  {"title": "Part 2: Spelling", "directions": "Add the suffix. Write the whole word.", "items": [
    {"type": "fill", "text": "2. decide + ing = ___________ &nbsp;&nbsp; copy + ed = ___________ &nbsp;&nbsp; shop + ing = ___________", "lines": 0},
    {"type": "fill", "text": "3. budget + ing = ___________ &nbsp;&nbsp; hurry + ed = ___________ &nbsp;&nbsp; price + ing = ___________", "lines": 0},
    {"type": "fill", "text": "4. estimate + ed = ______________ &nbsp;&nbsp; plan + ing = ______________", "lines": 0}]},
  {"title": "Part 3: Estimate first", "directions": "Round, then multiply the round numbers.", "items": [
    {"type": "fill", "text": "5. 6 × 18 is about 6 × ______ = ________. &nbsp;&nbsp; 6 × 13 is about 6 × ______ = ________.", "lines": 0},
    {"type": "fill", "text": "6. 29 × 42 is about ______ × ______ = ________. &nbsp; Is 1,218 reasonable? ______", "lines": 0}]}],
 [{"title": "Part 4: Read and prove", "directions": "<b>Text from Dad:</b> (1) I stopped by the mini-golf course today. (2) If all 14 dinner guests played, it would cost $13 for each of them. (3) Although that is too many, it is fun to imagine.", "items": [
    {"type": "problem", "text": "7. What would mini-golf cost for 14 players? Write your estimate, your exact answer and your check.", "lines": 1},
    {"type": "problem", "text": "8. Copy the sentence that proves the price for each player.", "lines": 2}]},
  {"title": "Part 5: Estimate, multiply, check", "directions": "Estimate first. Multiply the standard way. Then check with long division.", "items": [
    {"type": "draw", "text": "9. 21 × 43", "height": 1.4},
    {"type": "draw", "text": "10. 16 × 38", "height": 1.4},
    {"type": "write", "text": "11. Write a sentence that starts with <b>If</b> about your Page 2. Remember the comma.", "lines": 2}]}]]}
assert 29 * 42 == 1218 and 14 * 13 == 182 and 21 * 43 == 903 and 16 * 38 == 608 and 903 // 43 == 21 and 608 // 38 == 16

teacher = {
 "objective": "Bailey uses the week's skill for real: she makes Page 2 of her plan, The Saturday Outing. For the science museum and mini-golf (6 people, $18 a ticket, $13 a player) she estimates first, finds the exact costs and the grand total ($186), and checks each cost with division and the total a second way (6 × $31). In a what-if box she runs the whole routine on a two-digit × two-digit product (14 × 31 = 434: estimate, standard algorithm, compare, division check). She writes two complete complex sentences (<b>although</b>, <b>if</b>), proofreads, and reads her page out loud. In a real-world text (a text from Grandma) she picks the sentence that proves her answer. Workshop: the week's spelling check (8 typed words, mixed suffix rules).",
 "materials": [
  "The <b>Class lesson</b> on a laptop or tablet (teacher code 9110); she taps and types her own answers",
  "Plain paper: one sheet for Page 2 and one for a draft sheet (bring a few extra). Nothing is printed for this lesson",
  "A pencil and colored pencils",
  "Her project folder with My Planning Facts and Page 1 (she keeps it and brings it to every in-person lesson; bring a spare folder in case). Page 2 goes into it today and it goes home with her",
  "Her 8 spelling cards from Lesson 34 (face down during the spelling check)",
  "Her chapter book",
  "The Lesson 36 Packet is NOT on today's list: the Lesson 36 Practice and Packet go on the Lesson 37 list (Thursday); the family prints packets at home"],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Plain paper, pencil, colored pencils and her project folder on the table; spelling cards face down. She reads the Saturday line from My Planning Facts."},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. The most important event since Monday; a plan a character made; her own <i>If</i> sentence (write it down for slide 5)."},
  {"time": "0:07–0:09", "block": "Warm-up", "do": "Class slide 3. Check her Lesson 35 score first. An estimate for 42 × 18 and the division check 756 ÷ 18. She types her own answers."},
  {"time": "0:09–0:16", "block": "Word and Sentence Workshop: spelling check", "do": "Class slides 4–5. The 8 spelling words, typed by her; write down her first-try score out of 8. Then although and if, ready for her page."},
  {"time": "0:16–0:19", "block": "Word Power", "do": "Class slide 6. She reads each card and makes her own sentence; layout, schedule and grand total are working words for the page."},
  {"time": "0:19–0:25", "block": "Review of the week", "do": "Class slides 7–8. Estimate, multiply, compare, check on 29 × 14; then 34 × 19 on her draft sheet with both checks."},
  {"time": "0:25–0:30", "block": "A text from Grandma (reading proof)", "do": "Class slides 9–10. Main idea first; the sentences that prove six tickets and six games, the space show first, and that Grandma cares about the cost."},
  {"time": "0:30–0:33", "block": "Make it: set up the page", "do": "Class slide 11. Title, name, the schedule line from My Planning Facts, four labeled boxes, room at the bottom. Pencil only."},
  {"time": "0:33–0:44", "block": "Make it: estimates, exact costs, check", "do": "Class slides 12–14. Box 1: about $120, about $60, about $180. Box 2: $108, $78, grand total $186, reasonable. Box 3: 108 ÷ 6 = 18, 78 ÷ 6 = 13, and 6 × $31 = $186."},
  {"time": "0:44–0:49", "block": "Make it: What if?", "do": "Class slide 15. All 14 guests at $31 each: estimate 300, 14 × 31 = 434, more than the estimate, check 434 ÷ 14 = 31. Box 4."},
  {"time": "0:49–0:55", "block": "Make it: sentences, drawing, proofread", "do": "Class slide 16. One <i>Although</i> sentence and one <i>If</i> sentence, a small drawing with a caption, a finger-on-each-number proofread, then color."},
  {"time": "0:55–0:59", "block": "Rehearse and rubric", "do": "Class slide 17. She stands and reads Page 2 out loud, explains one calculation and how she checked it. Score the one-minute rubric (see notes). Page 2 goes in the folder."},
  {"time": "0:59–1:00", "block": "Wrap-up", "do": "Class slide 18. Course page: tonight the After-class lesson and 10 minutes of reading; Monday's list is still open. Lesson 37 is Thursday, in person; the folder comes back."}],
 "watch": [
  "Writing the exact costs before the estimates. Box 1 is filled in first; have her cover Box 2 with her hand until Box 1 is done.",
  "Rounding the 6 (6 × 18 as 10 × 20). A one-digit factor stays as it is.",
  "Thinking $186 is wrong because it is not $180. Ask: “Is an estimate supposed to match? How close is close?”",
  "Dividing the wrong way round in the check (6 ÷ 108). Ask: “Which number did the multiplying make? Start there.”",
  "In the what-if box, leaving out the zero placeholder (14 + 42 = 56). Her estimate of 300 should stop her; if it does not, point to the sticky-note habit.",
  "Copying a price wrong from My Planning Facts. The proofread is a finger on each number, one at a time.",
  "A sentence fragment: an <i>Although</i> or <i>If</i> part with a period after it. Ask: “Can that part stand alone?”",
  "Decorating before the math is checked. Color is the last step.",
  "Spelling check: do not help during the eight words. Afterward, for a miss, she says the base word, looks at how it ends and names the rule.",
  "Reading too quietly or too fast. Have her stand, hold the page at chest height and start again from the title.",
  "“I can't do it” at the blank page. Give her only the title to write, praise it, then the schedule line."],
 "packet_key": [
  {"item": "1", "answer": "layout → how the parts of a page are arranged; schedule → a plan that tells what happens and when; grand total → the final amount, with every cost added; polished → finished with care; caption → a few words under a picture; proofread → to read your work to find mistakes; rehearse → to practice out loud first"},
  {"item": "2", "answer": "deciding; copied; shopping"},
  {"item": "3", "answer": "budgeting; hurried; pricing"},
  {"item": "4", "answer": "estimated; planning"},
  {"item": "5", "answer": "6 × 20 = 120; 6 × 10 = 60"},
  {"item": "6", "answer": f"{ES(29, 42)}. Yes, 1,218 is reasonable: it is close to 1,200 (29 × 42 = {c(29 * 42)})."},
  {"item": "7", "answer": f"Estimate: {ES(14, 13)}. Exact: 14 × 13 = {14 * 13}, so $182 (more than the estimate because both factors were rounded down). Check: 182 ÷ 13 = 14 (or 182 ÷ 14 = 13)."},
  {"item": "8", "answer": "If all 14 dinner guests played, it would cost $13 for each of them."},
  {"item": "9", "answer": f"Estimate {ES(21, 43)}. Exact {21 * 43} (21 × 3 = 63, 21 × 40 = 840). Check: 903 ÷ 43 = 21 (or 903 ÷ 21 = 43)."},
  {"item": "10", "answer": f"Estimate {ES(16, 38)}. Exact {16 * 38} (16 × 8 = 128, 16 × 30 = 480); less than the estimate because both factors were rounded up. Check: 608 ÷ 38 = 16 (or 608 ÷ 16 = 38)."},
  {"item": "11", "answer": "Answers vary. Example: If all 6 of us go to both places, the outing costs $186. Check: starts with If, comma after the first part, and the second part is a complete sentence."}],
 "notes": "One-minute rubric for Page 2: The Saturday Outing (score each line 0, 1 or 2 and write the score on a sticky note inside the folder).<br>1. <b>The math is right:</b> estimates about $120, $60 and $180; exact costs $108 and $78; grand total $186; checks 108 ÷ 6 = 18, 78 ÷ 6 = 13 and 6 × $31 = $186; what-if 14 × 31 = 434 with estimate 300 and check 434 ÷ 14 = 31.<br>2. <b>The sentences are complete:</b> one <i>Although</i> sentence and one <i>If</i> sentence, each with a comma after the first part and a whole thought after it; spelling words spelled right.<br>3. <b>She can explain it:</b> reading the page out loud, she tells what she estimated, what the exact cost is and how she checked it, and she can answer “How do you know $186 is right?”<br>Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Thursday. If she scores under 90, open Lesson 37 (Thursday, in person) with 8 minutes on whichever part slipped most (the estimate, the product, or the division check), using Box 4 of her own Page 2; then she retakes Show What You Know (a brand-new question set). The spelling check for the week is inside today's class lesson (Class slide 4, typed by her, no parent involved): record her first-try score out of 8 in the Weekly Score Log, and carry any missed word into the next spelling list. Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. This list has no linked lesson: tonight she also has page 2 of the Lesson 34 Packet from Monday's list, and Wednesday has the Lesson 35 Practice and the Lesson 35 Packet from Monday's list. The Lesson 36 Practice and Packet are not on this list: they go on the Lesson 37 task list (Thursday), so the Lesson 37 list needs to carry both. Nothing is printed for a Make it lesson: bring plain paper, a pencil, colored pencils and a spare folder. Page 2 goes into her project folder, the folder goes home with her, and it comes back to every in-person lesson; Page 3: The Whole Budget (Lesson 39) uses today's grand total, $186. Every number on the page comes from the fixed project facts (6 people, museum $18 a ticket, mini-golf $13 a player; 14 dinner guests for the what-if); the what-if is not part of the budget. If her Page 1 is not in the folder, nothing today depends on it. Her chapter book appears only in the Book Talk. " + PROMO}

L = {"student": "bailey", "n": 36, "title": "Make It: The Saturday Outing",
 "goal": "I can estimate a cost, find the exact cost and check it, and I can make a clear plan page that shows all three.",
 "card": {"desc": "Make-it day for Project week 2 of <b>Planning Grandma and Grandpa's Visit</b>, in person. Bailey makes <b>Page 2: The Saturday Outing</b> on plain paper: estimates first (about $180), then the exact costs of the science museum and mini-golf for 6 people (<b>$186</b>), then a check with division and a second way. A <b>What if?</b> box runs the whole week's routine on 14 × 31. She writes an <b>although</b> sentence and an <b>if</b> sentence, proofreads, and reads her page out loud; Jonathan scores it with a one-minute rubric. The week's <b>spelling check</b> (8 typed words) is inside the lesson, and she proves answers with sentences from a text from Grandma. Seven new words, including <b>grand total</b> and <b>proofread</b>."},
 "win": "You estimated it, worked it out and checked it. Page 2 is ready for Mom and Dad!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Tuesday night: do the <a href=\"lesson-36.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
  "Tuesday night: read your chapter book for 10 minutes. Then read your Page 2 out loud one more time.",
  "Lesson 37 is <b>Thursday, in person</b>. Bring your project folder with Page 1 and Page 2 inside."],
 "also": []}
save(L)
