from h import *
RF="https://readingfoundations.kingcretot.com/KCE_RF_U8L4_Expression.html"
OA=lambda w:"<b>%s</b>: the <b>oa</b> team says long o. It is in the middle."%w
OW=lambda w:"<b>%s</b>: the <b>ow</b> team says long o. It is at the end."%w
def sp(word,q,ph="Type the word"):
    oa=word in("boat","road","soap")
    return F(q,[word],(OA if oa else OW)(word),"The long o sound is in the middle. Which team goes in the middle?" if oa else "The long o sound is at the end. Which team goes at the end?","The missing letters are o and a." if oa else "The missing letters are o and w.",ph)
def join(s,ans,why,say=False,ph="and, but or so"):
    hint={"and":"The second part just adds more.","but":"The second part is a change or a surprise.","so":"The second part tells what happened next."}[ans]
    return F(("Join them. Say" if say else "Join them. Type")+" <b>and</b>, <b>but</b> or <b>so</b>.<br>"+s,[ans],why,"Read it out loud with each word. Which one makes sense?",hint,ph)
def same(q,choices,a,why,no): return M(q+"<br>Which story has the <b>same lesson</b>?",choices,a,why,no)

CASTLE=P("<b>🏖️ The Sand Castle</b><br>Bristol and her friend Kate went to the beach. Each girl made her own sand castle. The waves broke them both. \"Let's make one as a team,\" said Kate. Kate dug a moat. Bristol made a big wall. The waves could not get in. It was the best castle on the beach!")
SHOW=P("<b>🎤 The Show</b><br>Bristol had to sing in a show. She was scared. Her legs shook. \"You can do it,\" said Mom. Bristol took a deep breath and sang. The crowd clapped and clapped. \"I am glad I did not run away,\" she said.")
GPA=P("<b>📱 From Grandpa</b><br>I took the boat out today. The motor would not start. I pulled the cord ten times. Then I asked a man on the dock for help. He fixed it fast. Next time I will ask for help sooner!")
BOX=P("<b>📦 The Big Box</b><br>Mom had a big box. She could not lift it alone. Dad took one side. Bristol took the other side. Up it went! \"We make a good team,\" said Mom.")
PEAS=P("<b>🫛 Green Peas</b><br>Jay did not like peas. But he had not had one yet! \"Just try one,\" said his dad. Jay took a small bite. \"Yum!\" he said. Now Jay eats peas each week.")
CARD=P("<b>💌 A card from June</b><br>Bristol,<br>Thank you for your help in the rain! I had no coat. You held your coat over us both. I did not get wet. You are a kind friend.<br>From, June")

teach=[
 {"type":"hello","title":"Pick the Lesson and Prove It","text":"Today you <b>pick</b> the lesson of a story. 💡<br>Then you <b>prove</b> it with a sentence.","visual":{"kind":"emoji","text":"💡🔎🏖️"},
  "notes":{"do":"Share your screen. Check that she has, next to her: the envelope you sent home on Thursday (the 4 numbered lesson cards), 2 sheets of paper, a pencil and her book. She gets the paper and pencil herself. If the envelope is lost, she holds up 1, 2, 3 or 4 fingers in place of a card; the four lessons are on Class slide 11.",
   "say":"\"On Thursday you found what a character learns. Today you pick the lesson, then you prove it with a sentence from the story. At the end you find two stories with the same lesson.\"",
   "ask":"\"What three things do you ask to find the lesson?\"","listen":"What did she do? What happened? What did she learn?"}},
 {"type":"talk","kick":"Book Talk","title":"Lessons in my book","text":"Think about the book you are reading.","prompts":["What happened in your book since Thursday?","Hold up your page. Read one sentence out loud.","Is a character <b>learning</b> something? What?"],"starters":["Since Thursday, …","My sentence is …","I think … is learning …"],
  "notes":{"do":"About 6 minutes. She holds the page up to the camera and reads one sentence.","ask":"\"What happened?\" \"Is someone in your book learning something? What did they do, and what happened?\"","listen":"A complete sentence about her book. Any sensible idea about what a character is learning is fine; write it on your whiteboard in a few words. You come back to it on Class slide 13."}},
 {"type":"tap","kick":"Word Workshop","title":"Spell it out loud","text":"Spell each word out loud. Jonathan writes what you say.","items":[
   sp("road","🛣️ The bus goes down the ____. <i>(r _ _ d)</i>","Word"),
   sp("show","👀 I will ____ you my new game. <i>(sh _ _)</i>","Word"),
   sp("slow","🐢 The snail is not fast. It is ____. <i>(sl _ _)</i>","Word")],
  "notes":{"do":"She spells each word out loud, letter by letter; you type exactly what she says. Then hold up your whiteboard with boat, soap and grow: she reads each one, looks away, and spells it out loud.","ask":"\"Where is the long o in that word: the middle or the end? Which team goes there?\"","listen":"r-o-a-d, s-h-o-w, s-l-o-w, then the other three. oa in the middle, ow at the end. Note any word she misses; it comes back in the spelling check on Tuesday."}},
 {"type":"tap","kick":"Sentence Workshop","title":"and, but or so?","text":"Read both parts out loud. Say the <b>joining word</b> that fits.","items":[
   M("Cam was wet, ____ I got a towel.",["and","but","so"],2,"Cam was wet. That is why I got a towel. <b>So</b> tells what happened next.",["It can work, but one word shows that the towel came next because Cam was wet.","But shows a change. A towel for a wet dog is no surprise."]),
   M("I called River, ____ she did not come.",["and","but","so"],1,"I called, and I thought she would come. She did not. <b>But</b> shows the change.",["One word shows the surprise better. Did she do what I wanted?","So tells what happened because of it. She did not come because I called? No."]),
   M("Dad made eggs, ____ Mom made toast.",["and","but","so"],0,"The second part just adds more. Use <b>and</b>.",["But shows a change. There is no change here.","So tells what happened because of it. Mom did not make toast because of the eggs."])],
  "notes":{"do":"Read each one aloud with a clap for the blank; she reads it back with her word in it. You tap her pick. Then she says one joined sentence of her own about her weekend.","ask":"\"Where does the comma go?\" \"Why not but?\"","listen":"so, but, and. The comma goes before the joining word. Her own sentence has two whole parts, for example: \"I fed Cam, and I fed River.\""}},
 {"type":"recall","kick":"Remember?","title":"Topic and lesson","items":[
   M("Which one is a <b>lesson</b>, not a topic?",["sharing","Sharing makes play more fun.","boats"],1,"It is a whole sentence that teaches. It is a <b>lesson</b>.",["That is one word. It is a topic.","That is one word. It is not what a story teaches."]),
   F("You ask three things. What did she do? What happened? What did she ____?",["learn","learned"],"Did, happened, <b>learned</b>. The lesson is what the character learns.","It is the last of the three things.","It starts with l.","Say it")],
  "notes":{"do":"Check her Lesson 28 After-Class score and weekend work first. She says each answer; you tap or type it.","listen":"The second choice; learn. If Thursday's score is under 85, do The Bike out loud first (did, happened, learned)."}},
 {"type":"learn","kick":"Learn","title":"Pick it and prove it","text":"Good readers do not guess the lesson. They <b>prove</b> it.","steps":[
   {"text":"1. Read the story. Ask: <b>did, happened, learned</b>."},
   {"text":"2. <b>Pick</b> the lesson. It is a whole sentence for all of us."},
   {"text":"3. <b>Prove it.</b> Find the sentence in the story that shows it."},
   {"text":"Watch out! Some things are <b>true</b> in the story, but they are <b>not the lesson</b>."}],
  "tip":"A small part of the story is true. The lesson is the big thing we learn.",
  "notes":{"do":"Reveal one step at a time. She reads each step back to you.","say":"\"If a choice says Bristol has a boat, that is true. But it is just a small part. It is not what she learned.\"","ask":"\"What do you do after you pick the lesson?\"","listen":"Prove it: find the sentence that shows it."}},
 {"type":"tap","kick":"We do","title":"The Sand Castle","text":"Read the story with Jonathan. Say your pick. Then prove it.","visual":CASTLE,"items":[
   M("What did the girls <b>do</b> at the start?",["Each girl made her own castle.","They went home.","They made one big castle."],0,"At the start, each girl made her <b>own</b> castle.",["The story does not say that. Read the start again.","That comes later. What did they do at the start?"]),
   M("What is the <b>lesson</b> of the story?",["The beach has waves.","We can do more as a team.","Tell the truth, even when it is hard."],1,"Alone, the waves broke each castle. As a team, they made the best one. <b>We can do more as a team.</b>",["That is true, but it is just a small part of the story.","No one fibs in this story. What did the girls do at the end?"]),
   M("The team castle was strong. Which sentence <b>proves</b> it?",["The waves broke them both.","Kate dug a moat.","The waves could not get in."],2,"<b>The waves could not get in.</b> That shows the team castle was strong.",["That is about the first two castles. They were not strong.","That tells what Kate did. Which sentence shows the castle was strong?"])],
  "notes":{"do":"Echo reading: you read the story aloud first, one sentence at a time, and she reads it back. She says her pick for each question and you tap it. For the last one she reads the proving sentence out loud.","ask":"\"What happened to the castles they made alone? What happened to the one they made as a team?\" \"Which choice is true, but just a small part?\"","listen":"Alone: the waves broke them. As a team: the waves could not get in. The beach has waves is true but is not the lesson. She may spot moat: it has the oa team."}},
 {"type":"tap","kick":"We do","title":"The Show","text":"Read the story with Jonathan. Say your pick. Then prove it.","visual":SHOW,"items":[
   M("Bristol was scared. Which sentence <b>proves</b> it?",["The crowd clapped and clapped.","Her legs shook.","Bristol had to sing in a show."],1,"<b>Her legs shook.</b> That shows she was scared.",["That tells what the crowd did at the end.","That tells what she had to do. It does not show how she felt."]),
   M("What is the <b>lesson</b> of the story?",["Be brave, even when you are scared.","Shows are loud.","Good things take time."],0,"She was scared, but she sang. She was glad she did. <b>Be brave, even when you are scared.</b>",["The story does not say that. What did Bristol learn?","Bristol did not have to wait. What did she do when she was scared?"]),
   M("Which one is true in the story, but is <b>not</b> the lesson?",["Do not let fear stop you.","It feels good to try a hard thing.","The crowd clapped."],2,"<b>The crowd clapped</b> is a small part of the story. It does not teach us a thing.",["That is a lesson. It is a whole sentence that teaches.","That is a lesson. It is a whole sentence that teaches."])],
  "notes":{"do":"Echo reading first. She says her pick; you tap it. Point out the title: show is one of her spelling words.","ask":"\"What did she do when she was scared? What happened? How did she feel at the end?\"","listen":"She took a deep breath and sang; the crowd clapped; she was glad. She can say why The crowd clapped is not a lesson: it does not teach us how to act."}},
 {"type":"learn","kick":"Learn","title":"Two stories, one lesson","text":"Two stories can have the <b>same lesson</b>.","steps":[
   {"text":"🚲 <b>The Bike:</b> Rose fell three times. She got back on each time."},
   {"text":"🧼 <b>Grandma's note:</b> Cam ran from the soap three times. Grandma did not quit."},
   {"text":"The people are not the same. The places are not the same."},
   {"text":"But the lesson is the same: <b>Keep trying, and you will get it.</b>"}],
  "tip":"Look past the people and the place. Ask: what did they <b>learn</b>?",
  "notes":{"do":"Reveal one step at a time. Both stories are from Thursday; she retells each in one sentence before you reveal it.","say":"\"A bike and a dog bath do not sound alike. But both people did the same thing: they did not quit.\"","ask":"\"What is the same in the two stories?\"","listen":"They both kept trying (did not quit). She holds up lesson card 3."}},
 {"type":"tap","kick":"Try it","title":"Same lesson?","text":"Read Story 1. Say which story has the <b>same lesson</b>.","items":[
   same("<b>Story 1:</b> Mae fell off the swing. She got back on and tried one more time.",["Dean gave June half of his snack.","Jay missed the ball ten times. He kept at it and got a hit.","Gail told her dad she broke the lamp."],1,"Mae and Jay both <b>kept trying</b>.",["That story is about sharing. Mae did not share.","That story is about the truth. Mae's story is about trying."]),
   same("<b>Story 1:</b> Zoe told her mom, \"I broke the cup. It was me.\"",["Nate said, \"I left the gate open. I am sorry.\"","Rose let Kate ride her bike.","June waited a week for her seeds to grow."],0,"Zoe and Nate both <b>told the truth</b>.",["That story is about sharing. Zoe told the truth.","That story is about waiting. Zoe told the truth."]),
   same("<b>Story 1:</b> Jade let Dean use her paint. They made a big sign.",["Kate tried to tie her shoes nine times.","Mae told the truth about the mud.","Jay gave Rose a turn on his swing."],2,"Jade and Jay both <b>shared</b>.",["That story is about trying. Jade shared her paint.","That story is about the truth. Jade shared her paint."])],
  "notes":{"do":"You read Story 1 aloud; she reads it back. She reads the three choices herself (they are short), says her pick and names the lesson in a whole sentence. You tap.","ask":"\"What is the lesson of both stories? Say it in a whole sentence.\"","listen":"Jay (keep trying); Nate (tell the truth); Jay and Rose on the swing (sharing is fun). A topic word alone is not enough: ask for the sentence."}},
 {"type":"talk","kick":"Hands on","title":"Hold up the card","text":"Get your four lesson cards. Listen to each short story.","prompts":["1. Sharing makes play more fun.","2. Tell the truth, even when it is hard.","3. Keep trying, and you will get it.","4. Good things take time."],"starters":["I hold up card … because …","The character learned …","It is the same lesson as …"],
  "notes":{"do":"About 5 minutes. She lays her four cards on the table at home. Read each short story aloud two times; she holds the card that fits up to the camera and says why. (a) Dean spilled paint on the porch. He told Grandpa right away. (b) June could not whistle. She tried each day for a week. Then she did it. (c) Mae gave half of her clay to Nate. They made a big dog out of clay. (d) Kate put a bean in a cup of dirt. She had to wait ten days to see a leaf. (e) Jay was mad that his loose tooth would not come out. Mom said, \"Give it a few more days.\" It came out on its own.","ask":"\"Why that card?\" \"Which two stories went with the same card?\"","listen":"(a) card 2, (b) card 3, (c) card 1, (d) card 4, (e) card 4. Stories (d) and (e) share a lesson. She gives a because sentence each time."}},
 {"type":"sort","kick":"Sort it","title":"Which lesson?","text":"Read each short story out loud. Say which box it goes in. Jonathan moves it.","buckets":["💪 Keep trying.","🤝 Sharing is fun.","✅ Tell the truth."],"items":[
   {"text":"Gail fell off the bar. She got back up.","b":0,"why":"She got back up. Keep trying.","hint":"What did Gail do after she fell?"},
   {"text":"Dean gave Mae half of his chips.","b":1,"why":"He gave her half. Sharing is fun.","hint":"What did Dean do with his chips?"},
   {"text":"Jay said, \"I did it. I spilled the milk.\"","b":2,"why":"He said he did it. Tell the truth.","hint":"Did Jay hide it or tell?"},
   {"text":"Rose let June play with her doll.","b":1,"why":"She let June play. Sharing is fun.","hint":"What did Rose do with her doll?"},
   {"text":"Nate missed the hoop. He shot again and again.","b":0,"why":"He shot again and again. Keep trying.","hint":"What did Nate do after he missed?"},
   {"text":"Kate told Dad she lost his pen.","b":2,"why":"She told Dad. Tell the truth.","hint":"Did Kate hide it or tell?"}],
  "done":"Two short stories for each lesson. You matched them all!",
  "notes":{"do":"She reads each card out loud and names the box; you move it.","ask":"After the sort: \"Which story has the same lesson as Gail's?\"","listen":"Keep trying: Gail, Nate. Sharing: Dean, Rose. Truth: Jay, Kate. She names Nate's story as the match for Gail's."}},
 {"type":"talk","kick":"Your world","title":"My own story","text":"Use a sheet of paper and a pencil.","prompts":["Pick one of your lesson cards.","Think of a <b>real</b> time from your life that fits it.","Fold your paper in three parts. Draw or write: <b>Did</b>, <b>Happened</b>, <b>Learned</b>.","Hold it up. Tell the story."],"starters":["One time, I …","What happened was …","I learned that …"],
  "notes":{"do":"About 5 minutes. She folds the paper in three herself and draws or writes a few words in each part, then holds it up to the camera and tells it. If she shared an idea about her book in Book Talk, ask which lesson card fits it, or if it needs a new lesson.","ask":"\"What did you do? What happened? What did you learn?\" \"Is your lesson for all of us?\"","listen":"A real story from home (the dogs, a chore, a game, a friend) with all three parts, and the lesson said as a whole sentence. She brings the paper to Lesson 30 on Tuesday."}},
 {"type":"tap","kick":"Read and prove","title":"A text from Grandpa","text":"Read the text. Then say the sentence that <b>proves</b> each answer.","visual":GPA,"items":[
   M("Grandpa tried on his own first. Which sentence <b>proves</b> it?",["I took the boat out today.","I pulled the cord ten times.","He fixed it fast."],1,"He <b>pulled the cord ten times</b> on his own.",["That tells where he went. It does not show that he tried.","That tells what the man did, not what Grandpa tried."]),
   M("What did Grandpa <b>learn</b>? Which sentence <b>proves</b> it?",["The motor would not start.","Then I asked a man on the dock for help.","Next time I will ask for help sooner!"],2,"<b>Next time</b> tells what he learned: ask for help sooner.",["That is the problem. What did he learn from it?","That tells what he did. Which sentence tells what he will do from now on?"])],
  "notes":{"do":"Echo reading: you read the text aloud first, one sentence at a time, and she reads it back. For each question she reads the proving sentence out loud; you tap it.","ask":"\"Read me the sentence that proves it.\" \"Say Grandpa's lesson for all of us.\"","listen":"She reads the exact sentence. A lesson for all of us: It is okay to ask for help. She finds the spelling word boat."}},
 {"type":"tap","kick":"Quick check","title":"Show me","items":[
   M("<i>Gail did not want to swim. \"Just try,\" said Dad. Gail got in the pool. She had a lot of fun.</i><br>What is the <b>lesson</b>?",["Pools are deep.","Try new things. You may like them.","Tell the truth, even when it is hard."],1,"Gail did not want to, but she tried it and had fun.",["The story does not say that. What did Gail learn?","No one fibs in this story. What did Gail do?"]),
   F("<b>Story 1:</b> Rose fell off her bike. She got back on.<br><b>Story 2:</b> Nate tied his shoes after ten tries.<br>Is the lesson the same? Say <b>same</b> or <b>not the same</b>. ____",["same","the same","yes"],"Rose and Nate both kept trying. The lesson is the <b>same</b>.","What did Rose do? What did Nate do?","Did both of them keep trying?","Say it")],
  "notes":{"do":"On her own, no help. She reads the short stories herself and says each answer; you tap or type it.","listen":"The second choice; same."}},
 {"type":"talk","kick":"Wrap-up","title":"Your plan before Tuesday","text":"Your next lesson is Lesson 30, on Tuesday, in person.","prompts":["What do you do <b>after</b> you pick the lesson?","Can two stories have the <b>same</b> lesson? Tell about two.","What is the <b>first</b> thing you will do tonight?"],"starters":["After I pick it, I …","Yes! … and … both …","First I will …"],
  "notes":{"do":"Share the course page and show the task list. Tonight is light: the After-Class Lesson and 10 minutes of reading. The rest is on Tuesday night and Wednesday. Tell her Lesson 30 is Tuesday, in person, and to bring the card envelope, her folded story paper and her book.","say":"\"Tonight: the After-Class Lesson and 10 minutes of reading. That's all for tonight. On Tuesday I see you in person, and you show me your six spelling words.\"","listen":"Prove it with a sentence from the story. Yes: for example The Bike and Grandma's note."}},
]

KITE=P("<b>The Kite</b><br>Gail's kite would not fly. It fell three times. Gail ran fast and let out more string. Up, up it went! Gail was glad she did not quit.")
PAINT=P("<b>Paint on the Wall</b><br>Nate got paint on the wall. \"Who did this?\" asked his mom. \"I did. I am sorry,\" said Nate. His mom was glad he told her. They cleaned the wall side by side.")
SLIDE=P("<b>The Big Slide</b><br>June was scared of the big slide. She stood at the top for a long time. Then she took a deep breath and went down. \"That was fun!\" she said. Now June rides it each day.")
CHALK=P("<b>The Chalk</b><br>Rose had a box of chalk. Jade had none. Rose gave Jade the blue and the green. They drew a long road on the driveway. It was the best day.")
FLAT=P("<b>The Flat Cake</b><br>Dean wanted to see his cake. He opened the oven too soon. The cake went flat. Dean was sad. Next time, he will wait.")
DEEP=P("<b>The Deep End</b><br>Kate could not swim to the deep end. She kicked and kicked each day at the pool. At last, she made it. Dad clapped for her.")
set1=[
 M("What is the <b>lesson</b> of <b>The Kite</b>?",["Kites need string.","Keep trying, and you will get it.","Sharing makes play more fun."],1,"The kite fell three times, but Gail did not quit. <b>Keep trying, and you will get it.</b>",["That is true, but it is just a small part of the story.","No one shares in this story. What did Gail do when the kite fell?"],KITE),
 M("Gail kept trying. Which sentence in <b>The Kite</b> <b>proves</b> it?",["Gail's kite would not fly.","Up, up it went!","Gail was glad she did not quit."],2,"<b>She did not quit.</b> That means she kept trying.",["That is the problem at the start.","That tells what the kite did. Which sentence tells that Gail kept going?"],KITE),
 topic("What is the <b>topic</b> of <b>Paint on the Wall</b>?","truth","Nate said, \"I did.\" The topic is <b>truth</b>.",PAINT),
 M("What is the <b>lesson</b> of <b>Paint on the Wall</b>?",["It is best to tell the truth.","Paint is wet.","Good things take time."],0,"Nate told his mom, and she was glad. <b>It is best to tell the truth.</b>",["That is true, but it is not a lesson.","Nate did not have to wait. What did he say to his mom?"],PAINT),
 same("<b>Story 1:</b> Nate told his mom, \"I got paint on the wall. I am sorry.\"",["Mae gave Jay half of her snack.","Rose fell off her bike and got back on.","Dean said, \"I broke the dish. It was me.\""],2,"Nate and Dean both <b>told the truth</b>.",["That story is about sharing. Nate told the truth.","That story is about trying. Nate told the truth."]),
 join("The kite fell, ____ Gail did not quit.","but","The kite fell. You may think she would quit. She did not! <b>But</b> shows the change."),
 join("It was hot, ____ we went to the pool.","so","It was hot. That is why we went. <b>So</b> tells what happened next."),
 sp("road","🛣️ Cam ran down the ____. <i>(r _ _ d)</i>"),
]
set2=[
 M("What is the <b>lesson</b> of <b>The Big Slide</b>?",["Be brave and try. You may like it.","Slides are tall.","Tell the truth, even when it is hard."],0,"June was scared, but she went down. It was fun! <b>Be brave and try.</b>",["That is true, but it is just a small part of the story.","No one fibs in this story. What did June do when she was scared?"],SLIDE),
 M("June liked the slide in the end. Which sentence in <b>The Big Slide</b> <b>proves</b> it?",["June was scared of the big slide.","Now June rides it each day.","She stood at the top for a long time."],1,"She <b>rides it each day</b> now. That shows she likes it.",["That is how she felt at the start.","That shows she was scared. Look at the end."],SLIDE),
 topic("What is the <b>topic</b> of <b>The Chalk</b>?","sharing","Rose gave Jade some of her chalk. The topic is <b>sharing</b>.",CHALK),
 M("What is the <b>lesson</b> of <b>The Chalk</b>?",["Chalk is for the driveway.","Keep trying, and you will get it.","Sharing makes play more fun."],2,"Rose shared her chalk, and it was the best day. <b>Sharing makes play more fun.</b>",["That is not a lesson. What did Rose learn?","No one keeps trying in this story. What did Rose do with her chalk?"],CHALK),
 same("<b>Story 1:</b> Rose gave Jade two sticks of chalk. They drew a long road.",["Nate told his dad the truth about the gate.","Kate let Zoe use her jump rope. They had a great time.","Gail tried to whistle each day."],1,"Rose and Kate both <b>shared</b>.",["That story is about the truth. Rose shared.","That story is about trying. Rose shared."]),
 join("Jade wanted to draw, ____ she had no chalk.","but","Jade wanted to draw. She could not. <b>But</b> shows the change."),
 join("Dad made eggs for us, ____ Mom made the toast.","and","The second part just adds more. Use <b>and</b>."),
 sp("show","👀 Rose will ____ Jade how to draw a boat. <i>(sh _ _)</i>"),
]
set3=[
 M("What is the <b>lesson</b> of <b>The Flat Cake</b>?",["Cakes are sweet.","Sharing makes play more fun.","It is good to wait."],2,"Dean did not wait, and the cake went flat. <b>It is good to wait.</b>",["That may be true, but it is not what Dean learned.","No one shares in this story. What will Dean do next time?"],FLAT),
 M("Dean learned to wait. Which sentence in <b>The Flat Cake</b> <b>proves</b> it?",["Next time, he will wait.","Dean wanted to see his cake.","The cake went flat."],0,"<b>Next time, he will wait.</b> That tells what he learned.",["That is the start. It does not tell what he learned.","That is what happened. What will he do now?"],FLAT),
 topic("What is the <b>topic</b> of <b>The Deep End</b>?","trying","Kate kicked and kicked each day. The topic is <b>trying</b>.",DEEP),
 M("What is the <b>lesson</b> of <b>The Deep End</b>?",["Pools are deep.","If you keep trying, you can do it.","Tell the truth, even when it is hard."],1,"Kate kicked each day, and at last she made it. <b>If you keep trying, you can do it.</b>",["That is true, but it is not a lesson.","No one fibs in this story. What did Kate do each day?"],DEEP),
 same("<b>Story 1:</b> Kate kicked each day at the pool. At last, she swam to the deep end.",["Jay could not ride his bike. He tried each day, and then he did it.","June gave Mae a turn on the swing.","Zoe told her mom she lost her coat."],0,"Kate and Jay both <b>kept trying</b>.",["That story is about sharing. Kate kept trying.","That story is about the truth. Kate kept trying."]),
 join("The cake was hot, ____ we let it cool.","so","The cake was hot. That is why we let it cool. <b>So</b> tells what happened next."),
 join("I like the pool, ____ I like the beach.","and","The second part just adds more. Use <b>and</b>."),
 sp("slow","🐢 Cam is fast, but River is ____. <i>(sl _ _)</i>"),
]

slides=[
 {"type":"hello","title":"Pick It and Prove It: On Your Own","text":"You picked lessons and proved them with Jonathan. Now do it on your own! 🔎","visual":{"kind":"emoji","text":"💡🔎📦"}},
 {"type":"learn","kick":"Remember","title":"Pick it and prove it","text":"Do not guess the lesson. <b>Prove</b> it.","steps":[
   {"text":"Ask: <b>did, happened, learned</b>."},
   {"text":"<b>Pick</b> the lesson. It is a whole sentence for all of us."},
   {"text":"<b>Prove it</b> with a sentence from the story."},
   {"text":"Two stories can have the <b>same lesson</b>."}],
  "tip":"A small part of the story is true, but it is not the lesson."},
 {"type":"talk","kick":"Say it","title":"Say it out loud","text":"Say these out loud. You can tell your mom or dad!","prompts":["Tell them about <b>The Sand Castle</b>. What is the lesson?","Tell them two stories that have the <b>same lesson</b>.","Read one of your lesson cards. Tell about a time you learned it."],"starters":["The lesson is …","… and … both …","I learned it when …"]},
 {"type":"tap","kick":"Word and Sentence Workshop","title":"Spell it and join it","text":"Type each word. Then pick the joining word.","items":[
   sp("boat","⛵ Grandpa took his ____ out on the lake. <i>(b _ _ t)</i>"),
   sp("soap","🧼 Cam ran from the ____. <i>(s _ _ p)</i>"),
   sp("grow","🌱 Give the seeds water so they ____. <i>(gr _ _)</i>"),
   M("Which word joins them best?<br>I wanted to swim, ____ the pool was closed.",["and","so","but"],2,"I wanted to swim. I could not. <b>But</b> shows the change.",["One word shows the change better. Did I get to swim?","So tells what happened because of it. The pool did not close because I wanted to swim."])]},
 {"type":"tap","kick":"Your turn","title":"The Big Box","text":"Read the story. Pick the lesson. Prove it.","visual":BOX,"items":[
   M("What is the <b>lesson</b>?",["Mom has a big box.","A team can do what one cannot.","Tell the truth, even when it is hard."],1,"Mom could not lift it alone. Three of them could. <b>A team can do what one cannot.</b>",["That is true, but it is just a small part of the story.","No one fibs in this story. Who helped Mom?"]),
   M("Mom needed help. Which sentence <b>proves</b> it?",["She could not lift it alone.","Up it went!","Mom had a big box."],0,"<b>She could not lift it alone.</b> That shows she needed help.",["That tells what happened with help. Which sentence shows she needed it?","That tells what she had. It does not show she needed help."]),
   M("The team did the job. Which sentence <b>proves</b> it?",["Dad took one side.","Mom had a big box.","Up it went!"],2,"<b>Up it went!</b> The box went up, so the team did the job.",["That tells how Dad helped. Which sentence shows the job got done?","That is the start of the story."])]},
 {"type":"tap","kick":"Your turn","title":"Green Peas","text":"Read the story. Pick the lesson. Prove it.","visual":PEAS,"items":[
   M("What did Jay <b>do</b>?",["He made peas for his dad.","He took a small bite.","He ate a big bowl of peas."],1,"The story says: Jay took a <b>small bite</b>.",["The story does not say that. What did Jay do when Dad said to try one?","Not yet! How much did he try at first?"]),
   M("What is the <b>lesson</b>?",["Peas are green.","Sharing makes play more fun.","Try new things. You may like them."],2,"Jay tried a pea, and he liked it. <b>Try new things. You may like them.</b>",["That is true, but it is not a lesson.","No one shares in this story. What did Jay try?"]),
   M("Jay liked the peas. Which sentence <b>proves</b> it?",["\"Yum!\" he said.","Jay did not like peas.","\"Just try one,\" said his dad."],0,"<b>\"Yum!\"</b> shows he liked the taste.",["That is what he said at the start, before he had one.","That is what Dad said. Which sentence shows how Jay felt after the bite?"])]},
 {"type":"tap","kick":"Your turn","title":"Same lesson?","text":"Read Story 1. Which story has the <b>same lesson</b>?","items":[
   same("<b>Story 1:</b> Rose fell off her bike. She got back on.",["Nate missed the ball ten times. He kept at it and got a hit.","Gail gave Zoe half of her snack.","Dean told his dad he broke the lamp."],0,"Rose and Nate both <b>kept trying</b>.",["That story is about sharing. Rose kept trying.","That story is about the truth. Rose kept trying."]),
   same("<b>Story 1:</b> Jay told his mom he broke the blue bowl.",["Mae let June go first on the slide.","Kate said, \"I let the dog out. It was me.\"","Zoe tried to jump rope each day."],1,"Jay and Kate both <b>told the truth</b>.",["That story is about sharing. Jay told the truth.","That story is about trying. Jay told the truth."]),
   F("<b>Story 1:</b> Dean gave Mae half of his chips.<br><b>Story 2:</b> Gail could not whistle. She tried each day.<br>Is the lesson the same? Type <b>same</b> or <b>not the same</b>. ____",["not the same","not same","no","not"],"Dean shared. Gail kept trying. The lessons are <b>not the same</b>.","What did Dean do? What did Gail do?","One story is about sharing. Is the other one?","same or not the same")]},
 {"type":"sort","kick":"Sort it","title":"Which lesson?","text":"Read each short story. Tap it. Then tap its lesson.","buckets":["💪 Keep trying.","🤝 Sharing is fun.","✅ Tell the truth."],"items":[
   {"text":"Mae let Jay ride her bike.","b":1,"why":"She let Jay ride. Sharing is fun.","hint":"What did Mae do with her bike?"},
   {"text":"Zoe could not skate. She got up each time she fell.","b":0,"why":"She got up each time. Keep trying.","hint":"What did Zoe do after she fell?"},
   {"text":"Dean said, \"I ate the last bun.\"","b":2,"why":"He said he did it. Tell the truth.","hint":"Did Dean hide it or tell?"},
   {"text":"June read the hard page three times. Then she got it.","b":0,"why":"She read it three times. Keep trying.","hint":"What did June do when the page was hard?"},
   {"text":"Gail told Mom she broke the vase.","b":2,"why":"She told Mom. Tell the truth.","hint":"Did Gail hide it or tell?"},
   {"text":"Nate gave Rose half of his grapes.","b":1,"why":"He gave her half. Sharing is fun.","hint":"What did Nate do with his grapes?"}],
  "done":"Two stories can have the same lesson!"},
 {"type":"tap","kick":"Read and prove","title":"A card from June","text":"Read the card. Find the sentence that <b>proves</b> each answer.","visual":CARD,"items":[
   M("What kind thing did Bristol do? Which sentence <b>proves</b> it?",["I had no coat.","You held your coat over us both.","I did not get wet."],1,"Bristol <b>held her coat over them both</b>. That was kind.",["That tells June's problem. What did Bristol do about it?","That tells what happened next. What did Bristol do?"]),
   M("What does June think of Bristol? Which sentence <b>proves</b> it?",["Thank you for your help in the rain!","I did not get wet.","You are a kind friend."],2,"June says it: <b>You are a kind friend.</b>",["That says thank you. Which sentence tells what June thinks of Bristol?","That tells what happened. Which sentence tells what June thinks of Bristol?"])]},
 {"type":"recall","kick":"Remember?","title":"Numbers and facts","items":[
   F("Cam has <b>8</b> bags of treats. Each bag has <b>6</b> treats. How many treats? ____",["48"],"Equal groups: 8 × 6 = <b>48</b>.","Each bag has the same. That is equal groups, so multiply.","5 bags make 30. Add 3 more bags: 18.","Type a number"),
   F("Round <b>275</b> to the nearest <b>10</b>. ____",["280"],"275 is in the middle of 270 and 280. The middle goes <b>up</b>: <b>280</b>.","Which two tens is 275 between?","The two tens are 270 and 280. The middle goes up.","Type a number")]},
 {"type":"check","title":"Show What You Know","sets":[set1,set2,set3]},
]

PUZ=P("<b>🧩 The Hard Puzzle</b><br>Bristol could not do the puzzle. She got mad. Then she asked Grandpa for help. He showed her how to start with the edge. They did it side by side.")
GAME=P("<b>🎲 The Game</b><br>Dean and Mae both wanted to go first. They yelled. No one got to play. Then they took turns. The game was fun at last.")
practice={"intro":"Three tries on each one. Only your first try counts. Pick the lesson. Then prove it.","questions":[
 M("What is the <b>lesson</b> of <b>The Hard Puzzle</b>?",["It is okay to ask for help.","Puzzles have edges.","Sharing makes play more fun."],0,"Bristol got mad on her own. With Grandpa's help, she did it. <b>It is okay to ask for help.</b>",["That is true, but it is just a small part of the story.","No one shares in this story. What did Bristol ask Grandpa for?"],PUZ),
 M("Asking for help worked. Which sentence in <b>The Hard Puzzle</b> <b>proves</b> it?",["She got mad.","Bristol could not do the puzzle.","They did it side by side."],2,"<b>They did it.</b> The help worked.",["That is how she felt before she asked.","That is the problem at the start. Look at the end."],PUZ),
 topic("What is the <b>topic</b> of <b>The Game</b>?","sharing","They took turns. Taking turns is a way of <b>sharing</b>.",GAME),
 M("What is the <b>lesson</b> of <b>The Game</b>?",["Games have rules.","Taking turns makes a game fun.","Tell the truth, even when it is hard."],1,"When they yelled, no one played. When they took turns, it was fun.",["That may be true, but it is not what they learned.","No one fibs in this story. What did they do at the end?"],GAME),
 M("Yelling did not help. Which sentence in <b>The Game</b> <b>proves</b> it?",["Dean and Mae both wanted to go first.","No one got to play.","The game was fun at last."],1,"When they yelled, <b>no one got to play</b>.",["That is the problem at the start.","That is what happened when they took turns."],GAME),
 same("<b>Story 1:</b> Bristol asked Grandpa to help with the hard puzzle.",["Jay could not reach the shelf. He asked Mom for a hand.","Rose gave Mae a turn on her bike.","Nate told his dad he lost the leash."],0,"Bristol and Jay both <b>asked for help</b>.",["That story is about sharing. Bristol asked for help.","That story is about the truth. Bristol asked for help."]),
 F("<b>Story 1:</b> Kate told her mom she broke the lamp.<br><b>Story 2:</b> Zoe said, \"I spilled the paint. It was me.\"<br>Is the lesson the same? Type <b>same</b> or <b>not the same</b>. ____",["same","the same","yes"],"Kate and Zoe both told the truth. The lesson is the <b>same</b>.","What did Kate do? What did Zoe do?","Did both of them tell the truth?","same or not the same"),
 join("I asked for help, ____ Grandpa came.","so","I asked. That is why he came. <b>So</b> tells what happened next."),
 join("Dean wanted to go first, ____ Mae wanted to go first too.","and","Mae wanted the same thing. The second part adds more. Use <b>and</b>."),
 join("The puzzle was hard, ____ we did it.","but","It was hard. You may think we could not do it. We did! <b>But</b> shows the change."),
 sp("boat","⛵ The ____ has a red sail. <i>(b _ _ t)</i>"),
 sp("grow","🌱 I ____ one inch each year. <i>(gr _ _)</i>"),
]}

packet={"title":"Pick the Lesson and Prove It","pages":[[
 {"title":"Part 1: The Lost Ball","directions":"Read the story. Pick the lesson. Then prove it."+box("<b>The Lost Ball</b><br>Jay hit a ball into Grandpa's yard. It broke a pot. Jay ran to tell Grandpa. \"Thank you for telling me,\" said Grandpa."),"items":[
  {"type":"choice","text":"1. The lesson is:","options":["Balls are round.","Tell the truth."]},
  {"type":"problem","text":"2. Copy the sentence that proves it.","lines":1}]},
 {"title":"Part 2: The Tall Tower","directions":"Read the story. Pick the lesson. Then prove it."+box("<b>The Tall Tower</b><br>Rose made a block tower. It fell down. She made it one more time. It fell down. The third time, it stood tall."),"items":[
  {"type":"choice","text":"3. The lesson is:","options":["Keep trying.","Share your blocks."]},
  {"type":"problem","text":"4. Copy the sentence that proves it.","lines":1}]}
 ],[
 {"title":"Part 3: Same lesson?","directions":"Which story has the same lesson? Write <b>The Lost Ball</b> or <b>The Tall Tower</b>.","items":[
  {"type":"fill","text":"5. Nate fell off his board. He got back on. ________________","lines":0},
  {"type":"fill","text":"6. Kate told Mom she spilled the juice. ________________","lines":0},
  {"type":"fill","text":"7. Gail could not whistle. She tried each day. ________________","lines":0}]},
 {"title":"Part 4: Join it","directions":"Write <b>and</b>, <b>but</b> or <b>so</b>.","items":[
  {"type":"fill","text":"8. It rained, ______ we stayed in.","lines":0},
  {"type":"fill","text":"9. I fed River, ______ I fed Cam.","lines":0},
  {"type":"fill","text":"10. I looked for my shoe, ______ I did not find it.","lines":0}]},
 {"title":"Part 5: oa or ow?","directions":"Write the long o team: <b>oa</b> or <b>ow</b>.","items":[
  {"type":"fill","text":"11. s ____ p &nbsp;&nbsp;&nbsp; 12. sl ____ &nbsp;&nbsp;&nbsp; 13. r ____ d","lines":0}]},
 {"title":"Part 6: My own story","directions":"Write whole sentences.","items":[
  {"type":"write","text":"14. Tell about a time you kept trying. What did you learn?","lines":2}]}
 ]]}

teacher={
 "objective":"Bristol picks the lesson of a short story from three choices (a small part that is true, a lesson from a different story, and the right lesson) and names the sentence in the story that proves it. She matches two stories that have the same lesson and says that lesson in a whole sentence. She picks and, but or so to join two short sentences. Week 10 Day 2 (Practice it). It is on Zoom: she works with her lesson cards and paper at home and says her answers; you tap and type.",
 "materials":[
  "Zoom with screen share (open the <b>Class lesson</b> from the course page, code 9110)",
  "At her home: the envelope you sent home at Lesson 28 (the 4 numbered lesson cards). If it is lost, she holds up 1, 2, 3 or 4 fingers; the four lessons are on Class slide 11.",
  "At her home, things she gets herself: 2 sheets of paper, a pencil, her book",
  "Your own whiteboard and marker to hold up to the camera",
  "Print the Lesson 29 Packet (2 pages) and bring it to Lesson 30 on Tuesday; it is on Wednesday's line of her task list"],
 "plan":[
  {"time":"0:00–0:02","block":"Hello","do":"Class slide 1. Share your screen. Check her lesson cards, paper, pencil and book. What three things do you ask?"},
  {"time":"0:02–0:08","block":"Book Talk","do":"Class slide 2. What she read since Thursday; she reads one sentence; is a character learning something?"},
  {"time":"0:08–0:14","block":"Word and Sentence Workshop","do":"Class slides 3–4. She spells all six words out loud and you type; then she says and, but or so for three sentences."},
  {"time":"0:14–0:17","block":"Recall: topic and lesson","do":"Class slide 5. Check her Lesson 28 After-Class score and weekend work first. She says each answer; you tap or type."},
  {"time":"0:17–0:20","block":"Pick it and prove it","do":"Class slide 6. Pick the lesson, then find the sentence that shows it. A small part that is true is not the lesson."},
  {"time":"0:20–0:27","block":"The Sand Castle","do":"Class slide 7. Echo reading: you read each sentence aloud, she reads it back. She says her pick and reads the proving sentence out loud."},
  {"time":"0:27–0:32","block":"The Show","do":"Class slide 8. Echo reading, then proof, lesson, and the choice that is true but not the lesson."},
  {"time":"0:32–0:37","block":"Two stories, one lesson","do":"Class slides 9–10. The Bike and Grandma's note; then three Story 1 matches. She says each shared lesson in a whole sentence."},
  {"time":"0:37–0:42","block":"Hands on: hold up the card","do":"Class slide 11. You read five short stories aloud; she holds up the lesson card that fits and says why."},
  {"time":"0:42–0:45","block":"Which lesson?","do":"Class slide 12. She reads each short story and names the box; you move it."},
  {"time":"0:45–0:50","block":"My own story","do":"Class slide 13. A real time from her life for one card: Did, Happened, Learned on folded paper, held up to the camera."},
  {"time":"0:50–0:54","block":"Read and prove: a text from Grandpa","do":"Class slide 14. Echo reading: you read the text aloud first, she reads it back. She reads the proving sentence out loud."},
  {"time":"0:54–0:57","block":"Quick check","do":"Class slide 15. On her own. She says; you tap or type."},
  {"time":"0:57–1:00","block":"Wrap-up","do":"Class slide 16. Show the task list: tonight the After-Class Lesson and 10 minutes of reading; the rest on Tuesday night and Wednesday. Lesson 30 is Tuesday, in person."}],
 "watch":[
  "Picking the choice that is true but small (\"The beach has waves\"). Ask: \"Is that what they learned, or just a part of the story?\"",
  "Picking a lesson she knows well that does not fit this story. Send her back to did, happened, learned.",
  "Proving with the first sentence she sees. Have her read the sentence out loud and say how it shows the lesson.",
  "Matching two stories by the people or the place (two stories with a bike). Ask what each character did and learned.",
  "Saying only a topic word for the shared lesson. Ask for the whole sentence.",
  "Spelling out loud: r-o-d-e for road, s-h-o for show. oa in the middle, ow at the end.",
  "Picking and every time. Have her say the sentence with but and with so and listen for the one that makes sense."],
 "packet_key":[
  {"item":"1","answer":"Tell the truth."},
  {"item":"2","answer":"Jay ran to tell Grandpa. (Also accept: \"Thank you for telling me,\" said Grandpa.)"},
  {"item":"3","answer":"Keep trying."},
  {"item":"4","answer":"She made it one more time. (Also accept: The third time, it stood tall.)"},
  {"item":"5","answer":"The Tall Tower (keep trying)"},
  {"item":"6","answer":"The Lost Ball (tell the truth)"},
  {"item":"7","answer":"The Tall Tower (keep trying)"},
  {"item":"8","answer":"so"},{"item":"9","answer":"and"},{"item":"10","answer":"but"},
  {"item":"11","answer":"oa (soap)"},{"item":"12","answer":"ow (slow)"},{"item":"13","answer":"oa (road)"},
  {"item":"14","answer":"Whole sentences about a real time she kept trying, with what she learned, for example: I could not ride my bike. I tried each day. I learned to keep trying. Check capitals and end marks."}],
 "notes":"Tonight is light: the After-Class Lesson and 10 minutes of reading. The Practice and page 2 of the Lesson 28 Packet are on Tuesday night; this Packet and Reading Foundations: Reading with Expression are on Wednesday. Bring the printed Lesson 29 Packet to Lesson 30 so she has it for Wednesday. All the hands-on work today uses the envelope you sent home on Thursday plus paper and a pencil she gets herself; no one at home has to set anything up. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. The short stories in the choices, the sort and the quick check are short enough for her to read on her own. Lesson 30 (Tuesday, in person) is <b>Prove it</b>: new short stories, the lesson written in her own whole sentence, and the spelling check for the six words (boat, road, soap, grow, show, slow) inside the lesson. Ask her to bring the card envelope and her folded story paper. If she scores under 85 on Show What You Know, start Lesson 30 with 5 minutes on The Big Box (pick the lesson, read the proving sentence out loud), then she retakes it (new set). Promotion skill this lesson moves: Stories: setting, events, problem, characters."}

L={"student":"bristol","n":29,"title":"Pick the Lesson and Prove It","goal":"I can pick the lesson of a story and find the sentence that proves it.",
 "card":{"desc":"Bristol <b>picks</b> the lesson of a short story from three choices and finds the <b>sentence that proves it</b>. She learns that a small part of a story can be true and still not be the lesson, and that <b>two stories can have the same lesson</b>. It is on Zoom: she works with her four lesson cards and paper at home and says her answers."},
 "win":"You picked it and you proved it! 🔎",
 "slides":slides,"practice":practice,"packet":packet,"teacher":teacher,
 "tasks":[
  "Monday night: do the <a href=\"lesson-29.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
  "Monday night: read your book for <b>10 minutes</b>.",
  "Tuesday night: do the <a href=\"practice-29.html\">Lesson 29 Practice</a>. Try to get 85 or more. Then do <b>page 2</b> of the <a href=\"packet-28.html\">Lesson 28 Packet</a> (the page you saved).",
  "Wednesday: do the <a href=\"packet-29.html\">Lesson 29 Packet</a>, pages 1 and 2.",
  "<span data-ela></span>Wednesday: do the reading lesson <a href=\""+RF+"\" target=\"_blank\"><b>Reading Foundations: Reading with Expression</b></a>. Read out loud with feeling, like you are talking. Aim for 90. If it is locked, type 1111.",
  "Lesson 30 is <b>Tuesday, in person</b>. Bring your book, your card envelope and your story paper."],
 "also":[{"label":"Reading Foundations: Reading with Expression","url":RF,"how":"Reading practice for this week. Do it on Wednesday (it is on your task list). Read out loud with feeling, like you are talking. Aim for 90 or more. If it is locked, type 1111.","ela":True}],
 "teach":{"slides":teach},"ra_noq":True}
save(L)
