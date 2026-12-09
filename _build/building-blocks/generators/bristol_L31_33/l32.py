from h import *
N=32
SAY="Say it"
BAG=P("<b>🦴 Good Dog Treats</b><br>This bag has 24 treats. Give your dog 2 treats a day. Do not give more. Too many treats can make a dog sick. Close the bag so the treats stay fresh.")
GMA=P("<b>📱 From Grandma</b><br>I made 20 dog treats today. I put 5 in each bag. That made 4 bags. Two bags are for River and Cam. Two bags are for the dogs next door.")
DADN=P("<b>A note from Dad</b><br>Bristol,<br>I put 12 treats in small bags. Each bag has 3 treats. That made 4 bags. Take one bag on each walk.")
MOMT=P("<b>📱 From Mom</b><br>I got a box of 16 dog chews. Give the dogs 2 chews a day. The box will last 8 days. Then I will get more.")
LANE=P("<b>A note from Mrs. Lane</b><br>Bristol,<br>Thank you for feeding my dog Jake! I left 15 treats for him. He gets 5 a day. They will last 3 days.")
JADE=P("<b>A card from Jade</b><br>Bristol,<br>I have 18 beads. I put 6 on each string. Now I have 3 strings. One is for you!")

teach=[
 {"type":"hello","title":"Equal Groups: How Many Bags?","text":"On Thursday you <b>shared</b> treats. 🦴<br>Today you <b>make equal groups</b>. You find <b>how many groups</b>.","visual":{"kind":"emoji","text":"🦴👜📅"},
  "notes":{"do":"Share your screen. Check that she has, next to her: the bag of 24 counters you sent home on Thursday, 2 sheets of paper, a pencil and her book. She gets the paper and pencil herself. If the counters are lost, she tears one sheet of paper into 24 small bits; that takes two minutes and works just as well. Have your own 24 counters and a whiteboard to hold up to the camera.","say":"\"On Thursday you shared treats in cups: you knew how many cups, and you found how many in each. Today you go the other way. You know how many go in each bag, and you find how many bags.\"","ask":"\"Say this for me: 12 ÷ 3 = 4. What does equal mean?\"","listen":"12 divided by 3 equals 4. Equal means the same number."}},
 {"type":"talk","kick":"Book Talk","title":"Groups in my book","text":"Think about your chapter book.","prompts":["What happened in your book since Thursday?","Hold up your page. Read one sentence out loud.","Is there a <b>group</b> or a <b>team</b> in your book? How many are in it?"],"starters":["Since Thursday, …","My sentence is …","The group has …"],
  "notes":{"do":"About 6 minutes. She holds the page up to the camera and reads one sentence. In December she was reading The Critter Club: Liz Learns a Lesson by Callie Barkley; ask what she is reading now.","ask":"\"What happened?\" \"Who is in a group or a team in your book? If they split up in pairs, how many pairs?\"","listen":"A complete sentence about her own book. Any real group is fine (friends, a club, a class, a family). The pairs question is just for fun; take any sensible answer."}},
 {"type":"tap","kick":"Word Workshop","title":"Spell it out loud","text":"Spell each word out loud. Jonathan writes what you say.","items":[
   SP("tail","Cam wags his ____ at the door.",ph="Word"),
   SP("play","River and Cam ____ tug in the yard.",ph="Word"),
   SP("grow","A pup will ____ into a big dog.",ph="Word")],
  "notes":{"do":"She spells each word out loud, letter by letter; you type exactly what she says. Then hold up your whiteboard with coat, chain and bowl: she reads each one, looks away, and spells it out loud.","ask":"\"Which team is in that word? Is it in the middle or at the end?\" \"What is tricky about bowl?\"","listen":"t-a-i-l, p-l-a-y, g-r-o-w, then c-o-a-t, c-h-a-i-n, b-o-w-l. In bowl the ow comes before the l. Note any word she misses; it comes back in the spelling check on Tuesday."}},
 {"type":"tap","kick":"Sentence Workshop","title":"and, but or so?","text":"Read both parts out loud. Say the <b>joining word</b> that fits.","items":[
   M("Which word shows <b>why</b>?<br>It was time to eat, ____ I filled the bowls.",["and","but","so"],2,"It was time to eat. That is why I filled the bowls. <b>So</b> shows why.",["And can work, but one word shows why. Which one?","But shows a change. Filling the bowls at dinner time is no surprise."]),
   M("I threw the ball, ____ River did not chase it.",["and","but","so"],1,"I thought she would chase it. She did not. <b>But</b> shows the change.",["One word shows the surprise better. Did she do what I wanted?","So tells what happened because of it. She did not stay put because I threw the ball."]),
   M("Cam sat down, ____ River sat next to him.",["and","but","so"],0,"The second part just adds more. Use <b>and</b>.",["But shows a change. There is no change here.","So tells why. River did not sit because Cam sat."])],
  "notes":{"do":"Read each one aloud with a clap for the blank; she reads it back with her word in it. You tap her pick. Then she says one joined sentence of her own about feeding the dogs.","ask":"\"Where does the comma go?\" \"Why not but?\"","listen":"so, but, and. The comma goes before the joining word. Her own sentence has two whole parts, for example: \"River eats fast, but Cam eats slow.\""}},
 {"type":"recall","kick":"Remember?","title":"Share equally","items":[
   F("Mom shares <b>18</b> treats equally with <b>2</b> dogs. How many does each dog get? ____",D(18,2),"18 shared by 2 dogs is <b>9</b> each. 18 ÷ 2 = 9.","Deal 18 into 2 piles, one at a time.","Count by 2s to 18. How many counts?",SAY),
   M("In <b>10 ÷ 2 = 5</b>, what does the <b>2</b> tell?",["how many in all","how many share them","how many each one gets"],1,"10 in all. <b>2 share them.</b> Each one gets 5.",["The number in all comes first. That is the 10.","That is the 5, at the end."])],
  "notes":{"do":"Check her Lesson 31 After-Class score and weekend work first. She says each answer; you tap or type it. She may deal her counters into 2 piles for the first one.","listen":"9; how many share them. If Thursday's score is under 85, deal 10 into 2 piles and 12 into 3 piles on camera first, and she says each division sentence."}},
 {"type":"learn","kick":"Learn","title":"Make equal groups","text":"Here is a new way to divide. You know how many go in <b>each</b> group. You find <b>how many groups</b>.","visual":G(4,3,"🦴","12 treats, 3 in each bag: 4 bags"),"steps":[
   {"text":"Bristol has <b>12</b> treats. She puts <b>3</b> in each bag."},
   {"text":"Make a group of 3. Then one more. Keep going till the treats are gone."},
   {"text":"Count the <b>groups</b>: 4 bags."},
   {"text":"We write it the same way: <b>12 ÷ 3 = 4</b>."}],
  "tip":"You can count by 3s: 3, 6, 9, 12. That is <b>4</b> counts, so 4 groups.",
  "notes":{"do":"Reveal one step at a time. Hold your own counters up to the camera and make the groups of 3 as you go.","say":"\"On Thursday the 3 was how many cups. Today the 3 is how many in each bag. It is the same division sentence, 12 divided by 3, but the question is not the same.\"","ask":"\"What did we know at the start? What did we have to find?\"","listen":"We knew 12 treats and 3 in each bag. We had to find how many bags: 4."}},
 {"type":"talk","kick":"Hands on","title":"Make the bags","text":"Get your counters. The counters are treats!","prompts":["Count out <b>12</b>. Make groups of <b>3</b>. How many groups?","Count out <b>20</b>. Make groups of <b>5</b>. How many groups?","Use all <b>24</b>. Make groups of <b>4</b>. How many groups?","Now make groups of <b>6</b> with all 24. How many groups?"],"starters":["I made … groups of …","… divided by … equals …","I know because …"],
  "notes":{"do":"About 6 minutes. She makes the groups on her table and tips the camera down or holds the paper up so you can see. After each one she says the division sentence out loud and you write it on your whiteboard: 12 ÷ 3 = 4, 20 ÷ 5 = 4, 24 ÷ 4 = 6, 24 ÷ 6 = 4.","ask":"\"How many in each group? How many groups?\" \"Look at the last two. What do you see?\"","listen":"4 groups; 4 groups; 6 groups; 4 groups. She may see that 24 makes 6 groups of 4 and 4 groups of 6; just say \"Good eye. You will use that next week.\" Do not teach fact families today."}},
 {"type":"tap","kick":"We do","title":"How many days?","text":"The dog food has to last. Count the days with Jonathan.","items":[
   F("River eats <b>2</b> scoops a day. Mom puts <b>14</b> scoops in a tub for River. How many <b>days</b> will it last? ____",D(14,2),"Count by 2s to 14: that is 7 counts. <b>14 ÷ 2 = 7</b> days. That is one week!","Each day is one group of 2 scoops. How many groups of 2 are in 14?","Count by 2s: 2, 4, 6, … Stop at 14.",SAY,NL(2,7)),
   F("Cam eats <b>3</b> scoops a day. Dad puts <b>15</b> scoops in a tub for Cam. How many <b>days</b> will it last? ____",D(15,3),"Count by 3s to 15: that is 5 counts. <b>15 ÷ 3 = 5</b> days.","Each day is one group of 3 scoops. How many groups of 3 are in 15?","Count by 3s: 3, 6, 9, … Stop at 15.",SAY,NL(3,5)),
   M("Which <b>division sentence</b> fits Cam's tub?",["15 − 3 = 12","3 ÷ 15 = 5","15 ÷ 3 = 5"],2,"15 scoops in all, 3 in each day, 5 days: <b>15 ÷ 3 = 5</b>.",["That is the food left after one day. How many days in all?","Start with how many in all: 15 comes first."])],
  "notes":{"do":"You read each story aloud; she reads it back. She counts the jumps on the number line out loud and holds up a finger for each jump, then says the answer; you type it.","say":"\"Each jump is one day of food. When we land on 14, the food is gone. Count the jumps.\"","ask":"\"What is one group in this story? What are we counting?\"","listen":"One group is one day of scoops; we count the days. 7 days; 5 days; 15 ÷ 3 = 5. Point out that 7 days is a week."}},
 {"type":"learn","kick":"Learn","title":"Two questions, one sign","text":"The sign <b>÷</b> can answer two questions.","visual":{"kind":"bigtext","text":"12 ÷ 3 = 4"},"steps":[
   {"text":"🥣 <b>Share:</b> 12 treats, 3 dogs share them. How many for <b>each</b> dog? 4."},
   {"text":"👜 <b>Make groups:</b> 12 treats, 3 in each bag. How many <b>bags</b>? 4."},
   {"text":"Ask: do I know how many <b>groups</b>, or how many in <b>each</b>?"},
   {"text":"Then find the one you do not know."}],
  "tip":"Days, bags, boxes and plates can all be <b>groups</b>.",
  "notes":{"do":"Reveal one step at a time. She reads each step back to you. Show both with your own counters: 12 dealt into 3 piles, then 12 made into piles of 3.","say":"\"Both times we write 12 divided by 3 equals 4. But the 4 means two things: 4 treats for each dog, or 4 bags.\"","ask":"\"In the bag story, what does the 4 count?\"","listen":"The 4 counts bags (groups). In the sharing story it counts treats for each dog."}},
 {"type":"sort","kick":"Sort it","title":"What do you find?","text":"Read each short story out loud. Say which box it goes in. Jonathan moves it.","buckets":["🥣 How many in each?","👜 How many groups?"],"items":[
   {"text":"10 treats. 2 dogs share them.","b":0,"why":"You know the 2 dogs. You find how many each dog gets.","hint":"Do you know how many groups, or how many in each?"},
   {"text":"10 treats. 2 treats go in each bag.","b":1,"why":"You know 2 in each bag. You find how many bags.","hint":"Do you know how many groups, or how many in each?"},
   {"text":"16 balls. 4 balls go in each box.","b":1,"why":"You know 4 in each box. You find how many boxes.","hint":"Do you know how many boxes?"},
   {"text":"16 balls. 4 friends share them.","b":0,"why":"You know the 4 friends. You find how many each one gets.","hint":"Do you know how many friends?"},
   {"text":"21 scoops. Cam eats 3 scoops a day.","b":1,"why":"You know 3 in each day. You find how many days.","hint":"Each day is a group. Do you know how many days?"},
   {"text":"12 bones. 3 dogs share them.","b":0,"why":"You know the 3 dogs. You find how many each dog gets.","hint":"Do you know how many dogs?"}],
  "done":"Share: find how many in each. Make groups: find how many groups!",
  "notes":{"do":"She reads each card out loud and names the box; you move it. Do not solve them yet.","ask":"After the sort: \"Pick one card and solve it with your counters. Say the division sentence.\"","listen":"In each: the three share cards. Groups: the bags, the boxes and Cam's days. For her pick: 10 ÷ 2 = 5, 16 ÷ 4 = 4, 21 ÷ 3 = 7 or 12 ÷ 3 = 4."}},
 {"type":"tap","kick":"Try it","title":"Bags and days","text":"Read each story out loud. Say your answer.","items":[
   F("A bag has <b>24</b> treats. Bristol puts <b>4</b> treats in each small bag. How many <b>small bags</b> can she fill? ____",D(24,4),"24 treats, 4 in each: <b>6</b> small bags. 24 ÷ 4 = 6.","Make groups of 4 with all 24 counters. Count the groups.","Count by 4s: 4, 8, 12, … Stop at 24.",SAY),
   F("Mom has <b>35</b> scoops of dog food. The dogs eat <b>5</b> scoops a day in all. How many <b>days</b> will the food last? ____",D(35,5),"Count by 5s to 35: that is 7 counts. <b>35 ÷ 5 = 7</b> days.","Each day is one group of 5 scoops. How many 5s are in 35?","Count by 5s: 5, 10, 15, … Stop at 35.",SAY),
   M("River has <b>16</b> treats. She gets <b>2</b> a day. <b>16 ÷ 2 = 8</b>. What does the <b>8</b> tell?",["8 treats a day","8 dogs","8 days"],2,"2 treats is one day. There are 8 groups of 2, so <b>8 days</b>.",["She gets 2 a day, not 8. What are the groups in this story?","There is one dog in this story. What are the groups?"])],
  "notes":{"do":"She reads each story out loud. For the first one she uses her counters; for the second she counts by 5s on her fingers. She says each answer; you type or tap.","ask":"\"Why do the dogs eat 5 scoops a day in all?\"","listen":"6 small bags; 7 days; 8 days. 5 scoops in all because River eats 2 and Cam eats 3 (2 + 3 = 5). If she says 8 treats a day, ask what one group is."}},
 {"type":"tap","kick":"Left over","title":"One does not fit","text":"Some days there are a few <b>left over</b>.","visual":{"kind":"uneven","sets":[3,3,3,3,1],"emoji":"🦴"},"items":[
   F("Bristol has <b>13</b> treats. She puts <b>3</b> in each bag. She fills <b>4</b> bags. How many treats are <b>left over</b>? ____",13-4*3,"4 bags of 3 is 12. 13 − 12 = <b>1</b> left over.","How many treats are in the 4 bags? How many did she start with?","Count by 3s four times. Then count up to 13.",SAY),
   M("Mom has <b>22</b> scoops. The dogs eat <b>5</b> scoops a day in all. After <b>4</b> days, how many scoops are <b>left over</b>?",["0 scoops","5 scoops","2 scoops"],2,"4 days of 5 scoops is 20. 22 − 20 = <b>2</b> left over. That is not a full day of food.",["4 days of 5 is 20, but Mom had 22.","5 would be one more full day. 20 and 5 is 25. Mom had only 22."])],
  "notes":{"do":"She makes 4 groups of 3 with 13 counters and holds up the one left. You tap or type what she says.","say":"\"One treat does not fit in a full bag. It is left over. We keep it for the next day.\"","ask":"\"Why can't the 2 scoops be one more day of food?\"","listen":"1 left over; 2 scoops left over. The dogs need 5 scoops for a full day, and 2 is not 5. Left over stays in the story; do not write it as a number sentence with a remainder."}},
 {"type":"tap","kick":"Read and prove","title":"The back of the treat bag","text":"Read the bag. Then say the sentence that <b>proves</b> each answer.","visual":BAG,"items":[
   M("How many treats can a dog have in one day? Which sentence <b>proves</b> it?",["This bag has 24 treats.","Give your dog 2 treats a day.","Close the bag so the treats stay fresh."],1,"The bag says: Give your dog <b>2 treats a day</b>.",["That tells how many are in the bag. How many in one day?","That tells how to keep them fresh. How many in one day?"]),
   M("Why should you not give more? Which sentence <b>proves</b> it?",["Too many treats can make a dog sick.","Do not give more.","This bag has 24 treats."],0,"The bag tells why: too many treats can make a dog <b>sick</b>.",["That is the rule. Which sentence tells why?","That tells how many are in the bag. Which sentence tells why?"]),
   F("River has <b>12</b> treats. She gets <b>2</b> treats a day. How many <b>days</b> will they last? ____",D(12,2),"Count by 2s to 12: that is 6 counts. <b>12 ÷ 2 = 6</b> days.","Each day is one group of 2 treats. How many 2s are in 12?","Count by 2s: 2, 4, 6, … Stop at 12.",SAY)],
  "notes":{"do":"Echo reading: you read the bag aloud first, one sentence at a time, and she reads it back. For each question she reads the proving sentence out loud; you tap it. This text gives the treat rule for her guide page: 2 treats a day for each dog.","ask":"\"Read me the sentence that proves it.\" \"What rule from this bag should go in your guide?\"","listen":"She reads the exact sentence. The rule: give a dog 2 treats a day, no more. 6 days. Tell her she will use this rule on her guide page on Tuesday."}},
 {"type":"talk","kick":"Your world","title":"My own division story","text":"Use your counters, paper and a pencil.","prompts":["Make up a <b>real</b> story about River or Cam. Use treats, scoops, walks or toys.","Show it with your counters.","Write the <b>division sentence</b> on your paper. Hold it up.","Tell the story. Say what each number means."],"starters":["River has …","I put … in each …","… divided by … equals …"],
  "notes":{"do":"About 4 minutes. She picks the numbers (remind her to use 24 or less so her counters work), shows the groups, writes the division sentence on paper and holds it up to the camera. If her numbers leave some left over, good: she says how many are left over.","ask":"\"Is your story a share story or a make-groups story?\" \"What does your last number count?\"","listen":"A real-life story with a total, equal groups and a division sentence that matches her counters. She can say what each number means. She brings the paper to Lesson 33 on Tuesday."}},
 {"type":"tap","kick":"Quick check","title":"Show me","items":[
   F("Kate has <b>18</b> beads. She puts <b>6</b> beads on each string. How many <b>strings</b>? ____",D(18,6),"18 beads, 6 on each: <b>3</b> strings. 18 ÷ 6 = 3.","Make groups of 6 with 18 counters. Count the groups.","Count by 6s: 6, 12, 18.",SAY),
   M("Jade has <b>12</b> crayons. <b>4</b> friends share them equally. What do you find?",["how many friends","how many crayons each friend gets","how many crayons in all"],1,"You know the 4 friends. You find how many <b>each</b> one gets: 3.",["You know that: 4 friends.","You know that: 12 crayons in all."])],
  "notes":{"do":"On her own, no help. She reads the stories herself and says each answer; you tap or type it. She may use her counters.","listen":"3 strings; how many crayons each friend gets."}},
 {"type":"talk","kick":"Wrap-up","title":"Your plan before Tuesday","text":"Your next lesson is Lesson 33, on Tuesday, in person. You will make <b>page 1</b> of your guide!","prompts":["What are the <b>two questions</b> the sign ÷ can answer?","River gets 2 treats a day. How do you find how many days 12 treats last?","What is the <b>first</b> thing you will do tonight?"],"starters":["How many in … and how many …","I count by …","First I will …"],
  "notes":{"do":"Share the course page and show the task list. Tonight is light: the After-Class Lesson and 10 minutes of reading. The rest is on Tuesday night and Wednesday. Tell her Lesson 33 is Tuesday, in person, and to bring her bag of counters, her story paper and her book.","say":"\"Tonight: the After-Class Lesson and 10 minutes of reading. That's all for tonight. On Tuesday you make the first page of your Pet Care Guide, and you show me your six spelling words.\"","listen":"How many in each, and how many groups. Count by 2s to 12 (6 days). She can name tonight's first task."}},
]

slides=[
 {"type":"hello","title":"Equal Groups: On Your Own","text":"You made equal groups with Jonathan. Now do it on your own! 👜<br>Get your counters, or draw dots on paper.","visual":{"kind":"emoji","text":"🦴👜🐕"}},
 {"type":"learn","kick":"Remember","title":"Two questions, one sign","text":"The sign <b>÷</b> can answer two questions.","visual":{"kind":"bigtext","text":"12 ÷ 3 = 4"},"steps":[
   {"text":"🥣 <b>Share:</b> 3 dogs share 12 treats. Each dog gets 4."},
   {"text":"👜 <b>Make groups:</b> 12 treats, 3 in each bag. That makes 4 bags."},
   {"text":"To find the groups, <b>count by</b> the number in each group."},
   {"text":"If some do not fit in a group, they are <b>left over</b>."}],
  "tip":"A day can be a group: 2 treats a day, 3 scoops a day."},
 {"type":"talk","kick":"Say it","title":"Say it out loud","text":"Say these out loud. You can tell your mom or dad!","prompts":["Tell them the <b>two questions</b> the sign ÷ can answer.","Tell them your own <b>division story</b> about River or Cam.","Tell them the treat rule from the <b>back of the bag</b>."],"starters":["How many in … and how many …","My story is …","A dog can have …"]},
 {"type":"tap","kick":"Word and Sentence Workshop","title":"Spell it and join it","text":"Type each word. Then pick the joining word.","items":[
   SP("chain","The gate has a lock on a ____."),
   SP("coat","Dad brushed River's ____ till it was soft."),
   SP("bowl","Cam licked his ____ clean."),
   M("Which word joins them best?<br>Cam wants to play, ____ River wants to nap.",["so","but","and"],1,"Cam wants one thing. River wants a different thing. <b>But</b> shows the change.",["So tells why. River does not nap because Cam wants to play.","And can work, but one word shows the change. Which one?"])]},
 {"type":"tap","kick":"Your turn","title":"How many groups?","text":"Read each story. Make equal groups.","items":[
   F("Bristol has <b>16</b> treats. She puts <b>4</b> in each bag. How many <b>bags</b>? ____",D(16,4),"16 treats, 4 in each: <b>4</b> bags. 16 ÷ 4 = 4.","Draw 16 dots. Circle groups of 4. Count the groups.","Count by 4s: 4, 8, 12, 16.",visual=G(1,16,"🦴","16 treats in all")),
   F("Cam eats <b>3</b> scoops a day. Dad has <b>24</b> scoops for Cam. How many <b>days</b> will the food last? ____",D(24,3),"Count by 3s to 24: that is 8 counts. <b>24 ÷ 3 = 8</b> days.","Each day is one group of 3 scoops. Count the jumps.","Count by 3s: 3, 6, 9, … Stop at 24.",visual=NL(3,8)),
   M("Which <b>division sentence</b> fits Cam's food?",["24 ÷ 3 = 8","24 − 3 = 21","3 ÷ 24 = 8"],0,"24 scoops in all, 3 in each day, 8 days: <b>24 ÷ 3 = 8</b>.",["That is the food left after one day. How many days in all?","Start with how many in all: 24 comes first."])]},
 {"type":"build","kick":"Build it","title":"Fill the bags","text":"Grandma has <b>18</b> treats. She puts <b>6</b> in each bag. Build the bags. How many bags?","groups":D(18,6),"each":6,"emoji":"🦴","why":"6 in each bag, 3 bags, 18 treats. <b>18 ÷ 6 = 3</b>.","hint":"Put 6 in each group first. Then add groups till you have 18 in all."},
 {"type":"sort","kick":"Sort it","title":"What do you find?","text":"Read each short story. Tap it. Then tap the box.","buckets":["🥣 How many in each?","👜 How many groups?"],"items":[
   {"text":"14 chews. 2 dogs share them.","b":0,"why":"You know the 2 dogs. You find how many each dog gets.","hint":"Do you know how many groups, or how many in each?"},
   {"text":"14 chews. 2 chews go in each bag.","b":1,"why":"You know 2 in each bag. You find how many bags.","hint":"Do you know how many groups, or how many in each?"},
   {"text":"20 eggs. 5 eggs go in each box.","b":1,"why":"You know 5 in each box. You find how many boxes.","hint":"Do you know how many boxes?"},
   {"text":"20 eggs. 5 plates share them.","b":0,"why":"You know the 5 plates. You find how many on each plate.","hint":"Do you know how many plates?"},
   {"text":"12 treats. River gets 2 a day.","b":1,"why":"You know 2 in each day. You find how many days.","hint":"Each day is a group. Do you know how many days?"},
   {"text":"9 toys. 3 pups share them.","b":0,"why":"You know the 3 pups. You find how many each pup gets.","hint":"Do you know how many pups?"}],
  "done":"Share: how many in each. Make groups: how many groups!"},
 {"type":"tap","kick":"Your turn","title":"Left over","text":"Make the groups. See what is left.","items":[
   F("Bristol has <b>11</b> treats. She puts <b>5</b> in each bag. She fills <b>2</b> bags. How many treats are <b>left over</b>? ____",11-2*5,"2 bags of 5 is 10. 11 − 10 = <b>1</b> left over.","How many treats are in the 2 bags? How many did she start with?","5 + 5 = 10. Count up from 10 to 11.",visual={"kind":"uneven","sets":[5,5,1],"emoji":"🦴"}),
   M("Dad has <b>14</b> dog chews. He puts <b>4</b> in each bag. He fills <b>3</b> bags. Which one is true?",["No chews are left over.","2 chews are left over.","4 chews are left over."],1,"3 bags of 4 is 12. 14 − 12 = <b>2</b> left over.",["3 bags of 4 is 12, but Dad has 14.","4 would fill one more bag. 12 and 4 is 16. Dad has only 14."])]},
 {"type":"tap","kick":"Read and prove","title":"A text from Grandma","text":"Read the text. Find the sentence that <b>proves</b> each answer.","visual":GMA,"items":[
   M("How many treats are in each bag? Which sentence <b>proves</b> it?",["I made 20 dog treats today.","I put 5 in each bag.","That made 4 bags."],1,"Grandma says: I put <b>5 in each bag</b>.",["That tells how many in all. How many in each bag?","That tells how many bags. How many in each bag?"]),
   M("How many bags did Grandma make? Which sentence <b>proves</b> it?",["Two bags are for River and Cam.","I put 5 in each bag.","That made 4 bags."],2,"Grandma says: That made <b>4 bags</b>.",["That tells who gets two of the bags. How many bags in all?","That tells how many in each bag. How many bags?"]),
   F("Write the division sentence for Grandma's treats.<br><b>20 ÷ 5 = ____</b>",D(20,5),"20 treats, 5 in each bag: <b>4</b> bags.","20 in all. 5 in each bag. How many bags?","Grandma's text says it: That made … bags.")]},
 {"type":"recall","kick":"Remember?","title":"Numbers and facts","items":[
   M("Which one is <b>true</b>?",["3,508 &gt; 3,580","3,508 = 3,580","3,508 &lt; 3,580"],2,"Tens: 0 is less than 8. So 3,508 is less than 3,580.",["Look at the tens: 0 is less than 8.","The tens are not the same, so they are not equal."]),
   F("River walks <b>2</b> times a day. How many walks in <b>7</b> days? ____",2*7,"Equal groups: 7 × 2 = <b>14</b> walks.","Each day is the same. That is equal groups, so multiply.","Count by 2s seven times.")]},
]

def cset(k):
    c=[
     dict(g=("Bristol has <b>20</b> treats. She puts <b>4</b> in each bag. How many <b>bags</b>? ____",20,4,"bags"),
          d=("River gets <b>2</b> treats a day. She has <b>18</b> treats. How many <b>days</b> will they last? ____",18,2),
          find=M("<b>15</b> bones. <b>3</b> bones go in each bag. What do you find?",["how many bones in each bag","how many bones in all","how many bags"],2,"You know 3 in each bag. You find <b>how many bags</b>: 5.",["You know that: 3 in each bag.","You know that: 15 in all."]),
          sh=("Dad shares <b>12</b> balls equally with <b>3</b> dogs at the park. How many balls for each dog? ____",12,3),
          prove=M("How many bags did Dad make? Which sentence <b>proves</b> it?",["I put 12 treats in small bags.","That made 4 bags.","Take one bag on each walk."],1,"Dad says: That made <b>4 bags</b>. 12 ÷ 3 = 4.",["That tells how many treats in all. How many bags?","That tells what to do with a bag. How many bags?"],DADN),
          fact=("<b>32 ÷ 4 = ____</b>",32,4),
          left=F("Bristol has <b>14</b> treats. She puts <b>3</b> in each bag. She fills <b>4</b> bags. How many treats are <b>left over</b>? ____",14-4*3,"4 bags of 3 is 12. 14 − 12 = <b>2</b> left over.","How many treats are in the 4 bags? How many did she start with?","Count by 3s four times. Then count up to 14."),
          sp=SP("tail","Do not pull a dog's ____.")),
     dict(g=("Mom has <b>24</b> treats. She puts <b>8</b> in each bag. How many <b>bags</b>? ____",24,8,"bags"),
          d=("Cam eats <b>3</b> scoops a day. Mom has <b>21</b> scoops for Cam. How many <b>days</b> will the food last? ____",21,3),
          find=M("<b>18</b> chews. <b>2</b> dogs share them equally. What do you find?",["how many chews each dog gets","how many dogs","how many chews in all"],0,"You know the 2 dogs. You find how many <b>each</b> dog gets: 9.",["You know that: 2 dogs.","You know that: 18 in all."]),
          sh=("Grandma shares <b>16</b> grapes equally on <b>4</b> plates. How many grapes on each plate? ____",16,4),
          prove=M("How long will the box last? Which sentence <b>proves</b> it?",["I got a box of 16 dog chews.","Give the dogs 2 chews a day.","The box will last 8 days."],2,"Mom says: The box will last <b>8 days</b>. 16 ÷ 2 = 8.",["That tells how many in all. How long will it last?","That tells how many in one day. How long will it last?"],MOMT),
          fact=("<b>28 ÷ 4 = ____</b>",28,4),
          left=F("Dad has <b>17</b> dog chews. He puts <b>5</b> in each bag. He fills <b>3</b> bags. How many chews are <b>left over</b>? ____",17-3*5,"3 bags of 5 is 15. 17 − 15 = <b>2</b> left over.","How many chews are in the 3 bags? How many did he start with?","Count by 5s three times. Then count up to 17."),
          sp=SP("play","Cam wants to ____ ball all day.")),
     dict(g=("Grandpa has <b>12</b> bones. He puts <b>2</b> in each bag. How many <b>bags</b>? ____",12,2,"bags"),
          d=("The dogs eat <b>5</b> scoops a day in all. Dad has <b>40</b> scoops. How many <b>days</b> will the food last? ____",40,5),
          find=M("<b>24</b> treats. <b>6</b> treats go in each box. What do you find?",["how many treats in all","how many boxes","how many treats in each box"],1,"You know 6 in each box. You find <b>how many boxes</b>: 4.",["You know that: 24 in all.","You know that: 6 in each box."]),
          sh=("Mia gives <b>14</b> stickers to <b>2</b> friends. Each friend gets the same. How many stickers for each friend? ____",14,2),
          prove=M("How many treats does Jake get in a day? Which sentence <b>proves</b> it?",["He gets 5 a day.","I left 15 treats for him.","They will last 3 days."],0,"Mrs. Lane says: He gets <b>5 a day</b>.",["That tells how many in all. How many in one day?","That tells how many days. How many in one day?"],LANE),
          fact=("<b>36 ÷ 4 = ____</b>",36,4),
          left=F("Kate has <b>19</b> beads. She puts <b>6</b> on each string. She fills <b>3</b> strings. How many beads are <b>left over</b>? ____",19-3*6,"3 strings of 6 is 18. 19 − 18 = <b>1</b> left over.","How many beads are on the 3 strings? How many did she start with?","Count by 6s three times. Then count up to 19."),
          sp=SP("grow","Pups ____ fast in the first year.")),
    ][k]
    q,t,b,_=c["g"]; qd,td,bd=c["d"]; qs,ts,bs=c["sh"]; qf,tf,bf=c["fact"]
    return [
     F(q,D(t,b),f"{t} treats, {b} in each: <b>{D(t,b)}</b> bags. {t} ÷ {b} = {D(t,b)}." if "treats" in q else f"{t} bones, {b} in each: <b>{D(t,b)}</b> bags. {t} ÷ {b} = {D(t,b)}.",f"Draw {t} dots. Circle groups of {b}. Count the groups.",f"Count by {b}s. Stop at {t}. How many counts?"),
     F(qd,D(td,bd),f"Count by {bd}s to {td}: that is {D(td,bd)} counts. <b>{td} ÷ {bd} = {D(td,bd)}</b> days.",f"Each day is one group of {bd}. How many {bd}s are in {td}?",f"Count by {bd}s. Stop at {td}. How many counts?"),
     c["find"],
     F(qs,D(ts,bs),f"{ts} shared by {bs} is <b>{D(ts,bs)}</b> each. {ts} ÷ {bs} = {D(ts,bs)}.",f"Draw {bs} circles. Deal {ts} dots, one at a time.",f"Count by {bs}s to {ts}. How many counts?"),
     c["prove"],
     F(qf,D(tf,bf),f"Count by {bf}s to {tf}: that is <b>{D(tf,bf)}</b> counts.",f"How many {bf}s are in {tf}?",f"Count by {bf}s. Stop at {tf}."),
     c["left"],c["sp"]]
slides.append({"type":"check","title":"Show What You Know","sets":[cset(0),cset(1),cset(2)]})

practice={"intro":"Three tries on each one. Only your first try counts. Ask: do I find how many in each, or how many groups?","questions":[
 F("Bristol has <b>10</b> treats. She puts <b>2</b> in each bag. How many <b>bags</b>? ____",D(10,2),"10 treats, 2 in each: <b>5</b> bags. 10 ÷ 2 = 5.","Draw 10 dots. Circle groups of 2. Count the groups.","Count by 2s. Stop at 10. How many counts?"),
 F("Cam eats <b>3</b> scoops a day. Mom has <b>27</b> scoops for Cam. How many <b>days</b> will the food last? ____",D(27,3),"Count by 3s to 27: that is 9 counts. <b>27 ÷ 3 = 9</b> days.","Each day is one group of 3. How many 3s are in 27?","Count by 3s: 3, 6, 9, … Stop at 27.",visual=NL(3,9)),
 M("<b>16</b> treats. River gets <b>2</b> treats a day. What do you find?",["how many treats in all","how many treats a day","how many days"],2,"You know 2 in each day. You find <b>how many days</b>: 8.",["You know that: 16 in all.","You know that: 2 a day."]),
 F("Jade gives <b>18</b> beads to <b>3</b> friends. Each friend gets the same. How many beads for each friend? ____",D(18,3),"18 shared by 3 is <b>6</b> each. 18 ÷ 3 = 6.","Draw 3 circles. Deal 18 dots, one at a time.","Count by 3s to 18. How many counts?"),
 M("Mom has <b>30</b> eggs. She puts <b>6</b> in each box. Which <b>division sentence</b> fits?",["30 − 6 = 24","30 ÷ 6 = 5","6 ÷ 30 = 5"],1,"30 in all, 6 in each box, 5 boxes: <b>30 ÷ 6 = 5</b>.",["That takes one box away. How many boxes in all?","Start with how many in all: 30 comes first."]),
 F("<b>25 ÷ 5 = ____</b>",D(25,5),"Count by 5s to 25: that is <b>5</b> counts.","How many 5s are in 25?","Count by 5s. Stop at 25."),
 F("<b>16 ÷ 8 = ____</b>",D(16,8),"8 and 8 is 16. That is <b>2</b> groups of 8.","How many 8s are in 16?","8 + 8 = ?"),
 M("How many strings does Jade have? Which sentence <b>proves</b> it?",["I have 18 beads.","I put 6 on each string.","Now I have 3 strings."],2,"Jade says: Now I have <b>3 strings</b>. 18 ÷ 6 = 3.",["That tells how many beads in all. How many strings?","That tells how many on each string. How many strings?"],JADE),
 F("Mia has <b>16</b> treats. She puts <b>5</b> in each bag. She fills <b>3</b> bags. How many treats are <b>left over</b>? ____",16-3*5,"3 bags of 5 is 15. 16 − 15 = <b>1</b> left over.","How many treats are in the 3 bags? How many did she start with?","Count by 5s three times. Then count up to 16."),
 SP("chain","Dad put a new ____ on the gate."),
 SP("bowl","River's water ____ is blue."),
 JN("River ate her food, ____ Cam ate his food too.","and","The second part adds one more thing. Use <b>and</b>."),
]}

packet={"title":"Equal Groups: How Many Bags?","pages":[[
  {"title":"Part 1: Make equal groups","directions":"Draw the treats. Circle the groups. Then finish the division sentence.","items":[
    {"type":"draw","text":"1. Draw <b>12</b> treats. Circle groups of <b>3</b>.","height":1.0},
    {"type":"fill","text":"12 ÷ 3 = ______ groups","lines":0},
    {"type":"draw","text":"2. Draw <b>10</b> treats. Circle groups of <b>2</b>.","height":1.0},
    {"type":"fill","text":"10 ÷ 2 = ______ groups","lines":0}]},
  {"title":"Part 2: How many days?","directions":"Count by the number for each day.","items":[
    {"type":"fill","text":"3. River eats 2 scoops a day. She has 16 scoops. How many days? ______","lines":0},
    {"type":"fill","text":"4. Cam eats 3 scoops a day. He has 18 scoops. How many days? ______","lines":0},
    {"type":"fill","text":"5. River gets 2 treats a day. She has 12 treats. How many days? ______","lines":0}]},
  {"title":"Part 3: Left over","directions":"Draw dots to help.","items":[
    {"type":"fill","text":"6. Bristol has 13 treats. She puts 4 in each bag. She fills 3 bags. How many are left over? ______","lines":0}]}],
 [{"title":"Part 4: What do you find?","directions":"Circle one.","items":[
    {"type":"choice","text":"7. 20 treats. 4 dogs share them.","options":["how many in each","how many groups"]},
    {"type":"choice","text":"8. 20 treats. 4 treats go in each bag.","options":["how many in each","how many groups"]}]},
  {"title":"Part 5: Read and prove","directions":"<b>Note from Dad:</b> I have 15 treats. I put 5 in each bag. That made 3 bags. One treat fell, and Cam ate it!","items":[
    {"type":"problem","text":"9. How many bags did Dad make? Copy the sentence that proves it.","lines":1},
    {"type":"fill","text":"10. Write the division sentence: ______ ÷ ______ = ______","lines":0}]},
  {"title":"Part 6: Which team?","directions":"Write the team: <b>ai</b>, <b>ay</b>, <b>oa</b> or <b>ow</b>.","items":[
    {"type":"fill","text":"11. t ____ l &nbsp;&nbsp;&nbsp; 12. c ____ t &nbsp;&nbsp;&nbsp; 13. pl ____ &nbsp;&nbsp;&nbsp; 14. b ____ l","lines":0}]},
  {"title":"Part 7: Join it","directions":"Write <b>and</b>, <b>but</b> or <b>so</b>.","items":[
    {"type":"fill","text":"15. The bag was empty, ______ Mom got a new bag.","lines":0},
    {"type":"fill","text":"16. Cam wants a treat, ______ he has had two today.","lines":0}]}]]}

teacher={"objective":"Bristol learns the second meaning of division: making equal groups and counting the groups (24 treats, 4 in each small bag, 6 bags; 14 scoops, 2 a day, 7 days). She skip-counts by the group size to find the number of groups, tells a share story (find how many in each) from a make-groups story (find how many groups), writes the division sentence for both, and says what each number means. Facts stay within 10 × 10; left over stays in the story. She joins two ideas with and, but or so and spells this week's six words out loud. Project week 1, Day 2 (Practice it). It is on Zoom: she works with her counters and paper at home and says her answers; you tap and type.",
 "materials":["Zoom with screen share (open the <b>Class lesson</b> from the course page, code 9110)","At her home: the bag of 24 counters you sent home at Lesson 31. If it is lost, she tears a sheet of paper into 24 small bits.","At her home, things she gets herself: 2 sheets of paper, a pencil, her book","Your own 24 counters, whiteboard and marker to hold up to the camera","Nothing to print. Her Lesson 32 Packet is printed at home on Wednesday, from her task list.","For Lesson 33 (Tuesday, Make it): bring plain paper, a pencil, colored pencils and her project folder."],
 "plan":[
  {"time":"0:00–0:02","block":"Hello","do":"Class slide 1. Share your screen. Check her counters, paper, pencil and book. She says 12 ÷ 3 = 4 and what equal means."},
  {"time":"0:02–0:08","block":"Book Talk","do":"Class slide 2. What she read since Thursday; she reads one sentence; a group or a team in her book."},
  {"time":"0:08–0:14","block":"Word and Sentence Workshop","do":"Class slides 3–4. She spells all six words out loud and you type; then she says and, but or so for three sentences."},
  {"time":"0:14–0:17","block":"Recall: share equally","do":"Class slide 5. Check her Lesson 31 After-Class score and weekend work first. She says each answer; you tap or type."},
  {"time":"0:17–0:21","block":"Make equal groups","do":"Class slide 6. 12 treats, 3 in each bag, 4 bags. Same sentence, new question: how many groups?"},
  {"time":"0:21–0:27","block":"Hands on: make the bags","do":"Class slide 7. With her counters: 12 in 3s, 20 in 5s, 24 in 4s, 24 in 6s. She says each division sentence."},
  {"time":"0:27–0:33","block":"How many days?","do":"Class slide 8. River's 14 scoops and Cam's 15 scoops on the number line. Each jump is one day."},
  {"time":"0:33–0:36","block":"Two questions, one sign","do":"Class slide 9. Share: how many in each. Make groups: how many groups."},
  {"time":"0:36–0:40","block":"What do you find?","do":"Class slide 10. She reads six cards and names the box; you move them. She solves one with counters."},
  {"time":"0:40–0:43","block":"Bags and days","do":"Class slide 11. 24 treats in small bags of 4; 35 scoops at 5 a day; what the 8 tells."},
  {"time":"0:43–0:45","block":"Left over","do":"Class slide 12. 13 treats in bags of 3; 22 scoops at 5 a day."},
  {"time":"0:45–0:50","block":"Read and prove: the back of the treat bag","do":"Class slide 13. Echo reading: you read the bag aloud first, she reads it back. She reads the proving sentence out loud. The rule for her guide: 2 treats a day."},
  {"time":"0:50–0:54","block":"My own division story","do":"Class slide 14. A real story about River or Cam with her counters; the division sentence on paper, held up to the camera."},
  {"time":"0:54–0:57","block":"Quick check","do":"Class slide 15. On her own. She says; you tap or type."},
  {"time":"0:57–1:00","block":"Wrap-up","do":"Class slide 16. Show the task list: tonight the After-Class Lesson and 10 minutes of reading; the rest on Tuesday night and Wednesday. Lesson 33 is Tuesday, in person: she makes page 1 of her guide."}],
 "watch":["Dealing into piles when the story gives the size of each group. Ask: \"Do you know how many bags, or how many in each bag?\"","Giving the group size as the answer (\"3\" for 12 treats in bags of 3). Ask: \"That is how many in each bag. How many bags did you make?\"","Losing count of the jumps when she skip-counts. Have her hold up one finger for each count.","Saying the wrong thing for the answer (8 treats a day for 16 ÷ 2 = 8 days). Ask: \"What is one group in this story?\"","Writing or saying the small number first (3 ÷ 15). Ask: \"How many in all? That number goes first.\"","Making a short group with the left-over ones and counting it as a full bag. Ask: \"Does that bag have the same as the others?\"","Spelling out loud: b-o-l for bowl, c-o-t-e for coat, t-a-l-e for tail, c-h-a-n-e for chain.","Picking and every time. Have her say the sentence with but and with so and listen for the one that makes sense."],
 "packet_key":[{"item":"1","answer":"12 treats with 4 groups of 3 circled; 12 ÷ 3 = 4 groups"},{"item":"2","answer":"10 treats with 5 groups of 2 circled; 10 ÷ 2 = 5 groups"},{"item":"3","answer":"8 days"},{"item":"4","answer":"6 days"},{"item":"5","answer":"6 days"},{"item":"6","answer":"1 (3 bags of 4 is 12; 13 − 12 = 1)"},{"item":"7","answer":"how many in each (5)"},{"item":"8","answer":"how many groups (5 bags)"},{"item":"9","answer":"That made 3 bags."},{"item":"10","answer":"15 ÷ 5 = 3"},{"item":"11","answer":"ai (tail)"},{"item":"12","answer":"oa (coat)"},{"item":"13","answer":"ay (play)"},{"item":"14","answer":"ow (bowl)"},{"item":"15","answer":"so (and also makes a correct sentence; so shows why)"},{"item":"16","answer":"but"}],
 "notes":"Tonight is light: the After-Class Lesson and 10 minutes of reading. The Practice and page 2 of the Lesson 31 Packet are on Tuesday night; this Packet and Reading Foundations: Vowel Team Sentences are on Wednesday. The family prints the packet at home. All the hands-on work today uses the bag of counters you sent home on Thursday plus paper and a pencil she gets herself; no one at home has to set anything up. The class texts are read with echo reading: you read each sentence aloud first, she reads it back. The short stories in the sort and the quick check are short enough for her to read on her own. The back of the treat bag (Class slide 13) gives the rule she uses on her guide page: a dog gets 2 treats a day. Lesson 33 (Tuesday, in person) is <b>Make it</b>: she makes page 1 of River and Cam's Pet Care Guide, Feeding and Treats, and the spelling check for the six words (bowl, coat, tail, play, chain, grow) is inside the lesson. Bring plain paper, a pencil, colored pencils and her project folder; ask her to bring her counters and her story paper. If she scores under 85 on Show What You Know, start Lesson 33 with 5 minutes of making groups with counters (12 in 3s, 20 in 4s; she says how many groups), then she retakes it (new set). Promotion skill this lesson moves: Division facts."}

RF="https://readingfoundations.kingcretot.com/KCE_RF_U6L7_TeamSentences.html"
L={"student":"bristol","n":N,"title":"Equal Groups: How Many Bags?","goal":"I can make equal groups and tell how many groups there are.",
 "card":{"desc":"Bristol learns the second kind of division: <b>making equal groups</b> and counting the groups. She finds how many small bags 24 treats fill and how many <b>days</b> the dog food lasts, by counting by the number in each group. She tells a <b>share</b> story from a <b>make-groups</b> story. It is on Zoom: she works with her bag of counters and paper at home and says her answers."},
 "win":"You made equal groups! River and Cam's food will last! 👜",
 "slides":slides,"practice":practice,"packet":packet,"teacher":teacher,
 "tasks":["Monday night: do the <a href=\"lesson-32.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
  "Monday night: read your book for <b>10 minutes</b>.",
  "Tuesday night: do the <a href=\"practice-32.html\">Lesson 32 Practice</a>. Try to get 85 or more. Then do <b>page 2</b> of the <a href=\"packet-31.html\">Lesson 31 Packet</a> (the page you saved).",
  "Wednesday: print and do the <a href=\"packet-32.html\">Lesson 32 Packet</a>, pages 1 and 2.",
  "<span data-ela></span>Wednesday: do the reading lesson <a href=\""+RF+"\" target=\"_blank\"><b>Reading Foundations: Vowel Team Sentences</b></a>. Read sentences with vowel teams, nice and smooth. Aim for 90. If it is locked, type 1111.",
  "Lesson 33 is <b>Tuesday, in person</b>. Bring your book, your bag of counters and your story paper."],
 "also":[{"label":"Reading Foundations: Vowel Team Sentences","url":RF,"how":"Reading practice for this week. Do it on Wednesday (it is on your task list). Read sentences with vowel teams, nice and smooth. Aim for 90 or more. If it is locked, type 1111.","ela":True}],
 "teach":{"slides":teach},"ra_noq":True}
if __name__=="__main__": save(L)
