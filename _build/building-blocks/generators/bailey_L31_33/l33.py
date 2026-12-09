from lib import *
import l32  # registers the Lesson 31 and 32 problems, so nothing is repeated

V_ = [
 {"word": "headcount", "pos": "noun", "emoji": "🙋", "meaning": "The number of people who will be at an event.", "example": "The <b>headcount</b> for the welcome dinner is 14."},
 {"word": "heading", "pos": "noun", "emoji": "🔠", "meaning": "A short title at the top of a page or a part of a page. It tells what that part is about.", "example": "The <b>heading</b> of your first plan page is <i>The Welcome Dinner</i>."},
 {"word": "deduct", "pos": "verb", "emoji": "➖", "meaning": "To take an amount away from a total.", "example": "<b>Deduct</b> the cost of Friday from the $900 budget."},
 {"word": "unspent", "pos": "adjective", "emoji": "💰", "meaning": "Not used yet; still there to spend.", "example": "After Friday is paid for, $522 of the budget is still <b>unspent</b>."},
 {"word": "hospitality", "pos": "noun", "emoji": "🤝", "meaning": "A warm, friendly welcome for guests.", "example": "A welcome dinner is one way to show <b>hospitality</b>."},
 {"word": "lavish", "pos": "adjective", "emoji": "✨", "meaning": "Much richer or fancier than you need.", "example": "Steak for 14 guests would be <b>lavish</b>, so the family picked a simpler plate."},
 {"word": "edit", "pos": "verb", "emoji": "🔎", "meaning": "To read your own writing again, slowly, and fix what is wrong or unclear.", "example": "<b>Edit</b> your page before you read it out loud."},
]
SHORT = [("headcount", "the number of people at an event"), ("heading", "a short title at the top of a page"),
         ("deduct", "to take an amount away from a total"), ("unspent", "not used yet; still there to spend"),
         ("hospitality", "a warm, friendly welcome for guests"), ("lavish", "much richer or fancier than you need"),
         ("edit", "to read your writing again and fix it")]

REVIEW = ("<b>A customer review of Rosa's Kitchen</b> (Mom found it online and printed it for your folder)<br>"
          "★★★★★ from Mrs. Diaz, a neighbor<br>"
          "(1) Rosa's Kitchen cooked for my son's graduation party last month. "
          "(2) We had 36 guests, and every guest got the Family Dinner plate at $23. "
          "(3) Because we ordered early, the forks and napkins came free. "
          "(4) When the food arrived, it was still hot. "
          "(5) The cupcakes were the <b>happiest</b> surprise: we bought 3 boxes of 12, and not one cupcake was left. "
          "(6) I would order from Rosa's Kitchen again.")
SLIP = ("<b>Order slip from Rosa's Kitchen</b> (it came by email)<br>"
        "(1) Order for Friday evening: 14 Family Dinner plates at $23 a plate. "
        "(2) Plates: $322. "
        "(3) Cupcakes: 2 boxes at $28 a box, $56. "
        "(4) Because you ordered one week early, forks and napkins are free. "
        "(5) Total for this order: $378. "
        "(6) When our driver arrives, please have the table ready.")
PAGE = ("<b>Page 1: The Welcome Dinner</b> &nbsp; by Bailey<br>"
        "<b>The facts:</b> when, where, the headcount, who cooks, the price of one plate<br>"
        "<b>The dinner:</b> 23 × 14 in two rows, and a four-box check<br>"
        "<b>The cupcakes:</b> how many boxes, and what they cost<br>"
        "<b>Friday's total</b> &nbsp;·&nbsp; <b>What is left</b> of the $900 budget<br>"
        "<b>My sentences</b> &nbsp;·&nbsp; <b>My picture</b>")

# ---- the real numbers of Page 1 (all from the fixed project facts) ----
use(PLATE, GUESTS, "L33 page")
o, t, r1, r2, p = parts(PLATE, GUESTS)
assert (r1, r2, p) == (92, 230, 322) and p == DINNER
assert 20 * 10 + 3 * 10 + 20 * 4 + 3 * 4 == DINNER
assert BOX < GUESTS <= 2 * BOX and CUP_BOXES == 2 and CUPCAKES == 56
EXTRA = CUP_BOXES * BOX - GUESTS; assert EXTRA == 10
assert FRIDAY == 378 and LEFT == 522
diaz = use(23, 36, "L33 review"); assert diaz == 828 and 6 * 23 == 138 and 30 * 23 == 690
use(36, 27, "L33 model"); assert 7 * 36 == 252 and 20 * 36 == 720 and 36 * 27 == 972 and 600 + 120 + 210 + 42 == 972
use(45, 17, "L33 review tap"); assert 45 * 17 == 765 and 40 * 10 == 400 and 5 * 10 == 50 and 40 * 7 == 280 and 5 * 7 == 35
whatif = use(29, 14, "L33 slip"); assert whatif == 406

teach = [
 {"type": "hello", "title": "Make It: The Welcome Dinner",
  "text": "On Thursday you learned the two rows. On Monday you carried, crossed out and checked. Today you <b>use</b> it for real: you calculate what the welcome dinner costs and you <b>make Page 1</b> of your plan for Grandma and Grandpa's visit.",
  "visual": {"kind": "emoji", "text": "🍽️🧁📄"},
  "notes": {"do": "Set out on the table: plain paper (two sheets, in case she wants to start over), lined paper for scratch work, a pencil, colored pencils, and her project folder (bring a spare folder and a fresh copy of the planning facts in case hers stayed home; the facts are also on Class slide 11). Her 8 spelling cards stay face down. Nothing has to be printed for today. Open the Class lesson; today is in person, so she taps and types her own answers.",
            "say": "\"Make-it day. The math is the same as Thursday and Monday. The difference: today the answer goes on a page that Mom and Dad will read.\"",
            "ask": "\"How did Monday night's Show What You Know go?\" Then: \"What is the first thing you write in the second row?\" (Check her Lesson 32 score before class.)",
            "listen": "\"A zero, because I am multiplying by tens.\""}},
 {"type": "talk", "kick": "Book Talk", "title": "A welcome", "text": "Think about your chapter book.",
  "prompts": ["Tell the most important thing that happened in the part you read since Monday.",
              "Has anyone in your book welcomed a visitor, or arrived somewhere new? Was it a warm welcome? How could you tell?",
              "Finish this sentence about your book: <i>When … arrived, …</i>"],
  "starters": ["Since Monday, the most important thing was …", "… was welcomed by … I could tell because …", "When … arrived, the others …"],
  "notes": {"do": "5 minutes. She holds her book. " + BOOK + " Write her <i>When</i> sentence on paper exactly as she says it and keep it for Class slide 5.",
            "ask": "\"What makes a welcome feel warm? What will your family do on Friday evening?\"",
            "listen": "A real moment from her own reading and one clue from the text. Name it for her: \"A warm welcome for guests is called <i>hospitality</i>. That is one of today's words.\" Do not correct plot details; these are open questions about whatever book she is in now."}},
 {"type": "recall", "kick": "Warm-up", "title": "Remember?",
  "items": [F("<b>6 × 8</b> = ____", ["48"], "6 × 8 = <b>48</b>. Think 5 × 8 = 40, plus one more 8.", "Use × 5 plus one more group: 40 + 8."),
            Q0(35, 40, "L33 warm"),
            F("<b>3,200 ÷ 8</b> = ____", ["400"], "32 hundreds ÷ 8 = 4 hundreds = <b>400</b>. Check: 400 × 8 = 3,200.", "Think of 3,200 as 32 hundreds.")],
  "notes": {"do": "She types her own answers. The last one is from the unit before this one: one problem only, to keep it alive.",
            "ask": "\"35 × 40: one row or two? Why?\"",
            "listen": "48; 1,400 (one row: zero first, then 4 × 35 = 140); 400."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spelling check",
  "text": "Cards face down. Listen to the word, read the clue, and type the word. This is this week's spelling check.",
  "items": [SW("carried", "Dad ____ two extra chairs in from the garage.", show_parts=False),
            SW("tried", "Bailey ____ three colors before she picked one for her heading.", show_parts=False),
            SW("happiest", "The ____ part of the weekend will be when the car pulls in.", show_parts=False),
            SW("families", "The welcome dinner brings three ____ to one table.", show_parts=False),
            SW("easier", "Planning is ____ when every price is written down.", show_parts=False),
            SW("replied", "Rosa's Kitchen ____ to Mom's order the same day.", show_parts=False),
            SW("studying", "Mom is ____ the order slip to be sure it is right.", show_parts=False),
            SW("enjoyed", "Last year the neighbors ____ Grandma's cookies.", show_parts=False)],
  "notes": {"do": "This is the week's spelling check, typed by her. Say each word once, clearly, then let her read the clue and type. Do not help. Write down which words she gets on the first try: that is her score out of 8.",
            "say": "\"Eight words. Find the letter before the y in your head, decide, then type.\"",
            "listen": "First-try score out of 8 (write it in the Weekly Score Log). For any miss, after all eight she flips the card, names the letter before the y, and types it again."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Sentence builder: reason or time?",
  "text": "<b>Because</b> gives the reason. <b>When</b> gives the time. If that part comes <b>first</b>, a <b>comma</b> comes after it. Today you will write one of each on your plan page.",
  "items": [
   M("Which word fits best?<br><i>____ cupcakes come 12 to a box, one box is not enough for 14 guests.</i>", ["When", "Because", "Although"], 1,
     "The first part is the reason that one box is not enough. <b>Because</b> gives the reason.",
     ["<i>When</i> gives a time. Cupcakes come 12 to a box all the time; that is a reason, not a time.", None, "<i>Although</i> shows a surprise. It is no surprise that 12 is not enough for 14."]),
   F("<i>____ the plates are cleared, we will bring out the cupcakes.</i><br>Type the word that tells the <b>time</b>: because or when?", ["when", "after", "once"],
     "<b>When</b> tells the time: the cupcakes come out at the moment the plates are cleared.", "One word gives a reason. The other tells at what time. Which one fits here?", "It starts with <b>wh</b>."),
  ],
  "notes": {"do": "Then she checks the comma in her <i>When</i> sentence from the Book Talk. Keep that paper: she may use the same pattern on her page.",
            "ask": "\"Is the first part a reason or a time? Where does it end?\"",
            "listen": "Because = reason; when = time. Comma after the whole first part, and a complete sentence after it."}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Tap each card to flip it. Read it out loud. Then use the word in your own sentence.", "words": V_,
  "notes": {"do": "She taps one card at a time, reads it and makes her own sentence.",
            "say": "\"Headcount, deduct and unspent are planner words: they go on your page today. Heading and edit are writer words: you need them to make the page.\"",
            "ask": "\"What is the headcount for the Saturday outing?\" (6.) \"If you deduct $100 from $900, how much is still unspent?\" ($800.) \"Which plate on the menu was lavish?\"",
            "listen": "6 people; $800; the Grill plate. If she mixes up the budget and the unspent money: the budget is what you start with; the unspent money is what is left after you pay."}},
 {"type": "learn", "kick": "Quick review", "title": "Two rows, then a four-box check",
  "text": "A planner does the math the fast way, then proves it another way. Here is <b>36 × 27</b>.",
  "visual": VV(36, 27, stage="all"),
  "steps": [{"text": "<b>Ones row:</b> " + ones_talk(36, 7) + " The row is <b>252</b>. Cross out the small 4."},
            {"text": "<b>Zero first.</b> Then the <b>tens row:</b> 2 × 6 = 12: write 2, carry 1. 2 × 3 = 6, plus the 1 you carried = 7. The row is <b>720</b>."},
            {"text": "<b>Tally:</b> 252 + 720 = <b>972</b>."},
            {"text": "<b>Check with four boxes:</b> 600 + 120 + 210 + 42 = 972 ✔ Two ways, one answer.", "visual": BOX4(36, 27)}],
  "tip": "The two rows are fast. The four boxes are the proof.",
  "notes": {"do": "She reads each row out loud and says what it stands for. On the last step she points to the two boxes that make up the ones row and the two that make up the tens row.",
            "ask": "\"Which two boxes add up to 252? Which two add up to 720?\"",
            "listen": "210 + 42 = 252 (the × 7 row) and 600 + 120 = 720 (the × 20 row). She will use this same check on her page."}},
 {"type": "tap", "kick": "Quick review", "title": "Warm up your rows", "text": "Work on your lined paper. Then type.",
  "items": [
   Q(45, 17, "L33 review tap", hint=False),
   F("Check <b>45 × 17</b> with four boxes. Three of the boxes are 400, 50 and 280. What is the fourth box? ____", ["35"],
     "The four boxes are 40 × 10 = 400, 5 × 10 = 50, 40 × 7 = 280 and 5 × 7 = <b>35</b>. 400 + 50 + 280 + 35 = 765 ✔", "Break 45 into 40 + 5 and 17 into 10 + 7. Which pair has not been multiplied yet?", "5 × 7 = ?"),
   QDIAG("Nora", 64, 13, "zero", (3, 1, 0, 2), "L33 review tap", visual=True),
  ],
  "notes": {"do": "She types her own answers. For the second item she draws the four boxes quickly on her scratch paper.",
            "ask": "On Nora's work: \"How can you tell without multiplying anything?\"",
            "listen": "765 (rows 315 and 450); 35; the 0 is missing (the second row should be 640, and the answer 832). \"The second row has to end in 0.\""}},
 {"type": "learn", "kick": "Real-world reading", "title": "A customer review of Rosa's Kitchen",
  "text": "Before a planner spends money, she checks what other customers say. Read the review out loud. Watch the numbers.",
  "visual": P(REVIEW),
  "steps": [{"text": "First, the big picture: what does Mrs. Diaz <b>mostly</b> want you to know?"},
            {"text": "Rosa's Kitchen did a good job for her party, and she would order again."}],
  "notes": {"do": "She reads all six sentences out loud once. Do not work out any number yet.",
            "ask": "\"What does Mrs. Diaz mostly want you to know? Which spelling word did you see? Which sentence starts with <i>Because</i>? Which one starts with <i>When</i>?\"",
            "listen": "The food and the service were good. <i>Happiest</i>. Sentence 3 (Because) and sentence 4 (When). If she says \"five stars\", ask which sentences back that up (4, 5 and 6)."}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with the sentence",
  "text": "Answer. Then prove it with a sentence from the review.",
  "items": passage_items([
   F("How many dollars did Mrs. Diaz pay for the plates? Work in two rows: 23 × 36. ____", N(diaz, "828 dollars"), why(23, 36), "$23 a plate, 36 guests. Ones row: 6 × 23. Then zero first, and the tens row.", "The ones row is 6 × 23 = 138."),
   M("Which sentence <b>proves</b> which two numbers to multiply?",
     ["(1) Rosa's Kitchen cooked for my son's graduation party last month.", "(3) Because we ordered early, the forks and napkins came free.", "(5) The cupcakes were the happiest surprise: we bought 3 boxes of 12, and not one cupcake was left.", "(2) We had 36 guests, and every guest got the Family Dinner plate at $23."], 3,
     "Sentence 2 gives the 36 guests and the $23 for each plate. One plate for each guest: multiply.",
     ["Sentence 1 tells what the party was for. It has no prices.", "Sentence 3 is about forks and napkins.", "Sentence 5 is about cupcakes, not plates.", None]),
   F("How many cupcakes did Mrs. Diaz buy? ____", ["36", "36 cupcakes"], "Sentence 5 says 3 boxes of 12. 3 × 12 = <b>36</b>: one for each of her 36 guests.", "Find the sentence about cupcakes. How many boxes? How many in a box?"),
   M("Which sentence <b>proves</b> that ordering early saves money?",
     ["(3) Because we ordered early, the forks and napkins came free.", "(4) When the food arrived, it was still hot.", "(2) We had 36 guests, and every guest got the Family Dinner plate at $23.", "(6) I would order from Rosa's Kitchen again."], 0,
     "Sentence 3 says the forks and napkins came free because they ordered early.",
     [None, "Sentence 4 is about how hot the food was.", "Sentence 2 gives the price of the plates, not a way to save.", "Sentence 6 tells what she would do next time."]),
   M("Your dinner has 14 guests. Which sentence tells you that <b>one</b> box of cupcakes will not be enough for you?",
     ["(2) We had 36 guests, and every guest got the Family Dinner plate at $23.", "(4) When the food arrived, it was still hot.", "(5) The cupcakes were the happiest surprise: we bought 3 boxes of 12, and not one cupcake was left.", "(6) I would order from Rosa's Kitchen again."], 2,
     "Sentence 5 says a box holds 12 cupcakes. 12 is less than 14, so one box is not enough.",
     ["Sentence 2 is about plates, not cupcakes.", "Sentence 4 is about how hot the food was.", None, "Sentence 6 has no numbers in it."]),
  ], REVIEW),
  "notes": {"do": "She works 23 × 36 on her lined paper in two rows and reads the proof sentence out loud each time, with a finger on the numbers in it.",
            "ask": "\"Mrs. Diaz had 36 guests and bought 36 cupcakes. You have 14 guests. Hold that thought for your page.\"",
            "listen": "$828 (rows 138 and 690) and 36 cupcakes. She points to a sentence in the review as the proof; the arithmetic is the check."}},
 {"type": "learn", "kick": "Make it · Step 1", "title": "Set up Page 1",
  "text": "Take a sheet of plain paper. Turn it the tall way. This is what goes on it.",
  "visual": P(PAGE),
  "steps": [{"text": "At the top, write the <b>heading</b> in big letters: <b>Page 1: The Welcome Dinner</b>. Write your name next to it."},
            {"text": "Under it, write <b>The facts</b>: Friday evening · at home · headcount 14 · cooked by Rosa's Kitchen · Family Dinner plate, $23 a plate."},
            {"text": "Leave room for the rest. Write the small headings down the page: <b>The dinner</b>, <b>The cupcakes</b>, <b>Friday's total</b>, <b>What is left</b>, <b>My sentences</b>, <b>My picture</b>."},
            {"text": "Fixed facts you need today: <b>14 guests</b>. <b>$23 a plate</b>. Cupcakes come <b>12 to a box</b> at <b>$28 a box</b>. The budget is <b>$900</b>."}],
  "tip": "Do the math on scratch paper first if you like. Then copy it neatly, so it is legible on your page.",
  "notes": {"do": "Hands-on from here to the end. She sets up the page herself in pencil; colored pencils are for the heading, the two rows and the picture. If she has her planning facts sheet, she copies the facts from it; if not, they are on this slide.",
            "say": "\"This page is for Mom and Dad. They should be able to read it without you standing next to them.\"",
            "ask": "\"What is the headcount? Where did the $23 come from?\"",
            "listen": "14, and the Family Dinner plate on the Rosa's Kitchen menu. Give her about four minutes for the heading and the facts; do not let the lettering eat the math time."}},
 {"type": "tap", "kick": "Make it · Step 2", "title": "The dinner: 23 × 14",
  "text": "Under <b>The dinner</b>, write 23 × 14 in vertical form. Solve it in two rows, in two colors. Next to it, draw four boxes and check. When it is on your page, type what you found.",
  "items": [
   F("The <b>ones row</b> of 23 × 14 is ____.", ["92"], "The ones row is 4 × 23. " + ones_talk(23, 4) + " The row is <b>92</b>.", "The ones digit of 14 is 4. Multiply 4 × 23.", "4 × 3 = 12: write 2, carry 1."),
   F("The <b>tens row</b> of 23 × 14 is ____.", ["230"], "The 1 in 14 is 1 ten. Zero first, then 1 × 23 = 23. The row is <b>230</b>.", "Zero first. Then multiply 1 × 23.", "10 × 23 = ?"),
   F("The welcome dinner plates cost ____ dollars.", [str(DINNER), "322 dollars"], "92 + 230 = <b>322</b>. Check with four boxes: 200 + 30 + 80 + 12 = 322 ✔", "Tally your two rows: 92 + 230."),
  ],
  "notes": {"do": "She does this on the page itself (or on scratch paper first, then copies it). The two rows are in two colors, the small carried 1 is crossed out, and the four-box check sits next to the rows. Only then does she type.",
            "say": "\"This is the number you have been waiting for since Thursday.\" Praise each row out loud.",
            "ask": "\"Point to each row. What does it stand for?\" \"Thursday you compared plates: Pasta was $266 and Grill was $448. Does $322 make sense?\"",
            "listen": "\"92 is 4 plates. 230 is 10 plates.\" (Or: 4 × 23 and 10 × 23.) $322 sits between $266 and $448, as it should. If she stacked 14 over 23 instead, the rows are 42 and 280 and the product is the same; that is fine, and the typed answers on this slide are for 23 on top."}},
 {"type": "tap", "kick": "Make it · Step 3", "title": "The cupcakes",
  "text": "Cupcakes come <b>12 to a box</b> at <b>$28 a box</b>. Every one of the 14 guests should get a cupcake. Work it out under <b>The cupcakes</b> on your page.",
  "items": [
   M("How many boxes should you order?",
     ["1 box, because 12 is close to 14.", "14 boxes, one for each guest.", "2 boxes, because 1 box has only 12 cupcakes and you need 14.", "12 boxes, because cupcakes come 12 to a box."], 2,
     "1 box = 12 cupcakes: not enough for 14. 2 boxes = 24 cupcakes: enough. You cannot buy part of a box.",
     ["Close is not enough: two guests would get no cupcake.", "One box already holds 12 cupcakes. 14 boxes would be 168 cupcakes.", None, "12 is how many are in a box, not how many boxes you need."]),
   F("2 boxes at $28 a box cost ____ dollars.", [str(CUPCAKES), "56 dollars"], "2 × 28 = <b>56</b>. Double 28: 40 + 16.", "Two boxes: double $28."),
   F("With 2 boxes you have 24 cupcakes. After each of the 14 guests has one, how many cupcakes are left over? ____", [str(EXTRA), "10 cupcakes", "ten"], "24 − 14 = <b>10</b> cupcakes left over.", "2 boxes hold 24. Take away the 14 that the guests eat."),
  ],
  "notes": {"do": "On her page she writes: 1 box = 12, not enough; 2 boxes = 24; 2 × $28 = $56; 10 extra cupcakes.",
            "ask": "\"Why can you not buy just 14 cupcakes?\" \"What could the family do with the 10 extra?\"",
            "listen": "\"They only come in boxes of 12.\" Any friendly idea for the extras (seconds, breakfast, the neighbors). In two weeks she will meet this again as a division problem with a remainder; today she only needs to see that 12 is not enough and 24 is."}},
 {"type": "tap", "kick": "Make it · Step 4", "title": "Friday's total and what is left",
  "text": "Now the planner's last two lines. Write them on your page under <b>Friday's total</b> and <b>What is left</b>.",
  "items": [
   F("Friday's total: <b>$322 + $56</b> = ____ dollars", [str(FRIDAY), "378 dollars"], "322 + 56 = <b>378</b>. The plates and the cupcakes together cost $378.", "Add the plates and the cupcakes. Line up the ones and the tens."),
   F("Deduct Friday from the budget: <b>$900 − $378</b> = ____ dollars", [str(LEFT), "522 dollars"], "900 − 378 = <b>522</b>. Check by adding back: 522 + 378 = 900.", "Subtract 378 from 900. You will need to regroup across the zeros.", "Check by adding: your answer + 378 should be 900."),
   M("$522 is still unspent. What does that tell Mom and Dad?",
     ["Friday cost $522.", "The family has $522 left for Saturday and Sunday.", "The family has spent the whole budget.", "The dinner costs $900."], 1,
     "The unspent money is what is left: $900 − $378 = $522 for the Saturday outing and the Sunday gift.",
     ["Friday cost $378. The $522 is what is left.", None, "Only $378 of the $900 is spent so far.", "$900 is the budget for the whole weekend, not the price of the dinner."]),
  ],
  "notes": {"do": "She writes both number sentences on the page with dollar signs and labels: Friday's total $378; left of the budget $522.",
            "ask": "\"How do you know 522 is right without subtracting again?\"",
            "listen": "\"522 + 378 = 900.\" If the subtraction across zeros goes wrong, have her count up instead: 378 to 400 is 22, 400 to 900 is 500, so 522."}},
 {"type": "talk", "kick": "Make it · Step 5", "title": "Write it, draw it, edit it", "text": "Numbers alone are not a plan. Now tell Mom and Dad what the numbers mean.",
  "prompts": ["Under <b>My sentences</b>, write three complete sentences. One tells what Friday costs and how you know. One starts with <b>Because</b>. One starts with <b>When</b>.",
              "Under <b>My picture</b>, draw the dinner table, a plate or the cupcakes. Give your picture a label.",
              "<b>Edit.</b> Capital letters? End marks? A comma after the <i>Because</i> part and after the <i>When</i> part? Does every number match your math?"],
  "starters": ["Friday costs $… because the plates cost $… and the cupcakes cost $…", "Because one box holds only 12 cupcakes, …", "When Grandma and Grandpa arrive on Friday evening, …"],
  "notes": {"do": "7 minutes. She writes the three sentences in pencil, then draws. Do not dictate; point to a starter only if she is stuck. She edits with a finger under each word and fixes what she finds herself.",
            "say": "\"A planner writes so that someone else can follow the plan without asking.\"",
            "ask": "\"Read me your <i>Because</i> sentence. Where is the comma? Is the second part a whole sentence?\"",
            "listen": "Three complete sentences with numbers that match the page, for example: \"Friday costs $378 because the plates cost $322 and the cupcakes cost $56. Because one box holds only 12 cupcakes, we need 2 boxes. When Grandma and Grandpa arrive on Friday evening, dinner will be ready.\" If time is short, the picture can be finished at home; the sentences cannot."}},
 {"type": "talk", "kick": "Make it · Share", "title": "Read your page out loud", "text": "Your page is done. Now present it, the way you will for Mom and Dad in a few weeks.",
  "prompts": ["Stand up and read your whole page to Jonathan in a clear voice, heading first.",
              "Explain the dinner: point to each row of 23 × 14 and say what it stands for. Say why the second row starts with a zero.",
              "Answer one question from Jonathan about your page."],
  "starters": ["Page 1: The Welcome Dinner. The headcount is …", "This row is … This row is … The zero is there because …", "I know that because …"],
  "notes": {"do": "5 minutes. She reads the whole page out loud. Then ask ONE question, for example: \"What if two guests could not come? What would change on this page?\" Score the page with the one-minute rubric in the teacher notes while she talks, and tell her one thing that is strong and one thing to fix. The page goes into her project folder.",
            "say": "\"That is a real plan page. Mom and Dad could order the dinner from it.\"",
            "ask": "\"Why did you need 2 boxes of cupcakes? What is the unspent $522 for?\"",
            "listen": "She explains instead of only reading: 92 is 4 plates, 230 is 10 plates, the zero is there because the 1 means ten. For the two-guests question: 12 plates, and now one box of cupcakes would be enough. She does not need to work out the new cost."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan before Thursday",
  "text": "Page 1 is made: <b>the dinner, the cupcakes, Friday's total and what is left of the budget.</b> Next is <b>Lesson 34</b>, on Thursday, in person.",
  "steps": [{"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and 10 minutes of reading."},
            {"text": "<b>Tonight, from Monday's list:</b> page 2 of the Lesson 31 Packet."},
            {"text": "<b>Wednesday, from Monday's list:</b> the Lesson 32 Practice, the Lesson 32 Packet and Pathways Week 6 Math."},
            {"text": "<b>After Thursday:</b> the Lesson 33 Practice and Packet will be on your next list."}],
  "tip": "Page 1 lives in your project folder. The folder comes to every in-person lesson.",
  "notes": {"do": "Open the course page and go through the Lesson 33 task list with her (and with Tia if she is there). Remind her that Monday's list is still open: page 2 of the Lesson 31 Packet tonight, and the Lesson 32 Practice, the Lesson 32 Packet and Pathways Week 6 Math on Wednesday. Page 1 goes in the project folder, and the folder goes home with her.",
            "say": "\"On Thursday you were learning two rows. Today you used them to plan a real dinner. Next week: the Saturday outing.\"",
            "ask": "\"What does Friday cost? How much of the budget is still unspent?\""}},
]

after = [
 {"type": "hello", "title": "On Your Own: The Welcome Dinner",
  "text": "In class you made Page 1 of your plan. Now show the week's skill on your own: two-digit times two-digit, the standard way. Have lined paper and a pencil ready. It takes about 25 minutes and ends with <b>Show What You Know</b>.",
  "visual": {"kind": "emoji", "text": "🍽️✖️"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone", "text": "Find someone at home, or sit down with River and Cam. Say it out loud before you go on.",
  "prompts": ["Tell them what the welcome dinner costs and how you found it. Say both rows of 23 × 14.",
              "Ask them: “Cupcakes come 12 to a box. How many boxes for 14 guests?” Tell them if they are right, and why.",
              "Use the word <b>unspent</b> in a sentence about the $900 budget."],
  "starters": ["The plates cost $… The ones row was … and the tens row was …", "You need … boxes because …", "After Friday, the unspent money is …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": V_},
 {"type": "learn", "kick": "Remember", "title": "Page 1 in four lines",
  "text": "This is the math on your first plan page. Read each line and say what it means.",
  "visual": VV(PLATE, GUESTS, stage="all"),
  "steps": [{"text": "<b>The dinner:</b> 23 × 14. Ones row 92, tens row 230. 92 + 230 = <b>$322</b>."},
            {"text": "<b>The cupcakes:</b> 1 box of 12 is not enough for 14 guests, so 2 boxes. 2 × 28 = <b>$56</b>."},
            {"text": "<b>Friday's total:</b> 322 + 56 = <b>$378</b>."},
            {"text": "<b>What is left:</b> 900 − 378 = <b>$522</b> still unspent for Saturday and Sunday."}],
  "tip": "Ones row, zero, tens row, tally. Then check."},
 {"type": "order", "kick": "Put in order", "title": "The planner's steps for Friday",
  "text": "Put the planner's steps in order.",
  "steps": ["Find the headcount and the price of one plate: 14 guests, $23 a plate.",
            "Multiply in two rows: 23 × 14 = 322.",
            "Check the product with four boxes: 200 + 30 + 80 + 12 = 322.",
            "Find the cupcakes: 2 boxes at $28 a box cost $56.",
            "Add for Friday's total: 322 + 56 = 378.",
            "Deduct Friday from the budget: 900 − 378 = 522."],
  "why": "Facts first, then multiply, check, add the cupcakes, total, and last what is left of the budget.",
  "hint": "You need the facts before you can multiply. You need Friday's total before you can find what is left."},
 {"type": "tap", "kick": "Reading proof", "title": "Read the order slip", "text": "Rosa's Kitchen sent an order slip. A planner checks it against her own page. Read it, answer, and find the line that proves it.",
  "items": passage_items([
   M("Which line <b>proves</b> that Rosa's Kitchen got the same cost for the plates as your Page 1?",
     ["(1) Order for Friday evening: 14 Family Dinner plates at $23 a plate.", "(2) Plates: $322.", "(4) Because you ordered one week early, forks and napkins are free.", "(5) Total for this order: $378."], 1,
     "Line 2 gives the cost of the plates: $322. That matches 23 × 14 on your page.",
     ["Line 1 gives the numbers to multiply, but not the product.", None, "Line 4 is about forks and napkins.", "Line 5 is the total with the cupcakes, not the plates alone."]),
   M("Zoe looks at the slip and says, “Line 2 is wrong. 14 × 23 is 70.” Her rows were 42 and 28. What did Zoe forget?",
     ["The 0 in the second row: it should be 280.", "To add a carried number in the ones row.", "To add the two rows.", "Nothing. 70 is correct."], 0,
     "With 14 on top, the ones row is 3 × 14 = 42 and the tens row is 20 × 14 = 280. 42 + 280 = 322. The slip is right.",
     [None, "3 × 14 = 42 is right. Look at the second row.", "She did add: 42 + 28 = 70. The trouble is in a row.", "Ten plates alone cost $230, so 14 plates cannot cost $70."]),
   F("What if the plate cost <b>$29</b> instead of $23? What would 14 plates cost? Work in two rows: 29 × 14. ____", N(whatif, "406 dollars"), why(29, 14), "Stack 29 over 14. Ones row: 4 × 29. Then zero first, and the tens row.", "The ones row is 4 × 29 = 116."),
   M("Which line <b>proves</b> that the family does not pay for napkins?",
     ["(3) Cupcakes: 2 boxes at $28 a box, $56.", "(5) Total for this order: $378.", "(6) When our driver arrives, please have the table ready.", "(4) Because you ordered one week early, forks and napkins are free."], 3,
     "Line 4 says forks and napkins are free, and gives the reason: the order came one week early.",
     ["Line 3 is about cupcakes.", "Line 5 gives the total. It does not mention napkins.", "Line 6 is about the driver.", None]),
  ], SLIP)},
 {"type": "tap", "kick": "Your turn", "title": "Mixed problems", "text": "Solve on paper. Decide first: one row or two? Then type the answer.",
  "items": [Q(62, 43, "L33 after"), Q(75, 18, "L33 after"), Q0(20, 86, "L33 after")]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Fix the spelling, build the sentence", "text": "Each spelling word has one mistake. Type it the right way.",
  "items": [SW("carried", fix=True), SW("happiest", fix=True), SW("studying", fix=True), SW("enjoyed", fix=True),
            M("Which sentence is written correctly?",
              ["Because the plates cost $322 the cupcakes fit in the budget.", "We need 2 boxes, because one box holds only 12 cupcakes.", "When the guests sit down, Dad will light the candles.", "When, the guests sit down Dad will light the candles."], 2,
              "The <i>when</i> part comes first, so a comma goes after it: after <i>down</i>.",
              ["The <i>because</i> part comes first, so it needs a comma after it.", "The <i>because</i> part comes last, so it does not need a comma.", None, "The comma goes after the whole <i>when</i> part, not after the word <i>when</i>."])]},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [F("Use long division: <b>1,236 ÷ 12</b> = ____", ["103"], "12 ÷ 12 = 1; 12 does not fit into 3, so write 0; 36 ÷ 12 = 3. <b>103</b>. Check: 103 × 12 = 1,236.", "Start with 12. Then bring down the 3: does 12 fit into 3?", "The middle digit is 0.", visual=LD("\n    _____\n12 ) 1236")),
            F("<b>52,000 ÷ 100</b> = ____", ["520"], "Each digit shifts two places to the right: <b>520</b>.", "÷ 100: each digit shifts two places to the right.")]},
]

set1 = [
 Q(34, 29, "L33 check1", hint=False),
 Q(86, 45, "L33 check1", hint=False),
 Q0(60, 29, "L33 check1"),
 QROWS(53, 18, 1),
 QFIX("Maya", 61, 24, "L33 check1"),
 QDIAG("Zoe", 49, 12, "carry", (2, 3, 1, 0), "L33 check1"),
 F("What if <b>26 guests</b> came to the welcome dinner? At <b>$23 a plate</b>, how many dollars would the plates cost? ____", N(use(23, 26, "L33 check1"), "598 dollars"),
   why(23, 26, short=True), "$23 for each of 26 guests: 23 × 26 in two rows."),
 M("<i>Email from Rosa's Kitchen: (1) Your order is 14 plates. (2) Each plate is $23. (3) Our driver will be there on Friday evening.</i><br>You say the plates cost $322. Which sentences <b>prove</b> it?",
   ["sentences 1 and 3", "sentences 2 and 3", "only sentence 2", "sentences 1 and 2"], 3,
   "Sentence 1 gives the 14 plates and sentence 2 gives the $23 for each. 23 × 14 = 322.",
   ["Sentence 3 tells when the driver comes. You need the price of a plate.", "Sentence 3 tells when the driver comes. You need the number of plates.", "One number cannot prove a product. You need the number of plates too.", None]),
 SW("replied", "Type the spelling word: <i>Mrs. Diaz ____ that her whole family will come.</i>", show_parts=False),
 M("The <b>unspent</b> money in a budget is ____.", ["the money you start with", "the price of one thing", "the money that has not been used yet", "the number of guests"], 2,
   "<i>Unspent</i> means not used yet; still there to spend.",
   ["That is the whole budget, before anything is paid.", "That is a price. Unspent money is what you still have.", None, "That is the headcount."]),
]
set2 = [
 Q(42, 36, "L33 check2", hint=False),
 Q(78, 53, "L33 check2", hint=False),
 Q0(40, 67, "L33 check2"),
 QROWS(37, 15, 3),
 QFIX("Lena", 72, 23, "L33 check2"),
 QDIAG("Nora", 56, 31, "zero", (1, 0, 3, 2), "L33 check2"),
 F("What if <b>35 players</b> went to mini-golf? At <b>$13 a player</b>, how many dollars would that cost? ____", N(use(13, 35, "L33 check2"), "455 dollars"),
   why(13, 35, short=True), "$13 for each of 35 players: 13 × 35 in two rows."),
 M("<i>Sign at the mini-golf window: (1) Each player pays $13. (2) Dad wants to beat his best score. (3) Today's birthday group has 24 players.</i><br>You say the birthday group pays $312. Which sentences <b>prove</b> it?",
   ["sentences 1 and 3", "sentences 1 and 2", "sentences 2 and 3", "only sentence 3"], 0,
   "Sentence 1 gives the $13 for each player and sentence 3 gives the 24 players. 13 × 24 = 312.",
   [None, "Sentence 2 is about Dad's score. You need the number of players.", "Sentence 2 is about Dad's score. You need the price for one player.", "One number cannot prove a product. You need the price for one player too."]),
 SW("easier", "Type the spelling word: <i>The second page of the plan will be ____ to make.</i>", show_parts=False),
 M("To <b>deduct</b> an amount is to ____.", ["take it away from a total", "add it to a total", "multiply it", "write it as a heading"], 0,
   "To <i>deduct</i> is to take an amount away from a total.",
   [None, "That is the opposite. Deducting makes the total smaller.", "Deducting is subtracting, not multiplying.", "A heading is a title. Deducting is math."]),
]
set3 = [
 Q(51, 29, "L33 check3", hint=False),
 Q(94, 37, "L33 check3", hint=False),
 Q0(80, 43, "L33 check3"),
 QROWS(64, 19, 0),
 QFIX("Zoe", 82, 21, "L33 check3"),
 QDIAG("Maya", 77, 14, 1068, (3, 2, 0, 1), "L33 check3"),
 F("What if <b>34 people</b> went to the science museum? At <b>$18 a ticket</b>, how many dollars would the tickets cost? ____", N(use(18, 34, "L33 check3"), "612 dollars"),
   why(18, 34, short=True), "$18 for each of 34 people: 18 × 34 in two rows."),
 M("<i>Note from Mom: (1) Grandpa loves the science museum. (2) A ticket costs $18. (3) A school group of 45 students is going on Saturday.</i><br>You say the school group pays $810. Which sentences <b>prove</b> it?",
   ["sentences 1 and 2", "sentences 2 and 3", "sentences 1 and 3", "only sentence 2"], 1,
   "Sentence 2 gives the $18 for each ticket and sentence 3 gives the 45 students. 18 × 45 = 810.",
   ["Sentence 1 has no number in it. You need the number of students.", None, "Sentence 1 has no number in it. You need the price of a ticket.", "One number cannot prove a product. You need the number of students too."]),
 SW("tried", "Type the spelling word: <i>Bailey ____ two ways and got the same answer.</i>", show_parts=False),
 M("Which word means <i>a warm, friendly welcome for guests</i>?", ["headcount", "heading", "edit", "hospitality"], 3,
   "<i>Hospitality</i> is a warm, friendly welcome for guests.",
   ["The headcount is the number of people.", "A heading is a short title.", "To edit is to fix your own writing.", None]),
]
for a_, b_, w_ in [(13, 24, "L33 check2 proof"), (18, 45, "L33 check3 proof")]: use(a_, b_, w_)
assert (13 * 24, 18 * 45, 77 * 14) == (312, 810, 1078)
after.append({"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]})

practice = {"intro": "Three tries on each one, but only your first try counts. Have lined paper and a pencil. Ones row, zero, tens row, tally. Then check.",
 "questions": [
  Q(39, 22, "L33 practice", hint=False),
  Q(67, 58, "L33 practice", hint=False),
  Q0(70, 35, "L33 practice"),
  QROW(46, 28, "ones", "L33 practice"),
  QZERO(46, 28, 3),
  QFIX("Nora", 44, 32, "L33 practice"),
  QDIAG("Lena", 68, 15, "carry", (1, 2, 0, 3), "L33 practice"),
  F("What if Rosa's Kitchen had an order for <b>19 boxes</b> of cupcakes? At <b>$28 a box</b>, how many dollars would the cupcakes cost? ____", N(use(28, 19, "L33 practice"), "532 dollars"),
    why(28, 19, short=True), "$28 for each of 19 boxes: 28 × 19 in two rows."),
  M("<i>Label on a cupcake case at Rosa's Kitchen: (1) Keep cool. (2) Every box holds 12 cupcakes. (3) This case holds 15 boxes.</i><br>You say the case holds 180 cupcakes. Which sentences <b>prove</b> it?",
    ["sentences 1 and 2", "sentences 1 and 3", "sentences 2 and 3", "only sentence 3"], 2,
    "Sentence 2 gives the 12 cupcakes in a box and sentence 3 gives the 15 boxes. 12 × 15 = 180.",
    ["Sentence 1 has no number in it. You need the number of boxes.", "Sentence 1 has no number in it. You need the cupcakes in each box.", None, "One number cannot prove a product. You need the cupcakes in each box too."]),
  SW("families", "Type the spelling word: <i>Both ____ brought a dish to share.</i>", show_parts=False),
  M("Before you read your page out loud, you <b>edit</b> it. What do you do?", ["Read it again slowly and fix what is wrong or unclear.", "Read it as fast as you can.", "Draw a picture on it.", "Add up the numbers one more time and nothing else."], 0,
    "To <i>edit</i> is to read your own writing again and fix what is wrong or unclear.",
    [None, "Fast reading skips right over mistakes.", "A picture is nice, but editing is about fixing the writing.", "Checking numbers is part of it, and so are spelling, capitals and commas."]),
 ]}
use(12, 15, "L33 practice proof")

CARD = ("<b>A thank-you card from Mrs. Diaz:</b> (1) Thank you for inviting us to dinner! "
        "(2) When my book club met, I ordered 18 Pasta plates at $19 each from Rosa's Kitchen. "
        "(3) Because the food was so good, I told my friends.")
right = ["a warm, friendly welcome for guests", "to take an amount away from a total", "the number of people at an event",
         "to read your writing again and fix it", "not used yet; still there to spend", "a short title at the top of a page",
         "much richer or fancier than you need"]
for a_, b_ in [(23, 17), (19, 18), (28, 24), (46, 30)]: use(a_, b_, "L33 packet")
assert 23 * 17 == 391 and 900 - 391 == 509
packet = {"title": "Make It: The Welcome Dinner", "pages": [
 [{"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.",
   "items": [{"type": "match", "text": "1. Match each word to its meaning.", "left": [w["word"] for w in V_], "right": right}]},
  {"title": "Part 2: Spelling", "directions": "Add a suffix. Watch the y.",
   "items": [{"type": "fill", "text": "2. Dad (carry) ___________ it. &nbsp;&nbsp; I (try) ___________ again. &nbsp;&nbsp; She (reply) ___________.", "lines": 0},
             {"type": "fill", "text": "3. the (happy) ___________ day &nbsp;&nbsp; an (easy) ___________ way &nbsp;&nbsp; two (family) ___________", "lines": 0},
             {"type": "fill", "text": "4. I am (study) ___________ it. &nbsp;&nbsp; We (enjoy) ___________ the dinner.", "lines": 0}]},
  {"title": "Part 3: What if 17 guests came?", "directions": "Fill in the blanks for 23 × 17.",
   "items": [{"type": "fill", "text": "5. Ones row: ________ &nbsp;&nbsp; Tens row: ________ &nbsp;&nbsp; Cost of the plates: $________.", "lines": 0},
             {"type": "fill", "text": "6. Deduct that from the budget: $900 − $________ = $________.", "lines": 0}]}],
 [{"title": "Part 4: Read and prove", "directions": CARD,
   "items": [{"type": "problem", "text": "7. How much did Mrs. Diaz pay for the Pasta plates? Show your two rows.", "lines": 1},
             {"type": "problem", "text": "8. Copy the sentence that tells why she told her friends.", "lines": 2}]},
  {"title": "Part 5: Plan it", "directions": "One row or two? Solve. Check problem 9 with four boxes.",
   "items": [{"type": "draw", "text": "9. 28 × 24", "height": 1.4},
             {"type": "draw", "text": "10. 46 × 30", "height": 1.4},
             {"type": "write", "text": "11. Write a sentence about the welcome dinner that starts with <b>Because</b> or <b>When</b>.", "lines": 2}]}],
]}
key = [
 {"item": "1", "answer": key_match(SHORT, right)},
 {"item": "2", "answer": "carried; tried; replied"},
 {"item": "3", "answer": "happiest; easier; families"},
 {"item": "4", "answer": "studying (keep the y before -ing); enjoyed (keep the y after a vowel)"},
 {"item": "5", "answer": f"{7 * 23}; {10 * 23}; ${23 * 17} ({7 * 23} + {10 * 23})"},
 {"item": "6", "answer": f"$900 − ${23 * 17} = ${900 - 23 * 17}"},
 {"item": "7", "answer": f"${19 * 18}. 19 × 18: ones row 8 × 19 = {8 * 19}; tens row 10 × 19 = 190; {8 * 19} + 190 = {19 * 18}."},
 {"item": "8", "answer": "Because the food was so good, I told my friends."},
 {"item": "9", "answer": f"{28 * 24} (two rows: ones row 4 × 28 = {4 * 28}; tens row 20 × 28 = {20 * 28}; {4 * 28} + {20 * 28} = {28 * 24}; four boxes: 400 + 160 + 80 + 32 = {28 * 24})"},
 {"item": "10", "answer": f"{c(46 * 30)} (one row: zero first, then 3 × 46 = {3 * 46})"},
 {"item": "11", "answer": "Answers vary. Examples: Because 14 guests are coming, we ordered 14 plates. When the plates are cleared, we will bring out the cupcakes. Check: comma after the first part, and the second part is a complete sentence."},
]
assert 400 + 160 + 80 + 32 == 28 * 24 == 672

RUBRIC = ("One-minute rubric for Page 1: The Welcome Dinner (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log):<br>"
          "1. <b>Math is right:</b> 23 × 14 = 322 in two rows with the zero (or 14 × 23 with rows 42 and 280), cupcakes 2 × $28 = $56, Friday's total $378, left of the budget $900 − $378 = $522.<br>"
          "2. <b>Sentences are complete:</b> three sentences, each with a capital letter and an end mark, a comma after the <i>Because</i> part and after the <i>When</i> part, and numbers that match her math.<br>"
          "3. <b>She can explain it:</b> she points to each row and says what it stands for, says why the second row starts with a zero, and tells why she needs 2 boxes of cupcakes.<br>")
teacher = {
 "objective": "Bailey uses the week's skill for real: she multiplies 23 × 14 with the standard algorithm to find the cost of the welcome dinner ($322), checks it with the area model, decides how many boxes of cupcakes 14 guests need (2 boxes, $56), finds Friday's total ($378) and what is left of the $900 budget ($522), and makes Page 1 of her plan, The Welcome Dinner, on plain paper. She writes three complete sentences (one with <b>because</b>, one with <b>when</b>), edits them, and reads her page out loud. In a real-world text (a customer review of Rosa's Kitchen) she picks the sentence that proves her answer. Workshop: the week's spelling check (8 typed y-to-i words).",
 "materials": [
  "The <b>Class lesson</b> on a laptop or tablet (teacher code 9110); she taps and types her own answers",
  "Plain paper for Page 1 (bring two sheets) and lined paper for scratch work. Nothing has to be printed for today",
  "A pencil and colored pencils (two colors for the two rows, more for the heading and the picture)",
  "Her project folder. It comes to every in-person lesson; bring a spare folder in case hers stayed home. Page 1 goes into it today, and it goes home with her",
  "Her 8 spelling cards from Lesson 31 (face down during the check)",
  "Her chapter book. " + BOOK,
  "The Lesson 33 Packet is NOT on today's list: the Lesson 33 Practice and Packet go on the Lesson 34 list (Thursday). The family prints packets at home",
 ],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Plain paper, lined paper, pencils and her project folder on the table; spelling cards face down. Quick check: what is the first thing you write in the second row?"},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. The most important event since Monday; a welcome or an arrival in her book; her own <i>When</i> sentence (write it down for slide 5)."},
  {"time": "0:07–0:09", "block": "Warm-up", "do": "Class slide 3. Check her Lesson 32 score first. 6 × 8, 35 × 40 and 3,200 ÷ 8. She types her own answers."},
  {"time": "0:09–0:17", "block": "Word and Sentence Workshop: spelling check", "do": "Class slides 4–5. The 8 spelling words, typed by her; write down her first-try score out of 8. Then because (reason) or when (time)."},
  {"time": "0:17–0:20", "block": "Word Power", "do": "Class slide 6. She reads each card and makes her own sentence; headcount, deduct and unspent are the planner words for her page."},
  {"time": "0:20–0:25", "block": "Quick review of the week's skill", "do": "Class slides 7–8. 36 × 27 in two rows with a four-box check; then 45 × 17, its missing box, and Nora's missing zero."},
  {"time": "0:25–0:31", "block": "A customer review (reading proof)", "do": "Class slides 9–10. Main idea first; Mrs. Diaz's plates ($828) and cupcakes (36), each proved with a sentence; why one box will not be enough for 14 guests."},
  {"time": "0:31–0:35", "block": "Make it, step 1: set up the page (hands-on)", "do": "Class slide 11. Plain paper, tall way: the heading, her name, the facts, and the small headings down the page."},
  {"time": "0:35–0:42", "block": "Make it, step 2: the dinner (hands-on)", "do": "Class slide 12. 23 × 14 on her page in two rows and two colors, with a four-box check: $322. She types the rows and the product."},
  {"time": "0:42–0:47", "block": "Make it, steps 3 and 4: cupcakes, total, what is left (hands-on)", "do": "Class slides 13–14. 2 boxes, $56, 10 extra cupcakes; Friday's total $378; $522 left of the budget, checked by adding back."},
  {"time": "0:47–0:54", "block": "Make it, step 5: write, draw, edit (hands-on)", "do": "Class slide 15. Three complete sentences (one with Because, one with When), a labeled picture, then she edits her page."},
  {"time": "0:54–0:59", "block": "Read the page out loud", "do": "Class slide 16. She presents Page 1, explains the two rows, and answers one question. Score it with the one-minute rubric. The page goes in her folder."},
  {"time": "0:59–1:00", "block": "Wrap-up", "do": "Class slide 17. Course page: tonight the After-class lesson and 10 minutes of reading; Wednesday is for Monday's list. Lesson 34 is Thursday, in person; the folder comes with her."},
 ],
 "watch": [
  "Leaving out the zero on the real page (23 × 14 = 92 + 23 = 115). Ask: \"Would 14 dinners cost less than 10 dinners? What do 10 dinners cost?\"",
  "Forgetting the carried 1 in the ones row (4 × 23 = 82). Have her touch the small 1 and say what it is waiting for.",
  "Buying 1 box of cupcakes because 12 is close to 14, or 14 boxes. Ask: \"Does every guest get one? How many cupcakes is that?\"",
  "Subtracting across zeros (900 − 378 = 678 or 532). Have her check by adding back, or count up from 378 to 900.",
  "Mixing up what is spent and what is left. Friday's total is what is spent ($378); the unspent money is what is left ($522).",
  "Spending the math time on lettering. Heading and facts in four minutes; decorations can wait for the end or for home.",
  "Sentences that are only numbers, or a <i>Because</i> part left alone as a sentence. Ask: \"Because of that, what happens?\"",
  "Spelling check: do not help during the eight words. Afterward, for a miss, she names the letter before the y and decides.",
  "Reading the page without explaining it. Ask: \"What does this row stand for?\" and wait.",
 ],
 "packet_key": key,
 "notes": "This is a Make it lesson: the product is <b>Page 1: The Welcome Dinner</b> of her plan for Grandma and Grandpa's visit, made in class on plain paper (Class slides 11–16). On the page: the heading and her name; the facts (Friday evening, at home, headcount 14, Rosa's Kitchen, $23 a plate); 23 × 14 in two rows with a four-box check; the cupcakes; Friday's total; what is left of the budget; three sentences; a labeled picture.<br>"
          + RUBRIC +
          "Tell her one strong thing and one thing to fix; if a line scores 0 or 1, fix it in the first minutes of Lesson 34. The page goes in her project folder; the folder goes home with her and comes back to every in-person lesson. Fixed project facts used today: 14 guests, $23 a plate from Rosa's Kitchen, cupcakes 12 to a box at $28 a box, a $900 budget; they give $322 for the plates, 2 boxes of cupcakes for $56 (one box of 12 is not enough for 14), $378 for Friday and $522 left of the budget. Later project weeks build on these numbers, so do not change them. The cupcake boxes are found by simple reasoning today (12 is not enough, 24 is); the division with a remainder comes in the third project week. Bailey takes Show What You Know on her own tonight at the end of the After-class lesson; it is on the week's skill, two-digit times two-digit the standard way. Check her Formspree score before Thursday. If she scores under 90, open Lesson 34 (Thursday, in person) with 8 minutes on whichever part slipped most (the zero, a carried number, or a factor that ends in 0), using the order slip from tonight's lesson; then she retakes Show What You Know (a brand-new question set). The spelling check for the week is inside today's class lesson (Class slide 4, typed by her, no parent involved): record her first-try score out of 8 in the Weekly Score Log, and carry any missed word into the next spelling list. Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. This list has no linked lesson: tonight she also has page 2 of the Lesson 31 Packet from Monday's list, and Wednesday has the Lesson 32 Practice, the Lesson 32 Packet and Pathways Week 6 Math from Monday's list. The Lesson 33 Practice and Packet are not on this list: they go on the Lesson 34 task list (Thursday), so the Lesson 34 list needs to carry both. Nothing had to be printed for today, and no shopping trip or parent help is needed: every price is in the lesson. " + PROMO,
}

L = {"student": "bailey", "n": 33, "title": "Make It: The Welcome Dinner",
     "goal": "I can use two-digit multiplication to find the real cost of the welcome dinner, and I can make a plan page that shows my math and explains it.",
     "card": {"desc": "Make-it day for Two-Digit × Two-Digit, in person. After the week's <b>spelling check</b> (8 typed words) and a quick review, Bailey <b>makes Page 1 of her plan: The Welcome Dinner</b>. On plain paper she calculates 23 × 14 the standard way ($322), checks it with four boxes, works out the cupcakes (2 boxes, $56), Friday's total ($378) and <b>what is left</b> of the $900 budget ($522), writes three complete sentences, and reads her page out loud. She proves answers with sentences from a customer review of Rosa's Kitchen. Seven new words, including <b>headcount</b>, <b>deduct</b> and <b>unspent</b>."},
     "win": "Page 1 is made, the math is checked, and Friday fits the budget. You are a real planner!",
     "teach": {"slides": teach}, "slides": after, "practice": practice, "packet": packet, "teacher": teacher,
     "tasks": [
      "Tuesday night: do the <a href=\"lesson-33.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
      "Tuesday night: read your chapter book for 10 minutes. Then read your Page 1 out loud to someone at home, or to River and Cam.",
      "Lesson 34 is <b>Thursday, in person</b>. Bring your project folder with Page 1: The Welcome Dinner inside.",
     ],
     "also": []}
if __name__ == "__main__":
    print(save(L))
