"""Dec 29, 2026: Bristol and Bailey, week of Jan 11 (Lessons 14, 15, 16).
Jonathan, Dec 29: the girls did not meet Dec 21 or 22, did no break work, and Lesson 10 (Mon Jan 4) is the welcome back.
So Lesson 14 (Mon Jan 11, Zoom) is NOT a first lesson back: the Holiday Gazette show-and-tell goes, and slide 2 becomes
ELA work (Bristol: a spelling check of the not family; Bailey: a sentence builder that joins two short sentences).
Lesson 15 (Tue Jan 12): Bailey's Book Talk becomes the reteach of the two Form A misses (what a character's actions show;
the resolution), 8 minutes, before Form B on Thursday.
Lesson 16 (Thu Jan 14, in person): Form B skill check first for both girls (Bristol: multiplication and division facts;
Bailey: reading a story), on her own, untimed, in place of the Book Talk. No break-work references remain.
Run once."""
import json
D = 'data/'
def load(w, n): return json.load(open(f'{D}{w}_L{n:02d}.json', encoding='utf-8'))
def save(w, n, d): json.dump(d, open(f'{D}{w}_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def rep(o, k, old, new):
    assert old in o[k], (k, old[:70], str(o[k])[:200]); o[k] = o[k].replace(old, new)
def sweep(d, pairs):
    """Replace exact strings anywhere in the lesson; each must be found at least once."""
    s = json.dumps(d, ensure_ascii=False)
    for old, new in pairs:
        o = json.dumps(old, ensure_ascii=False)[1:-1]; nw = json.dumps(new, ensure_ascii=False)[1:-1]
        assert o in s, ('sweep miss', old[:80]); s = s.replace(o, nw)
    return json.loads(s)

# ═════════ Lesson 14, Bristol (Mon Jan 11, Zoom)
w = 'bristol'; d = load(w, 14); t = d['teacher']; S = d['teach']['slides']; P = t['plan']
assert S[1]['kick'] == 'Show and Tell', 'run once'
rep(d['card'], 'desc', " It is her first lesson after the winter break, on Zoom, so it opens with her <b>Holiday Gazette</b> pages.",
    " It is on Zoom, and it opens with a quick spelling check of the not family.")
rep(t, 'objective', "Her first lesson after the winter break, on Zoom: it opens with a short welcome back (her Holiday Gazette pages and a quick remember check of the not family).",
    "On Zoom: it opens with a quick spelling check of the not family (from last week).")
t['materials'] = [m for m in t['materials'] if 'Gazette' not in m]
P[0]['do'] = ("Class slide 1. Share your screen. Check her word cards, sticky notes, paper, marker and book. "
              "Quick remember check: What is a contraction? What does the apostrophe do?")
P[1]['block'] = 'Spelling check: the not family'
P[1]['do'] = ("Class slide 2. You say 4 words (can't, didn't, isn't, don't); she writes each on her paper and holds it up. "
              "Then she reads her own sentence with one of them. Note any apostrophe in the wrong spot.")
rep(P[2], 'do', "Trimmed to 3 minutes for the welcome back.", "Trimmed to 3 minutes to leave room for the spelling check.")
rep(P[3], 'do', "Check her Lesson 13 After-Class score and her break work first.", "Check her Lesson 13 After-Class score first.")
S[0]['title'] = 'Contraction Families'
S[0]['text'] = ("Last week you met the <b>not</b> family. First, a quick spelling check. 📝<br>"
                "Today you meet <b>more families</b>! 👨‍👩‍👧")
S[0]['notes']['do'] = S[0]['notes']['do'].replace(", her book and her Holiday Gazette pages.", " and her book.")
assert 'Gazette' not in S[0]['notes']['do']
S[0]['notes']['say'] = ("\"Last week you learned the not family. First, a quick spelling check. "
                        "Then the families that go with I, you, he, she, it, we and they.\"")
S[0]['notes']['ask'] = "\"What do you remember from last week? What is a contraction? What does the apostrophe do?\""
S[1] = {"type": "talk", "kick": "Spell It", "title": "The not family",
        "text": "Mr. Jonathan says a word. Write it on your paper. Hold it up to the camera! ✏️",
        "prompts": ["Write the 4 words Mr. Jonathan says.", "Check each one: where is the <b>apostrophe</b>?",
                    "Read a sentence with one of your words."],
        "starters": ["I wrote …", "The apostrophe takes the place of …", "I can't … / I didn't …"],
        "notes": {"do": "About 4 minutes. Say each word, then a sentence, then the word again: can't (I can't find my shoe), didn't (River didn't bark), isn't (It isn't raining), don't (Cam, don't jump). She writes each on her paper and holds it up to the camera.",
                  "say": "\"Spelling check. I say the word, you write it. Take your time.\"",
                  "ask": "\"Which letter does the apostrophe take the place of?\" \"Read me a sentence with one of your words.\"",
                  "listen": "All 4 spelled right with the apostrophe where the o was. Note any word she misses; it goes in Thursday's word list and her packet check. A capital letter and a period on her sentence."}}
S[2]['prompts'][0] = "What happened in your book since last week?"
S[2]['starters'][0] = "Since last week, …"
rep(S[2]['notes'], 'do', "(trimmed for the welcome back)", "(trimmed to leave room for the spelling check)")
rep(S[3]['notes'], 'do', "Check her Lesson 13 After-Class score and her break work first.", "Check her Lesson 13 After-Class score first.")
rep(t, 'notes', "This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> pages (River's Diary and her Tray Math), about 4 minutes, held up to the camera, and a quick remember check of the not family. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and Recall from 4 to 3.",
    "On Zoom. It opens with a 4-minute spelling check of the not family from last week (can't, didn't, isn't, don't), written on paper and held up to the camera. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and Recall from 4 to 3. "
    "Thursday (Lesson 16) starts with her <b>Form B skill check</b> (multiplication and division facts, in person, on her own, untimed).")
assert not any(k in json.dumps(d, ensure_ascii=False) for k in ('Gazette', 'winter break', 'break work', 'over the break')), 'bristol 14 leftover'
save(w, 14, d)

# ═════════ Lesson 14, Bailey (Mon Jan 11, Zoom)
w = 'bailey'; d = load(w, 14); t = d['teacher']; S = d['teach']['slides']; P = t['plan']
assert S[1]['kick'] == 'Show and Tell', 'run once'
rep(d['card'], 'desc', " It is her first lesson after the winter break, so it opens with her <b>Holiday Gazette</b>.",
    " It is on Zoom, and it opens with a sentence builder: two short sentences become one longer one.")
rep(t, 'objective', "Her first lesson after the winter break, on Zoom: it opens with a short welcome back (her Holiday Gazette and a quick remember check of the four steps).",
    "On Zoom: it opens with a sentence builder (joining two short sentences with and, but, because or so) and a quick remember check of the four steps.")
t['materials'] = [m for m in t['materials'] if 'Gazette' not in m]
P[0]['do'] = ("Class slide 1. Share your screen. Check the play money or blocks, plates and paper at her table; your whiteboard on camera. "
              "Quick remember check: the four steps, in order.")
P[1]['block'] = 'Sentence builder'
P[1]['do'] = ("Class slide 2. She joins two short sentences into one with and, but, because or so, writes it on paper and holds it up. "
              "Check the comma before but and so, and the capital and period.")
rep(P[2], 'do', "Trimmed to 3 minutes for the welcome back. What happened over the break,", "Trimmed to 3 minutes. What happened since last week,")
rep(P[3], 'do', "Check her Lesson 13 score and break work first.", "Check her Lesson 13 score first.")
S[0]['title'] = 'Bigger Numbers, Same Four Steps'
S[0]['text'] = ("First, a sentence builder. ✍️ Last week you did long division with 2-digit numbers. Today the numbers have <b>3 digits</b>. "
                "Good news: the steps are exactly the same. You just do them one more time.")
rep(S[0]['notes'], 'do', ", her book, and her Holiday Gazette.", " and her book.")
S[0]['notes']['say'] = ("\"First, a sentence builder. Then long division again. You already know every step. "
                        "Today we just walk a longer road. One step at a time, and I will cheer for every single one.\"")
S[0]['notes']['ask'] = ("\"What do you remember from last week? What are the four steps, in order?\" "
                        "(Divide, multiply, subtract, bring down.) (Check her Lesson 13 score before class.)")
S[1] = {"type": "talk", "kick": "Sentence Builder", "title": "Two sentences become one",
        "text": "Join each pair with <b>and</b>, <b>but</b>, <b>because</b> or <b>so</b>. Write it on paper. Hold it up to the camera! ✍️",
        "prompts": ["Hiccup was scared. He walked into the cave. <i>(Use <b>but</b>.)</i>",
                    "Toothless was hungry. Hiccup found him a fish. <i>(Use <b>so</b>.)</i>",
                    "Write your own long sentence about your book with <b>because</b>."],
        "starters": ["Hiccup was scared, but …", "Toothless was hungry, so …", "… because …"],
        "notes": {"do": "About 4 minutes. She writes each joined sentence on paper and holds it up to the camera; she reads it out loud.",
                  "say": "\"Two short sentences can become one longer, stronger sentence. The joining word tells how the ideas connect.\"",
                  "ask": "\"Why did you pick that joining word?\" \"Where does the comma go?\"",
                  "listen": "A comma before but and so (not before because). One capital at the start, one period at the end, no second capital in the middle. Her own sentence has a real reason after because."}}
S[2]['prompts'][0] = "Tell what happened in the part you read since last week."
S[2]['starters'][0] = "Since last week, …"
rep(S[2]['notes'], 'do', "(trimmed for the welcome back)", "(trimmed to leave room for the sentence builder)")
S[3]['title'] = 'Last week: long division'
d = sweep(d, [("just like the leftover tens became ones in Lesson 13, before the break.", "just like the leftover tens became ones in Lesson 13."),
              ("\"I can't do it\" right after the break, when she is out of practice.", "\"I can't do it\" when the numbers get bigger.")])
t = d['teacher']
rep(t, 'notes', "This is her <b>first lesson after the winter break</b>, on Zoom, so it opens with a short welcome back: her <b>Holiday Gazette</b> (the front-page story and the Kindness Report), about 4 minutes, held up to the camera, and a quick remember check. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and the warm-up from 3 to 2.",
    "On Zoom. It opens with a 4-minute sentence builder (joining two short sentences with but, so and because; she writes on paper and holds it up) and a quick remember check. To keep the class at 60 minutes, the Book Talk is trimmed from 6 to 3 minutes and the warm-up from 3 to 2. "
    "Tuesday (Lesson 15) reteaches the two Form A reading misses (what a character's actions show; the resolution), and Thursday (Lesson 16) starts with her <b>Form B skill check</b> (reading a story, in person, on her own, untimed).")
assert not any(k in json.dumps(d, ensure_ascii=False) for k in ('Gazette', 'winter break', 'break work', 'over the break', 'before the break', 'Before the break')), 'bailey 14 leftover'
save(w, 14, d)

# ═════════ Lesson 15, Bristol (Tue Jan 12): one break-work line
w = 'bristol'; d = load(w, 15)
d = sweep(d, [("Look at her Lesson 13 packet page 1 (break work, if she brought it) for apostrophes in the wrong spot.",
               "Look at page 2 of her Lesson 13 Packet (Monday night's work, if she brought it) for apostrophes in the wrong spot.")])
t = d['teacher']
rep(t, 'notes', "If she scores under 85, start Lesson 16 with 5 minutes of the contraction cards (will not, let us, they are, I have, does not, she is) and have her retake",
    "If she scores under 85, give her 5 minutes of the contraction cards (will not, let us, they are, I have, does not, she is) right after Thursday's Form B skill check, and have her retake")
save(w, 15, d)

# ═════════ Lesson 15, Bailey (Tue Jan 12): reteach character actions and resolution
w = 'bailey'; d = load(w, 15); t = d['teacher']; S = d['teach']['slides']; P = t['plan']
assert S[1]['kick'] == 'Book Talk', 'run once'
P[0]['do'] = P[0]['do'].replace(" (break work)", ""); assert 'break' not in P[0]['do']
P[1] = {"time": "0:02–0:10", "block": "Reading reteach: actions and resolution",
        "do": "Class slide 2. 8 minutes, in her book. What one of Hiccup's actions shows about him (she names the trait and proves it), then the problem and how it was solved (the resolution). This reteaches her two Form A misses (#6 and #9) before Form B on Thursday."}
assert P[2]['time'] == '0:08–0:11' and P[3]['time'] == '0:11–0:16', (P[2]['time'], P[3]['time'])
P[2]['time'] = '0:10–0:12'; P[2]['do'] = P[2]['do'].replace("Class slide 3.", "Class slide 3. Trimmed to 2 minutes.")
P[3]['time'] = '0:12–0:16'; P[3]['do'] = P[3]['do'].replace("Class slide 4.", "Class slide 4. Trimmed to 4 minutes.")
S[1] = {"type": "talk", "kick": "Reading Detective", "title": "What actions show, and how problems end",
        "text": "Open <i>How to Train Your Dragon</i>. Find the proof on the page. 🔎",
        "prompts": ["Find a moment when Hiccup <b>does</b> something brave, clever or kind. What does that action <b>show</b> about him?",
                    "What was the <b>problem</b> in that part of the book?",
                    "How was the problem solved? That is the <b>resolution</b>."],
        "starters": ["When Hiccup …, it shows that he is … because …", "The problem was …", "The problem was solved when … That is the resolution."],
        "notes": {"do": "8 minutes. This reteaches the two questions she missed on the Form A skill check (#6, what a character's actions show; #9, resolution). She finds each answer in her book and reads the line that proves it. Do not mention the skill check score to her.",
                  "say": "\"Readers are detectives. What a character does tells us who he is, even when the book doesn't say it. And every problem in a story gets solved somehow; that ending is the resolution.\"",
                  "ask": "\"What word describes Hiccup there? What did he do that proves it?\" \"What was the problem? What happened that fixed it?\"",
                  "listen": "Action → trait → proof: a describing word (brave, clever, stubborn) tied to something he did, not just a retell. Resolution = how the problem was solved, not just the last thing that happened. If she retells, ask: \"So what does that show about him?\" or \"Was the problem fixed? How?\""}}
rep(t, 'notes', "Open Thursday's Lesson 16 with 8 minutes on that one part, then she retakes (a brand-new question set). Lesson 16 starts remainders, which needs a solid algorithm, so reteach computation first if more than one area slipped.",
    "Thursday opens with her Form B skill check, so give that one part 5 minutes right after Form B, then she retakes (a brand-new question set). Lesson 16 starts remainders, which needs a solid algorithm, so reteach computation first if more than one area slipped. "
    "<b>Reading reteach today:</b> she scored 8 of 10 on Form A (Dec 10) and missed #6 (what a character's actions show) and #9 (resolution). Slide 2 reteaches both in her book, 8 minutes. Form B is Thursday at the start of Lesson 16.")
assert 'break' not in json.dumps(t, ensure_ascii=False)
save(w, 15, d)

# ═════════ Lesson 16, Bristol (Thu Jan 14, in person): Form B first
w = 'bristol'; d = load(w, 16); t = d['teacher']; S = d['teach']['slides']; P = t['plan']
assert S[1]['kick'] == 'Book Talk', 'run once'
assert [p['time'] for p in P[:4]] == ['0:00–0:03', '0:03–0:09', '0:09–0:12', '0:12–0:16'], [p['time'] for p in P[:4]]
t['materials'].insert(0, "<b>Form B skill check</b> (Multiplication and Division Facts, 30 facts, pass 26), printed, and a pencil")
P[0]['do'] = "Class slide 1. Set out the Form B skill check face down, a pencil, paper, a marker, sticky notes, the whiteboard and her book."
P[1] = {"time": "0:03–0:11", "block": "Form B skill check",
        "do": "Class slide 2. Form B: 30 multiplication and division facts, on her own, untimed (pass 26). Same rules as Form A on Dec 10. Let it run if she needs more time; take the minutes from Recall and the vowel team intro. The Book Talk is skipped today."}
P[2]['time'] = '0:11–0:13'; P[2]['do'] = P[2]['do'].replace("Class slide 3.", "Class slide 3. Trimmed to 2 minutes.")
P[3]['time'] = '0:13–0:16'
S[0]['notes']['do'] = ("Set out on the table: the Form B skill check face down and a pencil, then paper, a marker, 2 sticky notes (or small paper squares), "
                       "the whiteboard and her book. Open the Class lesson on your laptop or tablet; today she taps and types her own answers.")
S[0]['notes']['say'] = "\"First, a skill check, just like the one in December. Then we start spelling teams: two letters that make one sound. Today: the ea team.\""
S[1] = {"type": "talk", "kick": "Skill Check", "title": "Form B: Facts",
        "text": "Work on your own, on paper. There is <b>no timer</b>. Take your time. ⭐",
        "prompts": ["Read each fact carefully. Is it <b>×</b> or <b>÷</b>?", "Write your answer. Skip a hard one and come back to it.",
                    "When you finish, check every answer once. Then turn the page over."],
        "starters": ["I check the sign first.", "I can use a fact I know.", "I'm done and I checked."],
        "notes": {"do": "About 8 minutes, untimed. Form B (30 facts, pass 26), on her own; do not help or hint. Write the minutes she took at the top. Grade it after class and log it in her Weekly Score Log; both Form A (28 of 30, Dec 10) and Form B passed = Secure.",
                  "say": "\"This is just like the skill check in December. On your own, no timer. Show me what you know.\"",
                  "ask": "Nothing during the check. After: \"Which ones felt hard?\"",
                  "listen": "On Form A she missed 8 × 8 (wrote 63) and 30 ÷ 10 (wrote 40). Watch those families. Her 11s and 12s are not taught yet."}}
S[2]['notes']['do'] = "Check Tuesday's After-Class score first. She spells won't out loud, then types and taps her own answers. 2 minutes today."
rep(t, 'notes', "Thursday night and the weekend",
    "<b>Form B skill check first</b> (30 facts, pass 26, untimed, on her own); it replaces the Book Talk, and Recall is trimmed to 2 minutes. Grade it after class, log it in her Weekly Score Log, file the graded copy in her Student Records, and send Tia the result. Thursday night and the weekend")
save(w, 16, d)

# ═════════ Lesson 16, Bailey (Thu Jan 14, in person): Form B first
w = 'bailey'; d = load(w, 16); t = d['teacher']; S = d['teach']['slides']; P = t['plan']
assert S[1]['kick'] == 'Book Talk', 'run once'
T = [p['time'] for p in P]
assert T == ['0:00–0:02', '0:02–0:08', '0:08–0:11', '0:11–0:17', '0:17–0:23', '0:23–0:30', '0:30–0:36', '0:36–0:39', '0:39–0:46',
             '0:46–0:50', '0:50–0:53', '0:53–0:56', '0:56–0:59', '0:59–1:00'], T
assert P[10]['block'] == 'Revise it' and P[11]['block'] == 'Word work', (P[10]['block'], P[11]['block'])
t['materials'].insert(0, "<b>Form B skill check</b> (Reading a Story, 10 questions, pass 9), printed, and a pencil")
P[0]['do'] = P[0]['do'].replace("Class slide 1.", "Class slide 1. Set the Form B skill check face down.", 1)
P[1] = {"time": "0:02–0:14", "block": "Form B skill check",
        "do": "Class slide 2. Form B: read the story and answer 10 questions, on her own, untimed (pass 9). Same rules as Form A on Dec 10. The Book Talk is skipped today, and Revise it and Word work (slides 15–16) are dropped to make room."}
new = ['0:14–0:17', '0:17–0:23', '0:23–0:29', '0:29–0:36', '0:36–0:42', '0:42–0:45', '0:45–0:52', '0:52–0:56']
for p, tm in zip(P[2:10], new): p['time'] = tm
del P[10:12]
assert [p['time'] for p in P][-2:] == ['0:56–0:59', '0:59–1:00']
S[0]['notes']['do'] = "Set the Form B skill check face down with a pencil. " + S[0]['notes']['do']
S[0]['notes']['ask'] = ("\"How did Tuesday night's Show What You Know go?\" Then, after Form B: \"What is 50 ÷ 8?\" (6 R 2.) "
                        "\"You did leftovers with facts in Lesson 10. Today they show up in long division.\"")
S[0]['notes']['say'] = ("\"First, a skill check, just like the one in December. Then long division: you already know every step. "
                        "Today there is one new thing at the very end: what is left over.\"")
S[1] = {"type": "talk", "kick": "Skill Check", "title": "Form B: Reading a Story",
        "text": "Read the story on your own. Then answer the questions. There is <b>no timer</b>. 📖",
        "prompts": ["Read the whole story first. Then read it again as you answer.", "For each question, find the proof in the story.",
                    "Think about what the characters' <b>actions</b> show and how the problem is <b>solved</b>."],
        "starters": ["The story says …", "This action shows …", "The problem is solved when …"],
        "notes": {"do": "About 12 minutes, untimed. Form B (10 questions, pass 9), on her own; do not help or hint. Write the minutes she took at the top. Grade it after class and log it in her Weekly Score Log. On Form A (Dec 10) she scored 8 of 10 and missed #6 (character's actions) and #9 (resolution), retaught on Tuesday. Both forms passed = Secure for 'Stories: plot, conflict and characters'.",
                  "say": "\"This is just like the skill check in December. On your own, no timer. Use what we practiced Tuesday: actions show who a character is, and the resolution is how the problem gets solved.\"",
                  "ask": "Nothing during the check. After: \"Which question made you think hardest?\"",
                  "listen": "Whether she goes back to the story for proof. Note her answers on the actions and resolution questions."}}
rep(t, 'notes', "The class lesson ends at the wrap-up;",
    "<b>Form B skill check first</b> (Reading a Story, 10 questions, pass 9, untimed, on her own); it replaces the Book Talk, and Revise it and Word work (slides 15–16) are dropped from today's plan to make room (use them only if she finishes Form B quickly). Grade it after class, log it in her Weekly Score Log, file the graded copy in her Student Records, and send Tia the result. If Tuesday's Show What You Know was under 90, give that one part 5 minutes right after Form B. The class lesson ends at the wrap-up;")
save(w, 16, d)
print('done')
