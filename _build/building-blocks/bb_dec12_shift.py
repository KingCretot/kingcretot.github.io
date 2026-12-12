"""Dec 12, 2026: Bristol and Bailey. Mon Dec 14 is canceled (family field trip). Jonathan's decision:
Lesson 10 moves to Tue Dec 15 (in person), Lesson 11 to Thu Dec 17 (in person, last lesson before the winter
break), Lesson 13 to Mon Jan 4 (Zoom, first lesson after the break, with the Holiday Gazette), and every later
lesson moves one lesson day later (plan.py). This script rewrites Lessons 10, 11 and 13 for their new days.

The Nov 29 engine state (commit 88aecb5) already had this weekday pattern for these three lessons (10 Tue in
person, 11 Thu in person, 13 Mon on Zoom), written and reviewed, so each lesson starts from its Nov 29 version
and is then adjusted: the Dec 8 content changes are kept (Bristol's own-time reading on Reading Foundations),
Lesson 9 was on a Thursday (not "yesterday"), the winter-break list moves from Lesson 13 to Lesson 11, and the
welcome-back opening with the Holiday Gazette moves from Lesson 14 to Lesson 13.

Run from the engine folder, BEFORE the data files are changed by hand:
    python3 bb_dec12_shift.py <dir with the Nov 29 data files>
It reads today's files (data/) for the break and welcome-back pieces and writes data/<who>_L10/11/13.json
and the Lesson 9 next-lesson lines.
"""
import json, re, sys, copy

NOV = sys.argv[1]
D = 'data/'
MF = 'https://kingcretot.github.io/KCE_Math_Foundations/'
PW = 'https://kingcretot.github.io/KCE_Pathways_Curriculum/'
RF = 'https://readingfoundations.kingcretot.com/'
RP = 'https://readingpower.kingcretot.com/'
ELA = '<span data-ela></span>'
L1111 = ' If it is locked, type 1111.'
GAZ = '../projects/holiday.html'


def old(who, n):
    return json.load(open(f'{NOV}/{who}_L{n:02d}.json'))


def cur(who, n):
    return json.load(open(f'{D}{who}_L{n:02d}.json'))


def dump(who, n, o):
    json.dump(o, open(f'{D}{who}_L{n:02d}.json', 'w'), ensure_ascii=False, indent=1)


def rep(s, a, b, count=1):
    assert s.count(a) == count, (a, s.count(a), s[:300])
    return s.replace(a, b)


SL = re.compile(r'\b([Ss]lides? )(\d+)(?:(–| or | and )(\d+))?')


def bump(d, start, delta):
    """shift class-slide numbers >= start by delta in the teacher plan, notes, watch and the class-lesson notes"""
    def f(s):
        def g(m):
            a = int(m.group(2))
            out = m.group(1) + str(a + delta if a >= start else a)
            if m.group(4):
                b = int(m.group(4))
                out += m.group(3) + str(b + delta if b >= start else b)
            return out
        return SL.sub(g, s)

    def walk(o):
        if isinstance(o, dict):
            return {k: walk(v) for k, v in o.items()}
        if isinstance(o, list):
            return [walk(v) for v in o]
        return f(o) if isinstance(o, str) else o
    for p in d['teacher']['plan']:
        p['do'] = f(p['do'])
    d['teacher']['notes'] = f(d['teacher']['notes'])
    d['teacher']['watch'] = [f(w) for w in d['teacher']['watch']]
    for s in d['teach']['slides']:
        if 'notes' in s:
            s['notes'] = walk(s['notes'])


def same_except(a, b, keys):
    """content guard: the Nov 29 file and today's file must match outside the day-wording keys"""
    for k in a:
        if k not in keys:
            assert a[k] == b[k], k


DAYKEYS = ('card', 'win', 'tasks', 'also', 'teacher', 'teach')

# =====================================================================================================
# BRISTOL
# =====================================================================================================
W = 'bristol'

# ── L9 (taught Dec 8 and Dec 10): only the next-lesson line changes ──────────────────────────────────
d = cur(W, 9)
i = [k for k, t in enumerate(d['tasks']) if t.startswith('Lesson 10 is')]
assert len(i) == 1
d['tasks'][i[0]] = 'No lesson on Monday. Lesson 10 is <b>Tuesday, in person</b>. Bring your book.'
dump(W, 9, d)

# ── L10 · Tue Dec 15 · in person ─────────────────────────────────────────────────────────────────────
d, c = old(W, 10), cur(W, 10)
same_except(d, c, DAYKEYS)
SVL = RF + 'KCE_RF_U5L6_ShortVsLong.html'
d['card']['desc'] = rep(d['card']['desc'], '(Thursday, December 10)', '(Thursday)')
d['also'][0] = copy.deepcopy(c['also'][0])        # Dec 8: own-time reading moved to Reading Foundations
assert d['also'][0]['url'] == SVL and 'Do it on Wednesday' in d['also'][0]['how']
d['tasks'] = [
 'Tuesday night: do the <a href="lesson-10.html"><b>After-Class Lesson</b></a>. Pass <b>Show What You Know</b> with 85.',
 'Tuesday night: read your book for <b>10 minutes</b>.',
 'Wednesday: do the <a href="practice-10.html"><b>Lesson 10 Practice</b></a>.',
 f'Wednesday: do <b>page 1</b> of the <a href="packet-10.html"><b>Lesson 10 Packet</b></a>. Save page 2. {ELA}Then do the reading lesson <a href="{SVL}" target="_blank"><b>Reading Foundations: Short vs. Long</b></a>. Tell short vowel words from long vowel words, like cap and cape. Aim for 90.{L1111}',
 'Lesson 11 is <b>Thursday, in person</b>. Bring your book.',
]
S = d['teach']['slides']
S[0]['notes']['say'] = rep(S[0]['notes']['say'], '"Yesterday you became', '"On Thursday you became')
S[1]['prompts'][0] = rep(S[1]['prompts'][0], 'since yesterday', 'since Thursday')
S[2]['notes']['do'] = rep(S[2]['notes']['do'], 'Check her Lesson 9 After-Class score first.', 'Check her Lesson 9 After-Class score and her weekend work first.')
w = S[15]
assert w['title'] == 'Your plan before Thursday'
w['notes']['do'] = 'Show the task list on the course page: Tuesday night and Wednesday. Tonight is light: the After-Class Lesson and 10 minutes of reading. Hand her the Lesson 10 Packet. Tell her Lesson 11 is Thursday, in person.'
w['notes']['say'] = '"Tonight: the After-Class Lesson and Show What You Know. Then read for 10 minutes. Wednesday: this Practice, page 1 of this Packet and a reading lesson. On Thursday I see you again."'
T = d['teacher']
assert T['materials'][6].startswith('Printed packet')
T['materials'][6] = "Printed packet (2 pages) to send home (page 1 on Wednesday; page 2 is on Thursday's task list, for Friday)"
P = T['plan']
P[1]['do'] = rep(P[1]['do'], 'since yesterday', 'since Thursday')
P[2]['do'] = rep(P[2]['do'], 'Check her Lesson 9 After-Class score first.', 'Check her Lesson 9 After-Class score and her weekend work first.')
i = T['notes'].index('Lesson 11 (Thursday, in person) is <b>Prove it</b>')
j = T['notes'].index('Keep the price tags and play money for Thursday.')
T['notes'] = ("Tonight is light: the After-Class Lesson (it ends with Show What You Know, 3 question sets that rotate on retakes) and 10 minutes of reading. "
              "Wednesday carries the rest: the Lesson 10 Practice, page 1 of the Lesson 10 Packet and the reading lesson (Reading Foundations: Short vs. Long). "
              "Page 2 of this Packet is on Thursday's task list (Lesson 11), for Friday. "
              "Lesson 11 (Thursday, in person) is <b>Prove it</b> and her last lesson before the winter break; after it she retakes Pathways Week 7 Math with you. "
              + T['notes'][j:])
assert 'Monday' not in json.dumps(d['tasks']) and 'yesterday' not in json.dumps(d, ensure_ascii=False).lower()
dump(W, 10, d)

# ── L11 · Thu Dec 17 · in person · last lesson before the winter break ───────────────────────────────
d, c, c13 = old(W, 11), cur(W, 11), cur(W, 13)
same_except(d, c, DAYKEYS)
MES = RF + 'KCE_RF_U5L7_MagicSentences.html'
MEM = RF + 'KCE_RF_U5L8_MagicMaster.html'
assert d['card']['desc'] == c['card']['desc']
d['card']['desc'] += ' It is her last lesson before the winter break, so the break work is light and the Holiday Gazette comes first.'
d['win'] += ' Have a happy break! ❄️'
a = copy.deepcopy(c['also'])
assert a[1]['url'] == MES and a[0] == d['also'][0] and a[2:] == d['also'][2:]
a[1]['how'] = rep(a[1]['how'], 'Do it on Wednesday', 'Do it on Saturday')
b = c13['also']
assert 'Times Table Trail, Lesson 7' in b[1]['label'] and b[2]['url'] == MEM and 'Holiday Culture' in b[4]['label']
d['also'] = [a[0], a[1], copy.deepcopy(b[1]), copy.deepcopy(b[2]), a[2], a[3], copy.deepcopy(b[4])]
assert d['tasks'][0].startswith('Thursday, right after class') and d['tasks'][2].startswith('Friday: do the <a href="practice-11.html">')
d['tasks'] = [
 d['tasks'][0],
 'Thursday, after you pass: do <b>Pathways Week 7 Math</b> again <b>with Jonathan</b> (link above, under <b>Also do</b>). You need 85. Not done yet? Jonathan will tell you when.',
 d['tasks'][2],
 f'Saturday: do the <a href="packet-11.html"><b>Lesson 11 Packet</b></a>, pages 1 and 2. {ELA}Then do the reading lesson <a href="{MES}" target="_blank"><b>Reading Foundations: Magic-e Sentences</b></a>. Read sentences with magic e words smoothly. Aim for 90.{L1111}',
 f'Over the break: make the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. It comes first! You show it at <b>Lesson 13</b>, on Zoom, after the break.',
 f'First week of the break: do <a href="{MF}world3/lesson4.html" target="_blank"><b>Times Table Trail, Lesson 4</b></a>. Say your trick for each fact.{L1111} Read your book for <b>15 minutes</b> a day, 4 days a week.',
 f'Second week of the break: do <b>Times Table Trail, Lesson 7</b> (link above, under <b>Also do</b>). {ELA}Then do the reading lesson <a href="{MEM}" target="_blank"><b>Reading Foundations: Magic-e Master</b></a>. Show that you can read magic e words and sentences. Aim for 90.{L1111} Read your book for <b>15 minutes</b> a day, 4 days a week.',
]
S = d['teach']['slides']
assert S[0]['notes']['say'].endswith('"')
S[0]['notes']['say'] = S[0]['notes']['say'][:-1] + ' This is our last lesson before the winter break!"'
w = S[14]
assert w['kick'] == 'Wrap-up' and w['title'] == 'Your plan before Monday' and len(w['prompts']) == 3
w['title'] = 'Your break plan'
w['text'] = 'Winter break is here! ❄️ Your next lesson is Lesson 13, on Zoom, after the break.'
g = c13['teach']['slides'][16]
assert 'Holiday Gazette' in g['prompts'][3]
w['prompts'].append(g['prompts'][3])
w['starters'].append(g['starters'][3])
w['notes']['do'] = ('Turn the screen away for the first question so she answers from memory. Then open the course page and show the task list: '
                    'Thursday right after class, Friday and Saturday, then the first week and the second week of the break. The Holiday Gazette comes first; the break list is light. '
                    'Hand her the Lesson 11 Packet and the envelope with the paper strips and sticky notes for Lesson 13. Lesson 13 is Monday, on Zoom, after the break. '
                    'If time allows, she starts the After-Class Lesson right away while you are there.')
w['notes']['say'] = ('"First the After-Class Lesson and Show What You Know, right here with me. Then Pathways with me. Friday: this Practice and the page you saved. '
                     'Saturday: this Packet and a reading lesson. Then one week at a time. Your Holiday Gazette comes first. You show it to me at Lesson 13, on Zoom. Have a happy break!"')
T = d['teacher']
T['objective'] += ' Last lesson before the winter break.'
assert T['materials'][4].startswith('Printed packet')
T['materials'][4] = "Printed packet (2 pages) to send home (both pages are on this task list, for Saturday)"
T['materials'].append('To send home for Lesson 13 (on Zoom, after the break): 6 paper strips (or index cards cut in half) and 4 sticky notes, in an envelope')
N = T['notes']
N = rep(N, 'Otherwise do it with her at Lesson 14 (Tuesday, in person), right after class (the task list tells Tia it is done with you, not alone; Lesson 13 is on Zoom).',
        'Otherwise do it with her at Lesson 14, the first in-person lesson after the break (a Tuesday), right after class (the task list tells Tia it is done with you, not alone; Lesson 13 is on Zoom).')
i = N.index('The task list is an ordinary weekend list:')
N = N[:i] + ("<b>Last lesson before the winter break.</b> Tonight: the After-Class Lesson (and the retake if she passes). Friday: the Lesson 11 Practice and page 2 of the Lesson 10 Packet. "
             "Saturday: both pages of the Lesson 11 Packet and Reading Foundations: Magic-e Sentences. "
             "The Holiday Gazette (Dec 20 – Jan 3) comes first; the break list is light and split into two weeks: Times Table Trail, Lesson 4 in the first week; "
             "Times Table Trail, Lesson 7 and Reading Foundations: Magic-e Master in the second week; 15 minutes of reading a day, 4 days a week "
             "(Times Table Trail, Lessons 8 and 5 are the optional stay-sharp picks on the Holiday Gazette card). "
             "Lesson 13 (Monday, Jan 4, on Zoom) is the first lesson after the break: it opens with her Holiday Gazette pages, then starts contractions. "
             "Send 6 paper strips and 4 sticky notes home with her today for it.")
T['notes'] = N
P = T['plan']
assert P[9]['block'] == 'Wrap-up'
P[9] = {'time': P[9]['time'], 'block': 'Break plan',
        'do': 'Class slide 15. Show the task list (Thursday right after class, Friday and Saturday, then the first and second week of the break). The Holiday Gazette comes first. '
              'Lesson 13 is Monday, on Zoom, after the break. If time allows, she starts the After-Class Lesson right away while you are there (see notes).'}
dump(W, 11, d)

# ── L13 · Mon Jan 4 · Zoom · first lesson after the break (Holiday Gazette) ──────────────────────────
d, c, c14 = old(W, 13), cur(W, 13), cur(W, 14)
same_except(d, c, DAYKEYS)
d['card']['desc'] += ' It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b> pages.'
T = d['teacher']
T['objective'] = rep(T['objective'], 'Week 6 Day 1 (Learn it).', 'Week 5 Day 1 (Learn it).')
T['objective'] += ' Her first lesson after the winter break: it opens with a short welcome back (her Holiday Gazette pages).'
assert T['materials'][1].startswith('At her home (ask Tia to set these out before the lesson): 6 paper strips')
T['materials'][1] = ('At her home: the 6 paper strips and 4 sticky notes you sent home at Lesson 11, a marker and her book. '
                     'If the strips are lost, ask Tia to cut 6 new ones (index cards cut in half work) before the lesson.')
gm = c14['teacher']['materials'][4]
assert 'Holiday Gazette' in gm
T['materials'].insert(3, gm)
S = d['teach']['slides']
gz = copy.deepcopy(c14['teach']['slides'][1])
assert gz['title'] == 'My Holiday Gazette'
S.insert(1, gz)
bump(d, 2, 1)
S[0]['title'] = 'Welcome Back: Contractions'
S[0]['text'] = 'Welcome back from your break! 🎉 First, show your <b>Holiday Gazette</b>.<br>Then: some words can <b>push together</b>. 🤝 Today you learn how!'
S[0]['notes']['do'] = ('Share your screen. Check that she has, next to her: the 6 paper strips and 4 sticky notes you sent home at Lesson 11 '
                       '(or index cards cut in half and small squares of paper), a marker, her book and her Holiday Gazette pages.')
S[0]['notes']['say'] = '"Welcome back! First, your Holiday Gazette. Then you learn a new kind of word. Two words push together and become one short word."'
bt = S[2]
assert bt['kick'] == 'Book Talk'
bt['prompts'][0] = rep(bt['prompts'][0], 'since our last lesson', 'over the break')
bt['starters'][0] = rep(bt['starters'][0], 'Since last time', 'Over the break')
bt['notes']['do'] = rep(bt['notes']['do'], 'About 6 minutes.', 'About 3 minutes (trimmed for the welcome back).')
assert S[3]['title'] == 'Math check'
S[3]['notes']['do'] = 'Check her Lesson 11 After-Class score and her break work first. ' + S[3]['notes']['do']
P = T['plan']
assert P[1]['block'] == 'Book Talk' and P[2]['time'] == '0:09–0:12' and P[0]['time'] == '0:00–0:03'
P[0] = {'time': '0:00–0:02', 'block': 'Welcome back',
        'do': 'Class slide 1. Share your screen. Welcome her back. Check her paper strips, marker, sticky notes, book and Gazette pages.'}
gp = copy.deepcopy(c14['teacher']['plan'][1])
assert gp['block'].startswith('Show and Tell') and gp['time'] == '0:02–0:06' and 'Class slide 2.' in gp['do']
P.insert(1, gp)
P[2] = {'time': '0:06–0:09', 'block': 'Book Talk',
        'do': 'Class slide 3. Trimmed to 3 minutes for the welcome back. What happened over the break, a part where someone talks, how she knows (quotation marks).'}
P[3]['do'] = rep(P[3]['do'], 'Class slide 4. She says', 'Class slide 4. Check her Lesson 11 After-Class score and her break work first. She says')
T['notes'] = ("This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> pages (River's Diary and her Tray Math), "
              "about 4 minutes, held up to the camera. To keep the class at 60 minutes, the hello is 2 minutes and the Book Talk is trimmed from 6 to 3 minutes. "
              "If the Pathways Week 7 Math retake is still open, do it with her at Lesson 14 (Tuesday, in person), right after class. "
              + T['notes'])
dump(W, 13, d)

# =====================================================================================================
# BAILEY
# =====================================================================================================
W = 'bailey'

# ── L9: only the next-lesson lines change ────────────────────────────────────────────────────────────
d = cur(W, 9)
i = [k for k, t in enumerate(d['tasks']) if t.startswith('Lesson 10 is')]
assert len(i) == 1
d['tasks'][i[0]] = 'No lesson on Monday. Lesson 10 is <b>Tuesday, in person</b>. Bring your three fact triangle cards.'
i = [k for k, t in enumerate(d['tasks']) if 'to share on Monday' in t]
assert len(i) == 1
d['tasks'][i[0]] = rep(d['tasks'][i[0]], 'to share on Monday', 'to share on Tuesday')
dump(W, 9, d)

# ── L10 · Tue Dec 15 · in person ─────────────────────────────────────────────────────────────────────
d, c = old(W, 10), cur(W, 10)
same_except(d, c, DAYKEYS)
W14 = PW + 'grade4-5/week14/reading.html'
assert d['tasks'][0].startswith('Tuesday night: do the <a href="lesson-10.html">') and W14 in d['tasks'][3]
d['tasks'] = [
 d['tasks'][0],
 'Tuesday night: read <i>How to Train Your Dragon</i> for 10 minutes. Find a moment when a character has a <b>surplus</b> of something, or when something is <b>scarce</b>.',
 'Wednesday: do the <a href="practice-10.html"><b>Lesson 10 Practice</b></a>.',
 rep(d['tasks'][3], 'Save page 2 for the weekend.', 'Save page 2 for Friday.'),
 'Lesson 11 is <b>Thursday, in person</b>. Bring your fact family cards.',
]
S = d['teach']['slides']
S[0]['text'] = rep(S[0]['text'], 'Yesterday you learned', 'On Thursday you learned')
S[0]['notes']['say'] = rep(S[0]['notes']['say'], '"Yesterday you learned', '"On Thursday you learned')
S[0]['notes']['ask'] = c['teach']['slides'][0]['notes']['ask']
assert 'Lesson 9 check' in S[0]['notes']['ask']
S[2]['title'] = rep(S[2]['title'], "Monday's big idea", "Thursday's big idea")
w = S[15]
assert w['title'] == 'Two nights, one plan' and len(w['steps']) == 3
w['title'] = 'Your plan before Thursday'
w['text'] = 'The next lesson is <b>Lesson 11</b>, on Thursday, in person. Here is your plan, one day at a time.'
w['steps'][0]['text'] = '<b>Tonight:</b> the After-class lesson for Lesson 10 (ends with Show What You Know) and 10 minutes of reading.'
w['steps'][1]['text'] = '<b>Wednesday:</b> the Lesson 10 Practice, page 1 of the Lesson 10 Packet, and Pathways Week 14 Reading.'
w['steps'][2]['text'] = '<b>Thursday:</b> Lesson 11, in person. Bring your fact family cards.'
w['notes']['do'] = 'Open the course page and walk through the Lesson 10 task list with her (and with Tia if she is there). Hand her the Lesson 10 Packet.'
w['notes']['say'] = ('"Tonight is short on purpose: the After-class lesson and 10 minutes of reading. Wednesday is the Practice, one Packet page and a reading lesson. '
                     'Thursday is Lesson 11, in person, and your fact family cards will help you there."')
T = d['teacher']
assert T['materials'][6].startswith('Packet (2 pages): print it to send home')
T['materials'][6] = "Packet (2 pages): print it to send home; page 1 on Wednesday's line of the task list, page 2 on Friday (Lesson 11's list)"
P = T['plan']
P[0]['do'] = rep(P[0]['do'], "Ask about last night's Show What You Know.", 'Ask how the Lesson 9 check went.')
P[2]['do'] = rep(P[2]['do'], "Monday's big idea", "Thursday's big idea")
assert P[9]['do'].startswith('Class slide 16.')
P[9]['do'] = ('Class slide 16. Walk through the task list on the course page: tonight the After-class lesson and 10 minutes of reading; '
              'Wednesday the Lesson 10 Practice, page 1 of the Lesson 10 Packet and Pathways Week 14 Reading. Lesson 11 is Thursday, in person.')
N = T['notes']
N = rep(N, 'remainders come back in full in Week 7.', 'remainders come back in full in Week 6 (Lessons 16–18).')
i = N.index('This is the heavy homework stretch:')
T['notes'] = N[:i] + ('Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. Wednesday carries the Lesson 10 Practice, page 1 of the Lesson 10 Packet '
                      'and Pathways Week 14 Reading. Page 2 of the Lesson 10 Packet is on Friday (Lesson 11\'s list). Lesson 11 (Thursday, in person) is her last lesson before the winter break.')
blob = json.dumps(d, ensure_ascii=False)
assert 'esterday' not in blob and 'last night' not in blob and "Monday's" not in blob, [m for m in ('esterday', 'last night', "Monday's") if m in blob]
dump(W, 10, d)

# ── L11 · Thu Dec 17 · in person · last lesson before the winter break ───────────────────────────────
d, c, c13 = old(W, 11), cur(W, 11), cur(W, 13)
same_except(d, c, DAYKEYS)
SUM = RP + 'KCE_RP_U7L7_Summarize.html'
W13 = PW + 'grade4-5/week13/reading.html'
DS4, DS5 = MF + 'world4/lesson4.html', MF + 'world4/lesson5.html'
d['card']['desc'] = rep(d['card']['desc'],
    'The after-class lesson is that night; the practice, the packet and the weekend extras follow on Friday, Saturday and Sunday, before Lesson 13 on Monday (Zoom).',
    'The after-class lesson is that night; the practice and the packet follow on Friday and Saturday. It is her last lesson before the winter break: the break work is light and split over two weeks, alongside the Holiday Gazette.')
d['win'] += ' Enjoy your break! ❄️'
assert d['also'] == c['also']
hc = c13['also'][4]
assert 'Holiday Culture' in hc['label']
d['also'] = d['also'] + [copy.deepcopy(hc)]
assert d['tasks'][0].startswith('Thursday night: do the <a href="lesson-11.html">') and d['tasks'][1].startswith('Friday: do the <a href="practice-11.html">')
d['tasks'] = [
 d['tasks'][0],
 d['tasks'][1],
 'Saturday: print the <a href="packet-11.html"><b>Lesson 11 Packet</b></a> and do both pages.',
 f'Over the break: make the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. It comes first! You present it at <b>Lesson 13</b>, on Zoom, after the break.',
 f'First week of the break: do <a href="{DS4}" target="_blank"><b>Division Station, Lesson 4</b></a>. {ELA}Then do the reading lesson <a href="{SUM}" target="_blank"><b>Reading Power: Summarizing Nonfiction</b></a>. Sum up a nonfiction text in a few sentences. Aim for 90. If one is locked, type 1111.',
 f'Second week of the break: do <a href="{DS5}" target="_blank"><b>Division Station, Lesson 5</b></a>. {ELA}Then do the reading lesson <a href="{W13}" target="_blank"><b>Pathways Week 13 Reading: Poems from the Clouds</b></a>. Read poems closely and talk about word choice. Aim for 85. If one is locked, type 1111.',
 'Both weeks of the break: read <i>How to Train Your Dragon</i> for 15 minutes a day, 4 days a week. Find a moment when a character is <b>resilient</b>.',
]
S = d['teach']['slides']
S[13]['notes']['do'] = rep(S[13]['notes']['do'], 'at the start of Lesson 13 on Monday.', 'at the start of Lesson 13, after the break.')
w = S[14]
assert w['kick'] == 'Wrap-up' and w['title'] == 'Your plan before Monday' and len(w['steps']) == 4 and w['steps'][0]['text'].startswith('<b>Tonight:</b>')
w['title'] = 'Your break plan'
w['text'] = 'The next lesson is <b>Lesson 13</b>, on Zoom, after the break. The <b>Holiday Gazette</b> family project comes first. Here is your plan.'
w['steps'][1]['text'] = '<b>Friday:</b> the Lesson 11 Practice and page 2 of the Lesson 10 Packet. <b>Saturday:</b> both pages of the Lesson 11 Packet.'
w['steps'][2]['text'] = '<b>First week of the break:</b> Division Station, Lesson 4 and Reading Power: Summarizing Nonfiction.'
w['steps'][3]['text'] = '<b>Second week of the break:</b> Division Station, Lesson 5 and Pathways Week 13 Reading. <b>Both weeks:</b> read 15 minutes a day, 4 days a week.'
w['tip'] = 'A little each week is enough. Keep your fact family cards and quiz yourself. Enjoy the holidays!'
w['notes']['do'] = ('Open the course page and go through the Lesson 11 task list with her (and with Tia if she is there). Point out the Holiday Gazette card too. '
                    'Hand her the Lesson 11 Packet. Lesson 13 is Monday, on Zoom, after the break.')
w['notes']['say'] = ('"Tonight: the After-class lesson. Friday and Saturday: the practice and the packet. After that, a little each week of the break, not all at once. '
                     'The Holiday Gazette comes first, and you present it at Lesson 13, on Zoom. Have a great break!"')
T = d['teacher']
T['objective'] += ' Last lesson before the winter break.'
assert T['materials'][6].endswith("it is on Saturday's line of the task list")
T['notes'] = ("<b>Last lesson before the winter break.</b> The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. "
 "Check her Formspree score that evening. If she scores under 90, she redoes the Lesson 11 Practice on Friday, then retakes Show What You Know (she gets a brand-new question set). "
 "Check her scores again before Lesson 13 (Monday, Jan 4, on Zoom). If the misses are still there, spend 8 minutes in Lesson 13, after the Holiday Gazette, on sharing vs grouping "
 "with beans and cups at home on camera, and look at which misses dominate (story interpretation, unknowns, or confirming); reteach only that one. "
 "Friday and Saturday carry the Lesson 11 Practice and Packet and page 2 of the Lesson 10 Packet. "
 "The Holiday Gazette (Dec 20 – Jan 3) comes first; the break list is light and split into two weeks: Division Station, Lesson 4 and Reading Power: Summarizing Nonfiction in the first week; "
 "Division Station, Lesson 5 and Pathways Week 13 Reading in the second week; 15 minutes of reading a day, 4 days a week. "
 "Long division starts at Lesson 13, so nothing on the break list uses it. Multiplication Mountain, Lesson 1 and Times Table Trail, Lesson 8 are the optional stay-sharp picks on the Holiday Gazette card. "
 "Ask Tia to have 9 dimes, about 40 pennies and 6 paper plates at home for Lesson 13 on Zoom. Reading Power: Nonfiction Ninja is not assigned yet.")
P = T['plan']
assert P[9]['do'].startswith('Class slides 14–15.')
P[9]['do'] = ("Class slides 14–15. Three items on her own; she types each answer (note any miss for the warm-up in Lesson 13, after the break). Then the task list on the course page: "
              "tonight the After-class lesson; Friday the Lesson 11 Practice and page 2 of the Lesson 10 Packet; Saturday the Lesson 11 Packet; then the first and second week of the break. "
              "The Holiday Gazette comes first. Lesson 13 is Monday, on Zoom, after the break.")
dump(W, 11, d)

# ── L13 · Mon Jan 4 · Zoom · first lesson after the break (Holiday Gazette) ──────────────────────────
d, c, c14 = old(W, 13), cur(W, 13), cur(W, 14)
same_except(d, c, DAYKEYS)
d['card']['desc'] += ' It is her first lesson after the winter break, so it opens with her <b>Holiday Gazette</b>.'
T = d['teacher']
if 'Week 6 Day 1' in T['objective']:
    T['objective'] = rep(T['objective'], 'Week 6 Day 1', 'Week 5 Day 1')
T['objective'] += ' Her first lesson after the winter break: it opens with a short welcome back (her Holiday Gazette).'
gm = c14['teacher']['materials'][5]
assert 'Holiday Gazette' in gm and T['materials'][4].startswith('Her book')
T['materials'].insert(4, gm)
S = d['teach']['slides']
gz = copy.deepcopy(c14['teach']['slides'][1])
assert gz['title'] == 'The Holiday Gazette'
S.insert(1, gz)
bump(d, 2, 1)
S[0]['title'] = 'Welcome Back! Divide, Multiply, Subtract, Bring Down'
S[0]['text'] = 'Welcome back from your break! 🎉 First, present your <b>Holiday Gazette</b>. ' + S[0]['text']
S[0]['notes']['do'] = rep(S[0]['notes']['do'], 'paper, a pencil and her book.', 'paper, a pencil, her book and her Holiday Gazette.')
S[0]['notes']['say'] = rep(S[0]['notes']['say'], '"On Thursday in Lesson 11 you showed me you kept your facts.', '"Welcome back! First, your Holiday Gazette. Before the break, in Lesson 11, you showed me you kept your facts.')
bt = S[2]
assert bt['kick'] == 'Book Talk'
bt['prompts'][0] = rep(bt['prompts'][0], 'in the part you read this weekend', 'in the part you read over the break')
bt['notes']['do'] = rep(bt['notes']['do'], '6 minutes.', '3 minutes (trimmed for the welcome back): the first prompt and one more.')
assert S[3]['kick'] == 'Warm-up'
S[3]['notes']['do'] = 'Check her Lesson 11 score and her break work first. ' + S[3]['notes']['do']
P = T['plan']
assert P[0]['time'] == '0:00–0:02' and P[1]['time'] == '0:02–0:08' and P[2]['time'] == '0:08–0:11' and P[3]['time'].startswith('0:11')
P[0] = {'time': '0:00–0:02', 'block': 'Welcome back',
        'do': 'Class slide 1. Share your screen. Welcome her back. Confirm dimes, pennies, plates, paper, pencil and her Gazette are at her table. Quick fact: how many 4s fit in 8?'}
gp = copy.deepcopy(c14['teacher']['plan'][1])
assert gp['block'].startswith('Show and Tell') and gp['time'] == '0:02–0:06' and 'Class slide 2.' in gp['do']
P.insert(1, gp)
P[2] = {'time': '0:06–0:09', 'block': 'Book Talk',
        'do': 'Class slide 3. Trimmed to 3 minutes for the welcome back. Retell what she read over the break in order; why step by step beats rushing.'}
P[3] = {'time': '0:09–0:11', 'block': P[3]['block'],
        'do': rep(P[3]['do'], 'Class slide 4. Three facts', 'Class slide 4. Trimmed to 2 minutes. Check her Lesson 11 score and her break work first. Three facts')}
T['notes'] = ("This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> (the front-page story and the Kindness Report), "
              "about 4 minutes, held up to the camera. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and the fact warm-up from 3 to 2. "
              "If her Lesson 11 misses are still there, use the Book Talk time for 8 minutes of sharing vs grouping with beans and cups instead. "
              + T['notes'])
dump(W, 13, d)
print('ok')
