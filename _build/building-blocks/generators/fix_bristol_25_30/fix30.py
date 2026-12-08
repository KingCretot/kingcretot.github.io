from lib import F
f = F(30)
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

# ---------- friends line, topic size ----------
f.setv('slides[0].text', 'You wrote lessons in your own words with Jonathan. Now prove it on your own! 🏆',
       'You wrote lessons in your own words with Jonathan. Now prove it on your own! 🏆<br>Jade, Mia, June and Kate are Bristol\'s friends. They are in the stories.')
f.setv('slides[1].steps[1].text', 'Name the <b>topic</b> in one word.', 'Name the <b>topic</b> in one or two words.')
f.setv(T+'[5].steps[1].text', '2. Name the <b>topic</b> in one word: <b>truth</b>.', '2. Name the <b>topic</b> in one or two words: <b>truth</b>.')

# ---------- small wording fixes ----------
f.setv('slides[3].items[3].q', '🐢 Not fast. The next time, Bristol went ____.', '🐢 The old truck is not fast. It is ____.')
f.setv('slides[3].items[1].q', '🛣️ River ran down the ____ to get the cat.', '🛣️ River ran up the ____ to get the cat.')
f.setv('slides[4].items[1].q', 'Which one makes <b>sense</b>?', 'Which one is <b>right</b>?')

# ---------- The Lunch Box: Zoe -> Mia ----------
print(f.tree('slides[6]', [(r'\bZoe\b', 'Mia')]))
f.setv('slides[6].items[2].q', 'Which one is the <b>best lesson</b>: a whole sentence for all of us?', 'Pick the <b>best lesson</b>.')

# ---------- Catch Grandpa's mistakes: Dean, Mae -> Jade, Kate ----------
p = 'slides[7].items[0]'
f.setv(p+'.q', '<i>Dean yelled at Mae. Mae cried. Dean said he was sorry. They were friends again.</i><br>Grandpa says the lesson is: <b>Mae cried.</b> What is wrong?',
       '<i>Jade yelled at Kate. Kate cried. Jade said she was sorry. They were friends again.</i><br>Grandpa says the lesson is: <b>Kate cried.</b> What is wrong?')
f.setv(p+'.why', '<b>Mae cried</b> is true, but it does not teach us a thing.', '<b>Kate cried</b> is true, but it does not teach us a thing.')
f.setv(p+'.no[2]', 'It is not too long. Is it what Dean learned?', 'It is not too long. Is it what Jade learned?')
p = 'slides[7].items[1]'
f.setv(p+'.choices[2]', 'Dean yelled.', 'Jade yelled.')
f.setv(p+'.no[2]', 'That is a small part of the story. What did Dean learn?', 'That is a small part of the story. What did Jade learn?')

# ---------- Text from Grandma: no bread / timer ----------
p = 'slides[8]'
f.setv(p+'.visual.text', '<b>📱 From Grandma</b><br>I made bread today. I took it out too soon. It was soft and wet in the middle! I had to bake it some more. Next time I will wait for the timer.',
       '<b>📱 From Grandma</b><br>I made a pie today. I took it out too soon. It was soft and wet in the middle! I had to bake it some more. Next time I will wait a bit more.')
f.setv(p+'.items[0].choices', ["I made bread today.", "I took it out too soon.", "I had to bake it some more."], ["I made a pie today.", "I took it out too soon.", "I had to bake it some more."])
f.setv(p+'.items[1].choices', ["Next time I will wait for the timer.", "It was soft and wet in the middle!", "I made bread today."], ["Next time I will wait a bit more.", "It was soft and wet in the middle!", "I made a pie today."])

# ---------- Set 1: The Green Plum (Mae -> Mia), The Ball Game (Jay -> Kate, simpler) ----------
for i in (0, 1, 2): print(f.tree(S+'[0][%d]' % i, [(r'\bMae\b', 'Mia')]))
f.setv(S+'[0][1].no[0]', 'That is what Dad told her to do. Which sentence shows it worked?', 'That is what her dad told her to do. Which sentence shows it worked?')
BG_OLD = '<b>The Ball Game</b><br>Jay could not hit the ball. He missed nine times. He kept his eye on the ball and swung one more time. Smack! The ball went far.'
BG_NEW = '<b>The Ball Game</b><br>Kate could not hit the ball. She missed nine times. She did not quit. She took one more swing. Smack! The ball went far.'
for i in (3, 4): f.setv(S+'[0][%d].visual.text' % i, BG_OLD, BG_NEW)
f.setv(S+'[0][3].why', 'Jay missed nine times and swung one more time. The topic is <b>trying</b>.', 'Kate missed nine times and took one more swing. The topic is <b>trying</b>.')
p = S+'[0][4]'
f.setv(p+'.q', 'Which one is the <b>best lesson</b> for <b>The Ball Game</b>: a whole sentence for all of us?', 'Pick the <b>best lesson</b> for <b>The Ball Game</b>.')
f.setv(p+'.choices[1]', 'Jay missed nine times.', 'Kate missed nine times.')
p = S+'[0][5]'
f.setv(p+'.q', JOINQ+'Jay missed nine times, ____ he did not quit.', JOINQ+'Kate missed nine times, ____ she got a hit in the end.')
f.setv(p+'.why', 'He missed a lot. You may think he would quit. He did not! <b>But</b> shows the change.', 'She missed a lot. You may think she would not get a hit. She did! <b>But</b> shows the change.')

# ---------- Set 2: The Wet Book (Rose -> Jade), Two Buns (Dean -> Kate) ----------
for i in (0, 1, 2): print(f.tree(S+'[1][%d]' % i, [(r'\bRose\b', 'Jade')]))
TB_OLD = '<b>Two Buns</b><br>June had two buns. Dean had no lunch. June gave him one. Dean smiled. They sat and ate in the shade.'
TB_NEW = '<b>Two Buns</b><br>June had two buns. Kate had no lunch. June gave her one. Kate smiled. They sat and ate in the shade.'
for i in (3, 4): f.setv(S+'[1][%d].visual.text' % i, TB_OLD, TB_NEW)
f.setv(S+'[1][3].why', 'June gave Dean one of her buns. The topic is <b>sharing</b>.', 'June gave Kate one of her buns. The topic is <b>sharing</b>.')
f.setv(S+'[1][4].q', 'Which one is the <b>best lesson</b> for <b>Two Buns</b>: a whole sentence for all of us?', 'Pick the <b>best lesson</b> for <b>Two Buns</b>.')
f.rep(S+'[1][5].q', 'Dean ate one bun.', 'Kate ate one bun.')

# ---------- Set 3: At the Pool (Nate -> Mia, simpler), The Cup -> The Plate (Gail -> Jade) ----------
AP_OLD = '<b>At the Pool</b><br>"Walk!" said Nate\'s mom. Nate ran on the wet deck. He slipped and scraped his knee. It hurt a lot. Now Nate walks at the pool.'
AP_NEW = '<b>At the Pool</b><br>"Walk!" said Mia\'s mom. Mia ran on the wet deck. She slipped and cut her leg. It hurt a lot. Now Mia walks at the pool.'
for i in (0, 1, 2): f.setv(S+'[2][%d].visual.text' % i, AP_OLD, AP_NEW)
p = S+'[2][0]'
f.setv(p+'.q', 'In <b>At the Pool</b>, what <b>happened</b> when Nate ran?', 'In <b>At the Pool</b>, what <b>happened</b> when Mia ran?')
f.setv(p+'.choices', ["He won a race.", "His mom ran too.", "He slipped and scraped his knee."], ["She won a race.", "Her mom ran too.", "She slipped and cut her leg."])
f.setv(p+'.why', 'He ran on the wet deck, and he <b>slipped</b>.', 'She ran on the wet deck, and she <b>slipped</b>.')
f.setv(p+'.no', ["There is no race in the story. What happened on the wet deck?", "The story does not say that. What happened to Nate?", None], ["There is no race in the story. What happened on the wet deck?", "The story does not say that. What happened to Mia?", None])
p = S+'[2][1]'
f.setv(p+'.q', 'Nate learned his lesson. Which sentence in <b>At the Pool</b> <b>proves</b> it?', 'Mia learned her lesson. Which sentence in <b>At the Pool</b> <b>proves</b> it?')
f.setv(p+'.choices', ["Nate ran on the wet deck.", "Now Nate walks at the pool.", "It hurt a lot."], ["Mia ran on the wet deck.", "Now Mia walks at the pool.", "It hurt a lot."])
f.setv(p+'.why', '<b>Now</b> Nate walks. That shows what he learned.', '<b>Now</b> Mia walks. That shows what she learned.')
f.setv(p+'.no', ["That is the mistake. What does Nate do now?", None, "That tells how it felt. What does Nate do now?"], ["That is the mistake. What does Mia do now?", None, "That tells how it felt. What does Mia do now?"])
# finish-the-lesson item: use a lesson she was taught in class (River's Walk)
p = S+'[2][2]'
f.setv(p+'.q', 'Finish the lesson of <b>At the Pool</b>.<br>Rules keep us ____.', 'Finish the lesson of <b>At the Pool</b>.<br>____ to the people who care for you.')
f.setv(p+'.answers', ["safe"], ["listen"])
f.setv(p+'.why', 'The rule was to walk. Nate ran and got hurt. <b>Rules keep us safe.</b>', 'Her mom said to walk. Mia did not listen, and she got hurt. <b>Listen to the people who care for you.</b>')
f.setv(p+'.no', 'What would the rule have kept Nate from? Getting hurt.', 'Her mom said, "Walk!" What did Mia not do?')
f.setv(p+'.hint', 'It starts with s. It has a magic e. It means not hurt.', 'It starts with l. You do it with your ears.')
PL_OLD = '<b>The Cup</b><br>Gail broke a cup. No one saw. She could hide it. But Gail told her dad. "Thank you for telling me," he said.'
PL_NEW = '<b>The Plate</b><br>Jade broke a plate. No one saw. She could hide it. But Jade told her dad. "Thank you for telling me," he said.'
for i in (3, 4): f.setv(S+'[2][%d].visual.text' % i, PL_OLD, PL_NEW)
f.rep(S+'[2][3].q', '<b>The Cup</b>', '<b>The Plate</b>')
f.setv(S+'[2][3].why', 'Gail told her dad what she did. The topic is <b>truth</b>.', 'Jade told her dad what she did. The topic is <b>truth</b>.')
p = S+'[2][4]'
f.setv(p+'.q', 'Which one is the <b>best lesson</b> for <b>The Cup</b>: a whole sentence for all of us?', 'Pick the <b>best lesson</b> for <b>The Plate</b>.')
f.setv(p+'.choices[1]', 'Gail broke a cup.', 'Jade broke a plate.')
b4(S+'[2][5]', 'The deck was wet, ____ Nate slipped.', 'The deck was wet, ____ Mia slipped.',
   'The deck was wet. That is why he slipped. <b>So</b> tells what happened next.', 'The deck was wet. That is why she slipped. <b>So</b> shows why.')

# ---------- Practice: The Fish (simpler words) ----------
FI_OLD = '<b>🐟 The Fish</b><br>Kate had to feed her fish each day. She forgot for three days. The fish looked weak. Kate felt bad. Now she feeds it when she wakes up.'
FI_NEW = '<b>🐟 The Fish</b><br>Kate had to feed her fish each day. She did not feed it for three days. The fish got thin. Kate felt bad. Now she feeds it when she wakes up.'
for i in (0, 1, 2): f.setv(P+'[%d].visual.text' % i, FI_OLD, FI_NEW)
p = P+'[0]'
f.setv(p+'.q', 'In <b>The Fish</b>, what <b>happened</b> when Kate forgot?', 'In <b>The Fish</b>, what <b>happened</b> when Kate did not feed it?')
f.setv(p+'.choices', ["The fish got big.", "The fish looked weak.", "Kate got a new fish."], ["The fish got big.", "The fish got thin.", "Kate got a new fish."])
f.setv(p+'.why', 'With no food for three days, the fish <b>looked weak</b>.', 'With no food for three days, the fish <b>got thin</b>.')
f.setv(P+'[1].choices[0]', 'She forgot for three days.', 'She did not feed it for three days.')
p = P+'[2]'
f.setv(p+'.answers', ["food", "care", "feeding"], ["food", "care", "feeding", "feed", "to eat"])
f.setv(p+'.why', 'The fish got weak with no food. <b>Pets need food and care each day.</b>', 'The fish got thin with no food. <b>Pets need food and care each day.</b>')
f.setv(p+'.no', 'What did Kate forget to do for three days?', 'What did Kate not do for three days?')
f.setv(p+'.hint', 'Kate forgot to feed it. What does a pet eat?', 'Kate did not feed it. What does a pet eat?')
# The Board -> The Ride (bike), Dean -> Mia
RD_OLD = '<b>🛹 The Board</b><br>Dean had a new board. Jade asked for a ride. Dean said yes. Jade showed him a new trick. Dean was glad he shared.'
RD_NEW = '<b>🚲 The Ride</b><br>Mia had a new bike. Jade asked for a ride. Mia said yes. Jade showed her a new trick. Mia was glad she shared.'
for i in (3, 4, 5): f.setv(P+'[%d].visual.text' % i, RD_OLD, RD_NEW)
f.rep(P+'[3].q', '<b>The Board</b>', '<b>The Ride</b>')
f.setv(P+'[3].why', 'Dean gave Jade a ride on his board. The topic is <b>sharing</b>.', 'Mia gave Jade a ride on her bike. The topic is <b>sharing</b>.')
p = P+'[4]'
f.setv(p+'.q', 'Which one is the <b>best lesson</b> for <b>The Board</b>: a whole sentence for all of us?', 'Pick the <b>best lesson</b> for <b>The Ride</b>.')
f.setv(p+'.choices[1]', 'Dean had a new board.', 'Mia had a new bike.')
f.setv(p+'.why', 'Dean shared, and Jade showed him a trick. It is a whole sentence for all of us.', 'Mia shared, and Jade showed her a trick. It is a whole sentence for all of us.')
p = P+'[5]'
f.setv(p+'.q', 'Sharing was good for Dean too. Which sentence in <b>The Board</b> <b>proves</b> it?', 'Sharing was good for Mia too. Which sentence in <b>The Ride</b> <b>proves</b> it?')
f.setv(p+'.choices', ["Jade asked for a ride.", "Jade showed him a new trick.", "Dean had a new board."], ["Jade asked for a ride.", "Jade showed her a new trick.", "Mia had a new bike."])
f.setv(p+'.why', 'Dean shared, and then Jade <b>showed him a new trick</b>.', 'Mia shared, and then Jade <b>showed her a new trick</b>.')
f.setv(p+'.no', ["That tells what Jade wanted. What did Dean get?", None, "That is the start of the story. What did Dean get when he shared?"], ["That tells what Jade wanted. What did Mia get?", None, "That is the start of the story. What did Mia get when she shared?"])
b4(P+'[8]', 'Kate forgot to feed her fish, ____ it looked weak.', 'Kate did not feed her fish, ____ it got thin.',
   'She forgot. That is why it looked weak. <b>So</b> tells what happened next.', 'She did not feed it. That is why it got thin. <b>So</b> shows why.')
p = P+'[9]'
f.setv(p+'.q', JOINQ+'Dean had one board, ____ he let Jade ride it.', JOINQ+'Mia had one bike, ____ she let Jade ride it.')
f.setv(p+'.why', 'He had just one. You may think he would keep it. He shared! <b>But</b> shows the change.', 'She had just one. You may think she would keep it. She shared! <b>But</b> shows the change.')
f.rep(P+'[10].q', 'Jade will ____ Dean a new trick.', 'Jade will ____ Mia a new trick.')
f.rep(P+'[11].q', 'Zoe had to scrub', 'Mia had to scrub')

# ---------- Packet ----------
d = 'packet.pages[0][0]'
f.rep(d+'.directions', 'Jay put seeds in a pot. He did not give them water. The seeds did not grow. Then Jay gave them water each day. Soon he had a green plant.', 'June put seeds in a pot. She did not give them water. The seeds did not grow. Then June gave them water each day. Soon she had a green plant.')
f.setv(d+'.items[0].text', '1. What happened when Jay gave the seeds no water?', '1. What happened when June gave the seeds no water?')
f.setv(d+'.items[1].text', '2. What did Jay learn? Write the lesson in a whole sentence. No names!', '2. What did June learn? Write the lesson in a whole sentence. No names!')
f.setv('packet.pages[0][1].items[2].text', '5. Dean has a red bike.', '5. Kate has a red hat.')

# ---------- Class lesson ----------
f.rep(T+'[2].notes.listen', 'that is the word for Rose rode her bike;', 'that is the word for she rode her bike;')
p = T+'[4].items[0]'
f.setv(p+'.q', '<b>Story 1:</b> Dean could not zip his coat. He tried five times and got it.<br>Which story has the <b>same lesson</b>?', '<b>Story 1:</b> Kate could not zip her coat. She tried five times and got it.<br>Which story has the <b>same lesson</b>?')
f.setv(p+'.choices', ["Mae shared her snack with Jay.", "Rose could not jump rope. She tried each day and got it.", "Gail told the truth about the mud."], ["Mia shared her snack with Bristol.", "June could not jump rope. She tried each day and got it.", "Jade told the truth about the mud."])
f.setv(p+'.why', 'Dean and Rose both <b>kept trying</b>.', 'Kate and June both <b>kept trying</b>.')
f.setv(p+'.no', ["That story is about sharing. Dean kept trying.", None, "That story is about the truth. Dean kept trying."], ["That story is about sharing. Kate kept trying.", None, "That story is about the truth. Kate kept trying."])
p = T+'[4].items[1]'
f.rep(p+'.q', 'Zoe shared her paint with Nate.', 'Mia shared her paint with Kate.')
f.setv(p+'.choices[1]', 'Zoe has paint.', 'Mia has paint.')
f.rep(p+'.why', '<b>Zoe has paint</b>', '<b>Mia has paint</b>')
f.rep(T+'[4].notes.listen', "Rose's story; Zoe has paint.", "June's story; Mia has paint.")
f.rep(T+'[5].notes.do', 'Use The Blue Bowl from Thursday as the example: she retells it in two sentences first (Jay broke the bowl and hid it; he felt better when he told the truth).', 'Use The Blue Cup from Thursday as the example: she retells it in two sentences first (Kate broke the cup and hid it; she felt better when she told the truth).')
f.rep(T+'[5].notes.say', 'If you write Jay should tell his mom, that is only for Jay.', 'If you write Kate should tell her mom, that is only for Kate.')
f.rep('teacher.plan[5].do', 'Four steps with The Blue Bowl;', 'Four steps with The Blue Cup;')
f.setv(T+'[6].items[2].text', 'Rose has a red bike.', 'Mia has a red bike.')
f.rep(T+'[6].notes.listen', 'Rose has a red bike is a small part of a story.', 'Mia has a red bike is a small part of a story.')
f.rep(T+'[10].items[0].q', 'Jay gave June half of his chips.', 'Dad gave June half of his chips.')
p = T+'[13].items[0]'
print(f.tree(p, [(r'\bGail\b', 'Jade')]))
p = T+'[13].items[1]'
print(f.tree(p, [(r'\bMae\b', 'Mia')]))
f.save()
