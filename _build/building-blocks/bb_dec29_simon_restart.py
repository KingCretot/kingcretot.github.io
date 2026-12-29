"""Dec 29, 2026: Bristol and Bailey restart (Jonathan, Dec 29, 1:24 PM: "we did not meet on zoom 21 or 22 and are not
meeting this week either we begin back in january - i dont think they completed any work over the past week either so
their next lesson january 4th needs to pick up where we last left off").
- Catch-up cards c8 (Mon Dec 21) and c9 (Tue Dec 22): NOT HELD.  c7 (Thu Dec 17, the last class): next lesson = Mon Jan 4.
- Lesson 10 (Mon Jan 4, Zoom): the Holiday Gazette show-and-tell becomes a short welcome back that does not assume any
  break work: Gazette only if she made it, then what she remembers from Lesson 9. Teacher notes carry her open list.
- Lesson 11 (Tue Jan 5): the open Dec 17 reading item goes on Wednesday's line.
No teaching content of Lessons 10, 11, 13 changes beyond this. Run once."""
import json
D = 'data/'
def load(w, n): return json.load(open(f'{D}{w}_L{n:02d}.json', encoding='utf-8'))
def save(w, n, d): json.dump(d, open(f'{D}{w}_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def rep(o, k, old, new):
    assert old in o[k], (k, old[:60], o[k][:160]); o[k] = o[k].replace(old, new)

# ───────── catch-up cards
C = json.load(open(D + 'catchup.json'))
for w, book in (('bristol', 'your book'), ('bailey', '<i>How to Train Your Dragon</i>')):
    ids = [c['id'] for c in C[w]]; assert ids[-3:] == ['c7', 'c8', 'c9'], ids
    c7, c8, c9 = C[w][-3:]
    assert 'not held' not in c8['ln'].lower(), 'run once'
    assert c7['tasks'][-1].startswith('Your next lesson is <b>Monday, Dec 21'), c7['tasks'][-1]
    c7['tasks'][-1] = 'Your next lesson is <b>Monday, Jan 4, on Zoom</b>.'
    c7['teacher']['decision'] = "Mon Dec 21 and Tue Dec 22 were not held. Lesson 10 is Mon, Jan 4, on Zoom."
    for c, day in ((c8, 'Mon, Dec 21'), (c9, 'Tue, Dec 22')):
        c['ln'] = 'No class'; c['title'] = 'No Class'
        c['goal'] = 'I can rest over the break and come back ready on Monday, Jan 4.'
        c['desc'] = f"<b>No lesson on {day}.</b> This catch-up lesson was not held. Classes start again with <b>Lesson 10 on Mon, Jan 4, on Zoom.</b>"
        c['tasks'] = [f'Read {book} for <b>10 minutes</b> on the days you can.', 'Your next lesson is <b>Monday, Jan 4, on Zoom</b>.']
        c['tasks_head'] = 'Until Monday, Jan 4:'
        c['buttons'] = []
        c['cancel_note'] = f"<b>No class {day}.</b> The catch-up lesson was not held (Jonathan, Dec 29). Lesson 10 is Mon, Jan 4, on Zoom."
        c['teacher']['status'] = f"NOT HELD ({day}). Jonathan, Dec 29: no Zoom lessons Dec 21 or 22; the girls are not expected to have done work over the break."
        c['teacher']['decision'] = "Monday, Jan 4: Lesson 10 on Zoom picks up from the last class (Dec 17)."
json.dump(C, open(D + 'catchup.json', 'w'), ensure_ascii=False, indent=1)

# ───────── Lesson 10, Bristol
w = 'bristol'; d = load(w, 10); t = d['teacher']; S = d['teach']['slides']
rep(d['card'], 'desc', "so it opens with her <b>Holiday Gazette</b> pages.", "so it opens with a short welcome back and a look at what she remembers from Lesson 9.")
t['materials'][3] = "Her Holiday Gazette pages, only if she made any (not required)"
P = t['plan']
rep(P[0], 'do', "book and Gazette pages.", "book (and Gazette pages if she made any).")
P[1]['block'] = 'Welcome back + look back'
P[1]['do'] = ("Class slide 2. She tells one thing about her break and shows a Gazette page only if she made one. Then she says the 3 detective "
              "questions from memory (Lesson 9, the last thing taught; last class was Thu Dec 17). Do not check break work: none was expected.")
rep(P[3], 'do', "Check her break work first. ", "No break work to check. ")
rep(t, 'notes', "so it opens with a short welcome back: her <b>Holiday Gazette</b> pages (River's Diary and her Tray Math), about 4 minutes, held up to the camera.",
    "so it opens with a short welcome back (about 4 minutes): one thing about her break, a Gazette page only if she made one, and the 3 detective questions from memory. "
    "<b>Where she left off:</b> the last class was Thu Dec 17 (Pathways Week 12 Reading together, 84; needs 85). Mon Dec 21 and Tue Dec 22 were not held, and Jonathan expects no break work. "
    "Still open from Dec 17: Week 12 Reading retake (best 84), Week 8 Reading (83), Reading Foundations Reading Star (no score), the Lesson 9 Packet. The Week 12 retake is on Wednesday's line of Lesson 11.")
S[0]['text'] = S[0]['text'].replace("First, show your <b>Holiday Gazette</b>.<br>", "First, tell Mr. Jonathan about your break.<br>"); assert 'tell Mr. Jonathan' in S[0]['text']
rep(S[0]['notes'], 'do', "her book and her Holiday Gazette pages.", "her book (and her Gazette pages if she made any).")
rep(S[0]['notes'], 'say', "First, your Holiday Gazette. ", "First, tell me about your break. ")
S[1] = {"type": "talk", "kick": "Welcome Back", "title": "Over the Break",
        "text": "Tell about your break. Did you make a Gazette page? Hold it up to the camera! 📰",
        "prompts": ["Tell <b>one thing</b> you did over the break.",
                    "Did you make a <b>Holiday Gazette</b> page? Show it to the camera.",
                    "Say the <b>3 detective questions</b> from our last lesson."],
        "starters": ["Over the break I …", "This page shows …", "1. What is happening? 2. …"],
        "notes": {"do": "About 4 minutes. There were no lessons from Dec 18 to Jan 3, and no break work is expected. If she made Gazette pages, she shows one; if not, she just tells about her break. Then she says the 3 detective questions from memory.",
                  "say": "\"Welcome back! I missed you. Tell me one thing you did over the break.\"",
                  "ask": "\"Did you make any Gazette pages? Show me one.\" \"What are the 3 detective questions?\"",
                  "listen": "The 3 detective questions: What is happening? Are there equal groups? Which operation? If she cannot name them, say them together once and move on; slide 4 checks them again."}}
rep(S[3]['notes'], 'do', "Check her break work first (the Dec 17 to Dec 22 lists on her course page). ", "No break work to check (the last class was Dec 17). ")
save(w, 10, d)

# ───────── Lesson 10, Bailey
w = 'bailey'; d = load(w, 10); t = d['teacher']; S = d['teach']['slides']
rep(d['card'], 'desc', "so it opens with her <b>Holiday Gazette</b>.", "so it opens with a short welcome back and a look at what she remembers from Lesson 9.")
t['materials'][5] = "Her Holiday Gazette, only if she made any pages (not required)"
P = t['plan']
rep(P[0], 'do', "and her Gazette are at her table.", "are at her table (and her Gazette if she made any).")
P[1]['block'] = 'Welcome back + look back'
P[1]['do'] = ("Class slide 2. She tells one thing about her break and shows a Gazette page only if she made one. Then she explains the Lesson 9 big idea "
              "from memory: division asks a multiplication question (56 ÷ 8 means 8 × ? = 56). Last class was Thu Dec 17. Do not check break work: none was expected.")
rep(t, 'notes', "so it opens with a short welcome back: her <b>Holiday Gazette</b> (the front-page story and the Kindness Report), about 4 minutes, held up to the camera.",
    "so it opens with a short welcome back (about 4 minutes): one thing about her break, a Gazette page only if she made one, and the Lesson 9 big idea from memory. "
    "<b>Where she left off:</b> the last class was Thu Dec 17 (Lesson 8 and Lesson 9 Show What You Know both passed with 90; Pathways Week 12 Reading 77, needs 85). "
    "Mon Dec 21 and Tue Dec 22 were not held, and Jonathan expects no break work. On Dec 18 she did Week 8 Reading (82, needs 85) and Fraction Falls Lesson 5 (75, now <b>locked</b>: type 1111 to unlock it for her). "
    "Still open from Dec 17: the handwritten Houston paragraph, the Week 12 Reading retake, Reading Power Fact vs. Opinion and Using Evidence, the Lesson 9 Packet. The paragraph and the Week 12 retake are on Wednesday's line of Lesson 11.")
S[0]['text'] = S[0]['text'].replace("First, present your <b>Holiday Gazette</b>. ", "First, tell Mr. Jonathan about your break. "); assert 'tell Mr. Jonathan' in S[0]['text']
rep(S[0]['notes'], 'do', "her book and her Holiday Gazette.", "her book (and her Gazette if she made any).")
rep(S[0]['notes'], 'say', "First, your Holiday Gazette. ", "First, tell me about your break. ")
rep(S[0]['notes'], 'ask', " (Check her break work on the course page before class.)", " (No break work is expected; the last class was Dec 17.)")
S[1] = {"type": "talk", "kick": "Welcome Back", "title": "Over the Break",
        "text": "Tell about your break. If you made Gazette pages, present one to the camera! 📰",
        "prompts": ["Tell <b>one thing</b> you did over the break.",
                    "Did you make any <b>Holiday Gazette</b> pages? Present one.",
                    "Explain our last big idea: how does <b>multiplication</b> help you <b>divide</b>?"],
        "starters": ["Over the break I …", "As the Editor, I …", "56 ÷ 8 means 8 × ? = 56, so …"],
        "notes": {"do": "About 4 minutes. There were no lessons from Dec 18 to Jan 3, and no break work is expected. If she made Gazette pages, she presents one; if not, she just tells about her break. Then she explains the Lesson 9 big idea from memory.",
                  "say": "\"Welcome back! I missed you. Tell me one thing you did over the break.\"",
                  "ask": "\"Did you make any Gazette pages? Present one.\" \"How does multiplication help you divide 56 by 8?\"",
                  "listen": "The big idea: division asks a multiplication question (56 ÷ 8 means 8 × ? = 56, so 7). If she is unsure, do one together on the whiteboard; slide 4 reviews it."}}
save(w, 10, d)

# ───────── Lesson 11 task lists: the open Dec 17 reading goes on Wednesday's line
w = 'bristol'; d = load(w, 11); T = d['tasks']
i = next(i for i, x in enumerate(T) if x.startswith('Wednesday: do the <a href="packet-10.html">'))
T.insert(i + 1, 'Wednesday or Thursday: do <a href="https://kingcretot.github.io/KCE_Pathways_Curriculum/grade3/week12/reading.html" target="_blank"><b>Pathways Week 12 Reading: A Night at the Bakery</b></a> again. You need <b>85</b> (your best is 84). If it is locked, type 1111.')
save(w, 11, d)
w = 'bailey'; d = load(w, 11); T = d['tasks']
i = next(i for i, x in enumerate(T) if x.startswith('Wednesday: do the <a href="practice-10.html">'))
T.insert(i + 1, 'Wednesday: write your <b>Houston paragraph by hand</b> (the writing page from Week 12). Then do <a href="https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/week12/reading.html" target="_blank"><b>Pathways Week 12 Reading: Building Up Houston</b></a> again. You need <b>85</b> (your best is 77). If it is locked, type 1111.')
save(w, 11, d)
print('done')
