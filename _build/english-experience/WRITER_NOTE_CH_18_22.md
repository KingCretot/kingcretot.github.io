# Camille and Hugo, Lessons 18-22 (Fridays Feb 26, Mar 5, Mar 12, Mar 19, Mar 26, 2027): writer note

Read, in full, before writing: /home/claude/work/ee/PLAN_v2_dec8.md (the approved plan; it REPLACES the lesson list in PLAN.md and in the spec's title line: the course now runs to Lesson 30) and your student's spec (/home/claude/work/ee/SPEC_CAMILLE.md or SPEC_HUGO.md): every section, including the "already used" lists. Then read your student's three newest lessons in /home/claude/kingcretot.github.io/<student>/ (Lessons 15, 16, 17) as exemplars.

Decisions made since the spec was written (they override the spec where they differ):
1. Lesson length: Jonathan decided Dec 8 to keep the lessons exactly the way they are (all slides, the existing minutes). He skips forward when he needs to. Do not shorten.
2. The completion certificate belongs only to Lesson 30. Lessons 18-22 have none.
3. The goodbye line of each lesson announces the NEXT lesson's real topic from PLAN_v2 (no holiday wording, no dates). Lesson 17's goodbye promised "a big review game with your favorite words" next time: the Lesson 18 writer opens the Lesson 18 warm-up with a short review moment that keeps that promise (inside the fixed slide types), and says so in the tutor note.
4. Never name another student (no "Hugo" in Camille's lessons, no "Camille" in Hugo's); use "your brother" / "your sister" or the course's running characters. No medical or learning history.
5. The spring break week lesson (Mar 19) is taught like any other; no break wording.
6. Each lesson states its stage's sentence target and has a "stretch sentence" moment on the talk slide; each lesson recycles language from the two lessons before it (for Lesson 18: from Lessons 16 and 17).
7. Facts must be true and checkable (True or Silly, animal records, sports records, inventions). Prefer long-standing, uncontested records; never the result of a recent sports event; no invented statistics. List every factual claim you used in your report, so it can be checked.
8. American English; "lesson", never "session"; correct French typed the way the existing lessons type it.

Your files: ONLY the new lesson files named in your task, written into /home/claude/kingcretot.github.io/<student>/ . Do NOT edit index.html (the coordinator adds the cards), any existing lesson, the specs, or the tools; no git. Build each lesson's `L` object in a generator script kept in /home/claude/work/ee/gen_<student>/ and write the file from the Lesson 17 template exactly as the spec says.

Before you report, both tools must print OK for every file, run from /home/claude/kingcretot.github.io :
  python3 /home/claude/work/ee/ee_validate.py <student>/<file>.html
  NODE_PATH=$(npm root -g) node /home/claude/work/ee/ee_test.js <student>/<file>.html
Read every validator warning and either fix it or explain it.

Report: files and tool results; for each lesson the goal ("I can ..."), goalFr, the grammar target, the stretch sentence, the 12 vocabulary words, the goodbye line; every factual claim; every character name used; anything you were unsure about or did not verify.
