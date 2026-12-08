from lib import F
f = F(29)
S = 'slides[10].sets'
P = 'practice.questions'
T = 'teach.slides'
B4Q = 'Which word shows <b>why</b> it happened? Type <b>and</b>, <b>but</b> or <b>so</b>.<br>'
JOINQ = 'Join them. Type <b>and</b>, <b>but</b> or <b>so</b>.<br>'
B4NO = 'And can work, but one word shows why. Which one?'
B4HINT = 'One part tells why the other part happened.'
def b4(p, sent_old, sent_new, why_old, why_new):
    f.setv(p+'.q', JOINQ+sent_old, B4Q+sent_new)
    assert f.get(p+'.answers') == ['so']
    f.setv(p+'.why', why_old, why_new)
    f.setv(p+'.no', 'Read it out loud with each word. Which one makes sense?', B4NO)
    f.setv(p+'.hint', 'The second part tells what happened next.', B4HINT)

# ---------- friends line ----------
f.setv('slides[0].text', 'You picked lessons and proved them with Jonathan. Now do it on your own! 🔎',
       'You picked lessons and proved them with Jonathan. Now do it on your own! 🔎<br>Jade, Mia, June and Kate are Bristol\'s friends. They are in the stories.')

# ---------- Green Peas: Jay -> June ----------
f.setv('slides[5].visual.text', '<b>🫛 Green Peas</b><br>Jay did not like peas. But he had not had one yet! "Just try one," said his dad. Jay took a small bite. "Yum!" he said. Now Jay eats peas each week.',
       '<b>🫛 Green Peas</b><br>June did not like peas. But she had not had one yet! "Just try one," said her dad. June took a small bite. "Yum!" she said. Now June eats peas each week.')
p = 'slides[5].items[0]'
f.setv(p+'.q', 'What did Jay <b>do</b>?', 'What did June <b>do</b>?')
f.setv(p+'.choices', ["He made peas for his dad.", "He took a small bite.", "He ate a big bowl of peas."], ["She made peas for her dad.", "She took a small bite.", "She ate a big plate of peas."])
f.setv(p+'.why', 'The story says: Jay took a <b>small bite</b>.', 'The story says: June took a <b>small bite</b>.')
f.setv(p+'.no', ["The story does not say that. What did Jay do when Dad said to try one?", None, "Not yet! How much did he try at first?"], ["The story does not say that. What did June do when her dad said to try one?", None, "Not yet! How much did she try at first?"])
p = 'slides[5].items[1]'
f.setv(p+'.why', 'Jay tried a pea, and he liked it. <b>Try new things. You may like them.</b>', 'June tried a pea, and she liked it. <b>Try new things. You may like them.</b>')
f.setv(p+'.no', ["That is true, but it is not a lesson.", "No one shares in this story. What did Jay try?", None], ["That is true, but it is not a lesson.", "No one shares in this story. What did June try?", None])
p = 'slides[5].items[2]'
f.setv(p+'.q', 'Jay liked the peas. Which sentence <b>proves</b> it?', 'June liked the peas. Which sentence <b>proves</b> it?')
f.setv(p+'.choices', ['"Yum!" he said.', 'Jay did not like peas.', '"Just try one," said his dad.'], ['"Yum!" she said.', 'June did not like peas.', '"Just try one," said her dad.'])
f.setv(p+'.why', '<b>"Yum!"</b> shows he liked the taste.', '<b>"Yum!"</b> shows she liked the taste.')
f.setv(p+'.no', [None, "That is what he said at the start, before he had one.", "That is what Dad said. Which sentence shows how Jay felt after the bite?"], [None, "That is how she felt at the start, before she had one.", "That is what her dad said. Which sentence shows how June felt after the bite?"])

# ---------- Same lesson? (slide 7 of the after-class lesson) ----------
p = 'slides[6].items[0]'
f.setv(p+'.q', '<b>Story 1:</b> Rose fell off her bike. She got back on.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Mia fell off her bike. She got back on.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Nate missed the ball ten times. He kept at it and got a hit.", "Gail gave Zoe half of her snack.", "Dean told his dad he broke the lamp."], ["Dad missed the ball ten times. He kept at it and got a hit.", "Kate gave June half of her snack.", "Jade told her dad she broke the lamp."])
f.setv(p+'.why', 'Rose and Nate both <b>kept trying</b>.', 'Mia and Dad both <b>kept trying</b>.')
f.setv(p+'.no', [None, "That story is about sharing. Rose kept trying.", "That story is about the truth. Rose kept trying."], [None, "That story is about sharing. Mia kept trying.", "That story is about the truth. Mia kept trying."])
p = 'slides[6].items[1]'
f.setv(p+'.q', '<b>Story 1:</b> Jay told his mom he broke the blue bowl.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Kate told her mom she broke the blue cup.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Mae let June go first on the slide.", "Kate said, \"I let the dog out. It was me.\"", "Zoe tried to jump rope each day."], ["Mia let Jade go first on the slide.", "Grandpa said, \"I let the dog out. It was me.\"", "June tried to jump rope each day."])
f.setv(p+'.why', 'Jay and Kate both <b>told the truth</b>.', 'Kate and Grandpa both <b>told the truth</b>.')
f.setv(p+'.no', ["That story is about sharing. Jay told the truth.", None, "That story is about trying. Jay told the truth."], ["That story is about sharing. Kate told the truth.", None, "That story is about trying. Kate told the truth."])
p = 'slides[6].items[2]'
f.setv(p+'.q', '<b>Story 1:</b> Dean gave Mae half of his chips.<br><b>Story 2:</b> Gail could not whistle. She tried each day.<br>Is the lesson the same? Type <b>same</b> or <b>not the same</b>. ____',
       '<b>Story 1:</b> Dad gave Mia half of his chips.<br><b>Story 2:</b> Jade could not do a flip. She tried each day.<br>Is the lesson the same? Type <b>same</b> or <b>not the same</b>. ____')
f.setv(p+'.answers', ["not the same", "not same", "no", "not"], ["not the same", "not same", "no", "not", "different"])
f.setv(p+'.why', 'Dean shared. Gail kept trying. The lessons are <b>not the same</b>.', 'Dad shared. Jade kept trying. The lessons are <b>not the same</b>.')
f.setv(p+'.no', 'What did Dean do? What did Gail do?', 'What did Dad do? What did Jade do?')

# ---------- Which lesson? sort ----------
p = 'slides[7].items'
f.setv(p+'[0]', {"text": "Mae let Jay ride her bike.", "b": 1, "why": "She let Jay ride. Sharing is fun.", "hint": "What did Mae do with her bike?"},
       {"text": "Mia let Jade ride her bike.", "b": 1, "why": "She let Jade ride. Sharing is fun.", "hint": "What did Mia do with her bike?"})
f.setv(p+'[1]', {"text": "Zoe could not skate. She got up each time she fell.", "b": 0, "why": "She got up each time. Keep trying.", "hint": "What did Zoe do after she fell?"},
       {"text": "June could not skate. She got up each time she fell.", "b": 0, "why": "She got up each time. Keep trying.", "hint": "What did June do after she fell?"})
f.setv(p+'[2]', {"text": "Dean said, \"I ate the last bun.\"", "b": 2, "why": "He said he did it. Tell the truth.", "hint": "Did Dean hide it or tell?"},
       {"text": "Dad said, \"I ate the last bun.\"", "b": 2, "why": "He said he did it. Tell the truth.", "hint": "Did Dad hide it or tell?"})
f.setv(p+'[3]', {"text": "June read the hard page three times. Then she got it.", "b": 0, "why": "She read it three times. Keep trying.", "hint": "What did June do when the page was hard?"},
       {"text": "Kate read the hard page three times. Then she got it.", "b": 0, "why": "She read it three times. Keep trying.", "hint": "What did Kate do when the page was hard?"})
f.setv(p+'[4]', {"text": "Gail told Mom she broke the vase.", "b": 2, "why": "She told Mom. Tell the truth.", "hint": "Did Gail hide it or tell?"},
       {"text": "Jade told Mom she broke the vase.", "b": 2, "why": "She told Mom. Tell the truth.", "hint": "Did Jade hide it or tell?"})
f.setv(p+'[5]', {"text": "Nate gave Rose half of his grapes.", "b": 1, "why": "He gave her half. Sharing is fun.", "hint": "What did Nate do with his grapes?"},
       {"text": "Grandpa gave Bristol half of his grapes.", "b": 1, "why": "He gave her half. Sharing is fun.", "hint": "What did Grandpa do with his grapes?"})

# ---------- Set 1: The Kite (Gail -> Kate), Paint on the Wall (Nate -> Jade) ----------
for i in (0, 1): print(f.tree(S+'[0][%d]' % i, [(r'\bGail\b', 'Kate')]))
PW_OLD = '<b>Paint on the Wall</b><br>Nate got paint on the wall. "Who did this?" asked his mom. "I did. I am sorry," said Nate. His mom was glad he told her. They cleaned the wall side by side.'
PW_NEW = '<b>Paint on the Wall</b><br>Jade got paint on the wall. "Who did this?" asked her mom. "I did. I am sorry," said Jade. Her mom was glad that Jade told her. They cleaned the wall side by side.'
for i in (2, 3): f.setv(S+'[0][%d].visual.text' % i, PW_OLD, PW_NEW)
f.setv(S+'[0][2].why', 'Nate said, "I did." The topic is <b>truth</b>.', 'Jade said, "I did." The topic is <b>truth</b>.')
f.setv(S+'[0][3].why', 'Nate told his mom, and she was glad. <b>It is best to tell the truth.</b>', 'Jade told her mom, and her mom was glad. <b>It is best to tell the truth.</b>')
f.setv(S+'[0][3].no', [None, "That is true, but it is not a lesson.", "Nate did not have to wait. What did he say to his mom?"], [None, "That is true, but it is not a lesson.", "Jade did not have to wait. What did she say to her mom?"])
p = S+'[0][4]'
f.setv(p+'.q', '<b>Story 1:</b> Nate told his mom, "I got paint on the wall. I am sorry."<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Jade told her mom, "I got paint on the wall. I am sorry."<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Mae gave Jay half of her snack.", "Rose fell off her bike and got back on.", "Dean said, \"I broke the dish. It was me.\""], ["June gave Kate half of her snack.", "Mia fell off her bike and got back on.", "Grandpa said, \"I broke the dish. It was me.\""])
f.setv(p+'.why', 'Nate and Dean both <b>told the truth</b>.', 'Jade and Grandpa both <b>told the truth</b>.')
f.setv(p+'.no', ["That story is about sharing. Nate told the truth.", "That story is about trying. Nate told the truth.", None], ["That story is about sharing. Jade told the truth.", "That story is about trying. Jade told the truth.", None])
f.rep(S+'[0][5].q', 'Gail did not quit.', 'Kate did not quit.')
b4(S+'[0][6]', 'It was hot, ____ we went to the pool.', 'It was hot, ____ we went to the pool.',
   'It was hot. That is why we went. <b>So</b> tells what happened next.', 'It was hot. That is why we went. <b>So</b> shows why.')
f.rep(S+'[0][7].q', 'Cam ran down the ____.', 'Cam ran up the ____.')

# ---------- Set 2: The Big Slide (simpler words), The Chalk (Rose -> Mia) ----------
BS_OLD = '<b>The Big Slide</b><br>June was scared of the big slide. She stood at the top for a long time. Then she took a deep breath and went down. "That was fun!" she said. Now June rides it each day.'
BS_NEW = '<b>The Big Slide</b><br>June did not want to go on the big slide. It was so tall. She sat at the top for a long time. Then she let go. "That was fun!" she said. Now June goes on it each day.'
for i in (0, 1): f.setv(S+'[1][%d].visual.text' % i, BS_OLD, BS_NEW)
p = S+'[1][0]'
f.setv(p+'.why', 'June was scared, but she went down. It was fun! <b>Be brave and try.</b>', 'June did not want to go, but she let go. It was fun! <b>Be brave and try.</b>')
f.setv(p+'.no', [None, "That is true, but it is just a small part of the story.", "No one fibs in this story. What did June do when she was scared?"], [None, "That is true, but it is just a small part of the story.", "No one fibs in this story. What did June do at the top?"])
p = S+'[1][1]'
f.setv(p+'.choices', ["June was scared of the big slide.", "Now June rides it each day.", "She stood at the top for a long time."], ["June did not want to go on the big slide.", "Now June goes on it each day.", "She sat at the top for a long time."])
f.setv(p+'.why', 'She <b>rides it each day</b> now. That shows she likes it.', 'She <b>goes on it each day</b> now. That shows she likes it.')
f.setv(p+'.no', ["That is how she felt at the start.", None, "That shows she was scared. Look at the end."], ["That is how she felt at the start.", None, "That is before she went. Look at the end."])
CH_OLD = '<b>The Chalk</b><br>Rose had a box of chalk. Jade had none. Rose gave Jade the blue and the green. They drew a long road on the driveway. It was the best day.'
CH_NEW = '<b>The Chalk</b><br>Mia had a box of chalk. Jade had none. Mia gave Jade the blue and the green. They made a long road on the path. It was the best day.'
for i in (2, 3): f.setv(S+'[1][%d].visual.text' % i, CH_OLD, CH_NEW)
f.setv(S+'[1][2].why', 'Rose gave Jade some of her chalk. The topic is <b>sharing</b>.', 'Mia gave Jade some of her chalk. The topic is <b>sharing</b>.')
p = S+'[1][3]'
f.setv(p+'.choices', ["Chalk is for the driveway.", "Keep trying, and you will get it.", "Sharing makes play more fun."], ["Chalk is for the path.", "Keep trying, and you will get it.", "Sharing makes play more fun."])
f.setv(p+'.why', 'Rose shared her chalk, and it was the best day. <b>Sharing makes play more fun.</b>', 'Mia shared her chalk, and it was the best day. <b>Sharing makes play more fun.</b>')
f.setv(p+'.no', ["That is not a lesson. What did Rose learn?", "No one keeps trying in this story. What did Rose do with her chalk?", None], ["That is not a lesson. What did Mia learn?", "No one keeps trying in this story. What did Mia do with her chalk?", None])
p = S+'[1][4]'
f.setv(p+'.q', '<b>Story 1:</b> Rose gave Jade two sticks of chalk. They drew a long road.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Mia gave Jade two sticks of chalk. They made a long road.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Nate told his dad the truth about the gate.", "Kate let Zoe use her jump rope. They had a great time.", "Gail tried to whistle each day."], ["Grandpa told Dad the truth about the gate.", "Kate let Bristol use her jump rope. They had fun.", "Dad tried to hit the ball ten times."])
f.setv(p+'.why', 'Rose and Kate both <b>shared</b>.', 'Mia and Kate both <b>shared</b>.')
f.setv(p+'.no', ["That story is about the truth. Rose shared.", None, "That story is about trying. Rose shared."], ["That story is about the truth. Mia shared.", None, "That story is about trying. Mia shared."])
# B3
p = S+'[1][6]'
f.setv(p+'.q', JOINQ+'Dad made eggs for us, ____ Mom made the toast.', JOINQ+'Mom cut the grass, ____ Dad fed the dogs.')
assert f.get(p+'.answers') == ['and']
f.rep(S+'[1][7].q', 'Rose will ____ Jade', 'Mia will ____ Jade')

# ---------- Set 3: new story in place of The Flat Cake ----------
LINE = '<b>The Line</b><br>Jade did not want to wait in line for a snack. She cut in front. Mia got mad. Mom sent Jade to the back of the line. Next time, Jade will wait for her turn.'
p = S+'[2][0]'
assert f.get(p+'.a') == 2 and 'The Flat Cake' in f.get(p+'.q')
f.put(p+'.q', 'What is the <b>lesson</b> of <b>The Line</b>?')
f.put(p+'.choices', ["Snacks are good.", "Tell the truth, even when it is hard.", "It is good to wait your turn."])
f.put(p+'.why', 'Jade cut in line, and she had to go to the back. <b>It is good to wait your turn.</b>')
f.put(p+'.no', ["That may be true, but it is not what Jade learned.", "No one fibs in this story. What will Jade do next time?", None])
f.put(p+'.visual.text', LINE)
p = S+'[2][1]'
assert f.get(p+'.a') == 0 and 'The Flat Cake' in f.get(p+'.q')
f.put(p+'.q', 'Jade learned to wait. Which sentence in <b>The Line</b> <b>proves</b> it?')
f.put(p+'.choices', ["Next time, Jade will wait for her turn.", "Jade did not want to wait in line for a snack.", "Mia got mad."])
f.put(p+'.why', '<b>Next time, Jade will wait for her turn.</b> That tells what she learned.')
f.put(p+'.no', [None, "That is the start. It does not tell what she learned.", "That is what happened. What will Jade do now?"])
f.put(p+'.visual.text', LINE)
# The Deep End stays (Kate). Same-lesson item:
p = S+'[2][4]'
f.setv(p+'.choices', ["Jay could not ride his bike. He tried each day, and then he did it.", "June gave Mae a turn on the swing.", "Zoe told her mom she lost her coat."], ["Mia could not ride her bike. She tried each day, and then she did it.", "June gave Bristol a turn on the swing.", "Dad told Mom he lost her coat."])
f.setv(p+'.why', 'Kate and Jay both <b>kept trying</b>.', 'Kate and Mia both <b>kept trying</b>.')
b4(S+'[2][5]', 'The cake was hot, ____ we let it cool.', 'The cake was hot, ____ we let it cool.',
   'The cake was hot. That is why we let it cool. <b>So</b> tells what happened next.', 'The cake was hot. That is why we let it cool. <b>So</b> shows why.')

# ---------- Practice ----------
LID = '<b>🫙 The Stuck Lid</b><br>Bristol could not get the lid off the jam. She got mad. Then she asked Grandpa for help. He ran hot water on the lid. Then it came off fast.'
p = P+'[0]'
assert f.get(p+'.a') == 0 and 'The Hard Puzzle' in f.get(p+'.q')
f.put(p+'.q', 'What is the <b>lesson</b> of <b>The Stuck Lid</b>?')
f.setv(p+'.choices', ["It is okay to ask for help.", "Puzzles have edges.", "Sharing makes play more fun."], ["It is okay to ask for help.", "Jam has a lid.", "Sharing makes play more fun."])
f.put(p+'.why', "Bristol got mad on her own. With Grandpa's help, the lid came off. <b>It is okay to ask for help.</b>")
f.put(p+'.visual.text', LID)
p = P+'[1]'
assert f.get(p+'.a') == 2 and 'The Hard Puzzle' in f.get(p+'.q')
f.put(p+'.q', 'Asking for help worked. Which sentence in <b>The Stuck Lid</b> <b>proves</b> it?')
f.setv(p+'.choices', ["She got mad.", "Bristol could not do the puzzle.", "They did it side by side."], ["She got mad.", "Bristol could not get the lid off the jam.", "Then it came off fast."])
f.setv(p+'.why', '<b>They did it.</b> The help worked.', '<b>It came off.</b> The help worked.')
f.put(p+'.visual.text', LID)
for i in (2, 3, 4): print(f.tree(P+'[%d]' % i, [(r'\bDean\b', 'Jade'), (r'\bMae\b', 'Mia')]))
p = P+'[5]'
f.setv(p+'.q', '<b>Story 1:</b> Bristol asked Grandpa to help with the hard puzzle.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Bristol asked Grandpa to help with the stuck lid.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Jay could not reach the shelf. He asked Mom for a hand.", "Rose gave Mae a turn on her bike.", "Nate told his dad he lost the leash."], ["Kate could not reach the shelf. She asked her mom for a hand.", "Mia gave Jade a turn on her bike.", "June told her dad she lost the leash."])
f.setv(p+'.why', 'Bristol and Jay both <b>asked for help</b>.', 'Bristol and Kate both <b>asked for help</b>.')
p = P+'[6]'
print(f.tree(p, [(r'\bZoe\b', 'June')]))
b4(P+'[7]', 'I asked for help, ____ Grandpa came.', 'I asked for help, ____ Grandpa came.',
   'I asked. That is why he came. <b>So</b> tells what happened next.', 'I asked. That is why he came. <b>So</b> shows why.')
print(f.tree(P+'[8]', [(r'\bDean\b', 'Jade'), (r'\bMae\b', 'Mia')]))
f.setv(P+'[9].q', JOINQ+'The puzzle was hard, ____ we did it.', JOINQ+'The lid was stuck, ____ we got it off.')
f.setv(P+'[9].why', 'It was hard. You may think we could not do it. We did! <b>But</b> shows the change.', 'It was stuck. You may think we could not get it off. We did! <b>But</b> shows the change.')
f.rep(P+'[11].q', 'I ____ one inch each year.', 'My dog will ____ big.')

# ---------- Packet ----------
d = 'packet.pages[0][0]'
f.rep(d+'.directions', "Jay hit a ball into Grandpa's yard. It broke a pot. Jay ran to tell Grandpa.", "Bristol hit a ball into Grandpa's yard. It broke a pot. Bristol ran to tell Grandpa.")
f.rep('teacher.packet_key[1].answer', 'Jay ran to tell Grandpa.', 'Bristol ran to tell Grandpa.')
d = 'packet.pages[0][1]'
f.setv(d+'.title', 'Part 2: The Tall Tower', 'Part 2: The Tall Stack')
f.rep(d+'.directions', '<b>The Tall Tower</b><br>Rose made a block tower. It fell down. She made it one more time. It fell down. The third time, it stood tall.', '<b>The Tall Stack</b><br>Mia made a stack of blocks. It fell. She made it one more time. It fell. The next time, it stood tall.')
f.rep('teacher.packet_key[3].answer', 'The third time, it stood tall.', 'The next time, it stood tall.')
d = 'packet.pages[1][0]'
f.rep(d+'.directions', '<b>The Tall Tower</b>', '<b>The Tall Stack</b>')
f.setv(d+'.items[0].text', '5. Nate fell off his board. He got back on. ________________', '5. Dad fell off his bike. He got back on. ________________')
f.setv(d+'.items[1].text', '6. Kate told Mom she spilled the juice. ________________', '6. Kate told Mom she spilled the milk. ________________')
f.setv(d+'.items[2].text', '7. Gail could not whistle. She tried each day. ________________', '7. June could not jump rope. She tried each day. ________________')
f.setv('teacher.packet_key[4].answer', 'The Tall Tower (keep trying)', 'The Tall Stack (keep trying)')
f.setv('teacher.packet_key[6].answer', 'The Tall Tower (keep trying)', 'The Tall Stack (keep trying)')

# ---------- Class lesson (Zoom): names, towel -> rag ----------
p = T+'[3].items[0]'
f.setv(p+'.q', 'Cam was wet, ____ I got a towel.', 'Cam was wet, ____ I got a rag.')
f.setv(p+'.why', 'Cam was wet. That is why I got a towel. <b>So</b> tells what happened next.', 'Cam was wet. That is why I got a rag. <b>So</b> tells what happened next.')
f.setv(p+'.no', ["It can work, but one word shows that the towel came next because Cam was wet.", "But shows a change. A towel for a wet dog is no surprise.", None], ["It can work, but one word shows that the rag came next because Cam was wet.", "But shows a change. A rag for a wet dog is no surprise.", None])
f.rep(T+'[8].steps[0].text', 'Rose fell three times.', 'Mia fell three times.')
p = T+'[9].items[0]'
f.setv(p+'.q', '<b>Story 1:</b> Mae fell off the swing. She got back on and tried one more time.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Jade fell off the swing. She got back on and tried one more time.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Dean gave June half of his snack.", "Jay missed the ball ten times. He kept at it and got a hit.", "Gail told her dad she broke the lamp."], ["Dad gave June half of his snack.", "Grandpa missed the ball ten times. He kept at it and got a hit.", "Kate told her dad she broke the lamp."])
f.setv(p+'.why', 'Mae and Jay both <b>kept trying</b>.', 'Jade and Grandpa both <b>kept trying</b>.')
f.setv(p+'.no', ["That story is about sharing. Mae did not share.", None, "That story is about the truth. Mae's story is about trying."], ["That story is about sharing. Jade did not share.", None, "That story is about the truth. Jade's story is about trying."])
p = T+'[9].items[1]'
f.setv(p+'.q', '<b>Story 1:</b> Zoe told her mom, "I broke the cup. It was me."<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Mia told her mom, "I lost your key. It was me."<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Nate said, \"I left the gate open. I am sorry.\"", "Rose let Kate ride her bike.", "June waited a week for her seeds to grow."], ["Dad said, \"I left the gate open. I am sorry.\"", "Jade let Kate ride her bike.", "June waited a week for her seeds to grow."])
f.setv(p+'.why', 'Zoe and Nate both <b>told the truth</b>.', 'Mia and Dad both <b>told the truth</b>.')
f.setv(p+'.no', [None, "That story is about sharing. Zoe told the truth.", "That story is about waiting. Zoe told the truth."], [None, "That story is about sharing. Mia told the truth.", "That story is about waiting. Mia told the truth."])
p = T+'[9].items[2]'
f.setv(p+'.q', '<b>Story 1:</b> Jade let Dean use her paint. They made a big sign.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Jade let Mia use her paint. They made a big sign.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Kate tried to tie her shoes nine times.", "Mae told the truth about the mud.", "Jay gave Rose a turn on his swing."], ["Kate tried to tie her shoes nine times.", "June told the truth about the mud.", "Grandpa let Bristol fish with his pole."])
f.setv(p+'.why', 'Jade and Jay both <b>shared</b>.', 'Jade and Grandpa both <b>shared</b>.')
f.rep(T+'[9].notes.listen', 'Jay (keep trying); Nate (tell the truth); Jay and Rose on the swing (sharing is fun).', 'Grandpa and the ball (keep trying); Dad (tell the truth); Grandpa and his pole (sharing is fun).')
n = T+'[10].notes.do'
f.rep(n, '(a) Dean spilled paint on the porch. He told Grandpa right away.', '(a) Dad spilled paint on the porch. He told Grandpa right away.')
f.rep(n, '(b) June could not whistle. She tried each day for a week. Then she did it.', '(b) June could not skate. She tried each day for a week. Then she did it.')
f.rep(n, '(c) Mae gave half of her clay to Nate.', '(c) Jade gave half of her clay to Bristol.')
f.rep(n, '(e) Jay was mad that his loose tooth would not come out. Mom said,', '(e) Mia was mad that her loose tooth would not come out. Her mom said,')
p = T+'[11].items'
f.setv(p+'[0]', {"text": "Gail fell off the bar. She got back up.", "b": 0, "why": "She got back up. Keep trying.", "hint": "What did Gail do after she fell?"},
       {"text": "Jade fell off the bar. She got back up.", "b": 0, "why": "She got back up. Keep trying.", "hint": "What did Jade do after she fell?"})
f.setv(p+'[1]', {"text": "Dean gave Mae half of his chips.", "b": 1, "why": "He gave her half. Sharing is fun.", "hint": "What did Dean do with his chips?"},
       {"text": "Dad gave Mia half of his plums.", "b": 1, "why": "He gave her half. Sharing is fun.", "hint": "What did Dad do with his plums?"})
f.setv(p+'[2]', {"text": "Jay said, \"I did it. I spilled the milk.\"", "b": 2, "why": "He said he did it. Tell the truth.", "hint": "Did Jay hide it or tell?"},
       {"text": "Grandpa said, \"I did it. I spilled the milk.\"", "b": 2, "why": "He said he did it. Tell the truth.", "hint": "Did Grandpa hide it or tell?"})
f.setv(p+'[3]', {"text": "Rose let June play with her doll.", "b": 1, "why": "She let June play. Sharing is fun.", "hint": "What did Rose do with her doll?"},
       {"text": "June let Bristol play with her doll.", "b": 1, "why": "She let Bristol play. Sharing is fun.", "hint": "What did June do with her doll?"})
f.setv(p+'[4]', {"text": "Nate missed the hoop. He shot again and again.", "b": 0, "why": "He shot again and again. Keep trying.", "hint": "What did Nate do after he missed?"},
       {"text": "Mia missed the hoop. She shot again and again.", "b": 0, "why": "She shot again and again. Keep trying.", "hint": "What did Mia do after she missed?"})
f.rep(T+'[11].notes.ask', "as Gail's?", "as Jade's?")
f.rep(T+'[11].notes.listen', "Keep trying: Gail, Nate. Sharing: Dean, Rose. Truth: Jay, Kate. She names Nate's story as the match for Gail's.", "Keep trying: Jade, Mia. Sharing: Dad, June. Truth: Grandpa, Kate. She names Mia's story as the match for Jade's.")
p = T+'[14].items[0]'
print(f.tree(p, [(r'\bGail\b', 'June')]))
p = T+'[14].items[1]'
f.setv(p+'.q', '<b>Story 1:</b> Rose fell off her bike. She got back on.<br><b>Story 2:</b> Nate tied his shoes after ten tries.<br>Is the lesson the same? Say <b>same</b> or <b>not the same</b>. ____', '<b>Story 1:</b> Mia fell off her bike. She got back on.<br><b>Story 2:</b> Jade tied her shoes after ten tries.<br>Is the lesson the same? Say <b>same</b> or <b>not the same</b>. ____')
f.setv(p+'.why', 'Rose and Nate both kept trying. The lesson is the <b>same</b>.', 'Mia and Jade both kept trying. The lesson is the <b>same</b>.')
f.setv(p+'.no', 'What did Rose do? What did Nate do?', 'What did Mia do? What did Jade do?')
f.save()
