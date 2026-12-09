# Brief: Bibi the Bat becomes Mimi the Cat (Elina, Lessons 13-22)

## Why
Elina (a young French child learning English on Zoom with her tutor, Jonathan) said she does not like
the lesson guide, Bibi the Bat. Jonathan decided (Dec 9, 2026): replace Bibi with a cat named **Mimi**.

## What is already done (pass 1, mechanical; do NOT redo it)
In `/home/claude/kingcretot.github.io/elina/Elina_Lesson13_*.html` through `Elina_Lesson22_*.html`:
- every visible "Bibi" is now "Mimi";
- the mascot emoji 🦇 is now 🐱 in the top bar, the speech bubbles (`div.b`), the story title, the confetti lists.
CSS class names and code identifiers (`bibi`, `BIBI`, storage keys, ids) were left alone on purpose. Leave them alone.

## Your job (pass 2, content)
Mimi is now a **girl cat**. The text still describes a bat in many places. Rewrite every such place so
the lesson reads as if Mimi had always been a cat, changing as few words as possible.

Look for, at least: bat / bats / chauve-souris, 🦇, fly / flies / flying / voler / vole, wings / ailes,
cave / grotte, hanging or sleeping upside down, "Bat School" / "l'école des chauves-souris", squeak,
eating bugs, "sleeps all day / awake at night" used as a bat trait, "like Mimi" attached to a bat or owl fact,
tutor notes that explain bat behavior. Read each lesson in full; do not rely on a keyword search alone.

### Who Mimi is (keep it consistent across all ten lessons)
- Mimi is a curious little girl cat. She treats Elina as "the expert" (keep "You are the expert! Can you help me?" /
  "C'est toi l'experte ! Tu peux m'aider ?").
- She walks, runs, jumps, climbs and explores. She does NOT fly. She says "meow" (English) / "miaou" (French), and she purrs.
- She likes naps, milk, fish and playing. She lives in a house with a garden (not a cave).
- Cats do go out in the evening and at night, so the story panels' time tags and looks (`dusk`, `night`, `day`)
  can stay exactly as they are. Do not change panel types, counts or ids.
- Lesson 13's trip around the world: she travels (for example "I travel very far" / by plane) instead of flying with wings.
- Lesson 15: "Bat School" becomes "Cat School" / "l'école des chats"; fifty bats become fifty cats.
- French: Mimi stays grammatically feminine exactly as Bibi was ("Mimi s'est trompée", "elle"). Write "Mimi" or
  "Mimi le chat". NEVER write "la chatte" or "chatte" (avoid the slang reading). "un chat" / "le chat" for the animal.

### Hard rules
1. Do not change any learning target, vocabulary item being taught, sentence pattern, activity type, number of items,
   ids, keys, answer indexes, scoring, order of slides, dates, lesson titles' topic, or the fixed CSS/engine blocks.
   The validator compares fixed blocks byte for byte with Lesson 14's; if a fixed block in Lesson 14 itself must
   change, STOP and report it instead of changing it.
2. Every activity must still have exactly one correct answer and the answer key must still be true.
   Example: a true/false card "A bat is a bird" (false) is real animal content: keep the bat fact, but remove
   "like Mimi" from its explanation, or attach a true cat fact elsewhere. Do not turn a true card false or the reverse.
3. Where a lesson already has a cat as CONTENT (Lesson 14 animals, Lesson 17 pets, Lesson 19, Lesson 21 and others),
   make sure nothing now contradicts or confuses: e.g. Mimi cannot "want a cat as a pet" or be asked "Is it a cat or a bat?"
   in a way that no longer makes sense. Fix the story with the smallest change (another animal, "another cat", a kitten),
   keeping the taught words. If a content cat uses the 🐱 emoji in a matching or sorting game where the mascot 🐱 also
   appears as a different item, change one of them so two different answers never share one picture.
4. Remaining 🦇: keep it only where the item is really about bats as animals; otherwise replace it.
5. English and French must stay paired line for line and say the same thing. French: natural, child level, correct
   accents, real apostrophes as in the file, a space before `: ; ? !` and inside « » as the file already does.
6. American English. The word "lesson(s)", never "session(s)". No other student's name. Nothing she must type.
7. Jokes: slide 17 usually ends with a small bat joke (e.g. "a bat says squeak, that's me"). Replace with a cat one
   of the same length ("And a cat says… meow! That's me!").
8. Tutor notes (inside `<details>` / `div.in`) must match the new story.
9. The browser voice reads the English strings (`T('key','text')` and story lines). After your edits no voice string
   may mention a bat unless it is real animal content.
10. Edit the HTML files in place with a small Python script of asserted, exact, one-time replacements per lesson
    (`assert s.count(old)==1`), saved as `/home/claude/work/ee/mimi/fix_LNN.py`. Do not hand-edit without the script.
    Do not touch any file outside your lessons. Do not run git commit, push, or any network command.

### Checks to run before you report (all must pass)
```
cd /home/claude/work/ee
python3 ee_validate.py /home/claude/kingcretot.github.io/elina/Elina_LessonNN_*.html
NODE_PATH=$(npm root -g) node ee_test.js /home/claude/kingcretot.github.io/elina/Elina_LessonNN_*.html
```
Then grep your lessons once more for: bat, chauve, 🦇, fly, flies, voler, vole, wing, aile, cave, grotte, upside, squeak, bug, insecte.

### Report (under 300 words)
Per lesson: how many replacements, the new story premise in one line, any place where you kept a bat on purpose and why,
anything you could not resolve, and the validator / click-through result lines.
