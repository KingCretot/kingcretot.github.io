from h import *
RF="https://readingfoundations.kingcretot.com/KCE_RF_U6L3_OAOW.html"
OA=lambda w:"<b>%s</b>: the <b>oa</b> team says long o. It is in the middle."%w
OW=lambda w:"<b>%s</b>: the <b>ow</b> team says long o. It is at the end."%w
NOOA="The long o sound is in the middle. Which team goes in the middle?"
NOOW="The long o sound is at the end. Which team goes at the end?"
HOA="The missing letters are o and a."
HOW="The missing letters are o and w."
def sp(word,q,ph="Type the word"):
    oa=word in("boat","road","soap")
    return F(q,[word],(OA if oa else OW)(word),NOOA if oa else NOOW,HOA if oa else HOW,ph)

BOAT=P("<b>⛵ The Toy Boat</b><br>Bristol got a new toy boat. Her friend Jade came to play. Jade asked for a turn. Bristol said, \"No. It is mine.\" Bristol played with the boat alone. It was not much fun. Then she gave Jade a turn. They made the boat race in the pool. They laughed and laughed. \"It is more fun with you!\" said Bristol.")
SEEDS=P("<b>🌱 Grandpa's Seeds</b><br>Bristol and Grandpa put seeds in the dirt. The next day, Bristol ran to look. She saw no plants. \"They will not grow!\" she said. \"Just wait,\" said Grandpa. Bristol gave the seeds water each day. In a week, she saw green leaves. \"They are slow,\" she said, \"but they grow!\"")
GNOTE=P("<b>A note from Grandma</b><br>Bristol,<br>I gave Cam a bath today. He ran from the soap three times! I did not quit. At last I got him clean. Now he smells so good. Hard jobs take more than one try!<br>Love, Grandma")
BIKE=P("<b>🚲 The Bike</b><br>Rose got a new bike. She fell on the road. She fell three times. But she got back on each time. By noon, Rose rode all the way home.")
BOWL=P("<b>🥣 The Blue Bowl</b><br>Jay broke his mom's blue bowl. He hid it in the trash. He felt bad all day. Then he told his mom the truth. She gave him a hug. Jay felt much better.")
DNOTE=P("<b>A note from Dad</b><br>Bristol,<br>I was in a rush today. I left the gate open. Cam got out and ran down the road! I got him back. Next time I will slow down and check the gate.<br>Love, Dad")

teach=[
 {"type":"hello","title":"What Did They Learn?","text":"A good story can <b>teach</b> us a thing or two. 📖<br>Today you find the <b>lesson</b> of a story: what the character <b>learns</b>.","visual":{"kind":"emoji","text":"📖💡⛵"},
  "notes":{"do":"Set out on the table: 3 sticky notes marked Did, Happened and Learned; 8 index cards (4 topic cards: sharing, truth, trying, waiting; 4 lesson cards numbered 1 to 4: 1. Sharing makes play more fun. 2. Tell the truth, even when it is hard. 3. Keep trying, and you will get it. 4. Good things take time.); the whiteboard, a marker and her book. Open the Class lesson on your laptop; today she taps and types her own answers.",
   "say":"\"Last week you learned who is telling a story. This week you find what the character learns. We call that the lesson of the story.\"",
   "ask":"\"Did you ever hear someone say, I learned my lesson? What do you think they meant?\"",
   "listen":"Any real idea: they made a mistake and will not do it again; they found a better way. Do not correct her yet; you come back to it on Class slide 8."}},
 {"type":"talk","kick":"Book Talk","title":"What's new in my book?","text":"Think about the book you are reading.","prompts":["What happened in your book since Tuesday?","Read one sentence out loud, nice and slow.","Did someone in your book make a <b>mistake</b> or fix a <b>problem</b>? What happened next?"],"starters":["Since Tuesday, …","My sentence is …","The problem was …"],
  "notes":{"do":"About 6 minutes. She shows you the page.","ask":"\"What happened? Read me one sentence.\" \"Did a character make a mistake or fix a problem? What happened next?\"","listen":"A complete sentence about her book. If she names a mistake or a problem that got fixed, write it on the whiteboard in a few words; you use it again on Class slide 13."}},
 {"type":"learn","kick":"Word Workshop","title":"This week's six words","text":"Two teams say <b>long o</b>. Read each word. Find the team.","steps":[
   {"text":"⛵ <b>boat</b>: the <b>oa</b> team is in the middle."},
   {"text":"🛣️ <b>road</b>: <b>oa</b> in the middle. A car goes on a road."},
   {"text":"🧼 <b>soap</b>: <b>oa</b> in the middle."},
   {"text":"🌱 <b>grow</b>: the <b>ow</b> team is at the end."},
   {"text":"👀 <b>show</b>: <b>ow</b> at the end."},
   {"text":"🐢 <b>slow</b>: <b>ow</b> at the end."}],
  "tip":"<b>oa</b> goes in the middle. <b>ow</b> goes at the end. You will spell these six words on Tuesday.",
  "notes":{"do":"First, she writes any word she missed on Tuesday's spelling check (Lesson 27) one time on the whiteboard. Then reveal one word at a time. Read it first; she reads it back and spells it out loud. She writes all six on the whiteboard in two lists (oa words, ow words) and underlines the team.",
   "say":"\"Both teams say long o. If you hear long o in the middle of a short word, try oa. If you hear it at the end, try ow.\"",
   "ask":"\"Which three words have oa? Where is it in the word?\" \"Which three have ow? Where is it?\"",
   "listen":"boat, road, soap (middle); grow, show, slow (end). If she writes bote, rode or sope, point to the middle and ask which team goes there. If she asks about cow or now, tell her ow can say two sounds; this week it says long o."}},
 {"type":"tap","kick":"Word Workshop","title":"Spell it","text":"Spell it out loud. Then type it.","items":[
   sp("boat","⛵ Grandpa has a ____ on the lake. <i>(b _ _ t)</i>"),
   sp("grow","🌱 Seeds need sun to ____. <i>(gr _ _)</i>"),
   sp("soap","🧼 Wash your hands with ____. <i>(s _ _ p)</i>")],
  "notes":{"do":"She spells each word out loud, letter by letter, then types it herself.","listen":"b-o-a-t, g-r-o-w, s-o-a-p. Watch for bote, gro and sope."}},
 {"type":"learn","kick":"Sentence Workshop","title":"Join two sentences","text":"Two short sentences can be <b>joined</b> with one small word.","steps":[
   {"text":"<b>and</b> adds more: I fed River, <b>and</b> I fed Cam."},
   {"text":"<b>but</b> shows a change: I called Cam, <b>but</b> he did not come."},
   {"text":"<b>so</b> tells what happened next: It was hot, <b>so</b> we swam."}],
  "tip":"Put a <b>comma</b> before the joining word.",
  "notes":{"do":"Write the two short sentences for each one on the whiteboard first (I fed River. I fed Cam.), then reveal the step. She circles the comma and the joining word in each.","say":"\"You can write whole sentences. Now you learn to join two of them. The comma goes before the joining word.\"","ask":"\"What two sentences are inside this long one?\"","listen":"She can name both short sentences each time. It builds on the whole sentences from Lessons 19 to 21; do not re-teach capitals and end marks."}},
 {"type":"order","kick":"Sentence Workshop","title":"Build the joined sentence","text":"Tap the parts in order. Find the <b>joining word</b>.","steps":["It rained all day,","so","we played","in the house."],"why":"<b>It rained all day, so we played in the house.</b> The word <b>so</b> tells what happened next.","hint":"Start with the part that has a capital letter. The joining word comes right after the comma.",
  "notes":{"do":"She taps the four parts in order, then reads the whole sentence out loud. Then she joins two sentences of her own out loud with and, but or so.","ask":"\"Which word joins the two sentences? Where is the comma?\" \"Now join these: I wanted to play. I had to feed the dogs.\"","listen":"so; the comma is right before it. Her own: \"I wanted to play, but I had to feed the dogs.\" Accept so if it makes sense to her and she can say why."}},
 {"type":"recall","kick":"Remember?","title":"Numbers and facts","items":[
   F("Round <b>68</b> to the nearest <b>10</b>. ____",["70"],"68 is between 60 and 70. It is closer to <b>70</b>.","Which two tens is 68 between? Which one is closer?","The two tens are 60 and 70. The middle is 65.","Type a number"),
   F("River gets <b>4</b> treats each day. How many treats in <b>7</b> days? ____",["28"],"Equal groups: 7 × 4 = <b>28</b> treats.","Each day is the same. That is equal groups, so multiply.","Double 7 is 14. Double 14.","Type a number")],
  "notes":{"do":"Check Tuesday's After-Class score (Lesson 27) first. If it is under 85, spend 5 minutes on that skill with one short story on the whiteboard, and she retakes Show What You Know (new set) tonight. She types her own answers.","listen":"70; 28. This keeps her math alive in a reading week."}},
 {"type":"learn","kick":"Learn","title":"The lesson of a story","text":"In many stories, the character <b>learns</b> something. That is the <b>lesson</b> of the story.","visual":{"kind":"bigtext","text":"Did → Happened → Learned","sub":"three things to ask"},"steps":[
   {"text":"1. What did the character <b>do</b>?"},
   {"text":"2. What <b>happened</b>?"},
   {"text":"3. What did the character <b>learn</b>?"},
   {"text":"The lesson is for <b>all of us</b>, not just for the character."},
   {"text":"Big kids call the lesson the <b>theme</b>."}],
  "tip":"The story does not always say the lesson. You find it!",
  "notes":{"do":"Reveal one step at a time. Put the three sticky notes (Did, Happened, Learned) in a row in front of her as you reveal steps 1 to 3.","say":"\"When someone says I learned my lesson, they did a thing, something happened, and now they know better. Stories work the same way.\"","ask":"\"What are the three things we ask?\"","listen":"What did she do? What happened? What did she learn? She touches each sticky note as she says it."}},
 {"type":"tap","kick":"I do, we do","title":"The Toy Boat","text":"Read the story with Jonathan. Then ask the three things.","visual":BOAT,"items":[
   M("1. What did Bristol <b>do</b> at the start?",["She gave Jade the boat.","She would not give Jade a turn.","She went home."],1,"Bristol said, \"No. It is mine.\" She did not share at the start.",["That comes later in the story. What did she do at the start?","Bristol was at home. Look at what she said to Jade."]),
   M("2. What <b>happened</b> when she played alone?",["It was not much fun.","The boat sank.","Jade got mad."],0,"The story says: It was not much fun.",["The story does not say that. Read the middle again.","The story does not say that. Read the middle again."]),
   M("3. What did Bristol <b>learn</b>?",["Boats go in the pool.","Jade likes boats.","Sharing makes play more fun."],2,"When she gave Jade a turn, they laughed and laughed. <b>Sharing makes play more fun.</b>",["That is true, but it is just a small part of the story. What did she learn?","That may be true, but it is not what Bristol learned."])],
  "notes":{"do":"Echo reading: you read the story aloud first, one sentence at a time, and she reads it back. For each question she touches the sticky note (Did, Happened, Learned) and says her answer before she taps.","ask":"\"How was the game with Jade different from the game alone?\" \"Is that lesson just for Bristol, or for all of us?\"","listen":"Alone: not much fun. With Jade: they laughed. The lesson is for all of us. If she picks Boats go in the pool, say: \"That is true in the story. Is it what she learned?\""}},
 {"type":"learn","kick":"Learn","title":"Topic or lesson?","text":"A <b>topic</b> and a <b>lesson</b> are not the same.","visual":{"kind":"bigtext","text":"sharing","sub":"Sharing makes play more fun."},"steps":[
   {"text":"A <b>topic</b> is just <b>one word</b>: sharing."},
   {"text":"A <b>lesson</b> is a <b>whole sentence</b>. It tells what we learn about the topic."},
   {"text":"Topic: <b>sharing</b>. Lesson: <b>Sharing makes play more fun.</b>"},
   {"text":"Topic: <b>truth</b>. Lesson: <b>Tell the truth, even when it is hard.</b>"}],
  "tip":"One word? It is a topic. A whole sentence that teaches? It is a lesson.",
  "notes":{"do":"Lay out the topic card sharing and lesson card 1 side by side. Then truth and lesson card 2.","say":"\"If I ask what the lesson is and you say sharing, you are close. But what about sharing? Tell me in a whole sentence.\"","ask":"\"What is the difference between a topic and a lesson?\"","listen":"A topic is one word; a lesson is a whole sentence that tells what we learn."}},
 {"type":"sort","kick":"Sort it","title":"Topic or lesson?","text":"Read each card out loud. Tap it. Then tap the box.","buckets":["🏷️ Topic","💡 Lesson"],"items":[
   {"text":"sharing","b":0,"why":"One word. It is a topic.","hint":"Is it one word or a whole sentence?"},
   {"text":"Tell the truth, even when it is hard.","b":1,"why":"A whole sentence that teaches. It is a lesson.","hint":"Does it tell what we learn?"},
   {"text":"kindness","b":0,"why":"One word. It is a topic.","hint":"Is it one word or a whole sentence?"},
   {"text":"Keep trying, and you will get it.","b":1,"why":"A whole sentence that teaches. It is a lesson.","hint":"Does it tell what we learn?"},
   {"text":"Good friends help each other.","b":1,"why":"A whole sentence that teaches. It is a lesson.","hint":"Does it tell what we learn?"},
   {"text":"waiting","b":0,"why":"One word. It is a topic.","hint":"Is it one word or a whole sentence?"}],
  "done":"A topic is one word. A lesson is a whole sentence!",
  "notes":{"do":"She reads each card out loud, then taps it and the box.","ask":"For each topic: \"Can you make a lesson about that topic?\"","listen":"Topics: sharing, kindness, waiting. Lessons: the three sentences. Her own lessons can be simple: \"It is good to be kind.\" \"Waiting can be hard.\" Notice that Keep trying, and you will get it is a joined sentence with a comma and and."}},
 {"type":"tap","kick":"We do","title":"Grandpa's Seeds","text":"Read the story with Jonathan. Fill in your three sticky notes.","visual":SEEDS,"items":[
   F("What did Bristol <b>do</b> each day? She gave the seeds ____.",["water","some water"],"The story says: Bristol gave the seeds <b>water</b> each day.","Read the sentence that has <b>each day</b> in it.","It is a thing plants drink.","Type the word"),
   F("What is the <b>topic</b>? Type <b>sharing</b>, <b>truth</b> or <b>waiting</b>. ____",["waiting","wait","waiting."],"Grandpa said, \"Just wait.\" The story is about <b>waiting</b>.","No one shares and no one fibs in this story. What did Grandpa tell her to do?","Grandpa said, \"Just wait.\"","Type the word"),
   M("What did Bristol <b>learn</b>?",["Grandpa has seeds.","Good things take time.","Sharing makes play more fun."],1,"She had to wait a week to see leaves. <b>Good things take time.</b>",["That is true, but it is just a small part of the story.","That is the lesson of The Toy Boat. No one shares in this story."])],
  "notes":{"do":"Echo reading first. Then she writes a few words on each sticky note before she types: Did (gave them water each day), Happened (green leaves in a week), Learned (her own words). About 7 minutes for this slide.","ask":"\"What did she think on day one? What did she see in a week?\" \"Say the lesson in a whole sentence.\"","listen":"Day one: they will not grow. In a week: green leaves. Her lesson in her own words (You have to wait. Plants need time.) is fine; then show her how the choice says the same thing for all of us. Point out but in the last line of the story: it is a joining word."}},
 {"type":"talk","kick":"Hands on","title":"Match the cards","text":"Use the topic cards and the lesson cards.","prompts":["Put each <b>topic</b> card next to its <b>lesson</b> card.","Read each pair out loud.","Pick one lesson. Tell about a time <b>you</b> learned it."],"starters":["The topic … goes with …","I learned this when …","What happened was …"],
  "notes":{"do":"About 5 minutes. Mix the 8 cards face up. She makes four pairs and reads each pair out loud. Then she picks one lesson card and tells a real time from her own life (home, the dogs, a game, a chore) with did, happened, learned. If she named a mistake or a problem from her book in Book Talk, ask which card fits it.","ask":"\"What did you do? What happened? What did you learn?\"","listen":"sharing + 1, truth + 2, trying + 3, waiting + 4. Her own story has all three parts. If she has no idea, tell one of your own first."}},
 {"type":"tap","kick":"Read and prove","title":"A note from Grandma","text":"Read the note. Then find the sentence that <b>proves</b> each answer.","visual":GNOTE,"items":[
   M("Grandma did not give up. Which sentence <b>proves</b> it?",["I gave Cam a bath today.","I did not quit.","Now he smells so good."],1,"<b>I did not quit</b> means she did not give up.",["That tells what she did. It does not tell that she kept going.","That tells how Cam smells. It does not tell that she kept going."]),
   M("Which sentence tells the <b>lesson</b> Grandma learned?",["He ran from the soap three times!","At last I got him clean.","Hard jobs take more than one try!"],2,"The last sentence is for all of us: <b>Hard jobs take more than one try.</b>",["That tells what Cam did. It is not a lesson.","That tells how it ended. What did she learn from it?"]),
   F("What is the <b>topic</b> of Grandma's note? "+TOPIC3+" ____",["trying","try","trying."],"She did not quit. The topic is <b>trying</b>.","Grandma did not quit. Which word fits?","She tried three times.","Type the word")],
  "notes":{"do":"Echo reading: you read the note aloud first, one sentence at a time, and she reads it back. Then she reads each question and touches the sentence in the note before she taps.","ask":"\"Show me the sentence. Put your finger on it.\" \"Which lesson card fits this note?\"","listen":"She points to the exact sentence. Card 3: Keep trying, and you will get it. She finds the spelling word soap in the note."}},
 {"type":"tap","kick":"Quick check","title":"Show me","items":[
   TL("Be kind to new friends.","lesson"),
   M("<i>Kate ate all the grapes. Mae had none and felt sad. The next day, Kate gave Mae half.</i><br>What did Kate <b>learn</b>?",["It is kind to share.","Grapes are sweet.","Mae felt sad."],0,"Kate gave Mae half the next day. She learned to <b>share</b>.",["That may be true, but it is not what Kate learned.","That is a thing that happened. What did Kate learn from it?"])],
  "notes":{"do":"On her own, no help. She reads the short story herself.","listen":"lesson; the first choice."}},
 {"type":"talk","kick":"Wrap-up","title":"Your plan before Monday","text":"Your next lesson is Lesson 29. It is Monday, on Zoom.","prompts":["What <b>three</b> things do you ask to find the lesson?","What is the difference between a <b>topic</b> and a <b>lesson</b>?","What is the <b>first</b> thing you will do tonight?"],"starters":["I ask …","A topic is … A lesson is …","First I will …"],
  "notes":{"do":"Turn the screen away for the first two questions. Then open the course page and show the task list. Hand her the Lesson 28 Packet, the Lesson 27 Packet and an envelope with the 4 numbered lesson cards: she needs the cards next to her on Zoom on Monday.","say":"\"Tonight: the After-Class Lesson and the Lesson 27 Practice. Friday: this Practice. Saturday: the Lesson 27 Packet. Sunday: page 1 of this Packet and Reading Foundations: oa / ow. Read 15 minutes each day. Keep your card envelope with your book for Monday.\"","listen":"What did she do, what happened, what did she learn. A topic is one word; a lesson is a whole sentence. She can name tonight's first task."}},
]

SWING=P("<b>The Swing</b><br>Kate sat on the swing all day. June asked for a turn. Kate said no. June went home sad. Kate had no one to play with. The next day, Kate gave June the first turn.")
MUD=P("<b>Mud on the Rug</b><br>Dean got mud on the rug. He said his dog did it. His dog had to go out in the rain. Dean felt bad. He told his dad the truth. Then Dean cleaned the rug.")
ROPE=P("<b>The Jump Rope</b><br>Mae could not jump rope. She tripped a lot. She did not quit. She tried each day after school. At last, Mae could jump ten times in a row.")
PLUM=P("<b>The Last Plum</b><br>Jay had the last plum. Gail had no snack. Jay cut the plum in half. They ate and talked on the steps. Jay had more fun with a friend.")
COAT=P("<b>The Lost Coat</b><br>Zoe lost her new coat at the park. She told her mom it was at home. Zoe could not sleep that night. The next day, she told the truth. Her mom helped her look, and they found it.")
SHOES=P("<b>Nate's Shoes</b><br>Nate could not tie his shoes. The laces fell out each time. He tried at home each night. He tried in the car. One day, Nate tied both shoes all on his own.")
set1=[
 TL("kindness","topic"),
 TL("Good friends take turns.","lesson"),
 M("What did Kate <b>learn</b>?",["Swings are fun.","Take turns with your friends.","June went home."],1,"Kate had no one to play with. The next day she gave June the first turn. She learned to <b>take turns</b>.",["That may be true, but it is not what Kate learned.","That is a thing that happened. What did Kate learn from it?"],SWING),
 topic("What is the <b>topic</b> of <b>The Swing</b>?","sharing","Kate learned to give June a turn. The topic is <b>sharing</b>.",SWING),
 M("Which sentence <b>proves</b> that Dean did the right thing in the end?",["Dean got mud on the rug.","He said his dog did it.","He told his dad the truth."],2,"In the end, Dean <b>told the truth</b>. That was the right thing.",["That is the mistake at the start. Look at the end.","That was a fib. Look for what he did to fix it."],MUD),
 M("What is the <b>lesson</b> of <b>Mud on the Rug</b>?",["Tell the truth, even when it is hard.","Dogs like the rain.","Keep trying, and you will get it."],0,"Dean felt bad about the fib. Then he told the truth. <b>Tell the truth, even when it is hard.</b>",["The story does not teach that. What did Dean learn?","No one keeps trying in this story. What did Dean do at the end?"],MUD),
 F("The lesson of a story is what the character ____. <i>(l _ _ rns)</i>",["learns","learn","learned"],"The lesson is what the character <b>learns</b>.","Think of the three things: did, happened, …","The missing letters are e and a.","Type the word"),
 sp("boat","⛵ We rode in a ____ on the lake. <i>(b _ _ t)</i>"),
]
set2=[
 TL("Keep trying, and you will get it.","lesson"),
 TL("truth","topic"),
 M("What did Mae <b>learn</b>?",["Jump ropes are long.","Mae tripped a lot.","If you keep trying, you can do it."],2,"Mae did not quit. At last she could jump ten times. <b>If you keep trying, you can do it.</b>",["The story does not say that. What did Mae learn?","That is a thing that happened. What did Mae learn from it?"],ROPE),
 topic("What is the <b>topic</b> of <b>The Jump Rope</b>?","trying","Mae did not quit. The topic is <b>trying</b>.",ROPE),
 M("Which sentence <b>proves</b> that Jay shared?",["Jay had the last plum.","Jay cut the plum in half.","Gail had no snack."],1,"He cut it <b>in half</b> so Gail could have some. That is sharing.",["That tells what Jay had. It does not show sharing.","That tells about Gail. What did Jay do about it?"],PLUM),
 M("What is the <b>lesson</b> of <b>The Last Plum</b>?",["Sharing makes things more fun.","Plums are sweet.","Tell the truth, even when it is hard."],0,"Jay shared, and he had more fun. <b>Sharing makes things more fun.</b>",["The story does not teach that. What did Jay learn?","No one fibs in this story. What did Jay do?"],PLUM),
 F("A topic is just one ____. Type <b>word</b> or <b>sentence</b>.",["word","one word"],"A topic is one <b>word</b>, like sharing.","Think of <b>sharing</b>. Is that a word or a sentence?","A lesson is a whole sentence. A topic is shorter.","word or sentence"),
 sp("soap","🧼 Dad got the ____ to wash River. <i>(s _ _ p)</i>"),
]
set3=[
 TL("helping","topic"),
 TL("It is good to ask for help.","lesson"),
 M("What did Zoe <b>learn</b>?",["Zoe has a new coat.","It is best to tell the truth.","Sharing makes play more fun."],1,"The fib kept her up at night. When she told the truth, her mom helped. <b>It is best to tell the truth.</b>",["That is true, but it is just a small part of the story.","No one shares in this story. What did Zoe do the next day?"],COAT),
 topic("What is the <b>topic</b> of <b>The Lost Coat</b>?","truth","Zoe fibbed and then told the truth. The topic is <b>truth</b>.",COAT),
 M("Which sentence <b>proves</b> that Nate did not give up?",["Nate could not tie his shoes.","The laces fell out each time.","He tried at home each night."],2,"He <b>tried each night</b>. He kept going.",["That is the problem at the start. What did he do about it?","That tells what went wrong. What did Nate do about it?"],SHOES),
 M("What is the <b>lesson</b> of <b>Nate's Shoes</b>?",["Do not quit, and you can do hard things.","Shoes have laces.","Take turns with your friends."],0,"Nate tried each night, and then he did it. <b>Do not quit, and you can do hard things.</b>",["That is true, but it is not a lesson.","No one takes turns in this story. What did Nate do each night?"],SHOES),
 F("A lesson is a whole ____. Type <b>word</b> or <b>sentence</b>.",["sentence","a sentence","whole sentence"],"A lesson is a whole <b>sentence</b>, like Sharing makes play more fun.","Think of <b>Sharing makes play more fun.</b> Is that a word or a sentence?","A topic is one word. A lesson is longer.","word or sentence"),
 sp("grow","🌱 Plants ____ in the sun. <i>(gr _ _)</i>"),
]

slides=[
 {"type":"hello","title":"What Did They Learn? On Your Own","text":"You found the lesson of a story with Jonathan. Now do it on your own! 💡","visual":{"kind":"emoji","text":"📖💡🚲"}},
 {"type":"learn","kick":"Remember","title":"Three things to ask","text":"The <b>lesson</b> of a story is what the character <b>learns</b>.","visual":{"kind":"bigtext","text":"Did → Happened → Learned"},"steps":[
   {"text":"What did the character <b>do</b>? What <b>happened</b>? What did the character <b>learn</b>?"},
   {"text":"A <b>topic</b> is one word: <b>sharing</b>."},
   {"text":"A <b>lesson</b> is a whole sentence: <b>Sharing makes play more fun.</b>"}],
  "tip":"The lesson is for <b>all of us</b>."},
 {"type":"talk","kick":"Say it","title":"Say it out loud","text":"Say these out loud. You can tell your mom or dad!","prompts":["Tell them the <b>three things</b> you ask.","Tell the story of <b>The Toy Boat</b>. What did Bristol learn?","Tell about a time <b>you</b> learned a lesson."],"starters":["I ask …","In the story, …","I learned that …"]},
 {"type":"tap","kick":"Word Workshop","title":"Spell it","text":"Say each word. Then type it.","items":[
   sp("road","🛣️ The car is on the ____. <i>(r _ _ d)</i>"),
   sp("show","👀 Come see! I will ____ you my boat. <i>(sh _ _)</i>"),
   sp("slow","🐢 Not fast. The snail is ____. <i>(sl _ _)</i>")]},
 {"type":"order","kick":"Sentence Workshop","title":"Build the joined sentence","text":"Tap the parts in order. Find the <b>joining word</b>.","steps":["I called Cam,","but","he did not","come to me."],"why":"<b>I called Cam, but he did not come to me.</b> The word <b>but</b> shows a change.","hint":"Start with the part that has a capital letter. The joining word comes right after the comma."},
 {"type":"tap","kick":"Your turn","title":"The Bike","text":"Read the story. Ask the three things.","visual":BIKE,"items":[
   M("What did Rose <b>do</b> each time she fell?",["She got back on.","She went home.","She got a new bike."],0,"The story says: she got back on each time.",["She went home at the end. What did she do each time she fell?","She got the bike at the start. What did she do each time she fell?"]),
   topic("What is the <b>topic</b> of this story?","trying","Rose fell, but she got back on. The topic is <b>trying</b>."),
   M("What did Rose <b>learn</b>?",["Bikes are fast.","Sharing makes play more fun.","Keep trying, and you will get it."],2,"She got back on each time, and by noon she rode home. <b>Keep trying, and you will get it.</b>",["The story does not say that. What did Rose learn?","No one shares in this story. What did Rose do each time she fell?"])]},
 {"type":"tap","kick":"Your turn","title":"The Blue Bowl","text":"Read the story. Ask the three things.","visual":BOWL,"items":[
   F("How did Jay feel when he hid the bowl? He felt ____.",["bad","bad all day","sad"],"The story says: He felt <b>bad</b> all day.","Read the sentence that comes after he hid it.","It is a short word. It rhymes with sad.","Type the word"),
   M("What <b>happened</b> when Jay told the truth?",["His mom got a new bowl.","His mom gave him a hug.","He hid the bowl."],1,"The story says: She gave him a hug.",["The story does not say that. Read the end again.","He hid it before he told the truth. What happened after?"]),
   M("What did Jay <b>learn</b>?",["Tell the truth, and you will feel better.","Bowls can break.","Keep trying, and you will get it."],0,"He felt bad when he hid it. He felt better when he told the truth.",["That is true, but it is not what Jay learned.","Jay did not keep trying. What did he tell his mom?"])]},
 {"type":"sort","kick":"Sort it","title":"Topic or lesson?","text":"Read each one out loud. Tap it. Then tap the box.","buckets":["🏷️ Topic","💡 Lesson"],"items":[
   {"text":"trying","b":0,"why":"One word. It is a topic.","hint":"Is it one word or a whole sentence?"},
   {"text":"Take care of your pets.","b":1,"why":"A whole sentence that teaches. It is a lesson.","hint":"Does it tell what we learn?"},
   {"text":"helping","b":0,"why":"One word. It is a topic.","hint":"Is it one word or a whole sentence?"},
   {"text":"It is good to wait your turn.","b":1,"why":"A whole sentence that teaches. It is a lesson.","hint":"Does it tell what we learn?"},
   {"text":"friends","b":0,"why":"One word. It is a topic.","hint":"Is it one word or a whole sentence?"},
   {"text":"Friends help each other.","b":1,"why":"A whole sentence that teaches. It is a lesson.","hint":"Does it tell what we learn?"}],
  "done":"A topic is one word. A lesson is a whole sentence!"},
 {"type":"tap","kick":"Read and prove","title":"A note from Dad","text":"Read the note. Find the sentence that <b>proves</b> each answer.","visual":DNOTE,"items":[
   M("What did Dad do wrong? Which sentence <b>proves</b> it?",["I got him back.","I left the gate open.","Cam got out and ran down the road!"],1,"Dad <b>left the gate open</b>. That was his mistake.",["That tells how he fixed it. What was the mistake?","That is what happened next. What did Dad do first?"]),
   M("What did Dad <b>learn</b>? Which sentence <b>proves</b> it?",["I was in a rush today.","I got him back.","Next time I will slow down and check the gate."],2,"<b>Next time</b> tells what he learned: slow down and check.",["That tells why it happened. What will he do now?","That tells how he fixed it. What will he do next time?"])]},
 {"type":"recall","kick":"Remember?","title":"Numbers and facts","items":[
   M("Which one is <b>true</b>?",["2,340 &gt; 2,430","2,340 &lt; 2,430","2,340 = 2,430"],1,"Hundreds: 3 is less than 4. So 2,340 is less than 2,430.",["Look at the hundreds: 3 is less than 4.","The hundreds are not the same, so they are not equal."]),
   F("Grandma packs <b>6</b> bags. Each bag has <b>3</b> plums. How many plums? ____",["18"],"Equal groups: 6 × 3 = <b>18</b>.","Each bag has the same. That is equal groups, so multiply.","Count by 3s six times.","Type a number"),
   F("Round <b>342</b> to the nearest <b>100</b>. ____",["300"],"342 is between 300 and 400. It is closer to <b>300</b>.","Which two hundreds is 342 between? Which one is closer?","The two hundreds are 300 and 400. The middle is 350.","Type a number")]},
 {"type":"check","title":"Show What You Know","sets":[set1,set2,set3]},
]

CAKE=P("<b>🍰 Wait for the Cake</b><br>Grandma made a cake. \"Let it cool,\" she said. Rose took a bite too soon. It was hot, and it hurt her lip. Next time, Rose will wait.")
NEW=P("<b>🛝 The New Girl</b><br>A new girl sat alone at the park. Bristol said, \"Come play with us.\" The girl smiled. They played tag all day. Now they are good friends.")
practice={"intro":"Three tries on each one. Only your first try counts. Ask: what did she do, what happened, what did she learn?","questions":[
 TL("waiting","topic"),
 TL("Take care of your things.","lesson"),
 M("What did Rose <b>do</b>?",["She made a cake.","She took a bite too soon.","She let the cake cool."],1,"Grandma said to let it cool, but Rose <b>took a bite too soon</b>.",["Grandma made the cake. What did Rose do?","Grandma said to do that. Did Rose do it?"],CAKE),
 M("What did Rose <b>learn</b>?",["Cake is sweet.","Grandma can bake.","It is good to wait."],2,"The bite was too hot. Next time she will wait. <b>It is good to wait.</b>",["That may be true, but it is not what Rose learned.","That is true, but it is not what Rose learned."],CAKE),
 F("Finish the last sentence of <b>Wait for the Cake</b>.<br>Next time, Rose will ____.",["wait"],"The last sentence says: Next time, Rose will <b>wait</b>.","Read the last sentence of the story.","It rhymes with gate.","Type the word",CAKE),
 TL("friends","topic"),
 M("What did Bristol <b>do</b>?",["She sat alone.","She went home.","She asked the new girl to play."],2,"Bristol said, \"Come play with us.\"",["The new girl sat alone. What did Bristol do?","The story does not say that. What did Bristol say?"],NEW),
 M("What is the <b>lesson</b> of The New Girl?",["Be kind to new people.","Parks have swings.","Keep trying, and you will get it."],0,"Bristol was kind, and she made a good friend. <b>Be kind to new people.</b>",["The story does not teach that. What did Bristol do for the girl?","No one keeps trying in this story. What did Bristol do for the girl?"],NEW),
 M("Bristol's kind act made the girl glad. Which sentence <b>proves</b> it?",["A new girl sat alone at the park.","The girl smiled.","They played tag all day."],1,"<b>The girl smiled.</b> A smile shows she was glad.",["That is the start. It tells she was alone.","That tells what they did. Which sentence shows how she felt?"],NEW),
 sp("road","🛣️ Look both ways when you cross the ____. <i>(r _ _ d)</i>"),
 sp("show","👀 Mom will ____ me how to bake. <i>(sh _ _)</i>"),
 F("Join them. Type <b>and</b>, <b>but</b> or <b>so</b>.<br>I was cold, ____ I got my coat.",["so"],"Being cold is why I got my coat. <b>So</b> tells what happened next.","Which word tells what happened next?","It starts with s.","and, but or so"),
]}

packet={"title":"What Did They Learn?","pages":[[
 {"title":"Part 1: Topic or lesson?","directions":"A topic is one word. A lesson is a whole sentence. Circle one.","items":[
  {"type":"choice","text":"1. sharing","options":["topic","lesson"]},
  {"type":"choice","text":"2. Tell the truth, even when it is hard.","options":["topic","lesson"]},
  {"type":"choice","text":"3. Good things take time.","options":["topic","lesson"]},
  {"type":"choice","text":"4. trying","options":["topic","lesson"]}]},
 {"title":"Part 2: Find the lesson","directions":"Read the story. Ask: what did he do, what happened, what did he learn?"+box("<b>Dean's Bike</b><br>Dean left his bike out in the rain. The next day, it had rust on it. Dean felt sad. Now he puts his bike away each night."),"items":[
  {"type":"problem","text":"5. What did Dean do?","lines":1},
  {"type":"problem","text":"6. What happened to the bike?","lines":1},
  {"type":"choice","text":"7. What did Dean learn?","options":["Bikes are fun.","Take care of your things."]}]}
 ],[
 {"title":"Part 3: Spell it","directions":"Write a word from the word bank. Use each word one time.","items":[
  {"type":"bank","words":["boat","road","soap","grow","show"]},
  {"type":"fill","text":"8. Wash your hands with ____________.","lines":0},
  {"type":"fill","text":"9. Grandpa has a ____________ on the lake.","lines":0},
  {"type":"fill","text":"10. Seeds ____________ in the sun.","lines":0},
  {"type":"fill","text":"11. Look both ways when you cross the ____________.","lines":0},
  {"type":"fill","text":"12. Come here! I will ____________ you my new game.","lines":0}]},
 {"title":"Part 4: Join it","directions":"Make one sentence from two. Use the word in the box. Put a comma before it.","items":[
  {"type":"problem","text":"13. Cam was wet. I got a towel. <b>[so]</b>","lines":1},
  {"type":"problem","text":"14. The snail is slow. It gets there. <b>[but]</b>","lines":1}]},
 {"title":"Part 5: Write the lesson","directions":"Think of <b>The Toy Boat</b>. Write a whole sentence.","items":[
  {"type":"write","text":"15. What did Bristol learn about sharing?","lines":2}]}
 ]]}

teacher={
 "objective":"Bristol finds the lesson (theme) of a short story by asking three things: What did the character do? What happened? What did the character learn? She tells a topic (one word, like sharing) from a lesson (a whole sentence, like Sharing makes play more fun) and knows the lesson is for all of us. The Word and Sentence Workshop starts the long o teams oa and ow and joins two short sentences with and, but or so. Week 10 Day 1 (Learn it). In person: she taps and types her own answers.",
 "materials":[
  "The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers",
  "3 sticky notes marked Did, Happened, Learned",
  "8 index cards: 4 topic cards (sharing, truth, trying, waiting) and 4 lesson cards numbered 1 to 4 (1. Sharing makes play more fun. 2. Tell the truth, even when it is hard. 3. Keep trying, and you will get it. 4. Good things take time.)",
  "Whiteboard and marker, plus paper and pencil; her book",
  "Printed Lesson 28 Packet (2 pages) to send home (page 1 on Sunday, page 2 on Monday's task list), and the printed Lesson 27 Packet (it is on Saturday's line of this list)",
  "To send home for Lesson 29 (Monday, on Zoom): an envelope with the 4 numbered lesson cards. She also needs 2 sheets of paper and a pencil at home; she can get those herself."],
 "plan":[
  {"time":"0:00–0:03","block":"Hello + set out","do":"Class slide 1. Set out the sticky notes, the cards, the whiteboard and her book. Last week: who is telling the story. This week: what the character learns."},
  {"time":"0:03–0:09","block":"Book Talk","do":"Class slide 2. What happened; she reads one sentence; a mistake or a problem in her book and what happened next."},
  {"time":"0:09–0:17","block":"Word and Sentence Workshop","do":"Class slides 3–6. The six oa and ow words; she types three; and, but, so with a comma; she builds one joined sentence and says her own."},
  {"time":"0:17–0:20","block":"Recall","do":"Class slide 7. Check Tuesday's After-Class score (Lesson 27) first. One rounding item and one equal-groups story."},
  {"time":"0:20–0:24","block":"The lesson of a story","do":"Class slide 8. Did, Happened, Learned with the three sticky notes. The lesson is for all of us."},
  {"time":"0:24–0:31","block":"The Toy Boat","do":"Class slide 9. Echo reading: you read each sentence aloud, she reads it back. She touches a sticky note for each question."},
  {"time":"0:31–0:36","block":"Topic or lesson?","do":"Class slides 10–11. One word or a whole sentence; she sorts six cards and makes a lesson for each topic."},
  {"time":"0:36–0:43","block":"Grandpa's Seeds","do":"Class slide 12. Echo reading, then she writes on the three sticky notes and types her answers."},
  {"time":"0:43–0:48","block":"Hands on: match the cards","do":"Class slide 13. Four topic and lesson pairs; then a real time she learned one of the lessons."},
  {"time":"0:48–0:53","block":"Read and prove: a note from Grandma","do":"Class slide 14. Echo reading: you read the note aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time":"0:53–0:57","block":"Quick check","do":"Class slide 15. On her own."},
  {"time":"0:57–1:00","block":"Wrap-up","do":"Class slide 16. Show the task list: Thursday night, Friday, Saturday and Sunday. Hand her both packets and the card envelope. Lesson 29 is Monday, on Zoom."}],
 "watch":[
  "Giving a small part of the story as the lesson (\"Bristol has a boat\"). Say: \"That is true in the story. Is it what she learned?\"",
  "Giving only the topic (\"sharing\"). Say: \"What about sharing? Tell me in a whole sentence.\"",
  "A lesson that is only about the character (\"Bristol should share her boat\"). Accept it today, then ask: \"How would you say it for all of us?\"",
  "Skipping what happened and jumping to a guess. Have her touch the three sticky notes in order every time.",
  "Spelling: bote, rode, sope, gro, sho, slo. oa goes in the middle, ow goes at the end. <i>rode</i> (Rose rode home) and <i>road</i> (the car is on the road) sound the same; the spelling word is the road you drive on.",
  "Leaving out the comma before and, but or so, or picking a joining word that does not make sense. Have her read the joined sentence out loud and check it."],
 "packet_key":[
  {"item":"1","answer":"topic"},{"item":"2","answer":"lesson"},{"item":"3","answer":"lesson"},{"item":"4","answer":"topic"},
  {"item":"5","answer":"He left his bike out in the rain."},
  {"item":"6","answer":"It had rust on it (it got rusty)."},
  {"item":"7","answer":"Take care of your things."},
  {"item":"8","answer":"soap"},{"item":"9","answer":"boat"},{"item":"10","answer":"grow"},{"item":"11","answer":"road"},{"item":"12","answer":"show"},
  {"item":"13","answer":"Cam was wet, so I got a towel."},
  {"item":"14","answer":"The snail is slow, but it gets there."},
  {"item":"15","answer":"A whole sentence that gives the lesson, for example: Sharing makes play more fun. (Also accept: It is more fun to play with a friend.) Check the capital letter and the period."}],
 "notes":"Thursday night and the weekend carry the big homework of the week (the Lesson 27 Practice and Packet are on this list). Tonight: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and the Lesson 27 Practice. Saturday is the Lesson 27 Packet. Sunday has page 1 of this packet and Reading Foundations: oa / ow; packet page 2 is on Monday's task list (Lesson 29). Lesson 29 (Monday, on Zoom) is picking the lesson from choices, proving it with a sentence, and finding two stories with the same lesson. Send the envelope home today (the 4 numbered lesson cards); she gets her own paper and pencil on Monday. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. The stories she reads on her own (After-Class Lesson, Practice, Packet) are short on purpose: four to seven short sentences with words she can sound out. This week's six spelling words (boat, road, soap, grow, show, slow) are checked inside Lesson 30 on Tuesday; nobody at home needs to read a spelling test. If she scores under 85, start Lesson 29 with 5 minutes on The Bike: she says did, happened, learned out loud, then she retakes Show What You Know (new set) before the Lesson 29 After-Class Lesson. Promotion skill this lesson moves: Stories: setting, events, problem, characters."}

L={"student":"bristol","n":28,"title":"What Did They Learn?","goal":"I can find the lesson of a story: what the character learns.",
 "card":{"desc":"Bristol finds the <b>lesson</b> of a story (the theme) by asking three things: what did the character <b>do</b>, what <b>happened</b>, and what did the character <b>learn</b>? She tells a <b>topic</b> (one word, like sharing) from a <b>lesson</b> (a whole sentence, like Sharing makes play more fun). The Word and Sentence Workshop starts the long o teams <b>oa</b> and <b>ow</b> and joins two short sentences with and, but or so."},
 "win":"You found the lesson! Stories teach us things! 💡",
 "slides":slides,"practice":practice,"packet":packet,"teacher":teacher,
 "tasks":[
  "Thursday night: do the <a href=\"lesson-28.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
  "Thursday night: do the <a href=\"practice-27.html\">Lesson 27 Practice</a>.",
  "Friday: do the <a href=\"practice-28.html\">Lesson 28 Practice</a>. Try to get 85 or more.",
  "Saturday: do the <a href=\"packet-27.html\">Lesson 27 Packet</a>, pages 1 and 2.",
  "Sunday: do <b>page 1</b> of the <a href=\"packet-28.html\">Lesson 28 Packet</a>. Save page 2. <span data-ela></span>Then do the reading lesson <a href=\""+RF+"\" target=\"_blank\"><b>Reading Foundations: oa / ow</b></a>. Read and spell words with oa and ow. Aim for 90. If it is locked, type 1111.",
  "Friday, Saturday and Sunday: read your book for <b>15 minutes</b> each day. Look for what a character learns.",
  "Lesson 29 is <b>Monday, on Zoom</b>. Keep your card envelope and your book next to you."],
 "also":[{"label":"Reading Foundations: oa / ow","url":RF,"how":"Reading practice for this week. Do it on Sunday (it is on your task list). Read and spell words with oa and ow. Aim for 90 or more. If it is locked, type 1111.","ela":True}],
 "teach":{"slides":teach},"ra_noq":True}
save(L)
