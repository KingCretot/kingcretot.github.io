# Independent review findings: Bristol Lessons 25–30 (apply all except B1)

Paths are JSON paths inside `/home/claude/bb-src/_build/building-blocks/data/bristol_LNN.json`.
`slides[10].sets[a][b]` = after-class Show What You Know, set a, question b.

## B1. DO NOT FIX YET (waiting on Jonathan): River is "he" in Lessons 25–27 and "she" in 29–30. Leave every River/Cam pronoun exactly as it is.

## B2. "The kids" implies a sibling (rule: no sister)
- L26 `slides[4].items[2].q` "Grandma tells it: The kids are loud today. I like it. This home is full of fun." (and `choices[0–2]`, `no[1]`). Fix: "Bristol and Jade are loud today…"; choices "She thinks the girls must go home / are too loud / She likes a home full of fun."
- L26 `slides[10].sets[0][5].q` "Grandpa tells it: The kids want to play a game." and `no[1]`. Fix: "Bristol wants to play a game." / "Bristol wants the game."
- L27 `practice.questions[2].q` "Cam tells it: The kids went to the lake. I had to stay home." Fix: "Mom and Dad went to the lake."
- L25 `practice.questions[3].q` "The kids made a fort", L27 `practice.questions[5]` "The kids tell it". Use "Two friends".

## B3. Check item repeats a class question
- L29 `slides[10].sets[1][6].q` "Dad made eggs for us, ____ Mom made the toast." repeats `teach.slides[3].items[2].q`. Fix: "Mom cut the grass, ____ Dad fed the dogs." (answer and).

## B4. Typed and/but/so items keyed "so" where "and" also makes a correct sentence
- L28 `practice.questions[11]` "I was cold, ____ I got my coat."
- L29 `slides[10].sets[0][6]` "It was hot, ____ we went to the pool."; `slides[10].sets[2][5]` "The cake was hot, ____ we let it cool."; `practice.questions[7]` "I asked for help, ____ Grandpa came."
- L30 `slides[10].sets[2][5]` "The deck was wet, ____ Nate slipped."; `practice.questions[8]` "Kate forgot to feed her fish, ____ it looked weak."
- Fix: change each stem to ask "Which word shows <b>why</b> it happened? Type and, but or so." and set the wrong-answer feedback to "And can work, but one word shows why. Which one?"

## MINOR: answers and feedback
- L29 `slides[6].items[2].answers`: add "different".
- L30 `slides[10].sets[2][2]` "Rules keep us ____." (safe): that lesson was never taught; the other two sets finish lessons she has seen. Make it parallel (a taught lesson such as "Take your ____ and do a good job." → time, if not already used in another set; otherwise another taught one) or make it multiple choice.
- L30 `practice.questions[2].answers` (food, care, feeding): add "feed", "to eat".
- L30 `slides[4].items[1].q` "Which one makes sense?": choice 2 fails on the comma, not sense. Stem: "Which one is right?".
- L25 `slides[10].sets[2][2].hint` "Look at the end of each sentence." Fix: "Look for us, me or my."
- L30 `slides[3].items[3].q` "Not fast. The next time, Bristol went ____." Fix: "The old truck is not fast. It is ____."

## MINOR: check sets
- L28 `slides[10].sets[0][5].a`, `sets[1][5].a`, `sets[2][5].a` are all 0. Reorder choices in one or two so the positions differ (keep keys correct).
- L28 check items reuse the lesson's own sort cards: `sets[0][0]` "kindness", `sets[1][0]` "Keep trying, and you will get it.", `sets[2][0]` "helping"; `practice.questions[5]` "friends" repeats `slides[7].items[4]`. Swap to fresh ones, e.g. "caring", "Look before you cross.", "teamwork".
- L29 `slides[10].sets[2][0–1]` "The Flat Cake" is nearly the same story as L28 `practice.questions[2–4]` "Wait for the Cake". Write a different short story for L29.
- L27 `packet.pages[0][1].items[0–1]` are identical to `practice.questions[3–4]`. Change the packet items.
- L28 `packet.pages[1][1].items[0]` "Cam was wet. I got a towel. [so]" is answered in L29 class (`teach.slides[3].items[0]`) the day before she does that page. Change the packet pair.

## MINOR: reading level in texts she reads ALONE (replace with simple decodable words; keep answers/keys consistent)
- L25: `packet.pages[1][0].items[2]` "puddle".
- L27: `slides[10].sets[0][3]` "sigh"; `sets[1][1]` "laughs".
- L28: `slides[6]` "bowl"; `sets[1][2–3]` "tripped", "school"; packet "towel".
- L29: "whistle" (`slides[6].items[2]`, `sets[1][4].choices[2]`, `packet.pages[1][0].items[2]`); `sets[1][0–1]` "scared", "breath" (10-word sentence); `sets[1][2–4]` "drew", "driveway"; `sets[2][0–1]` "opened", "oven"; `practice.questions[0–1]` "puzzle", "edge"; `practice.questions[11]` "inch", "year"; packet "tower", "third", "juice".
- L30: `sets[2][0–2]` "scraped", "knee"; `sets[0][3–4]` "He kept his eye on the ball and swung one more time." (too long; "eye", "swung"); `slides[8]` "bread", "timer"; `practice.questions[0–2]` "weak", "forgot"; the stem "Which one is the best lesson for The Ball Game: a whole sentence for all of us?" (`sets[*][4]`, `practice.questions[4]`, `slides[6].items[2]`) → "Pick the best lesson."

## MINOR: spelling and grammar teaching
- L28 `teach.slides[2].tip` "oa goes in the middle. ow goes at the end." → "In these six words, oa is in the middle and ow is at the end." Her own texts that week must not break it: rename The Blue Bowl to The Blue Cup (L28 `slides[6]`; L29 `slides[5].items[0].choices[2]`, `slides[6].items[1]`); avoid "own" (L28 `sets[2][4–5]`), towel→rag, tower→stack, board→bike (L29 `packet.pages[1][0].items[0]`, L30 `practice.questions[3–5]`), and avoid crowd/down where easy.
- road / rode: L28 `slides[5].visual.text` "She fell on the road… Rose rode all the way home.", `slides[5].items[2].why`, `slides[10].sets[0][7].q` "We rode in a ____". Fix: "Rose biked all the way home", "We went out in a ____". Also add an on-screen step in L28 `teach.slides[2]` if the slide type allows: "road: a car goes on it. (Not rode, as in she rode a bike.)"
- L25 `slides[5].items[0].q` "I wait and it slides off." (no comma) → "I wait. It slides off."
- L25: add one teacher note that a character who tells the story is later called a narrator too.
- Topic size: L28 says a topic is "one word"; L30 `teach.slides[8].prompts[0]` says "one or two words". Align to "one or two words" in L28.

## MINOR: consistency
- `teacher.objective` L25–27 end "Unit: Who Is Telling the Story? Day N" → "Week 9 Day 1/2/3" in the same form L28–30 use for Week 10.
- L28 `teach.slides[0].notes.say` and `teacher.plan[0].do` "Last week…" → "In the last three lessons…".
- L27 `teacher.notes` says to start L28 with "the sticky note switch on a new strip" if under 85; L28 `teach.slides[6].notes.do` says "one short story on the whiteboard". Align both to the whiteboard story.
- L25 `teach.slides[5].notes.do` uses "the price tags from Lesson 24" but `teacher.materials` does not list them. Add to materials.
- L27 `teacher.materials[2]` and L26 `tasks[5]` have her bring the card envelope; no L27 slide uses it. Remove the envelope from both.
- L28 `tasks[6]` "Keep your card envelope and your book next to you." → also name paper and a pencil.
- L28 `packet.pages[1][0].items[0].words` has five words; add "slow".
- L28 `packet.pages[1][2]` (item 15) asks about The Toy Boat from memory five days later. Print two lines of the story with it, or move it to page 1 (packet must still be exactly 2 pages).
- "can not" → "cannot" everywhere in L26–27 (13 places). "post card" → "postcard" (L26 `slides[7]`). "mail man" → "mail carrier" (L26, 7 places).
- Characters: L27 `teach.slides[12]` uses "Mrs. Lane" and her dog Jake: make it a neighbor of the family is fine, but say "our neighbor Mrs. Lane". L28–30 solo stories use nine invented children: cut the cast to four friends (Jade, Mia, June, Kate) and say once per lesson that they are Bristol's friends; rename the other children to one of those four or to family members where it reads naturally.
