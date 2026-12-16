"""Dec 16, 2026: Bristol and Bailey. Tue Dec 15 was NOT HELD (Jonathan's emergency). His decision Dec 15, 8:12 PM:
Lesson 10 moves to Thu Dec 17 for both girls (in person, the last lesson before the winter break). Lesson 11 moves to
Mon Jan 4 (Zoom, first lesson back, Holiday Gazette) and every later lesson moves one lesson day on (plan.py).
This script: (1) turns Dec 15 into a "no class" card for each girl; (2) rewrites only the day wording of Lesson 10
(task list, wrap-up slide, teacher wrap-up and notes) for its new day. No teaching content changes.
Scores read Dec 16, 6:30 PM: Bristol Lesson 10 Show What You Know 88 (Dec 16), Lesson 9 Practice 83 (Dec 15);
Bailey Lesson 9 Practice 75, 83, 100 (Dec 15), Lesson 9 check 80, Lesson 8 check best 70. Run once.
"""
import json, copy
D = 'data/'
C = json.load(open(D + 'catchup.json'))
assert C['bailey'][-1]['id'] == 'c6' and 'cancel' not in C['bailey'][-1], 'run once'
assert C['bristol'][-1]['id'] == 'c5'
NOTE = ("<b>No class Tue, Dec 15.</b> Jonathan had an emergency and could not teach. Lesson 10 moved to Thu, Dec 17, in person. "
        "Nothing was taught on this day.")
def cancel_card(c, who, book, tasks, status):
    c.update({"date": "2026-12-15", "mode": "In person", "ln": "No class · Lesson 10 is Thursday",
              "title": "No Class Today: Lesson 10 Is Thursday", "cancel": "no class today", "cancel_note": NOTE,
              "decday": "Thursday, Dec 17", "tasks_head": "Before Thursday:",
              "goal": "I can keep my work going on my own until Thursday.",
              "desc": (f"<b>No lesson today.</b> Jonathan could not teach today. {who} keeps going with the work already on her list "
                       f"and reads <i>{book}</i> for 10 minutes each day. <b>Lesson 10 is Thu, Dec 17, in person.</b>"),
              "also": [], "tasks": tasks})
    t = c['teacher']; t['status'] = status
    t['decision'] = "Thursday, Dec 17: Lesson 10, in person (Jonathan's decision, Dec 15)."
b = C['bailey'][-1]
cancel_card(b, 'Bailey', 'How to Train Your Dragon', [
  'Tuesday and Wednesday: finish what is still on your list: the <a href="practice-09.html"><b>Lesson 9 Practice</b></a> and the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>.',
  'Read <i>How to Train Your Dragon</i> for 10 minutes each day.',
  'Your next lesson is <b>Thursday, in person</b>: Lesson 10.'],
  "Class not held Tue Dec 15. Lesson 9 Practice 75, 83, 100 on Dec 15. Lesson 9 Show What You Know 80 (needs 90). Lesson 8 Show What You Know best 70 (Dec 14 try 60). No score: Pathways Week 12 Reading, Reading Power Fact vs. Opinion and Using Evidence.")
b['buttons'] = [["📝 Lesson 9 Practice", "practice-09.html", "b2"], ["🖨 Lesson 9 Packet", "packet-09.html", "b2"]]
r = copy.deepcopy(b)
r.update({"after": 9, "id": "c6", "pron": "she"})
cancel_card(r, 'Bristol', 'The Critter Club: Liz Learns a Lesson', [
  'Tuesday and Wednesday: finish what is still on your list: the <a href="practice-09.html"><b>Lesson 9 Practice</b></a> and the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>.',
  'Read your book for 10 minutes each day.',
  'Your next lesson is <b>Thursday, in person</b>: Lesson 10.'],
  "Class not held Tue Dec 15. Lesson 9 Practice 83 (Dec 15). Lesson 10 Show What You Know 88 on Wed Dec 16, taken before the class lesson. Pathways Week 12 Reading best 47 (needs 85). No score: Lesson 10 Practice, Reading Foundations Reading Star.")
r['teacher']['objective'] = "No class. This card records that Tue Dec 15 was not held."
r['teacher']['materials'] = []; r['teacher']['plan'] = []; r['teacher']['key'] = []
b['teacher']['objective'] = "No class. This card records that Tue Dec 15 was not held. The catch-up planned for this day was not taught."
C['bristol'].append(r)
json.dump(C, open(D + 'catchup.json', 'w'), ensure_ascii=False, indent=1)

GAZ = '../projects/holiday.html'
def patch(fn, fn2):
    d = json.load(open(D + fn, encoding='utf-8')); fn2(d); json.dump(d, open(D + fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
RS = 'https://readingfoundations.kingcretot.com/KCE_RF_U8L8_ReadingStar.html'
def bristol(d):
    assert d['tasks'][0].startswith('Tuesday night')
    d['card']['desc'] = d['card']['desc'].replace("She retakes Pathways Week 7 Math after Lesson 11 (Thursday).", "She retakes Pathways Week 7 Math after Lesson 11.")
    d['tasks'] = [
      'Thursday night: do the <a href="practice-10.html"><b>Lesson 10 Practice</b></a>.',
      'Friday: do the <a href="packet-10.html"><b>Lesson 10 Packet</b></a>, pages 1 and 2.',
      f'<span data-ela></span>Friday: do the reading lesson <a href="{RS}" target="_blank"><b>Reading Foundations: Reading Star</b></a>. Aim for 90. If it is locked, type 1111.',
      f'Sunday, Dec 20 to Sunday, Jan 3: make the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. You are the Reporter and Pet Columnist.',
      'Every day: read your book for <b>10 minutes</b>.',
      'Lesson 11 is <b>Monday, Jan 4, on Zoom</b>. Have your Gazette pages ready to show.']
    a = d['also'][0]; assert 'Short vs. Long' in a['label']
    a.update({"label": "Reading Foundations: Reading Star", "url": RS, "how": "Reading practice. Do it on Friday (it is on your task list). Show what you can do as a reader. Aim for 90 or more. If it is locked, type 1111."})
    t = d['teacher']
    t['materials'] = [m.replace("Printed packet (2 pages) to send home (page 1 on Wednesday; page 2 is on Thursday's task list, for Friday)", "Printed packet (2 pages) to send home (both pages are on Friday's line of the task list)") for m in t['materials']]
    assert t['plan'][-1]['block'] == 'Wrap-up'
    t['plan'][-1]['do'] = "Class slide 16. Show the task list (Thursday night, Friday and the break) and the Holiday Gazette. Lesson 11 is Monday, Jan 4, on Zoom."
    t['notes'] = ("Taught Thu Dec 17, the last lesson before the winter break (Tue Dec 15 was not held). She passed Show What You Know with 88 on Dec 16, before this class; her one miss was a who-spends-more story, so give class slides 11 to 14 the most time. "
                  "Thursday night: the Lesson 10 Practice. Friday: both Packet pages and Reading Foundations: Reading Star. Over the break: the Holiday Gazette and 10 minutes of reading a day. "
                  "Lesson 11 (Mon Jan 4, on Zoom) is <b>Prove it</b>, her first lesson back; after it she retakes Pathways Week 7 Math with you. Check her spelling of the five words on packet page 2; the Pathways retake asks her to type some of them.")
    s = d['teach']['slides'][-1]; assert s['title'] == 'Your plan before Thursday'
    s['title'] = 'Your plan for the break'
    s['text'] = "Your next lesson is Lesson 11, on Monday, January 4, on Zoom. Tell your teacher."
    s['notes']['do'] = "Show the task list on the course page: Thursday night, Friday and the break. Open the Holiday Gazette page. Hand her the Lesson 10 Packet. Tell her Lesson 11 is Monday, Jan 4, on Zoom."
    s['notes']['say'] = "\"Tonight: the Lesson 10 Practice. Friday: this Packet and a reading lesson. Then the Holiday Gazette with your family. I see you on Zoom on Monday, January 4.\""
W12 = 'https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/week12/reading.html'
FO, UE = 'https://readingpower.kingcretot.com/KCE_RP_U7L5_FactOpinion.html', 'https://readingpower.kingcretot.com/KCE_RP_U7L6_Evidence.html'
def bailey(d):
    assert d['tasks'][0].startswith('Tuesday night')
    d['tasks'] = [
      'Thursday night: do the <a href="lesson-10.html"><b>After-class lesson</b></a>. It ends with <b>Show What You Know</b>. You need 90.',
      'Friday: do the <a href="practice-10.html"><b>Lesson 10 Practice</b></a>.',
      f'<span data-ela></span>Friday: do the reading lesson <a href="{W12}" target="_blank"><b>Pathways Week 12 Reading: Building Up Houston</b></a>. Aim for 85. If it is locked, type 1111.',
      f'Saturday: print the <a href="packet-10.html"><b>Lesson 10 Packet</b></a> and do pages 1 and 2. Then do <a href="{FO}" target="_blank"><b>Reading Power: Fact vs. Opinion</b></a>. Aim for 90.',
      f'Sunday, Dec 20 to Sunday, Jan 3: make the <a href="{GAZ}"><b>Holiday Gazette</b></a> with your family. You are the Editor. Any day over the break: do <a href="{UE}" target="_blank"><b>Reading Power: Using Evidence</b></a>. Aim for 90.',
      'Every day: read <i>How to Train Your Dragon</i> for 10 minutes. Find a moment when a character has a <b>surplus</b> of something, or when something is <b>scarce</b>.',
      'Lesson 11 is <b>Monday, Jan 4, on Zoom</b>. Have your Gazette pages and your fact family cards ready.']
    a = d['also'][0]; assert 'Week 14 Reading' in a['label']
    a.update({"label": "Pathways Week 12 Reading: Building Up Houston", "url": W12, "how": "Reading practice. Do it on Friday (it is on your task list). Read nonfiction and use details from the text. Aim for 85 or more. If it is locked, type 1111."})
    t = d['teacher']
    t['materials'] = [m.replace("Packet (2 pages): print it to send home; page 1 on Wednesday's line of the task list, page 2 on Friday (Lesson 11's list)", "Packet (2 pages): print it to send home; both pages are on Saturday's line of the task list") for m in t['materials']]
    assert t['plan'][-1]['block'] == 'Wrap-up'
    t['plan'][-1]['do'] = "Class slide 16. Walk through the task list on the course page: tonight the After-class lesson; Friday the Practice and Pathways Week 12 Reading; Saturday the Packet; then the Holiday Gazette. Lesson 11 is Monday, Jan 4, on Zoom."
    t['plan'][-2]['do'] = t['plan'][-2]['do'].replace("Note any miss for Lesson 11 on Thursday.", "Note any miss for Lesson 11.")
    t['notes'] = ("Taught Thu Dec 17, the last lesson before the winter break (Tue Dec 15 was not held). Before this lesson she retakes the Lesson 8 and Lesson 9 Show What You Know with you (best 70 and 80; she needs 90). "
                  "Bailey takes the Lesson 10 Show What You Know on her own Thursday night at the end of the After-class lesson. Check her Formspree score. If it is under 90, start Lesson 11 (Mon Jan 4, on Zoom) with leftovers (32 ÷ 6, 25 ÷ 8) and one fact family before the Lesson 11 work, and she retakes it (she gets a brand-new question set). "
                  "If the remainder questions are the misses, reteach briefly; remainders come back in full in Week 6 (Lessons 16–18). Friday carries the Practice and Pathways Week 12 Reading; Saturday the Packet (both pages) and Reading Power: Fact vs. Opinion; the break carries the Holiday Gazette.")
    sl = d['teach']['slides']; s = sl[-1]; assert s['title'] == 'Your plan before Thursday'
    s['title'] = 'Your plan for the break'
    s['text'] = "The next lesson is <b>Lesson 11</b>, on Monday, January 4, on Zoom. Here is your plan, one day at a time."
    s['steps'] = [{"text": "<b>Tonight:</b> the After-class lesson for Lesson 10 (ends with Show What You Know)."},
                  {"text": "<b>Friday and Saturday:</b> the Lesson 10 Practice, the Lesson 10 Packet, and two reading lessons."},
                  {"text": "<b>Over the break:</b> the Holiday Gazette with your family, and 10 minutes of reading a day."},
                  {"text": "<b>Monday, January 4:</b> Lesson 11, on Zoom."}]
    s['tip'] = "Keep your fact family cards. Have them with you on January 4."
    s['notes']['say'] = "\"Tonight is the After-class lesson. Friday and Saturday carry the Practice, the Packet and your reading. Then the Holiday Gazette. I see you on Zoom on Monday, January 4.\""
    n = sl[-2]['notes']; n['do'] = n['do'].replace("that is where to start Lesson 11 on Thursday.", "that is where to start Lesson 11.")
patch('bristol_L10.json', bristol); patch('bailey_L10.json', bailey)
print('done')
