# Bristol Lesson 44 (Mon Mar 22, Zoom, Showcase): welcome back, she shows her Spring Field Guide on camera,
# light mixed review said out loud, first look at main idea.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
start(44)
PAGES = ["Cover", "Weather Log", "Plant Page", "Animal Watch", "Animal Graph", "River and Cam's Page", "Spring Interview"]

# ---------------- short texts (main idea in the first sentence; she can sound out the words) ----------------
CAMYARD = TX("Cam in the Yard", "🌳", ["Cam loves the back yard.", "He digs in the dirt.", "He runs by the fence.", "He naps in the sun."], "Cam loves the back yard.", "Cam naps in the sun.", "Cam eats three scoops a day.")
RAIN = TX("Rain", "🌧️", ["Rain helps our yard.", "It makes the grass green.", "It fills the bird bath.", "It helps the plants grow."], "Rain helps our yard.", "Rain fills the bird bath.", "Rain makes it hard to play.")
BIRDS = TX("Birds", "🐦", ["Many birds come to our yard.", "A red bird eats seeds.", "A blue bird sits on the fence.", "Small brown birds hop in the grass."], "Many birds come to our yard.", "A blue bird sits on the fence.", "Birds make nests in spring.")
ANTS = TX("Ants", "🐜", ["Ants work hard.", "They dig long paths.", "They lift big bits of food.", "They help each other."], "Ants work hard.", "Ants lift big bits of food.", "Bees live in a hive.")
BATH = TX("Bath Day", "🛁", ["Bath day is a lot of work.", "We fill the tub.", "We scrub Cam with shampoo.", "We dry him with a towel."], "Bath day is a lot of work.", "We dry Cam with a towel.", "Cam likes the park.")
NOSE = TX("A Dog's Nose", "🐽", ["A dog's nose is a great tool.", "A dog can smell food from far away.", "It can find a lost toy.", "It can tell who is at the door."], "A dog's nose is a great tool.", "A dog can find a lost toy.", "Dogs need a bath each week.")
ANOLE = TX("The Green Anole", "🦎", ["The green anole is a small lizard that lives in Florida.", "It is about as long as your hand.", "It can turn from green to brown.", "It eats bugs like flies and ants.", "It likes to sit in the sun on a fence or a wall."],
           "The green anole is a small Florida lizard.", "The green anole eats flies and ants.", "Snakes like to eat lizards.")

# ---------------- two-step problems ----------------
k1, k2, k3 = mul_sub("Dad", 50, 4, "brush"), mul_sub("Mom", 50, 3, "leash"), mul_sub("Grandma", 50, 6, "bowl")
p_a, p_b = add_sub("Dad", 40, "bowl", "leash"), rest_buy("Bristol", 20, "bowl", "treats")
a_t = mul_add("Dad", 6, "toy", "brush")
def birds(days, each, more, say=False):
    x = days * each; t = x + more
    return F(f"Bristol saw <b>{each}</b> birds each day for <b>{days}</b> days. On the last day she saw <b>{more}</b> more birds. How many birds did she see in all?", [t],
             f"Step 1: {days} × {each} = {x}. Step 2: {x} + {more} = <b>{t}</b> birds.", f"This one takes two steps. First find the birds for the {days} days. Then add the {more} more.",
             f"Step 1: {days} × {each} = {x}. Now do Step 2.", "Say it" if say else "Type a number")

def checkset(r, cmp, sh, th, two, t, i, pos, sp):
    return [r, cmp, sh, th, ffinal(two), mi_main(t, pos), mi_kind(t, i), sp]
set1 = checkset(f_round(84, 10), m_true(3615, 3651, 1),
    f_share("Bristol found <b>18</b> shells on a walk. She puts the same number in each of <b>3</b> jars. How many shells go in each jar?", 18, 3, "shells"),
    f_think(7, 8), k1, CAMYARD, 3, 2, spell("sleep", "River and Cam ____ on the rug at night."))
set2 = checkset(f_round(236, 100), m_true(5270, 5207, 0),
    f_share("Bristol picked <b>28</b> flowers. She puts the same number in each of <b>4</b> cups. How many flowers go in each cup?", 28, 4, "flowers"),
    f_think(9, 6), k2, RAIN, 2, 1, spell("park", "We took the dogs to the ____ to run."))
set3 = checkset(f_round(57, 10), m_true(4098, 4189, 2),
    f_share("Bristol counted <b>30</b> ants. They walk in <b>5</b> lines. Each line has the same number. How many ants are in each line?", 30, 5, "ants"),
    f_think(8, 4), k3, BIRDS, 2, 0, spell("short", "Cam has long legs, but River's legs are ____."))

practice = [
    f_round(45 + 3, 10), f_round(673, 100), m_true(6540, 6450, 2),
    f_share("Bristol found <b>36</b> acorns. She puts the same number in each of <b>4</b> bags. How many acorns go in each bag?", 36, 4, "acorns"),
    f_groups("Bristol has <b>20</b> leaves. She tapes <b>5</b> leaves on each page. How many pages does she fill?", 20, 5, "pages"),
    f_missing(6, 7), m_notfam(4, 8, 0),
    ffinal(p_a), mfirst(p_b, 1),
    mi_main(ANTS, 1), mi_kind(ANTS, 2),
    spell("found", "Look! I ____ a green lizard on the fence."),
]

# ---------------- class lesson (Zoom: she says, Jonathan enters) ----------------
GNOTES = "<b>📝 Grandpa's field notes</b><br>I sat on the porch for ten minutes. I saw six birds and two lizards. One lizard was green, but it turned brown on the fence. Jake barked, so the birds flew up to the tree. I did not see one frog today."
STARS = "<b>🎥 Reporter stars</b><br>⭐ I hold each page <b>still</b> so it can be seen.<br>⭐ I read <b>two whole sentences</b> from each page, loud and clear.<br>⭐ I <b>explain one number</b>: what I counted or measured, and how."
teach = [
 {"type": "hello", "title": "Welcome Back, Reporter!", "text": "Spring break is over. Welcome back! 🌼<br>Today you <b>show your Spring Field Guide</b> on camera. Then we take a first look at something new.",
  "visual": {"kind": "emoji", "text": "🌼🎥📒"},
  "notes": {"do": "Share your screen. Check that she has next to her: her Spring Field Guide (all 7 worksheet pages: " + ", ".join(PAGES) + "), 2 sheets of paper, a pencil and her book. She gets these herself; no one at home has to set anything up. If a page is missing or not done, she shows what she has.",
            "say": "\"Welcome back! Today is the first lesson of spring. You were the Reporter for nine days. I can not wait to see what you found.\"",
            "ask": "\"What was the best thing you saw outside over the break?\"", "listen": "One real thing, in a whole sentence. Ask how the five-minute show for Mom and Dad went; if it has not happened yet, that is fine, and nothing today depends on it."}},
 {"type": "talk", "kick": "Book Talk", "title": "My break reading", "text": "Think about what you read over the break.",
  "prompts": ["What did you read over spring break?", "Hold up your page. Read one sentence out loud.", "What is your book <b>mostly</b> about? Say it in one sentence."],
  "starters": ["Over the break, I read …", "My sentence is …", "My book is mostly about …"],
  "notes": {"do": "About 6 minutes. She holds the page up to the camera and reads one sentence. In December she was reading <i>The Critter Club: Liz Learns a Lesson</i>; ask what she is reading now.",
            "ask": "\"What is it mostly about? Not one small part. The whole book.\"", "listen": "One sentence about the whole book, not one small event. Write her sentence on your whiteboard; you come back to it on Class slide 12 (mostly about is today's new idea)."}},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell it out loud", "text": "These are words you know. Spell each word out loud. Jonathan writes what you say.",
  "items": [spell("grow", "In spring, new leaves ____ on the trees.", say=True), spell("tail", "River wags her ____ when we go out.", say=True), spell("found", "Look what I ____ in the yard!", say=True)],
  "notes": {"do": "There is no new list this week: the six words are review words she may have used in her Field Guide (grow, tail, found, sleep, park, short). She spells each word out loud, letter by letter; you write exactly what she says. Then hold up your whiteboard with sleep, park and short: she reads each one, looks away, and spells it out loud.",
            "ask": "\"Which letters make the long o in grow? The long a in tail? What two letters do you hear in park? In short?\"",
            "listen": "g-r-o-w, t-a-i-l, f-o-u-n-d, then s-l-e-e-p, p-a-r-k, s-h-o-r-t. Watch for g-r-o, t-a-l-e, f-o-w-n-d and s-h-r-o-t. The new list (er, ir, ur) starts tomorrow."}},
 {"type": "tap", "kick": "Sentence Workshop", "title": "Which word joins it?", "text": "Read the sentence out loud with each word. Say the one that makes sense.",
  "items": [M("I went out to the yard ____ I wanted to count birds.", ["because", "but", "so"], 2, "<b>because</b> tells why I went out.",
              ["But shows a change. Which word tells why I went out?", "Read it out loud with so. Which word tells why I went out?"]),
            M("____ the sun went down, we came back in.", ["When", "But", "So"], 0, "<b>When</b> tells the time it happens: When the sun went down, we came back in.",
              ["But shows a change. It can not start this sentence. Try a new word.", "So tells what happens next. It can not start this sentence. Try a new word."]),
            M("I looked for a frog, ____ I did not find one.", ["but", "because", "when"], 1, "<b>but</b> shows a change: I looked, and I did not find one.",
              ["Not finding a frog is not why I looked. Which word shows a change?", "Read it out loud with when. Which word shows a change?"])],
  "notes": {"do": "Read each sentence aloud with a pause at the blank; she says it with her word, and you select her pick. Then she says one sentence of her own about the break with when, because or but.",
            "ask": "\"What does that word do in the sentence?\" \"Say one about your break.\"",
            "listen": "because tells why; When tells the time; but shows a change. Her own, for example: \"When it rained, I drew a gray sky.\" No comma goes in front of because."}},
 {"type": "learn", "kick": "Get ready", "title": "How to show it on Zoom", "text": "A reporter on camera does three things. Each one is a star.", "visual": PV(STARS),
  "steps": [{"text": "Hold the page up by your chin. Count to <b>three</b> in your head."}, {"text": "Put it down. Then read <b>two sentences</b> from it."},
            {"text": "For one page, tell <b>how</b> you counted or measured."}],
  "tip": "Jonathan can not see your page if it moves. Hold it still!",
  "notes": {"do": "Read the three stars with her. She tries it one time with the Cover: holds it up, counts to three, puts it down. This is the rubric from the teacher notes, in her words.",
            "ask": "\"Which page are you most proud of?\"", "listen": "She names a page. Tell her you will not stop her while she shows her pages; questions come at the end."}},
 {"type": "talk", "kick": "Showcase", "title": "Show your Field Guide: pages 1 to 4", "text": "Hold up each page. Count to three. Then read two sentences from it.",
  "prompts": ["<b>Cover:</b> read the title and your name.", "<b>Weather Log:</b> show the sky you drew each day.", "<b>Plant Page:</b> show your leaf. How long is it?", "<b>Animal Watch:</b> show your tally marks."],
  "starters": ["My Field Guide is called …", "On this day, the sky was …", "My leaf is about … inches long.", "In ten minutes, I saw …"],
  "notes": {"do": "About 6 minutes. She holds each page to the camera, then reads two sentences from it. Where a page has few sentences (the Cover, the Weather Log), she says two whole sentences about it. Do not stop her or fix anything. Write down her numbers as she goes: the leaf in inches and each animal's tally. You use them on Class slide 8.",
            "ask": "Only if she is stuck: \"Tell me one thing that is true on this page.\"",
            "listen": "Two whole sentences for each page. The leaf is given to the nearest inch with the word about. Start scoring the three rubric lines (0, 1 or 2 each)."}},
 {"type": "talk", "kick": "Showcase", "title": "Show your Field Guide: pages 5 to 7", "text": "Keep going! Hold up each page. Then read two sentences from it.",
  "prompts": ["<b>Animal Graph:</b> show your bar graph. Which bar is the tallest?", "<b>River and Cam's Page:</b> read two sentences.", "<b>Spring Interview:</b> who did you ask? Read one question and the answer.", "Pick <b>one number</b> in your Field Guide. Tell how you got it."],
  "starters": ["The tallest bar is …", "River and Cam …", "I asked … She said …", "I got that number by …"],
  "notes": {"do": "About 6 minutes. Same way: hold it up, count to three, read two sentences. At the end she explains one number (how she tallied for 10 minutes, or how she lined the leaf up with the 0 on the ruler). Then give one true, exact compliment for each star, and finish the rubric.",
            "ask": "\"How did you measure it? Where did you put the end of the leaf?\" \"How did you keep count for ten minutes?\"",
            "listen": "The leaf: one end at 0, read the nearest inch. The tally: one mark for each animal, in groups of five. The interview: she asked Mom or Dad two questions and wrote the answers. If the interview is not done, she can do it tonight; do not mark her down for it."}},
 {"type": "talk", "kick": "Reporter math", "title": "Your numbers", "text": "Use the numbers from <b>your</b> Field Guide. Say each answer in a whole sentence.",
  "prompts": ["Look at your <b>Animal Graph</b>. Which animal did you see the <b>most</b>? The <b>least</b>?", "How many <b>more</b> of the most than the least?", "How many animals did you see <b>in all</b>?", "Look at your <b>Weather Log</b>. Were there more sunny days or more cloudy days?"],
  "starters": ["I saw the most …", "I saw … more … than …", "In all, I saw …", "There were more … days."],
  "notes": {"do": "About 4 minutes. Write her tally numbers on your whiteboard and hold it up. She does the subtracting and adding on her paper and holds it up. This is her own data, so there is no key: check her math against the numbers she gave you.",
            "ask": "\"How did you find how many more?\" \"Is in all an add or a subtract?\"",
            "listen": "Most and least read from the graph; how many more is a subtraction; in all is an addition. If her graph has just one animal or the numbers are tiny, add your own: \"I saw 9 birds and 4 lizards. How many more birds?\""}},
 {"type": "recall", "kick": "Remember?", "title": "Round and compare", "text": "Say each answer. Jonathan enters it.",
  "items": [f_round(73, 10, say=True), f_round(462, 100, say=True), m_true(2315, 2351, 1)],
  "notes": {"do": "Light review, said out loud. She says each answer; you enter it. For the last one she reads all three lines out loud first.",
            "ask": "\"Which two tens is 73 between?\" \"Where do you start when you compare?\"",
            "listen": "70; 500; 2,315 is less than 2,351. She starts at the biggest place and stops at the tens, the first place that is different."}},
 {"type": "tap", "kick": "Remember?", "title": "Share, family, two steps", "text": "Say each answer. Use your paper for the last one.",
  "items": [f_share("Bristol counted <b>24</b> flowers in <b>3</b> pots. Each pot has the same number. How many flowers are in each pot?", 24, 3, "flowers", say=True),
            f_missing(4, 6, say=True), birds(4, 3, 5, say=True)],
  "notes": {"do": "She says each answer; you enter it. For the bird problem she writes Step 1 on her paper and holds it up before she says the answer.",
            "ask": "\"Say the four facts for 4, 6 and 24.\" \"What number is hiding in the bird problem?\"",
            "listen": f"{24 // 3}; {6}; {4 * 3}, then {4 * 3 + 5} birds. Four facts: 4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4. If one of these is shaky, note it for Lesson 48 (the January-to-March review)."}},
 {"type": "tap", "kick": "Read and prove", "title": "Grandpa's field notes", "text": "Grandpa was a reporter too! Read his notes. Then say the sentence that <b>proves</b> each answer.", "visual": PV(GNOTES),
  "items": [M("How long did Grandpa watch? Which sentence <b>proves</b> it?", ["I sat on the porch for ten minutes.", "I saw six birds and two lizards.", "I did not see one frog today."], 0,
              "He sat on the porch <b>for ten minutes</b>.", ["That tells what he saw. It does not tell how long he sat.", "That tells what he did not see. It does not tell how long he sat."]),
            M("Why did the birds fly up to the tree? Which sentence <b>proves</b> it?", ["Jake barked, so the birds flew up to the tree.", "One lizard was green, but it turned brown on the fence.", "I saw six birds and two lizards."], 2,
              "<b>Jake barked</b>, so the birds flew up. The word <b>so</b> tells what happened next.", ["That tells about a lizard. Look for the word birds and the word tree.", "That tells how many he saw. It does not tell why they flew."]),
            F("How many <b>more</b> birds than lizards did Grandpa see? ____", [6 - 2], f"He saw six birds and two lizards. 6 − 2 = <b>{6 - 2}</b> more birds.", "Find the two numbers in his notes. How many more means subtract.", "Six birds and two lizards.", "Say it")],
  "notes": {"do": "Echo reading: you read the notes aloud first, one sentence at a time, and she reads each one back. For each question she reads the proving sentence out loud; you select it. Jake is Mrs. Lane's dog.",
            "ask": "\"Read me the sentence that proves it.\" \"Which spelling word do you hear in the notes?\"",
            "listen": "She reads the right sentence each time. 6 − 2 = 4. No spelling word is in the notes; if she says so, good listening. Ask instead: \"Which joining words did Grandpa use?\" (but, so)."}},
 {"type": "learn", "kick": "First look", "title": "What is it mostly about?", "text": "Starting tomorrow, you will read texts that <b>teach</b> you things. Here is the big question.",
  "visual": BT("Main idea", "What is it MOSTLY about?"),
  "steps": [{"text": "The <b>main idea</b> is what a text is <b>mostly</b> about."}, {"text": "<b>Details</b> are small parts. They tell <b>more</b> about the main idea."},
            {"text": "Your <b>Plant Page</b> is mostly about one plant. That is its main idea."}, {"text": "How long the leaf is: that is a <b>detail</b>."}],
  "tip": "One main idea. Many details!",
  "notes": {"do": "Reveal one line at a time. She holds up her Plant Page again for lines 3 and 4. Point back to the sentence she said in Book Talk (what her book is mostly about).",
            "say": "\"You already did this today. You told me what your book is mostly about. That is a main idea. This is just a first look; we learn it step by step tomorrow.\"",
            "ask": "\"What is your Animal Watch page mostly about? Tell me one detail on it.\"",
            "listen": "Mostly about: the animals she saw in ten minutes. A detail: one animal and its tally. Do not go further today; Lesson 45 teaches it."}},
 {"type": "tap", "kick": "We do", "title": "The Green Anole", "text": "Read the text with Jonathan. Then say each answer.", "visual": ANOLE.vis(),
  "items": [mi_main(ANOLE, 1, bare=True),
            M("Which one is a <b>detail</b> from the text?", ["It can turn from green to brown.", "It can swim across a lake.", "It is as big as Cam."], 0,
              "The text says it can turn from green to brown. That is one small thing about the anole: a <b>detail</b>.",
              ["The text does not say that. A detail must be in the text.", "The text says it is about as long as your hand. That is much smaller than Cam!"]),
            mi_kind(ANOLE, 3, say=True, bare=True)],
  "notes": {"do": "Echo reading: you read the text aloud first, one sentence at a time, and she reads each one back. Say anole as uh-NO-lee. She says each answer; you select or enter it.",
            "ask": "\"Do all the sentences tell about the anole?\" \"Have you seen one in your yard? Is it in your Field Guide?\"",
            "listen": "Main idea: the green anole is a small Florida lizard. Details: its size, its color change, what it eats, where it sits. Green anoles are common in Florida yards, so she may have tallied one."}},
 {"type": "sort", "kick": "Sort it", "title": "Which main idea does it tell about?", "text": "Read each detail out loud. Say which box it goes in. Jonathan moves it.",
  "buckets": ["🦎 Lizards", "🐜 Ants"],
  "items": [{"text": "They sit in the sun on a wall.", "b": 0, "why": "Lizards sit in the sun. It tells more about lizards.", "hint": "Which animal likes to sit in the sun?"},
            {"text": "They dig long paths in the dirt.", "b": 1, "why": "Ants dig paths. It tells more about ants.", "hint": "Which animal digs paths?"},
            {"text": "They have six legs.", "b": 1, "why": "Ants are bugs with six legs. Lizards have four.", "hint": "Count the legs on a lizard."},
            {"text": "Some can turn from green to brown.", "b": 0, "why": "The green anole is a lizard. It can turn brown.", "hint": "Think of the text you just read."},
            {"text": "They have a long tail.", "b": 0, "why": "Lizards have a long tail. Ants do not.", "hint": "Which one has a tail?"},
            {"text": "They lift bits of food and take them home.", "b": 1, "why": "Ants lift food and take it to the nest.", "hint": "Which animal walks in a line with food?"}],
  "done": "Each detail tells more about one main idea!",
  "notes": {"do": "She reads each detail out loud and names the box; you move it.", "ask": "After the sort: \"Say the three details about lizards. What are they all about?\"",
            "listen": "Lizards: sun on a wall, green to brown, long tail. Ants: paths, six legs, lift food. The details are all about one thing; that one thing is the main idea."}},
 {"type": "talk", "kick": "Hands on", "title": "The main idea of my page", "text": "Get your paper and your pencil. Pick one page of your Field Guide.",
  "prompts": ["Write <b>Main idea:</b> on your paper. Then write what your page is <b>mostly</b> about.", "Write <b>Detail:</b> and one small thing from the page.", "Hold your paper up to the camera. Read it out loud."],
  "starters": ["Main idea: My page is mostly about …", "Detail: …", "One more detail is …"],
  "notes": {"do": "About 4 minutes. She picks one page (the Plant Page and River and Cam's Page work best), writes one main idea line and one detail line, and holds the paper up to the camera. She says a second detail out loud.",
            "ask": "\"Is that what the whole page is about, or just one part?\"",
            "listen": "For example: Main idea: My page is mostly about River and Cam in spring. Detail: Cam likes to dig. Accept any main idea that covers the whole page; she keeps the paper for tomorrow."}},
 {"type": "tap", "kick": "Quick check", "title": "Show me", "visual": NOSE.vis(), "items": [mi_main(NOSE, 2, bare=True), f_round(38, 10, say=True)],
  "notes": {"do": "On her own, no help. She reads the short text herself and says each answer; you enter it.", "listen": "A dog's nose is a great tool; 40."}},
 {"type": "talk", "kick": "Wrap-up", "title": "Your plan before Tuesday", "text": "Your next lesson is Lesson 45. It is tomorrow, Tuesday, in person.",
  "prompts": ["What is a <b>main idea</b>?", "What was the <b>best part</b> of being a Reporter?", "What is the <b>first</b> thing you will do tonight?"],
  "starters": ["A main idea is what a text is …", "The best part was … because …", "First I will …"],
  "notes": {"do": "Share the course page and show the task list. Tonight is light: the After-Class Lesson and 10 minutes of reading. Ask her to bring her Field Guide and her book tomorrow; you want to see the pages up close.",
            "say": "\"Tonight: the After-Class Lesson and 10 minutes of reading. That's all for tonight. Tomorrow we start main idea for real, and you get six new spelling words. Bring your Field Guide so I can see it up close.\"",
            "listen": "A main idea is what a text is mostly about. A because sentence about the break, with no comma in front of because."}},
]

# ---------------- after-class lesson ----------------
LANE = "<b>A card from Mrs. Lane</b><br>Bristol,<br>Jake and I saw you in the yard with your ruler. You looked at each leaf. You wrote in your book. You are a real reporter! Jake wants to help next time.<br>Mrs. Lane"
slides = [
 {"type": "hello", "title": "Welcome Back: On Your Own", "text": "You showed your Field Guide today! 🌼<br>Now show what you know. Get paper and a pencil.", "visual": {"kind": "emoji", "text": "🌼📒🏆"}},
 {"type": "learn", "kick": "Remember", "title": "Mostly about", "text": "Today you took a first look at a new idea.", "visual": BT("Main idea", "What is it MOSTLY about?"),
  "steps": [{"text": "The <b>main idea</b> is what a text is <b>mostly</b> about."}, {"text": "<b>Details</b> are small parts. They tell <b>more</b>."}, {"text": "Ask: do <b>all</b> the sentences tell about this?"}],
  "tip": "One main idea. Many details!"},
 {"type": "talk", "kick": "Say it", "title": "Say it out loud", "text": "Say these out loud. You can tell your mom or dad!",
  "prompts": ["Tell them <b>one thing</b> Jonathan liked in your Field Guide.", "Tell them what a <b>main idea</b> is.", "Pick a page of your Field Guide. Tell them what it is <b>mostly</b> about."],
  "starters": ["Jonathan liked …", "A main idea is …", "This page is mostly about …"]},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell it", "text": "Read the clue. Type the word. No letters to help this time!",
  "items": [spell("grow", "Plants do this in the sun. They ____.", frame=False), spell("tail", "A dog wags it. It is a ____.", frame=False),
            spell("sleep", "You do this at night in your bed. You ____.", frame=False), spell("park", "It has swings and a slide. It is a ____.", frame=False)]},
 {"type": "tap", "kick": "Sentence Workshop", "title": "Which word joins it?", "text": "Read the sentence with each word. Pick the one that makes sense.",
  "items": [M("____ I saw the lizard, I made a tally mark.", ["When", "But", "So"], 1, "<b>When</b> tells the time it happens: When I saw the lizard, I made a tally mark.",
              ["But shows a change. It can not start this sentence. Try a new word.", "So tells what happens next. It can not start this sentence. Try a new word."]),
            M("I used a ruler ____ I wanted to know how long the leaf was.", ["because", "but", "when"], 0, "<b>because</b> tells why I used a ruler.",
              ["But shows a change. Which word tells why I used a ruler?", "Read it out loud with when. Which word tells why?"])]},
 {"type": "tap", "kick": "Remember?", "title": "Numbers", "text": "Use paper if you need it.",
  "items": [f_round(26, 10), f_round(819, 100), m_true(7032, 7023, 0),
            f_share("Bristol saw <b>16</b> ducks. They swim in <b>2</b> lines. Each line has the same number. How many ducks are in each line?", 16, 2, "ducks")]},
 {"type": "tap", "kick": "Remember?", "title": "Dad's cart", "text": "Read the problem. Use the plan. Write Step 1 on your paper.", "visual": PV("<b>🛒 Dad's cart</b><br>" + a_t.q),
  "items": [mfirst(a_t, 0, bare=True), S1(a_t), S2(a_t)]},
 {"type": "tap", "kick": "First look", "title": "Bath Day", "text": "Read the text. Ask: what is it <b>mostly</b> about?", "visual": BATH.vis(),
  "items": [mi_main(BATH, 2, bare=True), mi_kind(BATH, 1, bare=True), mi_kind(BATH, 3, bare=True)]},
 {"type": "sort", "kick": "Sort it", "title": "Which main idea does it tell about?", "text": "Read each detail out loud. Tap it. Then tap the box.", "buckets": ["🐕 A walk with River", "🌼 Spring in the yard"],
  "items": [{"text": "She pulls on the leash.", "b": 0, "why": "A leash is for a walk.", "hint": "When does River have a leash on?"},
            {"text": "New leaves grow on the trees.", "b": 1, "why": "New leaves are a sign of spring.", "hint": "When do new leaves grow?"},
            {"text": "Bees come to the flowers.", "b": 1, "why": "Bees and flowers are signs of spring.", "hint": "Where do you see bees and flowers?"},
            {"text": "She stops to smell each tree.", "b": 0, "why": "River smells things on her walk.", "hint": "Who is she?"},
            {"text": "The days get warm.", "b": 1, "why": "Warm days are a sign of spring.", "hint": "This one is about the days, not a dog."},
            {"text": "We go down the road and back.", "b": 0, "why": "That is where the walk goes.", "hint": "Where do you go down the road and back?"}],
  "done": "Each detail tells more about one main idea!"},
 {"type": "tap", "kick": "Read and prove", "title": "A card from Mrs. Lane", "text": "Read the card. Find the sentence that <b>proves</b> each answer.", "visual": PV(LANE),
  "items": [M("What did Bristol use to measure? Which sentence <b>proves</b> it?", ["Jake and I saw you in the yard with your ruler.", "You wrote in your book.", "Jake wants to help next time."], 1,
              "She had her <b>ruler</b>. A ruler is for measuring.", ["That tells she wrote. It does not tell what she used to measure.", "That tells about Jake. It does not tell what she used to measure."]),
            M("Bristol looked closely. Which sentence <b>proves</b> it?", ["You looked at each leaf.", "You are a real reporter!", "Jake wants to help next time."], 2,
              "She looked at <b>each</b> leaf. That is looking closely.", ["That tells what Mrs. Lane thinks. Which sentence tells what Bristol did?", "That tells about Jake. Which sentence tells what Bristol did?"])]},
 {"type": "recall", "kick": "Remember?", "title": "Sentences and stories",
  "items": [M("Which one is a <b>whole sentence</b>?", ["The green lizard sat on the wall.", "The green lizard on the wall.", "Sat on the wall in the sun."], 0, "It has a <b>who</b> (the green lizard) and a <b>what happens</b> (sat on the wall).",
              ["It has a who, but it does not tell what the lizard did.", "It tells what happened, but who sat on the wall?"]),
            F("<i>Cam did not want a bath. He hid. Then he saw that the water was warm. Now he likes his bath.</i><br>Who is telling it: someone <b>in</b> the story or <b>out</b> of the story? Type <b>in</b> or <b>out</b>. ____", ["out", "out of the story"],
              "The clue words are <b>he</b> and <b>his</b>. A narrator <b>out</b> of the story tells it.", "Look for the clue words: I, me, my, we mean in. He, she, they mean out.", "Find the word he.", "in or out")]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]

# ---------------- packet ----------------
LEAF = "<b>Leaves</b><br>Leaves are not all the same. Some are long and thin. Some are round. Some have sharp points."
packet = {"title": "Welcome Back, Reporter!", "pages": [[
  {"title": "Part 1: Reporter", "directions": "Use your Spring Field Guide.",
   "items": [{"type": "write", "text": "1. What is the best thing you found? Write two true sentences about it.", "lines": 2}]},
  {"title": "Part 2: Round and compare", "directions": "Round each number. Then write &gt;, &lt; or = in the circle.",
   "items": [{"type": "fill", "text": "2. 62 to the nearest 10: ________ &nbsp;&nbsp;&nbsp; 3. 381 to the nearest 100: ________", "lines": 0},
             {"type": "fill", "text": "4. 1,406 ◯ 1,460 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 5. 5,821 ◯ 5,812", "lines": 0}]},
  {"title": "Part 3: Share and fact family", "directions": "Write the answer.",
   "items": [{"type": "fill", "text": "6. Bristol has 27 seeds. She puts the same number in each of 3 pots. Each pot gets ______ seeds.", "lines": 0},
             {"type": "fill", "text": "7. 5 × 8 = 40, so 40 ÷ 8 = ______ &nbsp;&nbsp;&nbsp; 8. 7 × 6 = 42, so 42 ÷ 7 = ______", "lines": 0}]}],
 [{"title": "Part 4: Two steps", "directions": "Write Step 1. Then write Step 2.",
   "items": [{"type": "fill", "text": "9. Bristol saw 2 birds each day for 6 days. On the last day she saw 4 more birds. How many birds did she see in all?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; ______ birds", "lines": 0}]},
  {"title": "Part 5: Mostly about", "directions": "Read the text." + box(LEAF),
   "items": [{"type": "choice", "text": "10. What is it mostly about?", "options": ["Leaves are not all the same.", "Some leaves are round."]},
             {"type": "problem", "text": "11. Copy one detail from the text.", "lines": 1}]},
  {"title": "Part 6: Spell it", "directions": "Write a word from the word bank. One word is left over.",
   "items": [{"type": "bank", "words": ["grow", "tail", "found", "sleep", "park", "short"]},
             {"type": "fill", "text": "12. River wags her ____________.", "lines": 0},
             {"type": "fill", "text": "13. I ____________ a bug under a rock.", "lines": 0},
             {"type": "fill", "text": "14. The dogs ____________ on the rug.", "lines": 0},
             {"type": "fill", "text": "15. Weeds ____________ fast in spring.", "lines": 0},
             {"type": "fill", "text": "16. We ran at the ____________.", "lines": 0}]}]]}
key = [("1", "Two whole, true sentences about one thing from her Field Guide. Check capital letters and end marks."),
       ("2", "60"), ("3", "400"), ("4", "1,406 < 1,460 (the tens: 0 is less than 6)"), ("5", "5,821 > 5,812 (the tens: 2 is more than 1)"),
       ("6", f"{27 // 3} (27 ÷ 3 = {27 // 3})"), ("7", f"{40 // 8}"), ("8", f"{42 // 7}"),
       ("9", f"Step 1: 6 × 2 = {6 * 2}. Step 2: {6 * 2} + 4 = {6 * 2 + 4}. She saw {6 * 2 + 4} birds."),
       ("10", "Leaves are not all the same."), ("11", "Any one of: Some are long and thin. Some are round. Some have sharp points."),
       ("12", "tail"), ("13", "found"), ("14", "sleep"), ("15", "grow"), ("16", "park (short is left over)")]
assert f_round(62, 10)["answers"] == ["60"] and f_round(381, 100)["answers"] == ["400"] and cmp_sign(1406, 1460) == "<" and cmp_sign(5821, 5812) == ">"

teacher = {
 "objective": "Welcome back from spring break. Bristol shows her Spring Field Guide on camera: she holds each of the 7 pages up (" + ", ".join(PAGES) + ") and reads two sentences from each, and she explains one number she counted or measured. She does a light mixed review out loud (round and compare, sharing equally, a fact family, one two-step problem) and uses the numbers from her own Animal Graph. She takes a first look at the next unit's idea: the main idea is what a text is mostly about, and details tell more. Review spelling words are spelled out loud. Showcase. It is on Zoom: she works with her Field Guide and paper at home and says her answers; you tap and type.",
 "materials": ["Zoom with screen share (open the <b>Class lesson</b> from the course page, code 9110)",
               "At her home: her Spring Field Guide, all 7 worksheet pages (" + ", ".join(PAGES) + "). She did it over the break. If a page is missing, she shows what she has.",
               "At her home, things she gets herself: 2 sheets of paper, a pencil, her book",
               "Your own whiteboard and marker to hold up to the camera (her tally numbers, three spelling words)",
               "The Lesson 44 Practice and Packet are not on a task list. They are extra review if you want to assign them."],
 "plan": [
  {"time": "0:00–0:03", "block": "Welcome back", "do": "Class slide 1. Share your screen. Check her Field Guide, paper, pencil and book. The best thing she saw outside."},
  {"time": "0:03–0:09", "block": "Book Talk", "do": "Class slide 2. What she read over the break; one sentence out loud; what her book is mostly about."},
  {"time": "0:09–0:15", "block": "Word and Sentence Workshop", "do": "Class slides 3–4. She spells the six review words out loud and you write; then when, because and but, and one sentence of her own about the break."},
  {"time": "0:15–0:17", "block": "Get ready", "do": "Class slide 5. The three reporter stars; she tries holding up the Cover."},
  {"time": "0:17–0:29", "block": "Showcase: the Spring Field Guide", "do": "Class slides 6–7. She holds each of the 7 pages to the camera and reads two sentences from each; she explains one number. Score the rubric."},
  {"time": "0:29–0:33", "block": "Reporter math: her numbers", "do": "Class slide 8. Most, least, how many more and in all from her own Animal Graph; her Weather Log."},
  {"time": "0:33–0:39", "block": "Light mixed review", "do": "Class slides 9–10. Round and compare; share equally, a fact family and one two-step problem. She says; you enter it."},
  {"time": "0:39–0:43", "block": "Read and prove: Grandpa's field notes", "do": "Class slide 11. Echo reading: you read the notes aloud first, she reads them back. She reads the proving sentence out loud."},
  {"time": "0:43–0:52", "block": "First look: main idea", "do": "Class slides 12–14. What is it mostly about; The Green Anole with echo reading; details sorted under two main ideas."},
  {"time": "0:52–0:55", "block": "Hands on: the main idea of my page", "do": "Class slide 15. She writes a main idea line and a detail line for one Field Guide page and holds it up."},
  {"time": "0:55–0:58", "block": "Quick check", "do": "Class slide 16. On her own. She says; you enter it."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 17. Show the task list: tonight the After-Class Lesson and 10 minutes of reading. Lesson 45 is Tuesday, in person."}],
 "watch": ["Waving the page at the camera or reading from behind it. Say: \"Hold it by your chin. Count to three. Then put it down and read.\"",
           "One-word answers about a page (\"birds\"). Ask: \"Tell me in a whole sentence, like a reporter.\"",
           "How many more: adding the two numbers. Ask: \"Is the answer bigger than the most? Can that be right?\"",
           "Rounding 462 to 400 because of the 4. Ask: \"Which two hundreds is it between? Is 62 more than half?\"",
           "Giving one detail as the main idea (\"It eats bugs\"). Ask: \"Is the whole text about bugs, or is that one small part?\"",
           "A main idea that is not in the text at all. Ask: \"Which sentences tell about that?\"",
           "Spelling out loud: g-r-o, t-a-l-e, f-o-w-n-d, s-h-r-o-t.",
           "A break in routine after nine days off. Keep the pace easy today; the aim is a proud return and a light review."],
 "packet_key": [{"item": i, "answer": a} for i, a in key],
 "notes": "Today is a welcome back and a showcase, so it is light on new work. <b>Field Guide rubric</b> (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log): 1. She holds each page still so it can be seen, and her voice is loud and clear. 2. She reads or says two whole sentences for each page. 3. She explains one number: what she counted or measured and how she did it. The Field Guide has 7 worksheet pages: " + ", ".join(PAGES) + ". She was the Reporter: she drew the sky each day on the Weather Log, measured a leaf to the nearest inch, tallied animals for 10 minutes and made a bar graph, wrote River and Cam's Page, and asked Mom or Dad two interview questions. If a page is not done, score what she shows; she can finish it tonight. Class slide 8 uses her own numbers, so it has no key: write her tally on your whiteboard and check her adding and subtracting against it. The mixed review (Class slides 9 and 10) is short on purpose; note anything shaky for Lesson 48, the January-to-March review. The main idea work is a first look only: what a text is mostly about, and details tell more. Lessons 45 to 47 teach it (with headings and captions), so do not go further today. The class texts are read with echo reading: you read each sentence aloud first, she reads it back (anole is said uh-NO-lee). The texts she reads on her own tonight are four short sentences with words she can sound out. Spelling today is review words, spelled out loud (grow, tail, found, sleep, park, short); the new list (er, ir, ur) starts in Lesson 45. Tonight is light: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and 10 minutes of reading. The Lesson 44 Practice and Packet are not on any task list (Lesson 45 assigns only its own work); they are extra review, and the family would print the packet at home. All of today's hands-on work uses her Field Guide plus paper and a pencil she gets herself; no one at home has to set anything up. Ask her to bring the Field Guide and her book to Lesson 45 (Tuesday, in person). If she scores under 85 on Show What You Know, look at which questions she missed: the review misses go on your Lesson 48 list, and a main idea miss is expected at a first look and is taught tomorrow. She retakes it (new set) after Lesson 45. Promotion skill this lesson moves: Nonfiction: text features, main idea and details (a first look), with a mixed review of earlier skills.",
}

L = {"student": "bristol", "n": 44, "title": "Welcome Back: My Spring Field Guide", "goal": "I can show my Field Guide and tell what a text is mostly about.",
 "card": {"desc": "<b>Welcome back from spring break.</b> Bristol shows her Spring Field Guide on camera: she holds up each of the 7 pages, reads two sentences from each, and explains one number she counted or measured. A light mixed review is said out loud, and she takes a <b>first look at main idea</b>: what a text is mostly about, with details that tell more. It is on Zoom: she works with her Field Guide and paper at home and says her answers."},
 "win": "Welcome back, Reporter! Great work! 🌼📒",
 "slides": slides, "practice": {"intro": "Three tries on each one. Only your first try counts. Use paper. For a text, ask: what is it mostly about?", "questions": practice},
 "packet": packet, "teacher": teacher,
 "tasks": ["Monday night: do the <a href=\"lesson-44.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
           "Monday night: read your chapter book for <b>10 minutes</b>.",
           "Lesson 45 is <b>Tuesday, in person</b>. Bring your Field Guide and your book."],
 "also": [], "teach": {"slides": teach}, "ra_noq": True}
save(L)
