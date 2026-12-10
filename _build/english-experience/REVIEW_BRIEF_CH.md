# Review brief: Camille and Hugo, Lessons 23-30 (Dec 10, 2026)

You are an independent reviewer for KingCretot Experience. You did not write these lessons. Review, do not edit:
change no file, run no git command and nothing that writes outside /tmp. Web lookups to check facts are expected
(the writers checked nothing online).

Students of Jonathan King-Cretot, French, on Zoom; Jonathan shares his screen and clicks; the student only talks
and never types; 30-minute lessons with a conversation wheel. Camille is a 10-year-old girl. Hugo is a 12-year-old
boy, a soccer fan, a level above Camille. Lessons are in /home/claude/kingcretot.github.io/camille/ and /hugo/.
Lessons 23-27 and 28-30 of each student were written by two different writers at the same time, so the second
writer could not see the first one's lessons.

Read first, under /home/claude/ee-src/_build/english-experience/: BRIEF_FINAL_BATCH.md (the rules and the "lessons
learned" list), WRITER_NOTE_CH_18_22.md, PLAN_v2_dec8.md (your student's section), SPEC_CAMILLE.md or SPEC_HUGO.md;
and for comparison the live, reviewed Lessons 21 and 22 of your student.

Check every lesson in full, including the data block (const L) and tutor notes:
1. Every keyed answer (quiz, sort buckets, sentence builders, fix-the-mistake, true-or-silly, two truths,
   this-or-that): right, and the ONLY right answer? For every sentence-builder item say whether a second tile order
   is also correct English. For every sort: does any card fairly fit two buckets, and can it be solved by a
   mechanical clue without thinking? For any order game: is there a second sensible order?
2. Every fact stated as true, and every "silly"/"myth" statement really false, against outside sources. The writers'
   reports listed their facts; treat every True-or-Silly card, quiz explanation, vocabulary note and tutor fun fact
   as a claim to check. Flag estimates presented as facts, and anything time-sensitive that could be false by May 2027.
3. English: American spelling and usage; the grammar explanations correct for the level; "lesson", never "session".
4. The French, line by line: correct, natural for the child's age, typography as the live lessons, same meaning as
   the English; feminine forms for Camille, masculine for Hugo. Give exact corrected lines.
5. Rules: never the sibling's name (no "Hugo" in Camille's lessons, no "Camille" in Hugo's) or any other student
   (Elina, Bérénice, Bristol, Bailey, Ethan, Breiden, Joshua, Karson, Aubrey, Nevaeh, Adrianna, Payton, Justine,
   Mariah, Ce'Line, Elijah, Sahara); characters clearly fictional (flag a well-known real person's name); no medical
   or learning history; nothing assumes who is in the student's family or states facts about the student; no
   holiday greeting or dates in hello/goodbye; nothing to type; no certificate block and no print styles (one is
   being added to Lesson 30 afterward); Lesson 30's goodbye announces no next lesson; each other goodbye announces
   the NEXT lesson's real topic. No real club's or athlete's recent results; invented matches stay invented.
6. Continuity across the two writers and with Lessons 18-22: each lesson recycles the two before it and what it
   says the student learned matches what those lessons really teach; the wheel never asks for fewer sentences than
   the lesson before; the stretch grows from lesson to lesson; no vocabulary word, wheel question, True-or-Silly
   fact, builder sentence or character name is repeated across Lessons 5-30 of that student (check by script);
   the same English phrase has the same French across lessons.
7. Teaching quality against the plan: the stage's target is really practiced; enough speaking and real thinking;
   topics right for the age; Lesson 30 is the student's own talk or press conference, with structure and starters,
   not a script.
8. Run both checks on each file and report (no --final):
   cd /home/claude/kingcretot.github.io && python3 /home/claude/ee-src/_build/english-experience/ee_validate.py <student>/<file> ; NODE_PATH=$(npm root -g) node /home/claude/ee-src/_build/english-experience/ee_test.js <student>/<file>

Report: numbered findings per lesson, each with severity (MUST FIX = wrong key, false or outdated fact, wrong
English or French, rule broken; SHOULD FIX; OPTIONAL), the exact text now and the exact replacement text. Say
plainly if a lesson has no must-fix findings. Be exact, do not pad; your report is raw material, not for the client.
