import sys
sys.path.insert(0, "/tmp/w")
from common import *


def FEEL(story, who, a, b, ans, why, say=False, about=""):
    verb = "Say" if say else "Type"
    q = f"<i>{story}</i><br>How does {who} feel{about}? {verb} <b>{a}</b> or <b>{b}</b>. ____"
    return F(q, [ans], why, "Read it again. What does the teller say about it?",
             "Look at the last sentence. Is it a happy one?", ph=f"{a} or {b}")


def WHO(intro, story, a, b, ans, why, say=False):
    verb = "Say" if say else "Type"
    q = f"{intro}<br><i>{story}</i><br>Who tells this one? {verb} <b>{a}</b> or <b>{b}</b>. ____"
    return F(q, [ans], why, "Who is <b>I</b> in this story? Look at what I does.",
             "Ask: who would say this?", ph=f"{a} or {b}")


def YN(pair, question, ans, why, say=False):
    verb = "Say" if say else "Type"
    q = f"<i>{pair}</i><br>{question} {verb} <b>yes</b> or <b>no</b>. ____"
    return F(q, [ans], why, "Read what each one says. Do they think the same thing?",
             "One line for each teller. Are the two lines glad, or is one not glad?", ph="yes or no")


# ───────────────────────── CLASS LESSON (Zoom) ─────────────────────────
teach = [
 {"type": "hello", "title": "Two Tellers, Two Stories",
  "text": "A teller <b>thinks</b> and <b>feels</b> things. 💭<br>Today you find out what the teller thinks. Then you hear the <b>same</b> story from a <b>new</b> teller!",
  "visual": {"kind": "emoji", "text": "👩💭🐶"},
  "notes": {
   "do": "Share your screen. Check that she has, next to her: the envelope you sent home on Thursday (the IN, OUT, MOM and RIVER cards), 2 sheets of paper, a pencil and her book. She gets the paper and pencil herself. If the envelope is lost, she writes IN, OUT, MOM and RIVER on four pieces of paper herself at the start.",
   "say": "\"On Thursday you found out who is telling a story. Today you find out what the teller thinks and feels.\"",
   "ask": "\"Which clue words show the teller is in the story? What do we call a teller who is out of the story?\"",
   "listen": "I, me, my, we. A narrator."}},

 {"type": "talk", "kick": "Book Talk", "title": "How do they feel?",
  "text": "Think about the book you are reading.",
  "prompts": ["What happened in your book since Thursday?",
              "Hold up your page. Is the teller <b>in</b> the story or <b>out</b>?",
              "Pick one character. How does she or he <b>feel</b> right now?"],
  "starters": ["Since Thursday, …", "The teller is … because I see the word …", "… feels … because …"],
  "notes": {
   "do": "About 6 minutes. She holds the page up to the camera and holds up her IN or OUT card.",
   "ask": "\"What happened?\" \"In or out? Which word is your clue?\" \"How does that character feel? How do you know?\"",
   "listen": "A complete sentence about her book. OUT, with he or she as the clue. A feeling with a reason from the book. Feelings with a reason are today's lesson."}},

 {"type": "tap", "kick": "Word Workshop", "title": "Spell it out loud",
  "text": "Spell each word out loud. Jonathan writes what you say.",
  "items": [
   S("🐕 River wags his ____. <i>(t _ _ l)</i>", "tail", ph="Word"),
   S("🏠 It is cold, so I ____ in bed. <i>(st _ _)</i>", "stay", ph="Word"),
   S("📅 We see Grandma ____. <i>(tod _ _)</i>", "today", ph="Word")],
  "notes": {
   "do": "She spells each word out loud, letter by letter; you type exactly what she says. Then hold up your whiteboard with rain, wait and play: she reads each one, looks away, and spells it out loud.",
   "ask": "\"Is the long a in the middle or at the end? So which team?\"",
   "listen": "t-a-i-l, s-t-a-y, t-o-d-a-y, then the other three. Note any word she misses; it comes back in the spelling check on Tuesday."}},

 {"type": "tap", "kick": "Sentence Workshop", "title": "Pick a describing word",
  "text": "A <b>describing word</b> tells more. Say your pick.",
  "items": [
   M("Which word fits? <i>Mom put on her ____ coat.</i>",
     [("ran", "Ran is a thing you do. It does not tell about the coat."),
      ("red", None),
      ("sit", "Sit is a thing you do. It does not tell about the coat.")],
     "<b>Red</b> tells what kind of coat."),
   M("Which sentence is the most <b>interesting</b>?",
     [("River shook his wet, cold tail.", None),
      ("River shook his tail.", "It is a whole sentence. It has no describing word yet."),
      ("River shook.", "It is a whole sentence. It tells the least.")],
     "<b>Wet</b> and <b>cold</b> tell more about the tail. You can see it!")],
  "notes": {
   "do": "Read the choices aloud; she reads them back, then says her pick and you tap it. Then she says one sentence of her own about River or Cam with a describing word.",
   "ask": "\"Which word is the describing word? What does it tell about?\"",
   "listen": "red; the first sentence (two describing words). Her own: \"Cam has a big bone.\" On Thursday she added one word; today she picks the one that fits."}},

 {"type": "recall", "kick": "Remember?", "title": "In or out?",
  "items": [
   IO("Mom and I made a snack. We ate it on the step.", "in",
      "The clue words are <b>I</b> and <b>We</b>. The teller is <b>in</b> the story.", say=True),
   M("Say the sentence a <b>narrator</b> tells.",
     [("My dog hid the sock.", "My shows the teller is in the story."),
      ("We hid the sock.", "We shows the teller is in the story."),
      ("His dog hid the sock.", None)],
     "<b>His</b> is like he. There is no I, me, my or we.")],
  "notes": {
   "do": "Check her Lesson 25 After-Class score and her weekend work first. If the score is under 85, do 5 minutes now: read six short sentences aloud and she holds up her IN or OUT card for each; she retakes Show What You Know (new set) tonight, before the Lesson 26 After-Class Lesson. She says each answer and you type or tap it.",
   "listen": "in (I, We); the third one (His). She names the clue word."}},

 {"type": "learn", "kick": "Learn", "title": "Mom tells it",
  "text": "A teller has a <b>point of view</b>. That is what the teller <b>thinks</b> and <b>feels</b>.",
  "visual": P("<b>Mom tells it</b><br>River ran in the mud. I gave him a bath. Now my dog is clean. I am so glad!"),
  "steps": [
   {"text": "<b>Who</b> tells it? <b>Mom</b>. The clue words are I and my."},
   {"text": "How does Mom <b>feel</b>? She is <b>glad</b>."},
   {"text": "Which sentence <b>proves</b> it? <i>I am so glad!</i>"},
   {"text": "That is Mom's <b>point of view</b>."}],
  "tip": "Point of view: what the teller thinks and feels.",
  "notes": {
   "do": "Echo reading: read the story aloud, one sentence at a time, and she reads each sentence back. Reveal one step at a time. Write point of view on your whiteboard and hold it up.",
   "say": "\"When Mom tells it, we get what Mom thinks. We see the bath with her eyes.\"",
   "ask": "\"How does Mom feel? Read me the sentence that proves it.\"",
   "listen": "\"Glad.\" She reads: I am so glad! Have her hold up the MOM card."}},

 {"type": "learn", "kick": "Learn", "title": "River tells it",
  "text": "It is the <b>same bath</b>. Now there is a <b>new teller</b>.",
  "visual": P("<b>River tells it</b><br>I had fun in the mud. Then Mom put me in the tub. The bath was cold. I am so mad!"),
  "steps": [
   {"text": "<b>Who</b> tells it now? <b>River</b>. He says I and me."},
   {"text": "How does River <b>feel</b>? He is <b>mad</b>."},
   {"text": "Which sentence <b>proves</b> it? <i>I am so mad!</i>"},
   {"text": "Same bath. Mom is glad. River is mad."},
   {"text": "<b>Two tellers. Two points of view.</b>"}],
  "tip": "Ask three things: Who tells it? What does the teller think or feel? Which sentence proves it?",
  "notes": {
   "do": "Echo reading again. Reveal one step at a time. She holds up the RIVER card.",
   "say": "\"Nothing changed in what happened. A dog got a bath. But the story feels very different now.\"",
   "ask": "\"What did Mom think of the mud? What did River think of the mud?\"",
   "listen": "Mom: the mud made her dog dirty. River: the mud was fun. If she says one of them is wrong, say: \"They are both telling what they think. That is point of view.\""}},

 {"type": "talk", "kick": "Hands on", "title": "Mom or River?",
  "text": "Use your <b>MOM</b> card and your <b>RIVER</b> card.",
  "prompts": ["Listen to each sentence about the bath.",
              "Who would say it? Hold up <b>MOM</b> or <b>RIVER</b>.",
              "Tell how you know."],
  "starters": ["Mom would say it because …", "River would say it because …", "The clue is …"],
  "notes": {
   "do": "About 5 minutes. Read each sentence aloud two times; she holds up a card to the camera and says why. (1) The mud felt so good. (2) That dog smells bad! (3) I hid under the bed. (4) I got the soap and a rag. (5) I shook and got her wet. (6) My dog shines now. Then ask what she thinks: is a bath a good thing or a bad thing?",
   "ask": "\"All six could have the word I. So how do you know who it is?\" \"What do YOU think about baths?\"",
   "listen": "River: 1, 3, 5. Mom: 2, 4, 6. \"I ask who would think that.\" Her own answer about baths can be anything with a reason; you come back to it on Class slide 10."}},

 {"type": "tap", "kick": "We do", "title": "A walk in the rain",
  "text": "Cam and Dad tell about the <b>same</b> walk. Say your answers.",
  "visual": P("<b>Cam tells it</b><br>Dad takes me on a walk. It starts to rain. I jump in the puddles. This is the best day!<br><br><b>Dad tells it</b><br>I take Cam on a walk. It starts to rain. My socks get wet. I want to go home."),
  "items": [
   F("How does <b>Cam</b> feel about the rain? Say <b>glad</b> or <b>sad</b>. ____", ["glad"],
     "Cam jumps in the puddles and calls it the best day. Cam is <b>glad</b>.",
     "Read what Cam says at the end.", "Is the best day a happy thing?", ph="glad or sad"),
   M("Which sentence <b>proves</b> how Cam feels?",
     [("Dad takes me on a walk.", "That tells what happens. It does not tell how Cam feels."),
      ("It starts to rain.", "That tells what happens. It does not tell how Cam feels."),
      ("This is the best day!", None)],
     "<b>The best day</b> shows Cam is glad."),
   M("What does <b>Dad</b> think of the walk?",
     [("He thinks it is the best day.", "That is what Cam thinks. Read what Dad tells."),
      ("He wants it to end.", None),
      ("He thinks it is too short.", "Dad wants to go home. He does not want more.")],
     "Dad's socks are wet. He wants to go home."),
   M("Which sentence <b>proves</b> what Dad thinks?",
     [("I want to go home.", None),
      ("I take Cam on a walk.", "That tells what happens. It does not tell what Dad thinks."),
      ("It starts to rain.", "Cam tells that too. It does not show what Dad thinks.")],
     "<b>I want to go home</b> shows Dad does not like it.")],
  "notes": {
   "do": "Echo reading: read Cam's story aloud, one sentence at a time, and she reads it back; then Dad's story. For each question she says her answer and reads the proving sentence out loud; you tap or type.",
   "ask": "\"Which sentence is the same in both stories?\" \"Why do they feel so different about the same rain?\"",
   "listen": "glad; This is the best day!; he wants it to end; I want to go home. The same sentence: It starts to rain. Cam likes puddles; Dad does not like wet socks."}},

 {"type": "learn", "kick": "Learn", "title": "What do YOU think?",
  "text": "You are not the teller. <b>Your</b> point of view can be different.",
  "visual": P("<b>River tells it</b><br>A man is at the gate. He has a big bag. I bark and bark. He must not come in!"),
  "steps": [
   {"text": "What does <b>River</b> think? The man is <b>bad</b>."},
   {"text": "Who is the man? He is the <b>mail man</b>. The bag has our mail!"},
   {"text": "What do <b>you</b> think of the mail man?"},
   {"text": "You can say: <i>River thinks he is bad. I think he is kind.</i>"}],
  "tip": "First find what the <b>teller</b> thinks. Then tell what <b>you</b> think.",
  "notes": {
   "do": "Echo reading. Reveal one step at a time; stop after the first step and let her work out who the man is before you reveal it.",
   "say": "\"A good reader knows what the teller thinks. Then she thinks for herself.\"",
   "ask": "\"What does River think? What do you think? Are they the same?\" Go back to the bath: \"River thinks baths are bad. What did you say you think?\"",
   "listen": "She says both in one go, with the frame: \"River thinks …. I think ….\" Her own view may match the teller or not; both are fine if she can say whose view is whose."}},

 {"type": "sort", "kick": "Sort it", "title": "Who thinks that?",
  "text": "Mom sweeps the rug. Cam wants to play with the broom! Say who thinks each one. Jonathan moves it.",
  "buckets": ["👩 Mom", "🐶 Cam"],
  "items": [
   {"text": "That broom is a fun toy!", "b": 1, "why": "Cam thinks the broom is a toy.", "hint": "Who wants to play?"},
   {"text": "I just want a clean rug.", "b": 0, "why": "Mom is the one who sweeps.", "hint": "Who is cleaning?"},
   {"text": "I will bite it and tug.", "b": 1, "why": "Cam bites and tugs.", "hint": "Who would bite a broom?"},
   {"text": "Let go, Cam!", "b": 0, "why": "Mom says this to Cam.", "hint": "Someone is talking to Cam. Who?"},
   {"text": "She will not let me play.", "b": 1, "why": "She is Mom. Me is Cam.", "hint": "Who wants to play?"},
   {"text": "My dog thinks this is a game.", "b": 0, "why": "My dog: Cam is Mom's dog.", "hint": "Who would say my dog?"}],
  "done": "Same broom. Two points of view!",
  "notes": {
   "do": "Echo reading: read each one aloud first; she reads it back, says Mom or Cam, and you tap.",
   "ask": "On Let go, Cam!: \"It has the name Cam in it. Is Cam saying it?\"",
   "listen": "Mom: I just want a clean rug; Let go, Cam!; My dog thinks this is a game. Cam: the other three. The name trap from Thursday is back: a name in the sentence is not the teller."}},

 {"type": "tap", "kick": "Try it", "title": "The teller and me",
  "text": "Find what the teller thinks. Say your answers.",
  "items": [
   F("<i>Grandpa tells it: Cam sits on my feet. He is so warm. I like my foot rug!</i><br>Does Grandpa like it when Cam sits on his feet? Say <b>yes</b> or <b>no</b>. ____",
     ["yes"], "Grandpa says <b>I like my foot rug!</b> He likes it.",
     "Read the last sentence again.", "Grandpa calls Cam his foot rug. Does he sound glad?", ph="yes or no"),
   M("Which sentence <b>proves</b> it?",
     [("Cam sits on my feet.", "That tells what Cam does. It does not tell what Grandpa thinks."),
      ("I like my foot rug!", None),
      ("He is so warm.", "That tells about Cam. Find the sentence that says what Grandpa likes.")],
     "<b>I like</b> tells what Grandpa thinks."),
   M("River thinks baths are bad. You may think baths are fine. What is true?",
     [("River is wrong, so the story is wrong.", "River tells what he thinks. That is his point of view."),
      ("You must think the same as River.", "You are not the teller. You can think for you."),
      ("You and River can each have a point of view.", None)],
     "The teller has a point of view. <b>You</b> have one too.")],
  "notes": {
   "do": "Echo reading for Grandpa's story. She says each answer; you type or tap.",
   "ask": "\"Would you like a dog on your feet? Why?\"",
   "listen": "yes; I like my foot rug!; the third choice. Her own view, with a reason."}},

 {"type": "talk", "kick": "Write it", "title": "Two tellers",
  "text": "Use your paper and pencil. Fold the paper in half.",
  "prompts": ["Here is what happened: <b>The ball went over the fence.</b>",
              "On one side, <b>you</b> tell it. Write one sentence. Start with <b>I</b>.",
              "On the back, <b>Cam</b> tells it. Write one sentence. Start with <b>I</b>.",
              "Hold up each side to the camera. Read it out loud."],
  "starters": ["I kicked the ball and …", "I saw the ball go …", "I feel … because …"],
  "notes": {
   "do": "About 5 minutes. She folds her paper, writes one sentence on each side, and holds each side up to the camera. If she is stuck on Cam's side, ask what Cam wants (the ball back; to jump the fence; to bark at it).",
   "ask": "\"How do you feel about the ball? How does Cam feel?\" \"Both sentences start with I. How will a reader know who is who?\"",
   "listen": "Two different sentences, each with I, that show two views, for example: I kicked my ball too hard. / I want to jump the fence and get it! Check the capital letter and the end mark, and praise any describing word."}},

 {"type": "tap", "kick": "Read and prove", "title": "A text from Dad",
  "text": "Read the text. Then say the sentence that <b>proves</b> each answer.",
  "visual": P("<b>📱 From Dad</b><br>It is rain, rain, rain today! I am stuck in the truck. I do not like to wait. I miss the sun. Save me a seat by the fire."),
  "items": [
   M("What does Dad think about the wait? Which sentence <b>proves</b> it?",
     [("I am stuck in the truck.", "That tells where Dad is. Find the sentence that tells what he thinks."),
      ("I do not like to wait.", None),
      ("Save me a seat by the fire.", "That tells what Dad wants you to do.")],
     "Dad says it: he does <b>not like</b> to wait."),
   M("What does Dad wish he had? Which sentence <b>proves</b> it?",
     [("I miss the sun.", None),
      ("It is rain, rain, rain today!", "That tells what the day is like. What does Dad miss?"),
      ("I am stuck in the truck.", "That tells where Dad is.")],
     "Dad <b>misses the sun</b>. He wishes it was a sunny day."),
   F("Is Dad the teller <b>in</b> the text or <b>out</b> of it? Say <b>in</b> or <b>out</b>. ____",
     ["in", "in the story", "inside"], "Dad says <b>I</b> and <b>me</b>. He is <b>in</b> it.",
     "Find I, me, my or we.", "Look at the second sentence.", ph="in or out")],
  "notes": {
   "do": "Echo reading: you read the text aloud first, one sentence at a time, and she reads it back. For each question she reads the proving sentence out loud; you tap it.",
   "ask": "\"Read me the sentence that proves it.\" \"Find the three spelling words in the text.\" \"What do you think about a rain day?\"",
   "listen": "She reads the exact sentence. Spelling words: rain, today, wait. Her own view of rain, with a reason."}},

 {"type": "tap", "kick": "Quick check", "title": "Show me",
  "items": [
   FEEL("River tells it: Dad shut the gate. I can not get out. I sit and whine.", "River", "glad", "sad", "sad",
        "River can not get out. He whines. River is <b>sad</b>.", say=True),
   M("Mom gave the dogs a new ball. Which sentence would <b>Cam</b> say?",
     [("I got them a ball at the shop.", "The one who went to the shop is Mom."),
      ("A ball! I will chase it all day!", None),
      ("My dogs love the new ball.", "My dogs: that is Mom.")],
     "Cam is a dog. Cam wants to <b>chase</b> the ball.")],
  "notes": {"do": "On her own, no help. She says the answer; you type or tap it.",
            "listen": "sad; the second choice."}},

 {"type": "talk", "kick": "Wrap-up", "title": "Your plan before Tuesday",
  "text": "Your next lesson is Lesson 27, on Tuesday, in person.",
  "prompts": ["What is a <b>point of view</b>?",
              "What three things do you ask about a teller?",
              "What is the <b>first</b> thing you will do tonight?"],
  "starters": ["It is what the teller …", "Who … ? What does the teller … ? Which sentence … ?", "First I will …"],
  "notes": {
   "do": "Share the course page and show the task list. Tonight is light: the After-Class Lesson and 10 minutes of reading. The rest is on Tuesday night and Wednesday. Tell her Lesson 27 is Tuesday, in person, and to bring the card envelope and her book.",
   "say": "\"Tonight: the After-Class Lesson and 10 minutes of reading. That's all for tonight. On Tuesday I see you in person, and you show me your six spelling words.\"",
   "listen": "What the teller thinks and feels. Who tells it? What does the teller think or feel? Which sentence proves it?"}},
]

# ───────────────────────── AFTER-CLASS LESSON (alone) ─────────────────────────
check = [
 [
  FEEL("River tells it: Mom gets the leash. I spin and jump. We are going out to play!", "River", "glad", "mad", "glad",
       "River spins and jumps. He gets to go out and play. River is <b>glad</b>."),
  M("<i>Dad tells it: The dogs dug up my plants. I had to fix them. I was not glad at all.</i><br>Dad is upset. Which sentence <b>proves</b> it?",
    [("I had to fix them.", "That tells what Dad did. Find the sentence that tells how he felt."),
     ("I was not glad at all.", None),
     ("The dogs dug up my plants.", "That tells what the dogs did. Find the sentence that tells how Dad felt.")],
    "<b>Not glad at all</b> tells how Dad felt."),
  WHO("Mom and Cam tell about the same nap.", "I got up on the bed. It was soft. Then she made me get off!", "Mom", "Cam", "Cam",
      "The one who got on the bed and had to get off is <b>Cam</b>."),
  M("The ball fell in the pond. River jumped in to get it. Which sentence would <b>River</b> say?",
    [("My dog is all wet now.", "My dog: that is Mom or Dad."),
     ("I got the ball! I am the best!", None),
     ("He got the ball and shook.", "He is a narrator word. River would say I.")],
    "River got the ball. River would say <b>I got the ball!</b>"),
  YN("Mom: I like the rain. It helps my plants.<br>Cam: I hate the rain. My feet get wet.",
     "Do Mom and Cam feel the same about rain?", "no",
     "Mom likes the rain. Cam hates it. They do <b>not</b> feel the same."),
  M("<i>Grandpa tells it: The kids want to play a game. I just want a nap. The sun makes me sleepy.</i><br>What does Grandpa think?",
    [("He thinks a nap is best.", None),
     ("He thinks the game is best.", "The kids want the game. What does Grandpa want?"),
     ("He thinks the sun is too cold.", "The sun makes him sleepy, not cold.")],
    "Grandpa says <b>I just want a nap</b>."),
  M("Cam thinks the rain is bad. You may think the rain is fun. What is true?",
    [("Cam must be wrong.", "Cam tells what he thinks. That is his point of view."),
     ("You must think like Cam.", "You are not the teller. You can think for you."),
     ("You and Cam can each have a point of view.", None)],
    "The teller has a point of view. <b>You</b> have one too."),
  S("⏳ I can not ____ to see Grandma! <i>(w _ _ t)</i>", "wait"),
 ],
 [
  FEEL("Cam tells it: Dad takes the van. I can not go. I sit by the gate and whine.", "Cam", "glad", "sad", "sad",
       "Cam can not go. He whines. Cam is <b>sad</b>."),
  M("<i>Mom tells it: We had lunch at the lake today. The sun was out. I had the best time!</i><br>Mom liked the lunch. Which sentence <b>proves</b> it?",
    [("I had the best time!", None),
     ("The sun was out.", "That tells about the day. Find the sentence that tells how Mom felt."),
     ("We had lunch at the lake today.", "That tells what they did. Find the sentence that tells how Mom felt.")],
    "<b>The best time</b> tells how Mom felt."),
  WHO("Dad and River tell about the same ride.", "I drove to the lake. My dog stuck his nose out. He got slime on the glass!", "Dad", "River", "Dad",
      "The one who drove and says my dog is <b>Dad</b>."),
  M("Grandma baked a cake. Cam ate a slice off the plate. Which sentence would <b>Grandma</b> say?",
    [("Yum! That was the best snack.", "The one who ate the snack is Cam."),
     ("She baked it just for me.", "She is Grandma. So Grandma is not the teller."),
     ("That dog ate my cake!", None)],
    "Grandma baked it. She would say <b>my cake</b>."),
  YN("Grandma: I love this lake. It is so calm.<br>Grandpa: I love it here too. I can fish all day.",
     "Do Grandma and Grandpa feel the same about the lake?", "yes",
     "Grandma loves it. Grandpa loves it too. They <b>do</b> feel the same."),
  M("<i>River tells it: A truck stops at the gate. A man gets out. I bark to keep him out!</i><br>What does River think of the man?",
    [("River thinks he is a pal.", "River barks to keep him out. That is not a pal."),
     ("River thinks he must stay out.", None),
     ("River thinks he has a treat.", "The story does not say a thing about a treat.")],
    "River says <b>I bark to keep him out!</b>"),
  M("Cam thinks the cat next door is a pest. Mom thinks the cat is sweet. What does this show?",
    [("Two tellers can see the same cat in two ways.", None),
     ("Cam is right and Mom is wrong.", "Each one tells what they think. That is point of view."),
     ("There are two cats.", "It is the same cat. Mom and Cam just think two things.")],
    "Same cat. <b>Two points of view.</b>"),
  S("🏠 It is cold, so we ____ in. <i>(st _ _)</i>", "stay"),
 ],
 [
  FEEL("Dad tells it: It rains and rains. I can not cut the grass. This day is a mess!", "Dad", "glad", "mad", "mad",
       "Dad can not cut the grass. He calls the day a mess. Dad is <b>mad</b>."),
  M("<i>Cam tells it: Grandpa has a bag of chips. I sit and stare at him. I hope he drops one!</i><br>Cam wants a chip. Which sentence <b>proves</b> it?",
    [("Grandpa has a bag of chips.", "That tells what Grandpa has. Find the sentence that tells what Cam wants."),
     ("I sit and stare at him.", "That tells what Cam does. Find the sentence that tells what Cam hopes."),
     ("I hope he drops one!", None)],
    "<b>I hope he drops one</b> tells what Cam wants."),
  WHO("Grandma and Cam tell about the same game.", "I hide the ball in my hand. He sniffs and sniffs. That dog finds it each time!", "Grandma", "Cam", "Grandma",
      "The one who hides the ball and says that dog is <b>Grandma</b>."),
  M("Mom made the dogs wait at the gate. Which sentence would <b>Mom</b> say?",
    [("Sit and wait, you two.", None),
     ("I hate to wait! Let me out!", "The one who wants out is a dog."),
     ("She makes us wait and wait.", "She is Mom. So Mom is not the teller.")],
    "Mom is the one who tells the dogs to <b>sit and wait</b>."),
  YN("Dad: I like a cold day. I can make a fire.<br>Mom: I do not like the cold. I miss the sun.",
     "Do Dad and Mom feel the same about a cold day?", "no",
     "Dad likes a cold day. Mom does not. They do <b>not</b> feel the same."),
  M("<i>Mom tells it: Dad made eggs today. He left ten pans in the sink. I will be here all day!</i><br>What does Mom think?",
    [("She thinks the eggs were bad.", "Mom does not tell how the eggs were."),
     ("She thinks Dad made a big mess.", None),
     ("She thinks the sink is too small.", "The sink is not too small. It is the ten pans!")],
    "Ten pans to wash. Mom thinks Dad made a <b>big mess</b>."),
  M("A dog tells a story. The dog thinks the mail man is bad. Do you have to think so too?",
    [("Yes. The teller is always right.", "The teller tells what he thinks. You can think for you."),
     ("Yes. Dogs know best.", "The dog tells what he thinks. You can think for you."),
     ("No. I can have my own point of view.", None)],
    "First find what the teller thinks. Then tell what <b>you</b> think."),
  S("📅 We will go to the park ____. <i>(tod _ _)</i>", "today"),
 ],
]

slides = [
 {"type": "hello", "title": "Two Tellers: On Your Own",
  "text": "You found out what the teller thinks with Jonathan. Now do it on your own! 💭",
  "visual": {"kind": "emoji", "text": "👩💭🐶"}},

 {"type": "learn", "kick": "Remember", "title": "Point of view",
  "text": "A <b>point of view</b> is what the teller <b>thinks</b> and <b>feels</b>.",
  "steps": [
   {"text": "Ask: <b>Who</b> tells it?"},
   {"text": "Ask: What does the teller <b>think</b> or <b>feel</b>?"},
   {"text": "Ask: Which sentence <b>proves</b> it?"},
   {"text": "A new teller can tell the <b>same</b> thing a <b>new</b> way."}],
  "tip": "You can think in your own way too."},

 {"type": "talk", "kick": "Say it", "title": "Say it out loud",
  "text": "Say these out loud. You can tell your mom or dad!",
  "prompts": ["Tell them about River's <b>bath</b>. What did Mom think? What did River think?",
              "Pick a thing that happened today. Tell it the way <b>you</b> saw it.",
              "Now tell it the way River or Cam saw it!"],
  "starters": ["Mom was … but River was …", "Today I …", "I am Cam. Today I …"]},

 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it and pick it",
  "text": "Type each word. Then pick the describing word.",
  "items": [
   S("🌧️ Cam hates the ____. <i>(r _ _ n)</i>", "rain"),
   S("🎲 Let us ____ a game. <i>(pl _ _)</i>", "play"),
   S("⏳ River can not ____ for his walk. <i>(w _ _ t)</i>", "wait"),
   M("Which word is the <b>describing word</b>?<br><i>Dad made a hot fire.</i>",
     [("Dad", "Dad is who made it."),
      ("made", "Made is what Dad did."),
      ("hot", None)],
     "<b>Hot</b> tells what kind of fire.")]},

 {"type": "tap", "kick": "Your turn", "title": "How does the teller feel?",
  "text": "Read each story. Find what the teller thinks or feels.",
  "items": [
   FEEL("Cam tells it: I got a new bone. I chew it all day. This is the best gift!", "Cam", "glad", "sad", "glad",
        "Cam calls it the best gift. Cam is <b>glad</b>."),
   M("<i>Mom tells it: I made a bed of roses. Then River dug it up. I had to start again. I was so mad!</i><br>Which sentence <b>proves</b> how Mom feels?",
     [("I made a bed of roses.", "That tells what Mom did. It does not tell how she feels."),
      ("I was so mad!", None),
      ("Then River dug it up.", "That tells what River did. It does not tell how Mom feels.")],
     "Mom says it: she was <b>so mad</b>."),
   M("<i>Grandma tells it: The kids are loud today. I like it. This home is full of fun.</i><br>What does Grandma think?",
     [("She thinks the kids must go home.", "Grandma says I like it."),
      ("She thinks the kids are too loud.", "They are loud, but Grandma says I like it."),
      ("She likes a home full of kids.", None)],
     "Grandma says <b>I like it</b>.")]},

 {"type": "sort", "kick": "Sort it", "title": "Who thinks that?",
  "text": "Dad takes River to the vet. Who thinks each one? Tap it. Then tap the box.",
  "buckets": ["👨 Dad", "🐶 River"],
  "items": [
   {"text": "I do not like this cold room.", "b": 1, "why": "River does not like the vet.", "hint": "Who does not want to be at the vet?"},
   {"text": "The vet will help my dog.", "b": 0, "why": "My dog: that is Dad.", "hint": "Who would say my dog?"},
   {"text": "I will hide under his seat.", "b": 1, "why": "River hides under Dad's seat.", "hint": "Who is small and can hide under a seat?"},
   {"text": "Sit still, River.", "b": 0, "why": "Dad says this to River.", "hint": "Someone is talking to River. Who?"},
   {"text": "He holds my leash so tight.", "b": 1, "why": "The one with a leash is River.", "hint": "Who has a leash on?"},
   {"text": "I am glad we came today.", "b": 0, "why": "Dad wants River to be well.", "hint": "Who is glad to see the vet?"}],
  "done": "Same vet. Two points of view!"},

 {"type": "tap", "kick": "Your turn", "title": "Same thing, two tellers",
  "text": "Cam ate a shoe! Mom and Cam both tell about it.",
  "items": [
   WHO("Who is it?", "I had a snack today. It was red. It had a lace on it. Yum!", "Mom", "Cam", "Cam",
       "The one who ate the shoe and says Yum is <b>Cam</b>."),
   WHO("And this one?", "I had two red shoes. Now I have one. That dog is in a big mess now!", "Mom", "Cam", "Mom",
       "The one who had two shoes and says that dog is <b>Mom</b>."),
   YN("Mom: That dog is in a big mess now!<br>Cam: Yum!", "Do Mom and Cam feel the same about the shoe?", "no",
      "Cam thinks it was a snack. Mom is mad. They do <b>not</b> feel the same.")]},

 {"type": "tap", "kick": "Read and prove", "title": "A post card from Grandpa",
  "text": "Read the post card. Find the sentence that <b>proves</b> each answer.",
  "visual": P("<b>✉️ Hi Bristol!</b><br>We are at the lake. I like it here. The fish are big. Grandma thinks it is too hot. See you in a week!<br><b>Grandpa</b>"),
  "items": [
   M("What does Grandpa think of the lake? Which sentence <b>proves</b> it?",
     [("We are at the lake.", "That tells where they are. It does not tell what Grandpa thinks."),
      ("The fish are big.", "That tells about the fish. Find the sentence that tells what Grandpa likes."),
      ("I like it here.", None)],
     "Grandpa says <b>I like it here</b>."),
   M("Does Grandma feel the same? Which sentence <b>proves</b> it?",
     [("Grandma thinks it is too hot.", None),
      ("See you in a week!", "That tells when they come home."),
      ("We are at the lake.", "That tells where they are.")],
     "No. Grandma thinks it is <b>too hot</b>. Same lake, two points of view.")]},

 {"type": "tap", "kick": "Think", "title": "The teller and me",
  "text": "You are not the teller. You can think in your own way.",
  "items": [
   F("<i>Cam tells it: The cat next door sits on our fence. I bark at it. That cat is a pest!</i><br>What does Cam think of the cat? Type <b>good</b> or <b>bad</b>. ____",
     ["bad"], "Cam calls the cat a pest. Cam thinks the cat is <b>bad</b>.",
     "Read the last sentence again.", "A pest is not a good thing.", ph="good or bad"),
   M("You like cats. Cam does not. What is true?",
     [("You and Cam each have a point of view.", None),
      ("You can not like cats now.", "You are not the teller. You can think for you."),
      ("Cam did not tell the truth.", "Cam told what he thinks. That is his point of view.")],
     "Cam has a point of view. <b>You</b> have one too.")]},

 {"type": "recall", "kick": "Remember?", "title": "Tellers and facts",
  "items": [
   IO("Dad gave Cam a bath. He got wet too.", "out",
      "The clue word is <b>He</b>. There is no I, me, my or we. The teller is <b>out</b>."),
   F("8 × 4 = ____", ["32"], "Double 8 is 16. Double 16 is <b>32</b>.", "Double, double.",
     "2 × 8 = 16. Now double 16.", ph="Type a number"),
   F("Round <b>250</b> to the nearest <b>100</b>. ____", ["300"],
     "250 is in the middle of 200 and 300. The middle goes <b>up</b>: <b>300</b>.",
     "Which two hundreds is 250 between?", "The middle goes up.", ph="Type a number")]},

 {"type": "check", "title": "Show What You Know", "sets": check},
]

practice = {
 "intro": "Three tries on each one. Only your first try counts. Ask: who tells it, and what do they think?",
 "questions": [
  FEEL("River tells it: Grandma came today. She gave me a treat. I love Grandma!", "River", "glad", "sad", "glad",
       "River got a treat and loves Grandma. River is <b>glad</b>."),
  FEEL("Mom tells it: I just washed the truck. Then Cam jumped on it with mud on his feet. Oh, Cam!", "Mom", "glad", "mad", "mad",
       "Mom just washed the truck and Cam got mud on it. Mom is <b>mad</b>."),
  WHO("Dad and Cam tell about the same game of catch.", "He tosses the ball. I jump up and grab it. Then I run off with it!", "Dad", "Cam", "Cam",
      "The one who jumps, grabs the ball and runs off is <b>Cam</b>."),
  WHO("Mom and River tell about the same walk.", "I held the leash tight. He pulled me to the pond. My arm is so sore!", "Mom", "River", "Mom",
      "The one who holds the leash is <b>Mom</b>."),
  YN("Grandpa: I like a slow walk.<br>River: I like to run fast!",
     "Do Grandpa and River like the same kind of walk?", "no",
     "Grandpa likes slow. River likes fast. They do <b>not</b> think the same."),
  S("🌧️ Take your coat. It will ____. <i>(r _ _ n)</i>", "rain"),
  S("📅 It is my turn to feed the dogs ____. <i>(tod _ _)</i>", "today"),
  M("<i>Dad tells it: I made a fire. We sat by it and sang. I did not want the night to end.</i><br>Dad had a good time. Which sentence <b>proves</b> it?",
    [("I made a fire.", "That tells what Dad did. Find the sentence that tells how he felt."),
     ("We sat by it and sang.", "That tells what they did. Find the sentence that tells how Dad felt."),
     ("I did not want the night to end.", None)],
    "He did <b>not want it to end</b>. He liked it."),
  M("Dad drops a chip on the rug. Which sentence would <b>Cam</b> say?",
    [("A chip! I will get it first!", None),
     ("Oops. I will pick that up.", "The one who drops it and picks it up is Dad."),
     ("He dropped his chip.", "He is a narrator word. Cam would say I.")],
    "Cam is a dog. Cam wants to <b>get the chip</b>."),
  M("<i>River tells it: Cam has my bed. I stare at him. He will not get up. That is not fair!</i><br>What does River think?",
    [("River thinks Cam can keep the bed.", "River says it is not fair."),
     ("River thinks Cam must get off his bed.", None),
     ("River thinks the bed is too small.", "The story does not say that.")],
    "River says <b>my bed</b> and <b>That is not fair!</b>"),
  M("A story is told by a cat. The cat thinks dogs are bad. You love dogs. What is true?",
    [("You must stop loving dogs.", "You are not the teller. You can think for you."),
     ("The cat and you each have a point of view.", None),
     ("The cat can not tell a story.", "Any character can tell a story.")],
    "The teller has a point of view. <b>You</b> have one too."),
  M("What is a <b>point of view</b>?",
    [("what the teller thinks and feels", None),
     ("the place where the story happens", "That is the setting."),
     ("the last sentence of the story", "A point of view is not a place in the story. It is what the teller thinks.")],
    "Point of view: what the teller <b>thinks</b> and <b>feels</b>."),
 ],
}

packet = {
 "title": "Two Tellers, Two Stories",
 "pages": [
  [
   {"title": "Part 1: Mom tells it",
    "directions": "Read the story." + BOX + "Cam ran in the mud today. I had to wash him. He shook and got me wet. What a mess!</span>",
    "items": [
     {"type": "choice", "text": "1. How does Mom feel?", "options": ["glad", "not glad"]},
     {"type": "problem", "text": "2. Copy the sentence that proves it.", "lines": 1}]},
   {"title": "Part 2: Cam tells it",
    "directions": "It is the same day. Now Cam tells it." + BOX + "I ran in the mud today. It was so much fun! Then Mom got the hose. I shook and shook.</span>",
    "items": [
     {"type": "choice", "text": "3. What does Cam think of the mud?", "options": ["He likes it.", "He hates it."]},
     {"type": "problem", "text": "4. Copy the sentence that proves it.", "lines": 1}]},
   {"title": "Part 3: Who said it?",
    "directions": "Write <b>Mom</b> or <b>Cam</b>.",
    "items": [
     {"type": "fill", "text": "5. The mud felt cool on my feet. ____________", "lines": 0},
     {"type": "fill", "text": "6. I had to get the hose. ____________", "lines": 0},
     {"type": "fill", "text": "7. She did not let me play. ____________", "lines": 0}]},
  ],
  [
   {"title": "Part 4: What do YOU think?",
    "directions": "River thinks the mail man is bad. He barks at him each day.",
    "items": [
     {"type": "write", "text": "8. What do <b>you</b> think of the mail man? Tell why.", "lines": 2}]},
   {"title": "Part 5: Two tellers",
    "directions": "Here is what happened: <b>Cam took a sock from the bed.</b> Start each sentence with <b>I</b>.",
    "items": [
     {"type": "write", "text": "9. Mom tells it.", "lines": 1},
     {"type": "write", "text": "10. Cam tells it.", "lines": 1}]},
   {"title": "Part 6: Add a describing word",
    "directions": "Write the sentence again. Add a describing word.",
    "items": [
     {"type": "problem", "text": "11. Cam has a bone.", "lines": 1},
     {"type": "problem", "text": "12. The rain fell on the grass.", "lines": 1}]},
  ],
 ],
}

teacher = {
 "objective": "Bristol tells the point of view of the teller of a short story: what the teller thinks or feels, and the sentence that proves it. She hears the same event told by two tellers (Mom, then River; Cam, then Dad) and tells who would say a sentence. She tells the teller's point of view apart from her own (River thinks …. I think ….). Unit: Who Is Telling the Story? Day 2 (Practice it). It is on Zoom: she works with her cards and paper at home and says her answers; you tap and type.",
 "materials": [
  "Zoom with screen share (open the <b>Class lesson</b> from the course page, code 9110)",
  "At her home: the envelope you sent home at Lesson 25 (the IN, OUT, MOM and RIVER cards). If it is lost, she writes the four words on four pieces of paper herself at the start.",
  "At her home, things she gets herself: 2 sheets of paper, a pencil, her book",
  "Your own whiteboard and marker to hold up to the camera",
  "Print the Lesson 26 Packet (2 pages) and bring it to Lesson 27 on Tuesday; it is on Wednesday's line of her task list"],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello", "do": "Class slide 1. Share your screen. Check her envelope, paper, pencil and book. Which clue words show the teller is in the story?"},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What she read since Thursday; in or out, with her card; how one character feels."},
  {"time": "0:08–0:14", "block": "Word and Sentence Workshop", "do": "Class slides 3–4. She spells all six words out loud and you type; then she picks the describing word that fits and says her own sentence."},
  {"time": "0:14–0:17", "block": "Recall: in or out?", "do": "Class slide 5. Check her Lesson 25 After-Class score and weekend work first. She says each answer; you type."},
  {"time": "0:17–0:24", "block": "Point of view: Mom tells it, River tells it", "do": "Class slides 6–7. Echo reading of the same bath from two tellers. Who tells it? What does the teller feel? Which sentence proves it?"},
  {"time": "0:24–0:29", "block": "Hands on: Mom or River?", "do": "Class slide 8. You read six sentences; she holds up the MOM or RIVER card and says why."},
  {"time": "0:29–0:35", "block": "A walk in the rain", "do": "Class slide 9. Echo reading of Cam's story and Dad's story. She reads each proving sentence out loud; you tap."},
  {"time": "0:35–0:39", "block": "What do YOU think?", "do": "Class slide 10. River and the mail man. She says: River thinks …. I think …."},
  {"time": "0:39–0:42", "block": "Who thinks that?", "do": "Class slide 11. Mom, Cam and the broom. She says Mom or Cam; you tap."},
  {"time": "0:42–0:45", "block": "The teller and me", "do": "Class slide 12. Grandpa's foot rug; her view and the teller's view."},
  {"time": "0:45–0:50", "block": "Write it: two tellers", "do": "Class slide 13. One sentence as herself and one as Cam on a folded paper, held up to the camera."},
  {"time": "0:50–0:54", "block": "Read and prove: a text from Dad", "do": "Class slide 14. Echo reading: you read the text aloud first, she reads it back. She reads the proving sentence out loud."},
  {"time": "0:54–0:57", "block": "Quick check", "do": "Class slide 15. On her own. She says; you type."},
  {"time": "0:57–1:00", "block": "Wrap-up", "do": "Class slide 16. Show the task list: tonight the After-Class Lesson and 10 minutes of reading; the rest on Tuesday night and Wednesday. Lesson 27 is Tuesday, in person."}],
 "watch": [
  "Telling what happened when you ask what the teller thinks (\"Mom gave River a bath\" for \"How does Mom feel?\"). Ask: \"That is what happened. How does she feel about it?\"",
  "Picking a proof sentence that tells an event, not the thought or feeling. The proving sentence has the feeling in it (I am so glad! I want to go home.).",
  "Giving her own view when you ask for the teller's (\"Baths are good\" for River). Use the frame: River thinks …. I think ….",
  "Saying one teller is wrong. Both tellers are telling what they think; that is what point of view means.",
  "Both tellers say I. She has to ask who would think that, not hunt for a name. A name in the sentence (Let go, Cam!) is not the teller.",
  "On Zoom she cannot tap. If she says \"the second one,\" ask her to read the sentence out loud.",
  "Spelling out loud: t-a-l-e or t-a-y-l for tail, s-t-a-i for stay. Ask: \"Middle or end?\""],
 "packet_key": [
  {"item": "1", "answer": "not glad"},
  {"item": "2", "answer": "What a mess! (Also accept: He shook and got me wet.)"},
  {"item": "3", "answer": "He likes it."},
  {"item": "4", "answer": "It was so much fun!"},
  {"item": "5", "answer": "Cam"},
  {"item": "6", "answer": "Mom"},
  {"item": "7", "answer": "Cam (She is Mom; me is Cam)"},
  {"item": "8", "answer": "Her own view in a whole sentence with a reason, for example: I think the mail man is kind because he brings our mail. It does not have to match River's view."},
  {"item": "9", "answer": "A sentence with I that fits Mom, for example: I can not find my sock."},
  {"item": "10", "answer": "A sentence with I that fits Cam, for example: I got a soft sock to chew. The two sentences should show two different views."},
  {"item": "11", "answer": "The sentence with a describing word, for example: Cam has a big bone."},
  {"item": "12", "answer": "The sentence with a describing word, for example: The cold rain fell on the grass. (or: on the wet grass)"}],
 "notes": "Tonight is light: the After-Class Lesson and 10 minutes of reading. The Practice and page 2 of the Lesson 25 Packet are on Tuesday night; this Packet and Reading Foundations: ai / ay are on Wednesday. That Reading Foundations lesson is the one linked lesson for this unit, and it matches the week's spelling words. Bring the printed Lesson 26 Packet to Lesson 27 so she has it for Wednesday. All the hands-on work today uses the envelope you sent home on Thursday plus paper and a pencil she gets herself; no one at home has to set anything up. Every text in the class lesson is read with echo reading: you read a sentence aloud, she reads it back. The texts she reads on her own are short, with short words she can sound out. Lesson 27 (Tuesday, in person) is <b>Prove it</b>: new short stories, and she rewrites two or three sentences from one point of view to the other, with the spelling check for the six words inside the lesson. Ask her to bring the card envelope. If she scores under 85 on Show What You Know, start Lesson 27 with 5 minutes of the bath stories (Who tells it? How do they feel? Which sentence proves it?), then she retakes it (new set). " + PROMO,
}

RF_TASK = ("<span data-ela></span>Wednesday: do the reading lesson <a href=\"" + RF_URL + "\" target=\"_blank\">"
           "<b>Reading Foundations: ai / ay</b></a>. Read words with <b>ai</b> and <b>ay</b>. Aim for 90. If it is locked, type 1111.")

tasks = [
 "Monday night: do the <a href=\"lesson-26.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
 "Monday night: read your book for <b>10 minutes</b>.",
 "Tuesday night: do the <a href=\"practice-26.html\">Lesson 26 Practice</a>. Try to get 85 or more. Then do <b>page 2</b> of the <a href=\"packet-25.html\">Lesson 25 Packet</a> (the page you saved).",
 "Wednesday: do the <a href=\"packet-26.html\">Lesson 26 Packet</a>, pages 1 and 2.",
 RF_TASK,
 "Lesson 27 is <b>Tuesday, in person</b>. Bring your book and your card envelope.",
]

also = [{"label": "Reading Foundations: ai / ay", "url": RF_URL,
         "how": "Reading practice for this week. Do it on Wednesday (it is on your task list). Read words with ai and ay. Aim for 90 or more. If it is locked, type 1111.",
         "ela": True}]

L = {
 "student": "bristol", "n": 26,
 "title": "Two Tellers, Two Stories",
 "goal": "I can tell what the teller thinks and feels, and find the sentence that proves it.",
 "card": {"desc": "Bristol learns that a teller has a <b>point of view</b>: what the teller <b>thinks and feels</b>. She finds the sentence that proves it, hears the <b>same event from two tellers</b> (Mom tells it, then River tells it), and tells the teller's view apart from her own. It is on Zoom: she holds up her MOM and RIVER cards and writes on paper at home. Longer texts are read with echo reading."},
 "win": "Two tellers, two points of view. You found them both! 💭",
 "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": tasks, "also": also, "teach": {"slides": teach}, "ra_noq": True,
}
if __name__ == "__main__":
    save(L)
