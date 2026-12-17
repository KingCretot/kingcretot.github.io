"""Dec 17, 2026: Bristol and Bailey, first week back (Jonathan: "we need to fix the before january 4 to make sure we are
ready on january 4"). Day wording only, no teaching content changes:
  Lesson 10 -> Mon Jan 4, ZOOM, first lesson back (takes the Holiday Gazette slide and welcome back from Lesson 13)
  Lesson 11 -> Tue Jan 5, in person (no longer the last lesson before the break; break list re-homed)
  Lesson 13 -> Thu Jan 7, in person (no longer the Zoom welcome-back lesson)
Run once. Lessons 14-48 stay held until rewritten."""
import json, re, copy
D = 'data/'
def load(w, n): return json.load(open(f'{D}{w}_L{n:02d}.json', encoding='utf-8'))
def save(w, n, d): json.dump(d, open(f'{D}{w}_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def rep(o, k, old, new):
    assert old in o[k], (k, old[:50], o[k][:120]); o[k] = o[k].replace(old, new)
def shift(rows, start, delta):
    """Renumber 'Class slide(s) N(–M)' in plan rows[start:] by delta."""
    for r in rows[start:]:
        def f(m):
            a = int(m.group(2)) + delta; b = m.group(3)
            return m.group(1) + str(a) + (('–' + str(int(b) + delta)) if b else '')
        r['do'], k = re.subn(r'(Class slides? )(\d+)(?:–(\d+))?', f, r['do'], count=1); assert k == 1, r
def row(t, b, do): return {"time": t, "block": b, "do": do}
GAZ = '../projects/holiday.html'

# ═════════════ BRISTOL ═════════════
w = 'bristol'
L10, L11, L13 = load(w, 10), load(w, 11), load(w, 13)
gaz_slide = copy.deepcopy(L13['teach']['slides'][1]); assert gaz_slide['title'] == 'My Holiday Gazette'
gaz_row = copy.deepcopy(L13['teacher']['plan'][1]); assert 'Gazette' in gaz_row['block']
TTT7 = next(a['url'] for a in L11['also'] if a['label'].startswith('Times Table Trail, Lesson 7'))
MEM = next(a['url'] for a in L11['also'] if a['label'] == 'Reading Foundations: Magic-e Master')
MES = next(a['url'] for a in L11['also'] if a['label'] == 'Reading Foundations: Magic-e Sentences')

# ── Lesson 10: Mon Jan 4, Zoom
d = L10
d['card']['desc'] += " It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b> pages."
t = d['teacher']
rep(t, 'objective', "In person: she handles the play money, taps and types her own answers.",
    "On Zoom: you run the shop on camera with the play money; she counts along with her own counters and says her answers; you tap and type. Her first lesson after the winter break: it opens with a short welcome back (her Holiday Gazette pages).")
t['materials'] = [
 "Zoom with screen share (open the <b>Class lesson</b> from the course page, code 9110)",
 "On your desk, in view of your camera: play money (about 12 $5 bills, 10 $10 bills and 30 $1 bills), index-card price tags ($4 each, $5 each, $6 each, $10 each), 5–6 small toys or objects to \"sell\", 3 paper plates, the whiteboard and a marker",
 "At her home (ask Tia to set out before the lesson): about 30 small things to count with (pennies, buttons or dried beans), 3 paper plates or bowls, paper and a marker",
 "Her Holiday Gazette pages (River's Diary and her Tray Math), next to the computer",
 "The book she is reading now",
 "Packet (2 pages): print it and bring it on Tuesday (it is on Wednesday's line of the Lesson 11 task list)"]
P = t['plan']; assert P[1]['block'] == 'Book Talk' and P[2]['block'] == 'Recall' and len(P) == 11
shift(P, 1, 1)
P[0] = row("0:00–0:02", "Welcome back", "Class slide 1. Share your screen. Welcome her back. Check her counters, plates, paper, marker, book and Gazette pages. Write PRICE and HOW MANY on the whiteboard.")
g = copy.deepcopy(gaz_row); assert g['time'] == "0:02–0:06"
P[1] = row("0:06–0:09", "Book Talk", "Class slide 3. Trimmed to 3 minutes for the welcome back. What she read over the break and a clue she found.")
P[2]['do'] = "Class slide 4. Check her break work first. She says the 3 detective questions on the first item, then says her answers; you tap and type."
P.insert(1, g)
def pset(block, do):
    r = next(x for x in P if x['block'] == block); n = re.match(r'Class slides? [\d–]+\. ', r['do']).group(0); r['do'] = n + do
pset("Price + shop words", "You hold each price tag up to the camera; she reads it three ways; she says and spells price, total, factor, product, multiple while you write them.")
pset("Skip count the money", "You lay one $5 bill per collar on camera and she counts aloud; then $10 bills. Bills (jumps) vs dollars (last number).")
pset("Price × how many + build", "Frame: how many × price = total. She pays for 3 toys at $6 with her counters on 3 plates and tells you the groups to set on screen. Factors and product.")
pset("Shop role-play", "You are the customer. She writes each number sentence on her paper and reads it to you before giving the total.")
pset("Who spends more + shop problems", "You model finding both totals; then she solves three shop problems on her paper.")
pset("Wrap-up", "Show tonight's task list: the Lesson 10 Practice and 10 minutes of reading. Nothing else tonight. Lesson 11 is Tuesday, in person.")
t['notes'] = ("This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> pages (River's Diary and her Tray Math), about 4 minutes, held up to the camera. "
  "To keep the class at 60 minutes, the hello is 2 minutes and the Book Talk is trimmed from 6 to 3 minutes. On Zoom she cannot tap your screen: on every slide she says the answer and you tap or type it. You run the shop on camera; she counts along with her own counters and plates. "
  "She passed the Lesson 10 Show What You Know with 88 on Dec 16, before this class; her one miss was a who-spends-more story, so give class slides 12 to 15 the most time. "
  "Tonight is light on purpose: only the Lesson 10 Practice and 10 minutes of reading. The Lesson 10 Packet is on Wednesday's line of the Lesson 11 task list; hand it to her on Tuesday. "
  "Lesson 11 (Tuesday, in person) is <b>Prove it</b>; after it she retakes Pathways Week 7 Math with you. Check her spelling of the five words on packet page 2; the Pathways retake asks her to type some of them.")
d['tasks'] = ['Monday night: do the <a href="practice-10.html"><b>Lesson 10 Practice</b></a>.',
              'Monday night: read your book for <b>10 minutes</b>.',
              'Lesson 11 is <b>Tuesday, in person</b>. Bring your book.']
a = d['also'][0]; assert a['label'] == 'Reading Foundations: Reading Star'
a['how'] = "Reading practice. If you have not reached 90 yet, do it this week. Show what you can do as a reader. Aim for 90 or more. If it is locked, type 1111."
S = d['teach']['slides']; assert len(S) == 16 and S[15]['title'] == 'Your plan for the break'
S[0]['title'] = 'Welcome Back: Price Tags and Totals'
S[0]['text'] = "Welcome back from your break! 🎉 First, show your <b>Holiday Gazette</b>.<br>" + S[0].get('text', '')
S[0]['notes']['do'] = ("Share your screen. Before you start, set up the shop on your desk in view of your camera: 5–6 toys with index-card price tags ($4 each, $5 each, $6 each, $10 each), play money in piles by bill, 3 paper plates, the whiteboard and a marker. "
                       "Check that she has, next to her: about 30 counters, 3 plates, paper, a marker, her book and her Holiday Gazette pages.")
S[0]['notes']['say'] = "\"Welcome back! First, your Holiday Gazette. Before the break you became a word problem detective. Today the Critter Club has a pet shop sale. You are the shopkeeper. You will find out what things cost.\""
rep(S[1]['prompts'], 0, "since Thursday", "over the break")
S[1]['notes']['do'] = "Book talk, about 3 minutes (trimmed for the welcome back). She tells you about a clue she found. If she finished <i>Amy and the Missing Puppy</i>, use the book she is reading now."
S[2]['notes']['do'] = "Check her break work first. Zoom: she cannot tap your screen. She says the 3 detective questions out loud on the first item, then says each answer and you tap or type it for her."
S[3]['notes']['do'] = "Hold a toy with a $4 tag up to your camera. She reads the tag three ways: $4 each, $4 per bone, $4 a bone. Then she reads two more tags the same way."
S[7]['notes']['do'] = "Reveal step by step. Write the frame on the whiteboard: how many × price = total. She puts 4 counters on each of 6 plates (she uses her 3 plates twice, or draws circles)."
S[8]['notes']['do'] = "She pays for 3 toys at $6 with her counters on 3 plates, then tells you the groups to set on screen."
S[9]['notes']['do'] = "You play the customer with the real toys and play money on camera. She writes each number sentence on her paper and reads it to you before she says the total. Add one or two of your own orders if time allows."
e = S[15]; e['title'] = 'Your plan before Tuesday'
e['text'] = "Your next lesson is Lesson 11, on Tuesday, in person. Tell your teacher."
e['notes']['do'] = "Stop sharing for the first question so she answers from memory. Then share the course page and show tonight's task list: the Lesson 10 Practice and 10 minutes of reading. Lesson 11 is Tuesday, in person."
e['notes']['say'] = "\"Tonight: the Lesson 10 Practice and 10 minutes of reading. That's all. On Tuesday I see you in person.\""
S.insert(1, gaz_slide)
save(w, 10, d)

# ── Lesson 11: Tue Jan 5, in person
d = L11
rep(d['card'], 'desc', " It is her last lesson before the winter break, so the break work is light and the Holiday Gazette comes first.", "")
rep(d['card'], 'desc', "with Jonathan", "with Mr. Jonathan")
d['win'] = "Case closed! You are ready for the Trading Post!"
t = d['teacher']
rep(t, 'objective', " Last lesson before the winter break.", "")
M = t['materials']; assert M[7].startswith('To send home for Lesson 13')
M[1] = "Play money ($5 and $10 bills, plus about 24 $1 bills) and the price-tag cards from Lesson 10"
M[4] = "Printed Lesson 10 Packet and Lesson 11 Packet (2 pages each) to send home (Lesson 10's is on Wednesday's line of this task list; Lesson 11's is on the Lesson 13 task list)"
del M[7]
P = t['plan']; rep(P[2], 'do', "Wednesday's work", "Monday night's work"); assert P[9]['block'] == 'Break plan'
P[9]['block'] = 'Wrap-up'
P[9]['do'] = "Class slide 15. Show the task list (Tuesday right after class, Tuesday night and Wednesday). Lesson 13 is Thursday, in person. If time allows, she starts the After-Class Lesson right away while you are there (see notes)."
rep(t, 'notes', "Otherwise do it with her at Lesson 14, the first in-person lesson after the break (a Tuesday), right after class (the task list tells Tia it is done with you, not alone; Lesson 13 is on Zoom).",
    "Otherwise do it with her at Lesson 13 (Thursday, in person), right after class (the task list tells Tia it is done with you, not alone).")
i = t['notes'].index("<b>Last lesson before the winter break.</b>")
t['notes'] = t['notes'][:i] + ("Tonight: the After-Class Lesson (and the retake if she passes) and the Lesson 11 Practice. Wednesday: the Lesson 10 Packet (pages 1 and 2) and Reading Foundations: Magic-e Sentences. "
  "The Lesson 11 Packet, Times Table Trail, Lesson 7 and Reading Foundations: Magic-e Master are on the Lesson 13 task list (Friday to Sunday). "
  "Lesson 13 (Thursday, in person) starts contractions; bring 6 paper strips (or index cards cut in half) and 4 sticky notes for it.")
d['tasks'] = [
 'Tuesday, right after class: do the <a href="lesson-11.html"><b>After-Class Lesson</b></a>. Pass <b>Show What You Know</b> with 85.',
 'Tuesday, after you pass: do <b>Pathways Week 7 Math</b> again <b>with Mr. Jonathan</b> (link above, under <b>Also do</b>). You need 85. Not done yet? Mr. Jonathan will tell you when.',
 'Tuesday night: do the <a href="practice-11.html"><b>Lesson 11 Practice</b></a>.',
 f'Wednesday: do the <a href="packet-10.html"><b>Lesson 10 Packet</b></a>, pages 1 and 2. <span data-ela></span>Then do the reading lesson <a href="{MES}" target="_blank"><b>Reading Foundations: Magic-e Sentences</b></a>. Read sentences with magic e words smoothly. Aim for 90. If it is locked, type 1111.',
 'Every day: read your book for <b>10 minutes</b>.',
 'Lesson 13 is <b>Thursday, in person</b>. Bring your book.']
A = d['also']
rep(A[0], 'how', "with Jonathan", "with Mr. Jonathan")
rep(A[1], 'how', "Do it on Saturday (it is on your task list).", "Do it on Wednesday (it is on your task list).")
rep(A[2], 'how', "Do this lesson in the second week of the break.", "Do this lesson on Saturday (it is on the Lesson 13 task list).")
rep(A[3], 'how', "Reading practice for the break. Do it in the second week of the break (it is on your task list).", "Reading practice. Do it on Sunday (it is on the Lesson 13 task list).")
S = d['teach']['slides']
rep(S[0]['notes'], 'say', " This is our last lesson before the winter break!", "")
rep(S[2]['notes'], 'do', "Wednesday's work", "Monday night's work")
e = S[14]; assert e['title'] == 'Your break plan'
e['title'] = 'Your plan before Thursday'
e['text'] = "Your next lesson is Lesson 13, on Thursday, in person."
assert 'Holiday Gazette' in e['prompts'][3]; e['prompts'][3] = "What will you do on <b>Wednesday</b>?"
e['notes']['do'] = ("Turn the screen away for the first question so she answers from memory. Then open the course page and show the task list: Tuesday right after class, Tuesday night and Wednesday. "
                    "Hand her the Lesson 10 Packet and the Lesson 11 Packet. Lesson 13 is Thursday, in person. If time allows, she starts the After-Class Lesson right away while you are there.")
e['notes']['say'] = "\"First the After-Class Lesson and Show What You Know, right here with me. Then Pathways with me. Tonight: the Lesson 11 Practice. Wednesday: the Lesson 10 Packet and a reading lesson. On Thursday I see you again.\""
save(w, 11, d)

# ── Lesson 13: Thu Jan 7, in person
d = L13
rep(d['card'], 'desc', "with paper strips and sticky notes at home", "with paper strips and sticky notes")
rep(d['card'], 'desc', " It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b> pages.", "")
t = d['teacher']
rep(t, 'objective', "It is on Zoom: she builds with paper strips at home and says her answers; you tap and type. Her first lesson after the winter break: it opens with a short welcome back (her Holiday Gazette pages).",
    "In person: she builds with paper strips and taps and types her own answers.")
t['materials'] = ["The <b>Class lesson</b> open on your laptop (course page, code 9110); she taps and types her own answers",
                  "6 paper strips (or index cards cut in half), 4 sticky notes and a marker",
                  "Paper and pencil for drawing an apostrophe and a comma",
                  "The book she is reading now",
                  "The Lesson 11 Packet, if she does not have it yet (it is on Friday's line of this task list). The Lesson 13 Packet is on the Lesson 14 task list."]
P = t['plan']; assert 'Gazette' in P[1]['block'] and len(P) == 15
del P[1]; shift(P, 1, -1)
P[0] = row("0:00–0:03", "Hello", "Class slide 1. Set out the paper strips, sticky notes, marker and her book.")
P[1] = row("0:03–0:09", "Book Talk", "Class slide 2. What happened in her book since Tuesday, a part where someone talks, how she knows (quotation marks).")
assert P[2]['block'] == 'Math recall'; P[2]['do'] = "Class slide 3. Check her Lesson 11 After-Class score and Wednesday's work first. She taps and types her own answers."
def pset(block, do):
    r = next(x for x in P if x['block'] == block); n = re.match(r'Class slides? [\d–]+\. ', r['do']).group(0); r['do'] = n + do
pset("What is a contraction? + the apostrophe", "Two sentences that mean the same thing; she draws an apostrophe and a comma on paper.")
pset("Which letters are gone?", "She answers and spells, then types.")
pset("Right spot or wrong spot", "She names the box, then taps it.")
pset("Wrap-up", "Show the task list (Thursday night, Friday and the weekend). Lesson 14 is Monday, on Zoom.")
i = t['notes'].index("Engine note:")
t['notes'] = ("In person. If the Pathways Week 7 Math retake is still open, do it with her today, right after class. "
  "Thursday night: the After-Class Lesson (it ends with Show What You Know, 3 question sets that rotate on retakes) and 10 minutes of reading. Friday: the Lesson 13 Practice and the Lesson 11 Packet. Saturday: Times Table Trail, Lesson 7. Sunday: Reading Foundations: Magic-e Master. "
  "The Lesson 13 Packet and Reading Foundations: Syllables stay on the Lesson 14 task list. Check her score before Monday. Lesson 14 (Monday, Jan 11, on Zoom) is the contraction families. "
  "If she scores under 85, start Lesson 14 with 10 minutes of paper strips (do not, is not, did not, can not), then have her retake Show What You Know (new set) before the Lesson 14 After-Class Lesson. ") + t['notes'][i:]
d['tasks'] = [
 'Thursday night: do the <a href="lesson-13.html">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.',
 'Thursday night: read your book for <b>10 minutes</b>. Look for a word that ends with <b>n\'t</b>.',
 'Friday: do the <a href="practice-13.html"><b>Lesson 13 Practice</b></a>. Then do the <a href="packet-11.html"><b>Lesson 11 Packet</b></a>, pages 1 and 2.',
 f'Saturday: do <a href="{TTT7}" target="_blank"><b>Times Table Trail, Lesson 7</b></a>. Ask the 3 detective questions on every word problem before you answer. If it is locked, type 1111.',
 f'<span data-ela></span>Sunday: do the reading lesson <a href="{MEM}" target="_blank"><b>Reading Foundations: Magic-e Master</b></a>. Show that you can read magic e words and sentences. Aim for 90. If it is locked, type 1111.',
 'Lesson 14 is <b>Monday, on Zoom</b>. Have your book next to you.']
rep(d['also'][0], 'how', "Reading practice for this week. Do it on Tuesday night, after Lesson 14 (it is on the Lesson 14 task list).", "Reading practice. Do it after Lesson 14 (it is on the Lesson 14 task list).")
S = d['teach']['slides']; assert len(S) == 18
S[0]['title'] = 'Contractions: The not Family'
rep(S[0], 'text', "Welcome back from your break! 🎉 First, show your <b>Holiday Gazette</b>.<br>Then: some", "Some")
S[0]['notes']['do'] = "Set out on the table: 6 paper strips (or index cards cut in half), 4 sticky notes, a marker and her book. Today is in person, so she taps and types her own answers."
S[0]['notes']['say'] = "\"Today you learn a new kind of word. Two words push together and become one short word.\""
rep(S[2]['prompts'], 0, "over the break", "since Tuesday")
rep(S[2]['starters'], 0, "Over the break, …", "Since Tuesday, …")
S[2]['notes']['do'] = "About 6 minutes. If she finished <i>Amy and the Missing Puppy</i>, use the book she is reading now. She shows you the page."
S[3]['notes']['do'] = "Check her Lesson 11 After-Class score and Wednesday's work first. She taps and types her own answers. She names the trick first."
rep(S[3]['notes'], 'listen', "note it for Tuesday", "note it for Monday")
S[5]['notes']['do'] = "She draws an apostrophe and a comma on paper and shows you."
S[9]['notes']['do'] = "She says the answer and spells it, then types it herself."
S[10]['notes']['do'] = "She reads each word out loud and says \"right spot\" or \"wrong spot\", then taps the word and the box."
S[11]['notes']['do'] = "She spells each one out loud, saying \"apostrophe\" where it goes, then types it."
S[12]['notes']['do'] = "She answers out loud, then types."
S[14]['notes']['do'] = "She reads each sentence out loud with the contraction she picks, then taps it."
S[17]['notes']['do'] = "Turn the screen away for the first question so she answers from memory. Then open the course page and show the task list. Lesson 14 is Monday, on Zoom."
S[17]['notes']['say'] = "\"Tonight: the After-Class Lesson and 10 minutes of reading. Friday: the Practice and a Packet. Look for n't words when you read! On Monday I see you on Zoom.\""
del S[1]
save(w, 13, d)

# ═════════════ BAILEY ═════════════
w = 'bailey'
L10, L11, L13 = load(w, 10), load(w, 11), load(w, 13)
gaz_slide = copy.deepcopy(L13['teach']['slides'][1]); assert gaz_slide['title'] == 'The Holiday Gazette'
gaz_row = copy.deepcopy(L13['teacher']['plan'][1]); assert 'Gazette' in gaz_row['block']
DS4 = 'https://kingcretot.github.io/KCE_Math_Foundations/world4/lesson4.html'; DS5 = 'https://kingcretot.github.io/KCE_Math_Foundations/world4/lesson5.html'
SUM = 'https://readingpower.kingcretot.com/KCE_RP_U7L7_Summarize.html'
assert DS4 in L11['tasks'][4] and SUM in L11['tasks'][4] and DS5 in L11['tasks'][5]

# ── Lesson 10: Mon Jan 4, Zoom
d = L10
d['card']['desc'] += " It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b>."
t = d['teacher']
t['objective'] += " On Zoom: she deals beans into cups at home and says her answers; you tap and type. Her first lesson after the winter break: it opens with a short welcome back (her Holiday Gazette)."
M = t['materials']; assert len(M) == 7 and 'beans' in M[2] and 'Index cards' in M[3]
t['materials'] = ["Zoom: share your screen with the <b>Class lesson</b> (teacher code 9110)",
                  "Whiteboard and marker (Jonathan), visible on camera",
                  "At Bailey's home (ask Tia to set out before the lesson): about 50 dried beans or counters and 7 small cups or paper plates",
                  "Index cards at her home: her three triangle cards from Lesson 9 plus 5 blank cards",
                  M[4],
                  "Her Holiday Gazette (the front-page story and the Kindness Report), next to the computer",
                  M[5],
                  "Packet (2 pages): print it and bring it on Tuesday (it is on Wednesday's line of the Lesson 11 task list)"]
P = t['plan']; assert len(P) == 10 and P[1]['block'] == 'Book Talk' and P[2]['block'] == 'Warm-up review'
shift(P, 1, 1)
P[0] = row("0:00–0:02", "Welcome back", "Class slide 1. Share your screen. Welcome her back. Confirm beans, 7 cups, paper, pencil, 5 blank cards, her triangle cards from Lesson 9 and her Gazette are at her table.")
g = copy.deepcopy(gaz_row); assert g['time'] == "0:02–0:06"
P[1] = row("0:06–0:09", "Book Talk", "Class slide 3. Trimmed to 3 minutes for the welcome back. How Hiccup has changed and what Toothless wants; every answer backed with a detail.")
P[2]['do'] = "Class slide 4. A quick review of the big idea from before the break. One quiz each way with the triangle cards from Lesson 9, then the three review items; she says each answer and you type."
P.insert(1, g)
def pset(block, do):
    r = next(x for x in P if x['block'] == block); n = re.match(r'Class slides? [\d–]+\. ', r['do']).group(0); r['do'] = n + do
pset("Who belongs?", "She says her choice and you tap: pick the family member; decide in or out for the 6, 9, 54 family and say why.")
pset("Word work and exit ticket", "Clue words and one sentence with surplus and remainder; then three exit-ticket items on her own. She says each answer and you type exactly what she says. Note any miss for Lesson 11.")
pset("Wrap-up", "Course page on your screen share: tonight the After-class lesson (needs 90) and 10 minutes of reading; nothing else tonight. Lesson 11 is Tuesday, in person.")
t['notes'] = ("This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> (the front-page story and the Kindness Report), about 4 minutes, held up to the camera. "
  "To keep the class at 60 minutes, the Book Talk is trimmed from 7 to 3 minutes. On Zoom she moves the beans and cards at home and says her answers; you tap and type. "
  "Bailey takes the Lesson 10 Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Tuesday. If it is under 90, start Lesson 11 (Tuesday, in person) with leftovers (32 ÷ 6, 25 ÷ 8) and one fact family before the Lesson 11 work, and she retakes it (she gets a brand-new question set). "
  "If the remainder questions are the misses, reteach briefly; remainders come back in full in Week 6 (Lessons 16–18). Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. The Lesson 10 Practice and Packet are on Wednesday's line of the Lesson 11 task list; hand her the Packet on Tuesday.")
d['tasks'] = ['Monday night: do the <a href="lesson-10.html"><b>After-class lesson</b></a>. It ends with <b>Show What You Know</b>. You need 90.',
              'Monday night: read <i>How to Train Your Dragon</i> for 10 minutes. Find a moment when a character has a <b>surplus</b> of something, or when something is <b>scarce</b>.',
              'Lesson 11 is <b>Tuesday, in person</b>. Bring your fact family cards.']
a = d['also'][0]; assert a['label'].startswith('Pathways Week 12 Reading')
a['how'] = "Reading practice. If you have not reached 85 yet, do it this week. Read nonfiction and use details from the text. Aim for 85 or more. If it is locked, type 1111."
S = d['teach']['slides']; assert len(S) == 16
S[0]['title'] = 'Welcome Back! Fact Families and Leftovers'
rep(S[0], 'text', "On Thursday you learned", "Welcome back from your break! 🎉 First, present your <b>Holiday Gazette</b>. Before the break you learned")
S[0]['notes']['do'] = ("Share your screen. Before you start, check that Bailey has at her table: about 50 dried beans, 7 cups, paper and a pencil, 5 blank index cards, her three triangle cards from Lesson 9, her book and her Holiday Gazette. "
                       "Keep your whiteboard in view of your camera. On Zoom she cannot tap or type on your screen: she says each answer and you tap or type it.")
S[0]['notes']['say'] = "\"Welcome back! First, your Holiday Gazette. Before the break you learned the big idea: division asks a multiplication question. Today you get two new tools: fact families, and what to do with leftovers.\""
rep(S[1]['notes'], 'ask', "since Thursday", "over the break")
assert S[2]['title'] == "Thursday's big idea"; S[2]['title'] = "The big idea"
S[2]['notes']['do'] = "Before the slide, 1 minute with her triangle cards from Lesson 9: she quizzes you on one, then you quiz her on one. She says her answers and you type."
rep(S[2]['notes'], 'ask', "before you type", "before you answer")
S[3]['notes']['do'] = "Flip one card at a time on your screen. She reads it aloud and gives a use outside math. Write <b>fact family</b> and <b>remainder</b> on the whiteboard; you will add to them later."
S[6]['notes']['do'] = "She says her choice and why; you tap it."
S[7]['notes']['do'] = "She can lay her 6, 9, 54 triangle card next to her screen while she decides. She says in or out; you type."
S[12]['notes']['do'] = "She says all five steps out loud from memory BEFORE you tap. Then she says the order and you tap."
S[13]['notes']['do'] = "She says each answer; you type."
S[14]['notes']['do'] = "She answers on her own. Do not help. You type exactly what she says. Note what she misses: that is where to start Lesson 11."
e = S[15]; assert e['title'] == 'Your plan for the break'
e['title'] = 'Your plan before Tuesday'
e['text'] = "The next lesson is <b>Lesson 11</b>, on Tuesday, in person. Here is your plan."
T = e['steps']; assert len(T) == 4
T[0]['text'] = "<b>Tonight:</b> the After-class lesson for Lesson 10 (ends with Show What You Know). You need 90."
T[1]['text'] = "<b>Tonight:</b> read <i>How to Train Your Dragon</i> for 10 minutes. That is all for tonight."
T[2]['text'] = "<b>Wednesday:</b> the Lesson 10 Practice and the Lesson 10 Packet (they are on Tuesday's list)."
T[3]['text'] = "<b>Tuesday in person:</b> Lesson 11."
e['tip'] = "Keep your fact family cards. Bring them on Tuesday."
e['notes']['do'] = "Open the course page on your screen share and go through the Lesson 10 task list with her (and with Tia if she is there): only two things tonight."
e['notes']['say'] = "\"Tonight is short on purpose: the After-class lesson and 10 minutes of reading. The Lesson 10 practice and packet are on Tuesday's list. Tuesday I see you in person.\""
S.insert(1, gaz_slide)
save(w, 10, d)

# ── Lesson 11: Tue Jan 5, in person
d = L11
rep(d['card'], 'desc', "The after-class lesson is that night; the practice and the packet follow on Friday and Saturday. It is her last lesson before the winter break: the break work is light and split over two weeks, alongside the Holiday Gazette.",
    "The after-class lesson is that night; the Lesson 10 practice and packet follow on Wednesday.")
rep(d, 'win', " Enjoy your break! ❄️", "")
t = d['teacher']
rep(t, 'objective', " Last lesson before the winter break.", "")
t['materials'][6] = "Packets: print the Lesson 10 Packet and the Lesson 11 Packet (2 pages each) to send home; Lesson 10's is on Wednesday's line of this task list, Lesson 11's is on the Lesson 13 task list"
P = t['plan']; assert P[9]['block'] == 'Exit ticket and wrap-up'
P[9]['do'] = ("Class slides 14–15. Three items on her own; she types each answer (note any miss for the review at the start of Lesson 13, Thursday, in person). "
              "Then the task list on the course page: tonight the After-class lesson; Wednesday the Lesson 10 Practice and the Lesson 10 Packet. Lesson 13 is Thursday, in person.")
t['notes'] = ("The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score that evening. "
  "If she scores under 90, she does the Lesson 11 Practice (it is on the Lesson 13 task list, for Friday), then retakes Show What You Know (she gets a brand-new question set). "
  "If the misses are still there on Thursday, open Lesson 13 with 8 minutes of sharing vs grouping with beans and cups, and look at which misses dominate (story interpretation, unknowns, or confirming); reteach only that one. "
  "Wednesday carries the Lesson 10 Practice and Packet. The Lesson 11 Practice and Packet, Division Station, Lessons 4 and 5 and Reading Power: Summarizing Nonfiction are on the Lesson 13 task list (Friday to Sunday). "
  "Pathways Week 13 Reading is not on a list yet; it goes on the Lesson 14 list when that lesson is rewritten. Long division starts at Lesson 13 (Thursday, in person); bring 9 dimes, about 40 pennies and 6 paper plates for it. Reading Power: Nonfiction Ninja is not assigned yet.")
d['tasks'] = [
 'Tuesday night: do the <a href="lesson-11.html"><b>After-class lesson</b></a>. It ends with <b>Show What You Know</b>. You need 90.',
 'Wednesday: do the <a href="practice-10.html"><b>Lesson 10 Practice</b></a>. Then do the <a href="packet-10.html"><b>Lesson 10 Packet</b></a>, pages 1 and 2.',
 'Every day: read <i>How to Train Your Dragon</i> for 10 minutes. Find a moment when a character is <b>resilient</b>.',
 'Lesson 13 is <b>Thursday, in person</b>. Bring your fact family cards.']
S = d['teach']['slides']
rep(S[13]['notes'], 'do', "at the start of Lesson 14 (Tuesday, in person, after the break)", "at the start of Lesson 13 (Thursday, in person)")
S[13]['notes']['listen'] = "All three right means she is ready for the after-class lesson tonight."
e = S[14]; assert e['title'] == 'Your break plan'
e['title'] = 'Your plan before Thursday'
e['text'] = "The next lesson is <b>Lesson 13</b>, on Thursday, in person. Here is your plan."
T = e['steps']; assert len(T) == 4
T[1]['text'] = "<b>Wednesday:</b> the Lesson 10 Practice and both pages of the Lesson 10 Packet."
T[2]['text'] = "<b>Every day:</b> read <i>How to Train Your Dragon</i> for 10 minutes."
T[3]['text'] = "<b>Thursday in person:</b> Lesson 13, long division."
e['notes']['do'] = "Open the course page and go through the Lesson 11 task list with her (and with Tia if she is there). Hand her the Lesson 10 Packet and the Lesson 11 Packet. Lesson 13 is Thursday, in person."
e['notes']['say'] = "\"Tonight: the After-class lesson. Wednesday: the Lesson 10 practice and packet. Thursday I see you again, and you start long division.\""
save(w, 11, d)

# ── Lesson 13: Thu Jan 7, in person
d = L13
rep(d['card'], 'desc', "learns <b>long division</b> on Zoom:", "learns <b>long division</b>:")
rep(d['card'], 'desc', " It is her first lesson after the winter break, so it opens with her <b>Holiday Gazette</b>.", "")
t = d['teacher']
rep(t, 'objective', " Her first lesson after the winter break: it opens with a short welcome back (her Holiday Gazette).", "")
M = t['materials']; assert len(M) == 7 and 'Gazette' in M[4] and 'dimes' in M[2]
t['materials'] = ["The <b>Class lesson</b> on a laptop or tablet (teacher code 9110); she taps and types her own answers",
                  "Whiteboard and marker, with the four steps written on it",
                  "9 dimes and about 40 pennies (or 9 paper strips for tens and 40 beans for ones), 6 paper plates",
                  "Paper and a pencil for Bailey", M[5],
                  "The Lesson 11 Packet, if she does not have it yet (it is on Friday's line of this task list). The Lesson 13 Packet is on the Lesson 14 task list."]
P = t['plan']; assert len(P) == 15 and 'Gazette' in P[1]['block'] and P[3]['block'] == 'Fact warm-up'
del P[1]; shift(P, 1, -1)
P[0] = row("0:00–0:02", "Hello and materials", "Class slide 1. Dimes, pennies, plates, paper and pencil on the table. Quick fact: how many 4s fit in 8?")
P[1] = row("0:02–0:08", "Book Talk", "Class slide 2. Retell what she read since Tuesday in order; why step by step beats rushing.")
P[2] = row("0:08–0:11", "Fact warm-up", "Class slide 3. Check her Lesson 11 score and Wednesday's work first. Three facts she needs today; she types her own answers.")
def pset(block, do):
    r = next(x for x in P if x['block'] == block); n = re.match(r'Class slides? [\d–]+\. ', r['do']).group(0); r['do'] = n + do
pset("Put the steps in order", "72 ÷ 3: she taps the order, then writes it on paper.")
pset("Wrap-up", "Course page: tonight the After-class lesson (needs 90) and 10 minutes of reading; Friday to Sunday are on the task list. Lesson 14 is Monday, on Zoom.")
t['notes'] = ("In person. If her Lesson 11 misses are still there, open today with 8 minutes of sharing vs grouping with beans and cups before the long division work. "
  "The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Monday. "
  "If it is under 90, open Lesson 14 (Monday, Jan 11, on Zoom) with 10 minutes of 2-digit long division (try 72 ÷ 3 and 85 ÷ 5), saying each step out loud, then have her retake (she gets a brand-new question set). "
  "Friday: the Lesson 11 Practice and Packet. Saturday: Division Station, Lesson 4 and Reading Power: Summarizing Nonfiction. Sunday: Division Station, Lesson 5. "
  "The Lesson 13 Practice and Packet and Pathways Week 1 Reading are on the Lesson 14 task list. Lesson 14 builds directly on today: the same four steps with 3-digit numbers.")
d['tasks'] = [
 'Thursday night: do the <a href="lesson-13.html">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.',
 'Thursday night: read <i>How to Train Your Dragon</i> for 10 minutes. Find one moment when a character is <b>cautious</b>.',
 'Friday: do the <a href="practice-11.html"><b>Lesson 11 Practice</b></a>. Then do the <a href="packet-11.html"><b>Lesson 11 Packet</b></a>, both pages.',
 f'Saturday: do <a href="{DS4}" target="_blank"><b>Division Station, Lesson 4</b></a>. <span data-ela></span>Then do the reading lesson <a href="{SUM}" target="_blank"><b>Reading Power: Summarizing Nonfiction</b></a>. Sum up a nonfiction text in a few sentences. Aim for 90. If one is locked, type 1111.',
 f'Sunday: do <a href="{DS5}" target="_blank"><b>Division Station, Lesson 5</b></a>. If it is locked, type 1111.',
 'Lesson 14 is <b>Monday, on Zoom</b>. Have your long division paper next to you.']
rep(d['also'][0], 'how', "Reading practice for this week. Do it on Tuesday night (it is on the Lesson 14 task list).", "Reading practice. Do it after Lesson 14 (it is on the Lesson 14 task list).")
S = d['teach']['slides']; assert len(S) == 19
S[0]['title'] = 'Divide, Multiply, Subtract, Bring Down'
rep(S[0], 'text', "Welcome back from your break! 🎉 First, present your <b>Holiday Gazette</b>. ", "")
S[0]['notes']['do'] = "Set out on the table before she sits down: 9 dimes and about 40 pennies (or 9 paper strips for tens and 40 beans for ones), 6 paper plates, paper and a pencil. Keep your whiteboard where she can see it. Today is in person, so she taps and types her own answers."
S[0]['notes']['say'] = "\"In Lesson 11 you showed me you know your facts. Today those facts become a brand-new tool. If it looks big, remember: it is just one small step at a time, and I will be right here for every step.\""
rep(S[2]['prompts'], 0, "over the break", "since Tuesday")
S[2]['notes']['do'] = "About 6 minutes: the first prompt and one more. Let her read a line from the book if she wants."
S[3]['notes']['do'] = "Check her Lesson 11 score and Wednesday's work first. She types her own answers."
S[4]['notes']['do'] = "She taps one card at a time and reads the word and meaning aloud. Write <b>Divide · Multiply · Subtract · Bring down</b> on your whiteboard and keep it in view all lesson."
rep(S[5]['notes'], 'do', "Hands-on at home:", "Hands-on:")
rep(S[11]['notes'], 'do', "Hands-on at home:", "Hands-on:")
S[10]['notes']['do'] = "She answers out loud, then taps or types."
S[13]['notes']['do'] = "She taps the cards in order. Then she writes the whole problem on her paper."
S[14]['notes']['do'] = "She works on paper, then types each answer."
e = S[18]; e['title'] = 'What you learned + your plan before Monday'
T = e['steps']; assert len(T) == 4
T[2]['text'] = "<b>Friday to Sunday:</b> the Lesson 11 Practice and Packet, two Division Station lessons and one reading lesson (they are on your list)."
T[3]['text'] = "<b>Monday on Zoom:</b> Lesson 14, bigger numbers (3 digits)."
e['tip'] = "Keep your long division paper. Have it next to you on Monday."
e['notes']['do'] = "Open the course page and go through the Lesson 13 task list with her (and with Tia if she is there)."
e['notes']['say'] = "\"Tonight: the After-class lesson and 10 minutes of reading. Friday to Sunday are on your list, a little each day. Monday I see you on Zoom.\""
del S[1]
save(w, 13, d)
print('done')
