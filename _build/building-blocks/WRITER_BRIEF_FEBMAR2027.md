# Writer brief: Building Blocks for Bristol and Bailey, Lessons 31–48 (Feb 11 – Mar 30, 2027)

Read `WRITER_BRIEF_JAN2027.md` first, in full, then `WRITER_BRIEF_FEB2027_ADDENDUM.md`. Everything in them applies (mode rules, lesson parts, the four "New from January" rules, standards, the report), except what this brief replaces.
You write ONLY the files named in your task message (`data/<student>_L<NN>.json`). Touch nothing else. Do not run build.py, do not use git, do not edit plan.py. Validate each file with `python3 validate.py data/<file>` until it prints OK.

## Exemplars
Your student's newest lessons: `data/<student>_L28.json` (Thursday, in person, Learn it), `data/<student>_L29.json` (Monday, Zoom, Practice it), `data/<student>_L30.json` (Tuesday, in person). Read all three in full. Skim `L25`–`L27` so you do not repeat their activities, texts or stories. For Bristol only: copy `"ra_noq": true` at the top level exactly as in her Lessons 28–30.

## What Jonathan asked for (his words, Dec 8): "I want them to see themselves in these lessons, their family members etc."
Every story, word problem and text is about HER and her real world: she is the main character, by name. Her family: Mom (Tia), Dad (Jerry), the dogs River (a girl) and Cam (a boy), Grandma and Grandpa. You may invent first names for friends, neighbors, a vet, a store. Real-life situations only. No invented textbook characters, no fantasy. Do NOT name a sister or any other student in a lesson; when a count needs the whole household, say "the whole family" or give the number.
Books (as of Dec 8, 2026): Bristol is reading *The Critter Club: Liz Learns a Lesson* by Callie Barkley. Bailey is reading *How to Train Your Dragon, Book 2: How to Be a Pirate* by Cressida Cowell. By February each may be on a new book, so on student slides say "your chapter book"; name the book only in the Book Talk teacher note ("In December she was reading …; ask what she is reading now"). Never invent plot details of a real book: Book Talk questions are open questions she answers from her own reading, tied to the unit's skill.

## Calendar
| Lesson | Date | Mode | Role | Week |
|---|---|---|---|---|
| 31 | Thu Feb 11, 2027 | In person | Learn it | Project week 1 |
| 32 | Mon Feb 15 | Zoom | Practice it | Project week 1 |
| 33 | Tue Feb 16 | In person | Make it | Project week 1 |
| 34 | Thu Feb 18 | In person | Learn it | Project week 2 |
| 35 | Mon Feb 22 | Zoom | Practice it | Project week 2 |
| 36 | Tue Feb 23 | In person | Make it | Project week 2 |
| 37 | Thu Feb 25 | In person | Learn it | Project week 3 |
| 38 | Mon Mar 1 | Zoom | Practice it | Project week 3 |
| 39 | Tue Mar 2 | In person | Make it | Project week 3 |
| 40 | Thu Mar 4 | In person | Learn it | Project week 4 |
| 41 | Mon Mar 8 | Zoom | Practice it | Project week 4 |
| 42 | Tue Mar 9 | In person | Make it | Project week 4 |
| 43 | Thu Mar 11 | In person | Showcase | She presents her project |
| (none) | Mar 13–21 | | Spring break | The Simon Sisters' Spring Field Guide (a separate project page) |
| 44 | Mon Mar 22 | Zoom | Showcase | She presents the Field Guide |
| 45 | Tue Mar 23 | In person | Learn it | New unit |
| 46 | Thu Mar 25 | In person | Practice it | New unit |
| 47 | Mon Mar 29 | Zoom | Prove it | New unit |
| 48 | Tue Mar 30 | In person | Review | Show What You Know: January to March |
The next lesson after 48 is Thursday, April 1 (not built).

## "Make it" lessons (33, 36, 39, 42): new
The Tuesday lesson no longer only proves the skill; she USES it to make one page of her project, in class, on plain paper Jonathan brings. Structure: book talk; Word and Sentence Workshop with the week's spelling check typed inside the lesson; a short review of the week's skill; then "Make it": the class slides walk her through making the page step by step (what to write, what to compute, what to draw), using the week's skill for real; she reads her page out loud at the end. Jonathan scores the page with a one-minute rubric that you put in `teacher.notes` (3 lines: math is right, sentences are complete, she can explain it). The after-class lesson still ends with Show What You Know on the week's skill (3 sets). She keeps the pages in a project folder that comes to every in-person lesson (say so in materials and in the last task line). Jonathan brings plain paper, a pencil, colored pencils and the folder; nothing has to be printed for a Make it lesson.

## Homework hand-offs
- Use the weekday patterns from the January brief. Keep Monday night and Tuesday night light.
- Lesson 31's Thursday list also carries the Lesson 30 Practice (Thursday night) and the Lesson 30 Packet, both pages (Saturday).
- Each Make it lesson's Practice and Packet go on the NEXT Thursday's list (Lesson 33's on Lesson 34's list; 36's on 37's; 39's on 40's). Lesson 42's Practice and Packet go on Lesson 43's list.
- Lesson 43 (Thu Mar 11): Thursday night the After-Class Lesson and the Lesson 42 Practice; Friday the Lesson 42 Packet; then one line: "Spring break is March 13–21. Do your Spring Field Guide a little each day and read 15 minutes a day." Last line: "Lesson 44 is Monday, March 22, on Zoom. Have your Field Guide next to you."
- Lesson 44 (Mon, Zoom): Monday night light. Lesson 45 (Tue): Tuesday night After-Class Lesson; Wednesday its Practice. Lesson 46 (Thu): Thursday night After-Class Lesson; Friday its Practice; Saturday its Packet page 1; Sunday the Lesson 45 Packet. Lesson 47 (Mon, Zoom): Monday night After-Class Lesson only. Lesson 48 (Tue): Tuesday night the After-Class Lesson (the January-to-March Show What You Know); Wednesday the Lesson 47 Practice; last line "Your next lesson is Thursday, in person."
- The family prints packets at home (the task list says "print"). Never tell Jonathan to print a packet in `teacher.materials`.
- Linked lessons (`also`): ONLY URLs that already appear in `plan.py` or other files in `data/`. For Bristol, own-time reading links are Reading Foundations lessons that fit the week's spelling pattern (never Pathways Grade 3 passages); grade-level text happens in class with echo reading (Jonathan reads a sentence, she reads it back), and anything she reads alone after class is short, with words she can sound out.

## BRISTOL (Grade 3, mastery 85): River and Cam's Pet Care Guide
She is writing a real guide for anyone who takes care of River and Cam. Fixed facts, the same in every lesson (do not change them): River is a girl and eats 2 scoops of food a day; Cam is a boy, is bigger, and eats 3 scoops a day. Treats come in bags of 24. The dogs walk 2 times a day. Bath day is Saturday. The vet is Dr. Reyes (invented). The store is Paws and Tails (invented). Prices are whole dollars: bag of food $18, bag of treats $6, leash $9, brush $7, shampoo $5, toy $4, bowl $8. No decimals, no numbers past what Grade 3 uses.
| Week | Lessons | Math skill | Guide page made on Tuesday | Promotion skill named at the end of teacher notes |
|---|---|---|---|---|
| 1 | 31–33 | Sharing equally: division as fair shares and equal groups, facts within 10 × 10, the words divide, equal, share, each, left over (no remainders yet beyond "left over" in a story) | Page 1: Feeding and Treats (how many scoops, how to share a bag of treats fairly) | Division facts |
| 2 | 34–36 | Fact families: one family gives two multiplication and two division facts; use a known multiplication fact to divide; first look at the 11s and 12s through dozens (12 treats, 12 eggs) | Page 2: Dog Facts by the Numbers (a week of walks, scoops and treats, written as fact families) | Multiplication facts through 12 × 12 |
| 3 | 37–39 | Two-step word problems: do one step, write it down, then the second step; choose the operations; check that the answer makes sense | Page 3: The Shopping List (what to buy at Paws and Tails and what it costs) | Two-step word problems |
| 4 | 40–42 | Writing: a how-to paragraph with a topic sentence, 3 steps in order (first, next, then, last) and a closing sentence; math review inside the examples | Page 4: How to Take Care of River and Cam, plus the cover | Write a paragraph that explains a topic |
Spelling (6 words a week, typed check inside the Tuesday lesson) and sentence move: Week 1: ai / ay / oa / ow mixed review with pet words (bowl, coat, tail, play, chain, grow), joining two ideas with and, but, so. Week 2: ee / ea (feed, treat, sleep, clean, leash, meal), adding two describing words. Week 3: ar (bark, yard, park, start, far, hard), because sentences. Week 4: or (short, more, store, morning, for, sort), when sentences.
Reading proof texts: short pet-care texts (a note from Mom about feeding, a sign at Paws and Tails, the back of a treat bag, a card from Dr. Reyes, a page from a library book about dogs).
Lesson 43 Showcase: she presents the four pages and cover to Jonathan (anyone at home is welcome to watch; nothing depends on them). The class lesson has a "get ready" checklist, the presentation with a simple rubric (loud clear voice, complete sentences, explains one math page), a mixed review of the four weeks, and the launch of the spring break Field Guide (Jonathan brings the printed Field Guide pages; she is the Reporter). The after-class Show What You Know mixes the four weeks.
Lesson 44 (Zoom): welcome back; she holds each Field Guide page to the camera and reads two sentences from each; light mixed review said out loud; a first look at next unit's idea. Spelling: review words, spelled out loud.
Lessons 45–47: Main Idea and Key Details in nonfiction (what the text is mostly about; details that tell more; using a heading and a caption). Short texts about dogs, the yard, Florida animals, her family's real-life places; echo reading in class. Spelling: er / ir / ur (her, first, turn, girl, fur, bird). Sentence move: if sentences. Promotion skill: Nonfiction: text features, main idea and details.
Lesson 48: Show What You Know: January to March. No new skill. A warm, game-like review of sentences, compare and round, who is telling the story, theme, sharing equally, fact families, two-step problems, how-to paragraph, main idea. The three Show What You Know sets each sample all of these.

## BAILEY (Grade 5, mastery 90): Planning Grandma and Grandpa's Visit
She is planning a real weekend for when Grandma and Grandpa visit, with a budget she presents to Mom and Dad. Fixed facts, the same in every lesson (do not change them): the visit is Friday evening to Sunday. The budget is $900. Friday is a welcome dinner at home for 14 guests (family and neighbors) from Rosa's Kitchen (invented) at $23 a plate. Saturday is an outing for the whole family, 6 people: the science museum at $18 a ticket, then mini-golf at $13 a player. Sunday is a brunch she helps cook and a photo album as a gift: 24 pages with 16 photos on each page; prints cost $12 for a pack of 50. Cupcakes come 12 to a box at $28 a box. All prices are whole dollars (decimals are not taught yet). No shopping trip and no parent help is ever required: every price she needs is in the lesson.
| Week | Lessons | Math skill | Plan page made on Tuesday | Promotion skill named at the end of teacher notes |
|---|---|---|---|---|
| 1 | 31–33 | Two-digit × two-digit with the standard algorithm (she knows the area model and partial products; connect each row of the algorithm to them); the zero placeholder in the second row; carried numbers | Page 1: The Welcome Dinner (cost for 14 guests, cupcakes, what is left of the budget) | Multiply large numbers the standard way |
| 2 | 34–36 | Estimate and check: round each factor, estimate, multiply, compare; is the answer reasonable; check a product with division (she knows long division by two-digit numbers) | Page 2: The Saturday Outing (estimates first, then exact costs, with a check) | Multiply large numbers the standard way |
| 3 | 37–39 | Multi-step budget problems: plan the steps, write an equation for each, what a remainder means (packs of prints, boxes of cupcakes: round up), compare to the budget | Page 3: The Whole Budget (every cost, the total, what is left of $900) | Multi-step word problems, with remainders |
| 4 | 40–42 | Writing to inform from more than one source: a clear opening, facts taken from two sources (a menu, an ad, a review), her own words, a closing; math review inside the examples | Page 4: My Plan for the Visit, plus the cover | Write to inform, using more than one source |
Spelling (8 words a week, typed check inside the Tuesday lesson) and sentence move: Week 1: the y-to-i rule (carried, tried, happiest, families, easier, replied, studying, enjoyed), complex sentences with because and when. Week 2: mixed rules sort: doubling, drop-e, y-to-i (planning, budgeting, pricing, estimated, copied, hurried, shopping, deciding), complex sentences with although and if. Week 3: Greek and Latin roots (transport, export, telephone, photograph, autograph, portable, telescope, paragraph), introductory phrases (After dinner, …). Week 4: roots (visitor, vision, audience, audible, describe, inscription, dictate, predict), varied sentence openers.
Reading proof texts: the Rosa's Kitchen menu, a museum ad, a mini-golf flyer, a customer review, a text from Grandma. She finds the sentence that proves each answer (text evidence).
Lesson 43 Showcase: she presents the four pages and cover to Jonathan (anyone at home may watch; nothing depends on them), with a rubric (clear voice, explains one calculation and how she checked it, answers one question), a mixed review, and the launch of the spring break Field Guide (Jonathan brings the printed pages; she is the Editor). The after-class Show What You Know mixes the four weeks.
Lesson 44 (Zoom): welcome back; she holds each Field Guide page to the camera and explains one measurement and one edit she made; light mixed review said out loud; a first look at summarizing.
Lessons 45–47: Summarizing (somebody-wanted-but-so-then for stories; main idea plus key details in her own words for nonfiction; leave out small details and opinions; keep it short). Texts about her real world. Spelling: roots (structure, construct, inspect, spectator, rupture, interrupt, erupt, respect). Sentence move: combining two short sentences into one strong sentence. Promotion skill: Summarize what she read.
Lesson 48: Show What You Know: January to March. No new skill. A review of main idea and details, context clues, two-digit divisors, zeros and place value, two-digit × two-digit, estimate and check, multi-step budget problems, writing to inform, summarizing. The three Show What You Know sets each sample all of these.

## Report
As in the January brief, plus: the fixed project facts you used, and the exact project page the Make it lesson builds.
