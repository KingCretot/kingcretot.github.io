"""Dec 29, 2026: Bristol and Bailey, spring break moved to where it now falls (Jonathan, Dec 29: lessons through March must
be done ASAP). Spring break is after Lesson 40 (Thu Mar 11); Lesson 41 is Mon Mar 22 on Zoom. The content had the break
after Lesson 43, so:
- Lesson 40: the Spring Field Guide launch (from Lesson 43) and the spring break task list; Lesson 39/40 packets re-placed.
- Lesson 41: welcome back + the Field Guide show (from Lesson 44), then the lesson as written.
- Lesson 43: Showcase day without the launch (time back to the showcase and the review, plus the slide Lesson 40 gave up).
- Lesson 44: no welcome back or Field Guide show (moved to 41); Bristol gets the two short slides Lesson 41 gave up.
- The Field Guide project card: present at Lesson 41, Mon Mar 22. Run once."""
import json, re, copy
D = 'data/'
def load(w, n): return json.load(open(f'{D}{w}_L{n:02d}.json', encoding='utf-8'))
def save(w, n, d): json.dump(d, open(f'{D}{w}_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def rep(o, k, old, new):
    assert old in o[k], (k, old[:80], str(o[k])[:200]); o[k] = o[k].replace(old, new)
def sweep(d, pairs):
    s = json.dumps(d, ensure_ascii=False)
    for old, new in pairs:
        o = json.dumps(old, ensure_ascii=False)[1:-1]; nw = json.dumps(new, ensure_ascii=False)[1:-1]
        assert o in s, ('sweep miss', old[:80]); s = s.replace(o, nw)
    return json.loads(s)

REF = re.compile(r'Class slides? (\d+)(?:(?:–| and | to )(\d+))?')
def mins(t):
    a, b = t.split('–'); f = lambda x: int(x.split(':')[0]) * 60 + int(x.split(':')[1]); return f(b) - f(a)
def segs(d):
    """Plan rows -> segments {row, slides, m}; every teach slide belongs to exactly one row."""
    S = d['teach']['slides']; out = []; used = []
    for r in d['teacher']['plan']:
        m = REF.search(r['do']); assert m, r['do']
        a = int(m.group(1)); b = int(m.group(2) or a); idx = list(range(a, b + 1)); used += idx
        row = dict(r); row['do'] = r['do'][:m.start()] + '{S}' + r['do'][m.end():]
        assert not REF.search(row['do']), row['do']
        out.append({'row': row, 'slides': [S[i - 1] for i in idx], 'old': idx, 'm': mins(r['time'])})
    assert used == list(range(1, len(S) + 1)), (used, len(S))
    return out
def find(sg, block):
    hits = [s for s in sg if s['row']['block'] == block]; assert len(hits) == 1, (block, [s['row']['block'] for s in sg]); return hits[0]
def rebuild(d, sg, keep_refs=()):
    """Write plan + teach.slides from segments; remap 'Class slide N' in notes for slides that stayed."""
    assert sum(s['m'] for s in sg) == 60, sum(s['m'] for s in sg)
    slides, plan, t, k, oldnew = [], [], 0, 1, {}
    for s in sg:
        n = len(s['slides']); ref = f'Class slide {k}' if n == 1 else f'Class slides {k}–{k + n - 1}'
        for j, o in enumerate(s.get('old') or []):
            if s.get('own', True): oldnew[o] = k + j
        row = dict(s['row']); row['do'] = row['do'].replace('{S}', ref)
        row['time'] = f'{t // 60}:{t % 60:02d}–{(t + s["m"]) // 60}:{(t + s["m"]) % 60:02d}'
        plan.append(row); slides += s['slides']; t += s['m']; k += n
    d['teacher']['plan'] = plan; d['teach']['slides'] = slides
    def remap(txt):
        def f(m):
            a = int(m.group(1)); b = m.group(2)
            if a not in oldnew or (b and int(b) not in oldnew): return m.group(0)
            return m.group(0).replace(m.group(1), str(oldnew[a]), 1) if not b else \
                m.group(0).replace(m.group(1), str(oldnew[a]), 1).rsplit(b, 1)[0] + str(oldnew[int(b)])
        return REF.sub(f, txt)
    d['teacher']['notes'] = remap(d['teacher']['notes'])
    for sl in d['teach']['slides']:
        for kk, v in (sl.get('notes') or {}).items():
            if isinstance(v, str): sl['notes'][kk] = remap(v)
    return d
def moved(seg):
    s = copy.deepcopy(seg); s['own'] = False; return s

# ═══════════════ BRISTOL
b40, b41, b43, b44 = (load('bristol', n) for n in (40, 41, 43, 44))
assert 'Field Guide' not in json.dumps(b40), 'run once'
G40, G41, G43, G44 = segs(b40), segs(b41), segs(b43), segs(b44)
launch = moved(find(G43, 'Launch: the Spring Field Guide')); launch['m'] = 8
launch['row']['do'] = launch['row']['do'].replace('{S}.', '{S}. Spring break starts tomorrow.', 1)
sign = moved(find(G40, 'Read and prove: a sign at Paws and Tails'))
fg_ready, fg_show = moved(find(G44, 'Get ready')), moved(find(G44, 'Showcase: the Spring Field Guide'))
math41, shampoo41 = moved(find(G41, 'Math inside a how-to')), moved(find(G41, 'Read and prove: the back of the shampoo bottle'))

# Lesson 40 (Thu Mar 11): last lesson before spring break
bt = find(G40, 'Book Talk'); bt['m'] = 3; bt['row']['do'] = bt['row']['do'].replace('{S}.', '{S}. Trimmed to 3 minutes to make room for the spring break project.', 1)
find(G40, 'Hands on: write it on strips')['m'] = 7
G40 = [s for s in G40 if s['row']['block'] != 'Read and prove: a sign at Paws and Tails']
i = [s['row']['block'] for s in G40].index('Quick check'); G40.insert(i, launch)
wrap = find(G40, 'Wrap-up')
wrap['row']['do'] = ("{S}. Show the task list: tonight, Friday, then spring break. Lesson 41 is Monday, March 22, on Zoom. "
                     "Hand her the envelope (her 5 written strips and 5 blank strips) and the ruler; the project folder goes home and comes back on Tuesday, March 23.")
wrap['slides'] = [{"type": "talk", "kick": "Wrap-up", "title": "Your plan for spring break",
    "text": "Your next lesson is Lesson 41. It is on Zoom, Monday, March 22, after spring break.",
    "prompts": ["Name the <b>three parts</b> of a how-to paragraph.", "What are the <b>four jobs</b> of a Reporter?", "What is the <b>first</b> thing you will do tonight?"],
    "starters": ["The three parts are …", "A Reporter can …", "First, I will …"],
    "notes": {"do": "Open the course page and show the task list. Show her the Print the worksheets button on the project page one more time. Put her 5 strips and 5 blank strips in the envelope and hand it to her with the ruler; she uses the envelope on Monday, March 22. The project folder (guide Pages 1, 2 and 3) goes home with her and comes back on Tuesday, March 23.",
              "say": "\"Tonight: the After-Class Lesson and the Lesson 39 Practice. Friday: the Lesson 40 Practice and the Lesson 39 Packet, and print your Field Guide worksheets. Then it is spring break: your Field Guide a little each day, and 15 minutes of reading a day. I will see you on Zoom on Monday, March 22. Have your Field Guide and your envelope next to you.\"",
              "listen": "Topic sentence, three steps in order, closing sentence. Count, measure, sketch, write. She names the After-Class Lesson first."}}]
rebuild(b40, G40)
b40['tasks'] = b40['tasks'][:3] + [
    'Friday: print and do the <a href="packet-39.html">Lesson 39 Packet</a>, pages 1 and 2.',
    'Friday: print your Spring Field Guide worksheets. Use the <b>Print the worksheets</b> button on the project page.',
    'Spring break is March 13–21. Do your <b>Spring Field Guide</b> a little each day and read 15 minutes a day.',
    'Lesson 41 is <b>Monday, March 22, on Zoom</b>. Have your Field Guide, your strip envelope, paper, a pencil and your book next to you.']
assert b40['tasks'][2].startswith('Friday: do the')
b40['teacher']['materials'] = b40['teacher']['materials'][:4] + [
    'The <b>Spring Field Guide</b> project page (the Spring Field Guide card on her course page). You open it on the screen and walk her through it. The family prints the worksheets at home with the Print the worksheets button.',
    'A 12-inch ruler she keeps for the break, and one leaf from outside for the practice page',
    'To send home for Lesson 41 (Monday, March 22, on Zoom): the envelope with her 5 written strips and 5 blank strips. She also needs 2 sheets of paper and a pencil at home; she can get those herself.']
rep(b40['teacher'], 'notes', "Thursday night and the weekend carry the big homework of the week (the Lesson 39 Practice and Packet are on this list). Tonight: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and the Lesson 39 Practice. Saturday is the Lesson 39 Packet, both pages. Sunday has page 1 of this packet; page 2 is on Monday's task list (Lesson 41). The family prints the packets at home.",
    "<b>This is the last lesson before spring break</b> (March 12 to 21; Lesson 41 is Monday, March 22, on Zoom). Tonight: the After-Class Lesson (it ends with Show What You Know, 3 sets that rotate on retakes) and the Lesson 39 Practice. Friday: the Lesson 40 Practice, the Lesson 39 Packet (both pages) and printing the Field Guide worksheets. This Lesson 40 Packet (both pages) is on Tuesday night of Lesson 41. The family prints the packets at home. "
    "<b>The Spring Field Guide launch</b> (Class slides 15 and 16, 8 minutes): it runs Saturday, March 13 to Sunday, March 21 (Saturday, March 20 is the first day of spring). She is the Reporter: in her yard she counts, measures, sketches and writes a few sentences, about 20 minutes on a work day. It has 7 worksheet pages: Cover, Weather Log, Plant Page, Animal Watch, Animal Graph, River and Cam's Page (her part is River) and Spring Interview (she asks Mom or Dad questions 1 and 2). Open the project page on the screen and walk her through it; she tries the four jobs one time with a leaf. Give her a ruler to keep. The family watches a practice show on Sunday, March 21; she shows the Field Guide to you on Zoom at Lesson 41. To make room, the Book Talk is 3 minutes and the sign at Paws and Tails moves to Lesson 43.")
rep(b40['teacher'], 'notes', "Send the envelope home today (her 5 strips and 5 blank strips); she gets her own paper and pencil on Monday.",
    "Send the envelope home today (her 5 strips and 5 blank strips); she gets her own paper and pencil on Monday, March 22.")
rep(b40['teacher'], 'notes', "If she scores under 85, start Lesson 41 with 5 minutes on her own five strips (she mixes them, orders them and names each part), then she retakes Show What You Know (new set) before the Lesson 41 After-Class Lesson.",
    "If she scores under 85, give 5 minutes in Lesson 41, right after the Field Guide show, to her own five strips (she mixes them, orders them and names each part), taken from Recall; then she retakes Show What You Know (new set) before the Lesson 41 After-Class Lesson.")
rep(b40['teacher'], 'objective', "Project week 4, Day 1 (Learn it).", "Project week 4, Day 1 (Learn it). It is the last lesson before spring break: she meets her spring break project, the Spring Field Guide, and tries the Reporter's four jobs once.")
b40['card']['desc'] += " It is the last lesson before spring break, so she also gets her spring break project, the <b>Spring Field Guide</b>: she is the Reporter who counts, measures, sketches and writes a little each day."
save('bristol', 40, b40)

# Lesson 41 (Mon Mar 22, Zoom): welcome back + Field Guide show
bt = find(G41, 'Book Talk'); bt['m'] = 3; bt['row']['do'] = bt['row']['do'].replace('{S}.', '{S}. Trimmed to 3 minutes for the Field Guide show.', 1)
find(G41, 'Stay on the topic')['m'] = 5; find(G41, 'Check your how-to, and catch the mistakes')['m'] = 5
G41 = [s for s in G41 if s['row']['block'] not in ('Math inside a how-to', 'Read and prove: the back of the shampoo bottle')]
G41.insert(2, fg_ready); G41.insert(3, fg_show)
h = find(G41, 'Hello'); h['row']['block'] = 'Welcome back'
h['row']['do'] = "{S}. Share your screen. Check her Field Guide, envelope, paper, pencil and book. The best thing she saw outside over the break."
rc = find(G41, 'Recall: the three parts'); rc['row']['do'] = rc['row']['do'].replace("Check her Lesson 40 After-Class score and weekend work first.", "Check her Lesson 40 After-Class score and the Lesson 40 Practice first.")
assert 'Lesson 40 Practice' in rc['row']['do']
H = h['slides'][0]
H['title'] = 'Welcome Back! Fix It and Plan It'
H['text'] = "Spring break is over. Welcome back! 🌼<br>First, <b>show your Spring Field Guide</b>. Then you <b>fix</b> how-to paragraphs and <b>plan</b> Page 4 of your guide."
H['notes']['do'] = ("Share your screen. Check that she has, next to her: her Spring Field Guide (all 7 worksheet pages), the envelope you sent home on Thursday, March 11 (her 5 written strips and 5 blank strips), "
                    "2 sheets of paper, a pencil and her book. She gets these herself. If a Field Guide page is missing or not done, she shows what she has. If the envelope is lost, she tears one sheet of paper into 5 strips.")
H['notes']['say'] = "\"Welcome back! You were the Reporter for nine days. First, show me your Field Guide. Then back to your Pet Care Guide: you fix how-to paragraphs and plan Page 4.\""
H['notes']['ask'] = "\"What was the best thing you saw outside over the break?\" Then: \"Name the three parts of a how-to paragraph.\""
H['notes']['listen'] = "One real thing, in a whole sentence. Topic sentence, three steps in order (First, Next, Last), closing sentence."
rebuild(b41, G41)
b41 = sweep(b41, [("Then do <b>page 2</b> of the <a href=\"packet-40.html\">Lesson 40 Packet</a> (the page you saved).", "Then print and do the <a href=\"packet-40.html\">Lesson 40 Packet</a>, pages 1 and 2.")])
rep(b41['teacher'], 'notes', "Tonight is light: the After-Class Lesson and 10 minutes of reading. The Practice and page 2 of the Lesson 40 Packet are on Tuesday night;",
    "<b>First lesson after spring break.</b> It opens with the Field Guide show (Class slides 3 to 5, 14 minutes). <b>Field Guide rubric</b> (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log): 1. She holds each page still so it can be seen, and her voice is loud and clear. 2. She reads or says two whole sentences for each page. 3. She explains one number: what she counted or measured and how she did it. If a page is not done, score what she shows; she can finish it tonight. To make room, the Book Talk is 3 minutes, Stay on the topic and the checks are 5 minutes each, and two short slides (Math inside a how-to, the shampoo bottle) move to Lesson 44. "
    "Tonight is light: the After-Class Lesson and 10 minutes of reading. The Practice and the Lesson 40 Packet (both pages) are on Tuesday night;")
rep(b41['teacher'], 'notes', "uses the envelope you sent home on Thursday", "uses the envelope you sent home on Thursday, March 11,")
b41['teacher']['watch'].append("Out of the routine after nine days off. Keep the Field Guide show warm and quick; save corrections for the paragraph work.")
b41['card']['desc'] = "<b>Welcome back from spring break</b>, on Zoom. Bristol first shows her <b>Spring Field Guide</b> on camera, page by page, and explains one number she counted or measured. " + b41['card']['desc']
rep(b41['teacher'], 'objective', b41['teacher']['objective'].split('.')[0] + '.', "Welcome back from spring break: she shows her Spring Field Guide on camera (7 pages, two sentences each, one number explained). " + b41['teacher']['objective'].split('.')[0] + '.')
save('bristol', 41, b41)

# Lesson 43 (Thu Mar 25): Showcase without the launch
G43 = [s for s in G43 if s['row']['block'] != 'Launch: the Spring Field Guide']
find(G43, 'Showcase')['m'] = 14; find(G43, 'Mixed review: the guide quiz')['m'] = 15
i = [s['row']['block'] for s in G43].index('Read and prove: a note from Grandma'); G43.insert(i + 1, sign)
w43 = find(G43, 'Wrap-up'); w43['row']['do'] = "{S}. Show the task list: tonight, Friday and the weekend. Lesson 44 is Monday, on Zoom."
w43['slides'] = [{"type": "talk", "kick": "Wrap-up", "title": "Your plan before Monday",
    "text": "Your next lesson is Lesson 44, on Monday, on Zoom.",
    "prompts": ["What is the <b>first</b> thing you will do tonight?", "Which page of your guide are you <b>proudest</b> of?", "What are the three parts of a <b>how-to</b> paragraph?"],
    "starters": ["First I will …", "I am proudest of … because …", "The three parts are …"],
    "notes": {"do": "Turn the screen away for the first two questions. Then open the course page and show the task list. The Pet Care Guide stays at home now: it is done. Ask her to keep her Spring Field Guide next to her on Monday (she uses her Animal Graph numbers).",
              "say": "\"Tonight: the After-Class Lesson and the Lesson 42 Practice. Friday: the Lesson 42 Packet. Read 15 minutes a day this weekend. I will see you on Zoom on Monday. Have your Field Guide next to you.\"",
              "listen": "The After-Class Lesson first. A because sentence about her guide."}}]
rebuild(b43, G43)
b43['teach']['slides'][0]['text'] = b43['teach']['slides'][0]['text'].replace(" Then you get a new job for spring break.", "")
assert 'spring' not in b43['teach']['slides'][0]['text']
b43['tasks'] = [t for t in b43['tasks'] if 'Field Guide' not in t and 'Spring break' not in t] + [
    'Friday, Saturday and Sunday: read your book for 15 minutes each day.',
    'Lesson 44 is <b>Monday, on Zoom</b>. Have your Spring Field Guide and your book next to you.']
assert len(b43['tasks']) == 5, b43['tasks']
b43['teacher']['materials'] = [m for m in b43['teacher']['materials'] if 'Spring Field Guide' not in m and 'ruler' not in m]
rep(b43['teacher'], 'notes', "Today has two big moments: the showcase (Class slide 8) and the launch of the spring break project (Class slides 14 and 15).", "Today's big moment is the showcase (Class slide 8).")
i0 = b43['teacher']['notes'].index("<b>The Spring Field Guide</b> runs from"); i1 = b43['teacher']['notes'].index("Homework: tonight")
b43['teacher']['notes'] = b43['teacher']['notes'][:i0] + "The sign at Paws and Tails (Class slide 14) came over from Lesson 40, where the spring break launch took its time. " + b43['teacher']['notes'][i1:]
rep(b43['teacher'], 'notes', "Friday the Lesson 42 Packet, which the family prints at home; and she prints her Field Guide worksheets; then the Field Guide and 15 minutes of reading a day.",
    "Friday the Lesson 42 Packet, which the family prints at home; and 15 minutes of reading a day over the weekend.")
rep(b43['teacher'], 'notes', "there if she wants more over the break or if you want to assign them later.", "there if she wants more or if you want to assign them later.")
rep(b43['teacher'], 'notes', "Lesson 44 (Monday, March 22, on Zoom)", "Lesson 44 (Monday, March 29, on Zoom)")
rep(b43['card'], 'desc', " She also gets her spring break project, the <b>Spring Field Guide</b>: she is the Reporter who counts, measures, sketches and writes a little each day.", "")
rep(b43['teacher'], 'objective', " She meets her spring break project, the Spring Field Guide, learns the four jobs of the Reporter (count, measure, sketch, write) and tries them one time.", "")
save('bristol', 43, b43)

# Lesson 44 (Mon Mar 29, Zoom): no welcome back
G44 = [s for s in G44 if s['row']['block'] not in ('Get ready', 'Showcase: the Spring Field Guide')]
find(G44, 'Book Talk')['m'] = 8; find(G44, 'Light mixed review')['m'] = 8; find(G44, 'First look: main idea')['m'] = 12
i = [s['row']['block'] for s in G44].index('Reporter math: her numbers'); G44.insert(i + 1, math41)
i = [s['row']['block'] for s in G44].index("Read and prove: Grandpa's field notes"); G44.insert(i + 1, shampoo41)
h = find(G44, 'Welcome back'); h['row']['block'] = 'Hello'
h['row']['do'] = "{S}. Share your screen. Check her Field Guide (for her numbers), paper, pencil and book."
bt = find(G44, 'Book Talk'); bt['row']['do'] = "{S}. What she read since Thursday; one sentence out loud; what her book is mostly about."
H = h['slides'][0]
H['title'] = 'Your Numbers and a First Look at Main Idea'
H['text'] = "Your Field Guide numbers come back today. 🌼<br>Then we take a <b>first look</b> at something new: what a text is <b>mostly about</b>."
H['notes'] = {"do": "Share your screen. Check that she has next to her: her Spring Field Guide (for her Animal Graph numbers), 2 sheets of paper, a pencil and her book. She gets these herself.",
              "say": "\"Today you use your own Field Guide numbers one more time. Then we take a first look at main idea: what a text is mostly about.\"",
              "ask": "\"How did Thursday night's Show What You Know go? What is one thing from your Field Guide you still think about?\"",
              "listen": "One real thing, in a whole sentence."}
B = bt['slides'][0]
B['title'] = 'What I am reading'; B['text'] = 'Think about the book you are reading.'
B['prompts'][0] = 'What happened in your book since Thursday?'; B['starters'][0] = 'Since Thursday, I read …'
B['notes']['do'] = B['notes']['do'].replace('About 6 minutes.', 'About 8 minutes.'); assert 'About 8' in B['notes']['do']
rebuild(b44, G44)
i0 = b44['teacher']['notes'].index("Today is a welcome back and a showcase"); i1 = b44['teacher']['notes'].index("Class slide ")
b44['teacher']['notes'] = ("The Field Guide show was in Lesson 41 (Monday, March 22). Today her Field Guide numbers come back for Reporter math, and two short slides from Lesson 41 "
                           "(Math inside a how-to and the shampoo bottle) are here. ") + b44['teacher']['notes'][i1:]
rep(b44['teacher'], 'notes', "All of today's hands-on work uses her Field Guide plus paper and a pencil", "All of today's hands-on work uses her Field Guide numbers plus paper and a pencil")
b44['card']['desc'] = ("On Zoom. Bristol uses the numbers from her own <b>Spring Field Guide</b> (her Animal Graph), does a light mixed review out loud, "
                       "and takes a <b>first look at main idea</b>: what a text is mostly about, with details that tell more.")
b44['teacher']['objective'] = ("Bristol uses the numbers from her own Animal Graph (most, fewest, how many more, in all), solves a how-to with numbers, and does a light mixed review out loud "
                               "(round and compare, sharing equally, a fact family, one two-step problem). She takes a first look at the next unit's idea: the main idea is what a text is mostly about, "
                               "and details tell more. Review spelling words are spelled out loud. It is on Zoom: she works with her Field Guide and paper at home and says her answers; you tap and type.")
b44['teacher']['materials'][1] = "At her home: her Spring Field Guide (she uses the Animal Graph and Weather Log numbers)."
b44['teacher']['watch'] = [x for x in b44['teacher']['watch'] if 'nine days off' not in x]
save('bristol', 44, b44)

# ═══════════════ BAILEY
a40, a41, a43, a44 = (load('bailey', n) for n in (40, 41, 43, 44))
H40, H41, H43, H44 = segs(a40), segs(a41), segs(a43), segs(a44)
launchA = moved(find(H43, 'Launch: the spring break project'))
launchA['row']['do'] = launchA['row']['do'].replace('{S}.', '{S}. Spring break starts tomorrow.', 1)
fixA = moved(find(H40, 'Fix it'))
showA = moved(find(H44, 'Field Guide show'))

# Lesson 40
bt = find(H40, 'Book Talk'); bt['m'] = 3; bt['row']['do'] = bt['row']['do'].replace('{S}.', '{S}. Trimmed to 3 minutes to make room for the spring break project.', 1)
find(H40, 'Word and Sentence Workshop')['m'] = 6
H40 = [s for s in H40 if s['row']['block'] != 'Fix it']
i = [s['row']['block'] for s in H40].index('Exit ticket'); H40.insert(i, launchA)
wA = find(H40, 'Wrap-up'); wA['row']['do'] = "{S}. Course page: the Lesson 40 task list and the print line for the Field Guide worksheets. Fact cards, blank cards and spelling cards in her bag; Lesson 41 is Monday, March 22, on Zoom."
wA['slides'] = [{"type": "learn", "kick": "Wrap-up", "title": "Your plan for tonight and for spring break",
    "text": "<b>Opening. Facts from two sources, in your own words. Closing.</b> Next is <b>Lesson 41</b>, on <b>Monday, March 22, on Zoom</b>, after spring break.",
    "steps": [{"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90). Then the Lesson 39 Practice."},
              {"text": "<b>Friday:</b> the Lesson 40 Practice. Print the Lesson 39 Packet and do both pages. Print your Spring Field Guide worksheets, too."},
              {"text": "<b>Spring break, March 13–21:</b> your Spring Field Guide a little each day, and 15 minutes of reading a day."},
              {"text": "<b>Monday, March 22:</b> Lesson 41 on Zoom. Have your Field Guide and your project folder next to you."}],
    "tip": "On March 22, have your Field Guide pages, your project folder with your Draft sheet, your 4 fact cards, 4 blank cards, your 8 spelling cards, paper and a pencil next to you.",
    "notes": {"do": "Open the course page and go through the Lesson 40 task list with her (and with Tia if she is there). Show her the print line for the Field Guide worksheets one more time. Put the 4 fact cards, 4 blank index cards and the 8 spelling cards in her bag: Lesson 41 is on Zoom and she uses them at her table. The Draft sheet goes in the project folder.",
              "say": "\"Today you took facts from two sources and made them yours, and you met your Field Guide. Enjoy your break, a little Field Guide each day.\"",
              "ask": "\"What is the recipe for writing that informs?\" (Opening, facts from two sources in your own words, closing.)"}}]
rebuild(a40, H40)
assert a40['tasks'][1].startswith('Friday: do the') and len(a40['tasks']) == 6, a40['tasks']
a40['tasks'] = a40['tasks'][:2] + [
    'Friday: print the <a href="packet-39.html">Lesson 39 Packet</a> and do both pages.',
    'Friday: print your Spring Field Guide worksheets (the <b>Print the worksheets</b> button on the project page).',
    'Spring break is March 13–21. Do your Spring Field Guide a little each day and read 15 minutes a day.',
    'Lesson 41 is <b>Monday, March 22, on Zoom</b>. Keep your Field Guide pages, your project folder with your Draft sheet, your 4 fact cards, 4 blank cards, your 8 spelling cards, paper and a pencil next to you.']
a40['teacher']['materials'] = [m for m in a40['teacher']['materials'] if not m.startswith('Packet (2 pages)') and not m.startswith('The Lesson 39 Practice')] + [
    'The spring break project page, open on the screen from the Spring Field Guide card on her course page. You bring no paper copies: the family prints the Field Guide worksheets at home with the <b>Print the worksheets</b> button (it is on her task list)',
    'A 12-inch ruler for the Editor warm-up',
    "The Lesson 39 Practice (tonight), the Lesson 40 Practice and the Lesson 39 Packet (Friday) are on this task list; this Lesson 40 Packet (both pages) is on Tuesday night of Lesson 41. The family prints packets at home"]
rep(a40['teacher'], 'notes', "If it is under 90, open Monday's class (Lesson 41, on Zoom) with 8 minutes", "If it is under 90, in Lesson 41 (Monday, March 22, on Zoom), right after the Field Guide show, give 8 minutes, taken from the warm-up and the Word and Sentence Workshop,")
rep(a40['teacher'], 'notes', "This weekend list carries the Lesson 39 Practice (tonight) and the Lesson 39 Packet, both pages (Saturday); the family prints packets at home. This list has no linked lesson. Page 2 of the Lesson 40 Packet is on Monday's task list.",
    "<b>This is the last lesson before spring break</b> (March 12 to 21; Lesson 41 is Monday, March 22, on Zoom). This list carries the Lesson 39 Practice (tonight), the Lesson 40 Practice and the Lesson 39 Packet, both pages (Friday), and printing the Field Guide worksheets; the family prints packets at home. This list has no linked lesson. The Lesson 40 Packet (both pages) is on Tuesday night of Lesson 41. "
    "<b>The spring break project</b> (Class slides 18 and 19, 7 minutes) is called \"your Spring Field Guide\". It runs Saturday, March 13 to Sunday, March 21, about 20 minutes on a work day. Open the project page from the Spring Field Guide card on her course page and walk her through it. She is the Editor: the daily temperature with the highest, the lowest and the difference; a plant in inches, written in feet and inches; field notes on one animal; a Data Report from the graph; Cam measured nose to tail (a grown-up holds him) and his scoops for a day, a week and 4 weeks (3 a day: 21 a week, 84 in 4 weeks); interview questions 3 and 4 with Mom or Dad and a 3 or 4 sentence summary; and on Saturday, March 20, the first day of spring, she edits every page and writes an Editor's Note. She shows it at Lesson 41. To make room, the Book Talk is 3 minutes, the Workshop 6, and the Fix it slide (Zoe's paragraph) moves to Lesson 43.")
rep(a40['teacher'], 'notes', "She adds Saturday and Sunday on Monday and writes the final Page 4 on Tuesday", "She adds Saturday and Sunday on Monday, March 22, and writes the final Page 4 on Tuesday, March 23")
a40['card']['desc'] += " It is the last lesson before spring break, so she also meets her spring break project, the <b>Spring Field Guide</b>, where she is the <b>Editor</b>."
a40['teacher']['objective'] += " It is the last lesson before spring break: she meets her spring break project, learns the Editor's jobs (observe, measure, write, edit) and tries each once."
save('bailey', 40, a40)

# Lesson 41
bt = find(H41, 'Book Talk'); bt['m'] = 3; bt['row']['do'] = bt['row']['do'].replace('{S}.', '{S}. Trimmed to 3 minutes for the Field Guide show.', 1)
find(H41, 'Word and Sentence Workshop')['m'] = 5; find(H41, 'Two sources about Saturday (reading proof)')['m'] = 6
H41 = [s for s in H41 if s['row']['block'] not in ('Which source?', 'Estimate and check a fact')]
H41.insert(2, showA)
h = find(H41, 'Hello and materials'); h['row']['block'] = 'Welcome back'
h['row']['do'] = "{S}. Share your screen. Field Guide pages, project folder, note cards, spelling cards, paper and pencil at her table. The best thing she saw outside over the break."
wu = find(H41, 'Warm-up'); wu['row']['do'] = wu['row']['do'].replace("Check her Lesson 40 score and weekend work first.", "Check her Lesson 40 score and the Friday work first."); assert 'Friday work' in wu['row']['do']
H = h['slides'][0]
H['title'] = 'Welcome Back! Two Sources, One Clear Paragraph'
H['text'] = ("Welcome back from spring break! 🌼 First, <b>show your Field Guide</b> on camera: one measurement and one edit. "
             "Then back to your plan: today is about <b>Saturday</b>, with the <b>science museum ad</b> and the <b>mini-golf flyer</b>. You will take <b>notes</b>, turn notes into sentences in your own words, and <b>vary your openers</b>.")
H['notes']['do'] = "Share your screen. Check that she has, next to her: her Field Guide pages, " + H['notes']['do'].split('next to her: ', 1)[1]
H['notes']['say'] = "\"Welcome back! First, your Field Guide: I want to see everything you observed. Then the recipe from Thursday, March 11, with two new sources.\""
H['notes']['ask'] = "\"What was the best thing you saw outside over the break?\" (Check her Lesson 40 score and the Friday work before class.)"
H['notes']['listen'] = "One real thing she observed, in a complete sentence. Let her talk; it warms up her voice for the show. Her three Friday sentences on the Draft sheet come in the warm-up."
rebuild(a41, H41)
a41 = sweep(a41, [("Tuesday night: do page 2 of the <a href=\"packet-40.html\">Lesson 40 Packet</a>. That is all for tonight.",
                   "Tuesday night: print the <a href=\"packet-40.html\">Lesson 40 Packet</a> and do both pages. That is all for tonight.")])
rep(a41['teacher'], 'notes', "Tuesday night (after Lesson 42) has only page 2 of the Lesson 40 Packet;", "Tuesday night (after Lesson 42) has only the Lesson 40 Packet (both pages);")
rep(a41['teacher'], 'notes', "went home on Thursday", "went home on Thursday, March 11")
a41['teacher']['notes'] = ("<b>First lesson after spring break.</b> It opens with the Field Guide show (Class slides 3 to 5, 13 minutes). She holds each page to the camera, says its title and one thing she observed, and reads her Editor's Note. Then she explains one measurement and one edit. There is no answer key for her pages; check her conversion from the numbers she tells you (divide the inches by 12: the quotient is the feet, the remainder is the inches) and listen for a number with a unit. If any of it is missing, she shows what she has; do not send her to finish it tonight. There is no score for the show: tell her one strong thing and one thing to fix, and write a line about it in her Weekly Score Log. "
                           "To make room, the Book Talk is 3 minutes, the Workshop 5, the two sources 6, and the Which source? sort and the Saturday estimate are left out. ") + a41['teacher']['notes']
a41['card']['desc'] = "<b>Welcome back from spring break</b>, on Zoom. Bailey first shows her <b>Field Guide</b> page by page and explains one measurement and one edit. Then: " + a41['card']['desc']
a41['teacher']['objective'] = "Welcome back from spring break: she shows her Field Guide on camera and explains one measurement and one edit. " + a41['teacher']['objective']
save('bailey', 41, a41)

# Lesson 43
H43 = [s for s in H43 if s['row']['block'] != 'Launch: the spring break project']
find(H43, 'Showcase')['m'] = 13; find(H43, 'Mixed review: weeks 1 to 3')['m'] = 14
i = [s['row']['block'] for s in H43].index('Mixed review: week 4, two sources (reading proof)'); H43.insert(i + 1, fixA)
wp = find(H43, 'Word Power'); wp['row']['do'] = wp['row']['do'].replace("four for presenting, three for the spring break project.", "four for presenting, three about the Field Guide she just finished.")
w43 = find(H43, 'Wrap-up'); w43['row']['do'] = "{S}. Course page: the Lesson 43 task list. Lesson 44 is Monday, on Zoom."
W = w43['slides'][0]
W['title'] = 'Your plan before Monday'
W['text'] = "You presented a real plan today, and you can still use every tool that built it. Your next lesson is <b>Lesson 44</b>, on <b>Monday, on Zoom</b>."
W['steps'] = [{"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and the Lesson 42 Practice."},
              {"text": "<b>Friday:</b> print the Lesson 42 Packet and do both pages."},
              {"text": "<b>Friday, Saturday and Sunday:</b> 15 minutes of reading a day."},
              {"text": "<b>Monday:</b> Lesson 44 on Zoom. Have your Field Guide pages and your chapter book next to you."}]
W['notes']['do'] = "Open the course page and go through the Lesson 43 task list with her (and with Tia if she is there). Her project folder goes home with all four pages and the cover."
W['notes']['say'] = "\"You planned a whole weekend, checked every number and explained it out loud. I am proud of you.\""
W['notes']['ask'] = "\"Which calculation are you proudest of?\""
rebuild(a43, H43)
a43['teach']['slides'][0]['text'] = a43['teach']['slides'][0]['text'].replace(" At the end, you get your <b>spring break project</b>.", "")
assert 'spring' not in a43['teach']['slides'][0]['text']
a43['tasks'] = [t for t in a43['tasks'] if 'Field Guide' not in t and 'Spring break' not in t] + [
    'Friday, Saturday and Sunday: read your chapter book for 15 minutes each day.',
    'Lesson 44 is <b>Monday, on Zoom</b>. Have your Field Guide pages and your chapter book next to you.']
assert len(a43['tasks']) == 4, a43['tasks']
a43['teacher']['materials'] = [m for m in a43['teacher']['materials'] if 'spring break project page' not in m]
a43['teacher']['materials'] = [m.replace(', and a 12-inch ruler for the Editor warm-up', '') for m in a43['teacher']['materials']]
rep(a43['teacher'], 'notes', "Today has two big moments: the showcase (Class slide 9) and the launch of the spring break project (Class slides 15 and 16).", "Today's big moment is the showcase (Class slide 9).")
i0 = a43['teacher']['notes'].index("<b>The spring break project</b> is called"); i1 = a43['teacher']['notes'].index("Homework: tonight")
a43['teacher']['notes'] = a43['teacher']['notes'][:i0] + "The Fix it slide (Zoe's paragraph, Class slide 15) came over from Lesson 40, where the spring break launch took its time. " + a43['teacher']['notes'][i1:]
rep(a43['teacher'], 'notes', "Friday the Lesson 42 Packet, both pages, which the family prints at home, and the Field Guide worksheets; then the Field Guide a little each day and 15 minutes of reading a day.",
    "Friday the Lesson 42 Packet, both pages, which the family prints at home; and 15 minutes of reading a day over the weekend.")
rep(a43['teacher'], 'notes', "there if she wants more over the break or if you want to assign them later.", "there if she wants more or if you want to assign them later.")
rep(a43['teacher'], 'notes', "Check her Formspree score for tonight's Show What You Know after the break begins.", "Check her Formspree score for tonight's Show What You Know before Monday.")
rep(a43['card'], 'desc', " Then she meets her spring break project, the <b>Spring Field Guide</b>, where she is the <b>Editor</b>.", "")
rep(a43['teacher'], 'objective', " She meets her spring break project, learns the Editor's jobs (observe, measure, write, edit) and tries each once.", "")
a43 = sweep(a43, [("Over spring break, Bailey will <b>observe</b> a bird", "Over spring break, Bailey got to <b>observe</b> a bird")])
save('bailey', 43, a43)

# Lesson 44
H44 = [s for s in H44 if s['row']['block'] != 'Field Guide show']
find(H44, 'Book Talk')['m'] = 8; find(H44, 'Mixed review, said out loud')['m'] = 9
find(H44, 'The first day of spring (reading proof)')['m'] = 8; find(H44, 'A first look at summarizing')['m'] = 11
h = find(H44, 'Hello and materials')
h['row']['do'] = "{S}. Share your screen. Paper, pencil, her book and her Field Guide pages at her table. Ask about Thursday night's check."
H = h['slides'][0]
H['title'] = 'Measure It, Then Sum It Up'
H['text'] = "Today you use your <b>Editor tools</b> one more time: measure, convert and check. Then a quick warm-up of your project tools, and a first look at something new: <b>summarizing</b>."
H['notes']['do'] = "Share your screen. Check that she has next to her: paper, a pencil, her chapter book and her Field Guide pages. She gets these herself. You tap and type everything today; she says her answers and holds paper up to the camera."
H['notes']['say'] = "\"You measured like an Editor over spring break. Today you do it with new numbers, and then we take a first look at summarizing.\""
H['notes']['ask'] = "\"How did Thursday night's Show What You Know go?\" (Check her Lesson 43 Show What You Know score and the Lesson 42 Practice before class.)"
H['notes']['listen'] = "A full sentence about how it went, and which part felt hard."
rebuild(a44, H44)
i0 = a44['teacher']['notes'].index("Today is the first lesson after spring break"); i1 = a44['teacher']['notes'].index("<b>A first look at summarizing</b>")
a44['teacher']['notes'] = ("The Field Guide show was in Lesson 41 (Monday, March 22). Today the Editor tools come back with sample numbers (measure, convert, check), then a mixed review, the article about the first day of spring, and a first look at summarizing. ") + a44['teacher']['notes'][i1:]
a44['card']['desc'] = "On Zoom. Bailey uses her <b>Editor tools</b> with new numbers (inches to feet and inches, and checking an edit), does a mixed review of her project tools out loud, reads a short article about the first day of spring, and takes a <b>first look at summarizing</b>."
a44['teacher']['objective'] = "On Zoom. Bailey converts measurements from inches to feet and inches and checks an edit, with sample numbers; she does a mixed review of her project tools out loud; she reads a short article about the first day of spring and proves answers with the sentence; and she takes a first look at summarizing: what to keep and what to leave out."
a44['teacher']['materials'] = [m.replace("At Bailey's home: her Field Guide pages from spring break (the family printed the worksheets at home before the break).", "At Bailey's home: her Field Guide pages, if she has them.") for m in a44['teacher']['materials']]
a44 = sweep(a44, [("Rust after the break on 12 × 35", "Rust on 12 × 35")])
save('bailey', 44, a44)
print('done')
