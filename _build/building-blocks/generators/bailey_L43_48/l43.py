"""Bailey Lesson 43 (Thu Mar 11, 2027, in person): Showcase of Planning Grandma and Grandpa's Visit,
mixed review of the four project weeks, and the launch of the spring break Field Guide."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

PROMO = ("Promotion skill this lesson moves: Multiply large numbers the standard way, Multi-step word problems, with remainders, "
         "and Write to inform, using more than one source (a mixed review of the four project weeks).")

V = [
 {"word": "showcase", "pos": "noun", "emoji": "🎤", "short": "a time to show your finished work",
  "meaning": "A time when you show your finished work to other people.",
  "example": "At today's <b>showcase</b>, Bailey shares her whole plan for the visit."},
 {"word": "eye contact", "pos": "noun", "emoji": "👀", "short": "looking at the people you are talking to",
  "meaning": "Looking at the people you are talking to.",
  "example": "Bailey looks up from her page and makes <b>eye contact</b> with Jonathan."},
 {"word": "pace", "pos": "noun", "emoji": "🚶", "short": "how fast or slow you do something",
  "meaning": "How fast or slow you do something.",
  "example": "Bailey reads at a slow, steady <b>pace</b> so every number is easy to hear."},
 {"word": "feedback", "pos": "noun", "emoji": "💬", "short": "what someone tells you about your work to help you",
  "meaning": "What someone tells you about your work, so you know what is strong and what to fix.",
  "example": "Jonathan's <b>feedback</b> was one strong thing and one thing to fix."},
 {"word": "observe", "pos": "verb", "emoji": "🔍", "short": "to watch something closely to learn about it",
  "meaning": "To watch something closely so you can learn about it.",
  "example": "Over spring break, Bailey will <b>observe</b> a bird in the yard and write what it does."},
 {"word": "field guide", "pos": "noun", "emoji": "📓", "short": "a book about the plants and animals of one place",
  "meaning": "A book with facts, notes and pictures about the plants and animals you can find in one place.",
  "example": "A <b>field guide</b> to Florida birds helps you name the bird on the fence."},
 {"word": "entry", "pos": "noun", "emoji": "✏️", "short": "one piece of writing in a log, a journal or a guide",
  "meaning": "One piece of writing in a log, a journal or a guide.",
  "example": "Each day's temperature is one <b>entry</b> in the weather log."},
]
VC = vocab_cards(V)
def vq(word, others, pos, q=None): return VQ(V, word, others, pos, q)

# ---- two sources about the photo album (class) ----
SRC = ("<b>Source 1: Sign at the photo counter</b><br>(1) Photo prints: $12 for a pack of 50. (2) Prints are sold in full packs only. (3) After you pay, your prints will be ready in one hour.<br><br>"
       f"<b>Source 2: A text from Grandpa</b><br>(4) Bailey, I packed {PHOTO_BOXES} boxes of old family photos, with {PHOTOS_EACH} photos in each box. "
       "(5) I think the beach photos are the funniest ones. (6) You only need 384 photos for the album, so you will have to choose.")
ALLPH = PHOTO_BOXES * PHOTOS_EACH
assert ALLPH == 576 and ALLPH - PHOTOS == 192
# ---- two sources about the welcome dinner (after class) ----
SRC2 = ("<b>Source 1: Rosa's Kitchen party menu</b><br>(1) We cook for parties of 10 to 40 guests and bring the food to your home. (2) The Family Dinner plate is $23 a plate. (3) When you order one week early, we bring the forks and napkins for free.<br><br>"
        "<b>Source 2: A review from Mrs. Diaz, a neighbor</b><br>(4) Rosa's Kitchen cooked for 36 guests at my son's graduation party. (5) When the food arrived, it was still hot. (6) I think it is the best food in town.")

W16 = 16 * PLATE; T16 = TOTAL - DINNER + W16
assert packs(16, BOX)[2] == BOXES and W16 == 368 and T16 == 706 and BUDGET - T16 == 194
E1 = est(PHOTO_BOXES, PHOTOS_EACH); assert E1 == 500

RUBRIC_KID = ("<b>1. Clear voice.</b> Every word and every number is easy to hear.<br>"
              "<b>2. One calculation, and the check.</b> You explain one calculation and tell how you checked it.<br>"
              "<b>3. One question.</b> You answer one question from Jonathan in your own words.")

teach = [
 {"type": "hello", "title": "Showcase Day: My Plan for the Visit",
  "text": "Four weeks ago you had a list of prices. Today you have a <b>cover and four finished pages</b>. First you <b>present your plan</b>. Then you show that the four tools still work on new problems. At the end, you get your <b>spring break project</b>.",
  "visual": EM("🎤📒🌼"),
  "notes": {"do": "Set out on the table: her project folder (My Planning Facts, the cover and Pages 1 to 4), plain paper, a pencil and a ruler. Open the Class lesson; today is in person, so she taps and types her own answers. Anyone at home may come and watch the showcase; nothing in the lesson depends on them, so start on time either way.",
            "say": "\"Today you are the expert. Nobody knows this plan better than you.\"",
            "ask": "\"How did Tuesday night's Show What You Know go?\" Then: \"Which page of your plan are you proudest of? Why?\" (Check her Lesson 42 score before class.)",
            "listen": "Any page, with a reason. Remember her choice: it is a good page for her to explain in the showcase."}},
 {"type": "talk", "kick": "Book Talk", "title": "Explain it to someone new",
  "text": "Think about your chapter book.",
  "prompts": ["Tell what happened in the part you read last night.",
              "Suppose a new reader asked you, \"What is this book about?\" Answer in two or three sentences.",
              "Which character in your book explains things well, or badly? What makes you say that?"],
  "starters": ["Last night, …", "This book is about …", "… explains things well because …"],
  "notes": {"do": "5 minutes. She holds the book. " + BOOKNOTE + " Listen to her voice and pace now: it is a warm-up for the showcase.",
            "ask": "\"If you had only one sentence, what would you keep?\"",
            "listen": "Real events from her own reading and a short answer, not a retelling of everything. Name it for her: \"That is what a presenter does: only what the listener needs.\""}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spelling: words from your plan",
  "text": "These eight words come from the four weeks of your project. Read the clue. Say the base word or the parts. Type the word.",
  "items": [
   SW("carried", "Dad ____ the folding chairs out to the porch.", parts=True),
   SW("families", "Two ____ from next door are on the guest list.", parts=True),
   SW("planning", "Bailey has been ____ this weekend for four weeks.", parts=True),
   SW("estimated", "Before she multiplied, Bailey ____ the cost.", parts=True),
   SW("photograph", "The first ____ in the album shows Grandma laughing."),
   SW("portable", "Dad set the ____ speaker on the porch rail."),
   SW("audience", "Today Jonathan is the ____ for Bailey's showcase."),
   SW("describe", "On Page 4, Bailey had to ____ the whole weekend."),
  ],
  "notes": {"do": "There is no new spelling list this week: these are review words, two from each project week (y to i; doubling and drop-e; Greek and Latin roots; the roots aud and scribe). She types each word herself. Write down her first-try score out of 8.",
            "say": "\"Four different spelling rules in one list. Before you type, tell me which rule or which root you see.\"",
            "listen": "Watch for <i>carryed</i>, <i>familys</i>, <i>planing</i>, <i>estimateed</i>, <i>photograf</i>, <i>portible</i>, <i>audiance</i>, <i>discribe</i>. For a miss, she says the parts and types it again after all eight."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Sentence builder: four moves you know",
  "text": "You learned a sentence move in each week of the project: <b>because</b> and <b>when</b>, <b>although</b> and <b>if</b>, an <b>introductory phrase</b>, and <b>different openers</b>. A good presenter uses all of them.",
  "items": [
   M("Which sentence has the comma in the right place?",
     ["Although the budget is $900 my plan, costs $660.", "Although the budget is $900, my plan costs $660.", "Although, the budget is $900 my plan costs $660.", "Although the budget is $900. My plan costs $660."], 1,
     "The <i>Although</i> part comes first and cannot stand alone. The comma goes right after it.",
     ["The comma is too late. The first part ends at <i>$900</i>.", None, "The comma goes after the whole first part, not after its first word.", "<i>Although the budget is $900</i> is not a complete sentence, so it cannot end with a period."]),
   F("<i>On Saturday afternoon the whole family will play mini-golf.</i><br>A comma is missing. Type the word that the comma comes after: ____", ["afternoon", "afternoon,"],
     "The introductory phrase is <i>On Saturday afternoon</i>. The comma comes after <b>afternoon</b>.", "Find where the opening phrase ends. Read it out loud and listen for the pause."),
   M("Bailey wrote: <i>I ordered 14 plates. I ordered 2 boxes of cupcakes. I ordered 8 packs of prints.</i> Which change makes the sentences sound less alike?",
     ["Start all three with <i>Then I</i>.", "Take out the numbers.", "Start one with <i>For dessert,</i> and one with <i>Because the album is big,</i>.", "Join all three with <i>and</i> and no commas."], 2,
     "Different openers make writing easier to listen to. A phrase and a <i>because</i> part are two ways to open.",
     ["Then all three still start the same way.", "The numbers are the facts. Keep them.", None, "One long sentence with no commas is hard to follow."]),
  ],
  "notes": {"do": "After the three items she says one sentence about her plan for each of two moves you pick (for example a <i>because</i> sentence and one with an introductory phrase). She will use them in the showcase.",
            "ask": "\"Say a sentence about your budget that starts with <i>Although</i>.\"",
            "listen": "A comma pause after the first part and a complete sentence after it. Example: \"Although the dinner costs the most, it is still within budget.\""}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today",
  "text": "Tap each card to flip it. Read it out loud. Then use the word in your own sentence.", "words": VC,
  "notes": {"do": "She taps one card at a time, reads it and makes her own sentence. Keep it to 3 minutes.",
            "say": "\"The first four words are about presenting. The last three are for your spring break project.\"",
            "ask": "\"What is a good pace for reading numbers out loud?\" \"What is the difference between <i>observe</i> and just <i>see</i>?\"",
            "listen": "Slow and steady. To observe is to watch closely, on purpose, to learn something. She knows <i>present</i> and <i>rehearse</i> from earlier lessons; use them with her."}},
 {"type": "learn", "kick": "Get ready", "title": "The get-ready checklist",
  "text": "Presenters get ready before they start. Check each line.",
  "visual": BT("cover · Page 1 · Page 2 · Page 3 · Page 4", "in order, in your hands"),
  "steps": [
   {"text": "<b>Pages in order.</b> The cover on top, then Page 1: The Welcome Dinner, Page 2: The Saturday Outing, Page 3: The Whole Budget and Page 4: My Plan for the Visit."},
   {"text": "<b>Pick your calculation.</b> Choose one calculation you will explain. Put your finger on it."},
   {"text": "<b>Find your check.</b> How did you check that calculation? An estimate, a division, or a second way to add?"},
   {"text": "<b>First sentence ready.</b> Decide how you will begin: say who is visiting and when."},
   {"text": "<b>Stand, breathe, look up.</b> Feet still. One slow breath. Eye contact before the first word."},
  ],
  "tip": "Choose a calculation you can explain without looking at the screen.",
  "notes": {"do": "She puts the pages in order and chooses her calculation. Do not choose for her; if she cannot decide, offer two: 14 × 23 on Page 1 or the packs of prints on Page 3.",
            "ask": "\"Which calculation did you pick? What is your check for it?\"",
            "listen": f"Any one calculation with a real check. Examples: 14 × 23 = {DINNER}, checked with the four boxes or with {DINNER} ÷ 14 = 23; 6 × 18 = {MUS}, checked with {MUS} ÷ 6 = 18; {PHOTOS} ÷ 50 = 7 R 34, checked with 7 × 50 + 34 = {PHOTOS}; {TOTAL} + {LEFT} = {BUDGET}."}},
 {"type": "learn", "kick": "Get ready", "title": "What Jonathan listens for",
  "text": "Jonathan listens for three things. You can earn 2 points for each one.",
  "visual": P(RUBRIC_KID),
  "steps": [
   {"text": "A clear voice is not a loud voice. It is a steady <b>pace</b>, with a small stop after each number."},
   {"text": "\"I multiplied\" is not an explanation yet. Tell <b>what</b> you multiplied, <b>why</b>, and <b>how you checked</b>."},
   {"text": "If you need a moment to think about the question, say, \"Let me look at my page.\" That is what experts do."},
  ],
  "tip": "Three lines, 2 points each: 6 points in all.",
  "notes": {"do": "Read the three lines with her. The full rubric with what 0, 1 and 2 look like is in your teacher notes; she only needs these three lines.",
            "ask": "\"Which of the three will be easiest for you? Which one do you want to work on?\"",
            "listen": "An honest choice. Tell her you will hold up one finger if you need her to slow down, so you do not have to stop her with words."}},
 {"type": "talk", "kick": "Get ready", "title": "One-minute practice",
  "text": "Try the beginning one time. Then you do it for real.",
  "prompts": ["Stand up. Say your first sentence: who is visiting, and when.",
              "Say one sentence about the calculation you picked.",
              "Say how you checked it."],
  "starters": ["Grandma and Grandpa are visiting from …", "On Page …, I calculated …", "I checked it by …"],
  "notes": {"do": "One minute only. This is a rehearsal of the first three sentences, not the whole plan. Give one piece of feedback about her voice or pace, nothing about the content.",
            "say": "\"That was clear. For the real one, give me a small stop after each number.\"",
            "listen": "The visit is Friday evening to Sunday. One calculation named, with a check."}},
 {"type": "talk", "kick": "Showcase", "title": "Present your plan",
  "text": "It is time. Stand up, take a breath, and present <b>Planning Grandma and Grandpa's Visit</b>.",
  "prompts": ["Show the cover. Say what the plan is for and how much the budget is.",
              "Present Page 1, Page 2 and Page 3. On one of them, explain your calculation and how you checked it.",
              "Present Page 4: My Plan for the Visit. Read it out loud.",
              "Answer Jonathan's question."],
  "starters": ["This is my plan for …", "On this page, I found … by … I checked it by …", "My plan for the visit is …", "Let me look at my page. …"],
  "notes": {"do": "About 11 minutes. She presents the cover and all four pages without interruption; hold up one finger if she needs to slow down. Score the three rubric lines (0, 1 or 2 each) while she talks. At the end ask ONE question, then give feedback: one strong thing and one thing to fix. The pages go back into the folder.",
            "ask": "Pick one: \"Why 8 packs of prints and not 7?\" \"Why 2 boxes of cupcakes?\" \"How do you know the grand total is right?\" \"What is the $240 for?\" \"Which day costs the most?\"",
            "say": "\"That was a real presentation of a real plan. Mom and Dad could run the weekend from these pages.\"",
            "listen": f"Key from the fixed facts. Page 1: 14 × $23 = ${DINNER}; 2 boxes of cupcakes, ${CUPCAKES}; Friday ${FRIDAY}. Page 2: 6 × $18 = ${MUS}; 6 × $13 = ${GLF}; Saturday ${SATURDAY}. Page 3: prints {PAGES} × {PER_PAGE} = {PHOTOS}, {PHOTOS} ÷ 50 = 7 R 34, so 8 packs, ${PRINTS}; grand total ${TOTAL}; ${LEFT} left of ${BUDGET}. Friday costs the most. Page 4 is her own writing: listen for a clear opening, facts that match her other pages, and a closing."}},
 {"type": "tap", "kick": "Mixed review · Week 1", "title": "Two rows, one answer",
  "text": "Grandma liked baking cookie bags so much that next time she wants to bake for the whole street: <b>23 bags</b> with <b>15 cookies</b> in each. Use scratch paper.",
  "items": [
   F("<b>23 × 15</b> = ____", N(23 * 15, "345 cookies"), f"Ones row: 23 × 5 = {23 * 5}. Tens row: 23 × 10 = {23 * 10}. {23 * 5} + {23 * 10} = <b>{23 * 15}</b>.", "Two rows: 23 × 5, then 23 × 10.", visual=LD("   23\n × 15\n -----")),
   M("In 23 × 15, why does the second row end in a zero?",
     ["Because 23 has a 0 in it.", "Because you multiply by 1 ten, not by 1 one.", "Because you always add a zero to make the answer bigger.", "Because 5 × 2 = 10."], 1,
     "The 1 in 15 is 1 ten. 23 × 10 = 230, so the zero holds the ones place.",
     ["23 has no zero.", None, "A zero is not added for size. It holds the ones place because you are multiplying by tens.", "That is a fact from the first row. The zero in the second row is a placeholder."]),
   F("Dad hangs <b>16 strings</b> of lights with <b>25 bulbs</b> on each. How many bulbs? ____", N(16 * 25, "400 bulbs"), f"16 × 5 = {16 * 5} and 16 × 20 = {16 * 20}. {16 * 5} + {16 * 20} = <b>{16 * 25}</b>.", "Two rows: 16 × 5, then 16 × 20."),
  ],
  "notes": {"do": "She works on scratch paper in two rows and types each answer. Check her Lesson 42 After-class score first if you have not yet.",
            "ask": "\"Point to the ones row. Point to the tens row. Which one is bigger, and why?\"",
            "listen": f"{23 * 15}; the second choice; {16 * 25}. The tens row is bigger because it is 10 or 20 times the top number."}},
 {"type": "tap", "kick": "Mixed review · Week 2", "title": "Estimate, multiply, check",
  "text": f"Grandpa is bringing <b>{PHOTO_BOXES} boxes</b> of old family photos with <b>{PHOTOS_EACH} photos</b> in each box. Estimate first.",
  "items": [
   F(f"Round each factor to the nearest ten. Estimate <b>{PHOTO_BOXES} × {PHOTOS_EACH}</b>: ____", N(E1), f"{PHOTO_BOXES} rounds to {rnd(PHOTO_BOXES)} and {PHOTOS_EACH} rounds to {rnd(PHOTOS_EACH)}. {rnd(PHOTO_BOXES)} × {rnd(PHOTOS_EACH)} = <b>{E1}</b>.", "12 is close to 10. 48 is close to 50."),
   F(f"Now the exact product: <b>{PHOTO_BOXES} × {PHOTOS_EACH}</b> = ____", N(ALLPH, "576 photos"), f"{PHOTO_BOXES} × 8 = {PHOTO_BOXES * 8} and {PHOTO_BOXES} × 40 = {PHOTO_BOXES * 40}. {PHOTO_BOXES * 8} + {PHOTO_BOXES * 40} = <b>{ALLPH}</b>. That is close to the estimate, {E1}.", "Two rows: 12 × 8, then 12 × 40."),
   F(f"Check it with division: <b>{ALLPH} ÷ {PHOTO_BOXES}</b> = ____", N(PHOTOS_EACH), f"{ALLPH} ÷ {PHOTO_BOXES} = <b>{PHOTOS_EACH}</b>. The quotient is the other factor, so the product is right.", "How many 12s fit into 57? Then bring down the 6.", visual=LD(blank(ALLPH, PHOTO_BOXES))),
   M(f"A friend says {PHOTO_BOXES} × {PHOTOS_EACH} = 5,760. How does the estimate show that this is not reasonable?",
     [f"5,760 is more than 10 times the estimate of {E1}.", "5,760 is an even number.", f"5,760 is smaller than {E1}.", "The estimate does not help. You have to multiply again."], 0,
     f"The estimate is about {E1}. An answer in the thousands is far too big: the friend shifted the digits one place too many.",
     [None, f"{ALLPH} is even too. Even or odd does not tell you if the size is right.", f"5,760 is much bigger than {E1}, not smaller.", "The estimate is exactly the tool for this: it tells you about how big the answer should be."]),
  ],
  "notes": {"do": "She says the estimate before she multiplies. The division check is done on scratch paper.",
            "ask": "\"Grandpa is bringing 576 photos and your album needs 384. What does that tell you?\"",
            "listen": f"{E1}; {ALLPH}; {PHOTOS_EACH}; the first choice. There are more photos than the album holds ({ALLPH} − {PHOTOS} = {ALLPH - PHOTOS} will not go in), so she gets to choose."}},
 {"type": "tap", "kick": "Mixed review · Week 3", "title": "A what-if for the whole budget",
  "text": f"<b>What if</b> Mrs. Diaz brought two friends, so <b>16 guests</b> came to the welcome dinner? Same prices: <b>${PLATE} a plate</b>; cupcakes <b>{BOX} to a box</b> at <b>${BOX_PRICE} a box</b>. Everything else in your plan stays the same.",
  "items": [
   F(f"The plates: <b>16 × {PLATE}</b> = ____", D(W16), f"16 × 3 = {16 * 3} and 16 × 20 = {16 * 20}. {16 * 3} + {16 * 20} = <b>{W16}</b>.", "Two rows: 16 × 3, then 16 × 20."),
   F(f"16 ÷ {BOX} = 1 R 4. How many boxes of cupcakes? ____", N(2, "2 boxes", "two"), why_packs(16, BOX, "box", "guests"), "Is 1 box sufficient for 16 guests?"),
   F(f"Your real grand total is ${TOTAL}, and the real plates cost ${DINNER}. With 16 guests, what is the new grand total? ____", D(T16), f"Take out the old plates and put in the new ones: {TOTAL} − {DINNER} = {TOTAL - DINNER}, and {TOTAL - DINNER} + {W16} = <b>{T16}</b>.", "Only the plates line changes. Subtract the old cost, then add the new cost.", f"Or: the plates cost {W16 - DINNER} more, so add {W16 - DINNER} to {TOTAL}."),
   F(f"What would be left of the ${BUDGET}? ____", D(BUDGET - T16), f"{BUDGET} − {T16} = <b>{BUDGET - T16}</b>. The plan would still be within budget.", "Subtract the new grand total from 900."),
  ],
  "notes": {"do": "She plans out loud first: which lines change, which stay the same. Then she computes and types. This is only a what-if; her real plan stays at 14 guests.",
            "ask": "\"Which lines of Page 3 change? Does the cupcake line change?\"",
            "listen": f"${W16}; 2 boxes (the cupcake line does not change: 24 cupcakes are still sufficient); ${T16}; ${BUDGET - T16} left. A fast way to the new total: 2 more plates is 2 × 23 = 46, and {TOTAL} + 46 = {T16}."}},
 {"type": "learn", "kick": "Mixed review · Week 4", "title": "Two sources about the photo album",
  "text": "Suppose you wanted to <b>inform</b> Grandma about how the photo album gets made. Here are two sources. Read both out loud.",
  "visual": P(SRC),
  "steps": [{"text": "Which sentences are <b>facts</b> you could use? Which one is an <b>opinion</b>?"},
            {"text": "A paragraph that informs has a clear <b>opening</b>, facts from <b>more than one source</b> in <b>your own words</b>, and a <b>closing</b>."}],
  "tip": "Facts can be checked. An opinion is what someone thinks or feels.",
  "notes": {"do": "She reads all six sentences out loud once. Then she touches each sentence that is a fact she could use.",
            "ask": "\"Which sentence is an opinion? How can you tell?\"",
            "listen": "Sentence 5 is Grandpa's opinion (<i>I think … the funniest</i>). Sentences 1, 2, 3, 4 and 6 are facts. Sentence 3 starts with an introductory phrase; she may spot the comma."}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with the sentence",
  "text": "Answer. Then find the sentence that proves it.",
  "items": passage_items([
   M("Which sentence <b>proves</b> that Bailey cannot buy just 34 single prints?",
     ["(1) Photo prints: $12 for a pack of 50.", "(2) Prints are sold in full packs only.", "(3) After you pay, your prints will be ready in one hour.", "(6) You only need 384 photos for the album, so you will have to choose."], 1,
     "Sentence 2 says prints are sold in full packs only. That is why she rounds up to 8 packs.",
     ["Sentence 1 gives the price and the size of a pack. It does not say singles are not sold.", None, "Sentence 3 tells when the prints are ready.", "Sentence 6 tells how many photos she needs."]),
   F(f"Use sentence 4 and sentence 6. How many of Grandpa's photos will <b>not</b> go in the album? ____", N(ALLPH - PHOTOS, "192 photos"), f"{PHOTO_BOXES} × {PHOTOS_EACH} = {ALLPH} photos. {ALLPH} − {PHOTOS} = <b>{ALLPH - PHOTOS}</b>.", "Sentence 4 lets you find how many photos Grandpa has. Sentence 6 tells how many the album needs."),
   M("Bailey writes to inform, so she leaves one sentence out of her paragraph. Which one, and why?",
     ["Sentence 1, because prices are boring.", "Sentence 4, because it has two numbers.", "Sentence 5, because it is an opinion, not a fact.", "Sentence 2, because it is too short."], 2,
     "Writing to inform uses facts. <i>I think the beach photos are the funniest</i> is what Grandpa feels.",
     ["The price is a fact a reader needs.", "Numbers are facts. They belong.", None, "Short sentences can hold important facts."]),
   M("Which sentence uses a fact from <b>each</b> source, in Bailey's own words?",
     ["Photo prints: $12 for a pack of 50.", "Grandpa is bringing 576 old photos, and the prints for the ones I pick cost $12 for every 50.", "I packed 12 boxes of old family photos, with 48 photos in each box.", "The album will be the best gift ever."], 1,
     "576 photos comes from Grandpa's text (12 × 48), and the price comes from the sign. The words are Bailey's.",
     ["That is copied from the sign, word for word, and it uses only one source.", None, "That is copied from Grandpa's text, word for word.", "That is an opinion, and it uses no fact from either source."]),
  ], SRC),
  "notes": {"do": "She taps or types the answer, then reads the proving sentence out loud and puts her finger on it.",
            "ask": "\"What would be a good opening sentence for this paragraph? A good closing?\"",
            "listen": "The second choice; 192; the third choice; the second choice. Opening example: \"Here is how the photo album for Grandma and Grandpa gets made.\" The closing wraps it up without a new fact."}},
 {"type": "learn", "kick": "New project", "title": "Your spring break project",
  "text": "Spring break starts this weekend. Your project is called <b>The Simon Sisters' Spring Field Guide</b>, and your job is <b>Editor</b>. You work on it at home, about 20 minutes on a work day. Look at the project page on the screen with Jonathan.",
  "visual": BT("Editor", "observe · measure · write · edit"),
  "steps": [
   {"text": "<b>Observe.</b> Go outside at home. Look at plants, birds, the weather, and River and Cam."},
   {"text": "<b>Measure.</b> Read the temperature each day. Measure a plant in inches, then write it in feet and inches. Measure Cam from nose to tail."},
   {"text": "<b>Write.</b> Field notes on one animal, a short report from a graph, Cam's page, and a short summary of an interview with Mom or Dad."},
   {"text": "<b>Edit.</b> On the first day of spring, read every page. Fix the spelling, the capitals and the periods. Then write your Editor's Note."},
   {"text": "<b>Show it.</b> After the break, you hold your Field Guide pages up to the camera on Zoom and explain one measurement and one edit."},
  ],
  "tip": "A little each day beats a lot on the last day. Your Field Guide pages tell you what to do.",
  "notes": {"do": "Open the Spring Field Guide card on her course page and show her the project page and the <b>Print the worksheets</b> button; the family prints the worksheets at home (it is on her task list). Scroll through the page with her so she knows where each day's job is. You bring no printed pages today. The project runs Saturday, March 13 to Sunday, March 21; Saturday, March 20 is the first day of spring and her editing day.",
            "say": "\"For four weeks you planned with numbers. Now you take the same care outdoors: look closely, measure exactly, write it clearly, and then edit it.\"",
            "ask": "\"What does an editor do that a writer does not?\" \"Where at home could you observe a bird or a plant?\"",
            "listen": "An editor reads work again and fixes it so it is correct and clear (she knows <i>edit</i> and <i>proofread</i> from the project). Any real place at home: the yard, the porch, a window."}},
 {"type": "tap", "kick": "Try it", "title": "The Editor warms up",
  "text": "Try each Editor job one time. First measure your pencil with the ruler and say its length in inches. Then answer.",
  "items": [
   F("A sunflower is <b>38 inches</b> tall. There are 12 inches in a foot. 38 inches = 3 feet and ____ inches", N(ft_in(38)[1], "2 inches", "two"), why_ft(38), "38 ÷ 12 = 3 R ?. The remainder is the inches."),
   F("A big dog is <b>45 inches</b> long from nose to tail. How many <b>whole feet</b> is that? ____", N(ft_in(45)[0], "3 feet", "three"), why_ft(45) + " The whole feet are the quotient.", "How many 12s fit into 45?"),
   F("In one week the highest temperature was <b>84 degrees</b> and the lowest was <b>67 degrees</b>. What is the difference? ____", N(84 - 67, "17 degrees"), f"Difference means subtract: 84 − 67 = <b>{84 - 67}</b> degrees.", "Highest minus lowest."),
   M("An editor checks capitals, periods and spelling. Which field note is correct?",
     ["on monday, a red bird sat on the fence.", "On Monday, a red bird sat on the fence", "On monday, a red bird sat on the fence.", "On Monday, a red bird sat on the fence."], 3,
     "The first word and the day of the week have capital letters, and the sentence ends with a period.",
     ["The first word and <i>Monday</i> both need a capital letter.", "The period at the end is missing.", "<i>Monday</i> is the name of a day, so it needs a capital letter.", None]),
  ],
  "notes": {"do": "She measures her pencil with the ruler to the nearest inch and says the length (a pencil is under one foot, so it stays in inches). Then she does the four items. The numbers here are made-up samples, not her real measurements.",
            "ask": "\"When you divide inches by 12, what does the quotient tell you? What does the remainder tell you?\"",
            "listen": "2; 3 (45 inches is 3 feet 9 inches); 17; the last choice. The quotient is the feet and the remainder is the inches left over: the same remainder thinking as her packs of prints."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go",
  "text": "No help this time. Use scratch paper.",
  "items": [
   F("<b>27 × 34</b> = ____", N(27 * 34), f"27 × 4 = {27 * 4} and 27 × 30 = {27 * 30}. {27 * 4} + {27 * 30} = <b>{27 * 34}</b>.", "Two rows: 27 × 4, then 27 × 30."),
   F("Mom needs <b>75 napkins</b> for a cookout. They come <b>20 to a pack</b> at <b>$3 a pack</b>. What do the napkins cost? ____", D(packs(75, 20)[2] * 3), why_packs_cost(75, 20, 3, "pack", "napkins"), "How many packs first? Look at the remainder."),
   M("Bailey writes a paragraph to inform Grandma about mini-golf. Which is the best <b>opening</b> sentence?",
     ["I think mini-golf is super fun.", "It costs $13.", "Here is what you need to know about our mini-golf game on Saturday.", "That is everything about mini-golf."], 2,
     "A clear opening tells the reader what the paragraph is about.",
     ["That is an opinion. An opening for writing to inform names the topic.", "That is one fact. It belongs in the middle.", None, "That is a closing, not an opening."]),
  ],
  "notes": {"do": "She works alone and types the answers. Say nothing until she has done all three.",
            "listen": f"{27 * 34}; ${packs(75, 20)[2] * 3} (4 packs); the third choice. All three right means she is ready for tonight."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan for tonight and for spring break",
  "text": "You presented a real plan today, and you can still use every tool that built it. Your next lesson is <b>Lesson 44</b>, on <b>Monday, March 22, on Zoom</b>, after spring break.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and the Lesson 42 Practice."},
   {"text": "<b>Friday:</b> print the Lesson 42 Packet and do both pages. Print your Spring Field Guide worksheets, too."},
   {"text": "<b>Spring break, March 13–21:</b> your Spring Field Guide a little each day, and 15 minutes of reading a day."},
   {"text": "<b>Monday, March 22:</b> Lesson 44 on Zoom. Have your Field Guide next to you."},
  ],
  "tip": "Keep your project folder in a safe place. The plan is yours to show Grandma and Grandpa.",
  "notes": {"do": "Open the course page and go through the Lesson 43 task list with her (and with Tia if she is there). Show her the print line for the Field Guide worksheets one more time. Her project folder goes home with all four pages and the cover.",
            "say": "\"You planned a whole weekend, checked every number and explained it out loud. I am proud of you. Enjoy your break.\"",
            "ask": "\"What will you do first for your Field Guide?\""}},
]

# ------------------------------------------------------------------ after-class
def two(a_name, a_text, b_name, b_text):
    return f"<i><b>{a_name}:</b> {a_text}<br><b>{b_name}:</b> {b_text}</i><br>"
def cset(mA, mB, chk, pk, bal, rem, opening, src, spell, voc):
    a, b, storyA = mA; c, d = mB; p, f = chk; assert p == f * (p // f)
    return [
     F(storyA + f" <b>{a} × {b}</b> = ____", N(a * b), f"{a} × {b % 10} = {a * (b % 10)} and {a} × {b // 10 * 10} = {a * (b // 10 * 10)}. {a * (b % 10)} + {a * (b // 10 * 10)} = <b>{a * b}</b>.", f"Two rows: {a} × {b % 10}, then {a} × {b // 10 * 10}."),
     F(f"Round each factor to the nearest ten. Estimate <b>{c} × {d}</b>: ____", N(est(c, d)), f"{c} rounds to {rnd(c)} and {d} rounds to {rnd(d)}. {rnd(c)} × {rnd(d)} = <b>{c_(est(c, d))}</b>.", "Round both numbers first. Then multiply the round numbers."),
     F(f"Bailey says {p // f} × {f} = {p}. Check her product with division: <b>{p} ÷ {f}</b> = ____", N(p // f), f"{p} ÷ {f} = <b>{p // f}</b>. The quotient is the other factor, so her product is right.", f"How many {f}s fit? Divide one step at a time.", visual=LD(blank(p, f))),
     pk, bal, rem, opening, src, spell, voc]
c_ = c

set1 = cset((24, 13, "Mom plants <b>24 rows</b> of flowers with <b>13 flowers</b> in each row. How many flowers?"), (38, 21), (364, 14),
 F("Bailey needs <b>130 beads</b> for friendship bracelets. Beads come <b>40 to a bag</b> at <b>$6 a bag</b>. What do the beads cost? ____", D(packs(130, 40)[2] * 6), why_packs_cost(130, 40, 6, "bag", "beads"), "Bags first. Look at the remainder. Then dollars."),
 F("Dad's budget for the porch party is <b>$200</b>. He buys <b>12 pizzas</b> at <b>$13 each</b> and drinks for <b>$27</b>. What is left of the budget? ____", D(200 - 12 * 13 - 27), f"12 × 13 = {12 * 13}. {12 * 13} + 27 = {12 * 13 + 27}. 200 − {12 * 13 + 27} = <b>{200 - 12 * 13 - 27}</b>.", "Pizzas, then the total, then subtract from the budget."),
 M("Grandpa has <b>100 photos</b> for a small album. A page holds <b>16</b>. 100 ÷ 16 = 6 R 4. How many pages does he need for <b>all</b> the photos?",
   ["4", "6", "7", "16"], 2, "6 pages are full and 4 photos still need a page: 7 pages.",
   ["4 is the remainder: the photos on the last page.", "6 pages hold only 96 photos. Four are left out.", None, "16 is the number of photos on one page."]),
 M("Bailey writes a paragraph to inform the neighbors about the welcome dinner. Which is the best <b>opening</b> sentence?",
   ["Rosa's Kitchen is the best.", "Here is what to know about Friday's welcome dinner for Grandma and Grandpa.", "The plates cost $23.", "So that is the dinner."], 1,
   "A clear opening tells the reader what the whole paragraph is about.",
   ["That is an opinion, and it does not name the topic.", None, "That is one fact. It belongs in the middle.", "That is a closing."]),
 M(two("Flyer", "Mini-golf costs $13 a player.", "Text from Dad", "Our game starts at two o'clock on Saturday.") + "Which sentence uses a fact from <b>each</b> source, in Bailey's own words?",
   ["Mini-golf costs $13 a player.", "Our game starts at two o'clock on Saturday.", "Mini-golf is more fun than the museum.", "We play at two o'clock on Saturday, and each player pays $13."], 3,
   "The time comes from Dad's text and the price comes from the flyer. The words are Bailey's own.",
   ["That is copied from the flyer and uses only one source.", "That is copied from Dad's text and uses only one source.", "That is an opinion. It is in neither source.", None]),
 SW("easier", "Type the spelling word: <i>A plan makes a busy weekend ____ to manage.</i>"),
 vq("pace", ["feedback", "entry", "showcase"], 0))

set2 = cset((26, 14, "Dad stacks <b>26 boxes</b> of tiles with <b>14 tiles</b> in each box. How many tiles?"), (42, 29), (414, 18),
 F("Mom needs <b>90 paper cups</b> for the block party. Cups come <b>25 to a pack</b> at <b>$4 a pack</b>. What do the cups cost? ____", D(packs(90, 25)[2] * 4), why_packs_cost(90, 25, 4, "pack", "cups"), "Packs first. Look at the remainder. Then dollars."),
 F("Bailey's budget for River's birthday is <b>$150</b>. She buys <b>11 toys</b> at <b>$9 each</b> and a cake for <b>$32</b>. What is left of the budget? ____", D(150 - 11 * 9 - 32), f"11 × 9 = {11 * 9}. {11 * 9} + 32 = {11 * 9 + 32}. 150 − {11 * 9 + 32} = <b>{150 - 11 * 9 - 32}</b>.", "Toys, then the total, then subtract from the budget."),
 M("Mom has <b>85 cookies</b> to pack. A tin holds <b>12</b>. 85 ÷ 12 = 7 R 1. How many tins does she need for <b>all</b> the cookies?",
   ["8", "7", "1", "12"], 0, "7 tins are full and 1 cookie still needs a tin: 8 tins.",
   [None, "7 tins hold only 84 cookies. One is left out.", "1 is the remainder: the cookie in the last tin.", "12 is the number of cookies in one tin."]),
 M("Bailey writes a paragraph to inform Grandpa about the science museum. Which is the best <b>opening</b> sentence?",
   ["Tickets are $18.", "I love science so much.", "That is all about the museum.", "Here are the facts about our trip to the science museum on Saturday."], 3,
   "A clear opening tells the reader what the whole paragraph is about.",
   ["That is one fact. It belongs in the middle.", "That is an opinion, and it does not name the topic.", "That is a closing.", None]),
 M(two("Museum ad", "Tickets are $18 for each visitor.", "Text from Mom", "We will leave for the museum at ten in the morning.") + "Which sentence uses a fact from <b>each</b> source, in Bailey's own words?",
   ["Tickets are $18 for each visitor.", "We leave at ten in the morning, and each of us needs an $18 ticket.", "The museum is the best part of the weekend.", "We will leave for the museum at ten in the morning."], 1,
   "The time comes from Mom's text and the price comes from the ad. The words are Bailey's own.",
   ["That is copied from the ad and uses only one source.", None, "That is an opinion. It is in neither source.", "That is copied from Mom's text and uses only one source."]),
 SW("replied", "Type the spelling word: <i>Grandma ____ to Bailey's text right away.</i>"),
 vq("feedback", ["eye contact", "observe", "field guide"], 2))

set3 = cset((32, 17, "Grandma's garden has <b>32 rows</b> of beans with <b>17 plants</b> in each row. How many plants?"), (53, 18), (336, 16),
 F("Dad needs <b>110 feet</b> of fence wire. It comes in <b>30-foot rolls</b> at <b>$8 a roll</b>. What does the wire cost? ____", D(packs(110, 30)[2] * 8), why_packs_cost(110, 30, 8, "roll", "feet"), "Rolls first. Look at the remainder. Then dollars."),
 F("Mom's budget for the garden is <b>$250</b>. She buys <b>14 plants</b> at <b>$12 each</b> and a hose for <b>$45</b>. What is left of the budget? ____", D(250 - 14 * 12 - 45), f"14 × 12 = {14 * 12}. {14 * 12} + 45 = {14 * 12 + 45}. 250 − {14 * 12 + 45} = <b>{250 - 14 * 12 - 45}</b>.", "Plants, then the total, then subtract from the budget."),
 M("Bailey has <b>70 dog treats</b> to bag for the neighbors' dogs. A bag holds <b>15</b>. 70 ÷ 15 = 4 R 10. How many bags does she need for <b>all</b> the treats?",
   ["10", "4", "15", "5"], 3, "4 bags are full and 10 treats still need a bag: 5 bags.",
   ["10 is the remainder: the treats in the last bag.", "4 bags hold only 60 treats. Ten are left out.", "15 is the number of treats in one bag.", None]),
 M("Bailey writes a paragraph to inform Mom and Dad about the photo album. Which is the best <b>opening</b> sentence?",
   ["Photo albums are nice.", "So that is the album.", "This is how I will make the photo album for Grandma and Grandpa.", "A pack has 50 prints."], 2,
   "A clear opening tells the reader what the whole paragraph is about.",
   ["That is an opinion, and it does not say what the paragraph will tell.", "That is a closing.", None, "That is one fact. It belongs in the middle."]),
 M(two("Menu", "Cupcakes come 12 to a box.", "Text from Grandma", "Please make sure every one of the 14 guests gets a cupcake.") + "Which sentence uses a fact from <b>each</b> source, in Bailey's own words?",
   ["Because there are 14 guests and a box holds only 12 cupcakes, I need 2 boxes.", "Cupcakes come 12 to a box.", "Please make sure every one of the 14 guests gets a cupcake.", "Cupcakes are the best dessert."], 0,
   "The 14 guests come from Grandma's text and the 12 to a box comes from the menu. The words are Bailey's own.",
   [None, "That is copied from the menu and uses only one source.", "That is copied from Grandma's text and uses only one source.", "That is an opinion. It is in neither source."]),
 SW("budgeting", "Type the spelling word: <i>Careful ____ left $240 for brunch and surprises.</i>"),
 vq("observe", ["showcase", "pace", "entry"], 1))

sk = packs(52, 8)
slides = [
 {"type": "hello", "title": "On Your Own: Four Weeks, Four Tools",
  "text": "Today you presented your plan for Grandma and Grandpa's visit. Now show that every tool from the project still works on new problems. Have paper and a pencil. It takes about 25 minutes and ends with <b>Show What You Know</b>.",
  "visual": EM("🎤🧰")},
 {"type": "talk", "kick": "Say it out loud", "title": "One more time, for someone at home",
  "text": "Take your plan out of your project folder. Say this out loud to someone at home, or to River and Cam.",
  "prompts": ["Show the cover and tell what the plan is for.",
              "Pick a different calculation from the one you explained in class. Explain it and tell how you checked it.",
              "Tell which page was the hardest to make, and why."],
  "starters": ["This is my plan for …", "On Page …, I found … I checked it by …", "The hardest page was … because …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": VC},
 {"type": "learn", "kick": "Remember", "title": "Four weeks, four tools",
  "text": "Each page of your plan used one tool.",
  "visual": BT("multiply · estimate and check · plan the steps · inform", "Page 1 · Page 2 · Page 3 · Page 4"),
  "steps": [
   {"text": "<b>Page 1: two rows.</b> The ones row, the zero, the tens row, then add."},
   {"text": "<b>Page 2: estimate and check.</b> Round each factor, multiply, compare. Check a product with division."},
   {"text": "<b>Page 3: plan the steps.</b> One equation for each step. Decide what the remainder means. Compare with the budget."},
   {"text": "<b>Page 4: inform.</b> A clear opening, facts from more than one source in your own words, and a closing."},
  ],
  "tip": "Stuck? Ask which tool the problem needs before you start."},
 {"type": "tap", "kick": "Pages 1 and 2", "title": "Grandma's cookie bags",
  "text": f"Grandma baked <b>{COOKIE_BAGS} bags</b> of pecan cookies with <b>{COOKIES_EACH} cookies</b> in each bag. Estimate first.",
  "items": [
   F(f"Round each factor to the nearest ten. Estimate <b>{COOKIE_BAGS} × {COOKIES_EACH}</b>: ____", N(est(COOKIE_BAGS, COOKIES_EACH)), f"{COOKIE_BAGS} rounds to {rnd(COOKIE_BAGS)} and {COOKIES_EACH} rounds to {rnd(COOKIES_EACH)}. {rnd(COOKIE_BAGS)} × {rnd(COOKIES_EACH)} = <b>{est(COOKIE_BAGS, COOKIES_EACH)}</b>.", "14 rounds down. 15 rounds up."),
   F(f"The exact product is {COOKIE_BAGS * COOKIES_EACH}. Check it with division: <b>{COOKIE_BAGS * COOKIES_EACH} ÷ {COOKIES_EACH}</b> = ____", N(COOKIE_BAGS), f"{COOKIE_BAGS * COOKIES_EACH} ÷ {COOKIES_EACH} = <b>{COOKIE_BAGS}</b>. The quotient is the other factor.", "How many 15s fit into 21? Then bring down the 0.", visual=LD(blank(COOKIE_BAGS * COOKIES_EACH, COOKIES_EACH))),
   F(f"What if Grandma put <b>18 cookies</b> in each of the {COOKIE_BAGS} bags? <b>{COOKIE_BAGS} × 18</b> = ____", N(COOKIE_BAGS * 18, "252 cookies"), f"{COOKIE_BAGS} × 8 = {COOKIE_BAGS * 8} and {COOKIE_BAGS} × 10 = {COOKIE_BAGS * 10}. {COOKIE_BAGS * 8} + {COOKIE_BAGS * 10} = <b>{COOKIE_BAGS * 18}</b>.", "Two rows: 14 × 8, then 14 × 10."),
  ]},
 {"type": "order", "kick": "Page 3", "title": "Put the plan in order",
  "text": "Bailey has <b>$40</b> for thank-you cards. She needs <b>52 cards</b>, which come <b>8 to a box</b> at <b>$5 a box</b>. <b>What is left of her $40?</b> Put the steps in order.",
  "steps": ["Question: How much of the $40 is left?",
            f"52 ÷ 8 = {sk[0]} R {sk[1]}",
            f"Round up: {sk[2]} boxes of cards",
            f"{sk[2]} × 5 = {sk[2] * 5} (cost of the cards)",
            f"40 − {sk[2] * 5} = {40 - sk[2] * 5} (what is left)",
            f"Check: {sk[2] * 5} + {40 - sk[2] * 5} = 40"],
  "why": f"Divide, decide about the remainder ({sk[1]} cards still need a box), find the cost (${sk[2] * 5}), then compare with the budget: ${40 - sk[2] * 5} is left.",
  "hint": "You cannot find the cost until you know how many boxes. The check is last."},
 {"type": "tap", "kick": "Page 4 · Reading proof", "title": "Two sources about the dinner",
  "text": "Bailey wants to inform the neighbors about Rosa's Kitchen. Read both sources. Answer, and find the sentence that proves it.",
  "items": passage_items([
   M("Which sentence is an <b>opinion</b> that Bailey should leave out of writing that informs?",
     ["(2) The Family Dinner plate is $23 a plate.", "(4) Rosa's Kitchen cooked for 36 guests at my son's graduation party.", "(6) I think it is the best food in town.", "(1) We cook for parties of 10 to 40 guests and bring the food to your home."], 2,
     "<i>I think … the best</i> is what Mrs. Diaz feels. It cannot be checked.",
     ["A price is a fact. It can be checked on the menu.", "The number of guests is a fact about her party.", None, "This is a fact about what the restaurant does."]),
   M("Which sentence <b>proves</b> that Rosa's Kitchen can cook for Bailey's 14 guests?",
     ["(1) We cook for parties of 10 to 40 guests and bring the food to your home.", "(2) The Family Dinner plate is $23 a plate.", "(5) When the food arrived, it was still hot.", "(3) When you order one week early, we bring the forks and napkins for free."], 0,
     "14 is between 10 and 40, so sentence 1 proves it.",
     [None, "Sentence 2 gives the price, not the size of a party.", "Sentence 5 is about the food at Mrs. Diaz's party.", "Sentence 3 is about ordering early."]),
   F("Use sentence 2 and sentence 4. What did the plates for Mrs. Diaz's party cost? ____", D(36 * PLATE), f"36 × {PLATE}: 36 × 3 = {36 * 3} and 36 × 20 = {36 * 20}. {36 * 3} + {36 * 20} = <b>{36 * PLATE}</b>.", "Sentence 4 has the guests. Sentence 2 has the price of a plate."),
   M("Which sentence uses a fact from <b>each</b> source, in Bailey's own words?",
     ["When the food arrived, it was still hot.", "Rosa's Kitchen brings the food to your home, and a neighbor says hers came hot.", "The Family Dinner plate is $23 a plate.", "Rosa's Kitchen is the best food in town."], 1,
     "Bringing the food comes from the menu (sentence 1). The hot food comes from the review (sentence 5). The words are Bailey's.",
     ["That is copied from the review, word for word.", None, "That is copied from the menu and uses only one source.", "That is the opinion from the review."]),
   M("Which is the best <b>closing</b> sentence for Bailey's paragraph?",
     ["Rosa's Kitchen also sells cupcakes.", "Here is what to know about Rosa's Kitchen.", "Now you know why Rosa's Kitchen is cooking our welcome dinner.", "The plate has chicken."], 2,
     "A closing wraps up the paragraph. It does not add a new fact.",
     ["That is a new fact. A closing does not start something new.", "That is an opening.", None, "That is a detail for the middle."]),
  ], SRC2)},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Fix the spelling, check the comma",
  "text": "Each spelling word has a mistake. Think of the rule or the root. Type the word the right way.",
  "items": [
   SW("carried", fix="carryed"),
   SW("planning", fix="planing"),
   SW("photograph", fix="photograf"),
   SW("audience", fix="audiance"),
   M("Which sentence has its comma where it belongs?",
     ["When Grandma and Grandpa, arrive dinner will be ready.", "When Grandma and Grandpa arrive dinner, will be ready.", "When Grandma and Grandpa arrive. Dinner will be ready.", "When Grandma and Grandpa arrive, dinner will be ready."], 3,
     "The <i>When</i> part comes first and cannot stand alone. The comma goes right after it.",
     ["The comma splits the first part. It ends at <i>arrive</i>.", "The comma is one word too late.", "<i>When Grandma and Grandpa arrive</i> is not a complete sentence.", None]),
   F("<i>For the photo album Bailey needs 8 packs of prints.</i><br>A comma is missing. Type the word that the comma comes after: ____", ["album", "album,"], "The introductory phrase is <i>For the photo album</i>. The comma comes after <b>album</b>.", "Find where the opening phrase ends."),
  ]},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("<b>3,060 ÷ 30</b> = ____", N(3060 // 30), f"30 fits into 30 one time. It does not fit into 6, so write 0. Then 60 ÷ 30 = 2. The quotient is <b>{3060 // 30}</b>.", "Write a digit for every digit you bring down. One of them is 0.", visual=LD(blank(3060, 30))),
   M("<i>Cam was <b>famished</b> after the long walk, so he ate his whole bowl of food in one minute.</i> What does <b>famished</b> mean?",
     ["very sleepy", "very hungry", "very dirty", "very fast"], 1,
     "The clue is what Cam did: he ate his whole bowl in one minute. Famished means very hungry.",
     ["A sleepy dog would lie down, not eat fast.", None, "Nothing in the sentence is about dirt.", "He ate fast because he was hungry. The word describes how he felt."]),
  ]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]
assert 3060 // 30 == 102 and 3060 % 30 == 0

# ------------------------------------------------------------------ practice
practice = {"intro": "Three tries on each one, but only your first try counts. Have paper and a pencil. This practice mixes all four weeks of your project.",
 "questions": [
  F("Dad sets up <b>18 rows</b> of chairs with <b>24 chairs</b> in each row for a neighborhood concert. How many chairs? ____", N(18 * 24, "432 chairs"), f"18 × 4 = {18 * 4} and 18 × 20 = {18 * 20}. {18 * 4} + {18 * 20} = <b>{18 * 24}</b>.", "Two rows: 18 × 4, then 18 × 20."),
  F("Round each factor to the nearest ten. Estimate <b>47 × 32</b>: ____", N(est(47, 32)), f"47 rounds to 50 and 32 rounds to 30. 50 × 30 = <b>{c(est(47, 32))}</b>.", "Round both numbers first."),
  M(f"The exact product of 47 × 32 is {c(47 * 32)}. The estimate was {c(est(47, 32))}. Which is true?",
    ["The answer is not reasonable, because it is not the same as the estimate.", "The answer is reasonable, because it is close to the estimate.", "The estimate is wrong, because it is not the same as the answer.", "You cannot tell without a calculator."], 1,
    f"An estimate is close, not exact. {c(47 * 32)} is close to {c(est(47, 32))}.",
    ["An estimate and an exact answer are almost never the same. Close is what matters.", None, "An estimate is not supposed to match exactly.", "The estimate is the tool for this. No calculator needed."]),
  F("Bailey says 28 × 15 = 420. Check her product with division: <b>420 ÷ 15</b> = ____", N(420 // 15), f"420 ÷ 15 = <b>{420 // 15}</b>. The quotient is the other factor, so her product is right.", "How many 15s fit into 42? Then bring down the 0.", visual=LD(blank(420, 15))),
  F("Mom needs <b>64 hot dog buns</b> for the cookout. Buns come <b>12 to a bag</b> at <b>$4 a bag</b>. What do the buns cost? ____", D(packs(64, 12)[2] * 4), why_packs_cost(64, 12, 4, "bag", "buns"), "Bags first. Look at the remainder. Then dollars."),
  F("Bailey has <b>$75</b>. She buys <b>3 leashes</b> at <b>$14 each</b> and <b>2 bowls</b> at <b>$11 each</b> for River and Cam. What is left? ____", D(75 - 3 * 14 - 2 * 11), f"3 × 14 = {3 * 14}. 2 × 11 = {2 * 11}. {3 * 14} + {2 * 11} = {3 * 14 + 2 * 11}. 75 − {3 * 14 + 2 * 11} = <b>{75 - 64}</b>.", "Two costs, the total, then subtract from $75."),
  M("Dad has <b>200 photos</b> on his phone. He prints them in sheets of <b>30</b>. 200 ÷ 30 = 6 R 20. How many sheets are <b>completely full</b>?",
    ["7", "20", "6", "30"], 2, "Only full sheets count, so the remainder is dropped: 6 full sheets.",
    ["7 sheets are needed for all the photos, but the last one is not full.", "20 is the remainder: the photos on the last sheet.", None, "30 is the number of photos on one sheet."]),
  M("Bailey informs Grandpa about the mini-golf game. Which sentence should she <b>leave out</b>?",
    ["Each player pays $13.", "The course has 18 holes.", "Every player gets a club, a ball and a scorecard.", "Mini-golf is way better than bowling."], 3,
    "Writing to inform uses facts. <i>Way better than bowling</i> is an opinion.",
    ["The price is a fact a reader needs.", "The number of holes is a fact.", "What each player gets is a fact.", None]),
  M(two("Museum ad", "Most families see it all in about three hours.", "Flyer", "Most groups need about an hour to finish 18 holes.") + "Which sentence puts both facts in Bailey's own words?",
    ["Most families see it all in about three hours.", "Saturday's outing will take about four hours: three at the museum and one at mini-golf.", "Most groups need about an hour to finish 18 holes.", "Saturday will be the best day."], 1,
    f"Three hours comes from the ad and one hour comes from the flyer: 3 + 1 = {3 + 1} hours, in her own words.",
    ["That is copied from the ad and uses only one source.", None, "That is copied from the flyer and uses only one source.", "That is an opinion, with no fact from either source."]),
  SW("describe", fix="discribe"),
  vq("eye contact", ["pace", "feedback", "showcase"], 0),
 ]}

m, mkey = match(V, [3, 6, 0, 5, 1, 4, 2])
b7 = packs(58, 12); a9 = packs(150, 40)
packet = {"title": "Four Weeks, Four Tools", "pages": [
 [{"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [m]},
  {"title": "Part 2: Spelling", "directions": "Add the ending or join the parts. Write the spelling word.", "items": [
   {"type": "fill", "text": "2. carry + ed = ___________ &nbsp;&nbsp; family + es = ___________ &nbsp;&nbsp; plan + ing = ___________", "lines": 0},
   {"type": "fill", "text": "3. estimate + ed = ___________ &nbsp;&nbsp; photo + graph = ___________ &nbsp;&nbsp; port + able = ___________", "lines": 0},
   {"type": "fill", "text": "4. aud + ience = ______________ &nbsp;&nbsp; de + scribe = ______________", "lines": 0}]},
  {"title": "Part 3: Multiply, estimate, check", "directions": "Fill in the blanks.", "items": [
   {"type": "fill", "text": "5. 21 × 14 = ______ &nbsp;&nbsp; Estimate 39 × 22: ______ × ______ = ______", "lines": 0},
   {"type": "fill", "text": "6. Check 21 × 14 with division: ______ ÷ 14 = ______ &nbsp;&nbsp; 38 inches = ____ feet ____ inches", "lines": 0}]}],
 [{"title": "Part 4: Read and prove", "directions": "<b>Note from Mom:</b> (1) We need 58 juice boxes for the block party. (2) Juice boxes come 12 to a pack, and the store sells full packs only. (3) Each pack costs $5, and I have $30 to spend.", "items": [
   {"type": "problem", "text": "7. How many packs must Mom buy, and is $30 enough? Show each step.", "lines": 1},
   {"type": "problem", "text": "8. Copy the sentence that proves Mom cannot buy just 10 single juice boxes.", "lines": 2}]},
  {"title": "Part 5: Plan it and inform", "directions": "Write one equation for each step. Label your answer.", "items": [
   {"type": "draw", "text": "9. Budget: $60. Bailey needs 150 stickers for party bags. They come 40 to a sheet at $9 a sheet. Cost? What is left?", "height": 1.1},
   {"type": "draw", "text": "10. Multiply 26 × 34 in two rows. Then check with an estimate.", "height": 1.1},
   {"type": "write", "text": "11. Write one sentence that informs a neighbor about the welcome dinner. Use two facts from your plan.", "lines": 2}]}],
]}
packet_key = [
 {"item": "1", "answer": mkey},
 {"item": "2", "answer": "carried; families; planning"},
 {"item": "3", "answer": "estimated; photograph; portable"},
 {"item": "4", "answer": "audience; describe"},
 {"item": "5", "answer": f"{21 * 14}; {rnd(39)} × {rnd(22)} = {est(39, 22)}"},
 {"item": "6", "answer": f"{21 * 14} ÷ 14 = {21 * 14 // 14}; {ft_in(38)[0]} feet {ft_in(38)[1]} inches"},
 {"item": "7", "answer": f"58 ÷ 12 = {b7[0]} R {b7[1]}, so {b7[2]} packs ({b7[1]} juice boxes still need a pack). {b7[2]} × 5 = ${b7[2] * 5}. Yes, $30 is enough, with ${30 - b7[2] * 5} left."},
 {"item": "8", "answer": "Juice boxes come 12 to a pack, and the store sells full packs only."},
 {"item": "9", "answer": f"150 ÷ 40 = {a9[0]} R {a9[1]}, so {a9[2]} sheets; {a9[2]} × 9 = ${a9[2] * 9}; 60 − {a9[2] * 9} = ${60 - a9[2] * 9} left"},
 {"item": "10", "answer": f"26 × 4 = {26 * 4}; 26 × 30 = {26 * 30}; {26 * 4} + {26 * 30} = {26 * 34}. Estimate: {rnd(26)} × {rnd(34)} = {est(26, 34)}, which is close to {26 * 34}."},
 {"item": "11", "answer": "Answers vary. Example: The welcome dinner is on Friday evening, and Rosa's Kitchen is cooking for 14 guests. Check: a complete sentence, two facts that match her plan, her own words."},
]
assert b7[2] * 5 <= 30 and a9[2] * 9 <= 60

RUBRIC = ("<b>Showcase rubric</b> (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log). "
          "1. Clear voice: 2 = you hear every word and every number without leaning in, at a steady pace; 1 = clear in places, rushed or quiet in others; 0 = hard to follow. "
          "2. Explains one calculation and how she checked it: 2 = she names the calculation, says what the numbers stand for, and gives a real check (an estimate, a division, a second way to add); 1 = she explains the calculation but has no check, or reads it off the page without explaining; 0 = neither. "
          "3. Answers one question: 2 = a correct answer in her own words, in a complete sentence; 1 = partly right, or right only after a hint; 0 = no answer. "
          "Tell her the total, one strong thing and one thing to fix. ")
KEY = (f"Key for the showcase, from the fixed project facts (do not change them): the visit is Friday evening to Sunday; budget ${BUDGET}. "
       f"Page 1: The Welcome Dinner: 14 guests × ${PLATE} a plate from Rosa's Kitchen = ${DINNER}; cupcakes 12 to a box at ${BOX_PRICE}, 2 boxes = ${CUPCAKES}; Friday ${FRIDAY}. "
       f"Page 2: The Saturday Outing, for 6: science museum 6 × ${MUSEUM} = ${MUS}; mini-golf 6 × ${GOLF} = ${GLF}; Saturday ${SATURDAY}. "
       f"Page 3: The Whole Budget: album {PAGES} × {PER_PAGE} = {PHOTOS} photos; prints ${PACK_PRICE} for a pack of {PACK}, {PHOTOS} ÷ {PACK} = 7 R 34, so {PACKS} packs = ${PRINTS}; grand total ${TOTAL}; ${LEFT} left. The Sunday brunch has no price. "
       "Page 4: My Plan for the Visit and the cover were made in Lesson 42; Page 4 is her own writing (one paragraph that informs, with a My sources line at the bottom), so listen for an opening, facts that match Pages 1 to 3, and a closing; the Page 4 key is in the Lesson 42 teacher notes. ")
teacher = {
 "objective": f"Showcase day. Bailey presents her finished project, Planning Grandma and Grandpa's Visit (the cover and Pages 1 to 4), with a clear voice; she explains one calculation and how she checked it, and she answers one question. She gets ready with a checklist first. Then she reviews the four project weeks, mixed, on new problems: two-digit × two-digit the standard way, estimate and check (with a division check), a multi-step what-if on her budget with a remainder, and writing to inform from two sources, where she picks the sentence that proves her answer. She meets her spring break project, learns the Editor's jobs (observe, measure, write, edit) and tries each once. Workshop: 8 review spelling words from the four project weeks, typed, and the four sentence moves of the project.",
 "materials": [
  "The <b>Class lesson</b> on a laptop or tablet (teacher code 9110); she taps and types her own answers",
  "Her project folder, which she brings, with the finished plan: My Planning Facts, the cover and Pages 1 to 4 (the cover and Page 4 were made in Lesson 42). Bring a spare folder in case",
  "You bring: plain paper for scratch work, a pencil with an eraser, and a 12-inch ruler for the Editor warm-up",
  "The spring break project page, open on the screen from the Spring Field Guide card on her course page. You bring no paper copies: the family prints the Field Guide worksheets at home with the <b>Print the worksheets</b> button (it is on her task list)",
  "Her chapter book",
  "Anyone at home may watch the showcase. Nothing in the lesson depends on them",
  "The Lesson 42 Practice (tonight) and the Lesson 42 Packet (Friday) are on today's task list. The family prints packets at home",
 ],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Folder, scratch paper, pencil and ruler on the table. Ask about Tuesday night's check and which page she is proudest of."},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. What happened last night; the book in two or three sentences for a new reader; a character who explains well or badly."},
  {"time": "0:07–0:13", "block": "Word and Sentence Workshop", "do": "Class slides 3–4. Eight review spelling words, typed (first-try score out of 8). Then the comma after an Although part and an introductory phrase, and different openers."},
  {"time": "0:13–0:16", "block": "Word Power", "do": "Class slide 5. Seven cards: four for presenting, three for the spring break project. Her own sentence for each."},
  {"time": "0:16–0:20", "block": "Get ready", "do": "Class slides 6–8. The checklist (pages in order, her calculation, her check, her first sentence), the three things you listen for, and a one-minute rehearsal."},
  {"time": "0:20–0:31", "block": "Showcase", "do": "Class slide 9. She presents the cover and Pages 1 to 4, explains one calculation and its check, and answers one question. Score the rubric (out of 6). One strong thing, one thing to fix."},
  {"time": "0:31–0:42", "block": "Mixed review: weeks 1 to 3", "do": f"Class slides 10–12. 23 × 15 = {23 * 15} and the zero; Grandpa's photos (estimate {E1}, exact {ALLPH}, check by division); the 16-guest what-if (${W16}, 2 boxes, ${T16}, ${BUDGET - T16} left)."},
  {"time": "0:42–0:47", "block": "Mixed review: week 4, two sources (reading proof)", "do": "Class slides 13–14. Facts and one opinion in two sources about the photo album; she proves answers with sentences and picks the sentence in her own words."},
  {"time": "0:47–0:54", "block": "Launch: the spring break project", "do": "Class slides 15–16. Show the project page and the Print the worksheets button. The Editor's jobs. Then the warm-up: measure a pencil; inches to feet and inches; a temperature difference; one edit."},
  {"time": "0:54–0:58", "block": "Exit ticket", "do": f"Class slide 17. 27 × 34 = {27 * 34}; napkins (${packs(75, 20)[2] * 3}); the best opening. Alone; she types the answers."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 18. Course page: the Lesson 43 task list, the print line for the Field Guide worksheets, and Lesson 44 on Monday, March 22, on Zoom."},
 ],
 "watch": [
  "Reading the pages fast, into the paper. Agree on the signal before she starts (one finger means slow down). Do not stop her with words.",
  "Explaining a calculation by only reading it (\"14 times 23 is 322\"). At the end ask: \"What does the 14 stand for? How do you know 322 is right?\"",
  "No check, or \"I checked it\" with no method. Offer the three she knows: an estimate, a division, a second way to add.",
  "Mixing up grand total ($660) and what is left ($240) when she answers your question. \"Grand total is what you spend. What is left is what you keep.\"",
  "In 23 × 15, a second row without the zero (23 instead of 230). Ask: \"Is that 1 a one or a ten?\"",
  "In the what-if, adding a third box of cupcakes for 16 guests. Ask: \"How many cupcakes are in 2 boxes?\"",
  "Recomputing the whole budget for the what-if. Only the plates line changes: take out $322 and put in $368.",
  "Choosing a copied sentence as \"her own words\" in the two-source questions. Ask: \"Could you find that exact sentence in the source?\"",
  "Calling a fact an opinion because it has a number she does not like, or an opinion a fact because it sounds sure. Ask: \"Could we check it?\"",
  "In inches to feet, giving the remainder as the feet. Ask: \"How many 12s fit? That is the feet. What is left over is the inches.\"",
  "Spelling slips: <i>carryed</i>, <i>familys</i>, <i>planing</i>, <i>estimateed</i>, <i>photograf</i>, <i>portible</i>, <i>audiance</i>, <i>discribe</i>.",
  "\"I can't do it\" before the showcase. Have her present only the cover and Page 1 first, praise it, then go on page by page.",
 ],
 "packet_key": packet_key,
 "notes": ("Today has two big moments: the showcase (Class slide 9) and the launch of the spring break project (Class slides 15 and 16). " + RUBRIC + KEY +
           "Anyone at home may watch the showcase; nothing depends on them, and the lesson runs the same with only you as the audience. "
           "Invented details from earlier project lessons that come back today, all consistent with those lessons: Grandma's 14 bags of 15 cookies and Grandpa's 12 boxes of 48 photos (gifts, so they add no cost), the neighbor Mrs. Diaz, and the photo counter sign. The 16-guest what-if and Grandma's 23 bags are what-ifs; her real plan does not change. "
           "<b>The spring break project</b> is named in full once, on Class slide 15. It runs Saturday, March 13 to Sunday, March 21, about 20 minutes on a work day. You bring no printed pages: in class you open the project page from the Spring Field Guide card on her course page and walk her through it, and the family prints the worksheets at home with the Print the worksheets button (there is a task line for it). She is the Editor. Her jobs: she reads and records the temperature each day and finds the highest, the lowest and the difference; she measures a plant in inches and writes it in feet and inches; she writes field notes on one animal; she writes a short report from a graph; she measures Cam from nose to tail and writes his page; she writes a short summary of an interview with Mom or Dad; and on Saturday, March 20, the first day of spring, she reads every page, fixes spelling, capitals and periods, and writes an Editor's Note. The project page tells her what to do each day; today she only tries each kind of job once, with sample numbers. She shows the Field Guide at Lesson 44 (Monday, March 22, on Zoom), where she explains one measurement and one edit. "
           "Homework: tonight the After-class lesson (it ends with Show What You Know on all four project weeks; 3 sets that rotate on retakes) and the Lesson 42 Practice; Friday the Lesson 42 Packet, both pages, which the family prints at home, and the Field Guide worksheets; then the Field Guide a little each day and 15 minutes of reading a day. The Lesson 43 Practice and Packet are not on any task list: they are extra mixed review, there if she wants more over the break or if you want to assign them later. This list has no linked lesson. "
           "There is no new spelling list this week: the 8 words on Class slide 3 are review words, two from each project week; record her first-try score out of 8 in the Weekly Score Log. "
           "If her Lesson 42 Show What You Know was under 90, take 8 minutes for the part that slipped from the mixed review (Class slides 10 to 12) and do the week 4 slides (13 and 14) first; she retakes Lesson 42 tonight. Check her Formspree score for tonight's Show What You Know after the break begins. If it is under 90, note which week the misses come from; Lesson 44 has a short mixed review said out loud where you can go back to it, and she retakes (a brand-new question set) that night. "
           "Her chapter book appears only in the Book Talk; every problem is about Bailey, her family, the dogs and the visit. " + PROMO),
}

L = {"student": "bailey", "n": 43, "title": "Showcase: My Plan for the Visit",
 "goal": "I can present my plan for Grandma and Grandpa's visit, explain one calculation and how I checked it, and use all four project tools on new problems.",
 "card": {"desc": f"<b>Showcase day</b>, in person. Bailey presents Planning Grandma and Grandpa's Visit, the cover and all four pages, with a clear voice; she <b>explains one calculation and how she checked it</b> and answers one question (rubric out of 6). A mixed review follows on new problems from the four project weeks: two rows, estimate and check, a what-if on her ${BUDGET} budget, and writing to inform from two sources. Then she meets her spring break project, the <b>Spring Field Guide</b>, where she is the <b>Editor</b>. Workshop: 8 review spelling words. Seven new words, including <b>feedback</b> and <b>observe</b>."},
 "win": "You presented a whole plan and proved every number. That is what an expert sounds like!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Thursday night: do the <a href=\"lesson-43.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90. Then do the <a href=\"practice-42.html\">Lesson 42 Practice</a>.",
  "Friday: print the <a href=\"packet-42.html\">Lesson 42 Packet</a> and do both pages.",
  "Friday: print your Spring Field Guide worksheets (the <b>Print the worksheets</b> button on the project page).",
  "Spring break is March 13–21. Do your Spring Field Guide a little each day and read 15 minutes a day.",
  "Lesson 44 is <b>Monday, March 22, on Zoom</b>. Have your Field Guide next to you.",
 ],
 "also": []}
if __name__ == "__main__": save(L, PROMO)
