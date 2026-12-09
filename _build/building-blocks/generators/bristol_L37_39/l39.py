# Bristol Lesson 39 (Tue Mar 2, in person, Make it): guide Page 3, The Shopping List
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
LESSON[0] = 39
SIGNV = PV(SIGN)

def sense(a, q, right, w1, w2, why, n1, n2):
    return M(q + " How do you know that can <b>not</b> be right?", [right, w1, w2], a, why, [n1, n2])

# ---------------- the page: fixed numbers, all computed ----------------
P1_STEP1 = 2 * PR["treats"]                 # 2 bags of treats
P1_TOTAL = PR["food"] + P1_STEP1            # 1 bag of food + 2 bags of treats
PICKS = ["toy", "shampoo", "brush", "bowl", "leash"]
for a in PICKS: reg(("mul_sub", 20, 2, a), 39)   # her pick: 2 of one thing, paid with a $20 bill (kept for this page)
PICKKEY = "; ".join(f"{sg(a)}: 2 × {PR[a]} = {2 * PR[a]}, then 20 − {2 * PR[a]} = {20 - 2 * PR[a]}" for a in PICKS)
MODEL = Prob(who="Jonathan", unit="$", x=2 * PR["brush"], ans=20 - 2 * PR["brush"], op1="Multiply", op2="Subtract",
             q="Jonathan picks <b>2 brushes</b>, one for each dog. A brush is <b>$7</b>. He pays with a <b>$20</b> bill. How much <b>change</b> does he get?",
             s1=f"2 × {PR['brush']} = {2 * PR['brush']}", s2=f"20 − {2 * PR['brush']} = {20 - 2 * PR['brush']}", first="what the 2 brushes cost", ask1="What do the 2 brushes cost?",
             nudge="First find what the 2 brushes cost. Then take that away from $20.")

# ---------------- problems ----------------
c_rec = mul_sub("Mom", 40, 3, "brush")
c_w1 = mul_add("Bristol", 2, "treats", "toy"); c_w2 = add_sub("Mom", 30, "food", "toy")
c_q1 = each_dog("Bristol", "toy", "shampoo"); c_q2 = half_eat("River", 5)
a_t1 = mul_add("Dad", 3, "leash", "shampoo"); a_t2 = rest_buy("Mom", 20, "bowl", "toy")
a_f1 = mul_sub("Grandpa", 40, 3, "leash"); a_f2 = add_sub("Grandma", 40, "food", "shampoo")
pk1 = mul_add("Bristol", 3, "treats", "brush"); pk2 = mul_sub("Mom", 30, 3, "bowl"); pk3 = half_eat("River", 2)

def checkset(MA, AS, RB, ri, MS, ED, ei, ew, ewho, SC, SE, HE):
    return [ffinal(MA), ffinal(AS), mop(RB, ri), ffinal(MS), mmist(ED, ew, ei, ewho), ffinal(SC), SE, ffinal(HE)]

set1 = checkset(mul_add("Bristol", 6, "shampoo", "leash"), add_sub("Dad", 40, "food", "bowl"), rest_buy("Mom", 40, "shampoo", "brush"), 2,
    mul_sub("Grandpa", 30, 2, "bowl"), each_dog("Grandma", "toy", "brush"), 0, 0, "Grandpa", scoops(10),
    sense(1, "Dad has $30. He buys 2 bowls. Grandma says he has <b>$46</b> left.", "He spent money, so he must have less than $30 left.",
          "$46 is not enough money for 2 bowls.", "Money left is always an odd number.", "Money left is always <b>less</b> than the money at the start.",
          "The question is about the money left. Can he have more money after he shops?", "Money left can be odd or even. Think: did he spend money or get money?"),
    half_eat("Cam", 4))
set2 = checkset(mul_add("Bristol", 7, "toy", "bowl"), add_sub("Mom", 40, "food", "brush"), rest_buy("Dad", 30, "treats", "toy"), 0,
    mul_sub("Grandma", 40, 4, "leash"), each_dog("Grandpa", "shampoo", "brush"), 2, 1, "Dad", scoops(9),
    sense(0, "Mom buys 5 brushes and a toy. A brush is $7. Grandpa says she pays <b>$11</b>.", "The 5 brushes cost $" + str(5 * PR["brush"]) + ". The total must be more than that.",
          "$11 is too much money for a toy.", "The total must be less than one brush.", "5 × 7 = " + str(5 * PR["brush"]) + ". A total must be <b>more</b> than one part of it.",
          "The question is about the total for all six things. Find what the 5 brushes cost first.", "A total is all the things put together. Can it be less than one of them?"),
    half_eat("River", 9))
set3 = checkset(mul_add("Bristol", 4, "leash", "toy"), add_sub("Grandma", 30, "food", "shampoo"), rest_buy("Mom", 40, "bowl", "toy"), 1,
    mul_sub("Dad", 50, 6, "brush"), each_dog("Mom", "toy", "bowl"), 1, 0, "Grandma", scoops(2),
    sense(2, "A bag has 24 treats. Bristol gives 6 away. River and Cam share the rest. Dad says each dog gets <b>18</b> treats.", "18 is all the treats that are left. Each dog gets just half of them.",
          "You can not give away 6 treats.", "18 is less than 24, so it is too small.", "24 − 6 = 18 is just Step 1. Two dogs share the 18, so each one gets <b>less</b> than 18.",
          "Bristol can give 6 away. Think: how many are left, and how many dogs share them?", "Less than 24 is fine. But is 18 what one dog gets, or what both dogs share?"),
    half_eat("Cam", 7))

pr_a = mul_sub("Bristol", 50, 5, "leash"); pr_s = share(16, "Kate's pup")
practice = [
    ffinal(mul_add("Mom", 6, "treats", "bowl"), visual=SIGNV),
    ffinal(add_sub("Dad", 30, "brush", "shampoo")),
    mop(pr_a, 1),
    ffinal(pr_a, pre="<b>Now solve it.</b> "),
    ffinal(walks(7, 5)),
    mfirst(pr_s, 0),
    ffinal(pr_s, pre="<b>Now do both steps.</b> "),
    mmist(half_eat("River", 3), 1, 2, "Grandpa"),
    ffinal(rest_buy("Grandpa", 50, "shampoo", "leash")),
    sense(1, "Grandma has $40. She buys a bag of food and a brush. Dad says she has <b>$65</b> left.", "She spent money, so she must have less than $40 left.",
          "A bag of food and a brush cost more than $65.", "$65 is too small.", "Money left is always <b>less</b> than the money at the start.",
          "They cost $25, not more than $65. Think: can she have more money after she shops?", "Is $65 small? It is more than the $40 she had at the start."),
    because("We made a shopping list ____ River and Cam need new things."),
    ffinal(mul_add("Dad", 2, "brush", "leash")),
]

# ---------------- class lesson ----------------
WORDS = [("bark", "River and Cam bark at the mail truck."), ("far", "The park is not far."), ("yard", "Cam digs in the yard."),
         ("start", "We start our walk at nine."), ("hard", "This treat is hard."), ("park", "We play at the park.")]
def check_word(i, w):
    return F(f"✏️ Word {i}. Listen to Jonathan. Then type the word. ____", [w], f"<b>{w}</b>: the letters <b>ar</b> say the sound you hear in <b>car</b>.",
             "Listen again. Say it slowly. Where do you hear ar?", None, "Type the word")
LAYOUT = "<b>📝 Page 3: The Shopping List</b><br>1. The title<br>2. <b>Food and treats:</b> Step 1, Step 2, what it costs<br>3. <b>My pick:</b> Step 1, Step 2, my change<br>4. Two <b>because</b> sentences<br>5. A picture of the cart"
P1Q = "The list says: <b>1 bag of food</b> and <b>2 bags of treats</b>. A bag of food is <b>$18</b>. A bag of treats is <b>$6</b>. What do they cost in all?"
NOTE = "<b>A note from Mom</b><br>Bristol,<br>Thank you for the list! I am at Paws and Tails now. The dog food is on the top shelf, so I asked for help. I got two bags of treats because River and Cam love them. I will be home by five.<br>Love, Mom"
teach = [
 {"type": "hello", "title": "Make It: The Shopping List", "text": "Today you <b>make Page 3</b> of your Pet Care Guide! 📝<br>It is a real shopping list for River and Cam, with two-step math.",
  "visual": {"kind": "emoji", "text": "📝🛒🐾"},
  "notes": {"do": "Set out on the table: plain paper (3 sheets, so she has a spare), a pencil, colored pencils, her project folder (Pages 1 and 2 inside), her price card envelope (have a spare set of the 7 price cards), the whiteboard and her book. Nothing is printed today. Open the Class lesson on your laptop; she taps and types her own answers.",
            "say": "\"On Thursday you learned the Two-Step Plan. On Monday you picked the steps and checked them. Today you use it for real: you make the shopping list page of your guide.\"",
            "ask": "\"Say the Two-Step Plan. What do you do with the Step 1 number?\"", "listen": "Read. Step 1. Write it down. Step 2. Check. She writes the Step 1 number down."}},
 {"type": "talk", "kick": "Book Talk", "title": "What do they need?", "text": "Think about your chapter book.",
  "prompts": ["What happened in your chapter book since Monday?", "Read one sentence out loud, nice and slow.", "Name one thing a character <b>needs</b>. Why do they need it? Say it with <b>because</b>."],
  "starters": ["Since Monday, …", "My sentence is …", "… needs … because …"],
  "notes": {"do": "About 5 minutes. She shows you the page. In December she was reading <i>The Critter Club: Liz Learns a Lesson</i>; ask what she is reading now.",
            "ask": "\"What does the character need? Why?\"", "listen": "A complete sentence about her book, then a because sentence with a what part and a why part. Say: \"A shopping list is a list of needs. Today you tell why River and Cam need each thing.\""}},
 {"type": "tap", "kick": "Word Workshop", "title": "Spelling check", "text": "Jonathan says a word and a sentence. You type the word. Do your best on the <b>first</b> try!",
  "items": [check_word(i, w) for i, (w, _) in enumerate(WORDS, 1)],
  "notes": {"do": "This is the spelling check for the week; nobody reads a test at home. Say each word, then the sentence, then the word again. She types it herself. Only her first try counts: write down how many of the 6 she spelled right on the first try. If she misses one, she tries again with your help and then writes it one time on the whiteboard.",
            "say": " ".join(f"{i}. {w}: {s}" for i, (w, s) in enumerate(WORDS, 1)),
            "listen": "5 or 6 right on the first try is the goal. Record the score out of 6 in her Weekly Score Log. Watch for brak, yrd, strat and hrd. Words she missed go on the top of the Lesson 40 whiteboard on Thursday."}},
 {"type": "talk", "kick": "Sentence Workshop", "title": "Tell why with because", "text": "Finish each sentence. Write on your paper.",
  "prompts": ["Finish it: <b>River and Cam need food because …</b>", "Finish it: <b>We need shampoo because …</b>", "Check each one: capital letter, <b>because</b>, a part that tells <b>why</b>, end mark.", "Read your sentences out loud."],
  "starters": ["River and Cam need food because …", "We need shampoo because …", "I checked my …"],
  "notes": {"do": "About 4 minutes. She writes both sentences on a spare sheet, then touches each part of the check. Keep the sheet: she can copy one of these onto her page later.",
            "ask": "\"What is the why part?\" \"Is there a comma before because? Do you need one?\"",
            "listen": "Real reasons from her guide: \"River and Cam need food because they eat 5 scoops a day.\" \"We need shampoo because bath day is Saturday.\" Any true reason is right. No comma before because."}},
 {"type": "recall", "kick": "Remember?", "title": "Pick the step", "items": [mop(c_rec, 1), ffinal(c_rec, pre="<b>Now solve it.</b> ")],
  "notes": {"do": "Check her Lesson 38 After-Class score first. She works on paper and types her own answers.",
            "listen": "Multiply; " + c_rec.s1 + ", then " + c_rec.s2 + ". If Monday's score is under 85, do Dad buys brushes (Dad has $30 and buys 3 brushes) out loud first, one step at a time."}},
 {"type": "learn", "kick": "Remember", "title": "Two steps, one plan", "text": "You will use this plan <b>two times</b> on your page.", "visual": BT("Read → Step 1 → Step 2 → Check"),
  "steps": PLAN + [{"text": "✖️ equal groups · ➕ put together · ➖ what is left · ➗ share equally"}], "tip": "On your page, <b>show both steps</b>. A reader must see how you got the answer.",
  "notes": {"do": "Quick review, 2 minutes. She says each part before you reveal it.", "ask": "\"Why do we show both steps on a guide page?\"",
            "listen": "So the person who takes care of River and Cam can see how she got the cost."}},
 {"type": "tap", "kick": "Warm-up", "title": "Two quick ones", "text": "Use the plan. Write Step 1 on your paper.", "visual": SIGNV, "items": [ffinal(c_w1), ffinal(c_w2)],
  "notes": {"do": "She does both on paper, on her own, and types each answer. This is the last practice before the page.",
            "listen": c_w1.s1 + ", " + c_w1.s2 + ": $" + str(c_w1.ans) + ". " + c_w2.s1 + ", " + c_w2.s2 + ": $" + str(c_w2.ans) + " left."}},
 {"type": "learn", "kick": "Make it", "title": "Page 3: The Shopping List", "text": "Here is what goes on your page.", "visual": PV(LAYOUT),
  "steps": [{"text": "The <b>title</b> goes at the top."}, {"text": "<b>Food and treats:</b> what Mom buys every time. You find the cost in two steps."},
            {"text": "<b>My pick:</b> you choose one more thing for the dogs. You find your change in two steps."}, {"text": "Then you tell <b>why</b>, and you draw the cart."}],
  "tip": "Write big and neat. Someone will read this page to take care of River and Cam!",
  "notes": {"do": "Give her one sheet of plain paper, turned the tall way. With a light pencil line she splits it into four parts: title strip at the top, Food and treats, My pick, and a bottom part for the sentences and the picture.",
            "say": "\"Pages 1 and 2 tell how to feed the dogs and the numbers for a week. Page 3 tells what to buy and what it costs.\"", "ask": "\"What are the parts of the page?\"",
            "listen": "Title; food and treats; my pick; because sentences and a picture."}},
 {"type": "tap", "kick": "Make it", "title": "Part 1: Food and treats", "text": "Do the math first. Then you write it on your page.", "visual": PV("<b>🥣 Food and treats</b><br>" + P1Q),
  "items": [M("What do you find <b>first</b>?", ["What the 2 bags of treats cost", "What 1 bag of food costs", "What it all costs"], 1,
              f"Step 1 is the 2 bags of treats: 2 × 6 = {P1_STEP1}. You need that number for Step 2.", ["The list tells you that: $18. What do you still need to find?", "That is the last step. What number do you need first?"]),
            F("<b>Step 1.</b> What do the 2 bags of treats cost?<br>2 × 6 = ____", [P1_STEP1], f"Step 1: <b>2 × 6 = {P1_STEP1}</b>. Write it down!", "Two bags at $6 each. Equal groups.", "6 + 6 = ?"),
            F(f"<b>Step 2.</b> Add the bag of food.<br>18 + {P1_STEP1} = ____", [P1_TOTAL], f"Step 2: <b>18 + {P1_STEP1} = {P1_TOTAL}</b>. Food and treats cost <b>${P1_TOTAL}</b>.", "Add the treats to the food.", "18 + 10 = 28. Then 2 more."),
            M(f"How do you know <b>${P1_TOTAL}</b> makes sense?", ["It is more than the bag of food alone.", "It is less than one bag of treats.", "It is the same as 18 + 6."], 0,
              "A total must be <b>more</b> than one part of it. $18 is just the food.", [f"One bag of treats is $6. Is ${P1_TOTAL} less than that?", "18 + 6 is 1 bag of food and just 1 bag of treats. The list has 2 bags of treats."])],
  "notes": {"do": "She lays out the food card and the treats card. She does each step on the spare sheet before she types it. Why 2 bags of treats: each bag has 24, and there are two dogs.",
            "ask": "\"What number is hiding?\" \"Why can't you multiply the food too?\"",
            "listen": f"The cost of the 2 bags of treats: {P1_STEP1}. There is just 1 bag of food, so its price is added one time. Total: ${P1_TOTAL}."}},
 {"type": "talk", "kick": "Make it", "title": "Write Part 1 on your page", "text": "Now put it on your page. Use your best writing.",
  "prompts": ["Write the title at the top: <b>The Shopping List</b>.", "Write the list: <b>1 bag of food, $18</b> and <b>2 bags of treats, $6 each</b>.", "Write <b>Step 1</b> and <b>Step 2</b> as number sentences.", "Write a whole sentence that tells the total."],
  "starters": ["Step 1: 2 × 6 = …", "Step 2: 18 + … = …", "Food and treats cost …"],
  "notes": {"do": "About 5 minutes. Turn the screen away; she writes from her spare sheet, not from the slide. She writes the title, the two list lines, Step 1, Step 2 and the total sentence.",
            "ask": "\"Read me Step 1. What does the 12 stand for?\"",
            "listen": f"On the page: Step 1: 2 × 6 = {P1_STEP1}. Step 2: 18 + {P1_STEP1} = {P1_TOTAL}. Food and treats cost ${P1_TOTAL}. The total sentence has a capital letter, a dollar sign and a period."}},
 {"type": "tap", "kick": "Make it", "title": "Jonathan's pick", "text": "Watch how Jonathan does <b>his</b> pick. Then you do yours.", "visual": PV("<b>🎁 Jonathan's pick</b><br>" + MODEL.q),
  "items": [M("Which operation is <b>Step 1</b>?", ["Multiply", "Subtract", "Add"], 2, f"Step 1 is what the 2 brushes cost: {MODEL.s1}. So first you <b>multiply</b>.",
              ["That is Step 2. First find what the 2 brushes cost.", "Read it again. Two brushes at the same price is equal groups."]),
            S1(MODEL), S2(MODEL)],
  "notes": {"do": "This is your pick, as a model. Tell her that change is the money you get back when you pay with a bill that is more than the cost. She types the answers; you write the two steps on the whiteboard the way they will look on her page.",
            "ask": "\"Why did I get 2 brushes?\" \"Is my change less than $20?\"", "listen": "One for each dog. " + MODEL.s1 + ", then " + MODEL.s2 + ". $6 is less than $20, so it makes sense."}},
 {"type": "talk", "kick": "Make it", "title": "Part 2: My pick", "text": "Now it is <b>your</b> pick! Use your price cards.",
  "prompts": ["Pick <b>one</b> more thing for River and Cam: a toy, shampoo, a bowl or a leash. Get <b>2</b>, one for each dog.", "Write <b>Step 1</b>: what do the 2 cost?", "You pay with a <b>$20</b> bill. Write <b>Step 2</b>: what is your change?", "Check it. Then write a whole sentence that tells your change."],
  "starters": ["My pick is 2 …", "Step 1: 2 × … = …", "My change is …"],
  "notes": {"do": "About 6 minutes. She picks a price card (not the brush, that was yours; not the food or the treats, they are in Part 1). She writes on her page: My pick: 2 ___, $__ each; Step 1; Step 2; and a sentence with her change. Erase your brush example from the whiteboard before she starts.",
            "ask": "\"What is hiding in your problem?\" \"How do you know your change makes sense?\"",
            "listen": "Answer key for every pick: " + PICKKEY + ". Her check: the change is less than $20."}},
 {"type": "talk", "kick": "Make it", "title": "Tell why and draw", "text": "Finish your page.",
  "prompts": ["Write: <b>We need food because …</b>", "Write: <b>I picked … because …</b>", "Draw the cart with all the things in it. Write the <b>price</b> on each thing."],
  "starters": ["We need food because …", "I picked … because …", "In my cart, I have …"],
  "notes": {"do": "About 5 minutes. She writes two because sentences in the bottom part of the page (she may copy one from her Sentence Workshop sheet), then draws the cart with colored pencils and labels each thing with its price. If time is short, she draws the cart tonight; the sentences come first.",
            "ask": "\"What is the why part of that sentence?\"", "listen": "Two whole sentences with because and a real reason, for example: \"I picked a leash because Cam chewed the old one.\" The prices on her drawing match the price cards."}},
 {"type": "tap", "kick": "Read and prove", "title": "A note from Mom", "text": "Mom used a list just like yours! Read the note. Find the sentence that <b>proves</b> each answer.", "visual": PV(NOTE),
  "items": [M("Why did Mom ask for help? Which sentence <b>proves</b> it?", ["The dog food is on the top shelf, so I asked for help.", "I am at Paws and Tails now.", "I will be home by five."], 1,
              "The food was <b>on the top shelf</b>. That is why she asked for help.", ["That tells where Mom is. It does not tell why she asked for help.", "That tells when Mom will be home. It does not tell why she asked for help."]),
            M("Why did Mom get two bags of treats? Which sentence <b>proves</b> it?", ["I got two bags of treats because River and Cam love them.", "Thank you for the list!", "The dog food is on the top shelf, so I asked for help."], 0,
              "The part after <b>because</b> tells why: River and Cam love them.", ["That is Mom saying thanks. It does not tell about treats.", "That tells about the food. Look for the word treats."]),
            F("Each bag has <b>24</b> treats. Mom got <b>2</b> bags. How many treats is that? ____", [24 + 24], "24 + 24 = <b>" + str(24 + 24) + "</b> treats. That is 4 dozen!", "Two bags, 24 in each. Add 24 and 24.", "20 + 20 = 40. Then 4 + 4 = 8.")],
  "notes": {"do": "Echo reading: you read the note aloud first, one sentence at a time, and she reads it back. Then she reads each question and touches the sentence in the note before she taps.",
            "ask": "\"Show me the sentence. Put your finger on it.\" \"Which word tells why?\"", "listen": "She touches the right sentence each time. because tells why in the treats sentence; so tells what happened next in the shelf sentence. 48 treats."}},
 {"type": "talk", "kick": "Make it", "title": "Read your page out loud", "text": "Your page is done. Now share it!",
  "prompts": ["Read your whole page to Jonathan, <b>loud and clear</b>.", "Point to <b>Step 1</b> and <b>Step 2</b>. Tell how you got each number.", "Tell how you know your answers <b>make sense</b>.", "Put Page 3 in your project folder."],
  "starters": ["My page is called …", "First I … Then I …", "It makes sense because …"],
  "notes": {"do": "About 3 minutes. She stands up and reads the page. Score it with the one-minute rubric in the teacher notes (math is right, sentences are complete, she can explain it). Then the page goes in the project folder behind Pages 1 and 2.",
            "ask": "\"What does this number stand for?\" (point to her Step 1 answer)", "listen": f"Part 1: {P1_STEP1}, then ${P1_TOTAL}. Part 2: the numbers for her pick (see Class slide 12). She can say what each Step 1 number stands for."}},
 {"type": "tap", "kick": "Quick check", "title": "Show me", "items": [ffinal(c_q1), ffinal(c_q2)],
  "notes": {"do": "On her own, no help. She may use paper. She types each answer.", "listen": c_q1.s1 + ", " + c_q1.s2 + ": $" + str(c_q1.ans) + ". " + c_q2.s1 + ", " + c_q2.s2 + ": " + str(c_q2.ans) + " treats."}},
 {"type": "talk", "kick": "Wrap-up", "title": "Your plan before Thursday", "text": "Your next lesson is Lesson 40, on Thursday, in person.",
  "prompts": ["What is the <b>first</b> thing you will do after class?", "What was the hardest part of your page? Why?", "Who will you show Page 3 to?"],
  "starters": ["First I will …", "The hardest part was … because …", "I will show it to …"],
  "notes": {"do": "Turn the screen away for the first question. Then open the course page and show the task list. Tonight: the After-Class Lesson, 10 minutes of reading, and the Tuesday line from Monday's list (the Lesson 38 Practice and page 2 of the Lesson 37 Packet). Wednesday: the Lesson 38 Packet. The Lesson 39 Practice and Packet will be on Thursday's list. The project folder goes home and comes back on Thursday.",
            "say": "\"Tonight: the After-Class Lesson and 10 minutes of reading, then your Monday list. On Thursday we start the last page of your guide. Bring your folder!\"",
            "listen": "She names the After-Class Lesson first. A because sentence for the hardest part."}},
]

# ---------------- after-class lesson ----------------
BOOK = "<b>📚 From a library book: Dogs Need Care</b><br>A dog needs fresh water each day. Wash the bowl so it stays clean. Big dogs eat more than small dogs. A dog needs a walk each day because it has to move. A hard chew toy is good for a dog's teeth."
slides = [
 {"type": "hello", "title": "The Shopping List: On Your Own", "text": "You made Page 3 of your guide today! 📝<br>Now show what you know about two-step problems. Get paper and a pencil.", "visual": {"kind": "emoji", "text": "📝🏆🛒"}},
 {"type": "learn", "kick": "Remember", "title": "Two steps, one plan", "text": "Use the plan every time.", "visual": BT("Read → Step 1 → Step 2 → Check"),
  "steps": PLAN, "tip": "For each step, ask: <b>what is happening here?</b> Then pick ✖️ ➕ ➖ or ➗."},
 {"type": "talk", "kick": "Say it", "title": "Say it out loud", "text": "Get your project folder. Show Page 3 to your mom or dad!",
  "prompts": ["Read them your <b>shopping list</b> page.", "Tell them your <b>two steps</b> for food and treats.", "Ask them: what would <b>you</b> pick for River and Cam? Why?"],
  "starters": ["My page is called …", "Step 1 was … Step 2 was …", "What would you pick?"]},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell it", "text": "Read the clue. Type the word. No letters to help this time!",
  "items": [spell("bark", "Dogs do this when they hear a knock. They ____.", frame=False), spell("yard", "It has grass and a fence. It is the back ____.", frame=False),
            spell("far", "Not close. The beach is ____ away.", frame=False), spell("hard", "Not soft. A rock is ____.", frame=False)]},
 {"type": "tap", "kick": "Sentence Workshop", "title": "Is it a whole because sentence?", "text": "A because sentence needs a <b>what</b> part and a <b>why</b> part.",
  "items": [M("Which one is a <b>whole</b> sentence?", ["We got a new bowl because the old one broke.", "We got a new bowl because.", "Because the old one broke."], 1,
              "It tells <b>what</b> (we got a new bowl) and <b>why</b> (the old one broke).", ["It stops at because. It has no why part.", "It tells why, but why what? It has no what part."]),
            M("Which one is written the <b>right</b> way?", ["River naps in the yard because the sun is warm.", "River naps in the yard, because, the sun is warm.", "River naps in the yard the sun is warm because."], 0,
              "No commas. The word <b>because</b> sits between the what and the why.", ["Take out the commas. You do not need them here.", "The word because is in the wrong spot. It goes before the why."]),
            because("Cam got a new leash ____ he chewed the old one.")]},
 {"type": "tap", "kick": "Your turn", "title": "Dad's cart", "text": "Read the problem. Use the plan. Write Step 1 on your paper.",
  "visual": PV("<b>🛒 Dad's cart</b><br>" + a_t1.q), "items": [mfirst(a_t1, 1, bare=True), S1(a_t1), S2(a_t1)]},
 {"type": "tap", "kick": "Your turn", "title": "Mom and the toys", "text": "Read the problem. Pick the steps. Write Step 1 on your paper.",
  "visual": PV("<b>🧸 Mom and the toys</b><br>" + a_t2.q), "items": [mop(a_t2, 0, bare=True), S1(a_t2), S2(a_t2)]},
 {"type": "order", "kick": "Order it", "title": "Put the plan in order", "text": "Tap the parts of the Two-Step Plan in order.",
  "steps": ["Read it. What does it ask?", "Step 1: find the number you need first.", "Write it down.", "Step 2: use that number.", "Check: does it make sense?"],
  "why": "Read. Step 1. Write it down. Step 2. Check. The same plan works every time!", "hint": "You read first. You check last."},
 {"type": "tap", "kick": "Fix it", "title": "Catch the mistakes", "text": "Someone made a mistake on purpose. Do the problem on your paper. Then catch it!",
  "items": [mmist(a_f1, 0, 1, "Dad"), mmist(a_f2, 1, 0, "Grandpa")]},
 {"type": "tap", "kick": "Read and prove", "title": "A page from a library book", "text": "Read the page. Find the sentence that <b>proves</b> each answer.", "visual": PV(BOOK),
  "items": [M("Why does a dog need a walk each day? Which sentence <b>proves</b> it?", ["A dog needs a walk each day because it has to move.", "A dog needs fresh water each day.", "Big dogs eat more than small dogs."], 2,
              "The part after <b>because</b> tells why: it has to move.", ["That tells about water. It does not tell about walks.", "That tells about food. It does not tell about walks."]),
            M("Cam eats 3 scoops a day. River eats 2. Which sentence in the book fits that?", ["Big dogs eat more than small dogs.", "Wash the bowl so it stays clean.", "A hard chew toy is good for a dog's teeth."], 1,
              "Cam is bigger than River, and he eats more. <b>Big dogs eat more than small dogs.</b>", ["That tells about the bowl. It does not tell how much dogs eat.", "That tells about toys. It does not tell how much dogs eat."]),
            M("Why should you wash the bowl? Which sentence <b>proves</b> it?", ["Wash the bowl so it stays clean.", "A dog needs fresh water each day.", "A dog needs a walk each day because it has to move."], 0,
              "You wash it <b>so it stays clean</b>.", ["That tells about water. It does not tell why to wash the bowl.", "That tells about walks. It does not tell about the bowl."])]},
 {"type": "recall", "kick": "Remember?", "title": "Numbers and facts",
  "items": [F("You know <b>8 × 3 = 24</b>. So 24 ÷ 3 = ____", [24 // 3], "It is the same fact family: 8 × 3 = 24, so 24 ÷ 3 = <b>8</b>.", "Use the fact you know. 3 times what number is 24?", "8 × 3 = 24."),
            F("River and Cam share <b>14</b> treats equally. How many treats does each dog get? ____", [14 // 2], "Share 14 with 2 dogs: 14 ÷ 2 = <b>7</b>.", "Share equally means divide. 2 dogs share 14 treats.", "2 × 7 = 14."),
            F("Grandma has <b>2 dozen</b> eggs. She uses <b>4</b> eggs. How many eggs are left? ____", [2 * 12 - 4], "Step 1: 2 × 12 = 24. Step 2: 24 − 4 = <b>" + str(2 * 12 - 4) + "</b>. A two-step problem!", "A dozen is 12. First find how many eggs are in 2 dozen.", "2 dozen is 24. Now take away 4.")]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]

# ---------------- packet ----------------
packet = {"title": "The Shopping List", "pages": [[
  {"title": "Part 1: Two steps", "directions": "Read the problem. Write Step 1. Then write Step 2." + box(SIGN),
   "items": [{"type": "fill", "text": "1. Bristol buys 3 bags of treats and 1 brush. How much does she pay?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; $ ______", "lines": 0},
             {"type": "fill", "text": "2. Mom has $30. She buys 3 bowls. How much does she have left?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; $ ______", "lines": 0},
             {"type": "fill", "text": "3. River and Cam share a bag of 24 treats equally. Today River eats 2 of her treats. How many treats does River have left?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; ______ treats", "lines": 0}]},
  {"title": "Part 2: Does it make sense?", "directions": "Circle one.",
   "items": [{"type": "choice", "text": "4. Mom had $20. She went shopping. She has $26 left.", "options": ["makes sense", "does not make sense"]},
             {"type": "choice", "text": "5. A leash is $9. Three toys and a leash cost $21.", "options": ["makes sense", "does not make sense"]},
             {"type": "choice", "text": "6. Two dogs share 24 treats. Each dog gets 48.", "options": ["makes sense", "does not make sense"]}]}],
 [{"title": "Part 3: Read and prove", "directions": "<b>Note from Mom:</b> We are out of treats. I will stop at Paws and Tails after work. I will get two bags because the dogs love them. Please walk River and Cam at four.",
   "items": [{"type": "problem", "text": "7. Why will Mom get two bags? Copy the sentence that proves it.", "lines": 1},
             {"type": "problem", "text": "8. Where will Mom go after work? Copy the sentence that proves it.", "lines": 1}]},
  {"title": "Part 4: Tell why", "directions": "Make one sentence from two. Use <b>because</b>. No comma!",
   "items": [{"type": "problem", "text": "9. Cam barks. He wants to play.", "lines": 1}]},
  {"title": "Part 5: Write your own", "directions": "Use River and Cam and a price from Paws and Tails.",
   "items": [{"type": "write", "text": "10. Write your own two-step problem.", "lines": 3},
             {"type": "write", "text": "11. Solve it. Show Step 1 and Step 2.", "lines": 1}]}]]}
key = [("1", f"Step 1: {pk1.s1}. Step 2: {pk1.s2}. She pays ${pk1.ans}."), ("2", f"Step 1: {pk2.s1}. Step 2: {pk2.s2}. She has ${pk2.ans} left."),
       ("3", f"Step 1: {pk3.s1}. Step 2: {pk3.s2}. River has {pk3.ans} treats left."),
       ("4", "does not make sense (she spent money, so she has less than $20)"), ("5", f"makes sense (3 × 4 = {3 * PR['toy']}, then {3 * PR['toy']} + 9 = {3 * PR['toy'] + PR['leash']})"),
       ("6", f"does not make sense (each dog gets less than 24: 24 ÷ 2 = {24 // 2})"),
       ("7", "I will get two bags because the dogs love them."), ("8", "I will stop at Paws and Tails after work."), ("9", "Cam barks because he wants to play."),
       ("10", "Her own problem. It must need two steps (a hiding number) and use River, Cam or a real Paws and Tails price: toy $4, shampoo $5, bag of treats $6, brush $7, bowl $8, leash $9, bag of food $18."),
       ("11", "Step 1 and Step 2 as number sentences that fit her problem, with the right answer. Check her math with her.")]

teacher = {
 "objective": "Bristol uses two-step word problems for real: she makes Page 3 of River and Cam's Pet Care Guide, The Shopping List. On the page she finds the cost of 1 bag of food and 2 bags of treats (multiply, then add), picks one more thing for both dogs and finds her change from $20 (multiply, then subtract), shows Step 1 and Step 2 for each, writes two because sentences, and reads the page out loud. This week's spelling check (bark, yard, park, start, far, hard) is inside the lesson, typed. Project week 3, Day 3 (Make it). In person: she taps and types her own answers.",
 "materials": ["The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers",
               "Plain paper (3 sheets: her page, a working sheet and a spare), a pencil and colored pencils. Nothing has to be printed for this lesson.",
               "Her project folder (Pages 1 and 2 inside). Page 3 goes in it today. The folder comes to every in-person lesson.",
               "Her price card envelope from Lesson 37; have a spare set of the 7 price cards (toy $4, shampoo $5, bag of treats $6, brush $7, bowl $8, leash $9, bag of food $18)",
               "Whiteboard and marker; her book",
               "The Lesson 39 Practice and Packet are not on this list; they go on the Lesson 40 list on Thursday."],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello", "do": "Class slide 1. Paper, pencils, folder, price cards, whiteboard and book on the table. She says the Two-Step Plan."},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. What she read since Monday; one thing a character needs and why, said with because."},
  {"time": "0:07–0:13", "block": "Word Workshop: spelling check", "do": "Class slide 3. You say each of the six words with its sentence; she types. Record her first-try score out of 6."},
  {"time": "0:13–0:17", "block": "Sentence Workshop", "do": "Class slide 4. She finishes two because sentences on her working sheet and runs the check."},
  {"time": "0:17–0:20", "block": "Recall: pick the step", "do": "Class slide 5. Check her Lesson 38 After-Class score first. She types her own answers."},
  {"time": "0:20–0:25", "block": "Review: two steps, one plan", "do": "Class slides 6–7. The plan one more time; then two warm-up problems on her own."},
  {"time": "0:25–0:27", "block": "Make it: the page plan", "do": "Class slide 8. What goes on Page 3; she splits her paper into four parts."},
  {"time": "0:27–0:36", "block": "Make it: Part 1, Food and treats", "do": "Class slides 9–10. She does the two steps (2 × 6, then 18 + 12), then writes the title, the list, both steps and the total sentence on her page."},
  {"time": "0:36–0:45", "block": "Make it: Part 2, My pick", "do": "Class slides 11–12. Your pick as a model (2 brushes, change from $20); then she picks her own, writes both steps and her change."},
  {"time": "0:45–0:50", "block": "Make it: tell why and draw", "do": "Class slide 13. Two because sentences; the cart with a price on each thing."},
  {"time": "0:50–0:53", "block": "Read and prove: a note from Mom", "do": "Class slide 14. Echo reading: you read the note aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time": "0:53–0:56", "block": "Read your page out loud", "do": "Class slide 15. She reads Page 3 to you. Score it with the one-minute rubric. The page goes in the folder."},
  {"time": "0:56–0:58", "block": "Quick check", "do": "Class slide 16. On her own. She types each answer."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 17. Show the task list: tonight the After-Class Lesson and 10 minutes of reading, then Monday's list. Lesson 40 is Thursday, in person."}],
 "watch": ["Multiplying the food too (2 × 18) on Part 1. Ask: \"How many bags of food are on the list?\"",
           "Writing only the answer on the page with no steps. Say: \"A reader needs to see how you got it. Show Step 1 and Step 2.\"",
           "Subtracting the price of just one thing for her change (20 − 4 for 2 toys). Ask: \"How many did you pick? What do they both cost?\"",
           "A total sentence with no dollar sign, or one that is not a whole sentence (\"30\"). Ask: \"30 what? Tell me in a whole sentence.\"",
           "Copying the slide in place of doing her own work. Turn the screen away while she writes on the page.",
           "Spelling check: brak, yrd, strat, hrd, prak. She says the word slowly and listens for ar.",
           "A because sentence with no why part, or a comma before because."],
 "packet_key": [{"item": i, "answer": a} for i, a in key],
 "notes": "Today she makes guide Page 3: The Shopping List. The page has: the title; Part 1, Food and treats (1 bag of food at $18 and 2 bags of treats at $6 each; Step 1: 2 × 6 = " + str(P1_STEP1) + "; Step 2: 18 + " + str(P1_STEP1) + " = " + str(P1_TOTAL) + "; the sentence Food and treats cost $" + str(P1_TOTAL) + "); Part 2, My pick (2 of one thing, one for each dog, paid with a $20 bill; Step 1: 2 × the price; Step 2: 20 − that cost; a sentence that tells her change); two because sentences; and a drawing of the cart with a price on each thing. Answer key for every pick: " + PICKKEY + ". <b>One-minute rubric for Page 3</b> (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log): 1. The math is right: both problems show Step 1 and Step 2, and both answers are correct. 2. The sentences are complete: the total sentence, the change sentence and the two because sentences each have a capital letter, an end mark and, for because, a why part. 3. She can explain it: she tells what each Step 1 number stands for and how she knows an answer makes sense. If the drawing is not done, she finishes it tonight; do not hold the rubric for it. Fixed project facts used: the Paws and Tails prices, bags of 24 treats, River and Cam as the two dogs, bath day on Saturday (as a reason for shampoo). Tonight is light on purpose: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and 10 minutes of reading, plus the Tuesday line from Monday's list (the Lesson 38 Practice and page 2 of the Lesson 37 Packet). Wednesday is the Lesson 38 Packet, already on Monday's list. The Lesson 39 Practice and Packet are not assigned here; they will be on the Lesson 40 list on Thursday, and the family prints the packet at home. The spelling check for the week is Class slide 3: record her first-try score out of 6; no one at home reads a spelling test. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. The project folder goes home with her and comes back on Thursday for Page 4. If she scores under 85 on Show What You Know, start Lesson 40 (Thursday, in person) with 5 minutes on Dad's cart (3 leashes and 1 bottle of shampoo: Step 1, write it down, Step 2, check), then she retakes it (new set). Promotion skill this lesson moves: Two-step word problems.",
}

L = {"student": "bristol", "n": 39, "title": "Make It: The Shopping List", "goal": "I can make a shopping list page and show my two steps.",
 "card": {"desc": "Bristol <b>makes Page 3</b> of River and Cam's Pet Care Guide: <b>The Shopping List</b>. She uses two-step problems for real: the cost of food and treats, then her own pick for the dogs and her change from $20. She shows <b>Step 1 and Step 2</b>, tells why with <b>because</b>, draws the cart and reads her page out loud. This week's <b>spelling check</b> (six ar words) is inside the class lesson."},
 "win": "Page 3 is done! You are a two-step shopper! 🛒🏆",
 "slides": slides, "practice": {"intro": "Three tries on each one. Only your first try counts. Use paper. Read it. Step 1, write it down. Step 2. Check!", "questions": practice},
 "packet": packet, "teacher": teacher,
 "tasks": ["Tuesday night: do the <a href=\"lesson-39.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
           "Tuesday night: read your chapter book for <b>10 minutes</b>. Show Page 3 to someone at home.",
           "Tuesday night and Wednesday: finish your <b>Lesson 38 list</b>.",
           "Lesson 40 is <b>Thursday, in person</b>. Bring your project folder with Pages 1, 2 and 3."],
 "also": [], "teach": {"slides": teach}, "ra_noq": True}
save(L)
