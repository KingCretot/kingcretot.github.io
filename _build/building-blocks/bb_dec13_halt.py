"""Dec 13, 2026 (Sunday weekly run): HALT for Bailey and for Ethan. Bristol moves on (no change).

Bailey: Lesson 9 Show What You Know 80 on Thu Dec 10 (needs 90); the Lesson 9 Practice and Sunday's Pathways Week 12
Reading have no score; Form A reading skill check 8 of 10 (needs 9). Tue Dec 15 becomes a catch-up (c6). Lesson 10 moves
to Thu Dec 17 (last lesson before the winter break) and every later lesson moves one lesson day later (plan.py).
Ethan: no Lesson 3 Show What You Know score and nothing from the Lesson 3 list since Wed Dec 9; Form A skill check
(multiplying big numbers) 5 of 10. Wed Dec 16 becomes a catch-up (c4, last class before the break, carries the Winter
Games). Lessons 4-16 each move one week later (plan.py).

This script only writes data: the two catch-up cards in data/catchup.json and the next-lesson line of Bailey's
Lesson 9 task list. Run once from the engine folder:  python3 bb_dec13_halt.py
"""
import json

D = 'data/'
PW = 'https://kingcretot.github.io/KCE_Pathways_Curriculum/'
ELA = '<span data-ela></span>'

C = json.load(open(D + 'catchup.json'))
assert [c['id'] for c in C['bailey']] == ['c1', 'c2', 'c3', 'c4', 'c5'], 'run once'
assert [c['id'] for c in C['ethan']] == ['c2', 'c3'], 'run once'

# ── Bailey: Lesson 9 task list, next-lesson line ─────────────────────────────────────────────────────
b9 = json.load(open(D + 'bailey_L09.json'))
old = 'No lesson on Monday. Lesson 10 is <b>Tuesday, in person</b>. Bring your three fact triangle cards.'
assert b9['tasks'][-1] == old
b9['tasks'][-1] = 'No lesson on Monday. Tuesday, in person, is a <b>catch-up on Lesson 9</b>. Bring your three fact triangle cards.'
json.dump(b9, open(D + 'bailey_L09.json', 'w'), ensure_ascii=False, indent=1)

W12 = PW + 'grade4-5/week12/reading.html'
C['bailey'].append({
 "after": 9, "id": "c6", "date": "2026-12-15", "mode": "In person", "pron": "she",
 "decday": "Thursday, Dec 17", "ln": "Catch-up · no new lesson",
 "title": "Catch-up: Finish Lesson 9",
 "goal": "I can solve a division fact by asking the multiplication question, and I can tell what a character's actions show.",
 "desc": ("No new lesson today. Bailey's Lesson 9 <b>Show What You Know</b> is 80 (she needs 90), so she and Jonathan go back over "
          "<b>division with beans and fact triangles</b>, with extra time on 7 × 7 and 8 × 8, and she retakes Show What You Know in class. "
          "Then they look at two questions from her reading skill check: what a character's <b>actions</b> show, and the <b>resolution</b>. "
          "Lesson 10 is Thu, Dec 17, once she has 90."),
 "buttons": [["▶ Lesson 9 After-class lesson (retake)", "lesson-09.html", "b1"],
             ["📝 Lesson 9 Practice", "practice-09.html", "b2"],
             ["🖨 Lesson 9 Packet", "packet-09.html", "b2"]],
 "also": [{"label": "Pathways Week 12 Reading: Building Up Houston", "url": W12, "ela": True,
           "how": "Do it on Wednesday (it is on your task list). Read nonfiction and use details from the text. Aim for 85 or more."}],
 "tasks": [
  'Tuesday (after class): do the <a href="practice-09.html"><b>Lesson 9 Practice</b></a>. Say the multiplication question before every division.',
  'Wednesday: if you do not have 90 yet, retake <a href="lesson-09.html"><b>Show What You Know</b></a> one time. Paper first.',
  f'{ELA}Wednesday: if it is not 85 yet, do the reading lesson <a href="{W12}" target="_blank"><b>Pathways Week 12 Reading: Building Up Houston</b></a>. Aim for 85.',
  'Wednesday: finish the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>, pages 1 and 2, if it is not done.',
  'Tuesday night and Wednesday: read <i>How to Train Your Dragon</i> for 10 minutes each day. Find one thing a character does and what it shows.',
  'Your next lesson is <b>Thursday, in person</b>. With 90 on Show What You Know, it is Lesson 10.'],
 "teacher": {
  "objective": ("Close Lesson 9 before Lesson 10. Bailey reads 56 ÷ 8 as \"8 × ? = 56\", finds the hidden corner of a fact triangle, "
                "says which facts undo each other (7 × 8 = 56 and 56 ÷ 8 = 7), and knows 7 × 7 = 49 and 8 × 8 = 64. She retakes "
                "Show What You Know in class (new set). Reading: what a character's actions show, and the resolution of a story. No new skill today."),
  "status": ("Lesson 9 Show What You Know 80 on Thu Dec 10 (set 1, 8/10; needs 90). Misses: the number hiding in a fact triangle "
             "(first try 5; correct 4) and which pair shows inverse operations (chose 56 ÷ 8 = 7 and 56 ÷ 7 = 8; correct 7 × 8 = 56, so 56 ÷ 8 = 7). "
             "Dec 8 class: missed 7 × 7 and 8 × 8. Lesson 8 Practice 92 on Dec 7 (456 × 3 first try 1,308). Form A reading skill check "
             "(The Open Gate) 8 of 10 on Dec 10, needs 9: missed #6 (what Dad's actions show) and #9 (the resolution: River is found). "
             "No score as of Sun Dec 13: Lesson 9 Practice, Pathways Week 12 Reading, Reading Power Fact vs. Opinion and Using Evidence."),
  "materials": ["The Lesson 9 Class lesson on your laptop (slides 5–11 and 14)",
                "About 45 beans and 6 cups or plates; her 3 fact-triangle cards and 4 blank index cards",
                "Whiteboard and marker",
                "Her laptop signed in as Bailey, so the Show What You Know retake saves",
                "The Open Gate story and her graded Form A; her book, How to Train Your Dragon"],
  "plan": [["0:00–0:04", "Hello", "Ask kindly what got in the way of the Practice and Sunday's reading. Quick facts: 7 × 7, 8 × 8, 8 × 7."],
           ["0:04–0:10", "Her misses first", "A triangle 8, ?, 32: cover the corner and ask the multiplication question. Then why 7 × 8 = 56 and 56 ÷ 8 = 7 undo each other."],
           ["0:10–0:25", "Lesson 9 again (slides 5–9)", "24 beans onto 6 plates, then piles of 6. 56 ÷ 8 means 8 × ? = 56; she leads 72 ÷ 9 and 49 ÷ 7."],
           ["0:25–0:33", "Fact triangles (slides 10, 11, 14)", "New cards 7-7-49 and 8-8-64 with her three. Cover a corner, say the fact both ways. Lightning round."],
           ["0:33–0:47", "Show What You Know (retake)", "On her laptop, on her own. Paper first. Goal 90. Do not help."],
           ["0:47–0:57", "Reading: actions and resolution", "The Open Gate #6 and #9. What does Dad do, and what does it show? What was the problem, and how did it end?"],
           ["0:57–1:00", "Wrap-up", "Read the catch-up task list together. Lesson 10 is Thursday if she has 90."]],
  "key": [["8 × ? = 32", "4"], ["56 ÷ 8 · 72 ÷ 9 · 49 ÷ 7 · 64 ÷ 8", "7 · 8 · 7 · 8"],
          ["24 beans onto 6 plates · piles of 6 from 24", "4 on each plate · 4 piles"],
          ["Inverse operations", "7 × 8 = 56 and 56 ÷ 8 = 7 (multiplication and the division that undoes it)"],
          ["The Open Gate #6", "C: Dad nods and starts the search at the pond (his actions show he is ready to help, not angry)"],
          ["The Open Gate #9", "The resolution is that River is found"]],
  "decision": ("Thursday, Dec 17: teach Lesson 10 only if her Lesson 9 Show What You Know is 90 or more and the Lesson 9 Practice is in. "
               "If not, Thursday is a second catch-up and Lessons 10–48 move one more lesson day.")}
})

# ── Ethan: catch-up c4, Wed Dec 16, last class before the break ──────────────────────────────────────
W8R, W8M = PW + 'grade4-5/week8/reading.html', PW + 'grade4-5/week8/math.html'
C['ethan'].append({
 "after": 3, "id": "c4", "date": "2026-12-16", "mode": "In person", "pron": "he",
 "decday": "Wednesday, Jan 6", "ln": "Catch-up · last class before the break · no new lesson",
 "title": "Catch-up: Finish Lesson 3 (Last Class Before the Break)",
 "goal": "I can add and subtract fractions with unlike denominators in simplest form, and I write every carried number when I multiply.",
 "desc": ("No new lesson today. No Lesson 3 <b>Show What You Know</b> score has come in yet, so Ethan and Jonathan finish <b>Lesson 3</b> "
          "(fractions with unlike denominators) and fix the carried-number slips from his skill check. He takes Show What You Know in class. "
          "Then the break starts with the <b>Ferguson Family Winter Games</b>. Lesson 4 is Wed, Jan 6."),
 "buttons": [["▶ Lesson 3 After-class lesson", "lesson-03.html", "b1"],
             ["📝 Lesson 3 Practice", "practice-03.html", "b2"],
             ["🖨 Lesson 3 Packet", "packet-03.html", "b2"],
             ["🏅 The Ferguson Family Winter Games", "../projects/ethan-holiday.html", "b2"]],
 "also": [{"label": "Pathways Week 8 Reading: Ravi's Newsletter", "url": W8R,
           "how": "Do it on Thursday (it is on your task list). Purpose is WHY a writer wrote it; point of view is WHAT the writer thinks. Aim for 85 or more."},
          {"label": "Pathways Week 8 Math: Sophia's Garden Plot", "url": W8M,
           "how": "Do it on Saturday (it is on your task list). Work each problem on paper and type every answer in simplest form. Aim for 85 or more."}],
 "tasks": [
  'Wednesday (after class): if your <a href="lesson-03.html"><b>Show What You Know</b></a> is under 85, retake it one time. Paper first, simplest form.',
  f'Thursday: if it is not 85 yet, do <a href="{W8R}" target="_blank">Pathways Week 8 Reading</a>. Aim for 85.',
  'Friday: do the <a href="practice-03.html">Lesson 3 Practice</a> set. Fractions on paper first; type each answer in simplest form.',
  f'Saturday: if it is not 85 yet, do <a href="{W8M}" target="_blank">Pathways Week 8 Math</a>. Aim for 85.',
  'Monday: do the <a href="practice-03.html">Practice</a> set again. You get a new set of questions.',
  'From Thursday on: you are the Games Director of <a href="../projects/ethan-holiday.html">The Ferguson Family Winter Games</a>. Each day, finish this list first, then do that day\'s part of the plan. After Monday, it is just the Winter Games until Lesson 4 on Wed, Jan 6, where you present your Record Book.'],
 "teacher": {
  "objective": ("Finish Lesson 3 before the break. Ethan adds and subtracts fractions with unlike denominators and writes every answer in simplest form, "
                "and he takes Lesson 3 Show What You Know in class. First he fixes the carried-number slips from his Dec 9 skill check: estimate first, "
                "write every carry, line up the rows. No new skill today."),
  "status": ("No Lesson 3 Show What You Know score. Nothing from the Lesson 3 list since Wed Dec 9: Pathways Week 8 Reading (Thu) and the Practice set (Fri) "
             "have no score as of Sun Dec 13. Form A skill check (multiplying big numbers) 5 of 10 on Dec 9 (needs 9): all four 2-digit × 2-digit right; "
             "missed 125 × 23 (2,868), 406 × 38 (44,428), 1,254 × 32 (40,028), the estimate for 62 × 48 (chose 30,000) and 24 × 36 (844). "
             "This week: Decimal Depot Lesson 7 95, mastered (Dec 7); Lesson 2 Practice 92 (Dec 8; typed 'next month' for closet)."),
  "materials": ["Your laptop: the Lesson 4 Class lesson (slides 3–4, Fix it) and the Lesson 3 Class lesson (slides 7–18)",
                "Your laptop signed in as Ethan for Show What You Know, so the score saves",
                "Grid paper, fraction strips (whole, halves, thirds, fourths, sixths, twelfths), whiteboard and marker, pencil",
                "His Lesson 3 Packet pages, if he brings them"],
  "plan": [["0:00–0:03", "Hello", "Ask kindly what got in the way this week. Phone away; seat facing the wall."],
           ["0:03–0:18", "Fix it: the skill check", "Lesson 4 slides 3–4. On grid paper he reworks 125 × 23 and 24 × 36: estimate, every carry written, rows lined up. Then the 62 × 48 estimate out loud."],
           ["0:18–0:32", "Lesson 3 math (slides 7–12)", "1/3 + 1/4 with the strips and the four steps; he leads 1/2 + 1/3. Simplest form, more than 1 whole, subtract and compare."],
           ["0:32–0:35", "Find the mistake, exit ticket (slides 13–14)", "On his own; note his first answers."],
           ["0:35–0:48", "Show What You Know", "Lesson 3, signed in as Ethan, on his own. Paper first, simplest form. Goal 85. Do not help."],
           ["0:48–0:56", "Reading (slides 15–18)", "Purpose is WHY, point of view is WHAT. He needs it for Pathways Week 8 Reading."],
           ["0:56–1:00", "Wrap-up", "Read the catch-up task list together, then open the Winter Games. Lesson 4 is Wed, Jan 6."]],
  "key": [["125 × 23 · 406 × 38", "2,875 · 15,428"], ["1,254 × 32 · 24 × 36", "40,128 · 864"],
          ["Estimate 62 × 48", "About 3,000 (60 × 50); exact 2,976"],
          ["1/3 + 1/4 · 1/2 + 1/3", "7/12 · 5/6"], ["3/5 + 1/4 · 5/6 − 1/3", "17/20 · 1/2"],
          ["Every other item", "The answer is in your notes on each slide"]],
  "decision": ("Wednesday, Jan 6: teach Lesson 4 only if his Lesson 3 Show What You Know is 85 or more and most of the break list is in "
               "(Lesson 3 Practice, Pathways Week 8 Reading and Math). If not, Jan 6 is another catch-up and Lessons 4–16 move one more week.")}
})
json.dump(C, open(D + 'catchup.json', 'w'), ensure_ascii=False, indent=1)
print('catch-ups written: bailey c6 (Dec 15), ethan c4 (Dec 16)')
