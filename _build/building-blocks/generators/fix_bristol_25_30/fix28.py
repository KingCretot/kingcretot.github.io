from lib import F
f = F(28)
S = 'slides[10].sets'
P = 'practice.questions'

# ---------- friends line (once per lesson) ----------
f.setv('slides[0].text', 'You found the lesson of a story with Jonathan. Now do it on your own! 💡',
       'You found the lesson of a story with Jonathan. Now do it on your own! 💡<br>Jade, Mia, June and Kate are Bristol\'s friends. They are in the stories.')

# ---------- topic size: one or two words ----------
print(f.tree('', [(r'A topic is one word\.', 'A topic is one or two words.')]))
f.setv('slides[1].steps[1].text', 'A <b>topic</b> is one word: <b>sharing</b>.', 'A <b>topic</b> is one or two words: <b>sharing</b>.')
f.setv('teach.slides[9].steps[0].text', 'A <b>topic</b> is just <b>one word</b>: sharing.', 'A <b>topic</b> is just <b>one or two words</b>: sharing.')
f.setv('teach.slides[9].tip', 'One word? It is a topic. A whole sentence that teaches? It is a lesson.', 'One or two words? It is a topic. A whole sentence that teaches? It is a lesson.')
f.rep('teach.slides[9].notes.listen', 'A topic is one word;', 'A topic is one or two words;')
f.rep('teach.slides[15].notes.listen', 'A topic is one word;', 'A topic is one or two words;')
f.rep('teacher.objective', '(one word, like sharing)', '(one or two words, like sharing)')
p = S+'[1][6]'
f.setv(p+'.q', 'A topic is just one ____. Type <b>word</b> or <b>sentence</b>.', 'A topic is short. It is just one or two ____. Type <b>words</b> or <b>sentences</b>.')
f.setv(p+'.answers', ["word", "one word"], ["words", "word", "one or two words"])
f.setv(p+'.why', 'A topic is one <b>word</b>, like sharing.', 'A topic is one or two <b>words</b>, like sharing.')

# ---------- spelling tip, road / rode ----------
f.setv('teach.slides[2].tip', '<b>oa</b> goes in the middle. <b>ow</b> goes at the end. You will spell these six words on Tuesday.',
       'In these six words, <b>oa</b> is in the middle and <b>ow</b> is at the end. You will spell these six words on Tuesday.')
f.setv('teach.slides[2].steps[1].text', '🛣️ <b>road</b>: <b>oa</b> in the middle. A car goes on a road.',
       '🛣️ <b>road</b>: <b>oa</b> in the middle. A car goes on it. (Not <b>rode</b>, as in <i>she rode a bike</i>.)')
f.rep('teacher.watch[4]', 'oa goes in the middle, ow goes at the end. <i>rode</i> (Rose rode home) and <i>road</i>', 'In these six words oa is in the middle and ow is at the end. <i>rode</i> (she rode a bike) and <i>road</i>')
f.rep(S+'[0][7].q', 'We rode in a ____ on the lake.', 'We went out in a ____ on the lake.')

# ---------- "Last week" ----------
f.rep('teach.slides[0].notes.say', 'Last week you learned who is telling a story. This week you find what the character learns.', 'In the last three lessons you learned who is telling a story. Now you find what the character learns.')
f.rep('teacher.plan[0].do', 'Last week: who is telling the story. This week: what the character learns.', 'In the last three lessons: who is telling the story. Now: what the character learns.')
f.rep('teach.slides[6].notes.do', 'spend 5 minutes on that skill with one short story on the whiteboard,', 'spend 5 minutes on that skill with one short story on the whiteboard (who tells it, the clue words, then she switches the teller),')

# ---------- tasks ----------
f.setv('tasks[6]', 'Lesson 29 is <b>Monday, on Zoom</b>. Keep your card envelope and your book next to you.', 'Lesson 29 is <b>Monday, on Zoom</b>. Keep your card envelope, paper, a pencil and your book next to you.')

# ---------- The Bike: Rose -> Mia, no "rode" ----------
f.setv('slides[5].visual.text', '<b>🚲 The Bike</b><br>Rose got a new bike. She fell on the road. She fell three times. But she got back on each time. By noon, Rose rode all the way home.',
       '<b>🚲 The Bike</b><br>Mia got a new bike. She fell on the road. She fell three times. But she got back on each time. By noon, Mia biked all the way home.')
f.rep('slides[5].items[0].q', 'What did Rose', 'What did Mia')
f.setv('slides[5].items[1].why', 'Rose fell, but she got back on. The topic is <b>trying</b>.', 'Mia fell, but she got back on. The topic is <b>trying</b>.')
f.rep('slides[5].items[2].q', 'What did Rose', 'What did Mia')
f.setv('slides[5].items[2].why', 'She got back on each time, and by noon she rode home. <b>Keep trying, and you will get it.</b>', 'She got back on each time, and by noon she biked home. <b>Keep trying, and you will get it.</b>')
f.setv('slides[5].items[2].no', ["The story does not say that. What did Rose learn?", "No one shares in this story. What did Rose do each time she fell?", None],
       ["The story does not say that. What did Mia learn?", "No one shares in this story. What did Mia do each time she fell?", None])

# ---------- The Blue Bowl -> The Blue Cup: Jay -> Kate ----------
f.setv('slides[6].title', 'The Blue Bowl', 'The Blue Cup')
f.setv('slides[6].visual.text', "<b>🥣 The Blue Bowl</b><br>Jay broke his mom's blue bowl. He hid it in the trash. He felt bad all day. Then he told his mom the truth. She gave him a hug. Jay felt much better.",
       "<b>☕ The Blue Cup</b><br>Kate broke her mom's blue cup. She hid it in the trash. She felt bad all day. Then she told her mom the truth. Her mom gave her a hug. Kate felt much better.")
p = 'slides[6].items[0]'
f.setv(p+'.q', 'How did Jay feel when he hid the bowl? He felt ____.', 'How did Kate feel when she hid the cup? She felt ____.')
f.setv(p+'.why', 'The story says: He felt <b>bad</b> all day.', 'The story says: She felt <b>bad</b> all day.')
f.setv(p+'.no', 'Read the sentence that comes after he hid it.', 'Read the sentence that comes after she hid it.')
p = 'slides[6].items[1]'
f.setv(p+'.q', 'What <b>happened</b> when Jay told the truth?', 'What <b>happened</b> when Kate told the truth?')
f.setv(p+'.choices', ["His mom got a new bowl.", "His mom gave him a hug.", "He hid the bowl."], ["Her mom got a new cup.", "Her mom gave her a hug.", "She hid the cup."])
f.setv(p+'.why', 'The story says: She gave him a hug.', 'The story says: Her mom gave her a hug.')
f.setv(p+'.no', ["The story does not say that. Read the end again.", None, "He hid it before he told the truth. What happened after?"],
       ["The story does not say that. Read the end again.", None, "She hid it before she told the truth. What happened after?"])
p = 'slides[6].items[2]'
f.setv(p+'.q', 'What did Jay <b>learn</b>?', 'What did Kate <b>learn</b>?')
f.setv(p+'.choices', ["Tell the truth, and you will feel better.", "Bowls can break.", "Keep trying, and you will get it."], ["Tell the truth, and you will feel better.", "Cups can break.", "Keep trying, and you will get it."])
f.setv(p+'.why', 'He felt bad when he hid it. He felt better when he told the truth.', 'She felt bad when she hid it. She felt better when she told the truth.')
f.setv(p+'.no', [None, "That is true, but it is not what Jay learned.", "Jay did not keep trying. What did he tell his mom?"],
       [None, "That is true, but it is not what Kate learned.", "Kate did not keep trying. What did she tell her mom?"])

# ---------- note from Dad: avoid "down" ----------
v = 'slides[8]'
f.rep(v+'.visual.text', 'Cam got out and ran down the road!', 'Cam got out and ran up the road!')
f.rep(v+'.visual.text', 'Next time I will slow down and check the gate.', 'Next time I will go slow and check the gate.')
f.setv(v+'.items[0].choices[2]', 'Cam got out and ran down the road!', 'Cam got out and ran up the road!')
f.setv(v+'.items[1].choices[2]', 'Next time I will slow down and check the gate.', 'Next time I will go slow and check the gate.')
f.setv(v+'.items[1].why', '<b>Next time</b> tells what he learned: slow down and check.', '<b>Next time</b> tells what he learned: go slow and check.')

# ---------- check sets: fresh topic / lesson cards ----------
p = S+'[0][0]'
f.rep(p+'.q', '<b>kindness</b>', '<b>caring</b>'); f.rep(p+'.why', '<b>kindness</b>', '<b>caring</b>')
p = S+'[1][0]'
f.rep(p+'.q', '<b>Keep trying, and you will get it.</b>', '<b>Look before you cross.</b>'); f.rep(p+'.why', '<b>Keep trying, and you will get it.</b>', '<b>Look before you cross.</b>')
p = S+'[2][0]'
f.rep(p+'.q', '<b>helping</b>', '<b>teamwork</b>'); f.rep(p+'.why', '<b>helping</b>', '<b>teamwork</b>')
p = P+'[5]'
f.rep(p+'.q', '<b>friends</b>', '<b>trust</b>'); f.rep(p+'.why', '<b>friends</b>', '<b>trust</b>')

# ---------- Mud on the Rug: Dean -> Jade ----------
MUD_OLD = "<b>Mud on the Rug</b><br>Dean got mud on the rug. He said his dog did it. His dog had to go out in the rain. Dean felt bad. He told his dad the truth. Then Dean cleaned the rug."
MUD_NEW = "<b>Mud on the Rug</b><br>Jade got mud on the rug. She said her dog did it. Her dog had to go out in the rain. Jade felt bad. She told her dad the truth. Then Jade cleaned the rug."
for i in (4, 5): f.setv(S+'[0][%d].visual.text' % i, MUD_OLD, MUD_NEW)
p = S+'[0][4]'
f.setv(p+'.q', 'Which sentence <b>proves</b> that Dean did the right thing in the end?', 'Which sentence <b>proves</b> that Jade did the right thing in the end?')
f.setv(p+'.choices', ["Dean got mud on the rug.", "He said his dog did it.", "He told his dad the truth."], ["Jade got mud on the rug.", "She said her dog did it.", "She told her dad the truth."])
f.setv(p+'.why', 'In the end, Dean <b>told the truth</b>. That was the right thing.', 'In the end, Jade <b>told the truth</b>. That was the right thing.')
f.setv(p+'.no', ["That is the mistake at the start. Look at the end.", "That was a fib. Look for what he did to fix it.", None], ["That is the mistake at the start. Look at the end.", "That was a fib. Look for what she did to fix it.", None])
p = S+'[0][5]'
f.setv(p+'.why', 'Dean felt bad about the fib. Then he told the truth. <b>Tell the truth, even when it is hard.</b>', 'Jade felt bad about the fib. Then she told the truth. <b>Tell the truth, even when it is hard.</b>')
f.setv(p+'.no', [None, "The story does not teach that. What did Dean learn?", "No one keeps trying in this story. What did Dean do at the end?"], [None, "The story does not teach that. What did Jade learn?", "No one keeps trying in this story. What did Jade do at the end?"])

# ---------- The Jump Rope: Mae -> June, simpler words ----------
JR_OLD = "<b>The Jump Rope</b><br>Mae could not jump rope. She tripped a lot. She did not quit. She tried each day after school. At last, Mae could jump ten times in a row."
JR_NEW = "<b>The Jump Rope</b><br>June could not jump rope. She missed a lot. She did not quit. She tried each day. At last, June could jump ten times in a row."
for i in (2, 3): f.setv(S+'[1][%d].visual.text' % i, JR_OLD, JR_NEW)
p = S+'[1][2]'
f.setv(p+'.q', 'What did Mae <b>learn</b>?', 'What did June <b>learn</b>?')
f.setv(p+'.choices', ["Jump ropes are long.", "Mae tripped a lot.", "If you keep trying, you can do it."], ["Jump ropes are long.", "June missed a lot.", "If you keep trying, you can do it."])
f.setv(p+'.why', 'Mae did not quit. At last she could jump ten times. <b>If you keep trying, you can do it.</b>', 'June did not quit. At last she could jump ten times. <b>If you keep trying, you can do it.</b>')
f.setv(p+'.no', ["The story does not say that. What did Mae learn?", "That is a thing that happened. What did Mae learn from it?", None], ["The story does not say that. What did June learn?", "That is a thing that happened. What did June learn from it?", None])
f.setv(S+'[1][3].why', 'Mae did not quit. The topic is <b>trying</b>.', 'June did not quit. The topic is <b>trying</b>.')

# ---------- The Last Plum: Jay, Gail -> Kate, Mia ; move the key off position 0 ----------
LP_OLD = "<b>The Last Plum</b><br>Jay had the last plum. Gail had no snack. Jay cut the plum in half. They ate and talked on the steps. Jay had more fun with a friend."
LP_NEW = "<b>The Last Plum</b><br>Kate had the last plum. Mia had no snack. Kate cut the plum in half. They ate and talked on the steps. Kate had more fun with a friend."
for i in (4, 5): f.setv(S+'[1][%d].visual.text' % i, LP_OLD, LP_NEW)
p = S+'[1][4]'
f.setv(p+'.q', 'Which sentence <b>proves</b> that Jay shared?', 'Which sentence <b>proves</b> that Kate shared?')
f.setv(p+'.choices', ["Jay had the last plum.", "Jay cut the plum in half.", "Gail had no snack."], ["Kate had the last plum.", "Kate cut the plum in half.", "Mia had no snack."])
f.setv(p+'.why', 'He cut it <b>in half</b> so Gail could have some. That is sharing.', 'She cut it <b>in half</b> so Mia could have some. That is sharing.')
f.setv(p+'.no', ["That tells what Jay had. It does not show sharing.", None, "That tells about Gail. What did Jay do about it?"], ["That tells what Kate had. It does not show sharing.", None, "That tells about Mia. What did Kate do about it?"])
p = S+'[1][5]'
assert f.get(p+'.a') == 0
f.setv(p+'.choices', ["Sharing makes things more fun.", "Plums are sweet.", "Tell the truth, even when it is hard."], ["Plums are sweet.", "Tell the truth, even when it is hard.", "Sharing makes things more fun."])
f.put(p+'.a', 2)
f.setv(p+'.why', 'Jay shared, and he had more fun. <b>Sharing makes things more fun.</b>', 'Kate shared, and she had more fun. <b>Sharing makes things more fun.</b>')
f.setv(p+'.no', [None, "The story does not teach that. What did Jay learn?", "No one fibs in this story. What did Jay do?"], ["The story does not teach that. What did Kate learn?", "No one fibs in this story. What did Kate do?", None])

# ---------- The Lost Coat: Zoe -> Mia ----------
print(f.tree(S+'[2][2]', [(r'\bZoe\b', 'Mia')]), f.tree(S+'[2][3]', [(r'\bZoe\b', 'Mia')]))

# ---------- Nate's Shoes -> Jade's Shoes, no "own"; move the key off position 0 ----------
NS_OLD = "<b>Nate's Shoes</b><br>Nate could not tie his shoes. The laces fell out each time. He tried at home each night. He tried in the car. One day, Nate tied both shoes all on his own."
NS_NEW = "<b>Jade's Shoes</b><br>Jade could not tie her shoes. The laces fell out each time. She tried at home each night. She tried in the car. One day, Jade tied both shoes with no help."
for i in (4, 5): f.setv(S+'[2][%d].visual.text' % i, NS_OLD, NS_NEW)
p = S+'[2][4]'
f.setv(p+'.q', 'Which sentence <b>proves</b> that Nate did not give up?', 'Which sentence <b>proves</b> that Jade did not give up?')
f.setv(p+'.choices', ["Nate could not tie his shoes.", "The laces fell out each time.", "He tried at home each night."], ["Jade could not tie her shoes.", "The laces fell out each time.", "She tried at home each night."])
f.setv(p+'.why', 'He <b>tried each night</b>. He kept going.', 'She <b>tried each night</b>. She kept going.')
f.setv(p+'.no', ["That is the problem at the start. What did he do about it?", "That tells what went wrong. What did Nate do about it?", None], ["That is the problem at the start. What did she do about it?", "That tells what went wrong. What did Jade do about it?", None])
p = S+'[2][5]'
assert f.get(p+'.a') == 0
f.setv(p+'.q', "What is the <b>lesson</b> of <b>Nate's Shoes</b>?", "What is the <b>lesson</b> of <b>Jade's Shoes</b>?")
f.setv(p+'.choices', ["Do not quit, and you can do hard things.", "Shoes have laces.", "Take turns with your friends."], ["Shoes have laces.", "Do not quit, and you can do hard things.", "Take turns with your friends."])
f.put(p+'.a', 1)
f.setv(p+'.why', 'Nate tried each night, and then he did it. <b>Do not quit, and you can do hard things.</b>', 'Jade tried each night, and then she did it. <b>Do not quit, and you can do hard things.</b>')
f.setv(p+'.no', [None, "That is true, but it is not a lesson.", "No one takes turns in this story. What did Nate do each night?"], ["That is true, but it is not a lesson.", None, "No one takes turns in this story. What did Jade do each night?"])

# ---------- Practice: Wait for the Cake: Rose -> Bristol (it is her Grandma) ----------
for i in (2, 3, 4):
    print(f.tree(P+'[%d]' % i, [(r'\bRose\b', 'Bristol')]))

# ---------- B4 ----------
p = P+'[11]'
f.setv(p+'.q', 'Join them. Type <b>and</b>, <b>but</b> or <b>so</b>.<br>I was cold, ____ I got my coat.', 'Which word shows <b>why</b> it happened? Type <b>and</b>, <b>but</b> or <b>so</b>.<br>I was cold, ____ I got my coat.')
f.setv(p+'.why', 'Being cold is why I got my coat. <b>So</b> tells what happened next.', 'Being cold is why I got my coat. <b>So</b> shows why.')
f.setv(p+'.no', 'Which word tells what happened next?', 'And can work, but one word shows why. Which one?')

# ---------- Packet ----------
d = 'packet.pages[0][1]'
f.rep(d+'.directions', 'what did he do, what happened, what did he learn?', 'what did she do, what happened, what did she learn?')
f.rep(d+'.directions', "<b>Dean's Bike</b><br>Dean left his bike out in the rain. The next day, it had rust on it. Dean felt sad. Now he puts his bike away each night.", "<b>June's Bike</b><br>June left her bike out in the rain. The next day, it had rust on it. June felt sad. Now she puts her bike away each night.")
f.setv(d+'.items[0].text', '5. What did Dean do?', '5. What did June do?')
f.setv(d+'.items[2].text', '7. What did Dean learn?', '7. What did June learn?')
f.setv('teacher.packet_key[4].answer', 'He left his bike out in the rain.', 'She left her bike out in the rain.')
# word bank: add slow (no new line on the page)
f.setv('packet.pages[1][0].items[0].words', ["boat", "road", "soap", "grow", "show"], ["boat", "road", "soap", "grow", "show", "slow"])
f.setv('packet.pages[1][0].directions', 'Write a word from the word bank. Use each word one time.', 'Write a word from the word bank. One word is left over.')
# join pair that is not answered in Lesson 29 class
f.setv('packet.pages[1][1].items[0].text', '13. Cam was wet. I got a towel. <b>[so]</b>', '13. The sun was hot. I sat in the shade. <b>[so]</b>')
f.setv('teacher.packet_key[12].answer', 'Cam was wet, so I got a towel.', 'The sun was hot, so I sat in the shade.')
# item 15: print the story with it; one writing line fewer so the page is not longer
d = 'packet.pages[1][2]'
f.setv(d+'.directions', 'Think of <b>The Toy Boat</b>. Write a whole sentence.', '<b>The Toy Boat:</b> Bristol played with her boat alone. It was not much fun. Then she gave Jade a turn. They laughed and laughed.')
f.setv(d+'.items[0]', {"type": "write", "text": "15. What did Bristol learn about sharing?", "lines": 2}, {"type": "write", "text": "15. What did Bristol learn about sharing? Write a whole sentence.", "lines": 1})

# ---------- class quick check: Mae -> Mia ----------
print(f.tree('teach.slides[14].items[1]', [(r'\bMae\b', 'Mia')]))
f.save()
