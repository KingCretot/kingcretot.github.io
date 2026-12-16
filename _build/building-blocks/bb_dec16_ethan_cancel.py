"""Dec 16, 2026: Ethan's Wed Dec 16 class was CANCELED by Jonathan (email to Skyler 7:48 AM; "go live" 8:19 AM).
The Dec 13 shift stands (Lesson 4 Wed Jan 6 ... Lesson 16 Wed Apr 7). Catch-up c4 becomes a canceled card that carries
the at-home list Jonathan emailed (finish Lesson 3, then the Winter Games). Scores read Dec 16: Pathways Week 8 Reading
74 (Dec 15), Week 8 Math 86 mastered (Dec 15); no Lesson 3 Show What You Know or Practice score.
Also fixes the hard-coded dates in Lessons 6 and 16 for the one-week shift. Run once:  python3 bb_dec16_ethan_cancel.py
"""
import json
D = 'data/'
PW = 'https://kingcretot.github.io/KCE_Pathways_Curriculum/'
W8R, W8M = PW + 'grade4-5/week8/reading.html', PW + 'grade4-5/week8/math.html'
C = json.load(open(D + 'catchup.json'))
c = C['ethan'][2]
assert c['id'] == 'c4' and 'cancel' not in c, 'run once'
c.update({
 "ln": "No class · finish Lesson 3 at home",
 "title": "No Class Today: Finish Lesson 3 at Home",
 "cancel": "no class today",
 "cancel_note": ("<b>Canceled Wed, Dec 16</b> by Jonathan. No class. He emailed Skyler the list of work still owed and the "
                 "Winter Games (Dec 16). Scores on Dec 16: Pathways Week 8 Reading 74 (Dec 15, first try), Pathways Week 8 Math 86, "
                 "mastered (Dec 15); no Lesson 3 Show What You Know or Practice score. This plan was not taught; use it at the "
                 "start of Wed, Jan 6 if Show What You Know is still under 85."),
 "tasks_head": "Before the next lesson (Wed, Jan 6):",
 "desc": ("<b>No lesson today.</b> Jonathan canceled today's class. Ethan finishes <b>Lesson 3</b> at home this week: the "
          "After-class lesson with its <b>Show What You Know</b>, the Practice set, the Packet, and a retake of Pathways Week 8 Reading. "
          "Then the break starts with the <b>Ferguson Family Winter Games</b>. Lesson 4 is Wed, Jan 6."),
 "also": [{"label": "Pathways Week 8 Reading: Ravi's Newsletter", "url": W8R,
           "how": "Your score is 74 (Dec 15). Retake it on Thursday. Think about why each piece was written: to inform, to persuade or to entertain. Aim for 85 or more. If it is locked, type 1111."},
          {"label": "Pathways Week 8 Math: Sophia's Garden Plot", "url": W8M,
           "how": "Mastered (86 on Dec 15, first try). Nothing to do."}],
 "tasks": [
  'Wednesday, Dec 16: do the <a href="lesson-03.html"><b>Lesson 3 After-class lesson</b></a>. It ends with <b>Show What You Know</b>. Aim for 85.',
  f'Thursday, Dec 17: retake <a href="{W8R}" target="_blank">Pathways Week 8 Reading</a>. Aim for 85. If it is locked, type 1111.',
  'Friday, Dec 18: do the <a href="practice-03.html">Lesson 3 Practice</a> set. Work every fraction problem on paper first, and type each answer in simplest form.',
  'Saturday, Dec 19: do <b>page 1</b> of the <a href="packet-03.html">Lesson 3 Packet</a>.',
  'Sunday, Dec 20: do <b>page 2</b> of the <a href="packet-03.html">Lesson 3 Packet</a>.',
  'Monday, Dec 21: do the <a href="practice-03.html">Practice</a> set again. You get a new set of questions.',
  'Every time you multiply: write every carried number above the problem, and cross it out once you add it.',
  'From Thursday on: you are the Games Director of <a href="../projects/ethan-holiday.html">The Ferguson Family Winter Games</a>. Each day, finish this list first, then do that day\'s part of the plan. After Monday, it is just the Winter Games until Lesson 4 on Wed, Jan 6, where you present your Record Book.',
  'Do not start Lesson 4. Jonathan teaches it on Wed, Jan 6.'],
})
c['buttons'] = [["▶ Lesson 3 After-class lesson", "lesson-03.html", "b1"], ["📝 Lesson 3 Practice", "practice-03.html", "b2"],
                ["🖨 Lesson 3 Packet", "packet-03.html", "b2"], ["🏅 The Ferguson Family Winter Games", "../projects/ethan-holiday.html", "b2"]]
t = c['teacher']
t['status'] = ("Class canceled Wed Dec 16. No Lesson 3 Show What You Know or Practice score as of Dec 16. Pathways Week 8 Reading 74 "
               "(Dec 15, first try, needs 85); Pathways Week 8 Math 86, mastered (Dec 15). Form A skill check (multiplying big numbers) "
               "5 of 10 on Dec 9 (needs 9): all four 2-digit × 2-digit right; missed 125 × 23 (2,868), 406 × 38 (44,428), 1,254 × 32 (40,028), "
               "the estimate for 62 × 48 (chose 30,000) and 24 × 36 (844).")
old_wrap = ["0:56–1:00", "Wrap-up", "Read the catch-up task list together, then open the Winter Games. Lesson 4 is Wed, Jan 6."]
assert t['plan'][-1] == old_wrap
t['plan'][-1] = ["0:56–1:00", "Wrap-up", "Read the task list together. Lesson 4 follows once he has 85."]
json.dump(C, open(D + 'catchup.json', 'w'), ensure_ascii=False, indent=1)

def rep(fn, pairs):
    s = open(D + fn, encoding='utf-8').read()
    for a, b, n in pairs:
        assert s.count(a) == n, (fn, a, s.count(a)); s = s.replace(a, b)
    json.loads(s); open(D + fn, 'w', encoding='utf-8').write(s)
rep('ethan_L06.json', [("Monday Jan 11", "Monday Jan 18", 2), ("Tuesday Jan 12", "Tuesday Jan 19", 1)])
rep('ethan_L16.json', [("April 7", "April 14", 3), ("(Wed, Apr 7)", "(Wed, Apr 14)", 1)])
print('ethan c4 canceled; L06 and L16 dates fixed')
