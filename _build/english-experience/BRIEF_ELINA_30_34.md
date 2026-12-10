# Brief: write Elina's Stage 3 lessons (Lessons 30-34), Dec 9, 2026

Read `BRIEF_ELINA_23_29.md` in this folder first: everything in it still applies (who Elina is, the files to read,
Jonathan's rules, where to write, the two checks, what to report). This brief only adds what is different.

## Model lessons
Lessons 23-29 are now live in `/home/claude/kingcretot.github.io/elina/` and were independently reviewed.
Use Lessons 28 and 29 as your model for content, tone, length and French typography, and read 26-29 so your
recycling uses their exact wording (for example "How many ... did you find? I found ...", "When do you ...? At eight
o'clock, I ...", "How much is ...? It is four dollars.", "I would like ..., please."). Generators to reuse:
`gen_elina/ee_l27_29/` (it imports from `gen_elina/ee_l20_22/build.py`) or `gen_elina/ee_l23_26/`.

## Stage 3, "I can tell a little story" (target: 2-3 linked sentences with because / first / then)
30 Yesterday — Yesterday I played / watched / went... (Tue Apr 20, 2027)
31 My Weekend — First..., then..., because... (Apr 27)
32 A Trip to the Beach — I am going to... because... (May 4)
33 Mimi's Big Adventure — retell a 3-4 sentence story (first, then, after that, finally) (May 11)
   (the plan file says "Bibi's Big Adventure"; the guide is Mimi now)
34 All About Me Show — her own short presentation; completion certificate (May 18). LAST lesson of the course.

Notes:
- Lesson 26 already gave her "found / did you find" as ready-made blocks; Lesson 30 is where the past is really
  taught. Keep it small: a handful of regular -ed verbs (played, watched, walked, cooked...) plus went, and say the
  -ed endings simply. Lesson 31 recycles them with first / then / because.
- Each lesson ends with a stretch moment: 2-3 linked sentences she says herself.
- Lesson 33: she retells Mimi's story; Mimi stays a cat (walks, jumps, climbs, naps; never flies).
- Lesson 34 is HER show: name, age, family, pets, room, friends, what she likes, what she did, what she is going to
  do, drawn from the whole year. Build it so she chooses and says her own sentences, not a script. It is the end of
  the course: the goodbye must not say "See you next week".
- Lesson 34 ONLY carries the completion certificate, built exactly as `SPEC_ELINA.md` section 6 says (Lesson 16's
  CSS and certificate block, true lesson count 34, check with `ee_validate.py --final`). Wherever the spec says the
  final lesson is 33, read 34. Wording on it must include: "You have finished English lessons with KingCretot
  Experience." Do not add a print button or print styles; that is being added later for all four courses in one design.
- Sound spots must be new (already used in 23-29: long O, AIR, AR, plural S as Z, final T of can't, QU, OR).
