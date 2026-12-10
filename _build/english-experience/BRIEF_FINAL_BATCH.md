# Brief: the last 20 English Experience lessons (Bérénice 31-34, Camille 23-30, Hugo 23-30), Dec 10, 2026

Students of Jonathan King-Cretot (KingCretot Experience), all French, all on Zoom: Jonathan shares his screen and
clicks everything; the student only talks and NEVER types.
- Bérénice: teenager, competitive swimmer; talk-show format with an invented teen guest each episode; 45 minutes.
  Doing very well; Jonathan wants LONGER conversations and topics BEYOND swimming and school.
- Camille: 10-year-old girl; 30 minutes; the conversation wheel is kept; questions right for a 10-year-old girl.
- Hugo: 12-year-old boy, soccer ("football") fan; 30 minutes; a level above Camille; conversation wheel kept.

## Read first (all under /home/claude/ee-src/_build/english-experience/)
1. `PLAN_v2_dec8.md` — the approved plan: your student's section, stages, titles and grammar targets.
2. Your student's spec: `SPEC_BERENICE.md`, `SPEC_CAMILLE.md` or `SPEC_HUGO.md` — every section, including the
   "already used" lists. Follow it exactly. Where a spec or note gives paths under /home/claude/work/ee/, use
   /home/claude/ee-src/_build/english-experience/ instead. The plan replaces any older lesson list in a spec.
3. For Camille and Hugo also `WRITER_NOTE_CH_18_22.md`: its numbered decisions still apply (keep the lessons the
   length and shape they are; never name the sibling; goodbye announces the next lesson's real topic).
4. The newest LIVE lessons of your student in `/home/claude/kingcretot.github.io/<student>/` as your model for
   content, tone, length and French: Bérénice Episodes 28-30 (and skim 24-27); Camille Lessons 20-22; Hugo
   Lessons 20-22. They were independently reviewed. Skim the earlier ones so you do not reuse a topic example,
   guest, character, wheel question or True-or-Silly fact.
5. Generators used before: `gen_berenice/ee_e28_30/`, `gen_camille/`, `gen_hugo/`. Reuse that approach.

## Dates
Bérénice (Wednesdays): 31 Apr 28, 32 May 5, 33 May 12, 34 May 19, 2027.
Camille and Hugo (Fridays): 23 Apr 2, 24 Apr 9, 25 Apr 16, 26 Apr 23, 27 Apr 30, 28 May 7, 29 May 14, 30 May 21, 2027.

## Jonathan's rules (all binding)
- Topics scaffold and grow; the student must learn. Sentences get longer and stronger from lesson to lesson. Each
  lesson states its target, recycles language from the two lessons before it, and has a stretch moment on the talk
  slide that is longer than the stage before.
- Fun and right for the student's age and interests; real thinking, not follow-along.
- American English. "lesson" or "episode", never "session". Correct French, typed the way the live lessons type it.
- Never name another student or a real child (the validator flags Elina, Bérénice, Camille, Hugo in the wrong
  course; also never Bristol, Bailey, Ethan, Breiden, Joshua, Karson, Aubrey, Nevaeh, Adrianna, Payton, Justine,
  Mariah, Ce'Line). Invented characters must be clearly fictional. No medical or learning history.
- Do not assume who is in the student's family: prefer "someone in your family", "at home", choices to tap, or
  starters they finish. Never invent facts about the student.
- Facts must be true and checkable; prefer long-standing, uncontested facts; no results of recent sports events;
  no invented statistics; estimates are labeled as estimates. Hugo 22 was an invented match: keep matches invented.
- Lessons learned from the last reviews, avoid these: (a) sentence-builder items where a second tile order is also
  correct English (time and place phrases, adverbs, swappable names); (b) sort games that can be solved by a
  mechanical clue instead of meaning, and sort cards that fairly fit two buckets; (c) order games with two sensible
  orders; (d) French that calques English, and English that calques French; (e) "savory" not "salty" for salé food;
  (f) the same True-or-Silly fact or intruder used in an earlier lesson; (g) a wheel that asks for fewer sentences
  than the lesson before it.
- No holiday greetings or dates in hello/goodbye. No new audio files, no paid services; exactly the audio approach
  of the live lessons.
- FINAL LESSONS (Bérénice 34, Camille 30, Hugo 30): write them as the true end of the course (the plan describes
  each). The goodbye must not announce a next lesson. Do NOT build a completion certificate and do not add print
  styles: one certificate design is being added afterward to all final lessons. Validate these WITHOUT --final and
  leave the last slide ready for a certificate block to be inserted above the goodbye. Say in your report exactly
  where it should go.

## Where to write
- Lessons: `/home/claude/kingcretot.github.io/<student>/<Student>_Lesson<N>_<Name>.html` (naming as the live ones).
- Generator scripts: a NEW subfolder `gen_<student>/ee_<first>_<last>/` under the folder above.
- Touch NO other file. Do not edit any index.html. No git add, commit or push. No network commands.

## Checks (both must print OK for every lesson before you report)
```
cd /home/claude/kingcretot.github.io
python3 /home/claude/ee-src/_build/english-experience/ee_validate.py <student>/<file>.html
NODE_PATH=$(npm root -g) node /home/claude/ee-src/_build/english-experience/ee_test.js <student>/<file>.html
```
Read every validator warning and either fix it or explain it.

## Report back (short)
For each lesson: file name, title, the goal line ("I can ..."), grammar target, stretch task, both check results,
every factual claim you used (so it can be checked), every character name, and anything you are unsure of.
Nothing is live.
