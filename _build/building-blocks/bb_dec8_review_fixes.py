"""Dec 8, 2026: independent-review fixes for Lessons 19-21 (Bailey) and 22-24 (Bristol) that the writers did not
finish saving. Run from the engine folder: python3 bb_dec8_review_fixes.py
(Bristol 19-21 and Bailey 22-24 already carry their review fixes from the writers.)"""
import json, re

D = 'data/'


def L(who, n):
    return json.load(open(f'{D}{who}_L{n:02d}.json'))


def dump(who, n, o):
    json.dump(o, open(f'{D}{who}_L{n:02d}.json', 'w'), ensure_ascii=False, indent=1)


def rep(s, old, new, count=1):
    assert s.count(old) == count, (old, s.count(old))
    return s.replace(old, new)


def walk_items(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk_items(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk_items(v)


ORD = {1: ('first', '1st'), 2: ('second', '2nd'), 3: ('third', '3rd'), 4: ('fourth', '4th'), 5: ('fifth', '5th'),
       6: ('sixth', '6th'), 7: ('seventh', '7th'), 8: ('eighth', '8th'), 9: ('ninth', '9th'), 10: ('tenth', '10th')}
WORD = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}


def add_ordinals(d):
    """sentence-number fill items: also accept 'third', '3rd', 'sentence three', 'the third sentence'"""
    for it in walk_items(d):
        a = it.get('answers')
        if not (isinstance(a, list) and any(isinstance(x, str) and re.fullmatch(r'sentence \d+', x) for x in a)):
            continue
        n = next(int(x.split()[1]) for x in a if isinstance(x, str) and re.fullmatch(r'sentence \d+', x))
        if n not in ORD:
            continue
        for extra in (ORD[n][0], ORD[n][1], f'sentence {WORD[n]}', f'the {ORD[n][0]} sentence', f'{ORD[n][0]} sentence'):
            if extra not in a:
                a.append(extra)


# =====================================================================================================
# BAILEY 19-21
# =====================================================================================================
W = 'bailey'

# ── L19 ───────────────────────────────────────────────────────────────────────────────────────────────
d = L(W, 19)
SW = d['slides'][12]['sets']
it = SW[2][0]
assert it['q'].startswith('<b>Wash Up</b>')
for x in ('wash up', 'washing up', 'washing', 'hand-washing', 'washing my hands'):
    if x not in it['answers']:
        it['answers'].append(x)
it = SW[0][6]
assert 'Bike helmets' in it['choices']
it['choices'] = ['Garden tools', 'A rake has long metal teeth.', 'Some shovels have red handles.', 'The right tools make garden work easier.']
it['a'] = 3
it['no'] = ['That is a topic. It is not a sentence.', 'That is one small detail about one tool.', 'That is a small detail.', None]
FRESH = {
    (0, 8): ('reread', 'The recipe was tricky, so Bailey had to ____ the steps a second time. &nbsp;(prefix <b>re-</b>)'),
    (1, 8): ('restless', 'Cam paced by the door all night and could not settle down. Cam was ____. &nbsp;(suffix <b>-less</b>)'),
    (2, 8): ('misread', 'Dad thought the sign said 5:00, but it said 3:00. He ____ the sign. &nbsp;(prefix <b>mis-</b>)'),
}
for (k, q), (word, text) in FRESH.items():
    assert SW[k][q]['answers'] == [word], (k, q)
    SW[k][q]['q'] = text
t = d['tasks']
assert t[1].startswith('Friday:') and t[3].startswith('Sunday: do page 1')
t[1] = ('Friday: do the <a href="practice-19.html">Lesson 19 Practice</a>. Then do page 1 of the '
        '<a href="packet-19.html">Lesson 19 Packet</a>. Save page 2 for next week.')
del t[3]
st = d['teach']['slides'][18]['steps']
st[2]['text'] = rep(st[2]['text'], ' On Sunday, do page 1 of the Lesson 19 Packet.', '')
if 'Friday' in st[1]['text'] and 'Packet' not in st[1]['text']:
    st[1]['text'] = st[1]['text'].rstrip('.') + ' and page 1 of the Lesson 19 Packet.'
d['teacher']['materials'][5] = rep(d['teacher']['materials'][5], 'page 1 on Sunday', 'page 1 on Friday')
add_ordinals(d)
dump(W, 19, d)

# ── L20 ───────────────────────────────────────────────────────────────────────────────────────────────
d = L(W, 20)
SW = d['slides'][11]['sets']
it = SW[0][3]
assert it['q'].startswith('River notices when visitors arrive.')
it['q'] = it['q'].replace('River notices when visitors arrive.', 'River makes noise when a car comes to the house.')
it = SW[0][6]
assert it['answers'] == ['relevant']
it['q'] = "Mom's note is about packing for the beach. \"Bring sunscreen\" is connected to that idea, so it is a ____ detail. (Use a word from your word cards.)"
FRESH = {
    (0, 7): ('unfair', 'Only one dog got a treat. Cam thought that was ____. &nbsp;(prefix <b>un-</b>)'),
    (1, 7): ('peaceful', 'The lake was calm and quiet at sunrise. It felt ____. &nbsp;(suffix <b>-ful</b>)'),
    (2, 7): ('movement', 'Many people marched together to change unfair laws. They were part of a ____. &nbsp;(suffix <b>-ment</b>)'),
}
for (k, q), (word, text) in FRESH.items():
    assert SW[k][q]['answers'] == [word], (k, q)
    SW[k][q]['q'] = text
t = d['tasks']
assert t[2].startswith('Tuesday night:') and t[3].startswith('Wednesday:')
t[2] = 'Tuesday night: do page 2 of the <a href="packet-19.html">Lesson 19 Packet</a>.'
t[3] = rep(t[3], 'Wednesday: do both pages of the <a href="packet-20.html">Lesson 20 Packet</a>.',
           'Wednesday: do the <a href="practice-20.html">Lesson 20 Practice</a>. Then do both pages of the <a href="packet-20.html">Lesson 20 Packet</a>.')
st = d['teach']['slides'][17]['steps']
st[1]['text'] = '<b>Tuesday night:</b> page 2 of the Lesson 19 Packet.'
st[2]['text'] = '<b>Wednesday:</b> the Lesson 20 Practice, the Lesson 20 Packet and the Reading Power lesson.'
T = d['teacher']
T['notes'] = rep(T['notes'], 'The Lesson 20 Practice and page 2 of the Lesson 19 Packet are on Tuesday night; the Lesson 20 Packet (already at her home) and Reading Power: Main Idea & Details are on Wednesday.',
                 'Page 2 of the Lesson 19 Packet is on Tuesday night (after her in-person lesson); the Lesson 20 Practice, the Lesson 20 Packet (already at her home) and Reading Power: Main Idea & Details are on Wednesday.')
add_ordinals(d)
dump(W, 20, d)

# ── L21 ───────────────────────────────────────────────────────────────────────────────────────────────
d = L(W, 21)
# A: the microchip "minor" item asks about one sentence only
it = d['teach']['slides'][9]['items'][3]
assert it['answers'][0] == '2'
it['q'] = 'Which sentence tells only <b>how big</b> the chip is, a <b>minor</b> detail? Type its number.'
# B
pk = d['teacher']['packet_key']
k8 = next(x for x in pk if 'sentence 4 is kind' in x['answer'])
k8['answer'] = 'Any two of 2, 3, 4 and 5 (2 and 3 are the strongest)'
# E: contradictory stem, everywhere
OLD_E = 'no sentence states the main idea. Which sentence states it best?'
NEW_E = 'No sentence in the text states the main idea. Which of these says the implied main idea best?'
n_e = 0
for it in walk_items(d):
    q = it.get('q')
    if isinstance(q, str) and OLD_E in q:
        it['q'] = re.sub(r':\s*' + re.escape(OLD_E), ': ' + NEW_E, q) if ': ' + OLD_E in q else q.replace(OLD_E, NEW_E)
        n_e += 1
    elif isinstance(q, str) and 'no sentence states the main idea' in q.lower() and 'states it best' in q:
        it['q'] = re.sub(r'[Nn]o sentence states the main idea\. Which sentence states it best\?', NEW_E, q)
        n_e += 1
assert n_e >= 4, n_e
SW = d['slides'][11]['sets']
# D: answer positions differ between the three check sets
SUN_OLD = SW[1][0]['visual']['text']
SUN_NEW = ('<b>On the seed packet: Sunflowers</b><br>(1) Plant each seed one inch deep. (2) Pick a spot that gets sun all day. '
           '(3) Some sunflowers grow taller than a grown-up. (4) Keep the soil wet until the seeds sprout. '
           '(5) Sunflowers are easy to grow if you give them what they need.')
for q in SW[1][:4]:
    assert q['visual']['text'] == SUN_OLD
    q['visual']['text'] = SUN_NEW
q = SW[1][0]
q['answers'] = ['5', 'five', 'sentence 5', '(5)', 'number 5', '#5']
q['why'] = 'Sentence 5. It comes last, but every other sentence tells what sunflowers need.'
q['no'] = 'The main idea is not always first. Which sentence do the others tell more about?'
q = SW[1][2]
q['answers'] = ['2', 'two', 'sentence 2', '(2)', 'number 2', '#2']
q['why'] = 'Sentence 2: Pick a spot that gets sun all day.'
q = SW[1][3]
q['answers'] = ['3', 'three', 'sentence 3', '(3)', 'number 3', '#3']
q['why'] = 'Sentence 3: how tall they grow is interesting, but it does not tell what they need.'
FLY_OLD = SW[2][0]['visual']['text']
FLY_NEW = ("<b>Library flyer: Winter Reading Challenge</b><br>(1) Kids can earn a free book in the library's winter reading challenge. "
           '(2) The chart has a snowman on it. (3) Sign up at the front desk. (4) Read for 20 minutes every day and mark your chart. '
           '(5) Turn in a full chart to pick your book.')
for q in SW[2][:4]:
    assert q['visual']['text'] == FLY_OLD
    q['visual']['text'] = FLY_NEW
q = SW[2][2]
q['answers'] = ['4', 'four', 'sentence 4', '(4)', 'number 4', '#4']
q['why'] = 'Sentence 4: Read for 20 minutes every day and mark your chart.'
q = SW[2][3]
q['answers'] = ['2', 'two', 'sentence 2', '(2)', 'number 2', '#2']
q['why'] = 'Sentence 2: the snowman is fun, but it does not tell how to earn the book.'
# F: check sets must not repeat lesson items
SW[0][6]['q'] = 'Bailey says River was brave. She points to the sentence "River did not make a sound." That sentence is her ____. (Use a word from your word cards.)'
assert SW[0][6]['answers'] == ['evidence']
SW[2][6]['q'] = 'Grandma said, "Supper is at six." Bailey told Dad, "We eat at six o\'clock." She used her own words to ____ what Grandma said. (Use a word from your word cards.)'
assert SW[2][6]['answers'] == ['restate']
FRESH = {
    (0, 7): ('preview', 'Before the movie started, the family watched a short clip of it. That clip is a ____. &nbsp;(prefix <b>pre-</b>)'),
    (0, 8): ('enjoyable', 'The picnic was so much fun that Grandma called it very ____. &nbsp;(suffix <b>-able</b>)'),
    (1, 7): ('unfair', "Zoe got two turns and Maya got none. Maya said, \"That is ____!\" &nbsp;(prefix <b>un-</b>)"),
    (1, 8): ('movement', 'Bailey liked to watch the slow ____ of the clouds across the sky. &nbsp;(suffix <b>-ment</b>)'),
    (2, 7): ('peaceful', 'After the storm passed, the yard was quiet and ____. &nbsp;(suffix <b>-ful</b>)'),
    (2, 8): ('restless', 'On the night before the trip, Bailey could not fall asleep. She felt ____. &nbsp;(suffix <b>-less</b>)'),
}
for (k, qn), (word, text) in FRESH.items():
    assert SW[k][qn]['answers'] == [word], (k, qn)
    SW[k][qn]['q'] = text
# I: Key Details moves to the Lesson 22 Sunday line
d['tasks'] = [x for x in d['tasks'] if 'KeyDetails' not in x]
d['also'] = [a for a in d['also'] if 'KeyDetails' not in a['url']]
st = d['teach']['slides'][14]['steps']
st[1]['text'] = '<b>Wednesday:</b> finish your Lesson 20 list (the Lesson 20 Practice, the Lesson 20 Packet and the Reading Power lesson).'
T = d['teacher']
T['notes'] = rep(T['notes'], 'Reading Power: Key Details is on Wednesday; her Lesson 20 list also has the Lesson 20 Packet and Reading Power: Main Idea & Details on Wednesday.',
                 'Wednesday carries her Lesson 20 list (the Lesson 20 Practice, the Lesson 20 Packet and Reading Power: Main Idea & Details); Reading Power: Key Details moved to the Lesson 22 list (Sunday) to keep Wednesday light.')
add_ordinals(d)
dump(W, 21, d)
print('bailey 19-21 done')

# =====================================================================================================
# BRISTOL 22-24
# =====================================================================================================
W = 'bristol'
r = {n: L(W, n) for n in (22, 23, 24)}


def sub_student(d, pattern, repl):
    """regex-replace in student-facing strings (not teacher fields, not slide notes)"""
    def go(o, path):
        if isinstance(o, dict):
            for k in o:
                if k == 'notes' or (path == '' and k == 'teacher'):
                    continue
                o[k] = go(o[k], path + '/' + k)
            return o
        if isinstance(o, list):
            return [go(v, path) for v in o]
        if isinstance(o, str):
            return re.sub(pattern, repl, o)
        return o
    go(d, '')


# 1: one question about the rule, so only one sentence can answer it
def rule_q(it, old_tail, new_q):
    assert old_tail in it['q'], it['q']
    it['q'] = it['q'].split('<br>')[0] + '<br>' + new_q
    it['no'] = [None if x is None else 'That tells one number. Which sentence tells how they pick?' for x in it['no']]


S22 = r[22]['slides'][10]['sets']
rule_q(S22[0][6], 'Where will they go?', 'How will they pick where to go? Which sentence tells you?')
rule_q(S22[2][6], 'Which book is first?', 'How does Mom pick which book is first? Which sentence tells you?')
it = S22[1][6]
assert 'small jar has more' in it['q']
it['q'] = it['q'].split('<br>')[0] + '<br>How will Dad pick which jar to count first? Which sentence tells you?'
it['a'] = 2
it['why'] = 'He counts the jar with <b>more</b> coins first. 630 is greater than 360, so it is the small jar.'
it['no'] = ['That tells one number. Which sentence tells how he picks?', 'That does not tell how he picks.', None]
it = r[22]['teach']['slides'][13]['items'][0]
assert it['q'].startswith('Which bed should you pick?')
it['q'] = 'How should you pick the bed? Which sentence tells you?'
S24 = r[24]['slides'][10]['sets']
rule_q(S24[0][5], 'Which leash will Mom buy?', 'How will Mom pick the leash? Which sentence tells you?')
rule_q(S24[1][5], 'Which pool will Dad pick?', 'How will Dad pick the pool? Which sentence tells you?')
rule_q(S24[2][5], 'Which color will Grandma use?', 'How will Grandma pick the color? Which sentence tells you?')

# 2: "whole sentence", as Lessons 19-21 taught it
for n in (22, 23, 24):
    sub_student(r[n], r'\bcomplete\b', 'whole')
    sub_student(r[n], r'\bComplete\b', 'Whole')

# 3: Lesson 21 -> 22 handoff
t2n = r[22]['teach']['slides'][2]['notes']
t2n['do'] = ("First, she writes any word she missed on Tuesday's spelling check (they, his, found, school, clean, look) one time on the whiteboard. "
             + t2n['do'])
r[22]['teacher']['plan'][3]['do'] = rep(r[22]['teacher']['plan'][3]['do'], "Check Tuesday's After-Class score first.",
    "Check Tuesday's After-Class score first; if it is under 85, do 5 minutes with a new messy note on the whiteboard, and she retakes Show What You Know (new set) tonight.")
t5n = r[22]['teach']['slides'][5]['notes']
t5n['do'] = rep(t5n['do'], "Check Tuesday's After-Class score first.",
    "Check Tuesday's After-Class score first. If it is under 85, do 5 minutes with a new messy note on the whiteboard, and she retakes Show What You Know (new set) tonight.")

# 4: spelling word "greater" -> "about" (greater stays as a math word)
ABOUT = {
    (22, 'teach', 3, 2): '🔁 The trip is ____ 50 miles. Not exact, just close. <i>(ab _ _ t)</i>',
    (23, 'slides', 3, 0): '🔁 We round 48 to 50. 48 is ____ 50. <i>(ab _ _ t)</i>',
}
for (n, where, si, ii), q in ABOUT.items():
    src = r[n]['teach']['slides'] if where == 'teach' else r[n]['slides']
    it = src[si]['items'][ii]
    assert it['answers'] == ['greater']
    it.update({'q': q, 'answers': ['about'], 'why': '<b>about</b>: a + bout. The <b>ou</b> says <i>ow</i>, like round.',
               'no': 'Say it slowly: a-bout. The ou is like the ou in round.', 'hint': 'It rhymes with shout.'})
it = r[24]['teach']['slides'][2]['items'][4]
assert it['answers'] == ['greater']
it.update({'answers': ['about'], 'why': '<b>about</b>: a + bout. The <b>ou</b> says <i>ow</i>, like round.'})
n2 = r[24]['teach']['slides'][2]['notes']
n2['say'] = rep(n2['say'], '5. greater: Nine is greater than six.', '5. about: 47 is about 50.')
it = S24[2][7]
assert it['answers'] == ['greater']
it.update({'q': '🔁 It means close to, not exact. Spell the word. The bag holds ____ 30 treats.', 'answers': ['about'],
           'why': '<b>about</b>: a + bout.', 'no': 'Say it slowly: a-bout. The ou is like the ou in round.', 'hint': 'It rhymes with shout.'})
for n in (22, 23, 24):
    for it in walk_items(r[n]):
        if it.get('answers') == ['greater'] and 'great + er' in it.get('why', ''):
            raise SystemExit(f'spelling item for greater left in L{n}')
st = r[22]['teach']['slides'][2]
st['steps'][5]['text'] = '🔁 <b>about</b>: a-bout. The <b>ou</b> says <i>ow</i>, like round and found.'
st['notes']['say'] = rep(st['notes']['say'], ' Greater is a rule-breaker, like great."', ' About, round and thousand all have ou, like found."')
st['notes']['ask'] = rep(st['notes']['ask'], 'Which two words have the same ou?', 'Which three words have the same ou?')
st['notes']['listen'] = rep(st['notes']['listen'], 'thousand and round.', 'thousand, round and about.')
bank = r[22]['packet']['pages'][1][0]
assert bank['items'][0]['words'][1] == 'greater' and bank['items'][2]['text'].startswith('14.')
bank['items'][0]['words'][1] = 'about'
bank['items'][2]['text'] = '14. Dad has ____________ 40 nails. It is close to 40, not exact.'
k14 = next(x for x in r[22]['teacher']['packet_key'] if x['item'] == '14')
k14['answer'] = 'about'
r[22]['teacher']['notes'] = rep(r[22]['teacher']['notes'], '(hundred, thousand, greater, least, between, round)', '(hundred, thousand, about, least, between, round)')
d23 = r[23]['teach']['slides'][2]['notes']
d23['do'] = rep(d23['do'], 'hundred, thousand and greater', 'hundred, thousand and about')
for n in (22, 23, 24):
    s = json.dumps(r[n], ensure_ascii=False)
    assert 'thousand, greater' not in s and 'greater, least' not in s, n

# 5: L24's checklist is "the proof check", so it is not confused with Lesson 21's four checks
for n in (24,):
    def ren(o):
        if isinstance(o, dict):
            for k in o: o[k] = ren(o[k])
            return o
        if isinstance(o, list):
            return [ren(v) for v in o]
        if isinstance(o, str):
            return o.replace('the four checks', 'the proof check').replace('four checks', 'proof check')
        return o
    ren(r[n])

# 6: "last week" is not true on Thursday Jan 21 (Lessons 20 and 21 were Monday and Tuesday)
n0 = r[22]['teach']['slides'][0]['notes']
n0['say'] = rep(n0['say'], 'Last week you wrote strong, complete sentences. This week we use them in math.',
                'On Tuesday you proved you can write strong, whole sentences. Now we use them in math.')
n4 = r[22]['teach']['slides'][4]['notes']
n4['listen'] = rep(n4['listen'], 'It is a review of last week;', 'It is a review of Monday and Tuesday;')

# 7: check items that repeat lesson numbers
S23 = r[23]['slides'][10]['sets']
it = S23[0][4]
assert it['answers'] == ['500'] and '529' in it['q']
it.update({'q': '🚗 Dad drove <b>538</b> miles. Round 538 to the nearest <b>100</b>. ____', 'answers': ['500'],
           'why': '538 is between 500 and 600. The middle is 550. 538 is closer to <b>500</b>.',
           'no': 'Which two hundreds is 538 between? Which one is closer?'})
it = S23[2][2]
assert it['answers'] == ['90'] and '92' in it['q']
it.update({'q': '📖 Grandpa read <b>73</b> pages. Round 73 to the nearest <b>10</b>. ____', 'answers': ['70'],
           'why': '73 is between 70 and 80. It is closer to <b>70</b>.', 'no': 'Which two tens is 73 between? Which one is closer?',
           'hint': 'The two tens are 70 and 80. The middle is 75.'})

# 8: the reveal should show the sign
it = r[22]['teach']['slides'][11]['items'][2]
it['answers'] = ['>'] + [a for a in it['answers'] if a != '>']

for n in (22, 23, 24):
    dump(W, n, r[n])
print('bristol 22-24 done')
