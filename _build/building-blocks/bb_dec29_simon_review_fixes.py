"""Dec 29, 2026: fixes from the independent review of bb_dec29_simon_restart.py and bb_dec29_simon_jan11.py.
Lesson 13 Packet assigned whole (no page 1 'break work'); Lesson 10 wording no longer assumes break reading or a Gazette;
catch-up card headings and objectives; Lesson 14 openers; Form B slides carry no hints and no scores; reteach timing
named against the new openers. Run once."""
import json
D = 'data/'
def load(w, n): return json.load(open(f'{D}{w}_L{n:02d}.json', encoding='utf-8'))
def save(w, n, d): json.dump(d, open(f'{D}{w}_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def rep(o, k, old, new):
    assert old in o[k], (k, old[:70], str(o[k])[:220]); o[k] = o[k].replace(old, new)

# ── catch-up cards
C = json.load(open(D + 'catchup.json'))
for w in ('bristol', 'bailey'):
    c7, c8, c9 = C[w][-3:]
    assert c8['decday'] == 'Tuesday, Dec 22', 'run once'
    c7['decday'] = c8['decday'] = 'Monday, Jan 4'
    for c in (c8, c9): c['teacher']['objective'] = 'Not held. No class.'
json.dump(C, open(D + 'catchup.json', 'w'), ensure_ascii=False, indent=1)

# ── Lesson 10
w = 'bristol'; d = load(w, 10); t = d['teacher']; S = d['teach']['slides']
rep(t, 'objective', "it opens with a short welcome back (her Holiday Gazette pages).",
    "it opens with a short welcome back (one thing about her break, a Gazette page only if she made one) and what she remembers from Lesson 9.")
S[1]['starters'][1] = "My favorite day was …"
S[2]['prompts'][0] = "What do you remember about your book? What happened last?"
rep(t['plan'][2], 'do', "What she read over the break and a clue she found.", "What she remembers from her book and a clue she found.")
save(w, 10, d)
w = 'bailey'; d = load(w, 10); t = d['teacher']; S = d['teach']['slides']
rep(t, 'objective', "it opens with a short welcome back (her Holiday Gazette).",
    "it opens with a short welcome back (one thing about her break, a Gazette page only if she made one) and what she remembers from Lesson 9.")
S[1]['starters'][1] = "My favorite day was …"
rep(S[2]['notes'], 'ask', "\"What new word did you find over the break? What does it mean?\"", "\"What is one new word from your book? What does it mean?\"")
save(w, 10, d)

# ── Lesson 11 (Bailey note) and Lesson 13 notes
w = 'bailey'; d = load(w, 11)
rep(d['teacher'], 'notes', "Pathways Week 13 Reading is not on a list yet; it goes on the Lesson 14 list when that lesson is rewritten.",
    "Pathways Week 13 Reading is not assigned yet.")
save(w, 11, d)
w = 'bristol'; d = load(w, 13)
rep(d['teacher'], 'notes', "The Lesson 13 Packet and Reading Foundations: Syllables stay on the Lesson 14 task list.",
    "The Lesson 13 Packet (both pages) is on the Lesson 14 task list, Tuesday night.")
rep(d['teacher'], 'notes', "start Lesson 14 with 10 minutes of paper strips (do not, is not, did not, can not), then",
    "fold 10 minutes of paper strips (do not, is not, did not, can not) into Lesson 14's spelling check, taking the time from the Book Talk and Recall, then")
save(w, 13, d)
w = 'bailey'; d = load(w, 13)
rep(d['teacher'], 'notes', "The Lesson 13 Practice and Packet and Pathways Week 1 Reading are on the Lesson 14 task list.",
    "The Lesson 13 Packet (both pages) is on the Lesson 14 task list, Tuesday night.")
rep(d['teacher'], 'notes', "open Lesson 14 (Monday, Jan 11, on Zoom) with 10 minutes of 2-digit long division",
    "in Lesson 14 (Monday, Jan 11, on Zoom), right after the sentence builder, give 10 minutes to 2-digit long division in place of the Book Talk and warm-up")
save(w, 13, d)

# ── Lesson 14
w = 'bristol'; d = load(w, 14); t = d['teacher']; S = d['teach']['slides']
d['tasks'][3] = 'Tuesday night: do the <a href="packet-13.html">Lesson 13 Packet</a>, pages 1 and 2.'
t['plan'][0]['block'] = 'Hello'
S[1]['notes']['ask'] = "\"Which letters does the apostrophe take the place of?\" \"Read me a sentence with one of your words.\""
S[1]['notes']['listen'] = ("All 4 spelled right with the apostrophe where the o was (in can't, where the n and o were). "
                           "Note any word she misses and check it again on her Lesson 13 and 14 Packets. A capital letter and a period on her sentence.")
save(w, 14, d)
w = 'bailey'; d = load(w, 14); t = d['teacher']; S = d['teach']['slides']
d['tasks'][2] = ('Tuesday night: do the <a href="practice-14.html">Lesson 14 Practice</a>. '
                 'Then do the <a href="packet-13.html">Lesson 13 Packet</a>, both pages.')
t['plan'][0]['block'] = 'Hello'
rep(t, 'objective', "(joining two short sentences with and, but, because or so)", "(joining two short sentences with but, so or because)")
S[1]['text'] = "Join each pair with <b>but</b>, <b>so</b> or <b>because</b>. Write it on paper. Hold it up to the camera! ✍️"
S[1]['notes']['listen'] = ("A comma before <i>but</i> or <i>so</i>, and no comma before <i>because</i>. The second sentence's first word loses its capital "
                           "(He → he), but names like Hiccup keep theirs. One period at the end. Her own sentence has a real reason after because.")
dup = '"I can\'t do it" when the numbers get bigger. Ask only for the first step, praise it out loud, then the next.'
assert dup in t['watch']; t['watch'].remove(dup)
rep(t, 'notes', "open Tuesday (Lesson 15, in person) with 618 ÷ 6 and 824 ÷ 8",
    "on Tuesday (Lesson 15, in person), right after the reading reteach, use the warm-up and Word Power time for 618 ÷ 6 and 824 ÷ 8")
save(w, 14, d)

# ── Lesson 15
w = 'bristol'; d = load(w, 15); t = d['teacher']; S = d['teach']['slides']
rep(S[2]['notes'], 'listen', "Look at page 2 of her Lesson 13 Packet (Monday night's work, if she brought it) for apostrophes in the wrong spot.",
    "On Thursday, look at her Lesson 13 Packet (Tuesday night's work) for apostrophes in the wrong spot.")
rep(t, 'notes', "right after Thursday's Form B skill check,", "right after Thursday's Form B skill check, in place of Recall and the first minutes of the vowel team intro,")
save(w, 15, d)
w = 'bailey'; d = load(w, 15); t = d['teacher']; S = d['teach']['slides']
rep(t['plan'][0], 'do', "Ask about Monday's check and page 1 of the Lesson 13 Packet.", "Ask about Monday's check.")
S[0]['notes']['ask'] = "\"How did Monday's Show What You Know go?\" (Check her score before class.)"
rep(S[1]['notes'], 'do', "This reteaches the two questions she missed on the Form A skill check (#6, what a character's actions show; #9, resolution). ",
    "This reteaches two skills for Thursday's skill check (see the teacher plan). ")
rep(t, 'notes', "give that one part 5 minutes right after Form B,", "give that one part 5 minutes right after Form B, in place of the warm-up and 2 minutes of Word Power,")
rep(d['card'], 'desc', "Prove-it day for long division, in person.",
    "Prove-it day for long division, in person. It opens with reading detective work in her book: what a character's actions show, and how a problem is solved (the resolution).")
save(w, 15, d)

# ── Lesson 16
w = 'bristol'; d = load(w, 16); t = d['teacher']; S = d['teach']['slides']
S[1]['notes']['do'] = ("About 8 minutes, untimed. Form B (30 facts, pass 26), on her own; do not help or hint. Write the minutes she took at the top. "
                       "Grade it after class and log it in her Weekly Score Log. See the teacher plan for what to watch.")
S[1]['notes']['listen'] = "Whether she checks the sign (× or ÷) before she answers. Note the facts she pauses on."
rep(t, 'notes', "Grade it after class, log it in her Weekly Score Log,",
    "Form A (Dec 10) was 28 of 30, passed; she missed 8 × 8 (wrote 63) and 30 ÷ 10 (wrote 40), so watch the 8s and the ÷ 10 facts. Form A and Form B both passed = Secure; her 11s and 12s are not taught yet. "
    "If Tuesday's Show What You Know was under 85, give 5 minutes of contraction cards right after Form B, in place of Recall and part of the vowel team intro. Grade it after class, log it in her Weekly Score Log,")
save(w, 16, d)
w = 'bailey'; d = load(w, 16); t = d['teacher']; S = d['teach']['slides']
rep(t['plan'][0], 'do', "Quick fact: 50 ÷ 8.", "Quick fact after Form B: 50 ÷ 8.")
S[1]['prompts'] = ["Read the whole story first.", "Then read it again as you answer.", "For each question, find the proof in the story."]
S[1]['starters'] = ["The story says …", "I found the proof on …", "I checked every answer."]
S[1]['notes']['do'] = ("About 12 minutes, untimed. Form B (10 questions, pass 9), on her own; do not help or hint. Write the minutes she took at the top. "
                       "Grade it after class and log it in her Weekly Score Log. See the teacher plan for her Form A result.")
S[1]['notes']['say'] = "\"This is just like the skill check in December. On your own, no timer. Show me what you know.\""
S[1]['notes']['listen'] = "Whether she goes back to the story for proof before she answers."
rep(t, 'notes', "Grade it after class, log it in her Weekly Score Log,",
    "Form A (Dec 10) was 8 of 10, not yet (pass 9): she missed #6 (what a character's actions show) and #9 (resolution), retaught Tuesday. "
    "Under the two-pass rule, a Form B pass is her first pass, so 'Stories: plot, conflict and characters' is not Secure yet; you decide whether a third check is needed. "
    "Grade it after class, log it in her Weekly Score Log,")
rep(t, 'notes', "If Tuesday's Show What You Know was under 90, give that one part 5 minutes right after Form B.",
    "If Tuesday's Show What You Know was under 90, give that one part 5 minutes right after Form B, in place of the warm-up and 2 minutes of Word Power.")
save(w, 16, d)
print('done')
