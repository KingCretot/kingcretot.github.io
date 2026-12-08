from h import *
OA=lambda w:"<b>%s</b>: the <b>oa</b> team says long o. It is in the middle."%w
OW=lambda w:"<b>%s</b>: the <b>ow</b> team says long o. It is at the end."%w
def sp(word,q):
    oa=word in("boat","road","soap")
    return F(q,[word],(OA if oa else OW)(word),"Say it slowly. Where is the long o: the middle or the end?","It starts with <b>%s</b>. The long o team is <b>%s</b>."%(word[:-3] if oa else word[:-2],"oa" if oa else "ow"),"Type the word")
def join(s,ans,why):
    hint={"and":"The second part just adds more.","but":"The second part is a change or a surprise.","so":"The second part tells what happened next."}[ans]
    return F("Join them. Type <b>and</b>, <b>but</b> or <b>so</b>.<br>"+s,[ans],why,"Read it out loud with each word. Which one makes sense?",hint,"and, but or so")
def same(q,choices,a,why,no): return M(q+"<br>Which story has the <b>same lesson</b>?",choices,a,why,no)
def chk(n,word,why):
    return F("✏️ Word %d. Listen to Jonathan. Then type the word. ____"%n,[word],why,"Listen again. Say it slowly. Where is the long o?",None,"Type the word")

WASH=P("<b>🚗 The Car Wash</b><br>Dad and Bristol washed the car. Bristol wanted to be done fast. She left soap on the doors. When the car dried, it had white spots. They had to wash it all over. The next time, Bristol went slow. The car looked great!")
WALK=P("<b>🐕 River's Walk</b><br>\"Hold the leash tight,\" said Mom. Bristol held it with one hand. River saw a cat. She ran down the road! Bristol and Mom ran to get her. Now Bristol holds the leash with two hands.")
MOM=P("<b>A note from Mom</b><br>Bristol,<br>Thank you for your help today! I had six bags to bring in. You took three, and I took three. We were done so fast. A job is quick when we share the work.<br>Love, Mom")
LUNCH=P("<b>🥪 The Lunch Box</b><br>Zoe left her lunch box in the car for a week. It smelled bad! No one would sit by it. Zoe had to scrub it with soap. Now she takes it in each day.")
GMA=P("<b>📱 From Grandma</b><br>I made bread today. I took it out too soon. It was soft and wet in the middle! I had to bake it some more. Next time I will wait for the timer.")

teach=[
 {"type":"hello","title":"Lesson Champion: Prove It","text":"You can find the lesson of a story. 🏆<br>Today you prove it on <b>new</b> stories and <b>write</b> the lesson in your own words.","visual":{"kind":"emoji","text":"🏆💡✏️"},
  "notes":{"do":"Set out on the table: her card envelope (the 4 lesson cards; have a spare set), her folded story paper from Monday, 3 sticky notes marked Did, Happened, Learned, paper, a pencil, the whiteboard and her book. Open the Class lesson on your laptop; today she taps and types her own answers.",
   "say":"\"On Thursday you learned the three things to ask. On Monday you picked the lesson and proved it. Today the stories are new, and you write the lesson yourself.\"",
   "ask":"\"What three things do you ask? What do you do after you pick a lesson?\"","listen":"Did, happened, learned. Then prove it with a sentence from the story."}},
 {"type":"talk","kick":"Book Talk","title":"A lesson in my book","text":"Think about the book you are reading.","prompts":["What happened in your book since Monday?","Read one sentence out loud, nice and slow.","What has a character in your book <b>learned</b>? Say it in a whole sentence."],"starters":["Since Monday, …","My sentence is …","… learned that …"],
  "notes":{"do":"About 6 minutes. She shows you the page. Then she shows you her folded story paper from Monday and tells her own story one more time.","ask":"\"What has a character learned so far?\" \"Can you say it for all of us, with no names?\"","listen":"A complete sentence. If the character has not learned anything yet, she tells a problem the character has and what the character might learn. Her own story has did, happened, learned."}},
 {"type":"tap","kick":"Word Workshop","title":"Spelling check","text":"Jonathan says a word and a sentence. You type the word. Do your best on the <b>first</b> try!","items":[
   chk(1,"boat",OA("boat")),chk(2,"slow",OW("slow")),chk(3,"soap",OA("soap")),chk(4,"show",OW("show")),chk(5,"road",OA("road")),chk(6,"grow",OW("grow"))],
  "notes":{"do":"This is the spelling check for the week; nobody reads a test at home. Say each word, then the sentence, then the word again. She types it herself. Only her first try counts: write down how many of the 6 she spelled right on the first try. If she misses one, she tries again with your help and then writes it one time on the whiteboard.",
   "say":"1. boat: Grandpa has a boat on the lake. 2. slow: A snail is slow. 3. soap: Wash your hands with soap. 4. show: I will show you my room. 5. road: The car is on the road. 6. grow: Plants grow in the sun.",
   "listen":"5 or 6 right on the first try is the goal. Record the score out of 6 in her Weekly Score Log. For word 5 she may type rode: tell her that is the word for Rose rode her bike; this one is the road a car drives on. Words she missed go on the top of the Lesson 31 whiteboard on Thursday."}},
 {"type":"talk","kick":"Sentence Workshop","title":"Join two sentences","text":"Join two short sentences with <b>and</b>, <b>but</b> or <b>so</b>. Write on your paper.","prompts":["Join these: <b>Cam was muddy. I got the soap.</b>","Join these: <b>I like the boat. I get wet.</b>","Check each one: capital letter, <b>comma</b>, joining word, end mark.","Read your sentences out loud."],"starters":["Cam was muddy, …","I like the boat, …","I checked my …"],
  "notes":{"do":"About 4 minutes. She writes both joined sentences on paper, then touches each part of the check: capital letter, comma, joining word, end mark. Then she writes one joined sentence of her own about her dogs.","ask":"\"Why did you pick so? Why but?\" \"Where is your comma?\"","listen":"\"Cam was muddy, so I got the soap.\" \"I like the boat, but I get wet.\" The comma is before the joining word. Her own sentence has two whole parts."}},
 {"type":"recall","kick":"Remember?","title":"Pick and match","items":[
   same("<b>Story 1:</b> Dean could not zip his coat. He tried five times and got it.",["Mae shared her snack with Jay.","Rose could not jump rope. She tried each day and got it.","Gail told the truth about the mud."],1,"Dean and Rose both <b>kept trying</b>.",["That story is about sharing. Dean kept trying.","That story is about the truth. Dean kept trying."]),
   M("<i>Zoe shared her paint with Nate. They made a card for Mom.</i><br>Which one is true, but is <b>not</b> the lesson?",["Sharing is fun.","Zoe has paint.","It is kind to share."],1,"<b>Zoe has paint</b> is a small part of the story. It does not teach us a thing.",["That is a lesson. It is a whole sentence that teaches.","That is a lesson. It is a whole sentence that teaches."])],
  "notes":{"do":"Check her Lesson 29 After-Class score first. If it is under 85, do The Big Box out loud for 5 minutes (pick the lesson, read the proving sentence), and she retakes Show What You Know (new set) tonight. She taps her own answers.","listen":"Rose's story; Zoe has paint."}},
 {"type":"learn","kick":"Learn","title":"Say the lesson in your own words","text":"Today there are <b>no choices</b> to pick from. You write the lesson!","steps":[
   {"text":"1. Ask: <b>did, happened, learned</b>."},
   {"text":"2. Name the <b>topic</b> in one word: <b>truth</b>."},
   {"text":"3. Ask: what does the story teach about it?"},
   {"text":"4. Write a <b>whole sentence</b> for all of us: <b>It is best to tell the truth.</b>"}],
  "tip":"No names in a lesson. It is for <b>all of us</b>.",
  "notes":{"do":"Reveal one step at a time. Use The Blue Bowl from Thursday as the example: she retells it in two sentences first (Jay broke the bowl and hid it; he felt better when he told the truth).","say":"\"If you write Jay should tell his mom, that is only for Jay. Take the name out. Make it work for you and me too.\"","ask":"\"What is the topic? What does the story teach about the truth?\"","listen":"truth; then any whole sentence that teaches: Tell the truth. It feels good to tell the truth. You feel better when you tell the truth."}},
 {"type":"sort","kick":"Sort it","title":"A lesson or not?","text":"Read each one out loud. Is it a <b>lesson</b>?","buckets":["✅ A lesson","❌ Not a lesson"],"items":[
   {"text":"It is kind to help a friend.","b":0,"why":"A whole sentence that teaches all of us. It is a lesson.","hint":"Does it teach all of us how to act?"},
   {"text":"sharing","b":1,"why":"One word. It is only a topic.","hint":"Is it a whole sentence?"},
   {"text":"Rose has a red bike.","b":1,"why":"It is a small part of a story. It does not teach.","hint":"Does it teach all of us how to act?"},
   {"text":"Good things take time.","b":0,"why":"A whole sentence that teaches all of us. It is a lesson.","hint":"Does it teach all of us?"},
   {"text":"truth","b":1,"why":"One word. It is only a topic.","hint":"Is it a whole sentence?"},
   {"text":"Tell the truth.","b":0,"why":"Short, but it is a whole sentence that teaches. It is a lesson.","hint":"Does it tell all of us what to do?"}],
  "done":"A lesson is a whole sentence that teaches all of us!",
  "notes":{"do":"She reads each one out loud, then taps it and the box.","ask":"For each Not a lesson: \"What is it: only a topic, or a small part of a story?\" \"Turn sharing into a lesson.\"","listen":"Lessons: the first, fourth and sixth. sharing and truth are only topics; Rose has a red bike is a small part of a story. She can tell truth (topic) from Tell the truth (lesson)."}},
 {"type":"tap","kick":"New story","title":"The Car Wash","text":"Read the story with Jonathan. Ask the three things.","visual":WASH,"items":[
   M("What did Bristol <b>do</b> the first time?",["She went too fast.","She went slow.","She let Dad do it all."],0,"She wanted to be done fast, and she left soap on the doors.",["That is what she did the next time. What did she do the first time?","The story does not say that. Read the start again."]),
   M("What <b>happened</b>?",["The car looked great the first time.","The car had white spots, and they had to wash it all over.","Dad washed it alone."],1,"The soap dried in white spots. They had to wash it <b>all over</b>.",["It looked great the next time, when she went slow.","The story does not say that. They washed it as a team."]),
   F("Finish the lesson: Take your ____ and do a good job.",["time"],"When Bristol went slow, the car looked great. <b>Take your time and do a good job.</b>","What did Bristol do the next time? She went slow.","It is the word in <b>Good things take ____</b>.","Type the word")],
  "notes":{"do":"Echo reading: you read the story aloud first, one sentence at a time, and she reads it back. She puts a finger on each sticky note (Did, Happened, Learned) as she answers. She types the last answer herself.","ask":"\"What was not the same the next time?\" \"Which two of your spelling words are in this story?\"","listen":"The next time she went slow and the car looked great. soap and slow are in the story."}},
 {"type":"talk","kick":"Write it","title":"Write the lesson","text":"Now write the lesson of <b>The Car Wash</b> in your <b>own</b> words.","prompts":["What is the <b>topic</b>? Say it in one or two words.","Write the lesson in a <b>whole sentence</b> on your paper.","Check it: capital letter, end mark, <b>no names</b>, for all of us.","Read it out loud."],"starters":["The topic is …","It is good to …","When you go slow, …"],
  "notes":{"do":"About 4 minutes. Turn the screen away so she does not copy the last slide. She writes one sentence on paper and runs the lesson check: capital letter, end mark, no names, for all of us. If she writes a sentence with a name (Bristol went slow), ask her to take the name out.","ask":"\"Is your sentence for all of us?\" \"Could a kid who has not read this story learn from it?\"","listen":"Topic: going slow (or taking your time, good work). Any whole sentence that teaches it in her words: It is good to go slow. Do a job right the first time. When you rush, you make a mess. Keep the paper for her folder."}},
 {"type":"tap","kick":"New story","title":"River's Walk","text":"Read the story with Jonathan. Then prove it.","visual":WALK,"items":[
   M("What did Bristol <b>do</b>?",["She held the leash with two hands.","She let River off the leash.","She held the leash with one hand."],2,"Mom said to hold it tight, but Bristol held it with <b>one hand</b>.",["That is what she does now. What did she do at the start?","She did not let River off. How did she hold the leash?"]),
   M("Bristol learned her lesson. Which sentence <b>proves</b> it?",["River saw a cat.","\"Hold the leash tight,\" said Mom.","Now Bristol holds the leash with two hands."],2,"<b>Now</b> she holds it with two hands. That shows what she learned.",["That is what happened. Which sentence shows what Bristol does now?","That is what Mom said at the start. Which sentence shows what Bristol does now?"]),
   M("Which one is the <b>best lesson</b>: a whole sentence for all of us?",["listening","Listen to the people who care for you.","River saw a cat."],1,"It is a whole sentence, it has no names, and it teaches all of us.",["That is only a topic. A lesson is a whole sentence.","That is a small part of the story. It does not teach."])],
  "notes":{"do":"Echo reading first. Before she sees the last question, cover the screen and have her say the lesson in her own words; then show the choices and compare.","ask":"\"Say the lesson in your own words first.\" \"Which spelling word is in this story?\"","listen":"Her own words first (Do what Mom says. Hold on tight. Listen to your mom.), then she picks the second choice. road is in the story."}},
 {"type":"tap","kick":"Fix it","title":"Catch Grandpa's mistakes","text":"Grandpa wrote some lessons. He made mistakes on purpose!","items":[
   M("<i>Jay gave June half of his chips. They had fun.</i><br>Grandpa says the lesson is: <b>sharing</b>. What is wrong?",["It is only a topic. A lesson is a whole sentence.","It has a name in it.","It is a small part of the story."],0,"<b>sharing</b> is one word. It is only the topic.",["There is no name in it. Count the words.","It is not a part of the story. Count the words."]),
   M("<i>Kate fell off her skates. She got back up.</i><br>Grandpa says the lesson is: <b>Kate has skates.</b> What is wrong?",["It is only one word.","It is a small part of the story, not what she learned.","It is too long."],1,"<b>Kate has skates</b> is true, but it does not teach us a thing.",["It has three words. Is it what Kate learned?","It is not too long. Is it what Kate learned?"]),
   M("Which one <b>fixes</b> Grandpa's lesson for Kate's story?",["skates","Kate fell.","Get back up when you fall."],2,"It is a whole sentence with no names. It teaches all of us.",["That is one word. A lesson is a whole sentence.","That is a small part of the story. What did she learn?"])],
  "notes":{"do":"She reads each short story out loud, says what is wrong in her own words, then taps. After the first one she fixes Grandpa's lesson out loud (Sharing is fun. Share with your friends.).","ask":"\"What is wrong with it?\" \"How would you fix it?\"","listen":"Only a topic; a small part of the story; Get back up when you fall. She writes one fixed lesson on the whiteboard."}},
 {"type":"talk","kick":"Write it","title":"Write your own story","text":"Now <b>you</b> are the writer! Use your paper.","prompts":["Pick one of your lesson cards. Do not show Jonathan!","Write a short story about your family, your dogs or your friends. Three sentences: <b>did</b>, <b>happened</b>, <b>learned</b>.","Read it out loud. Can Jonathan find the lesson?"],"starters":["One day, …","Then …","Now …"],
  "notes":{"do":"About 6 minutes. She picks a card, hides it, and writes three sentences on paper (did, happened, and what the character does now). Then she reads it aloud and you say the lesson; she shows the card to check you. If there is time, swap: you tell a story, she writes the lesson.","ask":"\"Which sentence in your story proves the lesson?\"","listen":"Three whole sentences in order, a real-life setting (home, the yard, the dogs), and a lesson you can find. She points to her own proving sentence. Keep the paper for her folder."}},
 {"type":"tap","kick":"Read and prove","title":"A note from Mom","text":"Read the note. Then find the sentence that <b>proves</b> each answer.","visual":MOM,"items":[
   M("How did Bristol help? Which sentence <b>proves</b> it?",["I had six bags to bring in.","You took three, and I took three.","We were done so fast."],1,"Bristol <b>took three bags</b>. That is how she helped.",["That tells the job. What did Bristol do?","That tells what happened next. What did Bristol do?"]),
   M("Which sentence tells the <b>lesson</b>?",["Thank you for your help today!","We were done so fast.","A job is quick when we share the work."],2,"It is for all of us: <b>A job is quick when we share the work.</b>",["That says thank you. It is not a lesson for all of us.","That tells what happened. What do we learn from it?"]),
   F("Find the <b>joining word</b> in this sentence. Type it.<br><b>You took three, and I took three.</b> ____",["and"],"<b>and</b> joins two whole parts: You took three. I took three.","It comes right after the comma.","It is one of these: and, but, so.","Type the word")],
  "notes":{"do":"Echo reading: you read the note aloud first, one sentence at a time, and she reads it back. Then she reads each question and touches the sentence in the note before she taps.","ask":"\"Show me the sentence. Put your finger on it.\" \"Six bags, three each: is that fair? How do you know?\"","listen":"She points to the exact sentence. 3 + 3 = 6 (or 2 × 3 = 6), so each took half."}},
 {"type":"tap","kick":"Quick check","title":"Show me","items":[
   M("<i>Gail did not put the lid on the paint. The next day, the paint was dry and hard. Now Gail puts the lid on.</i><br>Which one is the <b>best lesson</b>?",["paint","Gail has paint.","Take care of your things."],2,"It is a whole sentence with no names. It teaches all of us.",["That is only a topic.","That is a small part of the story. It does not teach."]),
   F("<i>Mae ran in the house with a full cup. The milk spilled on the rug. Now Mae walks.</i><br>Finish the lesson: It is smart to slow ____.",["down"],"Mae ran and spilled. Now she walks. <b>It is smart to slow down.</b>","Mae ran. What does she do now?","Slow ____. It is the other way from up.","Type the word")],
  "notes":{"do":"On her own, no help. She reads the short stories herself and types.","listen":"The third choice; down."}},
 {"type":"talk","kick":"Wrap-up","title":"Your plan before Thursday","text":"Your next lesson is Lesson 31, on Thursday, in person.","prompts":["What is the <b>first</b> thing you will do after class?","What was the hardest part today: <b>find</b> the lesson, <b>prove</b> it or <b>write</b> it? Why?","Tell one lesson you want to remember."],"starters":["First I will …","The hardest part was … because …","I want to remember that …"],
  "notes":{"do":"Turn the screen away for the first question. Then open the course page and show the task list. Tonight: the After-Class Lesson, 10 minutes of reading, and the Tuesday line from Monday's list (the Lesson 29 Practice and page 2 of the Lesson 28 Packet). Wednesday: the Lesson 29 Packet and Reading Foundations: Reading with Expression. The Lesson 30 Practice and Packet will be on Thursday's list.","say":"\"Tonight: the After-Class Lesson and 10 minutes of reading. Then finish Monday's list. This Practice and Packet come on Thursday.\"","listen":"She can name tonight's first task and gives a reason for the hardest part in a complete sentence."}},
]

PLUM=P("<b>The Green Plum</b><br>Mae picked a green plum and took a bite. It was hard and sour. \"Wait a week,\" said her dad. Mae waited. Then the plums were soft and sweet.")
BALL=P("<b>The Ball Game</b><br>Jay could not hit the ball. He missed nine times. He kept his eye on the ball and swung one more time. Smack! The ball went far.")
BOOK=P("<b>The Wet Book</b><br>Rose left her book on the grass. Rain fell all night. The pages got wet and stuck. Rose was sad. Now she keeps her books on a shelf.")
BUNS=P("<b>Two Buns</b><br>June had two buns. Dean had no lunch. June gave him one. Dean smiled. They sat and ate in the shade.")
POOL=P("<b>At the Pool</b><br>\"Walk!\" said Nate's mom. Nate ran on the wet deck. He slipped and scraped his knee. It hurt a lot. Now Nate walks at the pool.")
CUP=P("<b>The Cup</b><br>Gail broke a cup. No one saw. She could hide it. But Gail told her dad. \"Thank you for telling me,\" he said.")
BEST="Which one is the <b>best lesson</b> for <b>%s</b>: a whole sentence for all of us?"
set1=[
 M("In <b>The Green Plum</b>, what <b>happened</b> when Mae did not wait?",["The plum was hard and sour.","The plum was soft and sweet.","Her dad ate the plum."],0,"The green plum was <b>hard and sour</b>.",["That is what happened after she waited a week.","The story does not say that. Read the start again."],PLUM),
 M("Waiting worked. Which sentence in <b>The Green Plum</b> <b>proves</b> it?",["\"Wait a week,\" said her dad.","Mae picked a green plum and took a bite.","Then the plums were soft and sweet."],2,"After she waited, the plums were <b>soft and sweet</b>. Waiting worked.",["That is what Dad told her to do. Which sentence shows it worked?","That is the start, before she waited."],PLUM),
 F("Finish the lesson of <b>The Green Plum</b>.<br>Good things take ____.",["time"],"Mae had to wait a week. <b>Good things take time.</b>","Mae had to wait a week. What did the plums need?","It rhymes with lime.","Type the word",PLUM),
 topic("What is the <b>topic</b> of <b>The Ball Game</b>?","trying","Jay missed nine times and swung one more time. The topic is <b>trying</b>.",BALL),
 M(BEST%"The Ball Game",["trying","Jay missed nine times.","Do not give up when a thing is hard."],2,"It is a whole sentence with no names. It teaches all of us.",["That is only a topic. A lesson is a whole sentence.","That is a small part of the story. It does not teach."],BALL),
 join("Jay missed nine times, ____ he did not quit.","but","He missed a lot. You may think he would quit. He did not! <b>But</b> shows the change."),
 sp("boat","⛵ It floats on a lake. You can ride in it. It is a ____."),
 sp("grow","🌱 Give a seed sun and water. Then it will ____."),
]
set2=[
 M("In <b>The Wet Book</b>, what <b>happened</b> to the book?",["It got lost.","The pages got wet and stuck.","Rose gave it to a friend."],1,"Rain fell all night. The pages got <b>wet and stuck</b>.",["She knew where it was: on the grass. What did the rain do?","The story does not say that. What did the rain do?"],BOOK),
 M("Rose learned her lesson. Which sentence in <b>The Wet Book</b> <b>proves</b> it?",["Now she keeps her books on a shelf.","Rain fell all night.","Rose was sad."],0,"<b>Now</b> she keeps her books on a shelf. That shows what she learned.",["That is what happened. What does Rose do now?","That tells how she felt. What does Rose do now?"],BOOK),
 F("Finish the lesson of <b>The Wet Book</b>.<br>Take ____ of your things.",["care","good care"],"Rose left her book out, and it got wet. <b>Take care of your things.</b>","Rose did not look after her book. Take ____ of your things.","It starts with c. It rhymes with share.","Type the word",BOOK),
 topic("What is the <b>topic</b> of <b>Two Buns</b>?","sharing","June gave Dean one of her buns. The topic is <b>sharing</b>.",BUNS),
 M(BEST%"Two Buns",["June had two buns.","It is kind to share what you have.","sharing"],1,"It is a whole sentence with no names. It teaches all of us.",["That is a small part of the story. It does not teach.","That is only a topic. A lesson is a whole sentence."],BUNS),
 join("June ate one bun, ____ Dean ate one bun.","and","The second part just adds more. Use <b>and</b>."),
 sp("soap","🧼 It makes suds. You wash your hands with it. It is ____."),
 sp("road","🛣️ Cars and trucks drive on it. It is a ____."),
]
set3=[
 M("In <b>At the Pool</b>, what <b>happened</b> when Nate ran?",["He won a race.","His mom ran too.","He slipped and scraped his knee."],2,"He ran on the wet deck, and he <b>slipped</b>.",["There is no race in the story. What happened on the wet deck?","The story does not say that. What happened to Nate?"],POOL),
 M("Nate learned his lesson. Which sentence in <b>At the Pool</b> <b>proves</b> it?",["Nate ran on the wet deck.","Now Nate walks at the pool.","It hurt a lot."],1,"<b>Now</b> Nate walks. That shows what he learned.",["That is the mistake. What does Nate do now?","That tells how it felt. What does Nate do now?"],POOL),
 F("Finish the lesson of <b>At the Pool</b>.<br>Rules keep us ____.",["safe"],"The rule was to walk. Nate ran and got hurt. <b>Rules keep us safe.</b>","What would the rule have kept Nate from? Getting hurt.","It starts with s. It has a magic e. It means not hurt.","Type the word",POOL),
 topic("What is the <b>topic</b> of <b>The Cup</b>?","truth","Gail told her dad what she did. The topic is <b>truth</b>.",CUP),
 M(BEST%"The Cup",["Tell the truth, even when no one saw.","Gail broke a cup.","truth"],0,"It is a whole sentence with no names. It teaches all of us.",["That is a small part of the story. It does not teach.","That is only a topic. A lesson is a whole sentence."],CUP),
 join("The deck was wet, ____ Nate slipped.","so","The deck was wet. That is why he slipped. <b>So</b> tells what happened next."),
 sp("show","👀 Look at me! I will ____ you how to do it."),
 sp("slow","🐢 It is not fast. A snail is ____."),
]

slides=[
 {"type":"hello","title":"Lesson Champion: On Your Own","text":"You wrote lessons in your own words with Jonathan. Now prove it on your own! 🏆","visual":{"kind":"emoji","text":"🏆💡🥪"}},
 {"type":"learn","kick":"Remember","title":"Find it, prove it, write it","text":"You can find the lesson of <b>any</b> story.","steps":[
   {"text":"Ask: <b>did, happened, learned</b>."},
   {"text":"Name the <b>topic</b> in one word."},
   {"text":"Say the <b>lesson</b> in a whole sentence for all of us. <b>No names!</b>"},
   {"text":"<b>Prove it</b> with a sentence from the story."}],
  "tip":"One word is only a topic. A small part of the story is not the lesson."},
 {"type":"talk","kick":"Say it","title":"Say it out loud","text":"Say these out loud. You can tell your mom or dad!","prompts":["Tell them the story of <b>The Car Wash</b>. What is the lesson?","Read them the story <b>you</b> wrote. Can they find the lesson?","Ask them: what is a lesson <b>you</b> learned when you were a kid?"],"starters":["The lesson is …","In my story, …","What did you learn when … ?"]},
 {"type":"tap","kick":"Word Workshop","title":"Spell it","text":"Read the clue. Type the word. No letters to help this time!","items":[
   sp("boat","⛵ Grandpa took it out on the lake. It is his ____."),
   sp("road","🛣️ River ran down the ____ to get the cat."),
   sp("grow","🌱 Seeds need water to ____."),
   sp("slow","🐢 Not fast. The next time, Bristol went ____.")]},
 {"type":"tap","kick":"Sentence Workshop","title":"Is it joined the right way?","text":"Check each one: comma, then the joining word.","items":[
   M("Which one is joined the <b>right</b> way?",["Cam was muddy so, I got the soap.","Cam was muddy, so I got the soap.","Cam was muddy I got the soap."],1,"The comma comes <b>before</b> so: Cam was muddy, <b>so</b> I got the soap.",["The comma goes before the joining word, not after it.","It needs a comma and a joining word."]),
   M("Which one makes <b>sense</b>?",["I like the boat, but I get wet.","I like the boat, so I get wet.","I like the boat but, I get wet."],0,"I like it. Getting wet is the part I may not like. <b>But</b> shows the change.",["So tells what happened because of it. I do not get wet because I like the boat.","The comma goes before the joining word, not after it."])]},
 {"type":"sort","kick":"Sort it","title":"A lesson or not?","text":"Read each one out loud. Tap it. Then tap the box.","buckets":["✅ A lesson","❌ Not a lesson"],"items":[
   {"text":"Take care of your pets.","b":0,"why":"A whole sentence that teaches all of us. It is a lesson.","hint":"Does it teach all of us how to act?"},
   {"text":"trying","b":1,"why":"One word. It is only a topic.","hint":"Is it a whole sentence?"},
   {"text":"Dad has a blue car.","b":1,"why":"It is a small part of a story. It does not teach.","hint":"Does it teach all of us how to act?"},
   {"text":"Be brave and try new things.","b":0,"why":"A whole sentence that teaches all of us. It is a lesson.","hint":"Does it teach all of us?"},
   {"text":"helping","b":1,"why":"One word. It is only a topic.","hint":"Is it a whole sentence?"},
   {"text":"Friends take turns.","b":0,"why":"Short, but it is a whole sentence that teaches. It is a lesson.","hint":"Does it teach all of us how to act?"}],
  "done":"A lesson is a whole sentence that teaches all of us!"},
 {"type":"tap","kick":"Your turn","title":"The Lunch Box","text":"Read the story. Find it. Prove it.","visual":LUNCH,"items":[
   M("What did Zoe <b>do</b>?",["She left her lunch box in the car.","She ate her lunch in the car.","She gave her lunch away."],0,"She <b>left it in the car</b> for a week.",["The story does not say that. Where was the lunch box all week?","The story does not say that. Where was the lunch box all week?"]),
   M("Zoe learned her lesson. Which sentence <b>proves</b> it?",["It smelled bad!","Now she takes it in each day.","No one would sit by it."],1,"<b>Now</b> she takes it in each day. That shows what she learned.",["That is what happened. What does Zoe do now?","That is what happened. What does Zoe do now?"]),
   M("Which one is the <b>best lesson</b>: a whole sentence for all of us?",["Zoe has a lunch box.","lunch","Take care of your things."],2,"It is a whole sentence with no names. It teaches all of us.",["That is a small part of the story. It does not teach.","That is one word. A lesson is a whole sentence."])]},
 {"type":"tap","kick":"Fix it","title":"Catch Grandpa's mistakes","text":"Grandpa made mistakes on purpose. Catch them!","items":[
   M("<i>Dean yelled at Mae. Mae cried. Dean said he was sorry. They were friends again.</i><br>Grandpa says the lesson is: <b>Mae cried.</b> What is wrong?",["It is only a topic.","It is a small part of the story, not the lesson.","It is too long."],1,"<b>Mae cried</b> is true, but it does not teach us a thing.",["A topic is one word. This is a small sentence from the story.","It is not too long. Is it what Dean learned?"]),
   M("Which one <b>fixes</b> Grandpa's lesson?",["Say you are sorry when you hurt a friend.","friends","Dean yelled."],0,"It is a whole sentence with no names. It teaches all of us.",["That is one word. A lesson is a whole sentence.","That is a small part of the story. What did Dean learn?"])]},
 {"type":"tap","kick":"Read and prove","title":"A text from Grandma","text":"Read the text. Find the sentence that <b>proves</b> each answer.","visual":GMA,"items":[
   M("What went wrong? Which sentence <b>proves</b> it?",["I made bread today.","I took it out too soon.","I had to bake it some more."],1,"She <b>took it out too soon</b>. That was the mistake.",["That tells what she made. What was the mistake?","That is how she fixed it. What was the mistake?"]),
   M("What did Grandma <b>learn</b>? Which sentence <b>proves</b> it?",["Next time I will wait for the timer.","It was soft and wet in the middle!","I made bread today."],0,"<b>Next time</b> tells what she learned: wait.",["That is what happened. What will she do next time?","That tells what she made. What will she do next time?"])]},
 {"type":"recall","kick":"Remember?","title":"Numbers and facts","items":[
   F("Mom took <b>3</b> bags. Each bag had <b>9</b> cans. How many cans? ____",["27"],"Equal groups: 3 × 9 = <b>27</b>.","Each bag has the same. That is equal groups, so multiply.","3 tens is 30. Take away 3.","Type a number"),
   F("Round <b>460</b> to the nearest <b>100</b>. ____",["500"],"460 is between 400 and 500. It is past 450, so it is closer to <b>500</b>.","Which two hundreds is 460 between? Which one is closer?","The two hundreds are 400 and 500. The middle is 450.","Type a number")]},
 {"type":"check","title":"Show What You Know","sets":[set1,set2,set3]},
]

FISH=P("<b>🐟 The Fish</b><br>Kate had to feed her fish each day. She forgot for three days. The fish looked weak. Kate felt bad. Now she feeds it when she wakes up.")
BOARD=P("<b>🛹 The Board</b><br>Dean had a new board. Jade asked for a ride. Dean said yes. Jade showed him a new trick. Dean was glad he shared.")
practice={"intro":"Three tries on each one. Only your first try counts. Find the lesson. Prove it.","questions":[
 M("In <b>The Fish</b>, what <b>happened</b> when Kate forgot?",["The fish got big.","The fish looked weak.","Kate got a new fish."],1,"With no food for three days, the fish <b>looked weak</b>.",["The story does not say that. How did the fish look?","The story does not say that. How did the fish look?"],FISH),
 M("Kate learned her lesson. Which sentence in <b>The Fish</b> <b>proves</b> it?",["She forgot for three days.","Kate felt bad.","Now she feeds it when she wakes up."],2,"<b>Now</b> she feeds it when she wakes up. That shows what she learned.",["That is the mistake. What does Kate do now?","That tells how she felt. What does Kate do now?"],FISH),
 F("Finish the lesson of <b>The Fish</b>.<br>Pets need ____ each day.",["food","care","feeding"],"The fish got weak with no food. <b>Pets need food and care each day.</b>","What did Kate forget to do for three days?","Kate forgot to feed it. What does a pet eat?","Type the word",FISH),
 topic("What is the <b>topic</b> of <b>The Board</b>?","sharing","Dean gave Jade a ride on his board. The topic is <b>sharing</b>.",BOARD),
 M("Which one is the <b>best lesson</b> for <b>The Board</b>: a whole sentence for all of us?",["When you share, good things can come back to you.","Dean had a new board.","sharing"],0,"Dean shared, and Jade showed him a trick. It is a whole sentence for all of us.",["That is a small part of the story. It does not teach.","That is only a topic. A lesson is a whole sentence."],BOARD),
 M("Sharing was good for Dean too. Which sentence in <b>The Board</b> <b>proves</b> it?",["Jade asked for a ride.","Jade showed him a new trick.","Dean had a new board."],1,"Dean shared, and then Jade <b>showed him a new trick</b>.",["That tells what Jade wanted. What did Dean get?","That is the start of the story. What did Dean get when he shared?"],BOARD),
 TL("Be brave and try.","lesson"),
 TL("care","topic"),
 join("Kate forgot to feed her fish, ____ it looked weak.","so","She forgot. That is why it looked weak. <b>So</b> tells what happened next."),
 join("Dean had one board, ____ he let Jade ride it.","but","He had just one. You may think he would keep it. He shared! <b>But</b> shows the change."),
 sp("show","👀 Jade will ____ Dean a new trick."),
 sp("soap","🧼 Zoe had to scrub her lunch box with ____."),
]}

packet={"title":"Lesson Champion","pages":[[
 {"title":"Part 1: Find the lesson","directions":"Read the story. Ask: did, happened, learned."+box("<b>The Seeds</b><br>Jay put seeds in a pot. He did not give them water. The seeds did not grow. Then Jay gave them water each day. Soon he had a green plant."),"items":[
  {"type":"problem","text":"1. What happened when Jay gave the seeds no water?","lines":1},
  {"type":"write","text":"2. What did Jay learn? Write the lesson in a whole sentence. No names!","lines":2}]},
 {"title":"Part 2: A lesson or not?","directions":"Circle one.","items":[
  {"type":"choice","text":"3. Tell the truth.","options":["a lesson","not a lesson"]},
  {"type":"choice","text":"4. waiting","options":["a lesson","not a lesson"]},
  {"type":"choice","text":"5. Dean has a red bike.","options":["a lesson","not a lesson"]}]}
 ],[
 {"title":"Part 3: Read and prove","directions":"<b>Note from Dad:</b> I did not check the gas. The car stopped on the road. I had to walk a long way. Next time I will check the gas first.","items":[
  {"type":"problem","text":"6. What went wrong? Copy the sentence that proves it.","lines":1},
  {"type":"problem","text":"7. What did Dad learn? Copy the sentence that proves it.","lines":1}]},
 {"title":"Part 4: Join it","directions":"Make one sentence from two. Use <b>but</b>. Put a comma before it.","items":[
  {"type":"problem","text":"8. The boat is slow. I like it.","lines":1}]},
 {"title":"Part 5: Write your own","directions":"Use your family, your dogs or your friends.","items":[
  {"type":"write","text":"9. Write a short story. Someone learns a lesson.","lines":3},
  {"type":"write","text":"10. What is the lesson of your story?","lines":1}]}
 ]]}

teacher={
 "objective":"Bristol proves she can find the lesson (theme) of new short stories about her own world: she tells what the character did, what happened and what the character learned, picks the sentence that proves it, and writes the lesson in her own whole sentence for all of us (no names). She catches lessons that are only a topic or only a small part of the story and fixes them, and she writes a three-sentence story of her own for a lesson. This week's spelling check (boat, road, soap, grow, show, slow) is inside the lesson, typed. Week 10 Day 3 (Prove it). In person: she taps and types her own answers.",
 "materials":[
  "The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers",
  "Her card envelope from Lesson 28 (the 4 numbered lesson cards); have a spare set of the 4 cards",
  "3 sticky notes marked Did, Happened, Learned; her folded story paper from Lesson 29",
  "Whiteboard and marker, 2 sheets of paper and a pencil, her book",
  "The printed Lesson 29 Packet to hand her for Wednesday. The Lesson 30 Practice and Packet are not on this list; they go on the Lesson 31 list on Thursday, so print the Lesson 30 Packet for Thursday."],
 "plan":[
  {"time":"0:00–0:02","block":"Hello","do":"Class slide 1. Cards, sticky notes, paper, whiteboard and book on the table. What three things do you ask? What do you do after you pick a lesson?"},
  {"time":"0:02–0:08","block":"Book Talk","do":"Class slide 2. What she read since Monday; what a character has learned, in a whole sentence; her own story paper from Monday."},
  {"time":"0:08–0:14","block":"Word Workshop: spelling check","do":"Class slide 3. You say each of the six words with its sentence; she types. Record her first-try score out of 6."},
  {"time":"0:14–0:18","block":"Sentence Workshop","do":"Class slide 4. She joins two pairs of sentences on paper with so and but, runs the check, and writes one of her own."},
  {"time":"0:18–0:21","block":"Recall: pick and match","do":"Class slide 5. Check her Lesson 29 After-Class score first. She taps her own answers."},
  {"time":"0:21–0:27","block":"Say the lesson in your own words","do":"Class slides 6–7. Four steps with The Blue Bowl; then she sorts six cards: a lesson or not?"},
  {"time":"0:27–0:33","block":"The Car Wash","do":"Class slide 8. Echo reading: you read each sentence aloud, she reads it back. Did, happened, and she types the missing word of the lesson."},
  {"time":"0:33–0:37","block":"Write the lesson","do":"Class slide 9. Screen turned away. She writes the lesson of The Car Wash in her own sentence and runs the lesson check."},
  {"time":"0:37–0:42","block":"River's Walk","do":"Class slide 10. Echo reading. She says the lesson in her own words before she sees the choices."},
  {"time":"0:42–0:45","block":"Catch Grandpa's mistakes","do":"Class slide 11. Only a topic, or a small part of the story; she fixes one on the whiteboard."},
  {"time":"0:45–0:51","block":"Write your own story","do":"Class slide 12. She hides a lesson card and writes three sentences; you find the lesson."},
  {"time":"0:51–0:55","block":"Read and prove: a note from Mom","do":"Class slide 13. Echo reading: you read the note aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time":"0:55–0:58","block":"Quick check","do":"Class slide 14. On her own. She types each answer."},
  {"time":"0:58–1:00","block":"Wrap-up","do":"Class slide 15. Show the task list: tonight the After-Class Lesson and 10 minutes of reading, then Monday's list. Lesson 31 is Thursday, in person."}],
 "watch":[
  "Writing a lesson with a name in it (\"Bristol should go slow\"). Say: \"Take the name out. Make it for all of us.\"",
  "Writing only the topic, or two words that are not a sentence (\"going slow\"). Ask: \"What about going slow? Tell me in a whole sentence.\"",
  "Retelling the story in place of the lesson (\"She left soap on the car\"). Ask: \"That is what happened. What did she learn from it?\"",
  "Proving with a sentence about the problem when the question asks what the character learned. Point her to the sentence with Now or Next time.",
  "Her own story has no change in it (nothing is learned). Ask: \"What does your character do now that is not the same?\"",
  "Spelling check: rode for road, sope, bote, gro, sho, slo. oa in the middle, ow at the end.",
  "A comma after the joining word (so, I got the soap) or no comma at all."],
 "packet_key":[
  {"item":"1","answer":"The seeds did not grow."},
  {"item":"2","answer":"A whole sentence for all of us with no names, for example: Plants need water to grow. (Also accept: Take care of your plants. You have to take care of things each day.) Check the capital letter and the period."},
  {"item":"3","answer":"a lesson"},
  {"item":"4","answer":"not a lesson (it is only a topic)"},
  {"item":"5","answer":"not a lesson (it is a small part of a story)"},
  {"item":"6","answer":"Dad did not check the gas. Proof: I did not check the gas. (Also accept: The car stopped on the road.)"},
  {"item":"7","answer":"To check the gas first. Proof: Next time I will check the gas first."},
  {"item":"8","answer":"The boat is slow, but I like it."},
  {"item":"9","answer":"A short real-life story (about three sentences) in which someone does a thing, something happens, and the person learns or changes."},
  {"item":"10","answer":"A whole sentence that fits her own story and works for all of us, with no names. Check the capital letter and the end mark."}],
 "notes":"Tonight is light on purpose: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and 10 minutes of reading, plus the Tuesday line from Monday's list (the Lesson 29 Practice and page 2 of the Lesson 28 Packet). Wednesday is the Lesson 29 Packet and Reading Foundations: Reading with Expression, already on Monday's list. The Lesson 30 Practice and Packet are not assigned here; they will be on the Lesson 31 list on Thursday, so print the Lesson 30 Packet for then. A family project starts at Lesson 31; it is not named on her pages. The spelling check for the week is Class slide 3: record her first-try score out of 6 in her Weekly Score Log; no one at home reads a spelling test. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. The stories she reads on her own tonight are short, with words she can sound out. If she scores under 85 on Show What You Know, start Lesson 31 (Thursday, in person) with 5 minutes on The Lunch Box (did, happened, learned, then the lesson in her own sentence), then she retakes it (new set). Promotion skill this lesson moves: Stories: setting, events, problem, characters."}

L={"student":"bristol","n":30,"title":"Lesson Champion: Find It, Prove It, Write It","goal":"I can find the lesson of a new story and write it in my own whole sentence.",
 "card":{"desc":"Bristol <b>proves</b> she can find the lesson of new short stories about her family, her dogs and her friends. She picks the sentence that proves it, catches a lesson that is only a topic or only a small part of the story, and <b>writes the lesson in her own whole sentence</b>. She also writes a short story of her own. This week's <b>spelling check</b> (six words) is inside the class lesson."},
 "win":"Lesson Champion! You found it, proved it and wrote it! 🏆",
 "slides":slides,"practice":practice,"packet":packet,"teacher":teacher,
 "tasks":[
  "Tuesday night: do the <a href=\"lesson-30.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
  "Tuesday night: read your book for <b>10 minutes</b>. Look for what a character learns.",
  "Tuesday night and Wednesday: finish your <b>Lesson 29 list</b>.",
  "Lesson 31 is <b>Thursday, in person</b>."],
 "also":[],
 "teach":{"slides":teach},"ra_noq":True}
save(L)
