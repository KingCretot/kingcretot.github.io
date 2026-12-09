import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/bailey_L34_36")
from lib import *

AD = ("<b>Science Museum: Saturday Family Day</b> (an ad from the mailbox)<br>(1) <b>Planning</b> a family day? Come explore three floors of hands-on science! "
      "(2) Tickets are $18 for each visitor. (3) Children and adults pay the same price. (4) The space show is part of your ticket, so you do not pay extra for it. "
      "(5) Although the museum is big, most families see it all in about three hours. (6) If you come on Saturday, you can build and launch a paper rocket.")
REV = ("<b>A review of the science museum</b> (Mom found it online)<br>(1) I took 32 fifth graders to the museum last week. (2) Each ticket was $18, so I <b>estimated</b> the cost before we went. "
       "(3) Although my estimate was $600, the real total was a little less. (4) The kids liked the rocket room best. (5) If you go, save an hour for the space show.")

VOC = [
 {"word": "round", "pos": "verb", "emoji": "🎯", "meaning": "To change a number to a close number that is easier to work with, like the nearest ten.", "example": "<b>Round</b> 18 to the nearest ten and you get 20."},
 {"word": "exact", "pos": "adjective", "emoji": "✅", "meaning": "Completely right, with nothing rounded and nothing left out.", "example": "About 400 is my estimate. The <b>exact</b> answer is 384."},
 {"word": "compare", "pos": "verb", "emoji": "⚖️", "meaning": "To look at two things side by side to see how they are alike or different.", "example": "<b>Compare</b> your answer with your estimate. Are they close?"},
 {"word": "sum", "pos": "noun", "emoji": "➕", "meaning": "The answer when you add numbers together.", "example": "The <b>sum</b> of 108 and 78 is 186."},
 {"word": "outing", "pos": "noun", "emoji": "🚗", "meaning": "A short trip for fun, usually for part of a day.", "example": "Saturday's <b>outing</b> is the science museum and then mini-golf."},
 {"word": "admission", "pos": "noun", "emoji": "🎟️", "meaning": "The price you pay to get into a place.", "example": "<b>Admission</b> to the science museum is $18 for each visitor."},
 {"word": "afford", "pos": "verb", "emoji": "👛", "meaning": "To have enough money to pay for something.", "example": "With a $900 budget, we can <b>afford</b> tickets for everyone."},
]
assert rnd(24) == 20 and rnd(16) == 20 and 24 * 16 == 384 and 14 * 23 == 322

def rsn(a, b, wrong, good, pos, who):
    """mc: who says a × b = wrong. Which estimate is correct (and shows the answer is not reasonable)?"""
    ra, rb, e = rnd(a), rnd(b), est(a, b)
    ch = [f"{ra} × {rb} = {c(e)}, so the answer should be near {c(e)}.", f"{ra} × {rb} = {c(e * 10)}, so the answer should be near {c(e * 10)}.",
          f"{ra} × {rb} = {c(e // 10)}, so the answer should be near {c(e // 10)}.", f"{a} + {b} = {a + b}, so the answer should be near {a + b}."]
    no = [None, f"Count the places again. {ra // 10} × {rb // 10} = {ra // 10 * (rb // 10)}, and the digits shift two places, not three.",
          f"Count the places again. {ra // 10} × {rb // 10} = {ra // 10 * (rb // 10)}, and the digits shift two places, not one.",
          "That adds the factors. To estimate a product, multiply the round numbers."]
    order = [0, 1, 2, 3]; order.insert(pos, order.pop(0))
    return M(f"{who} says <b>{a} × {b} = {c(wrong)}</b>. Is that reasonable? Pick the estimate that is worked out correctly.", [ch[i] for i in order], pos,
             f"Round each factor: {ES(a, b)}. {c(wrong)} is nowhere near {c(e)}, so it is not reasonable. The exact answer is {c(a * b)}.", [no[i] for i in order])
def expr(a, b, pos):
    """mc: which expression is the estimate"""
    ra, rb = rnd(a), rnd(b)
    da = ra - 10 if ra > a else ra + 10; db = rb - 10 if rb > b else rb + 10
    good = f"{ra} × {rb}"
    ch = [good, f"{da} × {rb}", f"{ra} × {db}", f"{a // 10 * 10} × {b // 10 * 10}" if (a // 10 * 10, b // 10 * 10) not in ((ra, rb), (da, rb), (ra, db)) else f"{da} × {db}"]
    no = [None, f"Look at {a} again. Which ten is it closer to?", f"Look at {b} again. Which ten is it closer to?", "Check both factors again. Which ten is each one closest to? Do not just drop the ones digit."]
    order = [0, 1, 2, 3]; order.insert(pos, order.pop(0))
    return M(f"Round each factor to the nearest ten. Which is the best estimate for <b>{a} × {b}</b>?", [ch[i] for i in order], pos,
             f"{a} rounds to {ra} and {b} rounds to {rb}. The estimate is {ES(a, b)}.", [no[i] for i in order])
def estq(a, b):
    return F(f"Round each factor to the nearest ten. Then estimate: <b>{a} × {b}</b> is about ____", N(est(a, b)),
             f"{a} rounds to {rnd(a)} and {b} rounds to {rnd(b)}. {ES(a, b)}.", "Round each factor to the nearest ten first. Then multiply the two round numbers.", f"Multiply {rnd(a)} × {rnd(b)}.")
def exq(a, b, lead="Now multiply to get the exact answer"):
    return F(f"{lead}: <b>{a} × {b}</b> = ____", N(a * b),
             f"{a} × {b % 10} = {c(a * (b % 10))} and {a} × {b // 10 * 10} = {c(a * (b // 10 * 10))}. {c(a * (b % 10))} + {c(a * (b // 10 * 10))} = <b>{c(a * b)}</b>. That is close to the estimate, {c(est(a, b))}.",
             f"Use the standard algorithm on paper. Your estimate was {c(est(a, b))}, so your answer should be near that.", "Second row: write the zero placeholder first.")

teach = [
 {"type": "hello", "title": "Estimate First: Is It Reasonable?",
  "text": "Last week you multiplied two-digit numbers the standard way and made <b>Page 1</b> of your plan for Grandma and Grandpa's visit. This week you learn to <b>estimate first</b>, so you know right away if an answer is <b>reasonable</b>. On Tuesday you will use it to make <b>Page 2: The Saturday Outing</b>.",
  "visual": {"kind": "emoji", "text": "🎯✖️🚀"},
  "notes": {"do": "Set out on the table: 8 index cards and two colored markers for spelling, a small pad of sticky notes, a whiteboard and marker, paper and a pencil, her book, and her project folder with My Planning Facts and Page 1: The Welcome Dinner inside (bring a spare folder in case). Open the Class lesson; today is in person, so she taps and types her own answers.",
            "say": "“Last week you learned how to get the exact answer. This week you learn how to know if the exact answer makes sense, before you even pick up your pencil.”",
            "ask": "“How did Tuesday night's Show What You Know go?” Then: “The welcome dinner is 14 plates at $23 a plate. Without working it out: is that closer to $30, $300 or $3,000? How do you know?” (Check her Lesson 33 score before class.)",
            "listen": "“About $300.” Any reason that uses round numbers (10 plates would be $230) is what today is about. If she starts the algorithm, stop her: “No pencil yet. Just the size.”"}},
 {"type": "talk", "kick": "Book Talk", "title": "Make an estimate about your book",
  "text": "Think about your chapter book.",
  "prompts": ["Tell what happened in the part you read since Tuesday.",
              "Estimate: <b>about</b> how many pages do you read in one day? About how many days until you finish the book? How did you get your estimate?",
              "Finish this sentence about a character in your book: <i>If I were …, I would …</i>"],
  "starters": ["Since Tuesday, …", "I read about … pages a day, so I will finish in about … days.", "If I were …, I would … because …"],
  "notes": {"do": "6 minutes. She holds the book. In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i>; ask what she is reading now. Write her <i>If</i> sentence on paper exactly as she says it and keep it for Class slide 7.",
            "ask": "“Is your estimate exact? Does it have to be? What makes an estimate useful?”",
            "listen": "A real event from her reading, an estimate with round numbers and a reason (pages left, pages a day), and a complete thought after the comma in her <i>If</i> sentence."}},
 {"type": "recall", "kick": "Warm-up", "title": "Skills you will need today", "text": "Type the answer.",
  "items": [
   F("Use the standard algorithm on paper: <b>34 × 21</b> = ____", N(34 * 21), f"34 × 1 = 34 and 34 × 20 = 680. 34 + 680 = <b>{34 * 21}</b>.", "First row: 34 × 1. Second row: write the zero placeholder, then 34 × 2.", "The second row is 680."),
   F("Shift the digits: <b>30 × 20</b> = ____", N(600), "3 × 2 = 6. Then each digit shifts two places left, because 10 × 10 = 100. <b>600</b>.", "Think 3 × 2 first. Then count the zeros in 30 and 20."),
   F("Which ten is <b>47</b> closer to: 40 or 50? ____", ["50", "fifty"], "47 is 3 away from 50 and 7 away from 40. It is closer to <b>50</b>.", "How far is 47 from 40? How far is it from 50?"),
  ],
  "notes": {"do": "She types each answer herself. The first one is last week's skill: watch for the zero placeholder in the second row.",
            "say": "Praise each one: “Yes! Hold on to 30 × 20. You will use it all day.”",
            "listen": "714, 600 and 50. If she writes 68 instead of 680 in the second row, ask: “You are multiplying by 2 tens. What holds the ones place?”"}},
 {"type": "learn", "kick": "Word and Sentence Workshop", "title": "This week's spelling words",
  "text": "Last week you changed <b>y to i</b>. Two weeks ago you <b>dropped the silent e</b>. This week you mix those two rules with a new one, <b>doubling</b>. Before you add -ing or -ed, look at how the base word <b>ends</b>.",
  "steps": [
   {"text": "<b>Double it.</b> One short vowel, then one consonant at the end: double that consonant. plan + ing = <b>planning</b> &nbsp;·&nbsp; shop + ing = <b>shopping</b>"},
   {"text": "<b>Drop the e.</b> The base word ends in a silent e: price + ing = <b>pricing</b> &nbsp;·&nbsp; estimate + ed = <b>estimated</b> &nbsp;·&nbsp; decide + ing = <b>deciding</b>"},
   {"text": "<b>Change y to i.</b> The base word ends in a consonant and y: copy + ed = <b>copied</b> &nbsp;·&nbsp; hurry + ed = <b>hurried</b>"},
   {"text": "<b>No change.</b> budget + ing = <b>budgeting</b>. Say it: <i>BUD-get</i>. The loud part is the first part, so the t is not doubled."},
  ],
  "tip": "Look at the end of the base word first. Then pick the rule.",
  "notes": {"do": "8 words for the week. She writes each word on its own index card: the base word in one color and the suffix in the other, with the change marked (a doubled letter circled, the silent e crossed out, the y crossed out with an i above it). On the back she writes the rule in two words. These 8 cards go home with her today; she needs them on Monday (Zoom).",
            "say": "“You know two of these rules already. Doubling is the new one. And one word is a trick: it looks like it should double, and it does not.”",
            "ask": "“Why does <i>plan</i> double the n, and <i>price</i> does not double anything?” “Clap <i>budget</i>. Which part is louder?”",
            "listen": "<i>Plan</i> ends in one short vowel and one consonant; <i>price</i> ends in a silent e. BUD-get: the first part is louder. Watch for <i>planing</i>, <i>budgetting</i>, <i>priceing</i> and <i>copyed</i>."}},
 {"type": "sort", "kick": "Word and Sentence Workshop", "title": "Which rule?",
  "text": "Tap a base word. Then tap the rule you use before you add the suffix.",
  "buckets": ["Double it", "Drop the e", "Change y to i", "No change"],
  "items": [
   {"text": "plan + ing", "b": 0, "why": "One short vowel, one consonant at the end: planning.", "hint": "How does <i>plan</i> end?"},
   {"text": "price + ing", "b": 1, "why": "<i>Price</i> ends in a silent e: pricing.", "hint": "What is the last letter of <i>price</i>?"},
   {"text": "copy + ed", "b": 2, "why": "<i>Copy</i> ends in a consonant and y: copied.", "hint": "What is the last letter of <i>copy</i>?"},
   {"text": "budget + ing", "b": 3, "why": "BUD-get: the loud part is first, so nothing changes: budgeting.", "hint": "Clap the word. Which part is louder?"},
   {"text": "shop + ing", "b": 0, "why": "One short vowel, one consonant at the end: shopping.", "hint": "How does <i>shop</i> end?"},
   {"text": "estimate + ed", "b": 1, "why": "<i>Estimate</i> ends in a silent e: estimated.", "hint": "What is the last letter of <i>estimate</i>?"},
   {"text": "hurry + ed", "b": 2, "why": "<i>Hurry</i> ends in a consonant and y: hurried.", "hint": "What is the last letter of <i>hurry</i>?"},
   {"text": "decide + ing", "b": 1, "why": "<i>Decide</i> ends in a silent e: deciding.", "hint": "What is the last letter of <i>decide</i>?"},
  ],
  "done": "Look at the end of the base word. It tells you the rule.",
  "notes": {"do": "She sorts on the screen, then sorts her 8 index cards into four piles on the table the same way.",
            "ask": "After the sort: “Which pile has only one card? Why is that word different?”",
            "listen": "<i>Budgeting</i> is alone in No change. She should say the reason out loud for each card, not just drop it in a box."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Build it and spell it",
  "text": "Turn your cards face down. Read the clue. Type the spelling word.",
  "items": [
   SW("planning", "Bailey is ____ a whole weekend for Grandma and Grandpa.", parts=True),
   SW("pricing", "Mom is ____ tickets for the science museum.", parts=True),
   SW("copied", "Bailey ____ the prices onto her planning sheet.", parts=True),
   SW("budgeting", "Dad says ____ means deciding where each dollar goes.", parts=True),
  ],
  "notes": {"do": "She types each word herself with the cards face down. After each one she flips the card to check.",
            "say": "Praise the part she got right first: “You doubled the n in planning. Yes!”",
            "listen": "Four of the eight today; the other four on Monday. If she misses one, she says the base word, says the rule, adds the suffix and types it again."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Sentence builder: if",
  "text": "You can build a complex sentence with <b>although</b>. Here is a new starter word: <b>if</b>. The <i>if</i> part tells what has to happen first. It cannot stand alone. When it comes <b>first</b>, put a <b>comma</b> after it.<br><i><b>If</b> it rains on Saturday, we will go to the museum first.</i><br>When it comes last, no comma: <i>We will go to the museum first if it rains on Saturday.</i>",
  "items": [
   M("Which sentence is written correctly?",
     ["If, we leave by nine we will be first in line.", "If we leave by nine. We will be first in line.", "If we leave by nine we will be first in line.", "If we leave by nine, we will be first in line."], 3,
     "The <i>if</i> part comes first, so a comma goes at the end of that part: after <i>nine</i>.",
     ["The comma is in the wrong spot. It goes after the whole <i>if</i> part, not after the word <i>if</i>.", "<i>If we leave by nine</i> cannot stand alone, so it cannot end with a period.", "The comma is missing. When the <i>if</i> part comes first, put a comma after it.", None]),
   F("<i>____ my estimate is close to my answer, my answer is reasonable.</i><br>Type the word that starts this sentence. It tells what has to be true first.", ["if", "when"],
     "<b>If</b> tells what has to be true first: the estimate is close. Then the second part follows.", "One part has to be true before the other part can be. Which starter word does that?", "It has two letters."),
  ],
  "notes": {"do": "After the two items she takes the <i>If</i> sentence from the Book Talk, checks the comma, and writes one more on paper about the visit: “If ____, ____.”",
            "ask": "“Can <i>If we leave by nine</i> stand alone? Where does that part end?” “Now flip your sentence so the <i>if</i> part is last. Do you still need the comma?”",
            "listen": "Something like: “If Grandpa likes space, he will love the museum.” The comma comes after the whole <i>if</i> part, the second part is a complete sentence, and there is no comma when the <i>if</i> part comes last."}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Tap each card to flip it. Read it out loud. Then use the word in your own sentence.", "words": VOC,
  "notes": {"do": "She taps one card at a time, reads it and makes her own sentence.",
            "say": "“Round, exact and compare are today's three steps: round to estimate, multiply to get the exact answer, compare the two.”",
            "ask": "“Is $18 the exact admission or an estimate?” “What is the sum of 20 and 20?” “Name one thing your family can afford this weekend and one thing that would cost too much.”",
            "listen": "$18 is exact; about $20 is the rounded number. The sum is 40 (a sum is for adding; a product is for multiplying). If she mixes up <i>sum</i> and <i>product</i>, have her say: “Add, sum. Multiply, product.”"}},
 {"type": "learn", "kick": "Learn", "title": "Round each factor",
  "text": "To estimate a product, <b>round each factor to the nearest ten</b>. Draw a number line from 10 to 30 on your paper and mark the tens.",
  "visual": BT("24 → 20 &nbsp;&nbsp;&nbsp; 16 → 20", "look at the ones digit: 0 to 4 rounds down, 5 to 9 rounds up"),
  "steps": [
   {"text": "Put a dot at <b>24</b>. It is 4 away from 20 and 6 away from 30. It is closer to <b>20</b>. Round down."},
   {"text": "Put a dot at <b>16</b>. It is 4 away from 20 and 6 away from 10. It is closer to <b>20</b>. Round up."},
   {"text": "A number right in the middle, like <b>25</b>, rounds <b>up</b>: 25 → 30."},
   {"text": "A <b>one-digit</b> factor is already easy. Leave it alone: in 6 × 18, round only the 18."},
  ],
  "tip": "Ones digit 0, 1, 2, 3 or 4: round down. Ones digit 5, 6, 7, 8 or 9: round up.",
  "notes": {"do": "Hands-on. She draws the number line herself, marks 10, 20 and 30, and puts a dot at 24, 16 and 25. For each dot she hops with her pencil to both tens and counts the hops.",
            "say": "“Rounding is not guessing. You pick the ten that is closest.”",
            "ask": "“Which ten is 14 closest to? How far is it from 10? From 20?” “What about 18?”",
            "listen": "14 → 10 (4 away), 18 → 20 (2 away). She knows the nearest ten from Grade 4, so keep this to three minutes; it is a tool for the next slide, not the lesson."}},
 {"type": "tap", "kick": "Check", "title": "Round it", "text": "Use your number line if you want.",
  "items": [
   F("Round <b>28</b> to the nearest ten: ____", ["30", "thirty"], "28 is 2 away from 30 and 8 away from 20. It rounds to <b>30</b>.", "Look at the ones digit. Is it 5 or more?"),
   F("Round <b>45</b> to the nearest ten: ____", ["50", "fifty"], "45 is right in the middle. A 5 in the ones place rounds <b>up</b>: 50.", "45 is halfway between 40 and 50. Which way does a 5 go?"),
   expr(32, 18, 1),
  ],
  "notes": {"do": "She types the first two and taps the third.",
            "ask": "On 32 × 18: “Which factor went down? Which went up?”",
            "listen": "30, 50, and 30 × 20. If she picks 30 × 10, she dropped the ones digit of 18 instead of rounding it."}},
 {"type": "learn", "kick": "Watch it", "title": "Estimate, multiply, compare",
  "text": "Grandma and Grandpa's photo album has <b>24 pages</b> with <b>16 photos</b> on each page. You have multiplied 24 × 16 before. This time, do it in three steps, and <b>estimate first</b>.",
  "visual": LD(vm(24, 16)),
  "steps": [
   {"text": "<b>1. Estimate.</b> Round each factor: 24 → 20 and 16 → 20. Then 20 × 20: think 2 × 2 = 4 and shift two places. <b>20 × 20 = 400.</b> Write <i>about 400</i> on a sticky note."},
   {"text": "<b>2. Multiply.</b> Use the standard algorithm. 24 × 6 = 144. Zero placeholder, then 24 × 1 ten = 240. 144 + 240 = <b>384</b>."},
   {"text": "<b>3. Compare.</b> Put the sticky note next to your answer. Is 384 close to 400? Yes. The answer is <b>reasonable</b>."},
   {"text": "What if you got 168, or 3,840? Your sticky note says <i>about 400</i>. You would know right away to look for a mistake.", "visual": BT("about 400 &nbsp; ↔ &nbsp; 384 ✅", "estimate and exact answer are close")},
  ],
  "tip": "Estimate first. The sticky note goes on the paper before the pencil does.",
  "notes": {"do": "Hands-on. She writes the estimate on a sticky note and sticks it at the top of her paper BEFORE she multiplies. Then she works 24 × 16 on paper herself, one row at a time, and you praise each row. Write <b>Estimate · Multiply · Compare</b> on the whiteboard and leave it up.",
            "say": "“The estimate is a promise you make to yourself: my answer will be somewhere near 400. If it is not, something went wrong.”",
            "ask": "“What would you think if your answer came out as 3,840? Which is more likely to be wrong, the sticky note or the long work?”",
            "listen": "“The long work, because the estimate is easy.” She should say all three step names. If she multiplies first and estimates after, have her turn the paper over and start with the sticky note."}},
 {"type": "tap", "kick": "Guided practice", "title": "Sticky note first",
  "text": "Mom asks, “What if more people come?” For each one, write your estimate on a sticky note. Then multiply on paper. Then compare.",
  "items": [
   F("What if <b>28 guests</b> come to the welcome dinner at <b>$23</b> a plate? Round each factor. The cost is about ____ dollars.", D(est(28, 23)), f"28 rounds to 30 and 23 rounds to 20. {ES(28, 23)}.", "Round 28 and round 23 to the nearest ten. Then multiply.", "30 × 20"),
   F("Now the exact cost: <b>28 × 23</b> = ____", N(28 * 23), f"28 × 3 = 84 and 28 × 20 = 560. 84 + 560 = <b>{28 * 23}</b>. That is close to 600, so it is reasonable.", "First row: 28 × 3. Second row: zero placeholder, then 28 × 2.", "The second row is 560."),
   F("A class of <b>32 students</b> goes to the science museum at <b>$18</b> a ticket. Round each factor. The cost is about ____ dollars.", D(est(32, 18)), f"32 rounds to 30 and 18 rounds to 20. {ES(32, 18)}.", "Round 32 and round 18 to the nearest ten. Then multiply.", "30 × 20"),
   F("Now the exact cost: <b>32 × 18</b> = ____", N(32 * 18), f"32 × 8 = 256 and 32 × 10 = 320. 256 + 320 = <b>{32 * 18}</b>. That is close to 600, so it is reasonable.", "First row: 32 × 8. Second row: zero placeholder, then 32 × 1.", "The second row is 320."),
  ],
  "notes": {"do": "A new sticky note for each problem, written before she multiplies. She works on paper and types the answers. After each exact answer she holds the sticky note next to it and says “close” or “not close.”",
            "say": "Praise each sticky note out loud: “About 600. Now you know where you are going.”",
            "ask": "“Both estimates were 600. Were the exact answers the same? Why not?”",
            "listen": "644 and 576. Two different problems can share an estimate; an estimate tells the neighborhood, not the address. Watch the carried numbers in 28 × 3 and 32 × 8."}},
 {"type": "learn", "kick": "Learn", "title": "Is my estimate too low or too high?",
  "text": "An estimate is not exact. But you can tell which way it leans. Open your folder to <b>Page 1</b>: the welcome dinner is <b>14 plates at $23</b>.",
  "visual": BT("14 × 23 → 10 × 20 = 200", "both factors rounded down"),
  "steps": [
   {"text": "Round each factor: 14 → 10 and 23 → 20. The estimate is <b>10 × 20 = 200</b>."},
   {"text": "<b>Both</b> factors were rounded <b>down</b>. So the estimate is <b>too low</b>, and the exact answer must be <b>more</b> than 200. It is: 14 × 23 = <b>322</b>."},
   {"text": "Now 45 boxes of cupcakes at $28 a box: 45 → 50 and 28 → 30. <b>50 × 30 = 1,500</b>. <b>Both</b> were rounded <b>up</b>, so the estimate is <b>too high</b>. The exact answer is less: 45 × 28 = <b>1,260</b>."},
   {"text": "One factor up and one down, like 24 × 16? Then the estimate lands very close: 400 and 384."},
   {"text": "Either way, the estimate tells you the <b>size</b>: hundreds, not tens and not thousands. An answer of 32 or 3,220 for the dinner is not reasonable."},
  ],
  "tip": "Both down: the exact answer is more. Both up: the exact answer is less.",
  "notes": {"do": "She finds 14 × 23 on her Page 1 in the folder (if the folder is not here, write 14 × 23 = 322 on the whiteboard). She draws a small arrow next to each factor on the whiteboard: ↓ for rounded down, ↑ for rounded up.",
            "say": "“200 and 322 do not look close. But you already knew the estimate was low, because you rounded both numbers down. That is smart estimating.”",
            "ask": "“For 45 × 28, will the exact answer be more or less than 1,500? Why?” “For 14 × 23, could the answer be 180?”",
            "listen": "Less than 1,500, because both factors got bigger when she rounded. 180 is not possible: the answer must be more than 200. This is the hardest idea today; one clear sentence from her is enough."}},
 {"type": "sort", "kick": "Sort it", "title": "Reasonable or not?",
  "text": "Do not multiply. Round each factor and estimate. Then decide: could this answer be right?",
  "buckets": ["✅ Reasonable", "❌ Not reasonable"],
  "items": [
   {"text": f"32 × 18 = {c(5760)}", "b": 1, "why": f"{ES(32, 18)}. 5,760 is about ten times too big. (It should be {32 * 18}.)", "hint": "What is 30 × 20?"},
   {"text": f"28 × 23 = {28 * 23}", "b": 0, "why": f"{ES(28, 23)}, and {28 * 23} is close to 600.", "hint": "What is 30 × 20?"},
   {"text": "45 × 28 = 126", "b": 1, "why": f"{ES(45, 28)}. 126 is about ten times too small. (It should be {c(45 * 28)}.)", "hint": "What is 50 × 30?"},
   {"text": f"19 × 13 = {19 * 13}", "b": 0, "why": f"{ES(19, 13)}, and {19 * 13} is close to 200.", "hint": "What is 20 × 10?"},
   {"text": f"52 × 31 = {nozero(52, 31)}", "b": 1, "why": f"{ES(52, 31)}. {nozero(52, 31)} is far too small. The zero placeholder was left out. (It should be {c(52 * 31)}.)", "hint": "What is 50 × 30?"},
   {"text": f"36 × 12 = {36 * 12}", "b": 0, "why": f"{ES(36, 12)}, and {36 * 12} is close to 400.", "hint": "What is 40 × 10?"},
  ],
  "done": "An estimate takes ten seconds and catches the big mistakes.",
  "notes": {"do": "Before each tap she says the two rounded factors and the estimate out loud.",
            "say": "Praise the estimate, not just the box: “50 × 30 is 1,500. Yes, so 126 cannot be right.”",
            "ask": "For each ❌ card: “Is it too big or too small? What do you think went wrong?”",
            "listen": "5,760 has an extra zero; 126 lost a zero; 208 is what you get when the zero placeholder is left out of the second row. She decides from the estimate, without working the whole problem."}},
 {"type": "learn", "kick": "Real-world reading", "title": "An ad for the science museum",
  "text": "This ad came in the mail. Read it out loud. Look for the facts you need for Saturday.",
  "visual": P(AD),
  "steps": [{"text": "What is this ad mostly about? Say it in one sentence."}, {"text": "Which sentence gives a <b>price</b>? Which sentences are only there to make you want to come?"}],
  "tip": "When you answer, point to the sentence that proves it.",
  "notes": {"do": "She reads the whole ad out loud once. Then she reads sentence 5 again and finds the comma after the <i>although</i> part, and sentence 6 and finds the comma after the <i>if</i> part.",
            "ask": "“What is the main idea?” “Which sentence matches a fact on your My Planning Facts sheet?”",
            "listen": "Main idea: the science museum wants families to visit on Saturday, and tickets are $18 each. Sentence 2 has the price. The outing is for the whole family: 6 people."}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with the sentence", "text": "Answer. Then prove it with a sentence from the ad.",
  "items": passage_items([
   F("The whole family is going: <b>6 people</b>. Round the ticket price. Tickets will cost about ____ dollars.", D(120), "$18 rounds to $20. The 6 stays. 6 × 20 = <b>120</b>.", "Round $18 to the nearest ten. Leave the 6 alone. Then multiply.", "6 × 20"),
   F("Now the exact cost of 6 tickets: <b>6 × 18</b> = ____", D(108), "6 × 18 = <b>108</b>. That is close to the estimate, 120, and a little less, because 18 was rounded up.", "6 × 10 = 60 and 6 × 8 = 48. Add them."),
   M("Which sentence <b>proves</b> that a ticket for Grandpa costs the same as a ticket for Bailey?",
     ["(2) Tickets are $18 for each visitor.", "(3) Children and adults pay the same price.", "(5) Although the museum is big, most families see it all in about three hours.", "(6) If you come on Saturday, you can build and launch a paper rocket."], 1,
     "Sentence 3 says children and adults pay the same price. Grandpa is an adult and Bailey is a child.",
     ["Sentence 2 gives the price. Sentence 3 is the one that says the price is the same for children and adults.", None, "Sentence 5 is about how long a visit takes.", "Sentence 6 is about the paper rocket."]),
   M("Which sentence <b>proves</b> that the family does not need extra money for the space show?",
     ["(1) Planning a family day? Come explore three floors of hands-on science!", "(2) Tickets are $18 for each visitor.", "(6) If you come on Saturday, you can build and launch a paper rocket.", "(4) The space show is part of your ticket, so you do not pay extra for it."], 3,
     "Sentence 4 says the space show is part of the ticket.",
     ["Sentence 1 invites you to come. It says nothing about the space show.", "Sentence 2 gives the ticket price, but it does not say what the ticket covers.", "Sentence 6 is about the rocket, not the space show.", None]),
   M("A group of <b>8</b> friends goes too. Nora says, “Eight tickets cost $1,440.” Is that reasonable? Pick the estimate that is worked out correctly.",
     ["8 × 20 = 160, so eight tickets cost about $160.", "8 × 20 = 1,600, so eight tickets cost about $1,600.", "8 + 18 = 26, so eight tickets cost about $26.", "8 × 10 = 80, so eight tickets cost about $80."], 0,
     "The estimate is 8 × 20 = 160. $1,440 is about ten times too much, so it is not reasonable. (The exact cost is 8 × 18 = 144.)",
     [None, "8 × 2 = 16, and the digits shift one place, not two: 8 × 20 = 160.", "That adds. Eight tickets means 8 groups of $18: multiply.", "18 is closer to 20 than to 10. Round it up."]),
  ], AD),
  "notes": {"do": "For each answer she puts her finger on the sentence in the ad and reads it out loud. Then she finds the Saturday line on <b>My Planning Facts</b> in her folder, checks it against sentence 2 of the ad, and writes <b>museum for 6: about $120, exactly $108</b> on a sticky note that she sticks on that sheet for Tuesday.",
            "say": "“Your own math is not the proof. The proof is the sentence in the ad.”",
            "ask": "“Why is the exact cost a little less than your estimate?”",
            "listen": "About $120, exactly $108, sentence 3, sentence 4, and the estimate 8 × 20 = 160. The exact cost is less because 18 was rounded up to 20. If My Planning Facts is not in the folder, she rewrites it now on plain paper while you read the facts: Friday evening to Sunday; budget $900; dinner for 14 guests at $23 a plate; Saturday outing for 6 people, museum $18 a ticket, mini-golf $13 a player; album 24 pages with 16 photos on each page; prints $12 for a pack of 50; cupcakes 12 to a box at $28 a box."}},
 {"type": "tap", "kick": "Fix it", "title": "Find the mistake",
  "text": "Maya multiplied <b>26 × 31</b>. Look at her work.",
  "items": [
   M("Maya's answer is 104. What did she do wrong?",
     ["She rounded 26 down.", "She forgot the zero placeholder in the second row, so 26 × 3 tens became 78 instead of 780.", "She multiplied 26 × 1 wrong.", "She added when she should have subtracted."], 1,
     f"The second row is 26 × 3 <b>tens</b> = 780. Without the zero placeholder it turned into 78, and 26 + 78 = 104.",
     ["She did not round at all. That is the trouble: no estimate.", None, "26 × 1 = 26 is right. Look at the second row.", "Adding the two rows is the right last step. Look at the second row."],
     visual=LD(vm(26, 31, wrong_second=78))),
   F("Round each factor. What estimate would have warned Maya? <b>26 × 31</b> is about ____", N(est(26, 31)), f"26 rounds to 30 and 31 rounds to 30. {ES(26, 31)}. 104 is nowhere near 900.", "Round 26 and 31 to the nearest ten. Then multiply.", "30 × 30"),
   F("Fix it. The exact answer: <b>26 × 31</b> = ____", N(26 * 31), f"26 × 1 = 26 and 26 × 30 = 780. 26 + 780 = <b>{26 * 31}</b>. That is close to 900.", "First row: 26. Second row: zero placeholder, then 26 × 3.", "The second row is 780."),
  ],
  "notes": {"do": "She covers Maya's work with a sticky note that says <i>about 900</i>, then fixes the second row on paper. If there is time, she writes her own two-digit times two-digit problem, makes one mistake on purpose, and you find it with an estimate.",
            "say": "“Maya is not bad at multiplying. She skipped the ten-second step that would have saved her.”",
            "ask": "“How did you know 104 was wrong before you found the mistake?”",
            "listen": "“30 × 30 is 900, and 104 is way too small.” Then 806. The estimate finds THAT there is a mistake; she still has to look at the rows to find WHERE."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go", "text": "No help this time. Sticky note first.",
  "items": [
   estq(38, 22),
   exq(38, 22),
   M("Do not multiply. Which answer is reasonable for <b>51 × 19</b>?", ["96", "569", f"{51 * 19}", "9,690"], 2,
     f"{ES(51, 19)}. Only {51 * 19} is close to 1,000.",
     ["96 is about ten times too small.", "569 is only about half of the estimate.", None, "9,690 is about ten times too big."]),
  ],
  "notes": {"do": "She works alone: sticky note, then paper, then she types. Do not help.",
            "listen": "800, 836 and 969. Note any miss for Monday. If the estimate is right and the exact answer is wrong, the trouble is in the algorithm (carried numbers or the placeholder), not in today's skill."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan until Monday",
  "text": "<b>Estimate, multiply, compare.</b> The sticky note goes first. Next is <b>Lesson 35</b>, on Monday, on Zoom.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and the Lesson 33 Practice."},
   {"text": "<b>Friday:</b> the Lesson 34 Practice."},
   {"text": "<b>Saturday:</b> the Lesson 33 Packet, both pages. <b>Sunday:</b> page 1 of the Lesson 34 Packet."},
   {"text": "<b>Friday, Saturday and Sunday:</b> read your chapter book for 15 minutes each day."},
  ],
  "tip": "Take home your 8 spelling cards, your sticky notes and your project folder. You need them on Monday.",
  "notes": {"do": "Open the course page and go through the Lesson 34 task list with her (and with Tia if she is there). Put the 8 spelling cards, the pad of sticky notes and the project folder (with My Planning Facts inside) in her bag: Lesson 35 is on Zoom, and the folder comes back on Tuesday.",
            "say": "“On Tuesday you make Page 2 of your plan: the Saturday outing. Today you already worked out the museum tickets.”",
            "ask": "“What are the three steps? Which one comes before the pencil?”"}},
]
assert len(teach) == 19

REMEMBER = {"type": "learn", "kick": "Remember", "title": "Estimate, multiply, compare", "text": "Here is <b>27 × 32</b>, finished. Read each step.",
  "visual": LD(vm(27, 32)),
  "steps": [
   {"text": f"<b>1. Estimate.</b> 27 → 30 and 32 → 30. {ES(27, 32)}."},
   {"text": f"<b>2. Multiply.</b> 27 × 2 = 54. Zero placeholder, then 27 × 3 tens = 810. 54 + 810 = <b>{27 * 32}</b>."},
   {"text": f"<b>3. Compare.</b> {27 * 32} is close to 900. The answer is <b>reasonable</b>."},
   {"text": "Both factors rounded <b>down</b>? The exact answer is more than the estimate. Both rounded <b>up</b>? It is less."},
  ],
  "tip": "A one-digit factor stays as it is: 6 × 18 is about 6 × 20."}
assert 27 * 2 == 54 and 27 * 30 == 810

def spell_q(word, clue): 
    return SW(word, "Type the spelling word: <i>" + clue + "</i>")
def vq(q, choices, a, why, no): return M(q, choices, a, why, no)

slides = [
 {"type": "hello", "title": "On Your Own: Estimate First", "text": "In class you rounded each factor, wrote your estimate on a sticky note, multiplied, and compared. Now practice on your own. Have paper, a pencil and a few sticky notes ready. It takes about 25 minutes and ends with <b>Show What You Know</b>.", "visual": {"kind": "emoji", "text": "🎯✖️"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone", "text": "Find someone at home. Teach them. Say it out loud before you go on.",
  "prompts": ["Write <b>24 × 16</b> on paper. Before you multiply, show them how you round each factor and estimate.", "Ask them: “The welcome dinner is 14 plates at $23. Is $32 a reasonable answer? Is $3,220?” Tell them how you know.", "Tell them your estimate for how many days it will take you to finish your chapter book."],
  "starters": ["24 rounds to … and 16 rounds to … so the answer is about …", "10 × 20 is … so the answer has to be in the …", "I read about … pages a day, so …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": VOC},
 REMEMBER,
 {"type": "sort", "kick": "Sort it", "title": "About how much?", "text": "Do not multiply the real numbers. Round each factor and estimate. Tap a card, then tap its estimate.",
  "buckets": ["about 600", "about 1,200", "about 2,000"],
  "items": [
   {"text": "31 × 22", "b": 0, "why": f"{ES(31, 22)}.", "hint": "31 → 30 and 22 → 20."},
   {"text": "43 × 28", "b": 1, "why": f"{ES(43, 28)}.", "hint": "43 → 40 and 28 → 30."},
   {"text": "38 × 49", "b": 2, "why": f"{ES(38, 49)}.", "hint": "38 → 40 and 49 → 50."},
   {"text": "18 × 33", "b": 0, "why": f"{ES(18, 33)}.", "hint": "18 → 20 and 33 → 30."},
   {"text": "62 × 21", "b": 1, "why": f"{ES(62, 21)}.", "hint": "62 → 60 and 21 → 20."},
   {"text": "52 × 41", "b": 2, "why": f"{ES(52, 41)}.", "hint": "52 → 50 and 41 → 40."},
  ], "done": "Round each factor, multiply the tens digits, then shift two places."},
 {"type": "tap", "kick": "Your turn", "title": "Sticky note first", "text": "Write your estimate on a sticky note. Then multiply on paper.",
  "items": [
   F("What if the album had <b>42 pages</b> with <b>16 photos</b> on each page? Round each factor. That is about ____ photos.", N(est(16, 42)), f"42 rounds to 40 and 16 rounds to 20. {c(rnd(42))} × {c(rnd(16))} = {c(est(42, 16))}.", "Round 42 and round 16 to the nearest ten. Then multiply.", "40 × 20"),
   F("Now the exact number of photos: <b>42 × 16</b> = ____", N(42 * 16), f"42 × 6 = 252 and 42 × 10 = 420. 252 + 420 = <b>{42 * 16}</b>. That is close to 800.", "First row: 42 × 6. Second row: zero placeholder, then 42 × 1.", "The second row is 420."),
   F("A birthday party brings <b>35 players</b> to mini-golf at <b>$13</b> a player. Round each factor. The cost is about ____ dollars.", D(est(35, 13)), f"35 rounds up to 40 (a 5 rounds up) and 13 rounds to 10. {ES(35, 13)}.", "A 5 in the ones place rounds up. Round 35 and 13, then multiply.", "40 × 10"),
   F("Now the exact cost: <b>35 × 13</b> = ____", N(35 * 13), f"35 × 3 = 105 and 35 × 10 = 350. 105 + 350 = <b>{35 * 13}</b>.", "First row: 35 × 3. Second row: zero placeholder, then 35 × 1.", "The second row is 350."),
  ]},
 {"type": "tap", "kick": "Your turn", "title": "Reasonable or not?",
  "items": [
   M("Do not multiply. Which answer is reasonable for <b>48 × 21</b>?", ["108", f"{c(48 * 21)}", "10,080", "608"], 1, f"{ES(48, 21)}. Only {c(48 * 21)} is close to 1,000.",
     ["108 is about ten times too small.", None, "10,080 is about ten times too big.", "608 is not close to 1,000."]),
   F(f"Zoe says <b>33 × 29 = {nozero(33, 29)}</b>. Round each factor. What should her answer be close to? ____", N(est(33, 29)), f"33 rounds to 30 and 29 rounds to 30. {ES(33, 29)}. {nozero(33, 29)} is far too small.", "Round 33 and 29 to the nearest ten. Then multiply.", "30 × 30"),
   F("Zoe left out the zero placeholder. Fix it: <b>33 × 29</b> = ____", N(33 * 29), f"33 × 9 = 297 and 33 × 20 = 660. 297 + 660 = <b>{33 * 29}</b>. That is close to 900.", "First row: 33 × 9. Second row: zero placeholder, then 33 × 2.", "The second row is 660."),
   M("You estimate <b>44 × 12</b> as 40 × 10 = 400. How does the exact answer compare with 400?", ["It is exactly 400.", "It is less than 400, because both factors were rounded down.", "It is more than 400, because both factors were rounded down.", "You cannot tell without multiplying."], 2,
     f"Both factors got smaller when you rounded, so the estimate is too low. The exact answer is {44 * 12}, which is more than 400.",
     ["An estimate is almost never exactly right.", "Rounding down makes the estimate smaller than the real answer, not bigger.", None, "You can tell which way it leans: look at which way each factor was rounded."]),
  ]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it and build it", "text": "Type each spelling word. The parts are there to help you this time.",
  "items": [
   SW("shopping", "Mom did the grocery ____ on Thursday.", parts=True),
   SW("estimated", "Bailey ____ the cost before she multiplied.", parts=True),
   SW("deciding", "Grandpa is still ____ between the museum and mini-golf.", parts=True),
   SW("hurried", "River ____ to the door when she heard the car.", parts=True),
   M("Which sentence uses <b>if</b> and the comma correctly?",
     ["If the line is long, we will play mini-golf first.", "If the line is long we, will play mini-golf first.", "If, the line is long we will play mini-golf first.", "If the line is long. We will play mini-golf first."], 0,
     "The <i>if</i> part comes first, so the comma goes after that whole part: after <i>long</i>.",
     [None, "The <i>if</i> part ends at <i>long</i>. Put the comma there.", "The comma goes after the whole <i>if</i> part, not after the word <i>if</i>.", "<i>If the line is long</i> cannot stand alone, so it cannot end with a period."]),
  ]},
 {"type": "tap", "kick": "Reading proof", "title": "Read the review", "text": "Read the review. Answer, and find the sentence that proves it.",
  "items": passage_items([
   F("The writer rounded each factor to estimate <b>32 × 18</b>. What two round numbers did the writer multiply? Type them like this: 10 × 10. ____", ["30 × 20", "30 x 20", "30x20", "20 × 30", "20 x 30", "20x30", "30 * 20", "30 times 20"], f"32 rounds to 30 and 18 rounds to 20. {ES(32, 18)}, the estimate in sentence 3.", "Round 32 to the nearest ten. Round 18 to the nearest ten.", "30 × __", ph="like 10 × 10"),
   M("Which sentence <b>proves</b> that the writer estimated <b>before</b> the trip?", ["(1) I took 32 fifth graders to the museum last week.", "(2) Each ticket was $18, so I estimated the cost before we went.", "(4) The kids liked the rocket room best.", "(5) If you go, save an hour for the space show."], 1,
     "Sentence 2 says <i>I estimated the cost before we went</i>.", ["Sentence 1 tells how many students went. It does not say when the writer estimated.", None, "Sentence 4 is about the rocket room.", "Sentence 5 gives advice about the space show."]),
   F("What was the real total for 32 tickets at $18? ____ dollars", D(32 * 18), f"32 × 18 = <b>{32 * 18}</b>.", "Multiply 32 × 18 with the standard algorithm.", "256 + 320"),
   M("Which sentence <b>proves</b> that the real total was close to the estimate?", ["(3) Although my estimate was $600, the real total was a little less.", "(1) I took 32 fifth graders to the museum last week.", "(4) The kids liked the rocket room best.", "(2) Each ticket was $18, so I estimated the cost before we went."], 0,
     f"Sentence 3 says the real total was <i>a little less</i> than $600. It was ${32 * 18}.", [None, "Sentence 1 gives the number of students, not the total.", "Sentence 4 is about the rocket room.", "Sentence 2 says the writer estimated. It does not compare the estimate with the real total."]),
  ], REV)},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("Use long division: <b>636 ÷ 6</b> = ____", ["106"], "6 ÷ 6 = 1; 6 does not fit into 3, so write 0; 36 ÷ 6 = 6. <b>106</b>. Check: 106 × 6 = 636.", "Bring down a digit, write a digit. Does 6 fit into 3?", "The middle digit is 0.", visual=LD(ld(636, 6, blank=True))),
   F("<b>58 × 100</b> = ____", N(5800), "Each digit shifts two places to the left: <b>5,800</b>.", "× 100: each digit shifts two places to the left."),
  ]},
]
assert 636 == 106 * 6

def proof1(pos_ok):
    return M("<i>Mom's shopping note: (1) Paper plates come in packs of 48. (2) I need 22 packs for the school picnic. (3) Although that sounds like a lot, each pack costs only one dollar.</i><br>Bailey says the picnic needs about 1,000 plates. Which two sentences <b>prove</b> her estimate?",
             ["sentences 2 and 3", "sentences 1 and 3", "sentences 1 and 2", "only sentence 3"], 2,
             f"Sentence 1 gives 48 plates in a pack and sentence 2 gives 22 packs. {ES(48, 22)}.",
             ["Sentence 3 is about the price, not the number of plates.", "Sentence 3 is about the price. You need the number of packs.", None, "Sentence 3 gives the price of a pack. It does not tell how many plates."])
sets = [
 [estq(36, 23), exq(36, 23), expr(57, 42, 2),
  F("What if <b>22 guests</b> come to the welcome dinner at <b>$23</b> a plate? Round each factor. The cost is about ____ dollars.", D(est(22, 23)), f"22 rounds to 20 and 23 rounds to 20. {ES(22, 23)}.", "Round 22 and round 23 to the nearest ten. Then multiply.", "20 × 20"),
  F("Now the exact cost for 22 guests: <b>22 × 23</b> = ____", D(22 * 23), f"22 × 3 = 66 and 22 × 20 = 440. 66 + 440 = <b>{22 * 23}</b>. It is more than 400 because both factors were rounded down.", "First row: 22 × 3. Second row: zero placeholder, then 22 × 2."),
  rsn(41, 29, 11890, 1189, 1, "Maya"),
  F("<b>7 friends</b> go to the science museum at <b>$18</b> a ticket. Round the price and leave the 7 alone. The cost is about ____ dollars.", D(7 * 20), "$18 rounds to $20. 7 × 20 = <b>140</b>.", "A one-digit factor stays as it is. Round only the 18."),
  proof1(2),
  spell_q("planning", "We are ____ a welcome dinner for Friday."),
  M("Which word means <i>completely right, with nothing rounded</i>?", ["exact", "round", "sum", "outing"], 0, "<i>Exact</i> means completely right. An estimate is close; an exact answer is right on.", [None, "To round is to change a number to a close, easier number.", "A sum is the answer when you add.", "An outing is a short trip for fun."])],
 [estq(43, 27), exq(43, 27), expr(68, 21, 0),
  F("A team of <b>26 players</b> goes to mini-golf at <b>$13</b> a player. Round each factor. The cost is about ____ dollars.", D(est(26, 13)), f"26 rounds to 30 and 13 rounds to 10. {ES(26, 13)}.", "Round 26 and round 13 to the nearest ten. Then multiply.", "30 × 10"),
  F("Now the exact cost for 26 players: <b>26 × 13</b> = ____", D(26 * 13), f"26 × 3 = 78 and 26 × 10 = 260. 78 + 260 = <b>{26 * 13}</b>.", "First row: 26 × 3. Second row: zero placeholder, then 26 × 1."),
  rsn(62, 18, 111, 1116, 3, "Lena"),
  F("<b>9 neighbors</b> play mini-golf at <b>$13</b> a player. Round the price and leave the 9 alone. The cost is about ____ dollars.", D(9 * 10), "$13 rounds to $10. 9 × 10 = <b>90</b>.", "A one-digit factor stays as it is. Round only the 13."),
  M("<i>Dad's note: (1) The fence around the yard needs 31 boards on each side. (2) The yard has 4 sides, but one side is the house. (3) If the boards come on Friday, I will build on Saturday.</i><br>Which sentence <b>proves</b> that Dad needs boards for only 3 sides?", ["sentence 1", "sentence 2", "sentence 3", "none of them"], 1,
    "Sentence 2: 4 sides, but one side is the house. That leaves 3 sides for boards.", ["Sentence 1 tells how many boards go on a side, not how many sides.", None, "Sentence 3 tells when Dad will build.", "One sentence gives the 4 sides and takes one away."]),
  spell_q("copied", "I ____ the address from Grandma's text."),
  M("The price you pay to get into a place is the ____.", ["sum", "outing", "admission", "estimate"], 2, "<i>Admission</i> is the price to get in.", ["A sum is the answer when you add.", "An outing is the trip itself, not its price.", None, "An estimate is a close answer, not a price."])],
 [estq(54, 18), exq(54, 18), expr(39, 33, 3),
  F("A bakery order is <b>34 boxes</b> of cupcakes at <b>$28</b> a box. Round each factor. The cost is about ____ dollars.", D(est(34, 28)), f"34 rounds to 30 and 28 rounds to 30. {ES(34, 28)}.", "Round 34 and round 28 to the nearest ten. Then multiply.", "30 × 30"),
  F("Now the exact cost for 34 boxes: <b>34 × 28</b> = ____", D(34 * 28), f"34 × 8 = 272 and 34 × 20 = 680. 272 + 680 = <b>{34 * 28}</b>.", "First row: 34 × 8. Second row: zero placeholder, then 34 × 2."),
  rsn(23, 47, 10810, 1081, 0, "Zoe"),
  F("Mom buys <b>4 boxes</b> of cupcakes at <b>$28</b> a box. Round the price and leave the 4 alone. The cost is about ____ dollars.", D(4 * 30), "$28 rounds to $30. 4 × 30 = <b>120</b>.", "A one-digit factor stays as it is. Round only the 28."),
  M("<i>Sign at the pet store: (1) Dog treats come 52 to a bag. (2) This week every bag is $9. (3) If you buy a case, you get 19 bags.</i><br>Bailey says a case has about 1,000 treats. Which two sentences <b>prove</b> her estimate?", ["sentences 1 and 2", "sentences 2 and 3", "only sentence 1", "sentences 1 and 3"], 3,
    f"Sentence 1 gives 52 treats in a bag and sentence 3 gives 19 bags in a case. {ES(52, 19)}.", ["Sentence 2 is the price. You need the number of bags.", "Sentence 2 is the price. You need the number of treats in a bag.", "One number cannot give a product. You need the number of bags too.", None]),
  spell_q("hurried", "Cam ____ across the yard to get the ball."),
  M("To look at two numbers side by side to see if they are close is to ____ them.", ["round", "afford", "compare", "add"], 2, "To <i>compare</i> is to look at two things side by side.", ["To round is to change one number to a close, easier one.", "To afford is to have enough money.", None, "Adding gives a sum. It does not tell you if two numbers are close."])],
]
assert 41 * 29 == 1189 and 62 * 18 == 1116 and 23 * 47 == 1081 and nozero(62, 18) == 558
slides.append({"type": "check", "title": "Show What You Know", "sets": sets})

practice = {"intro": "Three tries on each one, but only your first try counts. Have paper, a pencil and sticky notes. For every product: estimate first, then multiply, then compare.",
 "questions": [
  estq(47, 22), exq(47, 22), expr(64, 38, 1),
  F("What if <b>19 guests</b> come to the welcome dinner at <b>$23</b> a plate? Round each factor. The cost is about ____ dollars.", D(est(19, 23)), f"19 rounds to 20 and 23 rounds to 20. {ES(19, 23)}.", "Round 19 and round 23 to the nearest ten. Then multiply.", "20 × 20"),
  F("Now the exact cost for 19 guests: <b>19 × 23</b> = ____", D(19 * 23), f"19 × 3 = 57 and 19 × 20 = 380. 57 + 380 = <b>{19 * 23}</b>. That is close to 400.", "First row: 19 × 3. Second row: zero placeholder, then 19 × 2."),
  M("Do not multiply. Which answer is reasonable for <b>29 × 31</b>?", ["89", "8,990", "599", f"{29 * 31}"], 3, f"{ES(29, 31)}. Only {29 * 31} is close to 900.", ["89 is about ten times too small.", "8,990 is about ten times too big.", "599 is not close to 900.", None]),
  F("Rosa's Kitchen packs <b>8 boxes</b> of cupcakes at <b>$28</b> a box. Round the price and leave the 8 alone. The cost is about ____ dollars.", D(8 * 30), "$28 rounds to $30. 8 × 30 = <b>240</b>.", "A one-digit factor stays as it is. Round only the 28."),
  M("You estimate <b>37 × 29</b> as 40 × 30 = 1,200. How does the exact answer compare with 1,200?", ["It is more than 1,200, because both factors were rounded up.", "It is less than 1,200, because both factors were rounded up.", "It is exactly 1,200.", "You cannot tell without multiplying."], 1,
    f"Both factors got bigger when you rounded, so the estimate is too high. The exact answer is {c(37 * 29)}, which is less than 1,200.", ["Rounding up makes the estimate bigger than the real answer, not smaller.", None, "An estimate is almost never exactly right.", "You can tell which way it leans: look at which way each factor was rounded."]),
  spell_q("budgeting", "Careful ____ keeps us under $900."),
  M("Which word means <i>to have enough money to pay for something</i>?", ["admission", "afford", "compare", "round"], 1, "To <i>afford</i> something is to have enough money for it.", ["Admission is the price to get in.", None, "To compare is to look at two things side by side.", "To round is to change a number to a close, easier one."]),
  M("Which sentence is written correctly?", ["If Grandpa gets tired we will sit on a bench.", "If Grandpa gets tired. We will sit on a bench.", "If Grandpa gets tired, we will sit on a bench.", "If, Grandpa gets tired we will sit on a bench."], 2, "The <i>if</i> part comes first, so the comma goes after it: after <i>tired</i>.", ["The comma is missing after the <i>if</i> part.", "<i>If Grandpa gets tired</i> cannot stand alone, so it cannot end with a period.", None, "The comma goes after the whole <i>if</i> part, not after the word <i>if</i>."]),
 ]}

packet = {"title": "Estimate First: Is It Reasonable?", "pages": [[
  {"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [{"type": "match", "text": "1. Match each word to its meaning.",
    "left": ["round", "exact", "compare", "sum", "outing", "admission", "afford"],
    "right": ["the price you pay to get into a place", "to have enough money to pay for something", "completely right, with nothing rounded", "the answer when you add", "to change a number to a close, easier number", "a short trip for fun", "to look at two things side by side"]}]},
  {"title": "Part 2: Spelling", "directions": "Pick the rule. Write the whole word.", "items": [
    {"type": "fill", "text": "2. plan + ing = ___________ &nbsp;&nbsp; shop + ing = ___________ &nbsp;&nbsp; price + ing = ___________", "lines": 0},
    {"type": "fill", "text": "3. estimate + ed = ___________ &nbsp;&nbsp; decide + ing = ___________ &nbsp;&nbsp; copy + ed = ___________", "lines": 0},
    {"type": "fill", "text": "4. hurry + ed = ___________ &nbsp;&nbsp; budget + ing = ___________", "lines": 0}]},
  {"title": "Part 3: Round and estimate", "directions": "Round each factor to the nearest ten. Then multiply the round numbers.", "items": [
    {"type": "fill", "text": "5. 37 × 21 is about ______ × ______ = ________.", "lines": 0},
    {"type": "fill", "text": "6. 45 × 18 is about ______ × ______ = ________. &nbsp; Is 810 reasonable? ______", "lines": 0}]}],
 [{"title": "Part 4: Read and prove", "directions": "<b>Note from Mom:</b> (1) I found the photo album for Grandma and Grandpa. (2) It has 24 pages, and each page holds 16 photos. (3) Although that sounds like a lot, we have plenty of pictures.", "items": [
    {"type": "problem", "text": "7. How many photos does the album hold? Write your estimate and your exact answer.", "lines": 1},
    {"type": "problem", "text": "8. Copy the sentence that proves how many photos fit on one page.", "lines": 2}]},
  {"title": "Part 5: Estimate, multiply, compare", "directions": "Write your estimate first. Multiply the standard way. Then circle: close or not close.", "items": [
    {"type": "draw", "text": "9. 27 × 34", "height": 1.4},
    {"type": "draw", "text": "10. 46 × 19", "height": 1.4},
    {"type": "write", "text": "11. Write a sentence that starts with <b>If</b> about the Saturday outing. Remember the comma.", "lines": 2}]}]]}

teacher = {
 "objective": "Bailey estimates the product of two two-digit numbers by rounding each factor to the nearest ten, multiplies with the standard algorithm (last week's skill), and compares the two to decide whether her answer is reasonable. She tells whether an estimate is too low or too high from the way the factors were rounded, and she uses an estimate to catch an answer that is ten times too big or too small or that is missing the zero placeholder. In a real-world text (an ad for the science museum) she picks the sentence that proves her answer. Workshop: this week's 8 spelling words (doubling, drop-e, y-to-i, and one no-change word) and a complex sentence with <b>if</b>.",
 "materials": [
  "The <b>Class lesson</b> open on your laptop or tablet (teacher code 9110); she taps and types her own answers",
  "8 index cards and two colored markers for the spelling cards, made in class",
  "A small pad of sticky notes (for her estimates) and a whiteboard and marker: <b>Estimate · Multiply · Compare</b>",
  "Paper and a pencil for Bailey (number line, standard algorithm)",
  "Her project folder with My Planning Facts and Page 1: The Welcome Dinner (she keeps it and brings it to every in-person lesson; bring a spare folder and write 14 × 23 = 322 on the whiteboard if it is not here)",
  "Her chapter book",
  "Packet (2 pages): the family prints it at home; page 1 is on Sunday's line, page 2 is on Monday's task list for Tuesday night",
  "The Lesson 33 Practice (tonight) and the Lesson 33 Packet, both pages (Saturday), are on this list; the family prints the packet at home",
  "To send home for Lesson 35 (Monday, on Zoom): the 8 spelling cards, the pad of sticky notes and the project folder with My Planning Facts. She also needs paper and a pencil at home, which she can get herself"],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Index cards, markers, sticky notes, whiteboard, paper, her book and her project folder on the table. Ask about Tuesday night's check and whether the dinner is closer to $30, $300 or $3,000."},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What happened since Tuesday; an estimate about her reading; her own <i>If</i> sentence (write it down for slide 7)."},
  {"time": "0:08–0:11", "block": "Warm-up", "do": "Class slide 3. Check her Lesson 33 score first. 34 × 21 the standard way, 30 × 20, and which ten 47 is closer to."},
  {"time": "0:11–0:20", "block": "Word and Sentence Workshop", "do": "Class slides 4–7. The three rules and the no-change word; she makes the 8 spelling cards, sorts them by rule, types four of the words, then builds a complex sentence with <b>if</b> and checks the comma."},
  {"time": "0:20–0:24", "block": "Word Power", "do": "Class slide 8. She reads each card and makes her own sentence; round, exact and compare are today's three steps."},
  {"time": "0:24–0:29", "block": "Round each factor (hands-on)", "do": "Class slides 9–10. She draws a number line and rounds 24, 16 and 25; a one-digit factor stays; then three quick checks."},
  {"time": "0:29–0:37", "block": "Estimate, multiply, compare (hands-on)", "do": "Class slides 11–12. The album: about 400 on a sticky note, then 24 × 16 = 384 on paper, then compare. Then 28 × 23 and 32 × 18, sticky note first each time."},
  {"time": "0:37–0:43", "block": "Too low or too high? Reasonable or not?", "do": "Class slides 13–14. 14 × 23 from her Page 1 (both rounded down) and 45 × 28 (both rounded up); then six answers sorted by estimate alone."},
  {"time": "0:43–0:50", "block": "The science museum ad (reading proof)", "do": "Class slides 15–16. Main idea first; about $120 and exactly $108 for 6 tickets; the sentences that prove the same price for adults and no extra cost for the space show; Nora's $1,440 for 8 tickets. She puts the museum numbers on a sticky note in her folder."},
  {"time": "0:50–0:54", "block": "Find the mistake", "do": "Class slide 17. Maya's 26 × 31 = 104: the missing zero placeholder, the estimate that would have warned her (900), and the fix (806)."},
  {"time": "0:54–0:59", "block": "Exit ticket", "do": "Class slide 18. Estimate and multiply 38 × 22; pick the reasonable answer for 51 × 19. Alone; she types the answers."},
  {"time": "0:59–1:00", "block": "Wrap-up", "do": "Class slide 19. Course page: the Lesson 34 task list. Spelling cards, sticky notes and project folder in her bag. Lesson 35 is Monday, on Zoom."}],
 "watch": [
  "Multiplying first and estimating after (or not at all). The sticky note goes on the paper before the pencil does; have her turn the paper over and start again.",
  "Dropping the ones digit instead of rounding (18 → 10, 28 → 20). Ask: “Is 18 closer to 10 or to 20? Show me on the number line.”",
  "Rounding 25, 35 or 45 down. A 5 in the ones place rounds up.",
  "Rounding a one-digit factor (6 × 18 as 10 × 20). The one-digit factor stays as it is.",
  "Losing a zero when she multiplies the tens (30 × 20 = 60). Say: “3 × 2 is 6. Now count the zeros in 30 and 20. How many places does the 6 shift?”",
  "Thinking a reasonable answer must match the estimate. 322 is reasonable for 14 × 23 even though the estimate is 200; ask which way each factor was rounded.",
  "Trusting the long work over the estimate when they disagree. Ask: “Which one is easier to get right?”",
  "Giving her own arithmetic as the proof in the reading questions. Ask: “Which sentence in the ad tells you that?”",
  "Spelling slips: <i>planing</i>, <i>shoping</i>, <i>budgetting</i>, <i>priceing</i>, <i>copyed</i>, <i>hurryed</i>. Have her say the base word, look at how it ends, and name the rule.",
  "A complex sentence with the comma right after <i>if</i> or with no comma. Ask: “Where does the <i>if</i> part end?”",
  "“I can't do it” when the two factors are both big. Ask only for the two round numbers first, praise them, then the estimate."],
 "packet_key": [
  {"item": "1", "answer": "round → to change a number to a close, easier number; exact → completely right, with nothing rounded; compare → to look at two things side by side; sum → the answer when you add; outing → a short trip for fun; admission → the price you pay to get into a place; afford → to have enough money to pay for something"},
  {"item": "2", "answer": "planning; shopping; pricing"},
  {"item": "3", "answer": "estimated; deciding; copied"},
  {"item": "4", "answer": "hurried; budgeting"},
  {"item": "5", "answer": f"{ES(37, 21)}"},
  {"item": "6", "answer": f"{ES(45, 18)}. Yes, 810 is reasonable: it is close to 1,000 and less than 1,000 because both factors were rounded up (45 × 18 = {45 * 18})."},
  {"item": "7", "answer": f"Estimate: {ES(24, 16)}. Exact: 24 × 16 = {24 * 16} photos."},
  {"item": "8", "answer": "It has 24 pages, and each page holds 16 photos."},
  {"item": "9", "answer": f"Estimate {ES(27, 34)}. Exact {27 * 34} (27 × 4 = {27 * 4}, 27 × 30 = {27 * 30}). Close."},
  {"item": "10", "answer": f"Estimate {ES(46, 19)}. Exact {46 * 19} (46 × 9 = {46 * 9}, 46 × 10 = {46 * 10}). Close; a little less than the estimate because both factors were rounded up."},
  {"item": "11", "answer": "Answers vary. Example: If we get to the museum early, we will see the space show first. Check: starts with If, comma after the first part, and the second part is a complete sentence."}],
 "notes": "The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Monday. If it is under 90, open Monday's class (Lesson 35, on Zoom) with 8 minutes on the part she missed most (she writes an estimate on a sticky note for six products you read out loud, holds each note up to the camera and says which way each factor was rounded), then have her retake (she gets a brand-new question set). This is the first lesson of Project week 2 of Planning Grandma and Grandpa's Visit; it assumes week 1 (Lessons 31–33) taught two-digit × two-digit with the standard algorithm and that she made Page 1: The Welcome Dinner, so 14 × 23 = 322 is used as a known fact from her page. This weekend list carries the Lesson 33 Practice (tonight) and the Lesson 33 Packet, both pages (Saturday); the family prints packets at home. This list has no linked lesson: every Math Foundations and Reading Power lesson that fits is already on an earlier list. Page 2 of the Lesson 34 Packet is on Monday's task list for Tuesday night. Send the 8 spelling cards, the pad of sticky notes and the project folder (My Planning Facts inside) home with her today: Lesson 35 is on Zoom and she uses them at her table and holds them up to the camera. She gets paper and a pencil herself; no parent needs to prepare anything. The project folder must come back on Tuesday (Lesson 36), when she makes Page 2: The Saturday Outing; today's museum tickets (about $120, exactly $108) are the first numbers on that page. The spelling check for these 8 words is inside Lesson 36 on Tuesday. Every price comes from the fixed project facts (plate $23, 14 guests; museum $18; mini-golf $13; 6 people on the outing; cupcakes 12 to a box at $28; album 24 pages with 16 photos; prints $12 for 50; budget $900); the “what if” problems change only the number of people or boxes, never a price. All amounts are whole dollars. Her chapter book appears only in the Book Talk. " + PROMO}

L = {"student": "bailey", "n": 34, "title": "Estimate First: Is It Reasonable?",
 "goal": "I can round each factor to estimate a product, multiply to get the exact answer, and compare the two to decide if my answer is reasonable.",
 "card": {"desc": "First day of Project week 2 of <b>Planning Grandma and Grandpa's Visit</b>, in person. Bailey learns to <b>estimate first</b>: she rounds each factor to the nearest ten, writes the estimate on a sticky note, multiplies the standard way, and <b>compares</b>. She tells whether an estimate is too low or too high and uses it to catch an answer that is not reasonable. She proves answers with sentences from an ad for the science museum and works out the first numbers for Page 2 of her plan. Workshop: 8 spelling words that mix three suffix rules and a complex sentence with <b>if</b>. Seven new words, including <b>exact</b>, <b>compare</b> and <b>admission</b>."},
 "win": "You estimated first, and no wild answer got past you. That is how real planners work!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Thursday night: do the <a href=\"lesson-34.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90. Then do the <a href=\"practice-33.html\">Lesson 33 Practice</a>.",
  "Friday: do the <a href=\"practice-34.html\">Lesson 34 Practice</a>.",
  "Saturday: print the <a href=\"packet-33.html\">Lesson 33 Packet</a> and do both pages.",
  "Sunday: print the <a href=\"packet-34.html\">Lesson 34 Packet</a> and do page 1 only. Save page 2 for next week.",
  "Friday, Saturday and Sunday: read your chapter book for 15 minutes each day. Each day, estimate how many pages you will read before you start. Then compare.",
  "Lesson 35 is <b>Monday, on Zoom</b>. Keep your 8 spelling cards, your sticky notes, your project folder, paper and a pencil next to you."],
 "also": []}
save(L)
