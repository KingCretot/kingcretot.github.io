import sys
sys.path.insert(0, "/tmp/w")
from common import *


def FEEL(story, who, a, b, ans, why):
    q = f"<i>{story}</i><br>How does {who} feel? Type <b>{a}</b> or <b>{b}</b>. ____"
    return F(q, [ans], why, "Read it again. What does the teller say about it?",
             "Look at the last sentence. Is it a happy one?", ph=f"{a} or {b}")


def SW(q, answers, why, hint):
    return F(q, answers, why, "The story stays the same. Only the teller words change.", hint)


def SPC(q, word, why, hint):
    """Spelling with a clue only: no letter frames in the Prove it lesson."""
    return F(q, [word], why, "Say the word slowly. Is the long a in the middle or at the end?", hint)


SPELL_SAY = ("1. today: We will play ball today. 2. rain: The rain made a puddle. 3. stay: Please stay with me. "
             "4. tail: Cam wags his tail. 5. wait: I will wait by the gate. 6. play: The dogs play in the yard.")
ORDER = ["today", "rain", "stay", "tail", "wait", "play"]
WHY = {"today": "<b>today</b>: to + day. The <b>ay</b> team is at the end.",
       "rain": "<b>rain</b>: the <b>ai</b> team is in the middle.",
       "stay": "<b>stay</b>: the <b>ay</b> team is at the end.",
       "tail": "<b>tail</b>: the <b>ai</b> team is in the middle.",
       "wait": "<b>wait</b>: the <b>ai</b> team is in the middle.",
       "play": "<b>play</b>: the <b>ay</b> team is at the end."}

# ───────────────────────── CLASS LESSON (in person) ─────────────────────────
teach = [
 {"type": "hello", "title": "Point of View: Prove It",
  "text": "Today you <b>prove</b> it! 🏆<br>New stories. Then <b>you</b> switch the teller.",
  "visual": {"kind": "emoji", "text": "🏆📖🔁"},
  "notes": {
   "do": "Set out on the table: 2 story strips written big on paper (the words are in the notes of Class slide 11), a pad of small sticky notes, a marker, the whiteboard, paper, a pencil and her book. She brings her card envelope; have spare IN and OUT cards. Give her the printed Lesson 26 Packet for Wednesday. Today is in person, so she taps and types her own answers.",
   "say": "\"On Thursday you found the teller. Yesterday you found what the teller thinks and feels. Today you do it all on new stories. Then you get to switch the teller.\"",
   "ask": "\"What three things do you ask about a teller?\"",
   "listen": "Who tells it? What does the teller think or feel? Which sentence proves it? This is your quick remember check: note anything she could not say."}},

 {"type": "talk", "kick": "Book Talk", "title": "Be the character",
  "text": "Think about the book you are reading.",
  "prompts": ["What did you read in your book since Monday?",
              "Pick one character. Tell one thing that happened as if <b>you</b> are that character. Start with <b>I</b>.",
              "How does that character <b>feel</b> about it?"],
  "starters": ["Since Monday, …", "I am … Today I …", "I feel … because …"],
  "notes": {
   "do": "About 6 minutes. She shows you the page. For the second prompt she speaks as the character.",
   "ask": "\"Your book says she. You said I. What did you just do?\"",
   "listen": "A complete sentence about her book. One event retold with I, and a feeling with a reason. \"I switched the teller.\" That is today's new move, done out loud first."}},

 {"type": "tap", "kick": "Word Workshop", "title": "Spelling check",
  "text": "Jonathan says a word and a sentence. You type the word. Do your best on the <b>first</b> try!",
  "items": [F(f"✏️ Word {i+1}. Listen to Jonathan. Then type the word. ____", [w], WHY[w],
              "Listen again. Is the long a in the middle or at the end?", ph="Type the word")
            for i, w in enumerate(ORDER)],
  "notes": {
   "do": "This is the spelling check for the week; nobody reads a test at home. Erase the whiteboard first. Say each word, then the sentence, then the word again. She types it herself. Only her first try counts: write down how many of the 6 she spelled right on the first try. If she misses one, she tries again with your help and then writes it one time on the whiteboard.",
   "say": SPELL_SAY,
   "listen": "5 or 6 right on the first try is the goal. Record the score out of 6 in her Weekly Score Log. Words she missed go on the top of the Lesson 28 whiteboard on Thursday."}},

 {"type": "talk", "kick": "Sentence Workshop", "title": "Make it more interesting",
  "text": "Add a <b>describing word</b>. Write on your paper.",
  "prompts": ["Read it: <b>The dog ran.</b> Write it again with a describing word.",
              "Read it: <b>Mom has a hat.</b> Write it again with a describing word.",
              "Check each one: capital letter, end mark, describing word."],
  "starters": ["The … dog ran.", "Mom has a … hat.", "My describing word is …"],
  "notes": {
   "do": "About 4 minutes. She writes both sentences on paper, underlines her describing word, and checks the capital letter and the end mark. If there is time, she adds a second describing word to one of them.",
   "ask": "\"What does your word tell about the dog?\" \"Can you add one more?\"",
   "listen": "\"The wet dog ran.\" \"Mom has a red hat.\" The describing word sits right before the thing it tells about. Keep the paper on the table; she writes on it again on Class slide 14."}},

 {"type": "recall", "kick": "Remember?", "title": "What does the teller think?",
  "items": [
   FEEL("Cam tells it: Mom is home! I run to the gate. I wag my tail so fast!", "Cam", "glad", "sad", "glad",
        "Cam runs to the gate and wags his tail. Cam is <b>glad</b>."),
   M("<i>Dad tells it: I made a big pot of soup. No one ate it. That made me sad.</i><br>Which sentence <b>proves</b> how Dad feels?",
     [("I made a big pot of soup.", "That tells what Dad did. It does not tell how he feels."),
      ("No one ate it.", "That tells what happened. Find the sentence with the feeling in it."),
      ("That made me sad.", None)],
     "Dad says it: it made him <b>sad</b>.")],
  "notes": {
   "do": "Check her Lesson 26 After-Class score first. If it is under 85, do 5 minutes with the two bath stories from Monday (Who tells it? How do they feel? Which sentence proves it?), and she retakes Show What You Know (new set) tonight. She types and taps her own answers.",
   "listen": "glad; That made me sad. She says why the other two sentences do not prove it."}},

 {"type": "learn", "kick": "Remember", "title": "Three questions",
  "text": "Ask three things about every story.",
  "steps": [
   {"text": "1️⃣ <b>Who</b> tells it? Find the clue words. In or out?"},
   {"text": "2️⃣ What does the teller <b>think</b> or <b>feel</b>?"},
   {"text": "3️⃣ Which sentence <b>proves</b> it?"}],
  "tip": "<b>I, me, my, we</b>: in. <b>he, she, they</b>: out.",
  "notes": {
   "do": "She reads each row. Then turn the screen away and she says the three questions.",
   "listen": "All three, from memory. Do not re-teach; this is a one-minute reminder."}},

 {"type": "tap", "kick": "New story", "title": "Grandpa and the mail",
  "text": "Read the story. Ask your three questions.",
  "visual": P("Grandpa went to get the mail. The rain came down hard. He had no hat. He came back with wet socks and a frown."),
  "items": [
   F("Is the teller <b>in</b> the story or <b>out</b> of the story? Type <b>in</b> or <b>out</b>. ____",
     ["out", "out of the story", "outside"],
     "The clue word is <b>He</b>. There is no I, me, my or we. A narrator tells it. The teller is <b>out</b>.",
     "Look for the clue words. I, me, my, we: in. He, she, they: out.",
     "Is there an I, me, my or we?", ph="in or out"),
   M("How does Grandpa feel?",
     [("glad", "Look at the last sentence. A frown is not a glad face."),
      ("upset", None),
      ("sleepy", "The story does not tell about sleep. Look at his face.")],
     "Wet socks and a <b>frown</b>. Grandpa is upset."),
   M("Which sentence <b>proves</b> it?",
     [("He came back with wet socks and a frown.", None),
      ("Grandpa went to get the mail.", "That tells what he did. It does not tell how he feels."),
      ("The rain came down hard.", "That tells about the rain. It does not tell how Grandpa feels.")],
     "The <b>frown</b> shows how he feels.")],
  "notes": {
   "do": "Echo reading: you read the story aloud first, one sentence at a time, and she reads it back. Then she answers on her own and touches the proving sentence before she taps.",
   "ask": "\"The narrator did not say Grandpa was mad. How do you know?\"",
   "listen": "out (He); upset; the last sentence. \"A frown shows it.\" A narrator can show a feeling with what a character does."}},

 {"type": "tap", "kick": "New story", "title": "A day with Jade",
  "text": "Read the story. Ask your three questions.",
  "visual": P("Jade came to play today. We made a fort with five sheets. Mom gave us grapes. I did not want Jade to go home."),
  "items": [
   F("Type <b>one</b> clue word that shows the teller is in the story. ____", ["we", "us", "I"],
     "<b>We</b>, <b>us</b> and <b>I</b> show the teller is in the story.",
     "Look for I, me, my, we or us.", "Look at the first word of the second sentence."),
   M("Who is telling this story?",
     [("Jade", "The teller says Jade came to play. So the teller is not Jade."),
      ("a narrator", "A narrator does not say we, us and I."),
      ("Jade's friend", None)],
     "The teller played with Jade and did not want her to go. It is <b>Jade's friend</b>."),
   M("What does the teller think of the day? Which sentence <b>proves</b> it?",
     [("Mom gave us grapes.", "That tells what Mom did. Find the sentence that tells what the teller wants."),
      ("I did not want Jade to go home.", None),
      ("Jade came to play today.", "That tells what happened. Find the sentence that tells what the teller wants.")],
     "She did not want it to end. She thinks it was a <b>fun day</b>.")],
  "notes": {
   "do": "Echo reading: you read the story aloud first, she reads it back. She answers on her own.",
   "ask": "\"The story has the names Jade and Mom. Why is the teller not Jade or Mom?\"",
   "listen": "we, us or I; Jade's friend; I did not want Jade to go home. \"A name is not a clue. The teller says we and I.\""}},

 {"type": "learn", "kick": "Learn", "title": "Switch the teller",
  "text": "You can tell the <b>same</b> story with a <b>new</b> teller. Just switch the clue words.",
  "steps": [
   {"text": "<b>I</b> ran to the gate. → <b>She</b> ran to the gate."},
   {"text": "<b>My</b> hat fell off. → <b>Her</b> hat fell off."},
   {"text": "Dad gave <b>me</b> a hug. → Dad gave <b>her</b> a hug."},
   {"text": "<b>We</b> went home. → <b>They</b> went home."},
   {"text": "For a boy or a man: <b>he</b>, <b>his</b>, <b>him</b>."}],
  "tip": "What happens stays the same. Only the teller words change.",
  "notes": {
   "do": "Reveal one step at a time. Read the first sentence of each pair; she reads the second. Write the pairs on the whiteboard as a small chart: I → he / she; my → his / her; me → him / her; we → they. Leave the chart up for the rest of the lesson.",
   "say": "\"You did this out loud on Thursday when you told my story with he. Now you do it with the words in front of you.\"",
   "ask": "\"Which words changed? Which words stayed the same?\"",
   "listen": "Only the clue word changed. Ran, gate, hat and hug all stayed. All the sentences are about things that are over (ran, fell, gave, went), so no other word has to change; keep it that way today."}},

 {"type": "tap", "kick": "We do", "title": "Switch the word",
  "text": "Type the new teller word.",
  "items": [
   SW("Bristol tells it: <i><b>I</b> fed the dogs.</i><br>A narrator tells it: <i>____ fed the dogs.</i>", ["She", "Bristol"],
      "<b>I</b> turns into <b>She</b>. <i>She fed the dogs.</i>", "Bristol is a girl. Which word do we use for a girl?"),
   SW("Dad tells it: <i>I lost <b>my</b> hat.</i><br>A narrator tells it: <i>He lost ____ hat.</i>", ["his"],
      "<b>My</b> turns into <b>his</b>. <i>He lost his hat.</i>", "Dad is a man. My turns into … ?"),
   SW("Now go the other way.<br>A narrator tells it: <i><b>She</b> had a red bike.</i><br>The girl tells it: <i>____ had a red bike.</i>", ["I"],
      "<b>She</b> turns into <b>I</b>. <i>I had a red bike.</i>", "What do you call you when you tell it?"),
   M("Grandma and Grandpa tell it: <i>We baked a cake.</i> Which one does a <b>narrator</b> tell?",
     [("We baked a cake.", "That is the same. We shows the teller is still in the story."),
      ("I baked a cake.", "I shows the teller is still in the story."),
      ("They baked a cake.", None)],
     "<b>We</b> turns into <b>They</b>.")],
  "notes": {
   "do": "She reads both sentences out loud, says the missing word, then types it. Point to the chart on the whiteboard if she is stuck.",
   "ask": "\"Read the new sentence. Does it sound right?\"",
   "listen": "She; his; I; They. If she types her for the first one, have her read it out loud: \"Her fed the dogs\" does not sound right."}},

 {"type": "talk", "kick": "Hands on", "title": "Sticky note switch",
  "text": "Use the story strips and the sticky notes.",
  "prompts": ["Read the strip out loud. Circle each <b>clue word</b>.",
              "Write the new word on a sticky note. Stick it on top of the old word.",
              "Read your <b>new</b> story out loud. Who tells it now?"],
  "starters": ["The clue words are …", "I turns into …", "Now the teller is …"],
  "notes": {
   "do": "About 6 minutes. Before class, write two strips big on paper. Strip 1: <b>I got up late. I put on my red socks. Mom gave me a plate of eggs.</b> Strip 2: <b>He had a wet coat. His dog ran to him.</b> Echo reading for each strip. Strip 1: she tells you it is a girl telling it, circles I, I, my and me, covers them with sticky notes that say She, She, her and her, and reads the new story. Strip 2 goes the other way: she covers He, His and him with I, My and me.",
   "ask": "\"What happened in the story? Did that change?\" \"Lift a sticky note. Who tells it now?\"",
   "listen": "Strip 1 new: She got up late. She put on her red socks. Mom gave her a plate of eggs. Strip 2 new: I had a wet coat. My dog ran to me. \"What happened did not change. Only the teller did.\" Watch the capital letters on She and My at the start of a sentence."}},

 {"type": "tap", "kick": "Fix it", "title": "Catch Grandpa's mistake",
  "text": "Grandpa switched the teller. He missed a word <b>on purpose</b>. Catch it!",
  "visual": P("<b>Mom tells it:</b> I held my wet dog.<br><b>Grandpa wrote:</b> She held my wet dog."),
  "items": [
   F("Which word did Grandpa forget to change? Type it. ____", ["my"],
     "<b>my</b> is a clue word too. It has to change.",
     "Look for I, me, my or we in what Grandpa wrote.", "It comes right after the word held."),
   M("How should it read?",
     [("She held her wet dog.", None),
      ("I held her wet dog.", "Now I is back. A narrator does not say I."),
      ("She held me wet dog.", "Me does not fit here. My turns into her.")],
     "<b>I</b> turns into <b>She</b>. <b>My</b> turns into <b>her</b>.")],
  "notes": {
   "do": "Read both lines aloud first; she reads them back. She says what is wrong before she types.",
   "ask": "\"If Grandpa leaves my, whose dog is it now?\"",
   "listen": "\"He forgot my.\" If my stays, it sounds like the narrator's dog. She held her wet dog."}},

 {"type": "tap", "kick": "Read and prove", "title": "A sign on a pole",
  "text": "Read the sign. Then find the sentence that <b>proves</b> each answer.",
  "visual": P("<b>🐾 LOST DOG</b><br>My dog Jake ran off in the rain today. He has a white tail. He likes to play with a red ball. I miss him so much. Please call me if you see him.<br><b>Mrs. Lane</b>"),
  "items": [
   M("Mrs. Lane tells about <b>her own</b> dog. Which sentence <b>proves</b> it?",
     [("He has a white tail.", "That tells how Jake looks. It has no clue word for the teller."),
      ("He likes to play with a red ball.", "That tells what Jake likes. It has no clue word for the teller."),
      ("My dog Jake ran off in the rain today.", None)],
     "She says <b>My dog</b>. The teller is in the story."),
   M("How does Mrs. Lane feel? Which sentence <b>proves</b> it?",
     [("I miss him so much.", None),
      ("He has a white tail.", "That tells how Jake looks. It does not tell how she feels."),
      ("Please call me if you see him.", "That tells what to do. Find the sentence with the feeling in it.")],
     "She is sad. She says <b>I miss him so much</b>."),
   F("How could you tell a dog is Jake? Type the color of his tail. ____", ["white"],
     "The sign says he has a <b>white</b> tail.", "Find the sentence about his tail.",
     "Look at the second sentence.", ph="Type the color")],
  "notes": {
   "do": "Echo reading: you read the sign aloud first, one sentence at a time, and she reads it back. She touches the proving sentence on the screen before she taps.",
   "ask": "\"Most of the sentences start with He. So why is this not a narrator?\" \"Find four spelling words on the sign.\"",
   "listen": "\"He is the dog. The teller says My, I and me.\" Spelling words: rain, today, tail, play."}},

 {"type": "talk", "kick": "Write it", "title": "Tell it a new way",
  "text": "Write on your paper. Show Jonathan!",
  "prompts": ["Dad tells it: <b>I went to the shop. I got a bone for my dog.</b>",
              "Write it the way a <b>narrator</b> tells it. Start with <b>Dad</b> or <b>He</b>.",
              "Read both out loud. What changed? What stayed the same?"],
  "starters": ["He went …", "He got a bone for …", "The words that changed are …"],
  "notes": {
   "do": "About 4 minutes. Read Dad's two sentences aloud; she reads them back. She writes the two new sentences on her paper under her describing-word sentences. Then she checks for a left-over I or my, and for the capital letter and the period.",
   "ask": "\"Did you change every clue word?\" If there is time: \"Now add a describing word to the bone.\"",
   "listen": "He went to the shop. He got a bone for his dog. (Dad went … is fine for the first one.) Three words changed: I, I, my. Keep the paper for her folder."}},

 {"type": "tap", "kick": "Quick check", "title": "Show me",
  "items": [
   SW("The girl tells it: <i>I hid <b>my</b> doll.</i><br>A narrator tells it: <i>She hid ____ doll.</i>", ["her"],
      "<b>My</b> turns into <b>her</b>. <i>She hid her doll.</i>", "It is a girl. My turns into … ?"),
   M("<i>Cam saw a duck. He ran at it. The duck flew off, and Cam hung his head.</i><br>How does Cam feel at the end?",
     [("glad", "A dog who hangs his head is not glad."),
      ("sad", None),
      ("sleepy", "The story does not tell about sleep.")],
     "The duck got away. Cam <b>hung his head</b>. He is sad.")],
  "notes": {"do": "On her own, no help. She reads the items herself and types each answer.",
            "listen": "her; sad."}},

 {"type": "talk", "kick": "Wrap-up", "title": "Your plan before Thursday",
  "text": "Your next lesson is Lesson 28, on Thursday, in person.",
  "prompts": ["What is the <b>first</b> thing you will do after class?",
              "Which was the hardest today: find the <b>teller</b>, find the <b>feeling</b>, or <b>switch</b> the teller? Why?",
              "What will you bring on Thursday?"],
  "starters": ["First I will …", "The hardest was … because …", "I will bring …"],
  "notes": {
   "do": "Turn the screen away for the first question. Then open the course page and show the task list. Tonight: the After-Class Lesson, 10 minutes of reading, and the Tuesday line from Monday's list (the Lesson 26 Practice and page 2 of the Lesson 25 Packet). Wednesday: the Lesson 26 Packet and Reading Foundations: ai / ay. The Lesson 27 Practice and Packet will be on Thursday's list.",
   "say": "\"Tonight: the After-Class Lesson and 10 minutes of reading. Then finish Monday's list. This Practice and Packet come on Thursday.\"",
   "listen": "She can name tonight's first task and gives a reason for the hardest part in a complete sentence."}},
]

# ───────────────────────── AFTER-CLASS LESSON (alone) ─────────────────────────
OUTA = ["out", "out of the story", "outside"]
INA = ["in", "in the story", "inside"]


def IO2(story, ans, why):
    q = f"<i>{story}</i><br>Is the teller <b>in</b> the story or <b>out</b> of the story? Type <b>in</b> or <b>out</b>. ____"
    return F(q, INA if ans == "in" else OUTA, why,
             "Look for the clue words. I, me, my, we: in. He, she, they: out.",
             "Does the teller say I, me, my or we? Then the teller is in the story.", ph="in or out")


check = [
 [
  IO2("Grandpa fixed the gate. He used a nail. Then he shut it tight.", "out",
      "The clue word is <b>He</b>. A narrator tells it. The teller is <b>out</b>."),
  M("<i>I hold the leash. My dog pulls hard. I tell River to slow down.</i><br>Who is telling this story?",
    [("River the dog", "The teller tells River to slow down. So the teller is not River."),
     ("the one who walks River", None),
     ("a narrator", "A narrator does not say I and my.")],
    "The teller holds the leash and says <b>my dog</b>."),
  FEEL("Mom tells it: My plant has a new bud today. I gave it a drink. I can not wait to see it bloom!", "Mom", "glad", "sad", "glad",
       "Mom can not wait to see it bloom. Mom is <b>glad</b>."),
  M("<i>The rain did not stop. Dad looked at the sky. He let out a sad sigh.</i><br>Dad is not glad. Which sentence <b>proves</b> it?",
    [("The rain did not stop.", "That tells about the rain. It does not tell how Dad feels."),
     ("Dad looked at the sky.", "That tells what Dad did. Find the sentence with the feeling in it."),
     ("He let out a sad sigh.", None)],
    "A <b>sad sigh</b> shows how Dad feels."),
  SW("A girl tells it: <i>I fed <b>my</b> dog.</i><br>A narrator tells it: <i>She fed ____ dog.</i>", ["her"],
     "<b>My</b> turns into <b>her</b>. <i>She fed her dog.</i>", "It is a girl. My turns into … ?"),
  M("Dad tells it: <i>I made a kite. My kite went up high.</i><br>Which one does a <b>narrator</b> tell?",
    [("He made a kite. His kite went up high.", None),
     ("He made a kite. My kite went up high.", "My is still there. It has to change too."),
     ("I made a kite. His kite went up high.", "I is still there. It has to change too.")],
    "<b>I</b> turns into <b>He</b>. <b>My</b> turns into <b>His</b>."),
  M("Grandpa switched the teller to a narrator. He wrote: <i>She got wet. Then I ran home.</i> Which word did he forget to change?",
    [("She", "She is a narrator word. It is fine."),
     ("wet", "Wet is not a teller word. It stays."),
     ("I", None)],
    "<b>I</b> has to turn into <b>she</b>: <i>Then she ran home.</i>"),
  SPC("🌧️ Drops fall from the sky and get you wet. Spell the word. It is the ____.", "rain",
      "<b>rain</b>: the <b>ai</b> team is in the middle.", "It starts with r and ends with n."),
 ],
 [
  IO2("Cam and I sat in the van. We went to see Grandma. I held his leash.", "in",
      "The clue words are <b>I</b> and <b>We</b>. The teller is <b>in</b> the story."),
  M("<i>Mom sets a dish on the mat. I run to it. I eat so fast that Mom laughs.</i><br>Who is telling this story?",
    [("a narrator", "A narrator does not say I."),
     ("Mom", "Mom sets the dish down and laughs. So the teller is not Mom."),
     ("a dog", None)],
    "The teller eats from a dish on the mat. It is <b>a dog</b>."),
  FEEL("Dad tells it: I lost my keys. I looked and looked. I was late for work!", "Dad", "glad", "mad", "mad",
       "Dad lost his keys and was late. Dad is <b>mad</b>."),
  M("<i>Cam got a new bed. He sniffed it. Then he rolled on it and wagged his tail.</i><br>Cam likes the bed. Which sentence <b>proves</b> it?",
    [("Then he rolled on it and wagged his tail.", None),
     ("Cam got a new bed.", "That tells what Cam got. It does not show what he thinks of it."),
     ("He sniffed it.", "A sniff does not tell you if he likes it.")],
    "A dog who rolls and <b>wags his tail</b> is glad."),
  SW("Dad tells it: <i>Mom gave <b>me</b> a hug.</i><br>A narrator tells it: <i>Mom gave ____ a hug.</i>", ["him", "Dad"],
     "<b>Me</b> turns into <b>him</b>. <i>Mom gave him a hug.</i>", "Dad is a man. Me turns into … ?"),
  M("A narrator tells it: <i>She had a red bike. Her bike was fast.</i><br>Which one does the <b>girl</b> tell?",
    [("I had a red bike. Her bike was fast.", "Her is still there. It has to change too."),
     ("I had a red bike. My bike was fast.", None),
     ("She had a red bike. My bike was fast.", "She is still there. It has to change too.")],
    "<b>She</b> turns into <b>I</b>. <b>Her</b> turns into <b>My</b>."),
  M("Grandpa switched the teller to a narrator. He wrote: <i>He lost my hat in the wind.</i> Which word did he forget to change?",
    [("He", "He is a narrator word. It is fine."),
     ("lost", "Lost is not a teller word. It stays."),
     ("my", None)],
    "<b>My</b> has to turn into <b>his</b>: <i>He lost his hat in the wind.</i>"),
  SPC("⏳ It means do not go yet. Spell the word. Please ____ for me.", "wait",
      "<b>wait</b>: the <b>ai</b> team is in the middle.", "It starts with w and ends with t."),
 ],
 [
  IO2("The dogs ran to the gate. They barked at a van. Then they came back.", "out",
      "The clue word is <b>They</b>. A narrator tells it. The teller is <b>out</b>."),
  M("<i>Bristol comes to see me. I bake a cake for her. She tells me I am the best cook.</i><br>Who is telling this story?",
    [("Grandma", None),
     ("Bristol", "The teller says Bristol comes to see me. So the teller is not Bristol."),
     ("a narrator", "A narrator does not say I and me.")],
    "The teller bakes a cake for Bristol. It is <b>Grandma</b>."),
  FEEL("River tells it: Cam took my bone. I looked all day. Now I have no bone.", "River", "glad", "sad", "sad",
       "River lost his bone. River is <b>sad</b>."),
  M("<i>I got a note from Grandma. I read it two times. It made me smile all day.</i><br>The teller likes the note. Which sentence <b>proves</b> it?",
    [("I got a note from Grandma.", "That tells what came. It does not tell how the teller feels."),
     ("It made me smile all day.", None),
     ("I read it two times.", "That tells what the teller did. Find the sentence with the smile in it.")],
    "A <b>smile all day</b> shows the teller likes it."),
  SW("Mom and Dad tell it: <i><b>We</b> went for a ride.</i><br>A narrator tells it: <i>____ went for a ride.</i>", ["They"],
     "<b>We</b> turns into <b>They</b>. <i>They went for a ride.</i>", "There are two of them. We turns into … ?"),
  M("Mom tells it: <i>I got my coat. Then I went out.</i><br>Which one does a <b>narrator</b> tell?",
    [("She got my coat. Then I went out.", "My and I are still there. They have to change too."),
     ("I got her coat. Then she went out.", "The first I is still there. It has to change too."),
     ("She got her coat. Then she went out.", None)],
    "<b>I</b> turns into <b>She</b>. <b>My</b> turns into <b>her</b>."),
  M("Grandpa switched the teller to a narrator. He wrote: <i>She fed her dog. Then the dog licked me.</i> Which word did he forget to change?",
    [("me", None),
     ("her", "Her is a narrator word. It is fine."),
     ("She", "She is a narrator word. It is fine.")],
    "<b>Me</b> has to turn into <b>her</b>: <i>Then the dog licked her.</i>"),
  SPC("🏠 It means do not go. Spell the word. River, sit and ____!", "stay",
      "<b>stay</b>: the <b>ay</b> team is at the end.", "It starts with st. The long a is at the end."),
 ],
]

slides = [
 {"type": "hello", "title": "Point of View: On Your Own",
  "text": "You proved it with Jonathan. Now prove it on your own! 🏆",
  "visual": {"kind": "emoji", "text": "🏆📖🔁"}},

 {"type": "learn", "kick": "Remember", "title": "Three questions and a switch",
  "text": "Ask three things about every story.",
  "steps": [
   {"text": "1️⃣ <b>Who</b> tells it? In or out?"},
   {"text": "2️⃣ What does the teller <b>think</b> or <b>feel</b>?"},
   {"text": "3️⃣ Which sentence <b>proves</b> it?"},
   {"text": "🔁 To switch the teller: <b>I</b> → he or she. <b>my</b> → his or her. <b>me</b> → him or her. <b>we</b> → they."}],
  "tip": "What happens stays the same. Only the teller words change."},

 {"type": "talk", "kick": "Say it", "title": "Say it out loud",
  "text": "Say these out loud. You can tell your mom or dad!",
  "prompts": ["Tell one thing you did today. Start with <b>I</b>.",
              "Now tell the same thing like a narrator. Start with <b>She</b>.",
              "Tell them which words you had to change."],
  "starters": ["Today I …", "Today she …", "I changed … to …"]},

 {"type": "tap", "kick": "Word Workshop", "title": "Spell it",
  "text": "Read the clue. Type the word. No letters to help this time!",
  "items": [
   SPC("🐕 A dog wags it when he is glad. His ____.", "tail", WHY["tail"], "It starts with t and ends with l."),
   SPC("🎲 You do this with a ball or a game. You ____.", "play", WHY["play"], "It starts with pl. The long a is at the end."),
   SPC("📅 Not last night. Not the next day. It is ____.", "today", WHY["today"], "Say it in two parts: to, day."),
   SPC("🏠 River, do not run off. Sit and ____!", "stay", WHY["stay"], "It starts with st. The long a is at the end.")]},

 {"type": "tap", "kick": "Sentence Workshop", "title": "The best sentence",
  "text": "Look for a describing word, a capital letter and an end mark.",
  "items": [
   M("Which sentence has a <b>describing word</b> and is written the right way?",
     [("the wet dog ran.", "It has a describing word, but it needs a capital letter."),
      ("The wet dog ran.", None),
      ("The dog ran.", "It is written the right way, but it has no describing word.")],
     "<b>Wet</b> is the describing word. It starts with a capital and ends with a period."),
   F("Pick the describing word: <b>cold · came · can</b><br>The ____ rain fell all day.", ["cold"],
     "<b>Cold</b> tells what kind of rain.", "Which word tells how the rain feels?",
     "It starts with c and ends with ld.")]},

 {"type": "tap", "kick": "New story", "title": "Three questions",
  "text": "Read the story. Ask your three questions.",
  "visual": P("We went to the park today. I got on the swing. Dad gave me a big push. I did not want to stop!"),
  "items": [
   F("Is the teller <b>in</b> the story or <b>out</b> of the story? Type <b>in</b> or <b>out</b>. ____", INA,
     "The clue words are <b>We</b>, <b>I</b> and <b>me</b>. The teller is <b>in</b> the story.",
     "Look for the clue words. I, me, my, we: in.", "Look at the first word.", ph="in or out"),
   F("Does the teller like the swing? Type <b>yes</b> or <b>no</b>. ____", ["yes"],
     "The teller did not want to stop. The teller <b>likes</b> it.",
     "Read the last sentence again.", "If you do not want to stop, do you like it?", ph="yes or no"),
   M("Which sentence <b>proves</b> it?",
     [("We went to the park today.", "That tells where they went. It does not tell what the teller thinks."),
      ("Dad gave me a big push.", "That tells what Dad did. It does not tell what the teller thinks."),
      ("I did not want to stop!", None)],
     "<b>I did not want to stop</b> shows the teller likes it.")]},

 {"type": "tap", "kick": "Your turn", "title": "Switch the word",
  "text": "Type the new teller word.",
  "items": [
   SW("Grandpa tells it: <i><b>I</b> made a bench.</i><br>A narrator tells it: <i>____ made a bench.</i>", ["He", "Grandpa"],
      "<b>I</b> turns into <b>He</b>. <i>He made a bench.</i>", "Grandpa is a man. I turns into … ?"),
   SW("Mom tells it: <i>I lost <b>my</b> keys.</i><br>A narrator tells it: <i>She lost ____ keys.</i>", ["her"],
      "<b>My</b> turns into <b>her</b>. <i>She lost her keys.</i>", "Mom is a woman. My turns into … ?"),
   SW("A girl tells it: <i>Cam licked <b>me</b>.</i><br>A narrator tells it: <i>Cam licked ____.</i>", ["her"],
      "<b>Me</b> turns into <b>her</b>. <i>Cam licked her.</i>", "It is a girl. Me turns into … ?"),
   SW("Now go the other way.<br>A narrator tells it: <i><b>He</b> ran fast.</i><br>The boy tells it: <i>____ ran fast.</i>", ["I"],
      "<b>He</b> turns into <b>I</b>. <i>I ran fast.</i>", "What do you call you when you tell it?")]},

 {"type": "tap", "kick": "Fix it", "title": "Catch Grandpa's mistake",
  "text": "Grandpa switched the teller. He missed a word <b>on purpose</b>. Catch it!",
  "visual": P("<b>Dad tells it:</b> I gave my dog a bath.<br><b>Grandpa wrote:</b> He gave my dog a bath."),
  "items": [
   F("Which word did Grandpa forget to change? Type it. ____", ["my"],
     "<b>my</b> is a clue word too. It has to change.",
     "Look for I, me, my or we in what Grandpa wrote.", "It comes right after the word gave."),
   M("How should it read?",
     [("I gave his dog a bath.", "Now I is back. A narrator does not say I."),
      ("He gave him dog a bath.", "Him does not fit here. My turns into his."),
      ("He gave his dog a bath.", None)],
     "<b>I</b> turns into <b>He</b>. <b>My</b> turns into <b>his</b>.")]},

 {"type": "tap", "kick": "Read and prove", "title": "A card from Mia",
  "text": "Read the card. Find the sentence that <b>proves</b> each answer.",
  "visual": P("<b>Dear Bristol,</b><br>Thank you for the game. I play it each day. My dad likes it too. Can you come play on Sunday?<br><b>Your friend, Mia</b>"),
  "items": [
   M("Mia likes the game. Which sentence <b>proves</b> it?",
     [("I play it each day.", None),
      ("Can you come play on Sunday?", "That asks you to come. It does not tell what Mia thinks of the game."),
      ("Thank you for the game.", "That is a kind thing to say. Find the sentence that shows she likes to play it.")],
     "She plays it <b>each day</b>. She likes it!"),
   M("Who else likes the game? Which sentence <b>proves</b> it?",
     [("Thank you for the game.", "That does not tell who else likes it."),
      ("My dad likes it too.", None),
      ("I play it each day.", "That tells about Mia. Who else likes it?")],
     "Mia's <b>dad</b> likes it too.")]},

 {"type": "recall", "kick": "Remember?", "title": "Numbers and facts",
  "items": [
   F("9 × 6 = ____", ["54"], "10 × 6 = 60. Take away one 6: <b>54</b>.",
     "Use 10 × 6, then take away one group of 6.", "60 − 6 = ?", ph="Type a number"),
   F("🚗 Two trips: <b>2,019</b> miles and <b>2,091</b> miles. Type the number that is <b>greater</b>. ____", ["2,091", "2091"],
     "The thousands and hundreds are the same. Tens: 9 is more than 1. <b>2,091</b> is greater.",
     "Start at the biggest place. Go left to right.",
     "Find the first place where the digits are not the same.", ph="Type a number"),
   M("Which one is a <b>whole</b> sentence?",
     [("Ran to the gate.", "Who ran? The who part is missing."),
      ("The dogs by the gate.", "What did the dogs do? That part is missing."),
      ("The dogs ran to the gate.", None)],
     "It tells <b>who</b> (the dogs) and <b>what they did</b> (ran to the gate).")]},

 {"type": "check", "title": "Show What You Know", "sets": check},
]

practice = {
 "intro": "Three tries on each one. Only your first try counts. Who tells it? What do they think? Can you switch it?",
 "questions": [
  IO2("Mom and I went to the shop. We got a bone for Cam. He ate it fast.", "in",
      "The clue words are <b>I</b> and <b>We</b>. The teller is <b>in</b> the story."),
  IO2("Grandma lost her ring. She looked in the sink. Then River found it on the rug.", "out",
      "The clue words are <b>her</b> and <b>She</b>. A narrator tells it. The teller is <b>out</b>."),
  FEEL("Cam tells it: The kids went to the lake. I had to stay home. I sat by the gate all day.", "Cam", "glad", "sad", "sad",
       "Cam had to stay home. He sat by the gate all day. Cam is <b>sad</b>."),
  SW("A girl tells it: <i>I lost <b>my</b> hat.</i><br>A narrator tells it: <i>She lost ____ hat.</i>", ["her"],
     "<b>My</b> turns into <b>her</b>. <i>She lost her hat.</i>", "It is a girl. My turns into … ?"),
  SW("A boy tells it: <i><b>I</b> ran home.</i><br>A narrator tells it: <i>____ ran home.</i>", ["He"],
     "<b>I</b> turns into <b>He</b>. <i>He ran home.</i>", "It is a boy. I turns into … ?"),
  SW("A narrator tells it: <i>They made a fort.</i><br>The kids tell it: <i>____ made a fort.</i>", ["We"],
     "<b>They</b> turns into <b>We</b>. <i>We made a fort.</i>", "The kids are in the story now. They turns into … ?"),
  SPC("📅 It is not the next day. It is this day. Spell the word. It is ____.", "today",
      WHY["today"], "Say it in two parts: to, day."),
  SPC("🐕 It is at the back end of a dog. Spell the word. It is his ____.", "tail",
      WHY["tail"], "It starts with t and ends with l."),
  M("<i>I sit on the porch. Bristol runs to me. I give her a big hug and a red bike.</i><br>Who is telling this story?",
    [("Bristol", "The teller says Bristol runs to me. So the teller is not Bristol."),
     ("Grandpa", None),
     ("a narrator", "A narrator does not say I and me.")],
    "The teller gives Bristol a hug and a bike. It is <b>Grandpa</b>."),
  M("<i>Dad made a snack for the dogs. River ate it all. Then he licked the dish clean.</i><br>River likes the snack. Which sentence <b>proves</b> it?",
    [("Dad made a snack for the dogs.", "That tells what Dad did. It does not show what River thinks."),
     ("Then he licked the dish clean.", None),
     ("River is a dog.", "That is not in the story. Pick a sentence from the story.")],
    "A dog who <b>licks the dish clean</b> likes the snack."),
  M("Mom tells it: <i>I got my bag. Dad gave me the keys.</i><br>Which one does a <b>narrator</b> tell?",
    [("She got her bag. Dad gave her the keys.", None),
     ("She got my bag. Dad gave me the keys.", "My and me are still there. They have to change too."),
     ("I got her bag. Dad gave her the keys.", "I is still there. It has to change too.")],
    "<b>I</b> → <b>She</b>. <b>my</b> → <b>her</b>. <b>me</b> → <b>her</b>."),
  M("Grandpa switched the teller to a narrator. He wrote: <i>He fed his dog. Then we went home.</i> Which word did he forget to change?",
    [("He", "He is a narrator word. It is fine."),
     ("his", "His is a narrator word. It is fine."),
     ("we", None)],
    "<b>We</b> has to turn into <b>they</b>: <i>Then they went home.</i>"),
 ],
}

packet = {
 "title": "Point of View: Prove It",
 "pages": [
  [
   {"title": "Part 1: Three questions",
    "directions": "Read the story." + BOX + "Dad went out to get the mail. The rain came down hard. He ran back with wet socks. He was not glad.</span>",
    "items": [
     {"type": "choice", "text": "1. Who tells it?", "options": ["Dad", "a narrator"]},
     {"type": "fill", "text": "2. Write one clue word from the story. ____________", "lines": 0},
     {"type": "problem", "text": "3. Dad does not like the rain. Copy the sentence that proves it.", "lines": 1}]},
   {"title": "Part 2: Switch the word",
    "directions": "A narrator tells it now. Write the new word.",
    "items": [
     {"type": "fill", "text": "4. I lost my hat. → She lost ________ hat.", "lines": 0},
     {"type": "fill", "text": "5. I ran home. → ________ ran home. (a boy)", "lines": 0},
     {"type": "fill", "text": "6. Mom gave me a snack. → Mom gave ________ a snack. (a girl)", "lines": 0},
     {"type": "fill", "text": "7. We play tag. → ________ play tag.", "lines": 0}]},
  ],
  [
   {"title": "Part 3: Tell it a new way",
    "directions": "Bristol tells it. Write it the way a <b>narrator</b> tells it. Use <b>She</b> and <b>her</b>.",
    "items": [
     {"type": "problem", "text": "8. I woke up late.", "lines": 1},
     {"type": "problem", "text": "9. I fed my dogs.", "lines": 1},
     {"type": "problem", "text": "10. Then Mom gave me a hug.", "lines": 1}]},
   {"title": "Part 4: Now go the other way",
    "directions": "A narrator tells it. Write it the way the <b>boy</b> tells it. Use <b>I</b> and <b>my</b>.",
    "items": [
     {"type": "problem", "text": "11. He lost his ball.", "lines": 1}]},
   {"title": "Part 5: Spelling words",
    "directions": "rain · wait · tail · play · stay · today",
    "items": [
     {"type": "write", "text": "12. Write one sentence with two of these words. Add a describing word.", "lines": 2}]},
  ],
 ],
}

teacher = {
 "objective": "Bristol proves she can answer three questions about a new short story: who is telling it (a character inside or a narrator outside, with the clue words), what the teller or a character thinks or feels, and which sentence proves it. She rewrites two or three sentences from one point of view to the other by switching the teller words (I, my, me, we and he, she, his, her, him, they) and catches a word that was not switched. The spelling check for the week's six words is inside the lesson. Unit: Who Is Telling the Story? Day 3 (Prove it). In person: she taps and types her own answers.",
 "materials": [
  "The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers",
  "2 story strips written big on paper before class (the words are in the notes of Class slide 11), a pad of small sticky notes and a marker",
  "Her card envelope from Lesson 25 (IN, OUT, MOM and RIVER cards); have spare IN and OUT cards",
  "Whiteboard and marker, paper and pencil, her book",
  "The printed Lesson 26 Packet to hand her for Wednesday. The Lesson 27 Practice and Packet are not on this list; they go on the Lesson 28 list on Thursday, so print the Lesson 27 Packet for Thursday."],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello", "do": "Class slide 1. Story strips, sticky notes, whiteboard, paper and book on the table. What three things do you ask about a teller?"},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What she read since Monday; she retells one event as the character, with I; how the character feels."},
  {"time": "0:08–0:14", "block": "Word Workshop: spelling check", "do": "Class slide 3. You say each of the six words with its sentence; she types. Record her first-try score out of 6."},
  {"time": "0:14–0:18", "block": "Sentence Workshop", "do": "Class slide 4. She writes two sentences with a describing word on paper and checks them."},
  {"time": "0:18–0:21", "block": "Recall: what does the teller think?", "do": "Class slide 5. Check her Lesson 26 After-Class score first. She types her own answers."},
  {"time": "0:21–0:23", "block": "Three questions", "do": "Class slide 6. A one-minute reminder; she says the three questions from memory."},
  {"time": "0:23–0:31", "block": "Two new stories", "do": "Class slides 7–8. Echo reading, then she answers on her own: a narrator story (Grandpa and the mail) and a character story (A day with Jade)."},
  {"time": "0:31–0:35", "block": "Switch the teller", "do": "Class slide 9. I, my, me, we turn into he or she, his or her, him or her, they. Make the chart on the whiteboard."},
  {"time": "0:35–0:39", "block": "Switch the word", "do": "Class slide 10. She reads both sentences out loud, then types the new teller word."},
  {"time": "0:39–0:45", "block": "Hands on: sticky note switch", "do": "Class slide 11. She covers the clue words on two story strips with sticky notes and reads each new story."},
  {"time": "0:45–0:48", "block": "Catch Grandpa's mistake", "do": "Class slide 12. A clue word that was not switched."},
  {"time": "0:48–0:52", "block": "Read and prove: a sign on a pole", "do": "Class slide 13. Echo reading: you read the sign aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time": "0:52–0:56", "block": "Write it: tell it a new way", "do": "Class slide 14. She rewrites Dad's two sentences as a narrator on paper and checks for a left-over I or my."},
  {"time": "0:56–0:58", "block": "Quick check", "do": "Class slide 15. On her own. She types each answer."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 16. Show the task list: tonight the After-Class Lesson and 10 minutes of reading, then Monday's list. Lesson 28 is Thursday, in person."}],
 "watch": [
  "A story where most sentences start with He or She but the teller is in it (My dog Jake ran off. He has a white tail.). The rule from Thursday holds: one I, me, my or we means the teller is in.",
  "A feeling that is shown, not said (a frown, a sad sigh, a wagging tail). Ask: \"What does a frown tell you?\"",
  "Switching I but leaving my or me (She lost my hat). Have her read the new sentence out loud and ask whose hat it is.",
  "Using her for I at the start of a sentence (Her fed the dogs). Reading it out loud fixes it.",
  "Changing words that are not teller words, or changing what happened. Only the clue words change.",
  "Keep every switch sentence about something that is over (ran, fed, lost, gave). Then no other word has to change. If she asks about I am and She is, tell her that is a good catch and it comes later.",
  "Spelling check: only the first try counts. Do not give letter hints before she has typed her first try."],
 "packet_key": [
  {"item": "1", "answer": "a narrator"},
  {"item": "2", "answer": "He (there is no I, me, my or we)"},
  {"item": "3", "answer": "He was not glad."},
  {"item": "4", "answer": "her"},
  {"item": "5", "answer": "He"},
  {"item": "6", "answer": "her"},
  {"item": "7", "answer": "They"},
  {"item": "8", "answer": "She woke up late. (Bristol woke up late. is fine too.)"},
  {"item": "9", "answer": "She fed her dogs."},
  {"item": "10", "answer": "Then Mom gave her a hug."},
  {"item": "11", "answer": "I lost my ball."},
  {"item": "12", "answer": "Any whole sentence that uses two of the six spelling words, spelled right, with a describing word, a capital letter and an end mark, for example: We play in the cold rain."}],
 "notes": "Tonight is light on purpose: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and 10 minutes of reading, plus the Tuesday line from Monday's list (the Lesson 26 Practice and page 2 of the Lesson 25 Packet). Wednesday is the Lesson 26 Packet and Reading Foundations: ai / ay, already on Monday's list. The Lesson 27 Practice and Packet are not assigned here; they go on the Lesson 28 list on Thursday (Practice on Thursday night, Packet on Saturday), so print the Lesson 27 Packet for then. The spelling check for the week is Class slide 3: record her first-try score out of 6 in her Weekly Score Log; no one at home reads a spelling test. Every text in the class lesson is read with echo reading: you read a sentence aloud, she reads it back. The texts she reads on her own are short, with short words she can sound out. If she scores under 85 on Show What You Know, start Lesson 28 (Thursday, in person) with 5 minutes of the sticky note switch on a new strip (find the clue words, switch them, read it back), then she retakes it (new set). " + PROMO,
}

tasks = [
 "Tuesday night: do the <a href=\"lesson-27.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
 "Tuesday night: read your book for <b>10 minutes</b>. Look for how a character <b>feels</b>.",
 "Tuesday night and Wednesday: finish your <b>Lesson 26 list</b>.",
 "Lesson 28 is <b>Thursday, in person</b>. Bring your book.",
]

L = {
 "student": "bristol", "n": 27,
 "title": "Point of View: Prove It",
 "goal": "I can tell who is telling a new story, what they think, and switch the teller.",
 "card": {"desc": "Bristol <b>proves</b> the unit on new short stories: who is telling it, what the teller thinks or feels, and the sentence that proves it. Then she <b>rewrites two or three sentences</b> from one point of view to the other (I and my turn into she and her) and catches a word that was not switched. This week's <b>spelling check</b> (six ai and ay words) is inside the class lesson."},
 "win": "You proved it, and you switched the teller! 🏆",
 "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": tasks, "also": [], "teach": {"slides": teach}, "ra_noq": True,
}
if __name__ == "__main__":
    save(L)
