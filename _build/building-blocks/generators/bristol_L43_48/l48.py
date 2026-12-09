# Bristol Lesson 48 (Tue Mar 30, in person, Review): Show What You Know: January to March. No new skill.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
start(48)
SIGNV = PV(SIGN)
STARS = ["Super sentences", "Compare and round", "Who is telling?", "The lesson of a story", "Share equally", "Fact families", "Two-step problems", "How-to paragraph", "Main idea"]

# ---------------- stories (the lesson of a story) ----------------
LEASH = ST("The Leash", "🐕", "Bristol left Cam's leash in the yard. It rained all night. The leash got wet and stiff. Now Bristol hangs it up each day.", "Take care of your things.", "Rain is wet.", "Sharing makes play more fun.")
CATCH = ST("The Catch", "🎾", "River could not catch the ball. She missed it ten times. Bristol tossed it one more time. River got it!", "Keep trying, and you will get it.", "River has a ball.", "Tell the truth, even when it is hard.")
LAST = ST("The Last Treat", "🦴", "Cam had the last treat. River looked sad. Bristol broke the treat in two. Then both dogs wagged their tails.", "Sharing makes everyone glad.", "Cam likes treats.", "Keep trying, and you will get it.")
BRUSH = ST("The Lost Brush", "🪮", "Bristol could not find the dog brush. She told Mom that Cam took it. Then she found it in her own bag. She felt bad. She told Mom the truth and said sorry. Mom gave her a hug.", "Tell the truth, even when it is hard.", "Dogs need a brush.", "Good things take time.")
WORD = ST("The Hard Word", "✏️", "Bristol could not spell a word. She wrote it five times. She got it wrong, then right. On Tuesday she spelled it with no help.", "Keep trying, and you will get it.", "Words have letters.", "Sharing makes play more fun.")
PLUM = ST("Grandpa's Plums", "🍑", "Bristol picked a green plum. It was hard and not sweet. Grandpa said to wait a week. The next plum was soft and sweet.", "Good things take time.", "Plums grow on trees.", "Tell the truth, even when it is hard.")
# ---------------- how-to paragraphs ----------------
H_PLANT = HT("How to Plant a Seed", "🌱", "You can plant a seed in three steps.", ["Dig a small hole.", "Drop the seed in.", "Cover it with dirt."], "Soon a plant will grow!")
H_HANDS = HT("How to Wash Your Hands", "🧼", "Clean hands take three steps.", ["Wet your hands.", "Rub them with soap.", "Rinse them and dry them."], "Now your hands are clean!")
H_LEAF = HT("How to Measure a Leaf", "📏", "It is easy to measure a leaf.", ["Put one end of the leaf at 0.", "Look at the other end.", "Write down the closest inch."], "Now you know how long it is!")
H_CARD = HT("How to Send a Card", "💌", "Grandma loves to get a card.", ["Write the card.", "Put it in the envelope.", "Drop it in the mailbox."], "Grandma will smile when it comes!")
H_JAM = HT("How to Make a Jam Sandwich", "🥪", "A jam sandwich is easy to make.", ["Get two slices of bread.", "Spread jam on one slice.", "Put the two slices together."], "Now it is time to eat!")
H_BED = HT("How to Make Your Bed", "🛏️", "You can make your bed in three steps.", ["Pull the sheet up.", "Pull the blanket up over the sheet.", "Put the pillow on top."], "Now your room looks neat!")
# ---------------- nonfiction texts (main idea) ----------------
FROGS = TX("Frogs", "🐸", ["Frogs like wet spots.", "They sit by the pond.", "They hide in damp grass.", "They come out when it rains."], "Frogs like wet places.", "Frogs sit by the pond.", "Frogs eat bugs.")
BEES = TX("Bees", "🐝", ["Bees are busy in spring.", "They fly from flower to flower.", "They take food back to the hive.", "They work all day."], "Bees work hard in spring.", "Bees go back to the hive.", "Bees can sting.")
SQUIR = TX("Squirrels", "🐿️", ["Squirrels save food.", "They pick up nuts.", "They dig small holes.", "They hide the nuts in the dirt."], "Squirrels put food away for later.", "Squirrels dig small holes.", "Squirrels live in nests.")
VET = TX("Dr. Reyes", "🩺", ["Dr. Reyes helps pets stay well.", "She checks their teeth.", "She looks in their ears.", "She tells us how to care for them."], "Dr. Reyes takes care of pets.", "Dr. Reyes looks in a pet's ears.", "Dr. Reyes has two dogs.")
CAMBED = TX("Cam's Bed", "🛏️", ["Cam's bed is his best spot.", "He naps on it at noon.", "He hides his toy in it.", "He sleeps on it all night."], "Cam loves his bed.", "Cam hides his toy in his bed.", "River sleeps on the rug.")
MANATEE = "Manatees are big, slow animals that live in Florida waters. They eat sea grass all day. They like warm water, so in winter they swim to warm springs. They come up for air every few minutes."

# ---------------- two-step problems ----------------
c_t, c_m, c_q = mul_add("Mom", 6, "brush", "toy"), add_sub("Dad", 50, "food", "leash"), mul_add("Bristol", 3, "shampoo", "treats")
a_t = mul_sub("Bristol", 30, 3, "leash")
p_t, p_w = add_sub("Grandpa", 40, "leash", "brush"), walks(3, 2)
k1, k2, k3 = share(22, "Dr. Reyes for the dogs at her office"), share(18, "Jade, Mia and June for their dogs"), share(20, "Mrs. Lane for the dogs at the dog park")

# ---------------- Show What You Know: every set samples all nine skills ----------------
# q1 sentences · q2 compare and round · q3 who is telling · q4 lesson of a story · q5 sharing equally inside a two-step problem
# q6 fact families · q7 how-to paragraph · q8 main idea
set1 = [sent_piece("Ran to the gate and barked.", "who"), cr(368, 100, 386, 1), pov("Dad and Cam went to the lake. He tossed a stick, and Cam swam to get it.", "out"), theme(LEASH, 2),
        ffinal(k1), f_think(7, 7), ht_word(H_LEAF, [1, 2, 0], 2), mi_main(FROGS, 0)]
set2 = [sent_piece("My friend Jade and her pup.", "what"), cr(43, 10, 48, 0), pov("We went to Paws and Tails. I picked a red toy for my dog.", "in"), theme(CATCH, 1),
        ffinal(k2), f_think(9, 8), ht_word(H_CARD, [2, 0, 1], 0), mi_main(BEES, 2)]
set3 = [sent_piece("Dug a deep hole by the fence.", "who"), cr(529, 100, 592, 2), pov("River hid my sock. I looked for it all day, and then I found it in her bed.", "in"), theme(LAST, 0),
        ffinal(k3), f_think(6, 6), ht_word(H_JAM, [1, 0, 2], 1), mi_main(SQUIR, 1)]

practice = [
    sent_piece("The big brown dog next door.", "what"),
    M("Which sentence is written the <b>right</b> way, with capitals and an end mark?", ["On Friday, Jade and I fed Cam.", "on friday, jade and I fed cam.", "On Friday, Jade and I fed Cam"], 1,
      "It starts with a capital. Friday, Jade, I and Cam have capitals. It ends with a period.", ["The first word, the day and the names need capital letters.", "Look at the end. A sentence needs an end mark."]),
    cr(74, 10, 77, 2), f_round(851, 100),
    pov("Grandma made soup. She gave a big bowl to Bristol.", "out"),
    theme(PLUM, 0),
    f_groups("Bristol has <b>32</b> dog treats. She puts <b>8</b> treats in each jar. How many jars does she fill?", 32, 8, "jars"),
    f_missing(5, 9),
    ffinal(p_t),
    ht_word(H_BED, [2, 1, 0], 0),
    mi_main(VET, 1),
    spell("first", "Cam ran fast. He got to the door ____.", frame=True),
]

# ---------------- class lesson ----------------
PSIGN = "<b>🐾 Paws and Tails</b><br>We open at 9 each morning. Our shop cat naps by the door, so please step with care. Dogs on a leash are welcome in the store. Treats are by the front desk. Thank you for shopping with us!"
def star(i): return f"Star {i}"
teach = [
 {"type": "hello", "title": "Nine Star Day!", "text": "You have learned <b>so much</b> since January! ⭐<br>Today is a game. There are <b>9 stars</b>, one for each big thing you learned. Can you win them all?",
  "visual": {"kind": "emoji", "text": "⭐🏆⭐"},
  "notes": {"do": "Set out on the table: one sheet of plain paper with 9 big stars drawn on it, numbered 1 to 9 (draw it before class; nothing is printed), colored pencils, the whiteboard and a marker, more plain paper, a pencil and her book. Open the Class lesson on your laptop; she taps and types her own answers.",
            "say": "\"Today there is nothing new. Today you show off. For each star, you answer a few questions. When you finish a star, you color it in. This is your January to March Show What You Know day.\"",
            "ask": "\"Since January, what is one thing you can do now that was hard before?\"", "listen": "Any real thing: a two-step problem, a whole paragraph, a hard spelling word. Write it on the whiteboard and leave it up."}},
 {"type": "talk", "kick": "Book Talk", "title": "Three questions about my book", "text": "Think about your chapter book. You know how to answer all three!",
  "prompts": ["<b>Who tells</b> your book: someone in the story, or a narrator?", "Did a character <b>learn a lesson</b>? What was it?", "What is your book <b>mostly</b> about?"],
  "starters": ["My book is told by …", "… learned that …", "My book is mostly about …"],
  "notes": {"do": "About 5 minutes. She shows you the page and finds a clue word for the first question. In December she was reading <i>The Critter Club: Liz Learns a Lesson</i>; ask what she is reading now.",
            "ask": "\"Which clue word tells you who is telling it?\" \"Is that lesson for all of us?\"", "listen": "Three whole sentences. These are three of the nine stars (who is telling, the lesson of a story, main idea), used on her own book. Do not tell her the answers; they depend on her book."}},
 {"type": "tap", "kick": "Word Workshop", "title": "Spelling bee", "text": "These are words from January to March. Read the clue. Type the word. No letters to help!",
  "items": [spell("clean", "Not dirty. After his bath, Cam is ____.", frame=False), spell("about", "Not just right, but close. The leaf is ____ four inches long.", frame=False),
            spell("today", "Not the day before. It is the day we are in. It is ____.", frame=False), spell("girl", "River is not a boy dog. She is a ____.", frame=False)],
  "notes": {"do": "A spelling bee with one word from each part of the term. She says the word, spells it out loud, then types it. Then say four more for her to write on the whiteboard: road, start, more, turn. First, she writes any word she missed on the Lesson 47 spelling check one time.",
            "ask": "\"Which letters make the long e in clean? The long a at the end of today? What says er in girl and in turn?\"",
            "listen": "c-l-e-a-n, a-b-o-u-t, t-o-d-a-y, g-i-r-l; then road (oa), start (ar), more (or with an e at the end), turn (ur). Note any miss; those words go home on a sticky note."}},
 {"type": "tap", "kick": "Sentence Workshop", "title": "Join it", "text": "Read the sentence out loud with each word. Pick the one that makes sense.",
  "items": [M("____ it rains on Saturday, we will give the dogs a bath inside.", ["If", "But", "So"], 0, "<b>If</b> tells what must happen first: If it rains, we will wash the dogs inside.",
              ["But shows a change. It can not start this sentence. Try a new word.", "So tells what happens next. It can not start this sentence. Try a new word."]),
            M("River hid under the bed ____ she heard the bath water.", ["because", "but", "if"], 1, "<b>because</b> tells why River hid.",
              ["But shows a change. Which word tells why River hid?", "River did hear the water. Which word tells why she hid?"]),
            M("Cam is big, ____ he is scared of the shop cat.", ["but", "because", "when"], 2, "<b>but</b> shows a change: he is big, and still he is scared.",
              ["Being scared is not why Cam is big. Which word shows a change?", "Read it out loud with when. Which word shows a change?"])],
  "notes": {"do": "She reads each sentence out loud with her pick before she taps. These are her sentence moves since January: and, but, so; because; when; if. Then she says one sentence about River with two describing words.",
            "ask": "\"What does that word do in the sentence?\" \"Tell me about River with two describing words.\"",
            "listen": "If tells what must happen first; because tells why (no comma in front of it); but shows a change. Her own: \"River is a small, fast dog.\""}},
 {"type": "learn", "kick": "The game", "title": "Nine stars", "text": "Here are the nine stars. You learned <b>all</b> of these!",
  "steps": [{"text": "⭐ 1 <b>Super sentences</b> · ⭐ 2 <b>Compare and round</b> · ⭐ 3 <b>Who is telling?</b>"},
            {"text": "⭐ 4 <b>The lesson of a story</b> · ⭐ 5 <b>Share equally</b> · ⭐ 6 <b>Fact families</b>"},
            {"text": "⭐ 7 <b>Two-step problems</b> · ⭐ 8 <b>How-to paragraph</b> · ⭐ 9 <b>Main idea</b>"},
            {"text": "Finish a star? <b>Color it in</b> on your star chart!"}],
  "tip": "Right on the first try? Color that star <b>gold</b>!",
  "notes": {"do": "Give her the star chart and the colored pencils. She reads each line out loud and touches the star with that number. Rule of the game: all first tries right on a slide is a gold star; any other finished star gets a color she picks. Keep your own note of which stars are not gold.",
            "ask": "\"Which star do you think will be the easiest? Which one will be the hardest?\"", "listen": "Her own guess for each. Come back to her guess at the end of class."}},
 {"type": "tap", "kick": star(1), "title": "Super sentences", "text": "A whole sentence has a <b>who</b> and a <b>what</b>. It starts with a capital and stops with an end mark.",
  "items": [sent_piece("Sat by the door all day.", "who"),
            M("Which one is written the <b>right</b> way?", ["Did River eat her food?", "did River eat her food?", "Did river eat her food."], 0,
              "It starts with a capital. River has a capital. It asks, so it ends with a question mark.", ["The first word needs a capital letter.", "River is a name, so it needs a capital. It asks, so it needs a question mark."]),
            F("How many capital letters does this sentence need? Type a number.<br><b>on friday, jade and i fed cam.</b> ____", [5, "five"], "<b>On Friday, Jade and I fed Cam.</b> The first word, the day, two names and the word I: <b>5</b> capitals.",
              "Check the first word, the day, the names and the word I.", "On, Friday, Jade, I … and one more name.")],
  "notes": {"do": "She types her own answers. After the last item she writes the fixed sentence on the whiteboard. Then she colors star 1.",
            "ask": "\"Who sat by the door? Can you tell?\" \"Why does Friday get a capital?\"", "listen": "who; the first choice; 5 (On, Friday, Jade, I, Cam). Days and names get capitals."}},
 {"type": "tap", "kick": star(2), "title": "Compare and round", "text": "Compare: start at the <b>biggest place</b>. Round: which two is it <b>between</b>? Which is <b>closer</b>?",
  "visual": {"kind": "numberline", "start": 600, "jump": 10, "jumps": 10},
  "items": [m_true(4812, 4821, 2), f_round(64, 10), f_round(651, 100),
            M("Grandpa says: <b>238 rounds to 300.</b> What went wrong?", ["238 is closer to 200.", "238 is closer to 240.", "Nothing. Grandpa is right."], 1,
              "238 is between 200 and 300. The middle is 250. 238 is less than 250, so it rounds to <b>200</b>.",
              ["That is rounding to the nearest 10. Grandpa rounded to the nearest 100. Which hundred is closer?", "The middle of 200 and 300 is 250. Is 238 more than 250?"])],
  "notes": {"do": "The number line on the screen runs from 600 to 700; she touches 651 on it for the third item. She types her own answers, then colors star 2.",
            "ask": "\"Where did you stop when you compared?\" \"What is the middle of 600 and 700?\"",
            "listen": "4,812 is less than 4,821 (the tens are the first place that is different); 60; 700; Grandpa should have said 200."}},
 {"type": "tap", "kick": star(3), "title": "Who is telling?", "text": "Find the <b>clue words</b>. Is the teller in the story or out of it?",
  "visual": PV("<b>💦 The Mud Puddle</b><br>I took River for a walk. She saw a mud puddle. She jumped right in! My shoes got wet too. We both needed a bath."),
  "items": [F("Is the teller <b>in</b> the story or <b>out</b> of the story? Type <b>in</b> or <b>out</b>. ____", ["in", "in the story", "inside"], "The teller says <b>I</b>, <b>my</b> and <b>we</b>. The teller is <b>in</b> the story.",
              "Look for the clue words: I, me, my, we mean in.", "Find the first word of the story.", "in or out"),
            M("Which clue words <b>prove</b> it?", ["I, My and We", "She and River", "walk and bath"], 0, "<b>I</b>, <b>My</b> and <b>We</b> are the teller's own words.",
              ["She is River here. Which words does the teller use for the teller?", "Those words tell what happened. Which words tell who is telling?"]),
            F("Switch the teller to a narrator. <i>I took River for a walk.</i> becomes <i>____ took River for a walk.</i> Type one word.", ["Bristol", "She"], "A narrator out of the story says <b>Bristol</b> or <b>She</b>, not I.",
              "A narrator does not say I. What word can take the place of I?", "Use her name, or the word she.", "Type the word")],
  "notes": {"do": "She reads the story to you (it is short; help with puddle if she needs it). She types her own answers, then colors star 3.",
            "ask": "\"How does the teller feel about the puddle? How would River tell it?\"", "listen": "in; I, My and We; Bristol or She. River would say it was fun. That is a different point of view."}},
 {"type": "tap", "kick": star(4), "title": "The lesson of a story", "text": "Ask three things: <b>did</b>, <b>happened</b>, <b>learned</b>.", "visual": BRUSH.vis(),
  "items": [M("What did Bristol <b>do</b> at the start?", ["She said that Cam took the brush.", "She gave Mom a hug.", "She gave Cam a bath."], 2,
              "She told Mom that Cam took it. That was not true.", ["That comes at the end, and Mom gave the hug. What did Bristol do at the start?", "The story does not say that. What did she tell Mom?"]),
            F("What is the <b>topic</b>? Type <b>sharing</b>, <b>truth</b> or <b>trying</b>. ____", ["truth", "the truth"], "She said a thing that was not true, and then she told the <b>truth</b>.", "What did she tell Mom at the end?", "She told Mom the …", "Type the word"),
            theme(BRUSH, 1, bare=True)],
  "notes": {"do": "Echo reading: you read the story aloud first, one sentence at a time, and she reads it back. She types her own answers, then colors star 4.",
            "ask": "\"What is the difference between a topic and a lesson?\" \"Which sentence proves she fixed it?\"",
            "listen": "A topic is one or two words; a lesson is a whole sentence for all of us. She told Mom the truth and said sorry."}},
 {"type": "build", "kick": star(5), "title": "Share equally", "text": "Bristol has <b>18</b> treats for the week. She shares them equally into <b>3</b> bags. Build the bags.", "groups": 3, "each": 18 // 3, "emoji": "🦴",
  "why": f"3 bags with {18 // 3} in each is 18 treats. <b>18 ÷ 3 = {18 // 3}</b>.", "hint": "There are 3 bags. Add one treat to each bag till you have 18 in all.",
  "notes": {"do": "She sets Groups to 3, then raises In each group until the picture shows 18 treats. Then she writes the division sentence on the whiteboard and colors star 5.",
            "ask": "\"What does each number in your division sentence mean?\" \"What if she puts 2 treats in each bag? How many bags?\"",
            "listen": f"18 ÷ 3 = {18 // 3}: 18 in all, 3 bags, {18 // 3} in each. With 2 in each bag: 18 ÷ 2 = {18 // 2} bags. The first is a share story; the second is a make-groups story."}},
 {"type": "sort", "kick": star(6), "title": "Fact families", "text": "The family is <b>6, 7, 42</b>. Tap each fact. Is it in the family?", "buckets": ["✅ In the family", "❌ Not a true fact"],
  "items": [{"text": "6 × 7 = 42", "b": 0, "why": "Six sevens are 42.", "hint": "Count by 7s six times."}, {"text": "42 ÷ 6 = 7", "b": 0, "why": "6 times 7 is 42, so 42 shared by 6 is 7.", "hint": "6 times what number is 42?"},
            {"text": "6 ÷ 42 = 7", "b": 1, "why": "A division fact starts with the biggest number: 42 ÷ 6 = 7.", "hint": "Which number do you start with when you share?"},
            {"text": "7 × 6 = 42", "b": 0, "why": "It is the turn-around fact of 6 × 7.", "hint": "Turn 6 × 7 around."},
            {"text": "6 + 7 = 42", "b": 1, "why": "6 + 7 is 13. This family multiplies and divides.", "hint": "Add 6 and 7. Do you get 42?"},
            {"text": "42 ÷ 7 = 6", "b": 0, "why": "7 times 6 is 42, so 42 shared by 7 is 6.", "hint": "7 times what number is 42?"}],
  "done": "Three numbers, four facts: two times facts and two divide facts!",
  "notes": {"do": "Draw the triangle for 6, 7, 42 on the whiteboard first. She taps each fact and its box, then says the four true facts with the triangle covered. She colors star 6.",
            "ask": "\"You do not know 54 ÷ 9. Which times fact helps?\"", "listen": "Four in the family; two are not true. 9 times 6 is 54, so 54 ÷ 9 = 6."}},
 {"type": "tap", "kick": star(7), "title": "Two-step problems", "text": "Read. Step 1. <b>Write it down.</b> Step 2. Check!", "visual": SIGNV,
  "items": [mop(c_t, 1), S1(c_t), S2(c_t), mmist(c_m, 0, 2, "Grandpa")],
  "notes": {"do": "She writes Step 1 on paper before she types Step 2. For Grandpa's problem she does both steps on paper first. She colors star 7.",
            "ask": "\"What number was hiding?\" \"How do you know Grandpa's answer can not be right?\"",
            "listen": f"Multiply; {c_t.s1}, then {c_t.s2}: ${c_t.ans}. Grandpa stopped after Step 1: {c_m.s1}, then {c_m.s2}, so Dad has ${c_m.ans} left."}},
 {"type": "order", "kick": star(8), "title": "How-to paragraph", "text": "This how-to paragraph is mixed up. Tap the sentences in order.", "steps": H_PLANT.sents(),
  "why": "Topic sentence first. Then the steps: <b>First</b>, <b>Next</b>, <b>Last</b>. The closing sentence comes at the end.", "hint": "Start with the sentence that tells what the whole paragraph is about. Then look for First.",
  "notes": {"do": "She reads each sentence out loud, taps them in order and reads the whole paragraph back. She colors star 8.",
            "ask": "\"Which one is the topic sentence? Which one is the closing sentence?\" \"What would go wrong if you did the steps out of order?\"",
            "listen": "Topic: You can plant a seed in three steps. Closing: Soon a plant will grow! Out of order, the seed would not be in the hole. Page 4 of her Pet Care Guide is a how-to paragraph just like this."}},
 {"type": "tap", "kick": star(9), "title": "Main idea", "text": "Ask: what is it <b>mostly</b> about? Which <b>key details</b> tell more?", "visual": PV(MANATEE),
  "items": [M("This text has no heading. Which <b>heading</b> fits best?", ["Meet the Manatee", "Sea Grass", "Florida Lizards"], 1, "The whole text tells about manatees. <b>Meet the Manatee</b> fits all of it.",
              ["Sea grass is in just one sentence. A heading fits the whole text.", "The text is not about lizards. What animal is in every sentence?"]),
            M("What is the <b>main idea</b> of the text?", ["Manatees are big, slow animals that live in Florida waters.", "Manatees swim to warm springs in winter.", "Manatees are a kind of fish."], 2, "Every other sentence tells one more thing about these big, slow Florida animals: what they eat, where they swim, how they get air.",
              ["That is in the text, but it is one key detail. What is the whole text about?", "The text does not say that. What do all the sentences tell about?"]),
            M("A photo shows a manatee with its nose out of the water. Which <b>caption</b> fits the photo?", ["A manatee comes up for air.", "A manatee eats sea grass.", "A dog swims in a pool."], 0,
              "A caption tells about the picture. Its nose is out of the water, so it is coming up for <b>air</b>.", ["The photo does not show it eating. What is its nose doing?", "The photo shows a manatee, not a dog."])],
  "notes": {"do": "Echo reading: you read the text aloud first, one sentence at a time, and she reads it back (manatee is said MAN-uh-tee). She types her own answers, then colors star 9. All nine stars are colored now.",
            "ask": "\"Tell me two details about manatees.\" \"What is a heading for? What is a caption for?\"",
            "listen": "The main idea is the first sentence. Two key details from the text: they eat sea grass, they like warm water, they come up for air. A heading tells what a part is about; a caption tells about a picture."}},
 {"type": "tap", "kick": "Read and prove", "title": "The sign at Paws and Tails", "text": "Read the sign. Find the sentence that <b>proves</b> each answer.", "visual": PV(PSIGN),
  "items": [M("Why should you step with care? Which sentence <b>proves</b> it?", ["Our shop cat naps by the door, so please step with care.", "Dogs on a leash are welcome in the store.", "We open at 9 each morning."], 2,
              "The shop cat <b>naps by the door</b>. That is why you step with care.", ["That tells about dogs. It does not tell why to step with care.", "That tells when the store opens. It does not tell why to step with care."]),
            M("Can Cam come into the store? Which sentence <b>proves</b> it?", ["Dogs on a leash are welcome in the store.", "Treats are by the front desk.", "Thank you for shopping with us!"], 1,
              "Dogs <b>on a leash</b> are welcome. Cam can come in if he has his leash on.", ["That tells where the treats are. It does not tell if dogs can come in.", "That is the store saying thanks. It does not tell if dogs can come in."]),
            F("Finish the <b>if</b> sentence with one word from the sign: Cam can come in if he is on a ____.", ["leash", "leash."], "The sign says dogs on a <b>leash</b> are welcome.", "Read the sentence about dogs again.", "It is a spelling word with ea.", "Type the word")],
  "notes": {"do": "Echo reading: you read the sign aloud first, one sentence at a time, and she reads it back. She touches the sentence on the sign before she taps.",
            "ask": "\"Show me the sentence. Put your finger on it.\" \"Which words on the sign were spelling words this term?\"",
            "listen": "She touches the right sentence each time. Spelling words on the sign: morning, leash, store, treats, for (in the last line it is inside shopping, so it does not count)."}},
 {"type": "talk", "kick": "Hands on", "title": "You are the teacher", "text": "Look at your star chart. Now <b>you</b> teach Jonathan!",
  "prompts": ["Pick the star that was the <b>hardest</b> for you.", "Teach it to Jonathan on the whiteboard. Show <b>one</b> example.", "Make up <b>one question</b> for Jonathan. Check his answer!"],
  "starters": ["The hardest star was …", "Here is how you do it. First, …", "My question for you is …"],
  "notes": {"do": "About 4 minutes. She stands at the whiteboard and teaches you one star with her own example, then asks you a question. Answer it; get it wrong on purpose one time so she has to catch it and fix it.",
            "ask": "\"How do you know my answer is wrong? Show me.\"", "listen": "She can explain the skill in her own words and catch your mistake. If she picks a star she got all right, let her, and then you pick the one from your own note that was not gold."}},
 {"type": "tap", "kick": "Quick check", "title": "Show me", "items": [ffinal(c_q), pov("Cam saw the shop cat. He hid behind Mom.", "out")],
  "notes": {"do": "On her own, no help. She may use paper. She types each answer.", "listen": f"{c_q.s1}, then {c_q.s2}: ${c_q.ans}. out (the clue word is He)."}},
 {"type": "talk", "kick": "Wrap-up", "title": "Nine stars for you!", "text": "You did it. Nine stars! Your next lesson is on Thursday, in person.",
  "prompts": ["Which star are you <b>most proud</b> of? Why?", "Which star do you want to <b>practice</b> more?", "What is the <b>first</b> thing you will do tonight?"],
  "starters": ["I am most proud of … because …", "I want to practice …", "First I will …"],
  "notes": {"do": "Go back to her guess from Class slide 5: was she right about the easiest and the hardest star? Then open the course page and show the task list. She takes the star chart home.",
            "say": "\"Tonight: the After-Class Lesson. It is the big one: Show What You Know for January to March, with one question for each star. Read for 10 minutes too. Wednesday: the Lesson 47 Practice. I will see you on Thursday.\"",
            "listen": "A because sentence for the star she is proud of (no comma in front of because). The After-Class Lesson first."}},
]

# ---------------- after-class lesson ----------------
MOMNOTE = "<b>A note from Mom</b><br>Bristol,<br>You have worked hard since January. You wrote a whole guide for the dogs. You read each night, so your reading is strong. I am proud of you!<br>Love, Mom"
slides = [
 {"type": "hello", "title": "Nine Stars: On Your Own", "text": "You won nine stars with Jonathan today! ⭐<br>Now show what you know, on your own. Get paper and a pencil. Take your time.", "visual": {"kind": "emoji", "text": "⭐✏️🏆"}},
 {"type": "learn", "kick": "Remember", "title": "Nine stars, nine tools", "text": "You know all of these.",
  "steps": [{"text": "<b>Sentence:</b> a who and a what. <b>Compare:</b> start at the biggest place. <b>Round:</b> which is closer?"},
            {"text": "<b>Teller:</b> I, my, we mean <b>in</b>. He, she, they mean <b>out</b>. <b>Lesson:</b> did, happened, learned."},
            {"text": "<b>Share equally:</b> divide. <b>Fact family:</b> three numbers, four facts."},
            {"text": "<b>Two steps:</b> Step 1, write it down, Step 2, check. <b>How-to:</b> topic sentence, steps, closing sentence."},
            {"text": "<b>Main idea:</b> what is it <b>mostly</b> about?"}],
  "tip": "Read each question <b>two times</b>. You have three tries, but the first try is the one that counts!"},
 {"type": "talk", "kick": "Say it", "title": "Say it out loud", "text": "Get your star chart. Say these out loud. You can tell your mom or dad!",
  "prompts": ["Show them your <b>star chart</b>. Name all nine stars.", "Tell them which star you are <b>most proud</b> of.", "Teach them <b>one</b> star, the way you did for Jonathan."],
  "starters": ["My nine stars are …", "I am most proud of …", "Here is how you do it …"]},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell it", "text": "Read the clue. Type the word.",
  "items": [spell("her", "River wags ____ tail."), spell("bird", "A red ____ sat on the fence."), spell("fur", "Cam has soft brown ____."), spell("clean", "Wash the bowl so it stays ____.")]},
 {"type": "tap", "kick": "Stars 1 and 3", "title": "Sentences and tellers", "text": "Whole sentence? Who is telling?",
  "items": [sent_piece("Jumped up on the couch.", "who"),
            M("Which one is written the <b>right</b> way?", ["Can Cam swim in the lake?", "can cam swim in the lake?", "Can Cam swim in the lake"], 0, "It starts with a capital. Cam has a capital. It asks, so it ends with a question mark.",
              ["The first word and the name Cam need capital letters.", "Look at the end. An asking sentence needs a question mark."]),
            pov("Mom and I gave Cam a bath. He got soap on my nose!", "in")]},
 {"type": "tap", "kick": "Star 2", "title": "Compare and round", "text": "Start at the biggest place. Which is closer?",
  "items": [m_true(2905, 2950, 0), f_round(87, 10), f_round(430, 100)]},
 {"type": "sort", "kick": "Stars 5 and 6", "title": "Multiply or divide?", "text": "Read each one. Do <b>not</b> solve it. Tap it. Then tap the box.", "buckets": ["✖️ Multiply", "➗ Divide"],
  "items": [{"text": "3 bags with 6 treats in each. How many treats in all?", "b": 0, "why": "Equal groups, and you want the total: multiply.", "hint": "Do you know the total, or do you need to find it?"},
            {"text": "18 treats shared equally by 3 dogs. How many does each dog get?", "b": 1, "why": "You know the total and you share it: divide.", "hint": "Do you know the total, or do you need to find it?"},
            {"text": "24 treats. 4 go in each bag. How many bags?", "b": 1, "why": "You know the total and you make equal groups: divide.", "hint": "Do you know the total, or do you need to find it?"},
            {"text": "Cam eats 3 scoops a day. How many scoops in 7 days?", "b": 0, "why": "Each day is the same, and you want the total: multiply.", "hint": "Do you know the total, or do you need to find it?"},
            {"text": "2 walks a day for 5 days. How many walks?", "b": 0, "why": "Each day is the same, and you want the total: multiply.", "hint": "Do you know the total, or do you need to find it?"},
            {"text": "35 scoops. The dogs eat 5 a day. How many days?", "b": 1, "why": "You know the total and you make groups of 5: divide.", "hint": "Do you know the total, or do you need to find it?"}],
  "done": "Need the total? Multiply. Know the total? Divide!"},
 {"type": "tap", "kick": "Star 7", "title": "Two leashes and more", "text": "Read the problem. Use the plan. Write Step 1 on your paper.", "visual": PV("<b>🛒 Bristol shops</b><br>" + a_t.q),
  "items": [mfirst(a_t, 2, bare=True), S1(a_t), S2(a_t)]},
 {"type": "order", "kick": "Star 8", "title": "Put the how-to in order", "text": "This how-to paragraph is mixed up. Tap the sentences in order.", "steps": H_HANDS.sents(),
  "why": "Topic sentence first. Then <b>First</b>, <b>Next</b>, <b>Last</b>. The closing sentence comes at the end.", "hint": "Start with the sentence that tells what the whole paragraph is about. Then look for First."},
 {"type": "tap", "kick": "Star 4", "title": "The Hard Word", "text": "Read the story. Ask: did, happened, learned.", "visual": WORD.vis(),
  "items": [F("What is the <b>topic</b>? Type <b>sharing</b>, <b>truth</b> or <b>trying</b>. ____", ["trying", "try"], "She wrote the word five times. She did not quit. The topic is <b>trying</b>.", "What did Bristol do five times?", "She did not give up.", "Type the word"),
            theme(WORD, 2, bare=True)]},
 {"type": "tap", "kick": "Star 9", "title": "Cam's Bed", "text": "Read the text. Ask: what is it <b>mostly</b> about?", "visual": CAMBED.vis(), "items": [mi_main(CAMBED, 1, bare=True), mi_kind(CAMBED, 2, bare=True)]},
 {"type": "tap", "kick": "Read and prove", "title": "A note from Mom", "text": "Read the note. Find the sentence that <b>proves</b> each answer.", "visual": PV(MOMNOTE),
  "items": [M("Why is Bristol's reading strong? Which sentence <b>proves</b> it?", ["You read each night, so your reading is strong.", "You wrote a whole guide for the dogs.", "I am proud of you!"], 1,
              "She <b>reads each night</b>. The word <b>so</b> tells what happened next.", ["That tells what she wrote. It does not tell about her reading.", "That tells how Mom feels. It does not tell why her reading is strong."]),
            M("What did Bristol make? Which sentence <b>proves</b> it?", ["You wrote a whole guide for the dogs.", "You have worked hard since January.", "I am proud of you!"], 0,
              "She wrote <b>a whole guide for the dogs</b>: her Pet Care Guide.", ["That tells she worked hard. It does not tell what she made.", "That tells how Mom feels. It does not tell what she made."])]},
 {"type": "check", "title": "Show What You Know: January to March", "sets": [set1, set2, set3]},
]

# ---------------- packet ----------------
WATER = "<b>How to Water a Plant</b>"
SUN = "<b>The Sun</b><br>The sun helps us. It gives us light. It keeps us warm. It helps plants grow."
packet = {"title": "Show What You Know: January to March", "pages": [[
  {"title": "Part 1: Super sentence", "directions": "Fix it. Write the sentence the right way.",
   "items": [{"type": "problem", "text": "1. on sunday cam and i ran in the yard", "lines": 1}]},
  {"title": "Part 2: Compare and round", "directions": "Round each number. Then write &gt;, &lt; or = in the circle.",
   "items": [{"type": "fill", "text": "2. 78 to the nearest 10: ________ &nbsp;&nbsp;&nbsp; 3. 235 to the nearest 100: ________", "lines": 0},
             {"type": "fill", "text": "4. 3,480 ◯ 3,408", "lines": 0}]},
  {"title": "Part 3: Who is telling?", "directions": "Circle one.",
   "items": [{"type": "choice", "text": "5. I gave River a treat.", "options": ["in the story", "out of the story"]},
             {"type": "choice", "text": "6. She gave River a treat.", "options": ["in the story", "out of the story"]}]},
  {"title": "Part 4: The lesson", "directions": "<b>The Wet Shoes:</b> Bristol left her shoes out in the yard. It rained. Her shoes got wet. Now she takes them in each night.",
   "items": [{"type": "choice", "text": "7. The lesson is:", "options": ["Rain is wet.", "Take care of your things."]}]}],
 [{"title": "Part 5: Share and fact family", "directions": "Write the answer. Then write the four facts for <b>3, 6, 18</b>.",
   "items": [{"type": "fill", "text": "8. Four dogs share 32 treats equally. Each dog gets ______ treats.", "lines": 0},
             {"type": "fill", "text": "9. ___ × ___ = ___ &nbsp;&nbsp; ___ × ___ = ___ &nbsp;&nbsp; ___ ÷ ___ = ___ &nbsp;&nbsp; ___ ÷ ___ = ___", "lines": 0}]},
  {"title": "Part 6: Two steps", "directions": "A toy is $4. A leash is $9. Write Step 1. Then write Step 2.",
   "items": [{"type": "fill", "text": "10. Mom buys 3 toys and 1 leash. How much does she pay?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; $ ______", "lines": 0}]},
  {"title": "Part 7: How-to", "directions": WATER + " Write <b>First</b>, <b>Next</b> or <b>Last</b> on each line.",
   "items": [{"type": "fill", "text": "11. __________, pour the water on the dirt.", "lines": 0},
             {"type": "fill", "text": "12. __________, put the can away.", "lines": 0},
             {"type": "fill", "text": "13. __________, fill the can with water.", "lines": 0}]},
  {"title": "Part 8: Main idea", "directions": "Read the text." + box(SUN),
   "items": [{"type": "choice", "text": "14. What is it mostly about?", "options": ["The sun helps us.", "The sun is far away."]},
             {"type": "write", "text": "15. What was the best thing you learned from January to March? Tell why.", "lines": 2}]}]]}
key = [("1", "On Sunday, Cam and I ran in the yard. (4 capitals: On, Sunday, Cam, I; a period at the end. The comma after Sunday is a bonus.)"),
       ("2", f_round(78, 10)["answers"][0]), ("3", f_round(235, 100)["answers"][0]), ("4", f"3,480 {cmp_sign(3480, 3408)} 3,408 (the tens: 8 is more than 0)"),
       ("5", "in the story (the clue word is I)"), ("6", "out of the story (the clue word is She)"), ("7", "Take care of your things."),
       ("8", f"{32 // 4} (32 ÷ 4 = {32 // 4})"), ("9", f"3 × 6 = {3 * 6}, 6 × 3 = {3 * 6}, {3 * 6} ÷ 3 = 6, {3 * 6} ÷ 6 = 3 (any order)"),
       ("10", f"Step 1: 3 × 4 = {3 * 4}. Step 2: {3 * 4} + 9 = {3 * 4 + 9}. She pays ${3 * 4 + 9}."),
       ("11", "Next"), ("12", "Last"), ("13", "First"), ("14", "The sun helps us."),
       ("15", "Her own answer in whole sentences, with a reason (because, with no comma in front of it). Check capital letters and end marks.")]
assert PR["toy"] == 4 and PR["leash"] == 9

teacher = {
 "objective": "Show What You Know: January to March. No new skill. In a warm, game-like review with nine stars, Bristol shows the nine big things she has learned since January: whole sentences with capitals and end marks; comparing and rounding numbers; who is telling a story; the lesson of a story; sharing equally; fact families; two-step word problems; the how-to paragraph; and the main idea of a nonfiction text. She teaches one skill back to you. The after-class Show What You Know has one question for each skill. Review. In person: she taps and types her own answers.",
 "materials": ["The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers",
               "A star chart you draw before class: one sheet of plain paper with 9 big stars, numbered 1 to 9. Nothing has to be printed for this lesson.",
               "Colored pencils (one gold or yellow), plain paper and a pencil",
               "Whiteboard and marker; her book",
               "The Lesson 48 Practice and Packet are not on today's list. They are extra review you can assign later; the family would print the packet at home."],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello", "do": "Class slide 1. Star chart, colored pencils, whiteboard, paper and book on the table. One thing she can do now that was hard in January."},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. Three questions about her own book: who tells it, a lesson a character learned, what it is mostly about."},
  {"time": "0:07–0:12", "block": "Word and Sentence Workshop", "do": "Class slides 3–4. A spelling bee with words from the whole term (she types four, writes four); if, because and but."},
  {"time": "0:12–0:14", "block": "The game: nine stars", "do": "Class slide 5. The nine stars and the gold star rule. She guesses her easiest and hardest star."},
  {"time": "0:14–0:18", "block": "Star 1: Super sentences", "do": "Class slide 6. Whole or piece, written right, capital letters. She colors star 1."},
  {"time": "0:18–0:22", "block": "Star 2: Compare and round", "do": "Class slide 7. Compare, round to 10 and 100, catch Grandpa's mistake. She colors star 2."},
  {"time": "0:22–0:26", "block": "Star 3: Who is telling?", "do": "Class slide 8. In or out, the clue words, switch the teller. She colors star 3."},
  {"time": "0:26–0:30", "block": "Star 4: The lesson of a story", "do": "Class slide 9. Echo reading; did, topic, lesson. She colors star 4."},
  {"time": "0:30–0:33", "block": "Star 5: Share equally", "do": "Class slide 10. She builds 18 treats in 3 bags and writes the division sentence. She colors star 5."},
  {"time": "0:33–0:36", "block": "Star 6: Fact families", "do": "Class slide 11. The family 6, 7, 42: in the family or not a true fact. She colors star 6."},
  {"time": "0:36–0:41", "block": "Star 7: Two-step problems", "do": "Class slide 12. Pick Step 1, do both steps, then catch Grandpa's mistake. She colors star 7."},
  {"time": "0:41–0:44", "block": "Star 8: How-to paragraph", "do": "Class slide 13. She puts five sentences in order and names the topic and closing sentences. She colors star 8."},
  {"time": "0:44–0:48", "block": "Star 9: Main idea", "do": "Class slide 14. Echo reading; the best heading, what it is mostly about, the caption. She colors star 9."},
  {"time": "0:48–0:51", "block": "Read and prove: the sign at Paws and Tails", "do": "Class slide 15. Echo reading: you read the sign aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time": "0:51–0:55", "block": "Hands on: you are the teacher", "do": "Class slide 16. She teaches you her hardest star on the whiteboard and catches your mistake."},
  {"time": "0:55–0:58", "block": "Quick check", "do": "Class slide 17. On her own. She types each answer."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 18. Show the task list: tonight the After-Class Lesson and 10 minutes of reading; Wednesday the Lesson 47 Practice. The next lesson is Thursday, in person."}],
 "watch": ["Rushing because it feels like a game. Say: \"A gold star is for the first try. Read it two times before you answer.\"",
           "Sentences: counting only the first word as a capital. Have her touch each word and ask: \"Is it a name, a day or the word I?\"",
           "Rounding by the first digit (238 to 300 because it has hundreds). Ask: \"What is the middle of 200 and 300? Which side is 238 on?\"",
           "Who is telling: fooled by she or a name in a story the teller is in. Ask: \"Does the teller say I, my or we?\"",
           "Giving a small part of the story as its lesson, or one detail as the main idea. Ask: \"Is that the whole thing, or one small part?\"",
           "A division fact that starts with the small number (6 ÷ 42 = 7). Say: \"The number you share goes first.\"",
           "Stopping after Step 1 of a two-step problem. Point to the question and have her read it again.",
           "Putting the closing sentence first in the how-to. Ask: \"Does it tell what the paragraph is about, or does it wrap it up?\""],
 "packet_key": [{"item": i, "answer": a} for i, a in key],
 "notes": "This is a review day: no new skill, and the mood is a celebration of three months of work. The nine stars are the nine units since January, in the order she learned them: 1 sentences (Lessons 19 to 21), 2 compare and round (22 to 24), 3 who is telling the story (25 to 27), 4 the lesson of a story (28 to 30), 5 sharing equally (31 to 33), 6 fact families (34 to 36), 7 two-step word problems (37 to 39), 8 the how-to paragraph (40 to 42), 9 main idea and key details (45 to 47). Gold star rule: every first try right on that star's slide. Keep your own note of the stars that are not gold; that note is your plan for what to revisit. Tonight's After-Class Lesson ends with <b>Show What You Know: January to March</b> (3 sets that rotate on retakes). Every set has 8 questions that sample all nine skills, in star order: 1 sentences, 2 compare and round (one question does both), 3 who is telling, 4 the lesson of a story, 5 a two-step problem whose second step is sharing equally (stars 5 and 7 in one question), 6 fact families, 7 the how-to paragraph, 8 main idea. So a missed question points straight to a star. Homework: tonight the After-Class Lesson and 10 minutes of reading; Wednesday the Lesson 47 Practice. The Lesson 48 Practice and Packet are not on any task list (the next lesson is not built yet); they are extra review you can assign later, and the family prints the packet at home. Fixed project facts used: River eats 2 scoops a day and Cam eats 3 (5 a day, 35 a week); treats come in bags of 24; the dogs walk 2 times a day; Paws and Tails opens at 9 and has a shop cat; the Paws and Tails prices; Dr. Reyes is the vet; Mrs. Lane is the neighbor with her dog Jake. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. What she reads on her own tonight is short, with words she can sound out. If she scores under 85 on Show What You Know, do not re-teach everything: look at which questions she missed, start Thursday with 5 minutes on those one or two stars (use this lesson's class slide for each), and she retakes it (new set). Promotion skill this lesson moves: a review of every skill since January (complete sentences; compare and round; point of view; theme; Division facts; Multiplication facts through 12 × 12; Two-step word problems; Write a paragraph that explains a topic; Nonfiction: text features, main idea and details).",
}

L = {"student": "bristol", "n": 48, "title": "Show What You Know: January to March", "goal": "I can show what I learned from January to March.",
 "card": {"desc": "<b>Show What You Know: January to March.</b> No new skill. In a game with <b>nine stars</b>, Bristol reviews the nine big things she has learned since January: sentences, compare and round, who is telling the story, the lesson of a story, sharing equally, fact families, two-step problems, the how-to paragraph and main idea. She colors a star for each one and teaches one back to Jonathan. The after-class Show What You Know has one question for each skill."},
 "win": "Nine stars! Look how much you know! ⭐🏆",
 "slides": slides, "practice": {"intro": "Three tries on each one. Only your first try counts. Use paper. Read each one two times!", "questions": practice},
 "packet": packet, "teacher": teacher,
 "tasks": ["Tuesday night: do the <a href=\"lesson-48.html\">After-Class Lesson</a>. It ends with <b>Show What You Know: January to March</b>.",
           "Tuesday night: read your chapter book for <b>10 minutes</b>.",
           "Wednesday: do the <a href=\"practice-47.html\">Lesson 47 Practice</a>. Try to get 85 or more.",
           "Your next lesson is <b>Thursday, in person</b>."],
 "also": [], "teach": {"slides": teach}, "ra_noq": True}
save(L)
