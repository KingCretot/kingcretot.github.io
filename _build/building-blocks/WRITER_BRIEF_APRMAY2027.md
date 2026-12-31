# Writer brief: Building Blocks for Bristol and Bailey, Lessons 49–67 (Thu Apr 8 – Thu May 20, 2027)

Read `WRITER_BRIEF_JAN2027.md` first, in full, then `WRITER_BRIEF_FEB2027_ADDENDUM.md`, then `WRITER_BRIEF_FEBMAR2027.md`. Everything in them applies (mode rules, lesson parts, the "New from January" rules, "Make it" lessons, standards, the report), except what this brief replaces. `SPEC.md` is the schema.
You write ONLY the files named in your task message (`data/<student>_L<NN>.json`). Touch nothing else. Do not run build.py, do not use git, do not edit plan.py. Validate each file with `python3 validate.py data/<file>` until it prints OK with no warnings.
Engine folder: `/home/claude/repos/site-bb/_build/building-blocks/` (older briefs say `/home/claude/bb-src/...` or `/home/claude/bb_build`; use this folder).

## Exemplars (read in full)
- Learn it / Practice it / Prove it: `data/<student>_L45.json`, `L46.json`, `L47.json`.
- Make it: `data/<student>_L39.json` and `L42.json`. Showcase: `L43.json`. Show What You Know (review of a whole term): `L48.json`.
- Skim `L31`–`L48` so you never repeat their activities, texts, stories, spelling words or (Bailey) vocabulary words. If your task covers later lessons, also read the new files other writers have already saved for Lessons 49 and up (they may still be in progress; read what exists).
- Bristol only: copy `"ra_noq": true` at the top level exactly as in her Lessons 28–48.

## Calendar (both girls; the same dates)
| Lesson | Date | Mode | Role | Week |
|---|---|---|---|---|
| 49 | Thu Apr 8, 2027 | In person | Learn it (launch) | 18: project launch + first skill |
| 50 | Mon Apr 12 | Zoom | Learn it | 19 |
| 51 | Tue Apr 13 | In person | Practice it | 19 |
| 52 | Thu Apr 15 | In person | Prove it | 19 |
| 53 | Mon Apr 19 | Zoom | Learn it | 20 |
| 54 | Tue Apr 20 | In person | Practice it | 20 |
| 55 | Thu Apr 22 | In person | Prove it | 20 |
| 56 | Mon Apr 26 | Zoom | Learn it | 21 |
| 57 | Tue Apr 27 | In person | Practice it | 21 |
| 58 | Thu Apr 29 | In person | Prove it | 21 |
| 59 | Mon May 3 | Zoom | Learn it | 22: project week 1 |
| 60 | Tue May 4 | In person | Practice it | 22 |
| 61 | Thu May 6 | In person | Make it (project page 1) | 22 |
| 62 | Mon May 10 | Zoom | Learn it | 23: project week 2 |
| 63 | Tue May 11 | In person | Practice it | 23 |
| 64 | Thu May 13 | In person | Make it (project page 2 + cover) | 23 |
| 65 | Mon May 17 | Zoom | Get ready | 24: mixed review out loud + rehearse the showcase |
| 66 | Tue May 18 | In person | Showcase | she presents her project |
| 67 | Thu May 20 | In person | Review | Show What You Know: April to May (LAST lesson of the school year) |
The lesson before 49 is Lesson 48, Tue Apr 6 (Show What You Know: January to March). There are no lessons after Lesson 67 this school year; a summer plan comes later and is NOT to be mentioned.
- Mondays are Zoom (tap and talk only in class; writing in the packet). "Make it" is now on THURSDAY (in person), not Tuesday: apply the FEBMAR "Make it" rules to Lessons 61 and 64.
- Lesson 49 opens with a short welcome to the spring unit and launches the project (a one-slide preview of what she will make in May), then teaches the week-18 skill. Lesson 49 is the only lesson in week 18.
- Lesson 67 is the last lesson of the year: a warm, celebratory close (a "look how far you came" slide that names what she learned this year, in kid language), then the review. Its task list ends with: "This is your last lesson of the school year. Keep reading 15 minutes a day." Do not promise anything about summer.
- Bristol only: her 9th birthday is Wed Apr 14. Lesson 52 (Thu Apr 15) opens with a happy-birthday slide and one birthday-themed math example. Never mention it in Bailey's lessons.
- Never name a sister or any other student in a lesson. When a count needs the household, say "the whole family (4 people)".

## Homework hand-offs
Use the weekday patterns from the January brief. Keep Monday night and Tuesday night light.
- Lesson 49 (Thu): Thursday night the After-Class Lesson and the Lesson 48 Practice (if Lesson 48 lists one); Friday Lesson 49 Practice; Saturday Lesson 49 Packet page 1; Sunday Packet page 2.
- Each Make it lesson (61, 64) has its Practice and Packet on the NEXT lesson's list (61's on 62's; 64's on 65's), as in FEBMAR.
- Lesson 65 (Mon, Zoom): Monday night practice her showcase out loud; light review. Lesson 66 (Tue): Tuesday night the After-Class Lesson; Wednesday the Lesson 65 Practice. Lesson 67: see above.
- The family prints packets at home (the task list says "print"). Never tell Jonathan to print a packet in `teacher.materials`.

## Linked lessons (`also`)
Only URLs that appear in `plan.py` or other files in `data/`. NEW in plan.py for this build:
- Bristol: `MF23` = `https://kingcretot.github.io/KCE_Math_Foundations/world{w}/lesson{n}.html` — Grades 2–3 Math Foundations Worlds 5–8:
  - World 5 Fraction Forest: 1 Meet Fractions, 2 Unit Fractions, 3 Fractions on a Number Line, 4 Fractions Equal to Whole Numbers, 5 Equivalent Fractions, 6 Comparing Fractions, 7 Fraction Word Problems, 8 Mixed Review.
  - World 6 Shape Shore: 5 Perimeter, 6 Area by Counting Squares, 7 Area by Multiplying.
  - World 7 Measure Meadow: 1 Telling Time to the Minute, 2 Elapsed Time, 3 Measuring Length, 7 Measurement Word Problems.
  - World 8 Word Problem Wilds: 7 Line Plots.
- Bailey: `MF45` (Grades 4–5) paths in plan.py, base `MF` = `https://kingcretot.github.io/KCE_Math_Foundations/`:
  - World 4 Decimal Depot (existing; find its exact URLs in plan.py or data/ before using; if you cannot find them, skip).
  - World 5 Decimal Docks: 3 Decimal × Whole, 4 Decimal × Decimal. World 6 Measurement Mesa: 7 Volume. World 8 Coordinate Cove: 1 Meet the Plane, 2 Plotting Points.
- Math Foundations lessons unlock in order, so link a lesson only as OPTIONAL practice, never as required, and add "If it is locked, type 1111." as in older lessons.

## BRISTOL (Grade 3, mastery 85): The Simon Family Garden
She is planning the family's real backyard vegetable garden in Arcadia (DeSoto County). Fixed facts, the same in every lesson (do not change them):
- The garden bed is a rectangle 8 feet long and 4 feet wide. It is split into 8 equal parts (each part is a square, 2 feet by 2 feet).
- What grows where: tomatoes 3 parts, peppers 2 parts, strawberries 2 parts, marigolds 1 part (marigolds keep bugs away). As fractions of the bed: 3/8, 2/8, 2/8, 1/8.
- A small fence goes all the way around the bed. Bags of soil: 1 bag covers 4 square feet.
- Watering: every morning at 7:30, for 15 minutes. Dad (Jerry) helps; River and Cam must stay out (the fence is for them too).
- Tomato plants are 12 inches tall when planted. Seed packets cost $3 each, a tomato plant costs $4 (whole dollars only).
Weeks and skills:
| Week | Lessons | Skill | Spelling (6 words, typed check in the Tuesday lesson) + sentence move | Promotion skill (end of teacher notes) |
|---|---|---|---|---|
| 18 | 49 | Fractions name EQUAL parts of a whole; numerator/denominator in kid words; halves, thirds, fourths, sixths, eighths; the garden bed as the whole | (no spelling check; review 3 earlier words out loud) | Fractions: equal parts |
| 19 | 50–52 | Unit fractions; fractions on a number line from 0 to 1 (equal jumps); fractions equal to 1 (4/4, 8/8) | ou / ow as in out, cow (ground, sprout, flower, cloud, plow, south); describing where: in, under, next to | Fractions on a number line |
| 20 | 53–55 | Comparing fractions with the same denominator or the same numerator (>, <, =); equivalent fractions with bars and number lines (1/2 = 2/4 = 4/8) | silent e (rake, hose, vine, stone, shade, tube); sentences that compare with than | Compare fractions; equivalent fractions |
| 21 | 56–58 | Reading poems: lines and stanzas, rhyme, rhythm (clap the beat), describing words, simple figurative words (like/as comparisons, sounds words); write two short lines of her own about the garden. All poems are ORIGINAL, written by you; short (4–8 lines) | -ing and -ed endings (planting, watered, digging, picked, growing, smiled); adding where/when to a sentence | Reading poems and figurative language |
| 22 | 59–61 | Perimeter (add every side; the fence) and area (count square units, then rows × columns; the soil) | -er / -est (bigger, biggest, taller, tallest, longer, shortest); compare sentences with -er than | Perimeter and area |
| 23 | 62–64 | Time to the minute and elapsed time (watering, planting day schedule); measuring length in inches; a line plot of plant heights (whole inches); an opinion paragraph "Which plant should our family grow next year?" (opinion, 2 reasons with because, closing) | measuring words (week, minute, inches, measure, weigh, hour); opinion sentences with I think … because … | Time and measurement; write an opinion paragraph |
| 24 | 65–67 | Get ready, Showcase, Show What You Know: April to May (fractions, number line, compare/equivalent, poems, perimeter and area, time and measuring, opinion) | review | — |
Project pages: Page 1 (Lesson 61): "Our Garden Bed" — the bed drawn on grid paper with its 8 parts colored by plant and labeled with fractions, the fence length (perimeter) and the bags of soil (area). Page 2 + cover (Lesson 64): "Our Garden Week" — the watering schedule with times, the plant-height line plot, and her opinion paragraph. She keeps them in her project folder.
Reading proof texts: short texts she can sound out — a seed packet back, a garden center sign, a note from Dad, a page from a garden book, a plant label, plus her original poems. Echo reading in class for anything harder.

## BAILEY (Grade 5, mastery 90): The Peace River Camping Trip
She is planning the family's real camping weekend on the Peace River near Arcadia (2 nights, Friday to Sunday, the whole family, 4 people). Fixed facts, the same in every lesson (do not change them):
- Campsite: $28.50 a night. Canoe rental: $42.75 for the day (one canoe holds 2 people; the family needs 2 canoes). Firewood: $6.25 a bundle. Ice: $2.49 a bag.
- The canoe trip on Saturday is 6.4 miles. They paddle about 1.6 miles an hour.
- Trail mix recipe (makes 4 servings): 3/4 cup peanuts, 1/2 cup raisins, 2/3 cup cereal, 1/4 cup chocolate chips. Pancake recipe uses 1 1/2 cups of flour for 4 people.
- The cooler inside is 20 inches long, 12 inches wide and 10 inches tall.
- The campsite map is a grid: tent at (2, 3), fire ring at (5, 3), canoe launch at (8, 1), water pump at (5, 7), restrooms at (1, 7). Each grid unit is 10 yards.
- The budget is $250.
Weeks and skills (decimals now ARE taught; every decimal answer must be computed exactly with Python's Fraction or Decimal):
| Week | Lessons | Skill | Spelling (8 words, typed check in the Tuesday lesson) + sentence move | Promotion skill (end of teacher notes) |
|---|---|---|---|---|
| 18 | 49 | Decimal place value to thousandths: read, write in words and expanded form, compare, round to the nearest tenth and whole | (no spelling check; review 4 earlier words) | Decimal place value |
| 19 | 50–52 | Adding and subtracting decimals (line up the points, placeholder zeros, money and miles), estimate first | prefixes un-, re-, pre-, dis- (unpack, repack, preview, disappear, unload, return, prepare, discover); sentences with a dependent clause at the start | Add and subtract decimals |
| 20 | 53–55 | Equivalent fractions; adding and subtracting fractions and mixed numbers with unlike denominators (common denominators by multiples), simplify | suffixes -ful, -less, -ness, -ment (careful, fearless, darkness, equipment, peaceful, endless, stillness, movement); appositives | Add and subtract fractions |
| 21 | 56–58 | Figurative language (simile, metaphor, personification, hyperbole) and theme in poems and short stories; how word choice creates mood. All poems and stories are ORIGINAL, written by you, set on the river or at camp; link to her own chapter book with open Book Talk questions only | figurative-language words (simile, metaphor, personify, imagery, rhythm, stanza, theme, mood); vivid verbs instead of said/went | Figurative language and theme |
| 22 | 59–61 | Multiplying fractions (whole × fraction, fraction × fraction, scaling a recipe up and down) and multiplying decimals by whole numbers and by decimals (costs for 2 nights, 2 canoes) | Latin roots port, struct, rupt, aqua (portable, transport, structure, construct, erupt, interrupt, aquarium, aquatic); compound-complex sentence | Multiply fractions and decimals |
| 23 | 62–64 | Volume of a rectangular prism (V = l × w × h; the cooler; cubic units); the coordinate plane (plot and read points on the campsite map; horizontal and vertical distances); an argument paragraph "Which campsite activity should the family do first?" (claim, 2 reasons, evidence from the trip facts, counterclaim, conclusion) | Greek roots geo, graph, meter, scope (geography, paragraph, thermometer, microscope, autograph, perimeter, telescope, geology); transitions for argument (however, therefore, for example) | Volume; coordinate plane; write an argument |
| 24 | 65–67 | Get ready, Showcase, Show What You Know: April to May (decimals, add/subtract decimals, add/subtract fractions, figurative language and theme, multiply fractions and decimals, volume, coordinate plane, argument writing) | review | — |
Project pages: Page 1 (Lesson 61): "Camp Kitchen and Costs" — the scaled trail mix recipe for the whole family for the weekend and the cost table for campsite, canoes, firewood and ice with the total and what is left of $250. Page 2 + cover (Lesson 64): "Our Campsite" — the map plotted on grid paper with distances, the cooler's volume, and her argument paragraph.
Vocabulary: as always, 6–8 new words per lesson (math words + tier-2 words); never repeat a vocab word used in ANY earlier Bailey file (search `data/bailey_L*.json` for each word before you use it).
Reading proof texts: original river and camp texts — a park ranger's sign, a canoe rental receipt, a camp guide page, a weather report, a note from Mom, a short story or poem. She finds the sentence that proves each answer.

## Standards (repeat of the non-negotiables)
- Every answer must be correct: compute every number with Python before saving (fractions with `fractions.Fraction`; decimals with `decimal.Decimal`). Check every spelling and every "which sentence" answer.
- American English only. Say "lesson", never "session". Kid language on every student slide.
- Real-life only, family by name (Mom/Tia, Dad/Jerry, River the girl dog, Cam the boy dog, Grandma, Grandpa); invented first names for friends, rangers and store people are fine. No invented plot details of a real book.
- No medical or learning-history language about the student. Do not mention any other student.

## Report
As in the January brief, plus: the fixed project facts you used, the project page each Make it lesson builds, the spelling words and (Bailey) vocabulary words you used, and every `also` URL you linked.
