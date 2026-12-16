"""Dec 16, 2026: Ethan, wording edits after the one-week shift (go live Dec 16). No teaching content changes.
L4 (Wed Jan 6) is now the first lesson back: opens with the Winter Games Record Book, no longer hands out the Games.
L5 (Wed Jan 13) loses the Record Book opening (6-minute carries warm-up instead; Checkpoint Mon Jan 18).
L13 (Wed Mar 10) is the last lesson before spring break; L14 (Wed Mar 24) is the first lesson back; L15 (Wed Mar 31)
loses the welcome back (Checkpoint Mon Apr 5). Run once:  python3 bb_dec16_ethan_reword.py
"""
import json
D = 'data/'
def load(n): return json.load(open(f'{D}ethan_L{n:02d}.json', encoding='utf-8'))
def save(n, d): json.dump(d, open(f'{D}ethan_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def R(o, k, old, new):
    assert o[k].count(old) == 1, (k, old[:60], o[k].count(old))
    o[k] = o[k].replace(old, new)

# ───────── Lesson 4 ─────────
d = load(4); T = d['teacher']; S = d['teach']['slides']
assert 'Record Book' not in d['card']['desc'], 'run once'
R(d['card'], 'desc', " It is your last lesson before the holiday break, and it hands you the Ferguson Family Winter Games.",
  " It is your first lesson back, so you open by presenting your <b>Winter Games Record Book</b>.")
d['win'] = "You showed off your Record Book, put every decimal point in the right place and pulled two sources together. Elena's stand is closed out for the day!"
R(S[0], 'text', "Elena helps run her family's vegetable stand",
  "Welcome back, Games Director! <b>First:</b> show off your <b>Winter Games Record Book</b>: the three events, your bar graph, the points, the quotes and your news report. <b>Then:</b> you go to the market. Elena helps run her family's vegetable stand")
R(S[0], 'text', " At the end, you get your <b>Winter Games</b>.", "")
n = S[0]['notes']
R(n, 'do', "check his Lesson 3 Show What You Know score and his Pathways Week 8 Math score (Formspree).",
  "check his Lesson 3 Show What You Know score and his Pathways Week 8 Reading retake (Formspree). Have him set the Winter Games Record Book where you can both see it, with the other worksheet pages and his paper airplane.")
R(n, 'do', "Math runs 9:30–10:09 (39 min, with the skill-check reteach first); reading runs 10:09–10:30 (21 min).",
  "Record Book 9:30–9:35; math runs 9:35–10:12 (37 min, with the skill-check reteach first); reading runs 10:12–10:30 (18 min). <b>Record Book:</b> he presents first without interruptions (3 to 5 minutes), then you ask about one thing he skipped: who won each event, what the bar graph shows, or how he turned places into points. Praise the work out loud, specifically.")
n['say'] = ("Welcome back! I can't wait to see what the Games Director did. Then two jobs: first we fix a few small things from your skill check, "
            "then we multiply decimals and put the point in the right place. After that: two sources about sleep, and how each one is organized.")
L = S[-1]
assert 'Winter Games' in L['steps'][4]['text']
L['steps'][4]['text'] = "<b>Next:</b> Lesson 5 is next Wednesday. It reviews all of Unit 2 and gets you ready for the Checkpoint."
L['notes']['do'] = "Open the course page together and read this week's task list, one day at a time. Have him pack the Record Book to take home."
L['notes']['say'] = ("Tonight: the after-class lesson and Show What You Know. Thursday: Pathways Week 9 Reading. Friday: Practice. Saturday: Packet page 1 "
                     "and your index card. Sunday: Packet page 2, then Practice again. Monday: Pathways Week 9 Math. Tuesday is for a retake.")
R(T, 'objective', "Math (39 min): Ethan first reworks",
  "First lesson back after the holiday break: Ethan presents his Winter Games Record Book (events, bar graph, points, quotes, news report) in 3 to 5 minutes. Math (37 min): he first reworks")
R(T, 'objective', "Reading (21 min):", "Reading (18 min):")
R(T, 'objective', " It is his last lesson before the holiday break, so it ends by opening The Ferguson Family Winter Games.", "")
assert 'Winter Games' in T['materials'][1]
T['materials'][1] = "Ethan's <b>Winter Games Record Book</b>, the other worksheet pages and his paper airplane (he brings them)"
i = [k for k, m in enumerate(T['materials']) if 'his estimate at 9:30' in m]; assert len(i) == 1
T['materials'][i[0]] = T['materials'][i[0]].replace('his estimate at 9:30', 'his estimate at 9:35').replace('at 10:11', 'at 10:14')
P = T['plan']; assert len(P) == 17 and set(P[0].keys()) == {'time', 'block', 'do'}, (len(P), P[0].keys())
NEW_T = ["9:35", "9:37", "9:45", "9:47", "9:50", "9:54", "9:59", "10:07", "10:09", "10:12", "10:14", "10:17", "10:20", "10:23", None, "10:26", "10:28"]
out = [{"time": "", "block": "9:30 · Welcome back + Winter Games Record Book",
        "do": "Class slide 1. He presents for 3 to 5 minutes without interruptions; then ask about one thing he skipped. Praise the work specifically."}]
for p, t in zip(P, NEW_T):
    if t is None:
        assert 'Structure sort' in p['block']; continue
    old_t, rest = p['block'].split(' · ', 1)
    p['block'] = t + ' · ' + rest
    out.append(p)
T['plan'] = P = out
def _m(t): h, m = t.split(':'); return (int(h) - 9) * 60 + int(m) - 30
def _f(x): return f"{x // 60}:{x % 60:02d}"
_st = [_m(p['block'].split(' · ', 1)[0]) for p in P] + [60]
for k, p in enumerate(P): p['time'] = f"{_f(_st[k])}–{_f(_st[k + 1])}"
R(P[1], 'block', "MATH (39 min)", "MATH (37 min)")
R(P[10], 'block', "READING (21 min)", "READING (18 min)")
R(P[6], 'do', "compare to his 9:30 estimate", "compare to his 9:35 estimate")
assert 'Source B' in P[13]['block']
P[13]['do'] += " Then ask two of the structure-sort cards out loud (class slide 20, the structure sort, is skipped in class today)."
assert 'Wrap-up' in P[16]['block']
P[16]['block'] = "10:28 · Wrap-up + task list"
P[16]['do'] = "Class slide 22. He says the steps for 2.6 × 1.3. Open the course page and read the task list together. He packs the Record Book to take home."
T['watch'].insert(0, "<b>Presenting:</b> let him finish before you ask anything. If a number in his Record Book has a slip (a measurement, a points total, a bar that does not match the table), redo it together on the whiteboard as a warm-up, not as a correction. This is his project and his win.")
R(T, 'notes', "and reading runs 21 minutes.",
  "and reading runs 18 minutes. This is also his first lesson back after the holiday break (the Dec 16 class was canceled; no class on Dec 23 or Dec 30), so it opens with his Winter Games Record Book (9:30–9:35): praise it specifically. To make room for it, the hello, find the mistake and synthesize each lose a minute, and the structure sort (class slide 20) is skipped in class: ask two of its cards out loud during Source B.")
R(T, 'notes', "Before class, check his Lesson 3 Show What You Know score and his Pathways Week 8 Math score: if Lesson 3 is under 85, do one more unlike-denominator problem out loud before the math words (skip the structure sort and ask two of its cards out loud during Source B); if Week 8 Math is under 85, add it to the Sunday line of his task list as a retake.",
  "Before class, check his Lesson 3 Show What You Know score and his Pathways Week 8 Reading retake (74 on Dec 15; he needs 85). Pathways Week 8 Math is mastered (86 on Dec 15). If Lesson 3 is under 85, do one more unlike-denominator problem out loud before the math words and keep the hands-on money check to two questions; if Week 8 Reading is still under 85, add a retake to the Sunday line of his task list.")
R(T, 'notes', "at the start of Lesson 5 (Wed, Jan 6)", "at the start of Lesson 5 (Wed, Jan 13)")
a = T['notes'].index("<b>The break:</b>"); assert T['notes'].rstrip().endswith("keeps them going.")
T['notes'] = T['notes'][:a] + ("<b>After the break:</b> this is his first lesson of 2027. Over the break he was the Games Director of <b>The Ferguson Family Winter Games</b> "
    "(Thu, Dec 17 – Tue, Jan 5); he presents the Record Book at 9:30 and packs it to take home at the end. His task list is a normal week again, Wednesday to Tuesday. "
    "Lesson 5 is Wed, Jan 13: the Unit 2 review for the Checkpoint.")
assert 'Winter Games' in d['tasks'][6]; del d['tasks'][6]
save(4, d)

# ───────── Lesson 5 ─────────
d = load(5); T = d['teacher']; S = d['teach']['slides']
R(d['card'], 'desc', "Welcome back! You open by presenting your <b>Winter Games Record Book</b>. Then you review all of Unit 2", "You review all of Unit 2")
d['win'] = "You reviewed all eight Unit 2 skills. You're ready for the Checkpoint!"
S[0]['title'] = "Unit 2 Review: Getting Ready for the Checkpoint"
R(S[0], 'text', "Welcome back, Games Director! <b>First:</b> show off your <b>Winter Games Record Book</b>. Walk me through the three events, your bar graph, the points, the quotes and your news report. <b>Then:</b> we review",
  "Today is all review. <b>First:</b> a quick warm-up with two multiplication problems, with every carried number written. <b>Then:</b> we review")
n = S[0]['notes']
a = n['do'].index("Have him set the Winter Games Record Book"); b = n['do'].index("Set out the whiteboard and marker")
n['do'] = n['do'][:a] + n['do'][b:]
a = n['do'].index("Record Book 9:30–9:36;")
n['do'] = n['do'][:a] + ("Warm-up 9:30–9:36; math review runs 9:41–10:08; reading runs 10:08–10:23. <b>Warm-up:</b> on the whiteboard he works 324 × 27 (8,748) and "
    "1,208 × 35 (42,280) with the three habits from Lesson 4: an estimate first, every carried number written, the two rows lined up. If both are right with no reminder, "
    "the reteaching has held a second time and he is ready for skill check Form B. Then he names one thing he remembers from each of the last four lessons.")
n['say'] = "Today is all review. Two warm-up problems first, then we get you ready for the Checkpoint."
R(d['slides'][0], 'text', "In class you showed your Record Book and reviewed all of Unit 2.", "In class you reviewed all of Unit 2.")
R(S[-1]['notes'], 'do', " Have him pack the Record Book to take home.", "")
R(T, 'objective', "First lesson back after the holiday break. Ethan presents his Winter Games Record Book (events, bar graph, points, quotes, news report) in 3 to 5 minutes. Math review",
  "Ethan warms up with two multi-digit multiplications (the three habits from his Lesson 4 reteach). Math review")
assert 'Record Book' in T['materials'][1]; del T['materials'][1]
P = T['plan']
assert 'Record Book' in P[0]['block']
P[0]['block'] = "9:30 · Warm-up: carries check + what he remembers"
P[0]['do'] = "Class slide 1. On the whiteboard: 324 × 27 = 8,748 and 1,208 × 35 = 42,280, an estimate first, every carry written, the two rows lined up. Then he names one thing he remembers from each of the last four lessons."
R(P[-1], 'do', " He packs the Record Book to take home.", "")
assert T['watch'][0].startswith("<b>Presenting:</b>"); del T['watch'][0]
R(T, 'notes', "this is his first lesson back after the holiday break (no class on Dec 23 or Dec 30), so it opens with his Winter Games Record Book: praise it specifically. To make room, Week 7, the two-skill problems, find the mistake and the wrap-up each lose a minute. The rest of the hour is review, and the Checkpoint goes on Monday of his task list (Mon, Jan 11)",
  "this lesson is all review. It opens with a 6-minute warm-up (9:30–9:36): two multi-digit multiplications that check the three habits from the Lesson 4 reteach a second time (if he writes every carry and gets both right with no reminder, he is ready for skill check Form B), then one thing he remembers from each of the last four lessons. The Checkpoint goes on Monday of his task list (Mon, Jan 18)")
R(T, 'notes', "start of Lesson 6 (Wed, Jan 13)", "start of Lesson 6 (Wed, Jan 20)")
save(5, d)

# ───────── Lesson 13 ─────────
d = load(13); T = d['teacher']; S = d['teach']['slides']
d['win'] += " Enjoy your spring break!"
d['tasks'].append("Spring break is March 13–21. No lesson on March 17. Read 15 minutes a day. Lesson 14 is Wednesday, March 24.")
S[-1]['notes']['do'] += " Read the last line twice: spring break is March 13–21, there is no lesson on March 17, and Lesson 14 is Wednesday, March 24."
S[-1]['notes']['say'] += " Over spring break, read 15 minutes a day."
P = T['plan']; assert P[-1]['block'] == "10:27 · Wrap-up + task list"
P[-1]['block'] = "10:27 · Wrap-up + task list + spring break"
P[-1]['do'] += " Read the spring break line with him: no lesson on March 17, Lesson 14 is March 24."
T['notes'] += (" <b>Spring break:</b> there is no lesson on March 17 (break is March 13–21), so two weeks pass before Lesson 14 on Wednesday, March 24. "
               "His task list keeps the normal week and then asks only for 15 minutes of reading a day over the break. Lesson 14 opens with a welcome back, and its warm-up is his Lesson 13 misses.")
save(13, d)

# ───────── Lesson 14 ─────────
d = load(14); T = d['teacher']; S = d['teach']['slides']
R(d, 'win', " Enjoy your spring break!", "")
assert d['tasks'][-1].startswith("Spring break is March 13–21"); del d['tasks'][-1]
d['card']['desc'] = "Welcome back from spring break! " + d['card']['desc']
S[0]['text'] = "Welcome back from spring break! " + S[0]['text']
n = S[0]['notes']
R(n, 'do', "Before class:", "Before class: it has been two weeks since Lesson 13 (no lesson on March 17, spring break), so")
R(n, 'say', "Two jobs today.", "Welcome back! Tell me about one thing you read over the break. Then two jobs today.")
R(n, 'ask', "Last week you measured flat things", "Before the break you measured flat things")
R(S[1], 'text', "Lines and angles from last week.", "Lines and angles from Lesson 13, before the break.")
R(S[-1]['notes'], 'do', " Read the last line twice: spring break is March 13–21, there is no lesson on March 17, and Lesson 15 is Wednesday, March 24.", "")
R(S[-1]['notes'], 'say', " Over spring break, read 15 minutes a day.", "")
P = T['plan']
R(P[0], 'block', "Hello + warm-up", "Welcome back + warm-up")
R(P[0], 'do', "A quick hello, then lines and angles from last week:", "Welcome him back and ask about one thing he read over spring break (one minute). Then lines and angles from Lesson 13, two weeks ago:")
assert P[-1]['block'] == "10:27 · Wrap-up + task list + spring break"
P[-1]['block'] = "10:27 · Wrap-up + task list"
R(P[-1], 'do', ", including the spring break line: no lesson on March 17, Lesson 15 is March 24", "")
R(T, 'notes', "<b>Spring break:</b> there is no lesson on March 17 (break is March 13–21), so two weeks pass before Lesson 15 on Wednesday, March 24. His task list keeps the normal week and then asks only for 15 minutes of reading a day over the break. Lesson 15 is the Unit 4 review for Checkpoint 4, and it opens with a welcome back and a volume warm-up, so if he scores",
  "<b>After spring break:</b> this is his first lesson back (no lesson on March 17; the break was March 13–21), so two weeks have passed since Lesson 13: welcome him back, ask about one thing he read, and expect the angle warm-up to need a little more help. Lesson 15 (Wed, Mar 31) is the Unit 4 review for Checkpoint 4, and it opens with a volume warm-up, so if he scores")
save(14, d)

# ───────── Lesson 15 ─────────
d = load(15); T = d['teacher']; S = d['teach']['slides']
R(d['card'], 'desc', "Welcome back from spring break! You review", "You review")
d['win'] = "Well done: you reviewed all eight Unit 4 skills. You're ready for the Checkpoint!"
S[0]['title'] = "Unit 4 Review: Getting Ready for the Checkpoint"
R(S[0], 'text', "Welcome back from spring break! <b>First:</b> tell me about one thing you read over the break. <b>Then:</b> we review",
  "<b>First:</b> tell me one thing you remember from each of Lessons 11 to 14. <b>Then:</b> we review")
n = S[0]['notes']
R(n, 'do', " It has been two weeks since Lesson 14 (no lesson on March 17, spring break).", "")
R(n, 'do', "The welcome, the warm-up", "The hello, the warm-up")
n['say'] = "Today is all review. Nothing new. We are getting every skill right on the FIRST try."
n['ask'] = "What is one thing you remember from each of Lessons 11 to 14?"
n['listen'] = "Any real answer: unit fractions, dividing decimals, angles, volume. Let him talk for a minute; it shows you where to spend extra time today."
R(S[1], 'text', "Volume, after two weeks away.", "Volume, from last week.")
R(S[2]['notes'], 'listen', "After two weeks off, many students name", "Many students name")
P = T['plan']
assert 'Welcome back' in P[0]['block']
P[0]['block'] = "9:30 · Hello + what he remembers"
P[0]['do'] = "Class slide 1. He names one thing he remembers from each of Lessons 11 to 14."
R(P[1], 'do', "Volume after two weeks away:", "Volume from last week:")
R(T, 'objective', "First lesson back after spring break (no lesson on March 17). Ethan tells about one thing he read over the break, then warms up",
  "Ethan names one thing he remembers from each of Lessons 11 to 14, then warms up")
R(T, 'notes', "this is his first lesson back after spring break (no lesson on March 17), so it opens with a welcome back and a short talk about what he read; his task list asked only for 15 minutes of reading a day, so there is nothing to collect. Then, as always, his misses come first: the warm-up is volume from Lesson 14. The rest of the hour is review, with no new skill,",
  "this lesson is all review, with no new skill. As always, his misses come first: the warm-up is volume from Lesson 14,")
R(T, 'notes', "(Mon, Mar 29)", "(Mon, Apr 5)")
R(T, 'notes', "Lesson 16 (Wed, Mar 31)", "Lesson 16 (Wed, Apr 7)")
save(15, d)
print("ok")

# follow-up fixes (same day): two clock references inside Lesson 4's class slides
d = load(4); S = d['teach']['slides']
if "Was your 9:30 estimate close?" in S[8]['steps'][2]['text']:
    S[8]['steps'][2]['text'] = S[8]['steps'][2]['text'].replace("Was your 9:30 estimate close?", "Was your estimate close?")
    S[13]['notes']['do'] = S[13]['notes']['do'].replace("(10:09)", "(10:12)")
    save(4, d)
d = load(4); n = d['teach']['slides'][1]['notes']
if "We check it at 9:50." in n['do']:
    n['do'] = n['do'].replace("We check it at 9:50.", "We check it at 9:54."); save(4, d)
# Lesson 13 task list: the validator allows 7 lines, so Monday and Tuesday share one line (the same wording Lesson 14 used).
d = load(13)
if len(d['tasks']) == 8:
    assert d['tasks'][5].startswith("Monday is your retake day") and d['tasks'][6].startswith("Tuesday: do the")
    d['tasks'][5] = ('Monday is your retake day: if Pathways Week 18 Math or Reading is under 85, retake it (you get new questions). '
                     'Tuesday: do the <a href="practice-13.html">Practice</a> set again. You get a new set of questions.')
    del d['tasks'][6]; save(13, d)

# ───────── Reviewer fixes (independent review, Dec 16) ─────────
def R2(o, k, old, new):
    if new in o[k] and old not in o[k]: return
    assert o[k].count(old) == 1, (k, old[:60], o[k].count(old)); o[k] = o[k].replace(old, new)
d = load(15); W = d['teacher']['watch']
if W and W[0].startswith("<b>Two weeks away:</b>"): del W[0]; save(15, d)
d = load(14); T = d['teacher']; S = d['teach']['slides']
if not T['watch'][0].startswith("<b>Two weeks away:</b>"):
    T['watch'].insert(0, "<b>Two weeks away:</b> expect the first answers to be slower than in Lesson 13. That is normal after a break; do not read it as lost learning. Use the angle warm-up to find what needs the extra minute.")
R2(S[1]['notes'], 'say', "Last week's 90° is hiding in today's lesson.", "The 90° from Lesson 13 is hiding in today's lesson.")
save(14, d)
d = load(4); T = d['teacher']; S = d['teach']['slides']
R2(S[15]['notes'], 'say', "Last week was WHY an author writes. This week is HOW the writing is built.", "Lesson 3 was WHY an author writes. Today is HOW the writing is built.")
R2(S[19]['notes'], 'do', "He sorts all eight at a quick pace (2 minutes). He says the signal words out loud only for a card he is unsure of.",
   "Skip this slide in class today (press Next): the Record Book used its 2 minutes. You asked two of these cards out loud during Source B. He sorts text structures in Lesson 5.")
if "structure-sort cards out loud" not in S[17]['notes']['do']:
    S[17]['notes']['do'] += " Then ask two of the structure-sort cards out loud (the carrots card for sequence and the two honey stands card for compare and contrast) and have him name each structure."
R2(S[1]['notes'], 'do', "2 to 3 minutes. Write his estimate", "2 minutes. Write his estimate")
R2(T, 'notes', "look at the Formspree missed list when you are back, at the start of Lesson 5", "look at the Formspree missed list at the start of Lesson 5")
R2(T, 'notes', "so this lesson opens with an 8-minute reteach of those three habits (class slides 3–4, new numbers)",
   "so this lesson has an 8-minute reteach of those three habits (9:37–9:45, class slides 3–4, new numbers)")
R2(T, 'notes', "If Lesson 3 is under 85, do one more unlike-denominator problem out loud before the math words and keep the hands-on money check to two questions;",
   "If Lesson 3 is under 85 or not done, follow the decision on the Dec 16 card: Jan 6 becomes a catch-up (he still presents the Record Book) and Lesson 4 moves one week;")
save(4, d)
d = load(16)
R2(d['teach']['slides'][15], 'text', "You sorted four text structures in Lessons 4 and 5.", "You learned four text structures in Lesson 4 and sorted them in Lesson 5.")
R2(d['teacher']['plan'][10], 'do', "The four structures he sorted in Lessons 4 and 5", "The four structures he learned in Lesson 4 and sorted in Lesson 5")
R2(d['teacher'], 'notes', "he sorted four structures in Lessons 4 and 5", "he learned four structures in Lesson 4 and sorted them in Lesson 5")
save(16, d)
