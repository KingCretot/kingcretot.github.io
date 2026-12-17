"""Dec 17, 2026: Bristol and Bailey. Thu Dec 17 was held on ZOOM as a catch-up day; Lesson 10 was NOT taught (Jonathan,
Dec 17, 2:29 PM: "Bristol and Bailey did not do lesson 10 today this needs to be updated"). Mon Dec 21 and Tue Dec 22 are
catch-up lessons on Zoom (his answer Dec 16). Lesson 10 moves to Mon Jan 4 (Zoom, first lesson back) and every later lesson
moves one lesson day on (plan.py). This script adds catch-up cards c7 (Dec 17), c8 (Dec 21), c9 (Dec 22) for each girl and
takes the "Lesson 10 is Thursday" promise off the Dec 15 card (c6). No lesson content changes. Run once.
Scores read Dec 17 from the dashboard: Bristol Pathways Week 12 Reading 84 (needs 85); Bailey Lesson 8 check 90, Lesson 9
check 90, Pathways Week 12 Reading 77. Weekend lists emailed to the family Dec 17, 1:27 PM.
"""
import json
D = 'data/'
C = json.load(open(D + 'catchup.json'))
for w in ('bristol', 'bailey'):
    assert C[w][-1]['id'] == 'c6', 'run once'
    c = C[w][-1]
    c['ln'] = 'No class'; c['title'] = 'No Class Today'
    c['desc'] = c['desc'].replace('<b>Lesson 10 is Thu, Dec 17, in person.</b>', '<b>The next lesson is Thu, Dec 17.</b>'); assert 'next lesson is Thu, Dec 17' in c['desc']
    assert c['tasks'][-1].endswith('Lesson 10.'); c['tasks'][-1] = 'Your next lesson is <b>Thursday</b>.'
    c['cancel_note'] = "<b>No class Tue, Dec 15.</b> Jonathan had an emergency and could not teach. Nothing was taught on this day. Lesson 10 is now Mon, Jan 4, on Zoom."
    c['teacher']['decision'] = "Thursday, Dec 17: catch-up on Zoom. Lesson 10 is Mon, Jan 4, on Zoom."
GAZ = '../projects/holiday.html'
def card(cid, date, title, goal, desc, tasks, head, buttons, status, objective, decday, decision, materials=()):
    return {"after": 9, "id": cid, "date": date, "mode": "Zoom", "pron": "she", "decday": decday, "ln": "Catch-up on Zoom · no new lesson",
            "title": title, "goal": goal, "desc": desc, "buttons": buttons, "also": [], "tasks": tasks, "tasks_head": head,
            "teacher": {"objective": objective, "status": status, "materials": list(materials), "plan": [], "key": [], "decision": decision}}
PK = [["🖨 Lesson 9 Packet", "packet-09.html", "b2"]]
# ── Bristol
W12, W8, RS = ('https://kingcretot.github.io/KCE_Pathways_Curriculum/grade3/week12/reading.html',
               'https://kingcretot.github.io/KCE_Pathways_Curriculum/grade3/week8/reading.html',
               'https://readingfoundations.kingcretot.com/KCE_RF_U8L8_ReadingStar.html')
C['bristol'] += [
 card('c7', '2026-12-17', 'Catch-up on Zoom: Week 12 Reading', 'I can tell the main idea from a detail and finish the work on my list.',
  "<b>No new lesson today.</b> Bristol and Mr. Jonathan did Pathways Week 12 Reading, <i>A Night at the Bakery</i>, together on Zoom. This weekend she finishes the work on her list. <b>Lesson 10 is Mon, Jan 4, on Zoom.</b>",
  [f'Friday: do <a href="{W12}" target="_blank"><b>Pathways Week 12 Reading: A Night at the Bakery</b></a> again. You need <b>85</b>. The main idea is the most important point. A detail tells more about it.',
   f'Saturday: do <a href="{W8}" target="_blank"><b>Pathways Week 8 Reading: Mia Steps Up</b></a> again. You need <b>85</b>. Find the sentence that proves your answer before you choose.',
   f'Sunday: do <a href="{RS}" target="_blank"><b>Reading Foundations: Reading Star</b></a>. Aim for 90. If it is locked, type 1111.',
   'By Sunday: finish the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>, pages 1 and 2.',
   'Every day: read your book for <b>10 minutes</b>.',
   'Your next lesson is <b>Monday, Dec 21, on Zoom</b>.'],
  'This weekend (Fri, Dec 18 to Sun, Dec 20):', PK,
  "Held on Zoom Thu Dec 17. Pathways Week 12 Reading done together: 84 (best before 47; needs 85). Lesson 10 not taught. Still open: Week 12 Reading retake, Week 8 Reading (83), Week 9 Reading (46), Week 13 Reading (32), Reading Foundations Reading Star (no score), Lesson 9 Packet.",
  "Catch-up day. No new skill. Pathways Week 12 Reading together (main idea and details).", "Monday, Dec 21",
  "Monday, Dec 21: catch-up on Zoom. The plan is set after the weekend scores come in."),
 card('c8', '2026-12-21', 'Catch-up on Zoom', 'I can finish the reading work on my list with my teacher.',
  "<b>No new lesson today.</b> Bristol and Mr. Jonathan work on the reading that is still on her list. He will ask about the story in her book. <b>Lesson 10 is Mon, Jan 4, on Zoom.</b>",
  ['Have your laptop, your book and your weekend list with you.',
   f'Keep going on the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. You are the Reporter and Pet Columnist.',
   'Read your book for <b>10 minutes</b>.', 'Your next lesson is <b>Tuesday, Dec 22, on Zoom</b>.'],
  'Today and tonight:', [],
  "Catch-up on Zoom Mon Dec 21 (Jonathan is away; lesson held on Zoom). Open going into the weekend: Week 12 Reading retake (84), Week 8 Reading (83), Week 9 Reading (46), Week 13 Reading (32), Reading Star.",
  "Catch-up day. No new skill. Work from her open list; choose after the weekend scores.", "Tuesday, Dec 22",
  "Tuesday, Dec 22: catch-up on Zoom."),
 card('c9', '2026-12-22', 'Catch-up on Zoom', 'I can finish the reading work on my list with my teacher.',
  "<b>No new lesson today.</b> Bristol and Mr. Jonathan keep working on her list. This is the last lesson before the winter break. <b>Lesson 10 is Mon, Jan 4, on Zoom.</b>",
  [f'Until Sunday, Jan 3: make the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. You are the Reporter and Pet Columnist.',
   'Every day: read your book for <b>10 minutes</b>.',
   'Lesson 10 is <b>Monday, Jan 4, on Zoom</b>. Have your Gazette pages ready to show.'],
  'Over the break:', [],
  "Catch-up on Zoom Tue Dec 22, the last lesson before the winter break.",
  "Catch-up day. No new skill. Work from her open list.", "Monday, Jan 4",
  "Monday, Jan 4: Lesson 10 on Zoom, the first lesson back, with the Holiday Gazette.")]
# ── Bailey
W8B, FO, UE, MF = ('https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/week8/reading.html',
                   'https://readingpower.kingcretot.com/KCE_RP_U7L5_FactOpinion.html', 'https://readingpower.kingcretot.com/KCE_RP_U7L6_Evidence.html',
                   'https://kingcretot.github.io/KCE_Math_Foundations/grades-4-5.html')
C['bailey'] += [
 card('c7', '2026-12-17', 'Catch-up on Zoom: Lessons 8 and 9', 'I can show what I know for Lessons 8 and 9 and finish the work on my list.',
  "<b>No new lesson today.</b> Bailey and Mr. Jonathan took the Lesson 8 and Lesson 9 Show What You Know on Zoom, and she passed both. They also did Pathways Week 12 Reading, <i>Building Up Houston</i>. This weekend she finishes the work on her list. <b>Lesson 10 is Mon, Jan 4, on Zoom.</b>",
  ['Friday: read the Houston article on your printed page. Then write your <b>Writer\'s Notebook paragraph by hand</b> on the writing page. You do not redo the Week 12 lesson on the computer.',
   f'Friday: do <a href="{FO}" target="_blank"><b>Reading Power: Fact vs. Opinion</b></a>. Aim for 90.',
   f'Saturday: do <a href="{W8B}" target="_blank"><b>Pathways Week 8 Reading: Ravi\'s Newsletter</b></a> again. You need <b>85</b>. Go back to the passage for every answer.',
   f'Saturday: do <b>Fraction Falls, Lesson 5: Fraction Times Fraction</b> again on the <a href="{MF}" target="_blank"><b>Math Foundations Grades 4–5 page</b></a> (World 2). Beat your best score.',
   f'Sunday: do <a href="{UE}" target="_blank"><b>Reading Power: Using Evidence</b></a>. Aim for 90.',
   'By Sunday: finish the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>, pages 1 and 2.',
   'Every day: read <i>How to Train Your Dragon</i> for <b>10 minutes</b>.',
   'Your next lesson is <b>Monday, Dec 21, on Zoom</b>. Bring your handwritten paragraph.'],
  'This weekend (Fri, Dec 18 to Sun, Dec 20):', PK,
  "Held on Zoom Thu Dec 17. Lesson 8 Show What You Know 90 and Lesson 9 Show What You Know 90 (both passed; Building Blocks Lessons 1 to 9 all mastered). Pathways Week 12 Reading 77 (needs 85). Lesson 10 not taught. Still open: Week 12 Reading retake, Writer's Notebook paragraph (by hand, on her own), Week 8 Reading (64), Fraction Falls Lesson 5 (75), Reading Power Fact vs. Opinion and Using Evidence (no score), Lesson 9 Packet.",
  "Catch-up day. No new skill. Lesson 8 and Lesson 9 Show What You Know retakes with you, then Pathways Week 12 Reading.", "Monday, Dec 21",
  "Monday, Dec 21: catch-up on Zoom. She reads her handwritten paragraph, then retakes the Week 12 Reading questions."),
 card('c8', '2026-12-21', 'Catch-up on Zoom', 'I can read my own paragraph out loud and use the text to answer questions.',
  "<b>No new lesson today.</b> Bailey reads her handwritten paragraph to Mr. Jonathan, then takes the Pathways Week 12 Reading questions again. <b>Lesson 10 is Mon, Jan 4, on Zoom.</b>",
  ['Have your laptop, your handwritten paragraph and your weekend list with you.',
   f'Keep going on the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. You are the Editor.',
   'Read <i>How to Train Your Dragon</i> for <b>10 minutes</b>.', 'Your next lesson is <b>Tuesday, Dec 22, on Zoom</b>.'],
  'Today and tonight:', [],
  "Catch-up on Zoom Mon Dec 21 (Jonathan is away; lesson held on Zoom). Open going into the weekend: Week 12 Reading retake (77), Week 8 Reading (64), Fraction Falls Lesson 5 (75), Reading Power Fact vs. Opinion and Using Evidence.",
  "Catch-up day. No new skill. Her Writer's Notebook paragraph read aloud, then the Week 12 Reading retake (needs 85).", "Tuesday, Dec 22",
  "Tuesday, Dec 22: catch-up on Zoom."),
 card('c9', '2026-12-22', 'Catch-up on Zoom', 'I can finish the work on my list with my teacher.',
  "<b>No new lesson today.</b> Bailey and Mr. Jonathan keep working on her list. This is the last lesson before the winter break. <b>Lesson 10 is Mon, Jan 4, on Zoom.</b>",
  [f'Until Sunday, Jan 3: make the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. You are the Editor.',
   'Every day: read <i>How to Train Your Dragon</i> for <b>10 minutes</b>.',
   'Lesson 10 is <b>Monday, Jan 4, on Zoom</b>. Have your Gazette pages and your fact family cards ready.'],
  'Over the break:', [],
  "Catch-up on Zoom Tue Dec 22, the last lesson before the winter break.",
  "Catch-up day. No new skill. Work from her open list.", "Monday, Jan 4",
  "Monday, Jan 4: Lesson 10 on Zoom, the first lesson back, with the Holiday Gazette.")]
json.dump(C, open(D + 'catchup.json', 'w'), ensure_ascii=False, indent=1)
print('done')
