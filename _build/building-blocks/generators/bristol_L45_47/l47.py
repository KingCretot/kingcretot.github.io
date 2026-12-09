import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *

DOLPHIN = "<b>🐬 Dolphins Stick Together</b><br>Dolphins live in groups. A group is called a pod. The dolphins in a pod swim together. They hunt for fish together. They help keep the young ones safe." + pic("🐬", "Two dolphins leap out of the water.")
ARMA = "<b>🐾 Heading: ?</b><br>An armadillo is a great digger. It has sharp claws. It digs in the dirt for bugs to eat. It digs a burrow to sleep in."
STRIPS = "<b>Your five strips</b><br>1. It dives down fast.<br>2. A pelican is good at catching fish.<br>3. Grandma grows beans.<br>4. It flies over the water and looks for fish.<br>5. It scoops up fish in its big bill."
GRANDMA = "<b>📱 From Grandma</b><br>Hi Bristol! I put a bird feeder in my yard. First a red bird came. Then a blue jay came. A squirrel tried to get the seeds too! Come see it on Sunday." + pic("🐦", "The red bird eats seeds at my feeder.")
CRANE = "<b>🐦 A Tall Florida Bird</b><br>The sandhill crane is easy to spot. It is tall and gray. It has a red patch on its head. It has a very loud call."
LANE = "<b>💌 A card from Mrs. Lane</b><br>Dear Bristol,<br>Thank you for your help with Jake! You fed him each day. You gave him fresh water. You took him out for a walk. He was a happy dog. You did a great job.<br>Mrs. Lane"
PKBOX = box("<b>Heading: ______________________</b><br>Cam is a good helper. He brings the paper in. He finds lost socks. He barks when the mail comes.<br><span style=\"font-size:26px\">🧦</span> <i>Cam has a sock in his mouth.</i>")

assert 2 + 2 == 4 and 4 * 5 == 20 and 7 * 8 == 56 and 56 // 8 == 7 and 3 * 4 == 12 and 20 - 12 == 8

def Z(q):
    """Zoom class item: she says it, Jonathan enters it."""
    q = dict(q)
    if q.get("type") == "fill": q["placeholder"] = "Say it"
    return q
def zsp(w, sent):
    q = spell(w, sent); q["placeholder"] = "Word"
    return q
def ending(start, good, bad1, bad2, a, n1, n2):
    return M(start + " ____", [good, bad1, bad2], a, f"The two parts must fit. <b>{start} {good}</b>", [n1, n2])
def hc(words, k, ans, **pk):
    d = T[k]
    return F(f"<i>{words}</i><br>In <b>{d['t']}</b>, are these words the heading or the caption? Type <b>heading</b> or <b>caption</b>. ____", [ans, "the " + ans, "a " + ans],
             ("These words are on top. They are the <b>heading</b>." if ans == "heading" else "These words are under the picture. They are the <b>caption</b>."),
             "The heading is on top. The caption is under the picture.", "Find the words in the text. Are they on top or under the picture?", ph="heading or caption", visual=V(k, **pk))

teach = [
 {"type": "hello", "title": "Main Idea: Prove It", "text": "Today you <b>prove</b> what you know! 🏆<br>New texts. You say the <b>main idea</b> in your own words, and you use the <b>heading</b> and the <b>caption</b>.",
  "visual": EM("🏆🐬📰"),
  "notes": {"do": "Share your screen. Check that she has, next to her: the envelope you sent home on Thursday (5 numbered pelican strips), her fact page from Thursday, 2 sheets of paper, a pencil and her book. She gets the paper and pencil herself. If the envelope is lost, the five sentences are on Class slide 10 and she copies them on paper, one on each line, then tears or folds the lines apart.",
            "say": "\"On Tuesday you found the main idea and the details. On Thursday you used the heading and the caption. Today you put it all together, and you say your answers out loud.\"",
            "ask": "\"What is a main idea? Where is a heading? Where is a caption?\"",
            "listen": "The main idea is what the text is mostly about. The heading is on top. The caption is under the picture."}},
 {"type": "talk", "kick": "Book Talk", "title": "Main idea and two details", "text": "Think about your chapter book.",
  "prompts": ["What happened in your chapter book since Thursday?", "Hold up your page. Read one sentence out loud.", "What is that chapter <b>mostly</b> about? Say one sentence. Then give <b>two details</b>."],
  "starters": ["Since Thursday, …", "It is mostly about …", "One detail is … One more detail is …"],
  "notes": {"do": "About 6 minutes. She holds the page up to the camera and reads one sentence. " + BOOK,
            "ask": "\"What is the chapter mostly about? One sentence.\" \"Now give me two details that tell more.\"",
            "listen": "One whole sentence for the big thing that happened, then two smaller things from the chapter. If she lists small things first, say: \"Those are details. What do they add up to?\""}},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell it out loud", "text": "Spell each word out loud. Jonathan writes what you say.",
  "items": [zsp("bird", "🐦 Grandma saw a red ____ at the feeder."), zsp("her", "👩 Jade has ____ book."), zsp("first", "🥇 Who will go ____?"),
            zsp("fur", "🐕 A cat has ____."), zsp("girl", "👧 Bristol is a smart ____."), zsp("turn", "🔄 ____ left at the stop sign.")],
  "notes": {"do": "This is the out-loud spelling check for the week. Say each word, then read the sentence, then say the word again. She spells it out loud, letter by letter; you enter exactly what she says. Only her first try counts: write down how many of the 6 she spelled right on the first try. If she misses one, she writes it on her paper, holds it up, and spells it again.",
            "say": "1. bird: Grandma saw a red bird at the feeder. 2. her: Jade has her book. 3. first: Who will go first? 4. fur: A cat has fur. 5. girl: Bristol is a smart girl. 6. turn: Turn left at the stop sign.",
            "listen": "b-i-r-d, h-e-r, f-i-r-s-t, f-u-r, g-i-r-l, t-u-r-n. 5 or 6 right on the first try is the goal. Record the out-loud score out of 6 in her Weekly Score Log. The typed check for the same six words is in tonight's After-Class Lesson, on her own laptop; tell her so. Watch for b-u-r-d, h-u-r, f-e-r-s-t, f-e-r, g-e-r-l and t-e-r-n."}},
 {"type": "talk", "kick": "Sentence Workshop", "title": "Say your own if sentences", "text": "Say each sentence out loud. Jonathan writes what you say.",
  "prompts": ["Finish it: <b>If I had three dogs, …</b>", "Finish it: <b>If it is hot on Saturday, …</b>", "Flip this one. Put the if part last: <b>If River sees a cat, she barks.</b>", "Say one <b>if</b> sentence of your own about a Florida animal."],
  "starters": ["If I had three dogs, …", "River barks if …", "If you see a …, …"],
  "notes": {"do": "About 4 minutes. Write each sentence she says on your whiteboard and hold it up. For each one she tells you if it needs a comma and where it goes.",
            "ask": "\"Does this one need a comma? Where?\" \"Why does the flipped one have no comma?\"",
            "listen": "Each sentence has an if part and a what-happens part. If first: a comma after the if part. Flipped: \"River barks if she sees a cat.\" with no comma. Her animal sentence can use a fact from the unit (If you see a gator, stay far back)."}},
 {"type": "recall", "kick": "Remember?", "title": "Helpers, and a fact",
  "items": [Z(F("The words under a picture are called the ____.", ["caption", "the caption", "a caption"], "The words under a picture are the <b>caption</b>.", "The heading is on top. What is under a picture?", "It starts with c.")),
            Z(F("River gets <b>2</b> treats a day. Cam gets <b>2</b> treats a day. How many treats do the two dogs eat in <b>5</b> days?", ["20"], "Step 1: 2 + 2 = 4 treats a day. Step 2: 4 × 5 = <b>20</b> treats.", "Two steps. First find the treats for one day.", "Step 1: 2 + 2 = 4. Now find 5 days."))],
  "notes": {"do": "Check her Lesson 46 After-Class score and weekend work first. She says each answer; you enter it. If Thursday's score is under 85, do Two Dogs, Two Bowls out loud first: read it to her from the Lesson 46 After-Class Lesson, and she says a heading and the main idea.",
            "listen": "caption; 2 + 2 = 4, then 4 × 5 = 20. She can write the two steps on her paper and hold it up."}},
 {"type": "sort", "kick": "Sort it", "title": "Heading, main idea or detail?", "text": "Read each one out loud. Say which box it goes in. Jonathan moves it.", "buckets": ["🏷️ Heading", "🟦 Main idea", "🔹 Detail"],
  "items": [{"text": "A manatee is a big, gentle Florida animal.", "b": 1, "why": "A whole sentence that tells what the text is mostly about: the main idea.", "hint": "Is it a short title, the big sentence, or one small part?"},
            {"text": "The Manatee", "b": 0, "why": "A short title for the top of the page: the heading.", "hint": "Is it a short title, the big sentence, or one small part?"},
            {"text": "It eats sea grass and other plants.", "b": 2, "why": "It tells one thing about the manatee: a detail.", "hint": "Is it a short title, the big sentence, or one small part?"},
            {"text": "He finds lost socks.", "b": 2, "why": "It tells one way Cam helps: a detail.", "hint": "Is it a short title, the big sentence, or one small part?"},
            {"text": "Cam the Helper", "b": 0, "why": "A short title for the top of the page: the heading.", "hint": "Is it a short title, the big sentence, or one small part?"},
            {"text": "Cam is a good helper.", "b": 1, "why": "A whole sentence that tells what the text is mostly about: the main idea.", "hint": "Is it a short title, the big sentence, or one small part?"}],
  "done": "Heading on top, then the main idea, then the details!",
  "notes": {"do": "She reads each card out loud and names the box; you move it. The cards come from two texts she has seen: the manatee cards from Tuesday and the Cam text from Thursday.",
            "ask": "\"How is a heading different from a main idea?\"", "listen": "A heading is a short title, not a whole sentence. A main idea is a whole sentence. Headings: The Manatee, Cam the Helper. Main ideas: the two big sentences. Details: sea grass, lost socks."}},
 {"type": "learn", "kick": "Learn", "title": "Say it in your own words", "text": "Today you do not just pick the main idea. You <b>say</b> it.",
  "steps": [{"text": "<b>Look</b> at the helpers: the heading and the caption."}, {"text": "<b>Read</b> the text."}, {"text": "Ask: <b>who or what</b> is it about? That is the topic."},
            {"text": "Ask: <b>what about it?</b> Say one whole sentence. That is the main idea."}, {"text": "<b>Check:</b> do the details tell more about your sentence?"}],
  "tip": "Topic + what about it = the main idea.",
  "notes": {"do": "Reveal one line at a time. She reads each line back to you. Model it once with her own guide: \"Who or what? River and Cam. What about them? They need care each day. Main idea: River and Cam need care each day.\"",
            "say": "\"You do not have to use the words in the text. If your sentence fits all the details, it is a good main idea.\"",
            "ask": "\"What two things do you ask?\"", "listen": "Who or what is it about? What about it? Keep this to 3 minutes; the next slide is where she does it."}},
 {"type": "tap", "kick": "We do", "title": "Dolphins Stick Together", "text": "Look at the helpers. Read the text with Jonathan. Then say your answers.", "visual": PV(DOLPHIN),
  "items": [Z(F("Who or what is the text about? Say the <b>topic</b> in one word. ____", ["dolphins", "dolphin"], "Every sentence is about <b>dolphins</b>.", "What animal is in the heading and in every sentence?", "The heading starts with this word.")),
            M("What is the text <b>mostly</b> about?", ["Dolphins live and work in groups.", "A group is called a pod.", "Dolphins are gray."], 1, "<b>Dolphins live and work in groups.</b> They swim, hunt and keep the young safe together. The heading, Dolphins Stick Together, gave a hint.",
              ["That is one detail. What do all the sentences tell about?", "The text does not say that. Read it again."]),
            Z(F("Look at the caption. How many dolphins leap out of the water? ____", ["2", "two"], "The caption says: <b>Two</b> dolphins leap out of the water.", "The caption is the words under the picture.", "It is the first word of the caption.")),
            Z(F("Find a key detail. A group of dolphins is called a ____.", ["pod", "a pod"], "The text says: A group is called a <b>pod</b>.", "Listen to the second sentence again.", "It is a short word. It starts with p."))],
  "notes": {"do": "She reads the heading and the caption out loud first. Then echo reading: you read the text aloud, one sentence at a time, and she reads it back. Before you show the choices for the second item, cover them with your hand or scroll so only the text shows, and ask her to say the main idea in her own sentence. Then she picks; you select it.",
            "ask": "\"Who or what? What about them? Say it in one sentence.\" \"Give me two details that tell more.\"",
            "listen": "Her own sentence can be: Dolphins do things together. Dolphins live in groups. Any sentence that fits all the details is right. Details: they swim together, hunt together, keep the young safe. The facts are true: dolphins live in groups called pods."}},
 {"type": "tap", "kick": "Fix it", "title": "Catch Grandpa's mistakes", "text": "Grandpa made mistakes on purpose. Say what went wrong.",
  "items": [M("Grandpa read <b>Dolphins Stick Together</b>. He says the main idea is <b>A group is called a pod.</b> What went wrong?", ["He picked one detail, not the main idea.", "He picked a thing that is not in the text.", "Nothing. Grandpa is right."], 0,
              "A group is called a pod is just <b>one detail</b>. The main idea is that dolphins live and work in groups.", ["It is in the text. But is it what the whole text is about?", "Do the other sentences all tell more about the word pod? No. Look again."]),
            M("<i>Mom waters the plants. Dad cuts the grass. Bristol rakes the leaves.</i><br>Grandpa says the main idea is <b>Dad likes trucks.</b> What went wrong?", ["He picked a thing that is not in the text.", "He picked one detail, not the main idea.", "Nothing. Grandpa is right."], 2,
              "The text does not say a thing about trucks. A main idea comes from the text: <b>The family takes care of the yard.</b>", ["A detail is in the text. Is Dad likes trucks in the text?", "Read the three sentences again. Is there a truck?"]),
            M("<i>A bird bath helps birds. They drink from it. They wash in it.</i><br>Grandpa says the main idea is <b>birds</b>. What went wrong?", ["He said only the topic. A main idea is a whole sentence.", "He picked a thing that is not in the text.", "Nothing. Grandpa is right."], 1,
              "<b>birds</b> is only the topic. The main idea is a whole sentence: <b>A bird bath helps birds.</b>", ["Birds are in the text. But is one word a main idea?", "One word is a topic. What does a main idea need to be?"])],
  "notes": {"do": "Read each one aloud, with Grandpa's answer. She says what went wrong; you select her pick. Then she says the right main idea for each one in a whole sentence.",
            "ask": "\"What did Grandpa do?\" \"So what is the main idea? Say it.\"",
            "listen": "1: one detail; Dolphins live in groups. 2: not in the text; The family takes care of the yard (her own words are fine: They all work in the yard). 3: only the topic; A bird bath helps birds."}},
 {"type": "talk", "kick": "Hands on", "title": "Build it with your strips", "text": "Get your envelope. Lay out your five strips.", "visual": PV(STRIPS),
  "prompts": ["Read all five strips out loud.", "Hold up the <b>main idea</b> strip. Put it on top.", "Put the <b>detail</b> strips under it. One strip does <b>not belong</b>. Hold it up.", "Write a <b>heading</b> on your paper. Hold it up to the camera."],
  "starters": ["The main idea is strip …", "Strip … does not belong because …", "My heading is …"],
  "notes": {"do": "About 6 minutes. She lays the strips on her table at home, puts the main idea on top and the details under it, and sets one strip aside. She holds each one up to the camera as she talks, and says its number. Then she writes a heading on her paper and holds it up.",
            "ask": "\"How do you know strip 2 is the main idea?\" \"Why does strip 3 not belong? Use because.\"",
            "listen": "Main idea: strip 2 (A pelican is good at catching fish). Details: strips 1, 4 and 5. Does not belong: strip 3 (Grandma grows beans), because it is not about the pelican. Her heading names the pelican or the fishing (The Pelican, A Fishing Bird). The pelican facts are true: it flies over the water, dives and scoops up fish in its big bill."}},
 {"type": "tap", "kick": "We do", "title": "Name that text", "text": "This text has no heading. Read it with Jonathan. Say a heading for it.", "visual": PV(ARMA),
  "items": [M("Which <b>heading</b> fits best?", ["A Great Digger", "Sharp Claws", "A Fast Swimmer"], 2, "<b>A Great Digger</b> fits every sentence: the claws, the bugs in the dirt and the burrow are all about digging.",
              ["That fits just one sentence. A heading fits the <b>whole</b> text.", "The text does not tell about swimming. Read it again."]),
            Z(F("<b>It digs a burrow to sleep in.</b><br>Is this sentence the main idea or a detail? Say <b>main idea</b> or <b>detail</b>. ____", ["detail", "a detail", "key detail"], "It tells one thing the armadillo digs. It is a <b>detail</b>.", "Does it tell about the whole text, or one small part?", "The main idea is the first sentence here.")),
            Z(F("Find a key detail. What does the armadillo dig for in the dirt? ____", ["bugs", "bug", "bugs to eat"], "The text says: It digs in the dirt for <b>bugs</b> to eat.", "Listen to the third sentence again.", "It starts with b."))],
  "notes": {"do": "Echo reading first (armadillo and burrow: say them, she says them back; she met burrow on Thursday). Before the first item, she says her own heading and you write it on your whiteboard. Then she picks from the three; you select it.",
            "ask": "\"What heading would you give it? Why?\" \"Why is Sharp Claws not the best one?\"",
            "listen": "Her heading names the armadillo or the digging. Sharp Claws fits only one sentence. Then detail; bugs. Armadillos live in Florida, dig for bugs and sleep in burrows."}},
 {"type": "talk", "kick": "Show it", "title": "Your fact page", "text": "Get the fact page you made on Thursday. Hold it up to the camera.",
  "prompts": ["Read your <b>heading</b>.", "Read your <b>main idea</b> and your <b>two details</b>.", "Read your <b>caption</b>. What does it tell about?", "Say one more detail you could add."],
  "starters": ["My heading is …", "My main idea is …", "One more detail is …"],
  "notes": {"do": "About 3 minutes. She holds the page up and reads it in a loud, clear voice. If she does not have the page, she says a heading, a main idea and two details about River out loud.",
            "ask": "\"Do your details tell more about your main idea?\" \"What new detail fits?\"",
            "listen": "Her details and her new detail all fit her main idea. Her caption tells about her picture. Praise one thing by name."}},
 {"type": "tap", "kick": "Read and prove", "title": "A message from Grandma", "text": "Look at the picture and the caption. Read the message. Then say the sentence that <b>proves</b> each answer.", "visual": PV(GRANDMA),
  "items": [M("Not just birds like the seeds. Which sentence <b>proves</b> it?", ["A squirrel tried to get the seeds too!", "Then a blue jay came.", "First a red bird came."], 2, "<b>A squirrel tried to get the seeds too!</b> A squirrel is not a bird.",
              ["A blue jay is a bird. Which sentence tells about an animal that is not a bird?", "A red bird is a bird. Which sentence tells about an animal that is not a bird?"]),
            M("Grandma wants Bristol to visit. Which sentence <b>proves</b> it?", ["Come see it on Sunday.", "I put a bird feeder in my yard.", "Then a blue jay came."], 0, "<b>Come see it on Sunday.</b> Grandma asks Bristol to come.",
              ["That tells what Grandma did. Which sentence asks Bristol to come?", "That tells about a bird. Which sentence asks Bristol to come?"]),
            Z(F("Look at the caption. What does the red bird eat? ____", ["seeds", "seed"], "The caption says: The red bird eats <b>seeds</b> at my feeder.", "The caption is the words under the picture.", "It starts with s.")),
            M("What is the message <b>mostly</b> about?", ["Animals come to Grandma's new bird feeder.", "A blue jay is blue.", "Grandma wants a pet bird."], 1, "<b>Animals come to Grandma's new bird feeder.</b> The red bird, the blue jay and the squirrel are the details.",
              ["The message does not say that, and it would be just one small part.", "The message does not say that. Read it again."])],
  "notes": {"do": "Echo reading: you read the message aloud first, one sentence at a time, and she reads it back. For each prove question she reads the proving sentence out loud; you select it. Before the last item, she says the main idea in her own sentence.",
            "ask": "\"Read me the sentence that proves it.\" \"Which two spelling words are in the message?\"",
            "listen": "She reads the right sentence each time. The spelling words are first and bird. Her own main idea can be: Grandma has a new bird feeder."}},
 {"type": "tap", "kick": "Quick check", "title": "Show me", "visual": PV(CRANE),
  "items": [M("What is the text <b>mostly</b> about?", ["The sandhill crane is easy to spot.", "It has a red patch on its head.", "Cranes eat fish."], 1, "<b>The sandhill crane is easy to spot.</b> Tall, gray, a red patch and a loud call are the details that tell why.",
              ["That is one detail. What do all the sentences tell about?", "The text does not say that. Read it again."]),
            Z(F("Say two key details that help you spot a sandhill crane. One of them: it has a ____ patch on its head.", ["red", "a red"], "The text says: It has a <b>red</b> patch on its head.", "Look at the third sentence.", "It is a color."))],
  "notes": {"do": "On her own, no help. She reads the text herself from your shared screen. Tell her the words sandhill crane if she is stuck on them, nothing more. She says each answer; you enter it.",
            "listen": "The sandhill crane is easy to spot; red. Her two details can be any two of: tall and gray, a red patch, a loud call. Sandhill cranes are real Florida birds; she may have seen them in a field or a yard."}},
 {"type": "talk", "kick": "Wrap-up", "title": "Your plan before Tuesday", "text": "Your next lesson is Lesson 48, on Tuesday, in person.",
  "prompts": ["What two things do you ask to find the <b>main idea</b>?", "What do the <b>heading</b> and the <b>caption</b> do?", "What is the <b>one</b> thing you will do tonight?"],
  "starters": ["I ask … and …", "The heading … The caption …", "Tonight I will …"],
  "notes": {"do": "Share the course page and show the task list. Tonight is light: only the After-Class Lesson. Tell her it has her typed spelling check for the six words and then Show What You Know, and that she does it on her own laptop.",
            "say": "\"Tonight: the After-Class Lesson. That's all. Do your best on the first try of each spelling word. Tomorrow we play a big review game of all you learned since January.\"",
            "listen": "Who or what is it about? What about it? The heading gives a hint about the main idea; the caption tells about the picture."}},
]

c = [
 [q_main("heron", 1, cap=True), q_cap("heron"), q_rec("heron", cap=True), q_head("bats", 2), q_mord("bats", 2), q_nb("hens", 0), q_topic("hens"), spell("girl", "👧 My dog River is a ____.")],
 [q_main("raccoon", 0, cap=True), q_cap("raccoon"), q_rec("raccoon", cap=True), q_head("sun", 1), q_mord("sun", 0), q_nb("ladybug", 2), q_topic("ladybug"), spell("first", "🥇 March comes ____. Then April comes.")],
 [q_main("boat", 2, cap=True), q_cap("boat"), q_rec("boat", cap=True), q_head("woodpecker", 0), q_mord("woodpecker", 1), q_nb("cows", 1), q_topic("cows"), spell("fur", "🐕 A dog has ____. A fish has scales.")],
]

def chk(w, sent):
    q = spell(w, sent); q["no"] = "Say the word slowly. Is it er, ir or ur? Think of how the word looks."
    return q
slides = [
 {"type": "hello", "title": "Main Idea: On Your Own", "text": "You proved it out loud with Jonathan. Now prove it on your own! 🏆<br>First comes your <b>spelling check</b>. Then new texts.", "visual": EM("🏆✏️📰")},
 {"type": "learn", "kick": "Remember", "title": "Find the main idea", "text": "Look at the helpers. Then ask two things.", "visual": BT("Who or what? What about it?"),
  "steps": [{"text": "The <b>heading</b> is on top. The <b>caption</b> is under the picture."}, {"text": "Ask: <b>who or what</b> is it about? Then: <b>what about it?</b> That is the main idea."},
            {"text": "The <b>key details</b> tell more. A sentence about a new thing does <b>not belong</b>."}],
  "tip": "One detail is not the main idea. One word is not the main idea."},
 {"type": "talk", "kick": "Say it", "title": "Say it out loud", "text": "Say these out loud. You can tell your mom or dad!",
  "prompts": ["Tell them the <b>main idea</b> of your five pelican strips.", "Tell them what a <b>pod</b> is.", "Say one <b>if</b> sentence about River or Cam."],
  "starters": ["A pelican is …", "A pod is …", "If River …"]},
 {"type": "tap", "kick": "Spelling check", "title": "Your six words", "text": "This is your <b>spelling check</b> for the week. Read each sentence. Type the missing word. Do your best on the <b>first</b> try!",
  "items": [chk("turn", "🔄 Word 1. Wait for your ____ at the swing."), chk("her", "👩 Word 2. Mia gave ____ dog a hug."), chk("bird", "🐦 Word 3. A blue ____ sat on the gate."),
            chk("fur", "🐕 Word 4. Wet ____ on a dog can smell bad."), chk("first", "🥇 Word 5. The ____ day of the week is Sunday."), chk("girl", "👧 Word 6. The ____ next door has a red bike.")]},
 {"type": "tap", "kick": "Sentence Workshop", "title": "If sentences", "text": "Read each one out loud. Then answer.",
  "items": [ending("If Jake comes to play,", "River and Cam will run with him.", "Jake is a dog.", "Mrs. Lane has a car.", 1, "That is true, but it does not tell what happens when Jake comes.", "That may be true, but it does not tell what happens when Jake comes."),
            F("The if part is <b>first</b> in this sentence: <i>If it rains we play inside.</i><br>It needs a comma. Type the word that the comma comes after. ____", ["rains"], "The comma comes after the if part: If it <b>rains</b>, we play inside.", "Find the if part. The comma goes right after its last word.", "The if part is: If it rains."),
            ending("Cam gets a treat if", "he sits when I ask.", "treats come in a bag.", "he is a boy dog.", 2, "That tells about treats. When does Cam get one?", "That is always true. When does Cam get a treat?")]},
 {"type": "tap", "kick": "Your turn", "title": "Name that text", "text": "This text has no heading. Read it two times.", "visual": V("vet", hide=True),
  "items": [nv(q_head("vet", 0)), nv(q_rec("vet")), nv(q_mord("vet", 0))]},
 {"type": "tap", "kick": "Your turn", "title": "Walk Time", "text": "Look at the heading and the caption first. Then read.", "visual": V("walk", cap=True),
  "items": [nv(q_main("walk", 2)), nv(q_cap("walk")), nv(q_rec("walk"))]},
 {"type": "sort", "kick": "Sort it", "title": "Does it belong?", "text": "The main idea is: <b>Dogs need care each day.</b> Tap each sentence. Then tap the box.", "buckets": ["✅ Belongs", "❌ Does not belong"],
  "items": [{"text": "Dogs need food.", "b": 0, "why": "It tells more about caring for dogs.", "hint": "Does it tell more about caring for dogs?"},
            {"text": "Frogs can jump far.", "b": 1, "why": "It is about frogs, not about caring for dogs.", "hint": "Does it tell more about caring for dogs?"},
            {"text": "Dogs need fresh water.", "b": 0, "why": "It tells more about caring for dogs.", "hint": "Does it tell more about caring for dogs?"},
            {"text": "Grandpa has a boat.", "b": 1, "why": "It is about Grandpa, not about caring for dogs.", "hint": "Does it tell more about caring for dogs?"},
            {"text": "Dogs need a walk.", "b": 0, "why": "It tells more about caring for dogs.", "hint": "Does it tell more about caring for dogs?"},
            {"text": "The beach has sand.", "b": 1, "why": "It is about the beach, not about caring for dogs.", "hint": "Does it tell more about caring for dogs?"}],
  "done": "Key details tell more about the main idea. The rest do not belong!"},
 {"type": "tap", "kick": "Read and prove", "title": "A card from Mrs. Lane", "text": "Read the card. Find the sentence that <b>proves</b> each answer.", "visual": PV(LANE),
  "items": [M("What is the card <b>mostly</b> about?", ["Mrs. Lane thanks Bristol for her help with Jake.", "Jake had fresh water.", "Mrs. Lane has a new dog."], 1, "<b>Thank you for your help with Jake!</b> The food, the water and the walk are the details.",
              ["That is one detail. What do all the sentences add up to?", "The card does not say that. Read it again."]),
            M("Jake did not go hungry. Which sentence <b>proves</b> it?", ["You fed him each day.", "You took him out for a walk.", "He was a happy dog."], 0, "<b>You fed him each day.</b> Fed means gave him food.",
              ["That is about a walk. Which sentence is about food?", "That tells how he felt. Which sentence is about food?"]),
            M("Jake liked his time with Bristol. Which sentence <b>proves</b> it?", ["You gave him fresh water.", "You fed him each day.", "He was a happy dog."], 2, "<b>He was a happy dog.</b> That tells how Jake felt.",
              ["That tells what Bristol did. Which sentence tells how Jake felt?", "That tells what Bristol did. Which sentence tells how Jake felt?"])]},
 {"type": "recall", "kick": "Remember?", "title": "Numbers and facts",
  "items": [F("<b>7 × 8</b> = ____", ["56"], "7 × 8 = <b>56</b>. Think: 5, 6, 7, 8. 56 = 7 × 8.", "Double 7 is 14. Double 14 is 28. Double 28.", "28 + 28 = ?", ph="Type a number"),
            F("You know <b>7 × 8 = 56</b>. So 56 ÷ 8 = ____", ["7"], "It is the same fact family: 7 × 8 = 56, so 56 ÷ 8 = <b>7</b>.", "Use the fact you know. 8 times what number is 56?", "7 × 8 = 56.", ph="Type a number"),
            F("Mom has <b>$20</b>. She buys <b>3 toys</b> at <b>$4</b> each. How much money does she have left? ____", ["8"], "Step 1: 3 × 4 = 12. Step 2: 20 − 12 = <b>8</b>. She has $8 left.", "Two steps. First find what the 3 toys cost.", "Step 1: 3 × 4 = 12. Now take that away from 20.", ph="Type a number")]},
 {"type": "check", "title": "Show What You Know", "sets": c},
]

practice = {"intro": "Three tries on each one. Only your first try counts. Look at the heading and the caption first. Then read each text two times.",
 "questions": [
  q_main("crabs", 0, cap=True), q_cap("crabs"), q_rec("crabs", cap=True),
  M("A crab can get out of sight. Which sentence in <b>Crabs</b> <b>proves</b> it?", ["It can dig down in the sand to hide.", "It has a hard shell.", "It has two claws that can pinch."], 2, "<b>It can dig down in the sand to hide.</b> Hide means get out of sight.",
    ["That tells about its shell. Which sentence tells that it can hide?", "That tells about its claws. Which sentence tells that it can hide?"], V("crabs", cap=True)),
  q_head("fireflies", 1), q_mord("fireflies", 0),
  q_nb("horses", 1), q_topic("horses"),
  F("A caption tells about the ____. Type <b>picture</b> or <b>heading</b>.", ["picture", "the picture", "a picture"], "A caption is under a picture. It tells about the <b>picture</b>.", "Where is a caption? What is right above it?", "It starts with p.", ph="picture or heading"),
  spell("her", "👩 Kate rode ____ bike to the park."), spell("bird", "🐦 The pelican is a big ____."),
  F("Type the missing word.<br>____ you see a gator, stay far back.", ["If"], "<b>If</b> you see a gator, stay far back. The if part is first, so a comma comes after it.", "It is a small word. It tells what may happen.", "It has two letters: i and f.")]}

packet = {"title": "Main Idea: Prove It", "pages": [
 [{"title": "Part 1: Name it and tell it", "directions": "This text has no heading. Read the text and the caption." + PKBOX,
   "items": [{"type": "problem", "text": "1. Write a good heading for the text.", "lines": 1},
             {"type": "problem", "text": "2. What is the text mostly about? Write the main idea.", "lines": 1},
             {"type": "fill", "text": "3. One key detail: Cam finds lost ____________.", "lines": 0},
             {"type": "fill", "text": "4. Read the caption. Cam has a ____________ in his mouth.", "lines": 0}]},
  {"title": "Part 2: Main idea or detail?", "directions": "These sentences are from one text about rain. Circle one for each.",
   "items": [{"type": "choice", "text": "5. Rain fills the bird bath.", "options": ["main idea", "detail"]},
             {"type": "choice", "text": "6. Rain is good for the yard.", "options": ["main idea", "detail"]},
             {"type": "choice", "text": "7. Rain helps the grass grow.", "options": ["main idea", "detail"]}]}],
 [{"title": "Part 3: Fix the spelling", "directions": "Each word has the wrong team. Write it the right way: <b>er</b>, <b>ir</b> or <b>ur</b>.",
   "items": [{"type": "fill", "text": "8. burd ________ &nbsp;&nbsp;&nbsp; 9. gerl ________ &nbsp;&nbsp;&nbsp; 10. tern ________", "lines": 0},
             {"type": "fill", "text": "11. ferst ________ &nbsp;&nbsp;&nbsp; 12. hur ________ &nbsp;&nbsp;&nbsp; 13. fer ________", "lines": 0}]},
  {"title": "Part 4: Finish the if sentence", "directions": "Write an ending that makes sense.",
   "items": [{"type": "problem", "text": "14. If I see a gator, ", "lines": 1},
             {"type": "problem", "text": "15. I will read my book if ", "lines": 1}]},
  {"title": "Part 5: My yard", "directions": "Think about your yard. Write whole sentences.",
   "items": [{"type": "write", "text": "16. Write a main idea about your yard. Then write one detail that tells more.", "lines": 2}]}]]}

teacher = {
 "objective": "Bristol proves she can find the main idea and key details of new short nonfiction texts. She says the main idea in her own whole sentence (who or what, and what about it), names key details, uses the heading and the caption, makes up a heading, catches a detail or a topic given as the main idea, and finds a sentence that does not belong. She spells the week's six er, ir and ur words out loud and says her own if sentences. Day 3 (Prove it). It is on Zoom: she works with her strips, her fact page and paper at home and says her answers; you tap and type.",
 "materials": ["Zoom with screen share (open the <b>Class lesson</b> from the course page, code 9110)",
  "At her home: the envelope you sent home at Lesson 46 (5 numbered pelican strips) and the fact page she made on Thursday. If the envelope is lost, the five sentences are on Class slide 10 and she copies them on paper.",
  "At her home, things she gets herself: 2 sheets of paper, a pencil, her book",
  "Your own whiteboard and marker to hold up to the camera",
  "Tonight's After-Class Lesson holds the typed spelling check; she does it alone on her own laptop. The Lesson 47 Practice is on Wednesday's line of the Lesson 48 list."],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello", "do": "Class slide 1. Share your screen. Check her envelope, fact page, paper, pencil and book. She says what a main idea, a heading and a caption are."},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What she read since Thursday; she reads one sentence; the main idea of the chapter and two details."},
  {"time": "0:08–0:15", "block": "Word and Sentence Workshop", "do": "Class slides 3–4. She spells all six words out loud and you write (record the first-try score out of 6); then she says her own if sentences and tells you where the comma goes."},
  {"time": "0:15–0:18", "block": "Recall", "do": "Class slide 5. Check her Lesson 46 After-Class score and weekend work first. She says each answer; you enter it."},
  {"time": "0:18–0:21", "block": "Heading, main idea or detail?", "do": "Class slide 6. She reads each card and names the box; you move it."},
  {"time": "0:21–0:24", "block": "Say it in your own words", "do": "Class slide 7. Who or what? What about it? Check with the details."},
  {"time": "0:24–0:30", "block": "Dolphins Stick Together", "do": "Class slide 8. Helpers first, then echo reading. She says the main idea in her own sentence before she sees the choices."},
  {"time": "0:30–0:34", "block": "Catch Grandpa's mistakes", "do": "Class slide 9. One detail, a thing not in the text, only the topic. She says the right main idea each time."},
  {"time": "0:34–0:40", "block": "Hands on: build it with your strips", "do": "Class slide 10. Main idea on top, details under it, one strip that does not belong; she writes a heading and holds it up."},
  {"time": "0:40–0:45", "block": "Name that text", "do": "Class slide 11. Echo reading. She says her own heading for the armadillo text, then picks one."},
  {"time": "0:45–0:48", "block": "Her fact page", "do": "Class slide 12. She holds up Thursday's fact page and reads the heading, main idea, details and caption."},
  {"time": "0:48–0:53", "block": "Read and prove: a message from Grandma", "do": "Class slide 13. Echo reading: you read the message aloud first, she reads it back. She reads the proving sentence out loud."},
  {"time": "0:53–0:57", "block": "Quick check", "do": "Class slide 14. On her own. She says; you enter it."},
  {"time": "0:57–1:00", "block": "Wrap-up", "do": "Class slide 15. Show the task list: tonight only the After-Class Lesson (typed spelling check, then Show What You Know). Lesson 48 is Tuesday, in person."}],
 "watch": ["Reading a sentence from the text when asked for her own words. That is fine at first; then ask: \"Can you say it a new way?\"",
  "Giving one detail as the main idea (\"A group is called a pod\"). Ask: \"Do the other sentences all tell more about that?\"",
  "Giving only the topic (\"dolphins\"). Ask: \"What about dolphins? A whole sentence.\"",
  "A heading that fits one sentence (Sharp Claws), or a heading that is a long sentence. A heading is a short title for the whole text.",
  "Skipping the caption. She reads the heading and the caption out loud before each text.",
  "Spelling out loud: b-u-r-d, g-e-r-l, t-e-r-n, f-e-r-s-t, h-u-r, f-e-r. The teams sound the same; she has to remember how each word looks.",
  "A comma before if when the if part is last. \"If first? Comma. If last? No comma.\"",
  "On Zoom: she must hold strips and paper up to the camera so you can see them. Ask for the strip number each time."],
 "packet_key": [{"item": "1", "answer": "A short title that fits the whole text, for example: Cam the Helper, or Cam Helps."}, {"item": "2", "answer": "Cam is a good helper. (Her own words are fine: Cam helps a lot.)"}, {"item": "3", "answer": "socks"}, {"item": "4", "answer": "sock"},
  {"item": "5", "answer": "detail"}, {"item": "6", "answer": "main idea"}, {"item": "7", "answer": "detail"},
  {"item": "8", "answer": "bird"}, {"item": "9", "answer": "girl"}, {"item": "10", "answer": "turn"}, {"item": "11", "answer": "first"}, {"item": "12", "answer": "her"}, {"item": "13", "answer": "fur"},
  {"item": "14", "answer": "Any ending that makes sense, for example: If I see a gator, I stay far back. Check the comma after the if part."},
  {"item": "15", "answer": "Any ending that makes sense, for example: I will read my book if I finish my list. No comma before if."},
  {"item": "16", "answer": "Two whole sentences: a main idea about her yard and one detail that tells more about it, for example: Our yard is a good place to play. It has a big tree to climb."}],
 "notes": "This is the Prove it day of the unit, on a Monday on Zoom, so the usual order is turned around. In class she spells the six words out loud (Class slide 3): record her first-try score out of 6 in her Weekly Score Log. The typed spelling check for the same six words (her, first, turn, girl, fur, bird) is inside tonight's After-Class Lesson, which she does alone on her own laptop; nobody reads her a test. Each typed item is a sentence with the word missing and a letter frame with the two team letters left out (b _ _ d), so she has to pick er, ir or ur from memory. The After-Class Lesson does not send you the six typed answers one by one, so ask her on Tuesday how many she got on the first try and put any missed word on the whiteboard at the start of Lesson 48. Tonight is light on purpose: only the After-Class Lesson (the spelling check, then Show What You Know, 3 sets that rotate on retakes). The Lesson 47 Practice is on Wednesday's line of the Lesson 48 list. The Lesson 47 Packet is not on any task list: it is a bonus, there if she wants more or if you want to assign it; the family prints it at home. All the hands-on work today uses the envelope you sent home on Thursday, her fact page, and paper and a pencil she gets herself; no one at home has to set anything up. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. What she reads on her own tonight is short, with words she can sound out. The animal facts are true and simple on purpose (no numbers). There is no linked reading lesson this week: no Reading Foundations lesson for er, ir and ur exists yet. Lesson 48 (Tuesday, in person) is Show What You Know: January to March, and main idea is part of it. If she scores under 85 on tonight's Show What You Know, start Lesson 48 with 5 minutes on The Heron Fishes (she reads the heading and the caption, then says the main idea and two details), and she retakes it (new set) on Wednesday with the Lesson 47 Practice. " + SKILL}

L = {"student": "bristol", "n": 47, "title": "Main Idea: Prove It", "goal": "I can say the main idea of a new text in my own words and name the details that tell more.",
 "card": {"desc": "Bristol <b>proves</b> the unit on new short texts about Florida animals, her dogs and her family. She says the <b>main idea</b> in her own whole sentence, names <b>key details</b>, uses the <b>heading</b> and the <b>caption</b>, and catches a detail or a topic that is passed off as the main idea. It is on Zoom: she spells the six words out loud and says her answers. The <b>typed spelling check</b> is inside tonight's After-Class Lesson."},
 "win": "You proved it! Main idea, details, heading and caption! 🏆",
 "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": ["Monday night: do the <a href=\"lesson-47.html\">After-Class Lesson</a> on your own laptop. It starts with your <b>spelling check</b>. Finish with <b>Show What You Know</b>.",
  "Lesson 48 is <b>Tuesday, in person</b>. Bring your chapter book and your folder."],
 "also": [], "teach": {"slides": teach}, "ra_noq": True}

# Zoom wording: nothing she reads in the class lesson tells her to tap or type
def _strs(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from _strs(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("notes", "type", "kind"): yield from _strs(v)
for i, s in enumerate(teach, 1):
    for t in _strs(s):
        assert not re.search(r"\b(tap|taps|type|types|typing|click)\b", t, re.I), (i, t)
save(L)
