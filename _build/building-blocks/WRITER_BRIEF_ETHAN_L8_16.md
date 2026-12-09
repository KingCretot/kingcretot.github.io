# Writer brief: Building Blocks for Ethan, Lessons 8–16 (Jan 27 – Mar 31, 2027)

You are writing lesson files for ONE student of KingCretot Experience (KCE), a tutoring company. The teacher is Jonathan.
The student is Ethan, Grade 5, homeschooled; he has ONE 60-minute lesson a week, Wednesdays 9:30–10:30 AM, in person. His mastery mark is 85.
Each lesson follows one week of KCE Pathways Grades 4–5 and covers BOTH math (about 35 minutes) and reading / language arts (about 25 minutes).

## Where things are
- Engine folder: `/home/claude/bb-src/_build/building-blocks/`
- Read first, in full: `SPEC.md` and `BUILD_NEW_STUDENT.md`. They define the JSON schema, slide types and item types. Use ONLY slide and item types that exist there and in the exemplars. Do not invent fields.
- Exemplars (read in full; they are the model for structure, length, tone and depth):
  - `data/ethan_L06.json` and `data/ethan_L07.json` = regular lessons (one Pathways week each)
  - `data/ethan_L05.json` = a review lesson for a Pathways Checkpoint week
- The Pathways source for your weeks is in `/home/claude/kingcretot/kce_pathways_curriculum/grade4-5/weekNN/` (`math.html`, `reading.html`, or `checkpoint.html`). READ these pages for each of your weeks. Your lesson must teach the SAME skills, vocabulary and method the Pathways week uses (so the Pathways lesson he does on his own afterward feels familiar), but with DIFFERENT problems, numbers, passages and examples. Never copy a Pathways question or passage. Keep the Pathways week's setting and characters as the theme, as the exemplars do.
- `plan.py` has the calendar, the topic map (`TOPICS["ethan"]`) and link constants.
- You write exactly the files named in your task: `data/ethan_L<NN>.json`. Touch nothing else. Do not run build.py, do not use git, do not push, do not edit plan.py or any other file.
- Validate each file: `cd /home/claude/bb-src/_build/building-blocks && python3 validate.py data/<file>` until it prints OK. Fix every error and warning.

## Calendar and mapping
| Lesson | Date (Wed) | Pathways week | Math | Reading / language |
|---|---|---|---|---|
| 8 | Jan 27, 2027 | 13 | Multiplying fractions | Figurative language and poetry |
| 9 | Feb 3 | 14 | Measurement conversions and multi-step problems | Research basics: quoting vs. paraphrasing |
| 10 | Feb 10 | 15 (Checkpoint 3) | Review of Weeks 11–14 | Review of Weeks 11–14 |
| 11 | Feb 17 | 16 | Dividing with unit fractions | Greek and Latin roots, affixes, context clues |
| 12 | Feb 24 | 17 | Dividing decimals | Reading drama: scenes, stage directions, dialogue |
| 13 | Mar 3 | 18 | Lines, rays and angles | Opinion and argument: claim, reasons, evidence, counterclaim |
| 14 | Mar 10 | 19 | Volume of rectangular prisms | Theme across genres and summarizing |
| (none) | Mar 17 | no lesson: spring break Mar 13–21 | | |
| 15 | Mar 24 | 20 (Checkpoint 4) | Review of Weeks 16–19 | Review of Weeks 16–19 |
| 16 | Mar 31 | 21 | The coordinate plane and number patterns | Text structures in informational text |
| 17 | Apr 7 | 22 (not built yet) | | |

Lesson 7 (Jan 20, Pathways Week 12: equivalent fractions, simplifying, mixed numbers; informative paragraphs and transitions) comes before Lesson 8.

## Each lesson has the same parts as the exemplars
`student`, `n`, `title`, `goal`, `card`, `win`, `teach` (the class lesson Jonathan leads), `slides` (the after-class lesson Ethan does alone, ending with Show What You Know: 3 question sets that rotate on retakes), `practice` sets, `packet` (prints on EXACTLY 2 pages; match the exemplar's amount of content so it does not overflow), `teacher` (objective, materials, plan, watch, packet_key, notes), `tasks`, `also`.
- The class lesson is 60 minutes: the teacher plan times run 9:30 to 10:30 with no gaps or overlaps, and each "Class slide N" reference matches the 1-based position in `teach.slides`. Math first, then reading, then a wrap-up that reads the task list with him.
- OPEN every class lesson with a short "his misses first" warm-up that reviews the previous lesson's skill (3 to 4 quick items), as Jonathan does in practice.
- In person: Ethan taps and types on Jonathan's laptop himself. Use hands-on materials Jonathan can carry (paper, index cards, grid paper, a ruler, a whiteboard, things that can be printed and cut). List every material exactly in `teacher.materials`.
- Typed answers over multiple choice wherever the exemplars do it; every multi-step problem uses the same named steps each time; every part ends with vocabulary typed from memory.
- Checkpoint lessons (10 and 15): model on `ethan_L05.json`. They are review lessons: no new skill; mixed practice across the four weeks, find-the-mistake items, and a short reading review; the linked Pathways page is the week's `checkpoint.html`.

## Task list (`tasks`, 2 to 7 lines; copy the exemplars' wording style and link format)
Follow the Lesson 7 pattern: Wednesday (after class) the after-class lesson; Thursday Pathways Week N Reading; Friday the Practice set, print the Packet and do page 1, and the index cards for the week's words; Saturday Pathways Week N Math; Sunday Packet page 2; Monday retake day; Tuesday the Practice set again.
- For checkpoint lessons, the Pathways link is the Checkpoint page; follow the Lesson 5 pattern.
- Lesson 14 (Mar 10): spring break follows. Give the normal list for the week, then one last line: "Spring break is March 13–21. No lesson on March 17. Read 15 minutes a day. Lesson 15 is Wednesday, March 24."
- Lesson 15 (Mar 24): open the class lesson with a welcome back.
- The packet is printed by the family at home (the task list tells Ethan to print it). In `teacher.materials` do NOT tell Jonathan to print the packet or the Pathways sheets.

## Linked lessons (`also`)
- Pathways Week N Math and Reading: `https://kingcretot.github.io/KCE_Pathways_Curriculum/grade4-5/weekN/math.html` and `/reading.html` (checkpoint weeks: `/checkpoint.html`). Confirm the file exists in the clone before linking.
- One OPTIONAL Math Foundations lesson that supports the week's math, ONLY if a URL for it already appears in `plan.py` or in other files in `data/`. Never invent a URL. If none fits, leave it out.
- One OPTIONAL, self-paced Social Studies page, continuing the sequence (Lesson 7 used Week 6): L8 week7, L9 week8, L10 week9, L11 week10 checkpoint, L12 week11, L13 week12, L14 week13, L15 week14, L16 week15 checkpoint. Regular weeks are `weekN/socialstudies.html`; checkpoint weeks are `weekN/socialstudies-checkpoint.html`. Confirm each file exists in the clone and take its title from the page. Use the same OPTIONAL wording as the exemplars.

## Standards for all content
- American English only. Say "lesson", never "session". Kid-language in everything the student reads: short sentences, plain words.
- Every answer key must be correct. Check every computation (run the numbers), every spelling, every "which sentence" answer. Wrong-answer feedback explains the fix in one or two short sentences.
- Three Show What You Know sets must be parallel in difficulty and must not repeat questions from the lesson or from each other. About 6 math and 4 reading questions per set, as in the exemplars.
- Honest, age-appropriate content. Say "Indigenous Peoples", never "Native Americans". Do not invent quotations from real people.
- No medical or learning-history language about the student anywhere. Do not mention any other student. Invented story characters are fine (the Pathways week's characters).
- No audio or read-aloud clip references.
- Each lesson must build on the one before it and must not re-teach a skill as if it were new when an earlier lesson taught it.
- The teacher notes of each regular lesson END with one sentence naming the Florida B.E.S.T. promotion skill the lesson moves, chosen from: multiply and divide fractions (MA.5.FR.2.2, 2.3, 2.4); convert measurement units (MA.5.M.1.1); divide decimals (MA.5.NSO.2.3, 2.4, 2.5); lines and angles (MA.5.GR.1.1); volume (MA.5.GR.3.1, 3.2, 3.3); the coordinate plane (MA.5.GR.4.1, 4.2); number patterns (MA.5.AR.3.1, 3.2); figurative language and poetry (ELA.5.R.1.4, ELA.5.R.3.1); using and citing sources (ELA.5.C.4.1); word parts and context clues (ELA.5.V.1.2, ELA.5.V.1.3); argument (ELA.5.R.2.4, ELA.5.C.1.3); theme and summarizing (ELA.5.R.1.2, ELA.5.R.3.2); text structure (ELA.5.R.2.1).

## Your report (final message)
For each file: the title, that `validate.py` prints OK, the packet content you kept to the exemplar's size, every `also` URL you used and where you found it, and anything you were unsure about. Keep it short.
