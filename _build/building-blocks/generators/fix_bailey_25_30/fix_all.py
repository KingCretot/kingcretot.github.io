import re, json
from lib import *

def rforms(q, r):
    return [f"{q} R {r}", f"{q}R{r}", f"{q} r {r}", f"{q} remainder {r}", f"{q} rem {r}", f"{q} r{r}"]
def dm(a, b, q, r):
    assert divmod(a, b) == (q, r), (a, b, divmod(a, b))

# ---------------- L25 ----------------
d = load('25')
S = 'slides[10].sets'
def roundfix(p, old, new, why, no):
    rep(d, p + '.q', f'<b>{old}</b>', f'<b>{new}</b>')
    setp(d, p + '.why', why); setp(d, p + '.no', no)
    assert get(d, p + '.answers') == [str(round(new, -1))]
roundfix(S + '[0][0]', 28, 27, "27 is 3 away from 30 and 7 away from 20. The nearest ten is <b>30</b>.", "Is 27 closer to 20 or to 30?")
roundfix(S + '[1][0]', 32, 33, "33 is 3 away from 30 and 7 away from 40. The nearest ten is <b>30</b>.", "Is 33 closer to 30 or to 40?")
roundfix(S + '[2][0]', 19, 18, "18 is 2 away from 20 and 8 away from 10. The nearest ten is <b>20</b>.", "Is 18 closer to 10 or to 20?")
roundfix('practice.questions[0]', 41, 42, "42 is 2 away from 40 and 8 away from 50. The nearest ten is <b>40</b>.", "Is 42 closer to 40 or to 50?")
rep(d, 'teach.slides[15].steps[0].text', 'What does Grandpa want to know before Saturday?', 'What does Grandpa want to know?')
# packet spelling: all 8 words on the same 3 lines
P = 'packet.pages[0][1].items'
B = '___________'
assert get(d, P + '[0].text').startswith('2. plan + ed')
setp(d, P + '[0].text', f'2. plan + ed = {B} &nbsp;&nbsp; shop + ing = {B} &nbsp;&nbsp; sit + ing = {B}')
setp(d, P + '[1].text', f'3. stop + ed = {B} &nbsp;&nbsp; drop + ed = {B} &nbsp;&nbsp; hop + ing = {B}')
setp(d, P + '[2].text', f'4. grab + ed = {B} &nbsp;&nbsp; run + ing = {B}')
K = 'teacher.packet_key'
rep(d, K + '[1].answer', 'planned; shopping', 'planned; shopping; sitting')
rep(d, K + '[2].answer', 'stopped; dropped', 'stopped; dropped; hopping')
assert get(d, K + '[3].answer') == 'grabbed; running'
save('25', d)

# ---------------- L26 ----------------
d = load('26')
p = 'teach.slides[16].items[0]'
dm(86, 27, 3, 5)
rep(d, p + '.q', '<b>87 ÷ 28</b>', '<b>86 ÷ 27</b>')
assert get(d, p + '.answers') == rforms(3, 3); setp(d, p + '.answers', rforms(3, 5))
rep(d, p + '.why', '87 ÷ 28 = 3 R 3. Check: 3 × 28 + 3 = 87.', '86 ÷ 27 = 3 R 5. Check: 3 × 27 + 5 = 86.')
rep(d, p + '.hint', 'fit in 87?', 'fit in 86?')
rep(d, p + '.visual.text', '28 ) 87', '27 ) 86')
rep(d, 'teach.slides[16].notes.listen', '87 ÷ 28 = 3 R 3 (2 is too small)', '86 ÷ 27 = 3 R 5 (2 is too small)')
rep(d, 'teacher.plan[12].do', '87 ÷ 28', '86 ÷ 27')
rep(d, 'teach.slides[13].notes.listen', 'She met full boxes in December', 'She met full boxes in January')
assert 'this rule from December' in get(d, 'teach.slides[7].notes.say')
# check set 0 item 0: 88 ÷ 23 -> 105 ÷ 22
dm(105, 22, 4, 17); assert 5 * 22 == 110
p = 'slides[10].sets[0][0]'
rep(d, p + '.q', 'For <b>88 ÷ 23</b> you round 23 to 20 and try <b>4</b>. But 4 × 23 = 92, and that is more than 88.',
    'For <b>105 ÷ 22</b> you round 22 to 20 and try <b>5</b>. But 5 × 22 = 110, and that is more than 105.')
assert get(d, p + '.answers') == ['3']; setp(d, p + '.answers', ['4'])
setp(d, p + '.why', '5 was an overestimate, so adjust down one: 4 × 22 = 88. 105 − 88 = 17, and 17 is smaller than 22.')
# packet item 5: 85 ÷ 23 -> 125 ÷ 43
dm(125, 43, 2, 39); assert 3 * 43 == 129
rep(d, 'packet.pages[0][2].items[0].text', '5. <b>85 ÷ 23</b>, try 4: &nbsp; 4 × 23 = 92', '5. <b>125 ÷ 43</b>, try 3: &nbsp; 3 × 43 = 129')
rep(d, 'teacher.packet_key[4].answer', '(92 is more than 85; 85 ÷ 23 = 3 R 16)', '(129 is more than 125; 125 ÷ 43 = 2 R 39)')
save('26', d)

# ---------------- L27 ----------------
d = load('27')
setp(d, 'also[0].how', "Do the whole lesson on Wednesday (it is on your task list). It has division word problems with more than one step. Read each problem twice and check every answer by multiplying. Aim for 90. If it is locked, type 1111.")
rep(d, 'tasks[3]', 'Bring your long division paper and your 2 multiples strips.', 'Bring your long division paper.')
rep(d, 'teach.slides[6].notes.say', 'in December', 'in January')
S = 'slides[9].sets'
p = S + '[1][2]'; dm(230, 44, 5, 10)
assert '190 kids' in get(d, p + '.q')
setp(d, p + '.q', "<b>230 kids</b> signed up for the town fun run. Each bus holds <b>44 kids</b>. How many buses are needed? ____")
setp(d, p + '.answers', ["6", "6 buses"])
setp(d, p + '.why', "230 ÷ 44 = 5 R 10. 5 buses are not enough: 10 kids would be left out. Round up: <b>6 buses</b>.")
rep(d, p + '.no', '190 ÷ 41', '230 ÷ 44')
p = S + '[2][2]'; dm(260, 36, 7, 8)
rep(d, p + '.q', '<b>215 bags</b>', '<b>260 bags</b>'); rep(d, p + '.q', '<b>31 bags</b>', '<b>36 bags</b>')
setp(d, p + '.answers', ["8", "8 trips"])
setp(d, p + '.why', "260 ÷ 36 = 7 R 8. 7 trips are not enough: 8 bags would be left out. Round up: <b>8 trips</b>.")
rep(d, p + '.no', '215 ÷ 31', '260 ÷ 36')
# 100 ÷ 12 twice in the check (and in the packet)
p = S + '[1][7]'; dm(110, 14, 7, 12); assert 7 * 14 == 98
assert '100 ÷ 12 = 8 R 4' in get(d, p + '.q') and get(d, p + '.a') == 0
setp(d, p + '.q', "The picnic has <b>110 people</b>, and each table seats <b>14</b>. Nora divided: 110 ÷ 14 = 7 R 12. She said they need <b>7 tables</b>. What is wrong?")
setp(d, p + '.choices', ["Twelve people would have no seat. They need 8 tables.", "Her division is wrong.", "She should say 12 tables.", "Nothing is wrong."])
setp(d, p + '.why', "The division is right, but 7 tables seat only 98 people. The other 12 need a table too: 8 tables.")
setp(d, p + '.no', [None, "Check it: 7 × 14 + 12 = 110. The division is right.", "12 is the number of people left over, not the number of tables.", "Twelve people would be left without a seat."])
p = S + '[2][8]'; dm(90, 13, 6, 12)
rep(d, p + '.q', 'Grandma has 100 flower bulbs', 'Grandma has 90 flower bulbs'); rep(d, p + '.q', 'She plants 12 in each pot', 'She plants 13 in each pot')
rep(d, p + '.q', '100 ÷ 12 = 8 R 4. Which sentence <b>proves</b> that Bailey gets 4 bulbs?', '90 ÷ 13 = 6 R 12. Which sentence <b>proves</b> that Bailey gets 12 bulbs?')
rep(d, p + '.why', 'the remainder, 4.', 'the remainder, 12.')
# practice 6 and 7 repeated the packet
p = 'practice.questions[6]'; dm(320, 45, 7, 5); assert 7 * 45 == 315
assert '300 ÷ 48' in get(d, p + '.q') and get(d, p + '.a') == 3
setp(d, p + '.q', "<b>320 ÷ 45 = 7 R 5.</b> Grandma needs 320 paper plates, and they come 45 in a pack. Which sentence gives the right answer and the reason?")
setp(d, p + '.choices', ["She buys 7 packs because 7 is the quotient.", "She buys 5 packs because 5 is the remainder.", "She buys 7 R 5 packs.", "She buys 8 packs because 7 packs have only 315 plates."])
setp(d, p + '.why', "Seven packs have 7 × 45 = 315 plates. She still needs 5 more, so she buys one more pack: 8.")
setp(d, p + '.no', ["Seven packs leave her 5 plates short.", "5 is the number of plates still missing, not the number of packs.", "Packs come in whole numbers. Decide what to do with the remainder.", None])
p = 'practice.questions[7]'; dm(310, 36, 8, 22)
assert '275 ÷ 32' in get(d, p + '.q') and get(d, p + '.a') == 1
setp(d, p + '.q', "Bailey has <b>310 stickers</b>, and each page holds <b>36</b>. Zoe divided: 310 ÷ 36 = 8 R 22. She said Bailey can fill <b>9 pages</b>. What is wrong?")
setp(d, p + '.choices', ["The division is wrong.", "Twenty-two stickers do not fill a page, so only 8 pages are full.", "She should say 22 pages.", "Nothing is wrong."])
setp(d, p + '.why', "The division is right, but the question asks for pages she can fill. The 22 stickers left make only a partial page: 8 full pages.")
setp(d, p + '.no', ["Check it: 8 × 36 + 22 = 310. The division is right.", None, "22 is the number of stickers left over, not the number of pages.", "A ninth page would have only 22 stickers. It would not be full."])
# packet spelling: all 8 words
P = 'packet.pages[0][1].items'; B = '______________'
assert get(d, P + '[0].text').startswith('2. planed')
setp(d, P + '[0].text', f'2. planed {B} &nbsp;&nbsp; shoping {B} &nbsp;&nbsp; stoped {B}')
setp(d, P + '[1].text', f'3. droped {B} &nbsp;&nbsp; grabed {B} &nbsp;&nbsp; runing {B}')
setp(d, P + '[2].text', f'4. siting {B} &nbsp;&nbsp; hoping (like a frog) {B}')
K = 'teacher.packet_key'
assert [get(d, K + f'[{i}].answer') for i in (1, 2, 3)] == ['planned; shopping', 'stopped; dropped', 'grabbed; sitting']
setp(d, K + '[1].answer', 'planned; shopping; stopped')
setp(d, K + '[2].answer', 'dropped; grabbed; running')
setp(d, K + '[3].answer', 'sitting; hopping')
save('27', d)

# ---------------- L28 ----------------
d = load('28')
rep(d, 'teacher.notes', 'Long Division Lane, Lesson 7 is on Monday', 'Long Division Lane, Lesson 8: Capstone: Mixed Review is on Monday')
p = 'slides[10].sets[0][4]'
rep(d, p + '.q', '52,000 ÷ 1,000', '67,000 ÷ 1,000'); assert get(d, p + '.answers') == ['52']
setp(d, p + '.answers', ['67']); rep(d, p + '.why', '<b>52</b>', '<b>67</b>')
p = 'slides[10].sets[0][1]'
rep(d, p + '.q', 'The 5 in <b>5,000</b> is worth ____ times as much as the 5 in <b>500</b>.', 'The 9 in <b>9,000</b> is worth ____ times as much as the 9 in <b>900</b>.')
rep(d, p + '.why', '5,000 is <b>10</b> times 500. The 5 is', '9,000 is <b>10</b> times 900. The 9 is')
rep(d, p + '.no', 'the two 5s', 'the two 9s')
n = 0
for sp in ['teach.slides[12].visual.svg', 'teach.slides[12].steps[3].visual.svg', 'teach.slides[13].visual.svg']:
    old = '<tr><th style="font-size:12px;line-height:1.15;padding:5px 6px"></th>'
    rep(d, sp, old, '<tr><th style="font-size:12px;line-height:1.15;padding:5px 6px;background:none"></th>')
P = 'packet.pages[0][1].items'; B = '___________'
assert get(d, P + '[0].text').startswith('2. save + ing')
setp(d, P + '[0].text', f'2. save + ing = {B} &nbsp;&nbsp; hope + ing = {B} &nbsp;&nbsp; make + ing = {B}')
setp(d, P + '[1].text', f'3. bake + ed = {B} &nbsp;&nbsp; share + ed = {B} &nbsp;&nbsp; divide + ing = {B}')
setp(d, P + '[2].text', f'4. place + ing = {B} &nbsp;&nbsp; value + able = {B}')
K = 'teacher.packet_key'
assert [get(d, K + f'[{i}].answer') for i in (1, 2, 3)] == ['saving; hoping', 'baked; dividing', 'placing; valuable']
setp(d, K + '[1].answer', 'saving; hoping; making')
setp(d, K + '[2].answer', 'baked; shared; dividing')
save('28', d)

# ---------------- L29 ----------------
d = load('29')
rep(d, 'also[0].how', 'Do the whole lesson on Wednesday (it is on your task list). ', 'Do the whole lesson on Wednesday (it is on your task list). It is a mixed review of everything in Long Division Lane. ')
rep(d, 'tasks[3]', 'Long Division Lane, Lesson 8</a>. If it is locked', 'Long Division Lane, Lesson 8</a>. It is a mixed review of long division. If it is locked')
rep(d, 'tasks[4]', 'Bring your 8 spelling cards.', 'Bring your 8 spelling cards, your place value mat and your digit cards.')
rep(d, 'teach.slides[18].tip', 'Bring them on Tuesday.', 'Bring them on Tuesday with your place value mat and digit cards.')
rep(d, 'teach.slides[0].text', 'You met it once in December.', 'You met it once in January.')
rep(d, 'teach.slides[0].notes.say', 'you met in December with 618 ÷ 6', 'you met in January with 618 ÷ 6')
rep(d, 'slides[7].items[0].why', 'keeping money to use later', 'keeping something to use later')
save('29', d)

# ---------------- L30 ----------------
d = load('30')
rep(d, 'teach.slides[3].items[4].q', 'The cousins ____ one big blanket', 'Maya and I ____ one big blanket')
rep(d, 'teach.slides[9].steps[0].text', '<b>one</b> pack or bag', '<b>one</b> pack or sleeve')
p = 'slides[9].sets[2][8]'
assert 'valueable' in get(d, p + '.q') and get(d, p + '.answers') == ['valuable']
setp(d, p + '.q', "Type the spelling word: <i>Dad keeps his most ____ tools locked in the shed.</i>")
setp(d, p + '.no', "Start with <i>value</i>. Drop the silent e. Then add -able.")
setp(d, p + '.hint', "It starts with <b>val</b>.")
line = "At the wrap-up she was asked to bring one receipt or price tag from home to Lesson 31. It is optional: do not plan anything in Lesson 31 that depends on it."
rep(d, 'teacher.notes', ' Promotion skill this lesson moves:', ' ' + line + ' Promotion skill this lesson moves:')
assert get(d, 'teacher.notes').rstrip().endswith('Place value: how a digit’s value changes.')
do = get(d, 'teach.slides[15].notes.do')
setp(d, 'teach.slides[15].notes.do', do + " The tip asks her to bring one receipt or price tag from home to Lesson 31. It is optional: do not depend on it.")
P = 'packet.pages[0][1].items'; B = '___________'
assert get(d, P + '[0].text').startswith('2. make + ing')
setp(d, P + '[0].text', f'2. make + ing = {B} &nbsp;&nbsp; share + ed = {B} &nbsp;&nbsp; bake + ed = {B}')
setp(d, P + '[1].text', f'3. hope + ing = {B} &nbsp;&nbsp; value + able = {B} &nbsp;&nbsp; place + ing = {B}')
assert get(d, P + '[2].text').startswith('4. divide + ing')
K = 'teacher.packet_key'
assert [get(d, K + f'[{i}].answer') for i in (1, 2, 3)] == ['making; shared', 'hoping; valuable', 'dividing; saving']
setp(d, K + '[1].answer', 'making; shared; baked')
setp(d, K + '[2].answer', 'hoping; valuable; placing')
save('30', d)

# ---------------- all: exact quotients accept "N R 0" ----------------
def walk(o, p, hits):
    if isinstance(o, dict):
        if 'use R if there is a remainder' in str(o.get('q', '')) and 'answers' in o:
            if not any(re.search(r'\d\s*(r|rem|remainder)\s*\d', a, re.I) for a in o['answers']):
                base = o['answers'][0]; assert re.fullmatch(r'[\d,]+', base), (p, o['answers'])
                m = re.search(r'<b>([\d,]+) ÷ ([\d,]+)</b>', o['q']); a, b = (int(x.replace(',', '')) for x in m.groups())
                assert a % b == 0 and a // b == int(base.replace(',', '')), (p, a, b, base)
                o['answers'] += [x for x in rforms(base, 0) if x not in o['answers']]
                hits.append(p)
        for k, v in o.items(): walk(v, p + '.' + k, hits)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, p + '[%d]' % i, hits)
for n in ['25', '26', '27', '28', '29', '30']:
    d = load(n); hits = []; walk(d, '', hits); save(n, d); print(n, 'R 0 added:', hits)
