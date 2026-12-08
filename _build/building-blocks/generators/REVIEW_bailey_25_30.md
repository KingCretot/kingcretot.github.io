# Independent review findings: Bailey Lessons 25–30 (apply all; leave dog pronouns as they are: Cam he, River she)

Paths are JSON paths inside `/home/claude/bb-src/_build/building-blocks/data/bailey_LNN.json`.

## BLOCKING
1. L27 `also[0].how` describes the wrong Long Division Lane lesson. Set to: "Do the whole lesson on Wednesday (it is on your task list). It has division word problems with more than one step. Read each problem twice and check every answer by multiplying. Aim for 90. If it is locked, type 1111."
2. L28 `teacher.notes`: "This list has no linked lesson; Long Division Lane, Lesson 7 is on Monday's list (Lesson 29) for Wednesday." → "…Long Division Lane, Lesson 8: Capstone: Mixed Review is on Monday's list (Lesson 29) for Wednesday."
3. L27 Show What You Know repeats two questions from the same after-class lesson:
   - `slides[9].sets[1][2].q` (190 kids, 41 per bus) repeats `slides[4]`. Fix: 230 kids, 44 per bus → 230 ÷ 44 = 5 R 10 → answers ["6", "6 buses"]; update `why` and `no`.
   - `slides[9].sets[2][2].q` (215 bags, 31 per trip) repeats `slides[6].items[2]`. Fix: 260 bags, 36 per trip → 260 ÷ 36 = 7 R 8 → answers ["8", "8 trips"]; update `why` and `no`.
4. L30 `teach.slides[3].items[4].q` "The cousins ____ one big blanket at the fireworks." → "Maya and I ____ one big blanket at the fireworks."

## MINOR: hand-offs and task lists
- L29 `also[0].how`: add "It is a mixed review of everything in Long Division Lane." Give the L29 Wednesday task line a short description too ("It is a mixed review of long division.").
- L29 `tasks[4]` ("Bring your 8 spelling cards.") and `teach.slides[18].tip`: add "your place value mat and digit cards".
- L27 `tasks[3]`: drop "and your 2 multiples strips".
- L30: add one line to `teacher.notes` and `teach.slides[15].notes.do` saying she was asked to bring one receipt or price tag from home to Lesson 31 (it is optional; do not depend on it).

## MINOR: wrong month in back-references (those lessons were in January)
- L29 `teach.slides[0].text` "You met it once in December." → "in January".
- L29 `teach.slides[0].notes.say` "…you met in December with 618 ÷ 6" → "in January".
- L27 `teach.slides[6].notes.say` "You sorted remainders like this in December" → "in January".
- L26 `teach.slides[13].notes.listen` "She met full boxes in December" → "in January".
- (L26 `teach.slides[7].notes.say` "this rule from December" is correct; leave it.)

## MINOR: repeats
- L27 Practice and Packet share two problems: `practice.questions[6]` (300 napkins, packs of 48) = packet item 7; `practice.questions[7]` (275 ÷ 32) = packet item 8. Change the practice numbers (recompute everything).
- L27 `slides[9].sets[1][7]` and `sets[2][8]` both use 100 ÷ 12 = 8 R 4 (also packet item 5). Change the two check items to different numbers.
- L28 `slides[10].sets[0][4].q` "52,000 ÷ 1,000" is the class worked example; `sets[0][1]` (5 in 5,000 vs 5 in 500) is a class sort card. Change numbers (e.g. 67,000 ÷ 1,000; 9,000 vs 900).
- L26 exit ticket `teach.slides[16].items[0]` "87 ÷ 28" repeats sort card `teach.slides[8].items[2]`. Use 86 ÷ 27 (= 3 R 5; first try 2 is too small).
- L26 uses "÷ 23, try 4, 4 × 23 = 92" four times (class sort, after-class Zoe item, `sets[0][0]`, packet item 5). Change `sets[0][0]` and the packet item to other numbers.
- L25 rounding items repeat class sort cards: `sets[0][0]` (28), `sets[1][0]` (32), `sets[2][0]` (19), `practice.questions[0]` (41). Use 27, 33, 18, 42.
- L30 check slot 9 is not parallel: `sets[2][8]` shows the misspelled word "valueable". Make it a "Type the spelling word" clue item like sets 0 and 1.

## MINOR: wording
- L25 `teach.slides[15].steps[0].text`: delete "before Saturday".
- L30 `teach.slides[9].steps[0].text`: "one pack or bag" → "one pack or sleeve".
- L29 `slides[7].items[0].why`: "keeping money to use later" → "keeping something to use later".
- Packets in L25, L27, L28, L30 practice only 6 of the 8 spelling words (missing: L25 sitting/hopping; L27 running/hopping; L28 making/shared; L30 baked/placing). Swap two words in so all 8 appear, without lengthening the page.
- Exact quotients worded "(use R if there is a remainder)": add the "N R 0" form to the accepted answers.

## MINOR: display
- L28 shift tables (`teach.slides[12].visual.svg`, `teach.slides[12].steps[3].visual.svg`, `teach.slides[13].visual.svg`) start with an empty `<th …></th>`: add `background:none` to that cell's style.
