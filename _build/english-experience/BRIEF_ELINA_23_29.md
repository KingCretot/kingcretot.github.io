# Brief: write Elina's Stage 2 lessons (Lessons 23-29), Dec 9, 2026

You are writing new English lessons for Elina, a young French child who learns English on Zoom with her tutor,
Jonathan King-Cretot (KingCretot Experience). Jonathan shares his screen and clicks everything. Elina only talks.
She NEVER types. Lessons are 45 minutes and fully bilingual (French under every English line).

## Read these first, in this order (all under /home/claude/ee-src/_build/english-experience/)
1. `PLAN_v2_dec8.md` — the approved plan. Your lessons are in "ELINA", Stage 2, "I can ask and answer"
   (target: a question and a full-sentence answer).
2. `SPEC_ELINA.md` — how a lesson is built, slide by slide, and what is fixed. Follow it exactly.
   NOTE the change box at the top: the guide is now MIMI, a girl cat. Wherever the spec says Bibi, write Mimi.
3. `mimi/BRIEF_MIMI.md` — the section "Who Mimi is" (cat rules, French rules: never "chatte").
4. The newest live lessons, as your model for content, tone and length:
   `/home/claude/kingcretot.github.io/elina/Elina_Lesson21_MyRoom.html` and `Elina_Lesson22_MyFriends.html`
   (already Mimi). Template for the fixed parts is still Lesson 14, as the spec says; take the Mimi top bar and
   mascot emoji the way Lessons 21-22 have them, as long as `ee_validate.py` passes.
5. Generators used before: `gen_elina/eebuild/` (build.py, l17.py ...) and `gen_elina/ee_l20_22/`. Reuse that approach.

## The seven lessons and their dates (Tuesdays, no skips)
23 At the Park — What are you doing? I am ...ing. (Mar 2, 2027)
24 Spring Garden — Where is the...? It is in / behind... (Mar 9)
25 The Birthday Party — How old are you? I am... / What is it? It is a... (Mar 16)
26 The Egg Hunt — How many...? I found... (Mar 23)
27 At the Zoo — Can it...? Yes, it can. / No, it can't. (Mar 30)
28 My School Day — When do you...? At eight o'clock, I... (Apr 6)
29 At the Shop — How much is...? I would like... (Apr 13)

Lesson 22 (My Friends) is the last lesson before yours; Lesson 23 should open by recycling Lessons 21-22.
Lesson 29 is the last of Stage 2: its closing "stretch" moment is a question AND a full-sentence answer.
Lesson 30 (Yesterday, past tense) follows; Lesson 29 may tease "next time" only in general words.

## Jonathan's rules (all binding)
- Topics scaffold and grow; she must learn. Each lesson recycles language from the two lessons before it.
- Every lesson has a stated sentence target and a final stretch sentence one step longer than Stage 1's.
- Her goal is building sentences and speaking with confidence, not random vocabulary. She loves matching games.
  Lessons must be challenging, engaging, interactive, gamified and fun, with small thinking moments
  (not only follow-along).
- American English. The word "lesson", never "session". Correct, natural, child-level French with accents,
  typographic spacing as the existing lessons do it. Mimi is feminine in French.
- Never name another student or any real child. No medical or learning history. Nothing she must type.
- No holiday greetings or dates in hello/goodbye text ("See you next week!" is fine). Lesson 26 is an egg hunt in a
  garden; do not write "Happy Easter" or name a holiday.
- Facts must be true (zoo animals in Lesson 27 especially: every Can it...? answer must be really true).
- Prices in Lesson 29: small whole numbers; keep it simple for a young child (pick one currency sign and use it
  the same way everywhere; check how earlier lessons show numbers).
- No new audio files; browser voice only, exactly as Lessons 21-22. No paid services.
- The completion certificate does NOT appear in these lessons.
- Every activity has exactly one correct answer and the key is true. On sentence-building slides, avoid items
  where a second word order would also be correct English.

## Where to write
- Lessons: `/home/claude/kingcretot.github.io/elina/Elina_Lesson<N>_<Name>.html` (same naming style as Lessons 17-22).
- Your generator scripts and notes: `/home/claude/ee-src/_build/english-experience/gen_elina/ee_l<first>_<last>/`.
- Touch NO other file. Do not edit `elina/index.html`. Do not run git add, commit or push. No network commands.

## Checks (all must print OK for every lesson before you report)
```
cd /home/claude/kingcretot.github.io
python3 /home/claude/ee-src/_build/english-experience/ee_validate.py elina/Elina_Lesson<N>_<Name>.html
NODE_PATH=$(npm root -g) node /home/claude/ee-src/_build/english-experience/ee_test.js elina/Elina_Lesson<N>_<Name>.html
```
If a script path inside the spec points to /home/claude/work/ee/, use the path above instead.

## Report back (short)
For each lesson: file name, title, sentence target, stretch sentence, the two checks' results, and anything you
are unsure of (a fact, a French phrase, an item with two possible right answers). Do not claim anything is live.
