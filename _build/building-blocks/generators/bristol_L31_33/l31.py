from h import *
N=31
# ---------------- reading-proof texts
MOM=P("<b>A note from Mom</b><br>Bristol,<br>Please feed the dogs for me. River gets 2 scoops a day in her bowl. Cam is bigger, so he gets 3 scoops a day. I left 6 treats on the shelf. Share them equally. Each dog gets 3.<br>Love, Mom")
DAD=P("<b>A note from Dad</b><br>Bristol,<br>I got 8 chew sticks at the pet shop. River gets 4. Cam gets 4. That is a fair share. Keep the bag up on the shelf.<br>Love, Dad")
GPA=P("<b>A note from Grandpa</b><br>Bristol,<br>I got a bag of 8 bones. River got 4. Cam got 4. It was a fair share. The dogs wagged and wagged.")
MEL=P("<b>A note from Mom</b><br>Bristol,<br>I cut the melon in 8 parts. You and Jade each get 4 parts. That is fair. Eat at the table, please.")
BALL=P("<b>📱 From Dad</b><br>I got 10 balls for the dogs. River gets 5, and Cam gets 5. Now they will not fight. Do not let them chew the balls up.")

teach=[
 {"type":"hello","title":"River and Cam's Pet Care Guide","text":"Big news! You are going to write a <b>real guide</b>. 📘<br>It tells a helper how to take care of <b>River</b> and <b>Cam</b>.<br>This week's page: <b>Feeding and Treats</b>. Today you learn to <b>share equally</b>.","visual":{"kind":"emoji","text":"🐕📘🦴"},
  "notes":{"do":"Set out on the table: 24 counters (the treats), 4 small paper cups or bowls, the whiteboard, a marker, paper, a pencil, her book, and a new pocket folder with a label that says River and Cam's Pet Care Guide. She writes her name on the folder. Open the Class lesson on your laptop; today she taps and types her own answers. This is the first time she hears about the project, so take your time here.",
   "say":"\"For the next four weeks you are the writer of a real guide: River and Cam's Pet Care Guide. If someone new had to take care of your dogs, your guide would tell them what to do. You make one page each Tuesday. Then you add a cover and present the whole guide to me. This week's page is Feeding and Treats, so this week's math is sharing equally.\"",
   "ask":"\"Who feeds River and Cam at your house? What would a new helper need to know first?\"",
   "listen":"Real answers about her dogs: who feeds them, when, what they like. Let her talk; this is her world. Write two of her ideas on the whiteboard and tell her they can go in the guide."}},
 {"type":"learn","kick":"The guide","title":"Guide facts","text":"A good guide has <b>facts</b>. Here are the facts for this week's page.","steps":[
   {"text":"🐕 <b>River</b> is a girl. She eats <b>2 scoops</b> of food a day."},
   {"text":"🐕 <b>Cam</b> is a boy. He is bigger. He eats <b>3 scoops</b> of food a day."},
   {"text":"🦴 Treats come in a bag. One bag has <b>24 treats</b>."},
   {"text":"📄 You make <b>one page</b> each week. It goes in your <b>project folder</b>."}],
  "tip":"Writers check their facts. Your guide uses these numbers each week.",
  "notes":{"do":"Reveal one fact at a time. She reads each one out loud. Write the three numbers (2 scoops, 3 scoops, 24 treats) on the whiteboard and leave them up for the whole lesson.",
   "say":"\"These are the numbers in your guide. We use the same ones each week so your math and your pages match.\"",
   "ask":"\"Who eats more, River or Cam? Why do you think so?\"",
   "listen":"Cam, because he is bigger. If she says the real amounts at home are not the same, thank her, make a note for yourself, and keep these numbers in the lessons."}},
 {"type":"talk","kick":"Book Talk","title":"Sharing in my book","text":"Think about your chapter book.","prompts":["What happened in your book since Tuesday?","Read one sentence out loud, nice and slow.","Did someone in your book <b>share</b> something or <b>help</b> a friend? Was it <b>fair</b>?"],"starters":["Since Tuesday, …","My sentence is …","It was fair because …"],
  "notes":{"do":"About 5 minutes. She shows you the page. In December she was reading The Critter Club: Liz Learns a Lesson by Callie Barkley; ask what she is reading now and write the title down.","ask":"\"What happened? Read me one sentence.\" \"Did anyone share or split something? Did each one get the same?\"","listen":"A complete sentence about her own book. Any real example of sharing or helping is fine. If there is none, ask about a time she shared with a friend. You use the word fair again on Class slide 8."}},
 {"type":"learn","kick":"Word Workshop","title":"This week's six words","text":"You know these four teams. This week they are all <b>pet words</b>.","steps":[
   {"text":"🐕 <b>tail</b>: the <b>ai</b> team says long a. It is in the middle."},
   {"text":"⛓️ <b>chain</b>: <b>ch</b>, then <b>ai</b> in the middle, then <b>n</b>."},
   {"text":"🎾 <b>play</b>: the <b>ay</b> team says long a. It is at the end."},
   {"text":"🧥 <b>coat</b>: the <b>oa</b> team says long o. It is in the middle."},
   {"text":"🌱 <b>grow</b>: the <b>ow</b> team says long o. It is at the end."},
   {"text":"🥣 <b>bowl</b>: <b>ow</b> says long o here too. Watch out! It comes before the <b>l</b>."}],
  "tip":"Long a: <b>ai</b> or <b>ay</b>. Long o: <b>oa</b> or <b>ow</b>. You will spell these six words on Tuesday.",
  "notes":{"do":"First, she writes any word she missed on Tuesday's spelling check (Lesson 30) one time on the whiteboard. Then reveal one word at a time. Read it first; she reads it back and spells it out loud. She writes all six on the whiteboard in two lists (long a words, long o words) and underlines the team in each.",
   "say":"\"This is a review week: four teams you know, in six words about dogs. A dog has a coat of fur. A chain can be the links on a leash or a tag. Five of the words follow the rule you know. One is tricky: bowl.\"",
   "ask":"\"Which team is in this word? Where is it: the middle or the end?\" \"What is tricky about bowl?\"",
   "listen":"tail, chain (ai, middle); play (ay, end); coat (oa, middle); grow (ow, end); bowl (ow, but not at the end: the l comes after it). Watch for bol, bole, cote, tale, chane, gro."}},
 {"type":"tap","kick":"Word Workshop","title":"Spell it","text":"Spell it out loud. Then type it.","items":[
   SP("bowl","I put River's food in her ____."),
   SP("chain","Cam's name tag is on a small ____."),
   SP("coat","Cam has a thick ____ of fur.")],
  "notes":{"do":"She spells each word out loud, letter by letter, then types it herself.","listen":"b-o-w-l, c-h-a-i-n, c-o-a-t. Watch for bol, chane and cote."}},
 {"type":"tap","kick":"Sentence Workshop","title":"and, but or so?","text":"Join two ideas about the dogs. Pick the <b>joining word</b> that fits.","items":[
   M("River wants a treat, ____ the bag is empty.",["and","but","so"],1,"She wants one. She cannot have one. <b>But</b> shows the change.",["And just adds more. Here there is a problem. Does River get the treat?","So tells what happened because of it. The bag is not empty because River wants a treat."]),
   M("Which word shows <b>why</b>?<br>Cam is bigger, ____ he eats more food.",["and","but","so"],2,"Cam is bigger. That is why he eats more. <b>So</b> shows why.",["And can work, but one word shows why. Which one?","But shows a change. A big dog that eats more is no surprise."]),
   M("I fill the bowl with food, ____ I get fresh water.",["and","but","so"],0,"The second part adds one more job. Use <b>and</b>.",["But shows a change. There is no change here.","So tells why. I do not get water because of the food."])],
  "notes":{"do":"She reads each one out loud with her word in it, then taps. Then she says one joined sentence of her own about River or Cam, and you write it on the whiteboard with the comma.","say":"\"You learned and, but and so in the last unit. This week you use them to write about your dogs. Your guide needs sentences like these.\"","ask":"\"Where does the comma go?\" \"Now you: tell me two things about River in one sentence.\"","listen":"but, so, and. The comma goes before the joining word. Her own sentence has two whole parts, for example: \"River is small, but she runs fast.\" Do not re-teach capitals and end marks; she has them."}},
 {"type":"recall","kick":"Remember?","title":"Equal groups","items":[
   F("River eats <b>2</b> scoops each day. How many scoops in <b>5</b> days? ____",2*5,"Equal groups: 5 × 2 = <b>10</b> scoops.","Each day is the same. That is equal groups, so multiply.","Count by 2s five times."),
   F("Cam eats <b>3</b> scoops each day. How many scoops in <b>4</b> days? ____",3*4,"Equal groups: 4 × 3 = <b>12</b> scoops.","Each day is the same. That is equal groups, so multiply.","Count by 3s four times: 3, 6, 9, …")],
  "notes":{"do":"Check Tuesday's After-Class score (Lesson 30) first. If it is under 85, spend 5 minutes on The Lunch Box (did, happened, learned, then the lesson in her own sentence), and she retakes Show What You Know (new set) tonight. She types her own answers here.","say":"\"You know how to put equal groups together. Today you learn to go the other way: start with them all, and share them out.\"","listen":"10; 12. Equal groups is the idea she needs today, so make sure she says the word equal."}},
 {"type":"learn","kick":"Learn","title":"Share equally","text":"To <b>share</b> is to give some to each one. To share <b>equally</b>, each one gets <b>the same</b>.","visual":G(2,3,"🦴","6 treats, 2 dogs: 3 for each dog"),"steps":[
   {"text":"<b>Equal</b> means <b>the same number</b>."},
   {"text":"A <b>fair share</b>: River gets 3, and Cam gets 3."},
   {"text":"How to do it: deal them out. <b>One for you, one for you</b>, till they are all gone."},
   {"text":"Then count how many <b>each</b> one got."}],
  "tip":"Each one gets the same. That is fair!",
  "notes":{"do":"Reveal one step at a time. Put 2 cups in front of her and deal 6 counters into them one at a time as you say it: one for River, one for Cam. She counts each cup.","say":"\"When you share equally, each one gets the same number. No one gets more. We call that a fair share.\"","ask":"\"How many did River get? How many did Cam get? Is that equal?\"","listen":"3 and 3; yes, equal. She uses the words equal and each. Come back to her Book Talk idea: was the sharing in her book fair?"}},
 {"type":"talk","kick":"Hands on","title":"Share the treats","text":"Use the counters and the cups. The counters are treats!","prompts":["Share <b>8</b> treats in <b>2</b> cups. Deal them one at a time. How many in each cup?","Share <b>12</b> treats in <b>3</b> cups. How many in each cup?","Share <b>20</b> treats in <b>4</b> cups. How many in each cup?","Check: does each cup have <b>the same</b>?"],"starters":["One for you, one for you …","Each cup has …","It is equal because …"],
  "notes":{"do":"About 6 minutes. She does all the dealing. She counts out the total first, then deals one counter at a time into the cups until none are left, then counts one cup and checks the others. Write each result on the whiteboard in words for now: 8 shared by 2 is 4 each.","ask":"\"How do you know it is fair?\" \"What if I move one treat from this cup to that cup? Is it still equal?\"","listen":"4 in each; 4 in each; 5 in each. She checks every cup, not just one. If she deals two at a time and loses track, slow her down to one at a time."}},
 {"type":"learn","kick":"Learn","title":"The division sentence","text":"When you share equally, you <b>divide</b>. Here is how to write it.","visual":{"kind":"bigtext","text":"12 ÷ 3 = 4","sub":"12 divided by 3 equals 4"},"steps":[
   {"text":"<b>12</b> is how many treats <b>in all</b>."},
   {"text":"<b>3</b> is how many cups <b>share</b> them."},
   {"text":"<b>4</b> is how many <b>each</b> cup gets."},
   {"text":"The sign <b>÷</b> says <b>divided by</b>."}],
  "tip":"Start with the big number: how many in all.",
  "notes":{"do":"Reveal one step at a time. Point back to the three results on the whiteboard and write the division sentence next to each one: 8 ÷ 2 = 4, 12 ÷ 3 = 4, 20 ÷ 4 = 5. She reads each one out loud with the words divided by.","say":"\"This is a new sign for you. It has a line with a dot over it and a dot under it. We say divided by.\"","ask":"\"In 20 ÷ 4 = 5, what does the 20 tell us? The 4? The 5?\"","listen":"20 treats in all; 4 cups share them; 5 in each cup. If she writes the small number first (4 ÷ 20), ask: \"How many did we start with?\""}},
 {"type":"tap","kick":"We do","title":"Share and write it","text":"Read each story. Share. Then write the division sentence.","items":[
   F("Bristol has <b>10</b> treats. She shares them equally with <b>2</b> dogs. How many treats does each dog get? ____",D(10,2),"10 shared by 2 dogs: <b>5</b> for River and 5 for Cam. 10 ÷ 2 = 5.","Deal 10 into 2 cups, one at a time. Count one cup.","Count by 2s to 10. How many counts?",visual=G(1,10,"🦴","10 treats in all")),
   M("Which <b>division sentence</b> fits that story?",["10 − 2 = 8","10 ÷ 2 = 5","10 × 2 = 20"],1,"10 in all, 2 dogs share, 5 each: <b>10 ÷ 2 = 5</b>.",["That takes 2 away. No treats are taken away. They are shared.","That makes 2 groups of 10. Bristol has only 10 treats in all."]),
   F("Grandma has <b>18</b> dog bones. She puts them in <b>3</b> bags. Each bag gets the same. How many bones in each bag? ____",D(18,3),"18 shared by 3 bags: <b>6</b> in each bag. 18 ÷ 3 = 6.","Deal 18 into 3 cups, one at a time. Count one cup.","Count by 3s to 18. How many counts?")],
  "notes":{"do":"She reads each story out loud. For the first one she uses the counters and 2 cups, then types. For the last one she may use counters or draw 3 circles on the whiteboard and deal dots. She writes 18 ÷ 3 = 6 on the whiteboard and reads it.","ask":"\"What is the number in all? How many share? How many does each one get?\"","listen":"5; 10 ÷ 2 = 5; 6. If she picks 10 − 2 = 8, ask: \"Did Bristol take treats away, or did she share them?\""}},
 {"type":"build","kick":"Build it","title":"Fill the bags","text":"Mom has <b>20</b> treats. She puts them in <b>4</b> bags. Each bag gets <b>the same</b>. Build the bags.","groups":4,"each":D(20,4),"emoji":"🦴","why":"4 bags with 5 in each is 20 treats. <b>20 ÷ 4 = 5</b>.","hint":"There are 4 bags. Add one treat to each bag till you have 20 in all.",
  "notes":{"do":"She sets Groups to 4, then raises In each group until the picture shows 20 treats. She counts the treats on the screen to check.","ask":"\"How many bags? How do you know when to stop?\"","listen":"4 groups of 5. She stops when there are 20 in all. She says the division sentence: 20 divided by 4 equals 5."}},
 {"type":"sort","kick":"Sort it","title":"Equal shares or not?","text":"Read each card out loud. Is it a <b>fair share</b>?","buckets":["✅ Equal shares","❌ Not equal"],"items":[
   {"text":"River gets 4. Cam gets 4.","b":0,"why":"4 and 4 are the same. Equal shares.","hint":"Are the two numbers the same?"},
   {"text":"River gets 6. Cam gets 2.","b":1,"why":"6 is more than 2. Not equal.","hint":"Are the two numbers the same?"},
   {"text":"Three bags: 5, 5, 5","b":0,"why":"Each bag has 5. Equal shares.","hint":"Does each bag have the same?"},
   {"text":"Three cups: 2, 3, 2","b":1,"why":"One cup has 3. The others have 2. Not equal.","hint":"Does each cup have the same?"},
   {"text":"Four plates: 2, 2, 2, 2","b":0,"why":"Each plate has 2. Equal shares.","hint":"Does each plate have the same?"},
   {"text":"River: 2 scoops. Cam: 3 scoops.","b":1,"why":"2 and 3 are not the same. Not equal.","hint":"Are the two numbers the same?"}],
  "done":"Equal means each one gets the same number!",
  "notes":{"do":"She reads each card out loud, then taps it and the box. Stop on the last card.","say":"\"Look at the scoops. River gets 2 and Cam gets 3. That is not equal, and that is okay! Cam is bigger, so he needs more food. Food goes by size. Treats are extra, so we share treats equally.\"","ask":"\"Why is it okay that the scoops are not equal?\" \"How could you fix the 6 and 2 so it is fair?\"","listen":"Cam is bigger. To fix 6 and 2: 4 and 4 (8 in all). This idea goes on her guide page on Tuesday."}},
 {"type":"tap","kick":"Learn","title":"What if one is left over?","text":"Some days the treats do not come out even. One is <b>left over</b>.","visual":{"kind":"uneven","sets":[3,3,1],"emoji":"🦴"},"items":[
   F("Bristol has <b>7</b> treats. She gives River <b>3</b> and Cam <b>3</b>. How many are <b>left over</b>? ____",7-3-3,"3 and 3 is 6. 7 − 6 = <b>1</b> treat left over.","How many did she give out in all? How many did she start with?","3 + 3 = 6. Count up from 6 to 7."),
   M("Dad has <b>11</b> treats for the 2 dogs. Each dog gets <b>5</b>. Which one is true?",["No treats are left over.","2 treats are left over.","1 treat is left over."],2,"5 and 5 is 10. 11 − 10 = <b>1</b> left over.",["5 and 5 is 10, but Dad has 11.","5 and 5 is 10. How far is it from 10 to 11?"])],
  "notes":{"do":"Deal 7 counters into 2 cups in front of her. One counter is left in your hand. Hold it up.","say":"\"I cannot give this one to River, or it is not fair. I cannot give it to Cam. So it is left over. We can save it for the next day.\"","ask":"\"Why not give the last one to Cam?\" \"What could we do with it?\"","listen":"It would not be equal. Save it, or break it in half. She says the words left over. Do not write a remainder; left over stays in the story for now."}},
 {"type":"tap","kick":"Read and prove","title":"A note from Mom","text":"Read the note. Then find the sentence that <b>proves</b> each answer.","visual":MOM,"items":[
   M("Who gets more food? Which sentence <b>proves</b> it?",["River gets 2 scoops a day in her bowl.","Cam is bigger, so he gets 3 scoops a day.","I left 6 treats on the shelf."],1,"Cam gets <b>3 scoops</b>. That is more than River's 2.",["That tells what River gets. Who gets more?","That is about the treats, not the food."]),
   M("The treats are a fair share. Which sentence <b>proves</b> it?",["Please feed the dogs for me.","I left 6 treats on the shelf.","Each dog gets 3."],2,"<b>Each dog gets 3.</b> The same for each dog is a fair share.",["That tells the job. Which sentence shows the treats are equal?","That tells how many treats in all. Which sentence shows each dog gets the same?"]),
   F("Write the division sentence for the treats.<br><b>6 ÷ 2 = ____</b>",D(6,2),"6 treats shared by 2 dogs is <b>3</b> each. 6 ÷ 2 = 3.","6 in all. 2 dogs share. How many for each dog?","Mom's note says it: Each dog gets …")],
  "notes":{"do":"Echo reading: you read the note aloud first, one sentence at a time, and she reads it back. Then she reads each question and touches the sentence in the note before she taps.","ask":"\"Show me the sentence. Put your finger on it.\" \"Which joining word did Mom use? Which spelling word is in the note?\"","listen":"She points to the exact sentence. so (Cam is bigger, so he gets 3 scoops a day); bowl. 6 ÷ 2 = 3."}},
 {"type":"tap","kick":"Quick check","title":"Show me","items":[
   F("Mom has <b>16</b> treats. She shares them equally with <b>2</b> dogs. How many does each dog get? ____",D(16,2),"16 shared by 2 dogs is <b>8</b> each. 16 ÷ 2 = 8.","Deal 16 into 2 cups, one at a time.","Count by 2s to 16. How many counts?"),
   M("Kate puts <b>12</b> grapes on <b>4</b> plates. Each plate gets the same. Which sentence fits?",["12 ÷ 4 = 3","12 − 4 = 8","12 + 4 = 16"],0,"12 in all, 4 plates share, 3 on each: <b>12 ÷ 4 = 3</b>.",["No grapes are taken away. They are shared.","No grapes are added. They are shared."])],
  "notes":{"do":"On her own, no help. She may use the counters. She reads the stories herself and types.","listen":"8; 12 ÷ 4 = 3."}},
 {"type":"talk","kick":"Wrap-up","title":"Your plan before Monday","text":"Your next lesson is Lesson 32. It is Monday, on Zoom.","prompts":["What does <b>equal</b> mean?","Say this out loud: <b>12 ÷ 3 = 4</b>. What does each number tell?","What is the <b>first</b> thing you will do tonight?"],"starters":["Equal means …","12 is … 3 is … 4 is …","First I will …"],
  "notes":{"do":"Turn the screen away for the first two questions. Then open the course page and show the task list. Put the 24 counters in a zip bag and hand it to her: she needs it next to her on Zoom on Monday. You keep the project folder until Tuesday.","say":"\"Tonight: the After-Class Lesson and the Lesson 30 Practice. Friday: this Practice. Saturday: print and do the Lesson 30 Packet. Sunday: print the Lesson 31 Packet and do page 1, then Reading Foundations: Vowel Team Mix and Read. Read 15 minutes each day. Keep your bag of counters with your book for Monday.\"","listen":"Equal means the same number. 12 in all, 3 share, 4 each. She can name tonight's first task."}},
]

slides=[
 {"type":"hello","title":"Sharing Equally: On Your Own","text":"You shared treats with Jonathan. Now do it on your own! 🦴<br>This week you are making page 1 of <b>River and Cam's Pet Care Guide</b>.","visual":{"kind":"emoji","text":"🦴🥣🐕"}},
 {"type":"learn","kick":"Remember","title":"Share equally","text":"To share <b>equally</b>, each one gets <b>the same</b>.","visual":{"kind":"bigtext","text":"12 ÷ 3 = 4","sub":"12 divided by 3 equals 4"},"steps":[
   {"text":"Deal them out: <b>one for you, one for you</b>."},
   {"text":"When you share equally, you <b>divide</b>."},
   {"text":"<b>12</b> in all. <b>3</b> share them. <b>4</b> for each."},
   {"text":"If one does not fit, it is <b>left over</b>."}],
  "tip":"No cups at home? Draw circles and deal out dots."},
 {"type":"talk","kick":"Say it","title":"Say it out loud","text":"Say these out loud. You can tell your mom or dad!","prompts":["Tell them about your <b>Pet Care Guide</b>. What is page 1 about?","Tell them what <b>equal</b> means.","Say this out loud: <b>10 ÷ 2 = 5</b>. Tell what each number means."],"starters":["My guide is about …","Equal means …","10 is … 2 is … 5 is …"]},
 {"type":"tap","kick":"Word Workshop","title":"Spell it","text":"Say each word. Then type it.","items":[
   SP("tail","River wags her ____ when I come home."),
   SP("play","The dogs ____ with a ball in the yard."),
   SP("grow","Good food helps a pup ____ big.")]},
 {"type":"order","kick":"Sentence Workshop","title":"Build the joined sentence","text":"Tap the parts in order. Find the <b>joining word</b>.","steps":["Cam is bigger,","so","he gets","3 scoops."],"why":"<b>Cam is bigger, so he gets 3 scoops.</b> The word <b>so</b> shows why.","hint":"Start with the part that has a capital letter. The joining word comes right after the comma."},
 {"type":"tap","kick":"Your turn","title":"Share them","text":"Read each story. Share equally.","items":[
   F("Bristol has <b>12</b> treats. She shares them equally with <b>2</b> dogs. How many does each dog get? ____",D(12,2),"12 shared by 2 dogs is <b>6</b> each. 12 ÷ 2 = 6.","Draw 2 circles. Deal 12 dots, one at a time. Count one circle.","Count by 2s to 12. How many counts?",visual=G(1,12,"🦴","12 treats in all")),
   F("Dad has <b>15</b> dog chews. He puts them in <b>3</b> bags. Each bag gets the same. How many in each bag? ____",D(15,3),"15 shared by 3 bags is <b>5</b> in each. 15 ÷ 3 = 5.","Draw 3 circles. Deal 15 dots, one at a time. Count one circle.","Count by 3s to 15. How many counts?"),
   M("Which <b>division sentence</b> fits Dad's bags?",["15 − 3 = 12","15 × 3 = 45","15 ÷ 3 = 5"],2,"15 in all, 3 bags share, 5 in each: <b>15 ÷ 3 = 5</b>.",["No chews are taken away. They are shared.","Dad has only 15 chews in all. He shares them."])]},
 {"type":"build","kick":"Build it","title":"Fill the bowls","text":"Grandpa has <b>24</b> treats. He puts them in <b>4</b> bowls. Each bowl gets <b>the same</b>. Build the bowls.","groups":4,"each":D(24,4),"emoji":"🦴","why":"4 bowls with 6 in each is 24 treats. <b>24 ÷ 4 = 6</b>.","hint":"There are 4 bowls. Add one treat to each bowl till you have 24 in all."},
 {"type":"sort","kick":"Sort it","title":"Equal shares or not?","text":"Read each one out loud. Tap it. Then tap the box.","buckets":["✅ Equal shares","❌ Not equal"],"items":[
   {"text":"Jade gets 5. Mia gets 5.","b":0,"why":"5 and 5 are the same. Equal shares.","hint":"Are the two numbers the same?"},
   {"text":"River gets 1. Cam gets 7.","b":1,"why":"7 is a lot more than 1. Not equal.","hint":"Are the two numbers the same?"},
   {"text":"Three bags: 4, 4, 3","b":1,"why":"One bag has 3. The others have 4. Not equal.","hint":"Does each bag have the same?"},
   {"text":"Two bowls: 9 and 9","b":0,"why":"9 and 9 are the same. Equal shares.","hint":"Are the two numbers the same?"},
   {"text":"Four cups: 3, 3, 3, 3","b":0,"why":"Each cup has 3. Equal shares.","hint":"Does each cup have the same?"},
   {"text":"Two plates: 6 and 8","b":1,"why":"8 is more than 6. Not equal.","hint":"Are the two numbers the same?"}],
  "done":"Equal shares: each one gets the same!"},
 {"type":"tap","kick":"Read and prove","title":"A note from Dad","text":"Read the note. Find the sentence that <b>proves</b> each answer.","visual":DAD,"items":[
   M("How many chew sticks did Dad get in all? Which sentence <b>proves</b> it?",["I got 8 chew sticks at the pet shop.","River gets 4.","Keep the bag up on the shelf."],0,"Dad says: I got <b>8</b> chew sticks.",["That tells what one dog gets. How many in all?","That tells where the bag goes. How many in all?"]),
   M("Each dog gets the same. Which sentence <b>proves</b> it?",["I got 8 chew sticks at the pet shop.","Keep the bag up on the shelf.","That is a fair share."],2,"A <b>fair share</b> means each dog gets the same.",["That tells how many in all. Which sentence says it is equal?","That tells where the bag goes. Which sentence says it is equal?"]),
   F("Write the division sentence for the chew sticks.<br><b>8 ÷ 2 = ____</b>",D(8,2),"8 chew sticks shared by 2 dogs is <b>4</b> each.","8 in all. 2 dogs share. How many for each dog?","Dad's note says it: River gets …")]},
 {"type":"recall","kick":"Remember?","title":"Lessons and numbers","items":[
   M("<i>Kate left her bike in the rain. It got rust on it. Now she puts it away.</i><br>What is the <b>lesson</b>?",["Kate has a bike.","Take care of your things.","rain"],1,"It is a whole sentence for all of us: <b>Take care of your things.</b>",["That is a small part of the story. It does not teach.","That is one word. A lesson is a whole sentence."]),
   F("Round <b>87</b> to the nearest <b>10</b>. ____",90,"87 is between 80 and 90. It is closer to <b>90</b>.","Which two tens is 87 between? Which one is closer?","The two tens are 80 and 90. The middle is 85.")]},
]

def cset(k):
    c=[
     dict(s1=("Bristol has <b>14</b> treats. She shares them equally with <b>2</b> dogs. How many does each dog get? ____",14,2,"dogs"),
          s2=("<b>20 ÷ 5 = ____</b>",20,5),
          st=("Mia puts <b>16</b> beads in <b>4</b> cups. Each cup gets the same.",16,4,0),
          voc=F("When each one gets the same number, the shares are ____. <i>(e _ _ al)</i>",["equal","equal."],"<b>Equal</b> means the same number.","It is the word for <b>the same</b>.","The missing letters are q and u.","Type the word"),
          fair=M("Which one is a <b>fair share</b> of <b>12</b> treats for <b>3</b> dogs?",["5, 4, 3","4, 4, 4","6, 3, 3"],1,"4, 4 and 4: each dog gets the same, and it makes 12.",["That makes 12, but the dogs do not get the same.","That makes 12, but one dog gets more."]),
          prove=M("Each dog got the same. Which sentence <b>proves</b> it?",["I got a bag of 8 bones.","The dogs wagged and wagged.","It was a fair share."],2,"A <b>fair share</b> means each dog got the same.",["That tells how many in all. Which sentence says it was equal?","That tells how the dogs felt. Which sentence says it was equal?"],GPA),
          left=F("Bristol has <b>9</b> treats. She gives River <b>4</b> and Cam <b>4</b>. How many are <b>left over</b>? ____",9-4-4,"4 and 4 is 8. 9 − 8 = <b>1</b> left over.","How many did she give out in all? How many did she start with?","4 + 4 = 8. Count up from 8 to 9."),
          sp=SP("coat","Brush Cam's ____ of fur each week.")),
     dict(s1=("Dad has <b>18</b> dog chews. He shares them equally with <b>2</b> dogs. How many does each dog get? ____",18,2,"dogs"),
          s2=("<b>9 ÷ 3 = ____</b>",9,3),
          st=("Grandma puts <b>15</b> plums in <b>5</b> bags. Each bag gets the same.",15,5,2),
          voc=F("When you share equally, you ____. <i>(d _ v _ de)</i>",["divide","divide."],"To share equally is to <b>divide</b>.","It is the word for the sign ÷.","The missing letters are i and i.","Type the word"),
          fair=M("Which one is a <b>fair share</b> of <b>10</b> treats for <b>2</b> dogs?",["5 and 5","6 and 4","7 and 3"],0,"5 and 5: each dog gets the same, and it makes 10.",["That makes 10, but one dog gets more.","That makes 10, but one dog gets a lot more."]),
          prove=M("How many parts does each girl get? Which sentence <b>proves</b> it?",["I cut the melon in 8 parts.","You and Jade each get 4 parts.","Eat at the table, please."],1,"<b>Each</b> girl gets 4 parts. 8 ÷ 2 = 4.",["That tells how many parts in all. How many for each girl?","That tells where to eat. How many for each girl?"],MEL),
          left=F("Mom has <b>15</b> eggs. She puts <b>7</b> on one plate and <b>7</b> on the next plate. How many eggs are <b>left over</b>? ____",15-7-7,"7 and 7 is 14. 15 − 14 = <b>1</b> left over.","How many eggs are on the plates in all? How many did she start with?","7 + 7 = 14. Count up from 14 to 15."),
          sp=SP("bowl","Fill the water ____ for the dogs.")),
     dict(s1=("Grandpa has <b>20</b> bones. He shares them equally with <b>2</b> dogs. How many does each dog get? ____",20,2,"dogs"),
          s2=("<b>12 ÷ 6 = ____</b>",12,6),
          st=("Dad puts <b>18</b> nails in <b>6</b> cups. Each cup gets the same.",18,6,1),
          voc=F("To give some to each one is to ____. <i>(sh _ re)</i>",["share","share."],"To <b>share</b> is to give some to each one.","Bristol does it with the treats.","The missing letter is a.","Type the word"),
          fair=M("Which one is a <b>fair share</b> of <b>9</b> treats for <b>3</b> dogs?",["4, 3, 2","5, 2, 2","3, 3, 3"],2,"3, 3 and 3: each dog gets the same, and it makes 9.",["That makes 9, but the dogs do not get the same.","That makes 9, but one dog gets more."]),
          prove=M("Why did Dad share the balls equally? Which sentence <b>proves</b> it?",["Now they will not fight.","I got 10 balls for the dogs.","Do not let them chew the balls up."],0,"Dad says it: <b>Now they will not fight.</b> A fair share keeps the peace.",["That tells how many balls in all. Why did he share them equally?","That is a rule for the balls. Why did he share them equally?"],BALL),
          left=F("Jade has <b>17</b> grapes. She gives Mia <b>8</b> and Kate <b>8</b>. How many grapes are <b>left over</b>? ____",17-8-8,"8 and 8 is 16. 17 − 16 = <b>1</b> left over.","How many did she give out in all? How many did she start with?","8 + 8 = 16. Count up from 16 to 17."),
          sp=SP("chain","The tag hangs on a thin ____.")),
    ][k]
    q1,t1,b1,_=c["s1"]; q2,t2,b2=c["s2"]; st,t3,b3,pos=c["st"]
    right=f"{t3} ÷ {b3} = {D(t3,b3)}"; wrong=[f"{t3} − {b3} = {t3-b3}",f"{t3} × {b3} = {t3*b3}"]
    ch=wrong[:]; ch.insert(pos,right)
    return [
     F(q1,D(t1,b1),f"{t1} shared by {b1} dogs is <b>{D(t1,b1)}</b> each. {t1} ÷ {b1} = {D(t1,b1)}.","Draw 2 circles. Deal the dots one at a time. Count one circle.",f"Count by {b1}s to {t1}. How many counts?"),
     F(q2,D(t2,b2),f"{t2} shared by {b2} is <b>{D(t2,b2)}</b> each.",f"{t2} in all. {b2} share them. How many for each?",f"Count by {b2}s to {t2}. How many counts?"),
     M(st+" Which <b>division sentence</b> fits?",ch,pos,f"{t3} in all, {b3} share, {D(t3,b3)} in each: <b>{right}</b>.",["Nothing is taken away. They are shared.","That makes a much bigger number. They are shared, so divide."]),
     c["voc"],c["fair"],c["prove"],c["left"],c["sp"]]
slides.append({"type":"check","title":"Show What You Know","sets":[cset(0),cset(1),cset(2)]})

FISH=P("<b>A note from Grandma</b><br>Bristol,<br>I made 12 dog treats. I put them in 2 bags. Each bag has 6. One bag is for River. One bag is for Cam.<br>Love, Grandma")
practice={"intro":"Three tries on each one. Only your first try counts. Share equally: each one gets the same.","questions":[
 F("Bristol has <b>21</b> dog photos. She puts them on <b>3</b> pages. Each page gets the same. How many photos on each page? ____",D(21,3),"21 shared by 3 pages is <b>7</b> on each. 21 ÷ 3 = 7.","Draw 3 boxes. Deal 21 dots, one at a time.","Count by 3s to 21. How many counts?"),
 F("Mom puts <b>24</b> eggs in <b>3</b> bowls. Each bowl gets the same. How many eggs in each bowl? ____",D(24,3),"24 shared by 3 bowls is <b>8</b> in each. 24 ÷ 3 = 8.","Draw 3 circles. Deal 24 dots, one at a time.","Count by 3s to 24. How many counts?"),
 M("Jade puts <b>10</b> shells in <b>5</b> cups. Each cup gets the same. Which <b>division sentence</b> fits?",["10 + 5 = 15","10 ÷ 5 = 2","10 − 5 = 5"],1,"10 in all, 5 cups share, 2 in each: <b>10 ÷ 5 = 2</b>.",["No shells are added. They are shared.","No shells are taken away. They are shared."]),
 F("<b>14 ÷ 7 = ____</b>",D(14,7),"14 shared by 7 is <b>2</b> each.","14 in all. 7 share them. How many for each?","Draw 7 circles. Deal 14 dots."),
 F("<b>24 ÷ 6 = ____</b>",D(24,6),"24 shared by 6 is <b>4</b> each.","24 in all. 6 share them. How many for each?","Count by 6s to 24: 6, 12, …"),
 M("Which one is a <b>fair share</b> of <b>8</b> treats for <b>2</b> dogs?",["5 and 3","6 and 2","4 and 4"],2,"4 and 4: each dog gets the same, and it makes 8.",["That makes 8, but one dog gets more.","That makes 8, but one dog gets a lot more."]),
 F("In <b>12 ÷ 3 = 4</b>, which number tells how many <b>in all</b>? ____",12,"<b>12</b> is how many in all. It comes first.","Which number did we start with?","It is the big number at the start."),
 M("How many treats are in each bag? Which sentence <b>proves</b> it?",["I made 12 dog treats.","I put them in 2 bags.","Each bag has 6."],2,"Grandma says it: <b>Each bag has 6.</b> 12 ÷ 2 = 6.",["That tells how many in all. How many in each bag?","That tells how many bags. How many in each bag?"],FISH),
 F("Mia has <b>13</b> treats. She gives River <b>6</b> and Cam <b>6</b>. How many are <b>left over</b>? ____",13-6-6,"6 and 6 is 12. 13 − 12 = <b>1</b> left over.","How many did she give out in all? How many did she start with?","6 + 6 = 12. Count up from 12 to 13."),
 SP("tail","Cam chased his ____ in the yard."),
 SP("play","River likes to ____ tug with a rope."),
 JN("River wants to go out, ____ it is too wet.","but","She wants to go. She cannot. <b>But</b> shows the change."),
]}

packet={"title":"Sharing Equally","pages":[[
  {"title":"Part 1: Share the treats","directions":"Draw the treats in the bowls. Give each bowl <b>the same</b>. Then finish the division sentence.","items":[
    {"type":"draw","text":"1. Draw 2 bowls. Share <b>8</b> treats.","height":1.1},
    {"type":"fill","text":"8 ÷ 2 = ______","lines":0},
    {"type":"draw","text":"2. Draw 3 bowls. Share <b>12</b> treats.","height":1.1},
    {"type":"fill","text":"12 ÷ 3 = ______","lines":0}]},
  {"title":"Part 2: Fair share or not?","directions":"Does each one get the same? Circle one.","items":[
    {"type":"choice","text":"3. River gets 5. Cam gets 5.","options":["fair","not fair"]},
    {"type":"choice","text":"4. Three bags: 4, 4, 3","options":["fair","not fair"]},
    {"type":"choice","text":"5. Four plates: 2, 2, 2, 2","options":["fair","not fair"]}]}],
 [{"title":"Part 3: Story problems","directions":"You can draw circles and dots to help.","items":[
    {"type":"fill","text":"6. Mom has 15 treats. She puts them in 3 bags. Each bag gets the same. How many in each bag? ______","lines":0},
    {"type":"fill","text":"7. Write the division sentence for the bags: ______ ÷ ______ = ______","lines":0},
    {"type":"fill","text":"8. Bristol has 9 treats. River gets 4. Cam gets 4. How many are left over? ______","lines":0}]},
  {"title":"Part 4: Spell it","directions":"Write a word from the word bank. Two words are left over.","items":[
    {"type":"bank","words":["bowl","coat","tail","play","chain","grow"]},
    {"type":"fill","text":"9. River wags her ____________.","lines":0},
    {"type":"fill","text":"10. I put the dog food in a ____________.","lines":0},
    {"type":"fill","text":"11. The dogs ____________ in the yard.","lines":0},
    {"type":"fill","text":"12. Cam has a thick ____________ of fur.","lines":0}]},
  {"title":"Part 5: Join it","directions":"Write <b>and</b>, <b>but</b> or <b>so</b>.","items":[
    {"type":"fill","text":"13. Cam is bigger, ______ he eats more food.","lines":0},
    {"type":"fill","text":"14. I called River, ______ she did not come.","lines":0}]}]]}

teacher={"objective":"Bristol meets her four-week project, River and Cam's Pet Care Guide, and learns the math for page 1: sharing equally. She deals a set of objects into equal shares, says how many each one gets, uses the words share, equal, each, divide and left over, and reads and writes a division sentence (12 ÷ 3 = 4: 12 in all, 3 share, 4 for each). She tells equal shares from shares that are not equal. Facts stay within 10 × 10; a left-over treat stays in the story (no remainder is written). The Word and Sentence Workshop reviews ai, ay, oa and ow in six pet words and joins two ideas with and, but or so. Project week 1, Day 1 (Learn it). In person: she taps and types her own answers.",
 "materials":["The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers","24 counters (the treats) and 4 small paper cups or bowls","A new pocket folder with a label: River and Cam's Pet Care Guide. She writes her name on it today. You keep it until Tuesday (Lesson 33), when page 1 goes in; after that it comes to every in-person lesson.","Whiteboard and marker, plus paper and pencil; her book","Nothing to print for today. Her packets are printed at home from her task list: the Lesson 30 Packet (Saturday) and the Lesson 31 Packet (page 1 on Sunday, page 2 on Monday's task list).","To send home for Lesson 32 (Monday, on Zoom): a zip bag with the 24 counters. She also needs 2 sheets of paper and a pencil at home; she can get those herself."],
 "plan":[
  {"time":"0:00–0:05","block":"Hello + the project","do":"Class slides 1–2. Tell her about River and Cam's Pet Care Guide: four pages, one each Tuesday, then a cover and a presentation. She writes her name on the folder. Read the guide facts: 2 scoops, 3 scoops, 24 treats in a bag."},
  {"time":"0:05–0:10","block":"Book Talk","do":"Class slide 3. What happened; she reads one sentence; did someone share or help, and was it fair?"},
  {"time":"0:10–0:17","block":"Word and Sentence Workshop","do":"Class slides 4–6. The six pet words (tail, chain, play, coat, grow, bowl); she types three; then and, but or so with three sentences about the dogs and one of her own."},
  {"time":"0:17–0:20","block":"Recall","do":"Class slide 7. Check Tuesday's After-Class score (Lesson 30) first. Two equal-groups stories about scoops."},
  {"time":"0:20–0:24","block":"Share equally","do":"Class slide 8. Share, equal, fair share, each. Deal 6 counters into 2 cups: one for River, one for Cam."},
  {"time":"0:24–0:30","block":"Hands on: share the treats","do":"Class slide 9. She deals 8 into 2 cups, 12 into 3 and 20 into 4, and checks that each cup has the same."},
  {"time":"0:30–0:34","block":"The division sentence","do":"Class slide 10. 12 ÷ 3 = 4: in all, how many share, how many each. She reads the three sentences from the hands-on work."},
  {"time":"0:34–0:40","block":"Share and write it","do":"Class slide 11. Two stories and one Which division sentence fits. She uses the counters, then types."},
  {"time":"0:40–0:43","block":"Build it","do":"Class slide 12. 20 treats in 4 bags on the screen. She says the division sentence."},
  {"time":"0:43–0:46","block":"Equal shares or not?","do":"Class slide 13. Six cards. Stop on the scoops: not equal, and that is okay, because Cam is bigger."},
  {"time":"0:46–0:49","block":"Left over","do":"Class slide 14. 7 treats for 2 dogs: one is left over. Keep it in the story."},
  {"time":"0:49–0:54","block":"Read and prove: a note from Mom","do":"Class slide 15. Echo reading: you read the note aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time":"0:54–0:57","block":"Quick check","do":"Class slide 16. On her own."},
  {"time":"0:57–1:00","block":"Wrap-up","do":"Class slide 17. Show the task list: Thursday night, Friday, Saturday and Sunday. Hand her the bag of 24 counters. Lesson 32 is Monday, on Zoom."}],
 "watch":["Dealing two or three at a time and losing track. Say: \"One for you, one for you.\" Slow down to one at a time.","Counting only one cup. Have her check that each cup has the same before she answers.","Writing the small number first (3 ÷ 12). Ask: \"How many did we start with? That number goes first.\"","Picking subtraction because the treats go away (10 − 2). Ask: \"Did she take 2 away, or did 2 dogs share them?\"","Giving the left-over treat to one dog to use it up. Ask: \"Is it still fair?\"","Thinking the scoops must be equal too. Food goes by size (Cam is bigger); treats are shared equally.","Spelling: bol or bole, cote, tale, chane, gro. bowl is the tricky one: ow comes before the l.","Leaving out the comma before and, but or so, or picking a joining word that does not make sense. Have her read the joined sentence out loud."],
 "packet_key":[{"item":"1","answer":"2 bowls with 4 treats in each; 8 ÷ 2 = 4"},{"item":"2","answer":"3 bowls with 4 treats in each; 12 ÷ 3 = 4"},{"item":"3","answer":"fair"},{"item":"4","answer":"not fair"},{"item":"5","answer":"fair"},{"item":"6","answer":"5"},{"item":"7","answer":"15 ÷ 3 = 5"},{"item":"8","answer":"1"},{"item":"9","answer":"tail"},{"item":"10","answer":"bowl"},{"item":"11","answer":"play"},{"item":"12","answer":"coat (chain and grow are left over)"},{"item":"13","answer":"so"},{"item":"14","answer":"but"}],
 "notes":"Today she hears about the project for the first time: River and Cam's Pet Care Guide, four pages made on four Tuesdays, then a cover and a presentation to you. Guide facts used in every lesson: River is a girl and eats 2 scoops a day; Cam is a boy, is bigger and eats 3 scoops a day; treats come in bags of 24. Thursday night and the weekend carry the big homework of the week (the Lesson 30 Practice and Packet are on this list). Tonight: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and the Lesson 30 Practice. Friday is this Practice. Saturday is the Lesson 30 Packet. Sunday has page 1 of this packet and Reading Foundations: Vowel Team Mix and Read; packet page 2 is on Monday's task list (Lesson 32). The family prints the packets at home. Lesson 32 (Monday, on Zoom) is the other kind of division: making equal groups and counting the groups (how many bags, how many days). Send the bag of 24 counters home today; on Monday she gets her own paper and pencil. Division is new for her, so today is hands-on first and the ÷ sign second. A left-over treat stays in the story; do not write a remainder yet. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. The texts she reads on her own are short, with words she can sound out. This week's six spelling words (bowl, coat, tail, play, chain, grow) are checked inside Lesson 33 on Tuesday; nobody at home needs to read a spelling test. If she scores under 85, start Lesson 32 with 5 minutes of dealing counters on camera (10 into 2 groups, 12 into 3), she says each division sentence, then she retakes Show What You Know (new set) before the Lesson 32 After-Class Lesson. Promotion skill this lesson moves: Division facts."}

RF="https://readingfoundations.kingcretot.com/KCE_RF_U6L6_TeamMix.html"
L={"student":"bristol","n":N,"title":"Sharing Equally: Fair Shares","goal":"I can share things equally and write a division sentence.",
 "card":{"desc":"Bristol starts her four-week project, <b>River and Cam's Pet Care Guide</b>. This week's page is Feeding and Treats, so she learns to <b>share equally</b>: deal treats into fair shares, say how many <b>each</b> one gets, and write a <b>division sentence</b> (12 ÷ 3 = 4). She also meets <b>left over</b> in a story. The Word and Sentence Workshop reviews ai, ay, oa and ow in six pet words and joins two ideas with and, but or so."},
 "win":"Fair shares for River and Cam! You can divide! 🦴",
 "slides":slides,"practice":practice,"packet":packet,"teacher":teacher,
 "tasks":["Thursday night: do the <a href=\"lesson-31.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
  "Thursday night: do the <a href=\"practice-30.html\">Lesson 30 Practice</a>.",
  "Friday: do the <a href=\"practice-31.html\">Lesson 31 Practice</a>. Try to get 85 or more.",
  "Saturday: print and do the <a href=\"packet-30.html\">Lesson 30 Packet</a>, pages 1 and 2.",
  "Sunday: print the <a href=\"packet-31.html\">Lesson 31 Packet</a>. Do <b>page 1</b>. Save page 2. <span data-ela></span>Then do the reading lesson <a href=\""+RF+"\" target=\"_blank\"><b>Reading Foundations: Vowel Team Mix &amp; Read</b></a>. Read words with the vowel teams you know. Aim for 90. If it is locked, type 1111.",
  "Friday, Saturday and Sunday: read your book for <b>15 minutes</b> each day. Look for someone who shares.",
  "Lesson 32 is <b>Monday, on Zoom</b>. Keep your bag of counters, paper, a pencil and your book next to you."],
 "also":[{"label":"Reading Foundations: Vowel Team Mix & Read","url":RF,"how":"Reading practice for this week. Do it on Sunday (it is on your task list). Read words with the vowel teams you know: ai, ay, oa and ow are in this week's spelling words. Aim for 90 or more. If it is locked, type 1111.","ela":True}],
 "teach":{"slides":teach},"ra_noq":True}
if __name__=="__main__": save(L)
