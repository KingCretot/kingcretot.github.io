# Writer brief: Building Blocks, Lessons 19–24 (January 2027)

You are writing three lesson files (one unit) for ONE student of KingCretot Experience (KCE), a tutoring company.
The teacher is Jonathan. The student is a homeschooled girl; KCE is her school. Your unit is named in your task message.

## Where things are
- Engine folder: `/home/claude/bb-src/_build/building-blocks/`
- Read first, in full: `SPEC.md` and `BUILD_NEW_STUDENT.md` in that folder. They define the JSON schema, slide types and item types. Use ONLY slide and item types that exist there and in the exemplars. Do not invent fields.
- Exemplars for your student (read all three in full, they are the model for structure, length, tone and depth):
  - `data/<student>_L16.json` = a Thursday, in person, "Learn it" lesson
  - `data/<student>_L17.json` = a Monday, on Zoom, "Practice it" lesson
  - `data/<student>_L18.json` = a Tuesday, in person, "Prove it" lesson
- `plan.py` has the calendar, the topic map (TOPICS) and link constants.
- You write exactly three files: `data/<student>_L<NN>.json`. Touch nothing else. Do not run build.py, do not use git, do not push, do not edit plan.py or any other file.
- Validate each file: `cd /home/claude/bb-src/_build/building-blocks && python3 validate.py data/<file>` until it prints OK. Fix every error and warning it reports.

## Calendar
| Lesson | Date | Mode | Role |
|---|---|---|---|
| 19 | Thu Jan 14, 2027 | In person | Learn it |
| 20 | Mon Jan 18, 2027 | Zoom | Practice it (Martin Luther King Jr. Day) |
| 21 | Tue Jan 19, 2027 | In person | Prove it |
| 22 | Thu Jan 21, 2027 | In person | Learn it |
| 23 | Mon Jan 25, 2027 | Zoom | Practice it |
| 24 | Tue Jan 26, 2027 | In person | Prove it |
| 25 | Thu Jan 28, 2027 | In person | (next unit, not yours) |

## Mode rules (strict)
- In person: she taps and types on Jonathan's laptop herself; materials are on the table.
- Zoom: Jonathan shares his screen. He cannot see her screen and she cannot tap or type on his. She SAYS answers, spells out loud, and holds paper up to the camera; he taps and types. On-screen class text must not say "tap" or "type" to her (say "Say…", "Jonathan flips each card"). Hands-on materials are at her home and must be things she can get herself (paper, pencil, index cards, sticky notes, small household items) or things Jonathan sends home with her on the Thursday before; say so in that Thursday lesson's teacher materials and notes. Do not rely on a parent to prepare anything.
- Every class lesson is 60 minutes: the teacher plan times run 0:00 to 1:00 with no gaps or overlaps, and each "Class slide N" reference matches the 1-based position in `teach.slides`.

## Each lesson has the same parts as the exemplars
`card`, `tasks`, `also`, `teacher` (objective, materials, plan, watch, notes, packet_key), `teach` (class lesson Jonathan leads), `slides` (after-class lesson she does alone, ending with Show What You Know), check question sets (3 sets that rotate on retakes), `practice` sets, `packet` (prints on EXACTLY 2 pages; match the exemplar's amount of content so it does not overflow), `win`, `goal`, `title`. Match the exemplars' counts: number of check questions per set, number of practice sets and items, vocabulary count, slide counts within about ±2.

## Homework pattern by weekday (2 to 7 task lines; copy the exemplars' wording style and link format)
- Thursday list (Thu night to Sunday): Thursday night the After-Class Lesson; Friday this lesson's Practice; Saturday and Sunday the rest; read 15 minutes Fri, Sat, Sun; last line "Lesson N is Monday, on Zoom."
  - Lesson 22's list also carries the Lesson 21 Practice (Thursday night) and the Lesson 21 Packet, both pages (Saturday); its own packet page 1 is Sunday, page 2 is saved.
  - Lesson 19 is special: the Lesson 18 Practice, Packet and linked lessons are ALREADY assigned on the Lesson 18 list for "Saturday, after Lesson 19" and "Sunday, after Lesson 19". Do not assign them again. Keep Lesson 19's own list short: Thursday night After-Class Lesson; Friday the Lesson 19 Practice; "Saturday and Sunday: finish your Lesson 18 list"; Sunday page 1 of the Lesson 19 Packet (save page 2); reading; next lesson line. No extra linked lessons on Lesson 19.
- Monday list (Zoom day, must be LIGHT that night): Monday night the After-Class Lesson and 10 minutes of reading. Tuesday night: this lesson's Practice and page 2 of the previous Thursday's Packet. Wednesday: this lesson's Packet (both pages) and one linked lesson if there is one. Last line "Lesson N is Tuesday, in person."
- Tuesday list (Prove it): Tuesday night the After-Class Lesson and 10 minutes of reading; Wednesday one linked lesson if there is one. This lesson's Practice and Packet go on the NEXT Thursday's list (say so in teacher notes and materials). Last line "Lesson N is Thursday, in person."
  - Lesson 24: its Practice and Packet will be on the Lesson 25 list (not yours); say that in the teacher notes.
- Linked lessons (`also`): use ONLY URLs that already appear in `plan.py` or in other files in `data/`. Never invent a URL. Prefer the links listed for your unit in `plan.py` TOPICS. Each linked lesson appears on exactly one task list in your unit. If no existing link fits, leave it out.

## New from January (required in every lesson)
1. **Word and Sentence Workshop.** A short block near the start of the class lesson (after the book talk) and a matching block in the after-class lesson. It has (a) the week's spelling list: 6 words for Bristol, 8 for Bailey, taken from this unit's own words and the month's spelling focus given in your task message; (b) one sentence-building move from the month's sentence focus. Use existing slide and item types. In person she types the spelling; on Zoom she spells out loud and Jonathan types. The Tuesday "Prove it" lesson includes the spelling check for the week INSIDE the lesson (typed items). No parent reads a spelling test.
2. **Reading proof.** Every lesson contains one short real-world text (a note from Mom, a sign, a recipe card, a label, a short article, a message) and at least two questions where she picks or says the SENTENCE that proves her answer.
3. **Her own world.** Stories and word problems use her real family: Mom (Tia), Dad (Jerry), the dogs River and Cam, Grandma, Grandpa, and friends (you may invent first names for friends). Real-life situations only: home, yard, kitchen, pets, shopping, trips, games, chores. No invented textbook characters, no fantasy settings, and NO mention of a sister or any other student. Her chapter book appears only in the Book Talk slide, as in the exemplars.
4. **Grow the lesson.** Do not clone the exemplars' activities with new words. Keep the schema and the day structure, but vary the activities: build, sort, fix-the-mistake, order the steps, explain-your-thinking, write-your-own. Each lesson must build on the one before it (scaffold) and must not re-teach a topic she has already mastered.

## Standards for all content
- American English only. Say "lesson", never "session". Kid-language in everything the student reads: short sentences, plain words.
- Every answer key must be correct. Check every math fact, every spelling, every "which sentence proves it" answer. Wrong-answer feedback must explain the fix in one or two short sentences.
- Three Show What You Know sets must be parallel in difficulty and must not repeat questions from the lesson or from each other.
- Honest, age-appropriate history. For Lesson 20 (Mon Jan 18, Martin Luther King Jr. Day): open the class lesson with a short greeting that names the day, and make that lesson's reading-proof text a short, accurate, age-appropriate passage about Dr. Martin Luther King Jr. (who he was, what he worked for, why the day is remembered). Use it for the unit's skill. Do not invent quotations; do not quote his speeches at length (a few words at most, accurately).
- No medical or learning-history language about the student anywhere.
- The teacher notes of each lesson end with one sentence naming the promotion skill this lesson moves (from the list in your task message).
- Do not include audio or read-aloud clip references unless the exemplar structure requires the field; if the exemplars have audio fields, leave them out and say so in your report.

## Your report (final message)
List: the three files and their validate.py result; the spelling list and vocabulary for each lesson; the reading-proof text titles; the linked lessons you used and where; anything you were unsure about or any rule you could not follow and why. Do not paste the JSON.
