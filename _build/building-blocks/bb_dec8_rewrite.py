"""Dec 8, 2026: Bristol and Bailey, Lessons 10-18 rewritten for the days they now fall on
(Learn it Thu in person, Practice it Mon on Zoom, Prove it Tue in person).

The Nov 8 engine state (commit 5e4ff2b) already had exactly this weekday pattern for Lessons 10-18,
written and reviewed. Lesson content (after-class slides, practice, packet, key) is identical between
that state and today's files, so each lesson starts from its Nov 8 version and is then adjusted for
where the winter break now falls: Lesson 13 (Thu Dec 17) is the last lesson before the break and
Lesson 14 (Mon Jan 4, Zoom) is the welcome-back lesson with the Holiday Gazette. Lessons 16 and 17
become ordinary lessons. Run from the engine folder: python3 bb_dec8_rewrite.py <nov8 dir>
"""
import json, re, sys, copy

NOV = sys.argv[1]
D = 'data/'
MF = 'https://kingcretot.github.io/KCE_Math_Foundations/'
PW = 'https://kingcretot.github.io/KCE_Pathways_Curriculum/'
RF = 'https://readingfoundations.kingcretot.com/'
RP = 'https://readingpower.kingcretot.com/'
LDL = MF + 'World%203%20-%20Long%20Division%20Lane/MathFoundations_LongDivisionLane_Lesson'
MM1 = MF + 'World%201%20-%20Multiplication%20Mountain/MathFoundations_MultiplicationMountain_Lesson1.html'


def load(who, n):
    return json.load(open(f'{NOV}/{who}_L{n:02d}.json'))


def dump(who, n, o):
    json.dump(o, open(f'{D}{who}_L{n:02d}.json', 'w'), ensure_ascii=False, indent=1)


def rep(s, old, new, count=1):
    assert s.count(old) == count, (old, s.count(old), s[:200])
    return s.replace(old, new)


def strings(o, fn):
    """apply fn to every string inside o (in place for dict/list), return new o"""
    if isinstance(o, dict):
        for k in o:
            o[k] = strings(o[k], fn)
        return o
    if isinstance(o, list):
        for i in range(len(o)):
            o[i] = strings(o[i], fn)
        return o
    if isinstance(o, str):
        return fn(o)
    return o


SL = re.compile(r'\b([Ss]lides? )(\d+)(?:(–| or | and )(\d+))?')


def bump(d, start, delta):
    """shift class-slide numbers >= start by delta in the teacher plan, notes, watch and the class-lesson notes"""
    changed = []

    def f(s):
        def g(m):
            a = int(m.group(2))
            a2 = a + delta if a >= start else a
            out = m.group(1) + str(a2)
            if m.group(4):
                b = int(m.group(4))
                out += m.group(3) + str(b + delta if b >= start else b)
            return out
        t = SL.sub(g, s)
        if t != s:
            changed.append((s[:70], t[:70]))
        return t
    for p in d['teacher']['plan']:
        p['do'] = f(p['do'])
    d['teacher']['notes'] = f(d['teacher']['notes'])
    d['teacher']['watch'] = [f(w) for w in d['teacher']['watch']]
    for s in d['teach']['slides']:
        if 'notes' in s:
            strings(s['notes'], f)
    return changed


ELA = '<span data-ela></span>'
L1111 = ' If it is locked, type 1111.'

# =====================================================================================================
# BRISTOL
# =====================================================================================================
W = 'bristol'

# ── L10 · Mon Dec 14 · Zoom ──────────────────────────────────────────────────────────────────────────
d = load(W, 10)
d['card']['desc'] = rep(d['card']['desc'], '(Tuesday, December 8)', '(Tuesday, December 15)')
d['teacher']['materials'][1] = rep(d['teacher']['materials'][1], '(ask Tia to set these out before the lesson)',
                                   '(send the play money and price tags home with her on Thursday, or ask Tia to set these out before the lesson)')
dump(W, 10, d)

# ── L11 · Tue Dec 15 · in person ─────────────────────────────────────────────────────────────────────
d = load(W, 11)
d['teacher']['notes'] = rep(d['teacher']['notes'],
    "This lesson's Practice and Packet are on Thursday's task list (Lesson 13), due Monday, so these nights stay doable. Times Table Trail Lesson 7 and the Week 3 reading are on the Lesson 16 winter-break list.",
    "This lesson's Practice and Packet are on Thursday's task list (Lesson 13), for Friday and Saturday, so these nights stay doable. Times Table Trail, Lessons 4 and 7 and the Week 3 reading are on the Lesson 13 winter-break list.")
dump(W, 11, d)

# ── L13 · Thu Dec 17 · in person · last lesson before the winter break ───────────────────────────────
d = load(W, 13)
n16 = load(W, 16)   # Nov 8 Lesson 16 carried the break wording
SYL = RF + 'KCE_RF_U8L3_Syllables.html'
W3 = PW + 'grade3/week3/reading.html'
d['card']['desc'] += ' It is her last lesson before the winter break, so the break work is light and the Holiday Gazette comes first.'
d['win'] += ' Have a happy break! ❄️'
d['tasks'] = [
 'Thursday night: do the <a href="lesson-13.html">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.',
 'Friday: do the <a href="practice-11.html">Lesson 11 Practice</a>. Then do the <a href="practice-13.html">Lesson 13 Practice</a>. Try to get 85 or more.',
 f'Saturday: do the <a href="packet-11.html">Lesson 11 Packet</a>, pages 1 and 2. {ELA}Then do the reading lesson <a href="{SYL}" target="_blank"><b>Reading Foundations: Syllables</b></a>. Clap the beats in each word and split big words into parts. Aim for 90.{L1111}',
 'Over the break: make the <a href="../projects/holiday.html"><b>Holiday Gazette</b></a> with your family. It comes first! You show it at <b>Lesson 14</b>, on Zoom.',
 f'First week of the break: do <b>page 1</b> of the <a href="packet-13.html">Lesson 13 Packet</a>. Save page 2. Then do <a href="{MF}world3/lesson4.html" target="_blank"><b>Times Table Trail, Lesson 4</b></a>. Say your trick for each fact.{L1111}',
 f'Second week of the break: do <b>Times Table Trail, Lesson 7</b> (link above, under <b>Also do</b>). {ELA}Then do the reading lesson <a href="{W3}" target="_blank"><b>Pathways Week 3 Reading: Sequencing &amp; Story Structure</b></a>. Tell the beginning, middle and end of a story. Aim for 85.{L1111}',
 "Both weeks of the break: read your book for <b>15 minutes</b> a day, 4 days a week. Look for words that end with <b>n't</b>.",
]
a_syl, a_ss = d['also'][0], d['also'][1]
assert a_syl['url'] == SYL and a_ss['label'].startswith('OPTIONAL')
a_syl['how'] = rep(a_syl['how'], 'Do it on Sunday', 'Do it on Saturday')
a_ttt7, a_w3 = copy.deepcopy(n16['also'][1]), copy.deepcopy(n16['also'][2])
assert 'Times Table Trail, Lesson 7' in a_ttt7['label'] and a_w3['url'] == W3
d['also'] = [a_syl, a_ttt7, a_w3, a_ss]
T = d['teacher']
T['objective'] += ' Last lesson before the winter break.'
assert T['materials'][3].startswith('Printed packet')
T['materials'][3] = "Printed packet (2 pages) to send home (page 1 is break work; page 2 is on Lesson 14's task list)"
T['materials'].append('To send home for Lesson 14 (on Zoom, after the break): 12 index cards, one word on each (I, you, he, she, it, we, they, am, are, is, will, have) and a few sticky notes, in an envelope')
assert T['plan'][13]['block'] == 'Wrap-up'
T['plan'][13] = {'time': '0:59–1:00', 'block': 'Break plan',
                 'do': 'Class slide 17. Show the task list: tonight, Friday and Saturday, then the first and second week of the break. The Holiday Gazette comes first. Lesson 14 is Monday, on Zoom, after the break.'}
T['notes'] = ("Last lesson before the winter break. Tonight: the After-Class Lesson (it ends with Show What You Know, 3 question sets that rotate on retakes). "
 "Friday: the Lesson 11 Practice and this lesson's Practice. Saturday: both pages of the Lesson 11 Packet and Reading Foundations: Syllables. "
 "The Holiday Gazette (Dec 20 – Jan 3) comes first; the break list is light and split into two weeks: page 1 of this Packet and Times Table Trail, Lesson 4 in the first week; "
 "Times Table Trail, Lesson 7 and the Pathways Week 3 reading in the second week (Times Table Trail, Lesson 5 is the optional stay-sharp pick on the Holiday Gazette card). Packet page 2 is on Lesson 14's task list. "
 "Lesson 14 (Monday, Jan 4, on Zoom) is the first lesson after the break: it opens with her Holiday Gazette pages, then the contraction families. "
 "Send the 12 word cards and a few sticky notes home with her today for it. "
 "If she scores under 85, she retakes Show What You Know (new set) on Friday; if she is still under 85, start Lesson 14 with 10 minutes of paper strips on camera (do not, is not, did not, can not). "
 "Engine note: the typed answers ignore apostrophes, so a typed answer without the apostrophe still counts. The apostrophe spot is checked by the multiple-choice items, the sort, and the packet.")
S = d['teach']['slides']
S[0]['notes']['say'] = rep(S[0]['notes']['say'], 'become one short word."', 'become one short word. This is our last lesson before the winter break!"')
S[2]['notes']['listen'] = rep(S[2]['notes']['listen'], 'note it for Monday.', 'note it for the next lesson.')
w = S[16]
assert w['kick'] == 'Wrap-up'
w['text'] = 'Winter break is here! ❄️'
w['prompts'].append(n16['teach']['slides'][15]['prompts'][3])
w['starters'].append(n16['teach']['slides'][15]['starters'][3])
assert 'Holiday Gazette' in w['prompts'][3]
w['notes']['do'] = ('Turn the screen away for the first question so she answers from memory. Then open the course page and show the task list: tonight, Friday and Saturday, '
                    'then the first week and the second week of the break. The Holiday Gazette comes first; the break list is light. Hand her the envelope with the word cards for Lesson 14. '
                    'Lesson 14 is Monday, on Zoom, after the break.')
w['notes']['say'] = ('"Tonight: the After-Class Lesson. Friday: the two Practice sets. Saturday: the Lesson 11 Packet and the reading lesson. Then one week at a time. '
                     'Your Holiday Gazette comes first. You show it to me at Lesson 14, on Zoom. Look for n\'t words when you read. Have a happy break!"')
dump(W, 13, d)

# ── L14 · Mon Jan 4 · Zoom · first lesson after the break (Holiday Gazette) ──────────────────────────
d = load(W, 14)
n17 = load(W, 17)   # Nov 8 Lesson 17 carried the welcome-back wording
d['card']['desc'] += ' It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b> pages.'
T = d['teacher']
T['objective'] += ' Her first lesson after the winter break, on Zoom: it opens with a short welcome back (her Holiday Gazette pages and a quick remember check of the not family).'
assert T['materials'][1].startswith('At her home (ask Tia to write them')
T['materials'][1] = 'At her home: the 12 word cards you sent home at Lesson 13 (I, you, he, she, it, we, they, am, are, is, will, have). If they are lost, ask Tia to write a new set before the lesson.'
assert T['materials'][4] == 'Her book'
T['materials'].insert(4, n17['teacher']['materials'][4])
assert 'Holiday Gazette' in T['materials'][4]
S = d['teach']['slides']
S.insert(1, copy.deepcopy(n17['teach']['slides'][1]))
assert S[1]['title'] == 'My Holiday Gazette'
bump(d, 2, 1)
S[0]['title'] = 'Welcome Back: Contraction Families'
S[0]['text'] = 'Welcome back from your break! 🎉 First, show your <b>Holiday Gazette</b>. Before the break you met the <b>not</b> family. <br>Today you meet <b>more families</b>! 👨‍👩‍👧'
S[0]['notes'] = {
 'do': 'Share your screen. Check that she has, next to her: the 12 word cards you sent home at Lesson 13 (I, you, he, she, it, we, they, am, are, is, will, have), sticky notes, paper or a small whiteboard, a marker, her book and her Holiday Gazette pages.',
 'say': '"Welcome back! Before the break you learned the not family. First, your Holiday Gazette. Then the families that go with I, you, he, she, it, we and they."',
 'ask': '"What do you remember from before the break? What is a contraction? What does the apostrophe do?"',
 'listen': 'Two words pushed together; the apostrophe takes the place of the missing letters. This is your quick remember check: note anything she could not say.'}
bt = S[2]
assert bt['kick'] == 'Book Talk'
bt['prompts'][0] = rep(bt['prompts'][0], 'since Thursday', 'over the break')
bt['starters'][0] = rep(bt['starters'][0], 'Since Thursday', 'Over the break')
bt['notes']['do'] = rep(bt['notes']['do'], 'About 6 minutes.', 'About 3 minutes (trimmed for the welcome back).')
S[3]['notes']['do'] = rep(S[3]['notes']['do'], "Check Thursday's After-Class score and her weekend work first.", 'Check her Lesson 13 After-Class score and her break work first.')
P = T['plan']
P[0] = {'time': '0:00–0:02', 'block': 'Welcome back',
        'do': 'Class slide 1. Share your screen. Welcome her back. Check her word cards, sticky notes, paper, book and Gazette pages. Quick remember check: What is a contraction? What does the apostrophe do?'}
P.insert(1, copy.deepcopy(n17['teacher']['plan'][1]))
assert P[1]['block'].startswith('Show and Tell') and P[1]['time'] == '0:02–0:06'
assert P[2]['block'] == 'Book Talk' and P[3]['time'] == '0:08–0:12'
P[2] = {'time': '0:06–0:09', 'block': 'Book Talk', 'do': "Class slide 3. Trimmed to 3 minutes for the welcome back. Her n't word from the book, and a sentence with I, he, she or they."}
P[3] = {'time': '0:09–0:12', 'block': 'Recall: the not family', 'do': 'Class slide 4. Trimmed to 3 minutes. Check her Lesson 13 After-Class score and her break work first. She spells; you type.'}
T['notes'] = ("This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> pages (River's Diary and her Tray Math), "
              "about 4 minutes, held up to the camera, and a quick remember check of the not family. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and Recall from 4 to 3. "
              + T['notes'])
dump(W, 14, d)

# ── L15 · Tue Jan 5 · in person ──────────────────────────────────────────────────────────────────────
d = load(W, 15)
T = d['teacher']
T['notes'] = rep(T['notes'], "(Lesson 16), for the break.", "(Lesson 16), for Thursday night and the weekend.")
T['materials'][5] = rep(T['materials'][5], "(it is on Thursday's task list, for the break)", "(it is on Thursday's task list, for Saturday)")
dump(W, 15, d)

# ── L16 · Thu Jan 7 · in person · an ordinary week again ─────────────────────────────────────────────
d = load(W, 16)
EEEA = RF + 'KCE_RF_U6L2_EEEA.html'
d['card']['desc'] = rep(d['card']['desc'], ' It is her last lesson before the winter break, so the break work is light and the Holiday Gazette comes first.', '')
d['win'] = rep(d['win'], ' Have a happy break! ❄️', '')
d['tasks'] = [
 'Thursday night: do the <a href="lesson-16.html">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.',
 'Thursday night: do the <a href="practice-15.html">Lesson 15 Practice</a>.',
 'Friday: do the <a href="practice-16.html">Lesson 16 Practice</a>. Try to get 85 or more.',
 'Saturday: do the <a href="packet-15.html">Lesson 15 Packet</a>, pages 1 and 2.',
 f'Sunday: do <b>page 1</b> of the <a href="packet-16.html">Lesson 16 Packet</a>. Save page 2. {ELA}Then do the reading lesson <a href="{EEEA}" target="_blank"><b>Reading Foundations: ee / ea</b></a>. Read and hear long e words spelled ee and ea. Aim for 90.{L1111}',
 'Friday, Saturday and Sunday: read your book for <b>15 minutes</b> each day. Look for words with <b>ea</b>.',
 'Lesson 17 is <b>Monday, on Zoom</b>. Keep your book next to you.',
]
a = d['also']
assert a[0]['url'] == EEEA and 'Lesson 7' in a[1]['label'] and 'Week 3' in a[2]['label']
a[0]['how'] = rep(a[0]['how'], 'Reading practice for the break. Do it in the first week of the break', 'Reading practice for this week. Do it on Sunday')
d['also'] = [a[0], a[3], a[4]]
T = d['teacher']
T['objective'] = rep(T['objective'], ' Last lesson before the winter break.', '')
T['materials'][3] = "Printed packet (2 pages) to send home (page 1 this weekend, page 2 on Monday's task list)"
T['materials'].append('To send home for Lesson 17 (Monday, on Zoom): 10 index cards (moon, food, pool, zoo, tooth, book, look, foot, wood, cook), in an envelope')
assert T['plan'][14]['block'] == 'Break plan'
T['plan'][14] = {'time': '0:58–1:00', 'block': 'Wrap-up', 'do': 'Class slide 16. Show the task list: Thursday night, Friday, Saturday and Sunday. Lesson 17 is Monday, on Zoom.'}
T['notes'] = ("Thursday night and the weekend carry the big homework of the week (the Lesson 15 Practice and Packet are on this list). Tonight: the After-Class Lesson "
 "(it ends with Show What You Know, 3 sets that rotate on retakes) and the Lesson 15 Practice. Packet page 2 is on Monday's task list (Lesson 17). "
 "Lesson 17 (Monday, on Zoom) is the oo team. Send the 10 oo index cards home with her today for it (moon, food, pool, zoo, tooth, book, look, foot, wood, cook). "
 "If she scores under 85, start Lesson 17 with 5 minutes of ea sticky notes on camera (seat/set, neat/net, read/red), then have her retake Show What You Know (new set) before the Lesson 17 After-Class Lesson. "
 "Use read only in the now sense this week (I like to read). Do not test ee spellings yet.")
S = d['teach']['slides']
S[0]['notes']['say'] = rep(S[0]['notes']['say'], ' This is our last lesson before the winter break!', '')
w = S[15]
assert w['kick'] == 'Wrap-up' and len(w['prompts']) == 4
w['title'] = 'Your plan before Monday'
w['text'] = 'Your next lesson is Lesson 17. It is Monday, on Zoom.'
w['prompts'][3] = 'What is the <b>first</b> thing you will do tonight?'
w['starters'][3] = 'First I will …'
w['notes'] = {
 'do': 'Turn the screen away for the first question. Then open the course page and show the task list. The homework is spread over Thursday night and the weekend. Hand her the Lesson 16 Packet and the envelope with the oo cards for Monday. Lesson 17 is Monday, on Zoom.',
 'say': '"Tonight: the After-Class Lesson and the Lesson 15 Practice. Friday: this Practice. Saturday: the Lesson 15 Packet. Sunday: page 1 of this Packet and the reading lesson. Read 15 minutes each day and look for ea words! On Monday we meet on Zoom."',
 'listen': 'Two vowels that make one sound; long e; try short e. She can name the first task.'}
dump(W, 16, d)

# ── L17 · Mon Jan 11 · Zoom · an ordinary Monday (no welcome back) ───────────────────────────────────
d = load(W, 17)
d['card']['desc'] = rep(d['card']['desc'], ' It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b> pages.', ' It is on Zoom: she sorts her oo cards at home.')
T = d['teacher']
T['objective'] = rep(T['objective'], ' Her first lesson after the winter break, on Zoom: it opens with a short welcome back (her Holiday Gazette pages and a quick remember check of ea).',
                     ' It is on Zoom: she works with her cards at home and says her answers; you tap and type.')
assert T['materials'][1].startswith('At her home (ask Tia to write them') and 'Holiday Gazette' in T['materials'][4]
T['materials'][1] = 'At her home: the 10 oo cards you sent home at Lesson 16 (moon, food, pool, zoo, tooth, book, look, foot, wood, cook). If they are lost, ask Tia to write a new set before the lesson.'
del T['materials'][4]
S = d['teach']['slides']
assert S[1]['title'] == 'My Holiday Gazette'
del S[1]
P = T['plan']
assert P[1]['block'].startswith('Show and Tell')
del P[1]
bump(d, 3, -1)
S[0]['title'] = 'Spelling Teams: oo'
S[0]['text'] = 'The <b>oo</b> team can say <b>two</b> sounds! 🌙📖'
S[0]['notes'] = {
 'do': 'Share your screen. Check that she has, next to her: the 10 oo cards you sent home at Lesson 16 (moon, food, pool, zoo, tooth, book, look, foot, wood, cook), paper or a small whiteboard and a marker, a small mirror if she has one, and her book.',
 'say': '"On Thursday you learned the ea team. Today: the oo team. It is a little tricky: it can say two sounds."',
 'ask': '"What does the ea team usually say?"',
 'listen': 'Long e.'}
bt = S[1]
assert bt['kick'] == 'Book Talk'
bt['prompts'][0] = rep(bt['prompts'][0], 'over the break', 'since Thursday')
bt['starters'][0] = rep(bt['starters'][0], 'Over the break', 'Since Thursday')
bt['notes']['do'] = rep(bt['notes']['do'], 'About 3 minutes (trimmed for the welcome back).', 'About 6 minutes.')
S[2]['notes']['do'] = rep(S[2]['notes']['do'], 'and her break work first', 'and her weekend work first')
P[0] = {'time': '0:00–0:02', 'block': 'Hello', 'do': 'Class slide 1. Share your screen. Check her oo cards, paper and book. What does the ea team say?'}
assert P[1]['block'] == 'Book Talk' and P[2]['block'] == 'Recall: ea' and P[3]['time'] == '0:11–0:15'
P[1] = {'time': '0:02–0:08', 'block': 'Book Talk', 'do': 'Class slide 2. What she read since Thursday; an ea word and an oo word from her book.'}
P[2] = {'time': '0:08–0:11', 'block': 'Recall: ea', 'do': 'Class slide 3. Check her Lesson 16 After-Class score and her weekend work first. She says each answer; you type.'}
i = T['notes'].index('Tonight is light:')
T['notes'] = T['notes'][i:]
dump(W, 17, d)

# ── L18 · Tue Jan 12 · in person: the Nov 8 version already fits (Lesson 19 is Thursday) ─────────────
dump(W, 18, load(W, 18))

# =====================================================================================================
# BAILEY
# =====================================================================================================
W = 'bailey'

# ── L10 · Mon Dec 14 · Zoom ──────────────────────────────────────────────────────────────────────────
d = load(W, 10)
d['teacher']['materials'][2] = rep(d['teacher']['materials'][2], '(ask Tia to set out before the lesson)',
                                   '(send a bag of 50 beans home with her on Thursday, or ask Tia to set these out before the lesson)')
dump(W, 10, d)

# ── L11 · Tue Dec 15 · in person ─────────────────────────────────────────────────────────────────────
d = load(W, 11)
d['card']['desc'] = rep(d['card']['desc'], '; Division Station Lesson 5 and Nonfiction Ninja are on the Lesson 16 winter-break list.',
                        '; the extra lessons from this unit are on the Lesson 13 winter-break list.')
d['teacher']['notes'] += (' Division Station, Lessons 4 and 5, Reading Power: Summarizing Nonfiction and Pathways Week 13 Reading '
                          'are on the Lesson 13 winter-break list.')
dump(W, 11, d)

# ── L13 · Thu Dec 17 · in person · last lesson before the winter break ───────────────────────────────
d = load(W, 13)
n16 = load(W, 16)
W1 = PW + 'grade4-5/week1/reading.html'
W13 = PW + 'grade4-5/week13/reading.html'
SUM = RP + 'KCE_RP_U7L7_Summarize.html'
NIN = RP + 'KCE_RP_U7L8_NonfictionNinja.html'
DS4, DS5 = MF + 'world4/lesson4.html', MF + 'world4/lesson5.html'
d['card']['desc'] += ' It is her last lesson before the winter break: the break work is spread over two weeks, alongside the Holiday Gazette.'
d['win'] += ' Enjoy your break! ❄️'
d['tasks'] = [
 'Thursday night: do the <a href="lesson-13.html">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.',
 'Friday: do the <a href="practice-13.html">Lesson 13 Practice</a>. Then do the <a href="practice-11.html">Lesson 11 Practice</a>.',
 f'Saturday: print the <a href="packet-11.html">Lesson 11 Packet</a> and do both pages. {ELA}Then do the reading lesson <a href="{W1}" target="_blank"><b>Pathways Week 1 Reading: The Line Around the Block</b></a>. Figure out how a character feels from what they do. Aim for 85.{L1111}',
 f'First week of the break: print the <a href="packet-13.html">Lesson 13 Packet</a> and do page 1 only. Save page 2 for Lesson 14. Then do <a href="{DS4}" target="_blank">Division Station, Lesson 4</a> and <a href="{LDL}1.html" target="_blank">Long Division Lane, Lesson 1</a>. If one is locked, type 1111.',
 f'{ELA}First week of the break: do the reading lesson <a href="{SUM}" target="_blank"><b>Reading Power: Summarizing Nonfiction</b></a>. Sum up a nonfiction text in a few sentences. Aim for 90.{L1111}',
 f'Second week of the break: do <a href="{LDL}2.html" target="_blank">Long Division Lane, Lesson 2</a> and <a href="{DS5}" target="_blank">Division Station, Lesson 5</a>. {ELA}Then do the reading lessons <a href="{W13}" target="_blank"><b>Pathways Week 13 Reading: Poems from the Clouds</b></a> and <a href="{NIN}" target="_blank"><b>Reading Power: Nonfiction Ninja</b></a>. If one is locked, type 1111.',
 'Every week of the break: read <i>How to Train Your Dragon</i> for 15 minutes a day. Find a moment when a character is <b>cautious</b>. The <a href="../projects/holiday.html">Holiday Gazette</a> comes first; you show it at <b>Lesson 14</b> on Zoom.',
]
a_w1, a_ss = d['also'][0], d['also'][1]
assert a_w1['url'] == W1 and a_ss['label'].startswith('OPTIONAL')
a_w1['how'] = rep(a_w1['how'], 'Do it on Sunday', 'Do it on Saturday')
na = n16['also']
assert na[1]['url'] == LDL + '1.html' and na[2]['url'] == LDL + '2.html' and na[4]['url'] == DS5 and na[5]['url'] == NIN
d['also'] = [a_w1, copy.deepcopy(na[1]), copy.deepcopy(na[2]), copy.deepcopy(na[4]), copy.deepcopy(na[5]), a_ss]
T = d['teacher']
T['objective'] += ' Last lesson before the winter break.'
assert T['materials'][5].startswith('Packet (2 pages)')
T['materials'][5] = "Packet (2 pages): print it to send home; page 1 over the break, page 2 on Lesson 14's task list"
T['materials'].append('To send home for Lesson 14 (on Zoom, after the break): play money ($100, $10 and $1 bills; paper bills are fine), in an envelope')
assert T['plan'][13]['block'] == 'Wrap-up'
T['plan'][13] = {'time': '0:59–1:00', 'block': 'Wrap-up and break plan',
                 'do': 'Class slide 18. Course page: tonight, Friday and Saturday, then the Lesson 13 break list (first week, second week) and the Holiday Gazette card. Lesson 14 is Monday, on Zoom, after the break.'}
T['notes'] = ("Last lesson before the winter break. The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. "
 "If she scores under 90, she redoes the Lesson 13 Practice on Friday and retakes Show What You Know (a brand-new question set). Check her Formspree scores before Lesson 14 (Monday, Jan 4, on Zoom). "
 "If the misses are still there, spend 8 minutes in Lesson 14, after the Holiday Gazette, on 2-digit long division with coins or bills at home on camera (72 ÷ 3 and 85 ÷ 5), saying each step out loud. "
 "Friday and Saturday carry the Lesson 11 Practice and Packet and Pathways Week 1 Reading. The Holiday Gazette (Dec 20 – Jan 3) comes first; the break list is split into the first and second week "
 "(page 1 of the Lesson 13 Packet, Division Station, Lessons 4 and 5, Long Division Lane, Lessons 1 and 2, and three reading lessons; Multiplication Mountain, Lesson 1 is an optional stay-sharp pick on the Holiday Gazette card). "
 "Page 2 of the Lesson 13 Packet is on Lesson 14's task list. Lesson 14 builds directly on today: the same four steps with 3-digit numbers. "
 "Send play money home with her today for it; she also needs 8 paper plates.")
S = d['teach']['slides']
S[0]['notes']['say'] += ' This is our last lesson before the winter break!'
w = S[17]
assert w['kick'] == 'Wrap-up' and len(w['steps']) == 4
w['title'] = 'Your break plan'
w['text'] = ('You learned <b>long division</b>: divide, multiply, subtract, bring down, and repeat. Next is <b>Lesson 14</b>, after the break. '
             'The <b>Holiday Gazette</b> family project comes first.')
w['steps'] = [
 w['steps'][0],
 {'text': '<b>Friday and Saturday:</b> the Lesson 13 Practice, the Lesson 11 Practice, the Lesson 11 Packet and the Pathways reading lesson.'},
 {'text': '<b>First week of the break:</b> page 1 of the Lesson 13 Packet, Division Station, Lesson 4, Long Division Lane, Lesson 1 and a Reading Power lesson.'},
 {'text': '<b>Second week of the break:</b> Long Division Lane, Lesson 2, Division Station, Lesson 5 and two reading lessons. <b>Every week:</b> read 15 minutes a day.'}]
w['tip'] = 'A little each week is enough. Keep your long division paper for Lesson 14. Enjoy the holidays!'
w['notes']['do'] = ('Open the course page and go through the Lesson 13 task list with her (and with Tia if she is there). Point out the Holiday Gazette card too. '
                    'Hand her the envelope with the play money for Lesson 14. Lesson 14 is Monday, on Zoom, after the break.')
w['notes']['say'] = ('"Tonight one thing, then Friday and Saturday. After that, a little each week of the break, not all at once. '
                     'The Holiday Gazette comes first, and you present it at Lesson 14, on Zoom. Have a great break!"')
dump(W, 13, d)

# ── L14 · Mon Jan 4 · Zoom · first lesson after the break (Holiday Gazette) ──────────────────────────
d = load(W, 14)
n17 = load(W, 17)
d['card']['desc'] += ' It is her first lesson after the winter break, so it opens with her <b>Holiday Gazette</b>.'
T = d['teacher']
T['objective'] += ' Her first lesson after the winter break, on Zoom: it opens with a short welcome back (her Holiday Gazette and a quick remember check of the four steps).'
assert T['materials'][2].startswith("At Bailey's home (ask Tia to set out") and T['materials'][5].startswith('Her book')
T['materials'][2] = "At Bailey's home: the play money you sent home at Lesson 13 ($100, $10 and $1 bills; paper bills are fine), or base-ten blocks (about 6 flats, 15 rods, 20 units)"
T['materials'].insert(5, n17['teacher']['materials'][5])
assert 'Holiday Gazette' in T['materials'][5]
S = d['teach']['slides']
S.insert(1, copy.deepcopy(n17['teach']['slides'][1]))
assert S[1]['title'] == 'The Holiday Gazette'
bump(d, 2, 1)
S[0]['title'] = 'Welcome Back! Bigger Numbers, Same Four Steps'
S[0]['text'] = ('Welcome back from your break! 🎉 First, present your <b>Holiday Gazette</b>. Before the break you did long division with 2-digit numbers. '
                'Today the numbers have <b>3 digits</b>. Good news: the steps are exactly the same. You just do them one more time.')
S[0]['notes'] = {
 'do': 'Share your screen. Check that she has, next to her: the play money you sent home at Lesson 13 ($100, $10 and $1 bills) or base-ten blocks (about 6 flats, 15 rods and 20 units), 8 paper plates, paper and a pencil, her book, and her Holiday Gazette. Write Divide · Multiply · Subtract · Bring down on your whiteboard and keep it on camera. If she uses money: a $100 bill is a flat, a $10 bill is a rod, a $1 bill is a unit.',
 'say': '"Welcome back! First, your Holiday Gazette. Then long division again. You already know every step. Today we just walk a longer road. One step at a time, and I will cheer for every single one."',
 'ask': '"What do you remember from before the break? What are the four steps, in order?" (Divide, multiply, subtract, bring down.) (Check her Lesson 13 score and her break work before class.)'}
bt = S[2]
assert bt['kick'] == 'Book Talk'
bt['prompts'][0] = rep(bt['prompts'][0], 'since Thursday', 'over the break')
bt['starters'][0] = rep(bt['starters'][0], 'Since Thursday', 'Over the break')
bt['notes']['do'] = '3 minutes (trimmed for the welcome back). Use prompts 1 and 2; she can hold the book up to the camera.'
assert S[3]['title'] == "Thursday's long division"
S[3]['title'] = 'Before the break: long division'
P = T['plan']
P[0] = {'time': '0:00–0:02', 'block': 'Welcome back',
        'do': 'Class slide 1. Share your screen. Welcome her back. Check the play money or blocks, plates, paper and her Gazette at her table; your whiteboard on camera. Quick remember check: the four steps, in order.'}
P.insert(1, copy.deepcopy(n17['teacher']['plan'][1]))
assert P[1]['block'].startswith('Show and Tell') and P[2]['block'] == 'Book Talk' and P[3]['time'] == '0:08–0:11' and P[4]['time'] == '0:11–0:16'
P[2] = {'time': '0:06–0:09', 'block': 'Book Talk', 'do': 'Class slide 3. Trimmed to 3 minutes for the welcome back. What happened over the break, Hiccup and Toothless (better or worse, with proof).'}
P[3] = {'time': '0:09–0:11', 'block': 'Warm-up', 'do': 'Class slide 4. Trimmed to 2 minutes. Check her Lesson 13 score and break work first. 90 ÷ 2 and 70 ÷ 2 on paper, held up to the camera; fix any skipped bring-down now.'}
T['notes'] = ("This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> (the front-page story and the Kindness Report), "
              "about 4 minutes, held up to the camera, and a quick remember check. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and the warm-up from 3 to 2. "
              + T['notes'])
dump(W, 14, d)

# ── L15 · Tue Jan 5 · in person ──────────────────────────────────────────────────────────────────────
d = load(W, 15)
T = d['teacher']
T['materials'][6] = rep(T['materials'][6], "it is assigned on Thursday's task list (for the break)", "it is assigned on Thursday's task list (for the weekend)")
T['notes'] = rep(T['notes'], "and Long Division Lane Lessons 1, 2 and 4, are on Thursday's task list (Lesson 16, for the break).",
                 "and Long Division Lane, Lesson 4, are on Thursday's task list (Lesson 16), for the weekend.")
dump(W, 15, d)

# ── L16 · Thu Jan 7 · in person · an ordinary week again ─────────────────────────────────────────────
d = load(W, 16)
MORPH = RP + 'KCE_RP_U8L2_MorphContext.html'
d['card']['desc'] = rep(d['card']['desc'], ' It is her last lesson before the winter break: the break work is spread over two weeks, alongside the Holiday Gazette.', '')
d['win'] = rep(d['win'], ' Enjoy your break! ❄️', '')
d['tasks'] = [
 'Thursday night: do the <a href="lesson-16.html">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.',
 'Friday: do the <a href="practice-16.html">Lesson 16 Practice</a>. Then do the <a href="practice-15.html">Lesson 15 Practice</a>.',
 f'Saturday: print the <a href="packet-15.html">Lesson 15 Packet</a> and do both pages. Then do <a href="{LDL}4.html" target="_blank">Long Division Lane, Lesson 4</a>.{L1111}',
 f'Sunday: print the <a href="packet-16.html">Lesson 16 Packet</a> and do page 1 only. Save page 2 for next week. {ELA}Then do the reading lesson <a href="{MORPH}" target="_blank"><b>Reading Power: Prefixes &amp; Suffixes in Context</b></a>. Use word parts to figure out what new words mean. Aim for 90.{L1111}',
 'Friday, Saturday and Sunday: read <i>How to Train Your Dragon</i> for 15 minutes each day. Find a moment when a character is <b>stubborn</b>.',
 'Lesson 17 is <b>Monday, on Zoom</b>. Keep your long division paper next to you.',
]
a = d['also']
assert a[0]['url'] == MORPH and a[3]['url'] == LDL + '4.html' and a[6]['label'].startswith('OPTIONAL') and a[7]['label'].startswith('OPTIONAL')
a[0]['how'] = rep(a[0]['how'], 'Reading practice for the break. Do it in the first week of the break', 'Reading practice for this week. Do it on Sunday')
a[3]['how'] = rep(a[3]['how'], 'Do the whole lesson in the second week of the break.', 'Do the whole lesson on Saturday.')
d['also'] = [a[0], a[3], a[6], a[7]]
T = d['teacher']
T['objective'] = rep(T['objective'], ' Last lesson before the winter break.', '')
T['materials'][5] = "Packet (2 pages): print it to send home; page 1 over the weekend, page 2 next week (on Monday's task list)"
T['materials'].append('To send home for Lesson 17 (Monday, on Zoom): 50 dried beans in a bag and 3 sticky notes')
assert T['plan'][-1]['block'] == 'Wrap-up and break plan'
T['plan'][-1] = {'time': '0:59–1:00', 'block': 'Wrap-up', 'do': 'Class slide 18. Course page: Thursday night, Friday, Saturday and Sunday tasks. Lesson 17 is Monday, on Zoom.'}
T['notes'] = ("The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Monday. "
 "If it is under 90, open Monday's class (Lesson 17, on Zoom) with 8 minutes on the remainder rule and the check (97 ÷ 4 and 86 ÷ 3 with beans and cups on camera), then have her retake (she gets a brand-new question set). "
 "Thursday night and the weekend carry the big homework of the week: the Lesson 15 Practice and Packet and Long Division Lane, Lesson 4 are on this list. "
 "Page 2 of the Lesson 16 Packet is on Monday's task list (Lesson 17). Lesson 17 builds directly on today: what a remainder means in a story. "
 "Send 50 beans and 3 sticky notes home with her today for it; she also needs 8 cups.")
S = d['teach']['slides']
S[0]['notes']['say'] = rep(S[0]['notes']['say'], ' This is our last lesson before the winter break!', '')
w = S[-1]
assert w['kick'] == 'Wrap-up' and w['title'] == 'Your break plan'
w['title'] = 'Your plan until Monday'
w['text'] = 'When long division does not come out even, the last leftover is the <b>remainder</b>. It is always smaller than the divisor.'
w['steps'] = [
 w['steps'][0],
 {'text': '<b>Friday to Sunday:</b> the Lesson 16 Practice, the Lesson 15 Practice, the Lesson 15 Packet, Long Division Lane, Lesson 4, page 1 of the Lesson 16 Packet, and the Reading Power lesson.'},
 {'text': '<b>Friday, Saturday and Sunday:</b> read 15 minutes each day.'},
 {'text': '<b>Monday on Zoom:</b> Lesson 17, what a remainder means in a story.'}]
w['tip'] = 'Keep your long division paper next to you on Monday.'
w['notes']['do'] = 'Open the course page and go through the Lesson 16 task list with her (and with Tia if she is there). Hand her the bag of beans and the sticky notes for Monday. Lesson 17 is Monday, on Zoom.'
w['notes']['say'] = '"It looks like a lot, so we split it over the weekend. Tonight one thing, then a little each day. Monday we meet on Zoom."'
dump(W, 16, d)

# ── L17 · Mon Jan 11 · Zoom · an ordinary Monday (no welcome back) ───────────────────────────────────
d = load(W, 17)
d['card']['desc'] = rep(d['card']['desc'], ' It is her first lesson after the winter break, so it opens with her <b>Holiday Gazette</b>.', '')
d['win'] = rep(d['win'], ' Welcome back!', '')
T = d['teacher']
T['objective'] = rep(T['objective'], ' Her first lesson after the winter break, on Zoom: it opens with a short welcome back (her Holiday Gazette and a quick remember check).',
                     ' It is on Zoom: she handles the beans and cups at home and says her answers; you type.')
assert T['materials'][2].startswith("At Bailey's home (ask Tia to set out") and 'Holiday Gazette' in T['materials'][5]
T['materials'][2] = "At Bailey's home: the 50 dried beans you sent home at Lesson 16, and 8 cups (the boats)"
del T['materials'][5]
S = d['teach']['slides']
assert S[1]['title'] == 'The Holiday Gazette'
del S[1]
P = T['plan']
assert P[1]['block'].startswith('Show and Tell')
del P[1]
bump(d, 3, -1)
S[0]['title'] = 'What Do I Do with the Remainder?'
S[0]['text'] = ('On Thursday you found remainders. Today you decide what a remainder <b>means</b> in a story. '
                'Sometimes you round up, sometimes you drop it, and sometimes the remainder is the answer.')
S[0]['notes'] = {
 'do': 'Share your screen. Check that she has, next to her: the 50 dried beans you sent home at Lesson 16, 8 cups (the boats), 3 sticky notes labeled <b>Round up</b>, <b>Drop it</b> and <b>Remainder is the answer</b>, paper and a pencil, and her book. Keep your whiteboard in view of your camera.',
 'say': '"Same division, three different answers. Today the story decides, and you are the one who reads the story."',
 'ask': '"How did Thursday night\'s Show What You Know go? What is the maximum remainder when you divide by 8?" (7.) (Check her Lesson 16 score and the weekend work before class.)'}
bt = S[1]
assert bt['kick'] == 'Book Talk'
bt['prompts'][0] = rep(bt['prompts'][0], 'over the break', 'since Thursday')
bt['starters'][0] = rep(bt['starters'][0], 'Over the break', 'Since Thursday')
bt['notes']['do'] = '6 minutes. She holds the book and finds the page; she can hold it up to the camera.'
assert S[2]['title'] == 'Before the break: long division'
S[2]['title'] = "Thursday's long division"
P[0] = {'time': '0:00–0:02', 'block': 'Hello and materials',
        'do': "Class slide 1. Share your screen. Beans, cups, sticky notes and paper at her table; your whiteboard on camera. Ask about Thursday night's check; maximum remainder for ÷ 8."}
assert P[1]['block'] == 'Book Talk' and P[2]['block'] == 'Warm-up' and P[3]['time'] == '0:11–0:16'
P[1] = {'time': '0:02–0:08', 'block': 'Book Talk', 'do': 'Class slide 2. What happened since Thursday, how the sea matters, a scene described with three details.'}
P[2] = {'time': '0:08–0:11', 'block': 'Warm-up', 'do': 'Class slide 3. Check her Lesson 16 score and weekend work first. 85 ÷ 6 and the check for 73 ÷ 2. She says each answer; you type.'}
i = T['notes'].index('Bailey takes Show What You Know')
T['notes'] = T['notes'][i:]
dump(W, 17, d)

# ── L18 · Tue Jan 12 · in person: the Nov 8 version already fits (Lesson 19 is Thursday) ─────────────
dump(W, 18, load(W, 18))
print('rewrite done')

# ── Winter stay-sharp picks (Holiday Gazette card): the break now follows Lesson 13, so Bailey has not met
# 3-digit long division or remainders yet. Her week 2 pick changes from the Long Division Lane capstone
# (re-home it after Lesson 18) to Multiplication Mountain, Lesson 1 (area model review).
bw = json.load(open(D + 'breakwork.json'))
wk = bw['bailey']['holiday.html'][1]
assert len(wk['items']) == 1 and 'Capstone' in wk['items'][0]['label'] or 'Multiplication Mountain' in wk['items'][0]['label']
wk['items'] = [{'label': 'Multiplication Mountain, Lesson 1: Meet the Area Model', 'url': MM1, 'kind': 'math'}]
json.dump(bw, open(D + 'breakwork.json', 'w'), ensure_ascii=False, indent=1)
print('breakwork done')

# ── The optional winter Holiday Culture lesson belongs with the last lesson before the break (now Lesson 13).
for who in ('bristol', 'bailey'):
    l18 = json.load(open(f'{D}{who}_L18.json')); l13 = json.load(open(f'{D}{who}_L13.json'))
    hol = [a for a in l18['also'] if a['label'].startswith('OPTIONAL · Holiday Culture')]
    assert len(hol) == 1 and not any('Holiday Culture' in a['label'] for a in l13['also'])
    l18['also'] = [a for a in l18['also'] if a is not hol[0]]
    l13['also'].append(hol[0])
    dump(who, 18, l18); dump(who, 13, l13)
print('holiday culture moved')

# =====================================================================================================
# Fixes from the independent review (Dec 8)
# =====================================================================================================
def L(who, n): return json.load(open(f'{D}{who}_L{n:02d}.json'))

# ── Bailey L13: lighter break list, Holiday Gazette first ────────────────────────────────────────────
d = L('bailey', 13)
t = d['tasks']
d['tasks'] = [t[0], t[1], t[2],
 'Over the break: make the <a href="../projects/holiday.html"><b>Holiday Gazette</b></a> with your family. It comes first! You show it at <b>Lesson 14</b>, on Zoom.',
 f'First week of the break: print the <a href="packet-13.html">Lesson 13 Packet</a> and do page 1 only. Save page 2 for Lesson 14. Then do <a href="{LDL}1.html" target="_blank">Long Division Lane, Lesson 1</a>. {ELA}Then do the reading lesson <a href="{SUM}" target="_blank"><b>Reading Power: Summarizing Nonfiction</b></a>. Sum up a nonfiction text in a few sentences. Aim for 90. If one is locked, type 1111.',
 f'Second week of the break: do <a href="{LDL}2.html" target="_blank">Long Division Lane, Lesson 2</a>. {ELA}Then do the reading lesson <a href="{W13}" target="_blank"><b>Pathways Week 13 Reading: Poems from the Clouds</b></a>. Read poems closely and talk about word choice. Aim for 85. If one is locked, type 1111.',
 'Both weeks of the break: read <i>How to Train Your Dragon</i> for 15 minutes a day, 4 days a week. Find a moment when a character is <b>cautious</b>.']
a = d['also']
assert a[1]['url'] == LDL + '1.html' and a[2]['url'] == LDL + '2.html' and a[3]['url'] == DS5 and a[4]['url'] == NIN
a[2]['how'] = rep(a[2]['how'], 'Do the whole lesson in the first week of the break, after Lesson 1.', 'Do the whole lesson in the second week of the break.')
d['also'] = [a[0], a[1], a[2]] + a[5:]
T = d['teacher']
T['notes'] = rep(T['notes'], "(page 1 of the Lesson 13 Packet, Division Station, Lessons 4 and 5, Long Division Lane, Lessons 1 and 2, and three reading lessons; Multiplication Mountain, Lesson 1 is an optional stay-sharp pick on the Holiday Gazette card). ",
 "and kept light: page 1 of the Lesson 13 Packet, Long Division Lane, Lesson 1 and Reading Power: Summarizing Nonfiction in the first week; Long Division Lane, Lesson 2 and Pathways Week 13 Reading in the second week. Division Station, Lessons 4 and 5 and Multiplication Mountain, Lesson 1 are optional stay-sharp picks on the Holiday Gazette card. ")
w = d['teach']['slides'][17]
w['steps'][2] = {'text': '<b>First week of the break:</b> page 1 of the Lesson 13 Packet, Long Division Lane, Lesson 1 and a Reading Power lesson.'}
w['steps'][3] = {'text': '<b>Second week of the break:</b> Long Division Lane, Lesson 2 and a Pathways reading lesson. <b>Both weeks:</b> read 15 minutes a day, 4 days a week.'}
s0 = d['teach']['slides'][0]['notes']
s0['say'] = rep(s0['say'], 'for every step." This is our last lesson before the winter break!', 'for every step. This is our last lesson before the winter break!"')
dump('bailey', 13, d)
bw = json.load(open(D + 'breakwork.json'))
h = bw['bailey']['holiday.html']
h[0]['items'] = [i for i in h[0]['items'] if 'Division Station' not in i['label']] + [{'label': 'Division Station, Lesson 4: Division Facts for 6, 7, 8 and 9', 'url': DS4, 'kind': 'math'}]
h[1]['items'] = [i for i in h[1]['items'] if 'Division Station' not in i['label']] + [{'label': 'Division Station, Lesson 5: Fact Families', 'url': DS5, 'kind': 'math'}]
json.dump(bw, open(D + 'breakwork.json', 'w'), ensure_ascii=False, indent=1)

# ── Bailey L11 ───────────────────────────────────────────────────────────────────────────────────────
d = L('bailey', 11)
d['card']['desc'] = rep(d['card']['desc'], '; the extra lessons from this unit are on the Lesson 13 winter-break list.', '; two reading lessons from this unit are on the Lesson 13 winter-break list.')
d['teacher']['notes'] = rep(d['teacher']['notes'], ' Division Station, Lessons 4 and 5, Reading Power: Summarizing Nonfiction and Pathways Week 13 Reading are on the Lesson 13 winter-break list.',
 ' Reading Power: Summarizing Nonfiction and Pathways Week 13 Reading are on the Lesson 13 winter-break list; Division Station, Lessons 4 and 5 are optional stay-sharp picks on the Holiday Gazette card. Reading Power: Nonfiction Ninja is not assigned yet; place it when Lesson 19 onward is built.')
d['tasks'][2] = rep(d['tasks'][2], 'Bring your fact family cards.', 'Bring your book.')
d['teach']['slides'][14]['tip'] = 'Keep your fact family cards at home. They help with every division fact.'
dump('bailey', 11, d)

# ── Bailey L14: day reference, out-of-practice watch line ────────────────────────────────────────────
d = L('bailey', 14)
n = d['teach']['slides'][5]['notes']
n['listen'] = rep(n['listen'], 'became ones on Thursday.', 'became ones in Lesson 13, before the break.')
d['teacher']['watch'].append('"I can\'t do it" right after the break, when she is out of practice. Ask only for the first step, praise it out loud, then the next.')
dump('bailey', 14, d)

# ── Bailey L18: no longer right after the break ──────────────────────────────────────────────────────
d = L('bailey', 18)
T = d['teacher']
T['watch'][5] = '"I can\'t do it" on a long problem. Ask only for the first step, praise it out loud, then the next.'
T['objective'] = rep(T['objective'], 'Bailey proves Week 7 ', 'Bailey proves Week 6 ')
n = d['teach']['slides'][3]['notes']
n['say'] = rep(n['say'], 'and festive for the holidays."', 'and festive, a word for celebrations."')
t = d['tasks']
assert t[3].startswith('Saturday:') and t[4].startswith(ELA + 'Saturday:') and t[5].startswith('Sunday:') and t[6].startswith('Lesson 19')
d['tasks'] = [t[0], t[1], t[2], t[6],
              t[3].replace('Saturday:', 'Saturday, after Lesson 19:', 1), t[4].replace('Saturday:', 'Saturday, after Lesson 19:', 1), t[5].replace('Sunday:', 'Sunday, after Lesson 19:', 1)]
dump('bailey', 18, d)
d = L('bailey', 10)
d['teacher']['notes'] = rep(d['teacher']['notes'], 'remainders come back in full in Week 7.', 'remainders come back in full in Week 6 (Lessons 16–18).')
dump('bailey', 10, d)

# ── Lesson 15: only page 1 of the Lesson 13 Packet is due by then ────────────────────────────────────
d = L('bristol', 15)
n = d['teach']['slides'][2]['notes']
n['listen'] = rep(n['listen'], 'Look at her Lesson 13 packet page 2 (if she brought it)', 'Look at her Lesson 13 packet page 1 (break work, if she brought it)')
dump('bristol', 15, d)
d = L('bailey', 15)
p0 = d['teacher']['plan'][0]
p0['do'] = rep(p0['do'], "Ask about Monday's check and the Lesson 13 packet.", "Ask about Monday's check and page 1 of the Lesson 13 Packet (break work).")
n = d['teach']['slides'][0]['notes']
n['ask'] = rep(n['ask'], 'Did the Lesson 13 packet feel easy or hard?', 'Did page 1 of the Lesson 13 Packet feel easy or hard?')
dump('bailey', 15, d)

# ── Bristol L11: packet date, and the retake fallback (Lesson 13 has no spare half hour) ─────────────
d = L('bristol', 11)
T = d['teacher']
T['materials'][4] = rep(T['materials'][4], "(it is on Thursday's task list, due Monday)", "(it is on Thursday's task list, for Saturday)")
d['tasks'][1] = rep(d['tasks'][1], 'Not done yet? Do it with Jonathan on Thursday.', 'Not done yet? Jonathan will tell you when.')
T['notes'] = rep(T['notes'], 'Otherwise do it with her at Lesson 13 (Thursday) (the task list tells Tia it is done with you, not alone).',
                 'Otherwise do it with her right after class on Thursday (Lesson 13 itself is a full hour), or at Lesson 15, the first in-person lesson in January (the task list tells Tia it is done with you, not alone).')
dump('bristol', 11, d)

# ── Bristol: week numbers match the course page (Lessons 13–15 = Week 5, Lessons 16–18 = Week 6) ─────
for n_, a_, b_ in ((13, 'Week 6 Day 1', 'Week 5 Day 1'), (14, 'Week 6 Day 2', 'Week 5 Day 2'), (15, 'Week 6 Day 3', 'Week 5 Day 3'),
                   (16, 'Week 7 Day 1', 'Week 6 Day 1'), (17, 'Week 7 Day 2', 'Week 6 Day 2'), (18, 'Week 7 Day 3', 'Week 6 Day 3')):
    d = L('bristol', n_)
    d['teacher']['objective'] = rep(d['teacher']['objective'], a_, b_)
    dump('bristol', n_, d)

# ── Bristol L18: weekend items anchored after Lesson 19 ──────────────────────────────────────────────
d = L('bristol', 18)
t = d['tasks']
assert t[3].startswith('Saturday:') and t[4].startswith('Sunday:') and t[5].startswith('Lesson 19')
d['tasks'] = [t[0], t[1], t[2], t[5], t[3].replace('Saturday:', 'Saturday, after Lesson 19:', 1),
              rep(t[4].replace('Sunday:', 'Sunday, after Lesson 19:', 1), 'Show it to Jonathan at your next lesson.', 'Hold it up to the camera at Lesson 20 on Monday.')]
dump('bristol', 18, d)

# ── Zoom class lessons: on-screen wording says who taps and types ────────────────────────────────────
def zfix(who, n_, edits):
    d = L(who, n_)
    for path, old, new in edits:
        o = d['teach']['slides']
        for k in path[:-1]:
            o = o[k]
        o[path[-1]] = rep(o[path[-1]], old, new)
    dump(who, n_, d)
TAP = ('Tap each card to flip it.', 'Jonathan flips each card.')
zfix('bristol', 10, [((4, 'text'), *TAP), ((7, 'notes', 'listen'), 'point to each plate and ask what is on it', 'ask her to point to each plate and say what is on it')])
zfix('bristol', 17, [((12, 'items', 0, 'q'), 'Type <b>moon</b> or <b>book</b>.', 'Say <b>moon</b> or <b>book</b>.'), ((12, 'items', 1, 'q'), 'Type <b>moon</b> or <b>book</b>.', 'Say <b>moon</b> or <b>book</b>.')])
zfix('bailey', 10, [((3, 'text'), *TAP), ((2, 'items', 0, 'q'), 'Type it.', 'Say it.'), ((14, 'items', 2, 'q'), 'Type a number.', 'Say a number.')])
zfix('bailey', 14, [((4, 'text'), *TAP)])
zfix('bailey', 17, [((3, 'text'), *TAP)])
print('review fixes done')
