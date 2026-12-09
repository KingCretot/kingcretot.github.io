# SPEC — Elina's lessons (Lessons 17–33)

> **CHANGE, Dec 9, 2026 (Jonathan): Elina's guide is now MIMI, a girl cat. Bibi the Bat is retired.**
> Elina said on Dec 8 that she does not like Bibi. From Lesson 13 on, every lesson uses Mimi (🐱).
> Wherever this spec says "Bibi", read "Mimi"; wherever it describes bat behavior (flies, cave, upside-down clock,
> Bat School, eats bugs), use the cat rules in `mimi/BRIEF_MIMI.md` instead: she walks, jumps, naps, says meow,
> lives in a house with a garden, goes to Cat School, likes fish and milk, and has a ladybug friend named Dot (Lesson 17).
> French stays feminine ("Mimi s'est trompée"); never write "chatte". CSS classes and ids named `bibi` stay as they are.
> Lessons 23-34 must be written with Mimi. Lessons 5-12 (already taught) still show Bibi and were left as taught.


Elina is a young child. Her lessons are fully bilingual: French sits under every English line until she understands English better. Jonathan shares his screen on Zoom and clicks everything; Elina only talks and never types. Her guide is **Bibi**, a girl bat (French text about Bibi is feminine: "Bibi s'est trompée") who is awake at night and asleep by day, and who treats Elina as "the expert". Read `PLAN.md` first for the seventeen topics and the three stages. This spec says how to build a lesson that cannot be told apart from the existing ones in structure.

Studied closely: Lessons 14, 15 and 16. Skimmed: Lessons 5, 8, 11, 12 and 13. All data shapes below were read from the page code, not guessed.

## 1. Template, and what you may touch

**Copy this file:** `elina/Elina_Lesson14_Animals_Sounds.html`.

Why Lesson 14 and not 15 or 16: Elina's "current design" (Lesson 5 on) always has the same look and the same 17 slides, but the script was written in five slightly different ways. Only one of them is both fully bilingual and cleanly split into "data on top, fixed engine below", and Lesson 14 is the newest lesson built that way.

| Lessons | How the script is laid out | Use as template? |
|---|---|---|
| 5 | recorded voice clips (`audio/l5/*.mp3`) with browser voice as backup | **No.** New lessons must not use sound files. |
| 6–8 | data and code mixed; older CSS | No. |
| 9–11 | data in a separate `window.LESSON` script | No: the Big Talk sentences and the book choices have no French there. |
| **12–14** | **browser-voice block, then one "lesson data" block, then the engine** | **Yes: Lesson 14.** |
| 15–16 | hand-built for one topic each (a number machine in 15; "I can" cards and the certificate in 16), data and code mixed | No, except the certificate block of 16 for the final lesson (section 6). |

Line numbers below are those of Lesson 14.

| Lines | What | Content or fixed? |
|---|---|---|
| 4 | `<meta name="robots" content="noindex, nofollow">` | FIXED. Must stay. |
| 8 | `<title>` | CONTENT (section 7). |
| 1–11 except 8 | doctype, `translate="no"`, charset, viewport, `notranslate`, Google Fonts links | FIXED. |
| 12–177 | CSS | FIXED, byte for byte. (Lessons 15–16 have the same CSS plus 16 extra lines at the end, among them the certificate rules; that longer CSS is for the final lesson only.) |
| 180–187 | `<div id="app">` and the top bar: "🦇 Bibi & Elina", the slide dots, the ⭐ counter with its +1 button, the 🇫🇷 FR button, the 🔊 button | FIXED. |
| 189–453 | the 17 `<section class="slide">` blocks | **Structure FIXED, words CONTENT.** Keep every tag, class, `id`, button and the order of elements; change the text (section 2 lists the text of each slide). |
| 455–457 | Back / Next bar, toast, confetti layer | FIXED. |
| 459–470 | start of the script: the browser-voice block | FIXED. |
| 471–613 | `/* ---------- lesson data ---------- */` | **CONTENT:** every constant in section 3. |
| 615–746 | from `/* ---------- helpers ---------- */` to `})();` — the engine | FIXED, byte for byte. |
| last lines | `<div id="kce-legal" …>` and its small script — the protection notice ("© 2026 KingCretot Experience. All rights reserved. Licensed for KCE students only. Do not copy, share or distribute.") | FIXED. Must stay. |

`ee_validate.py` compares all the fixed parts with Lesson 14 byte for byte, checks that every `id` of the template is still there exactly once, and reads the data block.

The data block is JavaScript, not JSON: single-quoted strings, so every apostrophe inside a single-quoted string is written `\'` (`'What\'s the weather like?'`), or the string is put in double quotes. Small helper functions that build repeated sentences (Lesson 14's `AN()`, `CI()`, `FC()`, `sbOpts()`) may live in the data block; they are yours to keep, change or drop. Texts that go into the page from the data block are inserted as HTML, so `<b>…</b>` works in them and a literal `<` must not appear.

## 2. The 17 slides, in order

Every lesson from 5 to 16 has these 17 slides in this order. The minutes are those of Lessons 12–14, which add up to exactly 45.

| # | Kicker (small label) | What happens | Data it uses | min |
|---|---|---|---|---|
| 1 | `Lesson N · Topic · Episode N` | **Mission.** Bibi's hello bubble sets up tonight's problem; the gold "Today I can…" box; the 40-star challenge; long tutor note. | HTML only | 1 |
| 2 | `Warm-Up · On discute` | Four question cards with 🔊; a tap shows three answer starters; an "ask me back" box. | HTML + `WST` | 3 |
| 3 | `Remember? · Spin the wheel` | Review wheel: six questions from earlier lessons. | `W` | 2 |
| 4 | `Listen · Story time` | **The Bibi story:** five picture panels read by the browser voice. | `S` | 3 |
| 5 | `Did you understand? · Story quiz` | Four questions on the story; she says the answer, Jonathan taps it. | `Q` | 3 |
| 6 | `New words · …` | The picture cards of the lesson, in groups; tap to hear; "Hide the words" for round 2. | `G`, `A` | 3 |
| 7 | `Game · Flash` | A picture for 3 seconds, she says the sentence, then the page shows and reads it. | `A` | 2 |
| 8 | `Build long sentences · Chain challenge` | Sentence chain: she adds one item at a time and re-says the whole chain; 3, 4, 5 items. | `CHAIN`, `CON` | 4 |
| 9 | `… · Sort …` | Sort each card into a box, saying the sentence first. | `SORT`, `A` | 3 |
| 10 | `Think! · Fix Bibi's mistakes` | Find the intruder among five cards, put the other four in order, tell it. Two rounds. | `FIX` | 4 |
| 11 | `True or silly? · Spin` | A two-part sentence spins up; true or silly; she fixes the silly ones. | `TS` | 3 |
| 12 | `Sound spot · …` | One English sound that is hard for French speakers: four minimal pairs, mystery word, tongue twister. | HTML + `SND`, `TWISTER` | 2 |
| 13 | `Game · Picture reveal` | Nine squares hide a picture; fewer squares removed = more points. | `A` | 3 |
| 14 | `Your opinion · Would you rather?` | Choose and say why with "because"; then she asks Jonathan. | `WY` | 3 |
| 15 | `Big talk · …` | Four boxes, one choice each, then all four sentences with no stopping; four funny voices. | `SB`, `VOICE_TOAST` | 3 |
| 16 | `My English Book · Page N` | Three sentence lines; her choices are saved in the browser and read back. | `BOOK`, `BOOK_KEY` | 2 |
| 17 | `Ceremony · Episode N complete` | Bibi's thank-you, stars and medal, four "I can" lines to tick, mini homework in the tutor note. | HTML + `PRAISE` | 1 |

**The words to write in the HTML of each slide** (every English line has its French in a `<span class="fr">…</span>` right after it, inside the same element; inline French uses `class="fr inl"`):

- every slide: kicker, `<span class="mins">N min</span>`, `<h2 class="t">` + French, `<p class="lead">` + French, and the `details.tutor` note (English, for Jonathan);
- slide 1: the Bibi bubble (`div.bibi`, English + French), the goal box (`div.big-goal`: "say … : "model sentence"" + French), the 40-star line (unchanged), and the tutor note in its fixed five parts: **Zoom setup** (unchanged), **Pattern of the day**, **French-speaker traps**, **Fun fact for her**, **Correcting** (never "No."; repeat it back correctly);
- slide 2: the four question cards (emoji + question + French) and the "Your turn" box;
- slide 7: rule card 3 holds the model sentence;
- slide 10: nothing but the tutor note (the rest comes from `FIX`);
- slide 12: the explanation box (`div.tongue`), the four `div.pair` rows, the twister line and its French;
- slide 15: the four voices (`div.lvl`: emoji, name, French); two are always "Whisper" and "Normal", two belong to the topic;
- slide 17: Bibi's closing bubble, four `div.cando` lines ("I can …" + French "Je peux …"), and the mini homework ("tell her mom in French").

## 3. The data block: every constant the engine reads

Field order matters in the arrays. French is always the field right after its English.

```js
var CONFETTI=['🐮','🐷','🐔','⭐','🦇','✨'];            // 6 emoji that rain down
var BOOK_KEY='elina_book_l14';                          // must be elina_book_l<N>: the book page is saved under this name
var PRAISE='Champion of the day! Great job, Elina!';    // spoken when the medal opens
var VOICE_TOAST='Teach Bibi about the animals!';        // shown after a funny voice is picked on slide 15
```

**`G` and `A` — the picture cards (slides 6, 7, 9, 13)**
```js
var G=[{z:'farm',em:'🚜',name:'On the farm',fr:'à la ferme'}, …];          // 2–3 group headings
var A=[{k:'a_cow',e:'🐄',w:'a cow: "moo"',fr:'une vache : « meuh »',
        s:'A cow says moo. It lives on a farm.',sfr:'Une vache fait « meuh ». Elle vit dans une ferme.',
        z:'farm'}, …];                                                       // 15–20 cards
```
`k` unique key; `e` one emoji; `w` / `fr` the short label on the card; `s` / `sfr` the full model sentence (the browser voice reads `s`; flash, reveal and sort show it); `z` the group it belongs to in `G`, and also the box it belongs to on slide 9 unless `ok` says otherwise (below). The emoji is the picture: choose emoji that cannot be confused with each other, because flash and reveal show the emoji alone.

**`WST` — warm-up starters (slide 2)**
```js
var WST={w1:['How are you today?',[["I'm great, thanks!","Ça va super, merci !"],["I'm happy because…","Je suis contente parce que…"],["…","…"]]], w2:[…], w3:[…], w4:[…]};
```
Keys `w1`–`w4` must match `data-st` and `data-a` on the four cards of slide 2. The first string is what the 🔊 reads, so it must be the question on the card. `w1` is "How are you today?" in every lesson.

**`W` — the review wheel (slide 3)**
```js
var W=[['📅','What day is it today? What\'s the weather like?','Quel jour sommes-nous ? Quel temps fait-il ?','Today is … It\'s …','Aujourd\'hui, c\'est … Il fait …'], … ];
```
**Exactly 6** rows `[emoji, question, French, answer starter, French starter]`: the wheel is drawn in six slices. This slide is the plan's recycling: the six questions come from earlier lessons, and at least two of them from each of the two lessons before.

**`S` — the Bibi story (slide 4)** — see section 5.
```js
var S=[['s1','night','🌙 night · la nuit','🦇','Tonight, I fly to a farm. It\'s dark, but I can hear animals!','Cette nuit, je vole jusqu\'à une ferme. …'], … ];
```
Rows `[key, look, time tag, scene emoji, English, French]`. `look` is `'dusk'`, `'night'` or `'day'` (three panel colors in the CSS). Five panels in Lessons 12–16.

**`Q` — story quiz (slide 5)**
```js
var Q=[['q1','What does a cow say in English?','Quel est le cri de la vache en anglais ?',
        [['💬 Quack','coin-coin',0,'No: a duck says quack. A cow says moo!','Non : …'],
         ['💬 Moo','meuh',1,'Yes! …','Oui ! …']]], … ];
```
Rows `[key, question, French, answers]`; each answer is `[label, French, 1 or 0, feedback, French feedback]`. `1` marks the right answer. Questions 1–3 have one right answer and a kind explanation for every wrong one. Question 4 is always her opinion: every answer is marked `1` and the feedback asks for "because".

**`CHAIN`, `CHAIN_UNIT`, `CHAIN_END`, `CON` — sentence chain (slide 8)**
```js
var CHAIN=[{id:'farm',em:'🚜',name:'the farm',namefr:'la ferme',frame:'On the farm,',fr:'À la ferme,',
            pool:[{k:'ch_a_cow',e:'🐄',w:'a cow: "moo"',fr:'une vache : « meuh »',c:'a cow says moo'}, …]}, {…second mode…}];
var CHAIN_UNIT='animals',CHAIN_END='!';
var CON=[['c_first','first','d\'abord'],['c_then','then','ensuite'],['c_next','next','après'],['c_after','after that','puis'],['c_finally','and finally','et enfin']];
```
The page writes `frame` + connector + `c`, connector + `c`, … and Finish puts the fifth connector before the last item: "On the farm, first a cow says moo, then a pig says oink, and finally a duck says quack!" Two modes (the button switches between them), each with at least 5 items so the 5-star level can be reached. `c` is a clause in lower case with no period. `CON` always has five rows; Lesson 14's first / then / next / after that / and finally is exactly the Stage 3 language of the plan.

**`SORT` — sorting (slide 9)**
```js
var SORT={zones:[{id:'farm',cls:'m',em:'🚜',name:'On a farm',fr:'dans une ferme'}, …],   // 2–5 boxes; cls is m, a, e or n (four box colors)
 ok:function(it){return it.ok||[it.z];},
 right:function(it,ok){return '✅ Great sentences!<span class="fr">Super phrases !</span>';},
 wrong:function(it,z){return '🤔 Hmm… … Try again!<span class="fr">… Essaie encore !</span>';},
 doneMsg:'Now ask me: "…"<span class="fr">Maintenant, pose-moi la question : « … »</span>'};
```
Every card of `A` is sorted. A card goes into the box whose `id` equals its `z`. **Each card must fit exactly one box.** If a card truly fits two (Lesson 14: a dog lives in a house or on a farm), list both in an `ok` array on that card and say so in `right()`; never leave a card that a child could rightly put in a box the page refuses. A wrong tap places nothing and shows `wrong()`, which should explain, not just say no. Every box must receive at least one card.

**`FIX` — Fix Bibi's mistakes (slide 10)**
```js
var FIX=[{cards:[{k:'f_mouse',e:'🐭',w:'a mouse',fr:'une souris',s:'a mouse'}, …5 cards…],
  intruder:'f_lion', order:['f_mouse','f_chicken','f_sheep','f_horse'],
  labels:[['Smallest','le plus petit'],['Small','petit'],['Big','grand'],['Biggest','le plus grand']],
  intro:'…', introfr:'…', why:'…', whyfr:'…', belongs:'can live on a farm.', belongsfr:'peut vivre dans une ferme.',
  hint:'…', hintfr:'…', done:'…', donefr:'…', nextBtn:'➡ Round 2: wild animals', back:'⬅ Back to round 1: farm animals'},
 {…round 2…}];
```
**Exactly two rounds**, each with five cards: one intruder and four that go in ONE order. Step 1: she names the intruder and says why. Step 2: she gives the order; the page checks it. Step 3: she tells it all.
- **The order must be the only sensible one** (small to big, first to last, Monday to Thursday). If a second order is truly right, add it as `alts:[[…four keys…]]`.
- The intruder must be wrong for one clear reason a child can say in a sentence; `belongs` finishes the sentence "Hmm, "a sheep" …" when she picks a card that does belong.
- `nextBtn` and `back` are the same two strings in both rounds.
- `s` is what the voice reads when a card is placed (after the slot label).

**`TS` — true or silly (slide 11)**
```js
var TS=[['🐄','A cow','Une vache','💬','says moo.','fait « moo ».',true,'In English, a cow says moo!','En anglais, une vache fait « moo » !'], … ];
```
Rows of nine: `[emoji, subject, French, emoji, rest of the sentence, French, true/false, explanation, French]`. 11–13 rows, about half silly. **Every `true` row is a real fact; the explanation of every silly row gives the real fact.** The same sentence must not appear twice.

**`SND`, `TWISTER` — sound spot (slide 12)**
```js
var SND={fs_eats:'eats',fs_eat:'eat', …};      // 8 words = 4 pairs; keys are the data-a values of the pair buttons in the HTML
var TWISTER='A snake eats, sleeps, and says hiss!';   // read by the button with data-a="snd_twister"
```
In each `div.pair`, the button with `class="th"` is the word that carries the target sound. Every `data-a` in the HTML needs a key here, or the button is silent (`ee_validate.py` checks).

**`WY` — would you rather (slide 14)**
```js
var WY=[['wy1','Would you rather be a lion or an elephant?','Tu préfères être un lion ou un éléphant ?',['🦁','a lion','un lion'],['🐘','an elephant','un éléphant']], … ];   // 5–6 rows
```

**`SB` — big talk (slide 15)**
```js
var SB=[{em:'🚜',lab:'On the farm…',fr:'À la ferme…',opts:[{e:'🐄',w:'cow',wfr:'une vache',s:'A cow says moo. It lives on a farm.',sfr:'Une vache fait « meuh ». …'}, …]}, … ];   // 4 boxes (Lesson 13 alone has 5)
```
A tap shows and reads `s` with `sfr` under it. The fourth box is always the personal one ("My favorite … is…"). This slide is where the plan's stage target and its "stretch sentence" live: make the four `s` lines the length the stage asks for, and say in the lead and the tutor note which box is the stretch.

**`BOOK` — My English Book (slide 16)** — see section 5.
```js
var BOOK=[{id:'b1',lbl:'⭐ My favorite animal is',say:'My favorite animal is',lblfr:'Mon animal préféré, c\'est…',
           opts:[{e:'🐶',w:'the dog',fr:'le chien',said:'the dog.'}, …]}, {id:'b2',…}, {id:'b3',…}];   // exactly 3 lines
```

**What the page does on its own.** The ⭐ **+1** button in the top bar is Jonathan's scoring tool ("every full sentence = ⭐"). The page adds stars itself for a sorted card (1), the intruder (1), a right order (2), a finished chain (1–3), a right true-or-silly answer (1), "She said it!" (1) and "She got it!" (the squares still covering, 1–9). Medals: 🥇 at 40 stars, 🥈 at 25, 🥉 below; these numbers are in the fixed engine. Next is never locked, arrow keys work, the dots jump to any slide, and only the book page is saved.

**Rules that hold for every activity**
- Nothing is typed. There is no text box anywhere and none may be added.
- No timer pressure: the page says "No race", "No timer". The only timed thing is the 3-second flash.
- A wrong tap never says "No": the page says "Hmm…", "Look again!" or "Think again!" and explains. Write feedback in that voice.
- French under everything: every English string in the data has its French partner, and every English line in the HTML has its `span.fr`.

**There is no matching game in this engine.** Elina's brief says she loves matching. The games here are flash, chain, sort, intruder-and-order, true-or-silly and picture reveal; the closest to matching is the sort (card to box). A picture-to-word matching game exists only in another course's engine and in Elina's retired Lessons 1–3. Adding one means new engine code, which a lesson writer must not do; it is flagged in the report for a decision.

## 4. Audio and voice

Lessons 6–16 use **the browser's own text-to-speech** and nothing else. The fixed block at the top of the script keeps a table of key → English text; the engine fills it from the data (`s` of every card, the wheel and quiz questions, the story panels, the chain, the sound-spot words, the twister, `PRAISE`), and every 🔊 button or card tap reads the English aloud in an en-US voice at 0.9 speed. French is never spoken. The 🔊 button in the top bar turns the voice off.

- **No audio files.** Do not add `.mp3` or any other sound file, an `<audio>` tag or `new Audio()`. Lesson 5's recorded clips in `elina/audio/l5/` are the one old exception and must not be copied. No paid voice service.
- Write every English string so a speech engine reads it well: real sentences, no slashes or brackets, no emoji inside a spoken string, numbers as words when she must say them ("twenty-five").
- A button in the HTML is spoken only if its `data-a` key has text. The keys you write by hand are `w1`–`w4` (from `WST`), the eight sound-spot keys (from `SND`) and `snd_twister`.

## 5. Bibi's story and "My English Book"

**The Bibi story (slides 1, 4, 5, 17).** Each lesson is one small adventure of Bibi that needs today's language.
- Slide 1: Bibi speaks to Elina: where she is tonight, what she cannot do or does not know in English, then always the same handover: "You are the expert! Can you help me?" / "C'est toi l'experte ! Tu peux m'aider ?"
- Slide 4: the story in five panels (`S`), three to five short sentences in Bibi's voice ("I"), each built from words of the lesson. Bibi's clock is upside down: she wakes in the evening, flies at night, goes to bed in the morning. The time tag and panel look follow that: `'dusk'` with "🌆 evening · le soir", `'night'` with "🌙 night · la nuit", `'day'` with "☀️ morning · le matin". The last panel hands over to Elina with a question.
- Slide 5: four questions on the story (`Q`), the last one her opinion.
- Slide 17: Bibi closes the story, says what she can do now thanks to Elina, and makes one small joke.
- Bibi's world so far, to stay consistent: she lives in a cave; her friends are Mia, Leo and Sam (Lesson 7), Sam's house is in America (Lesson 9), Doctor Owl (Lesson 10), Snowy the rabbit (Lesson 11); she goes to Bat School (Lesson 15); she eats bugs (Lesson 5). Section 8 lists every story.
- The plan's Lesson 32, "Bibi's Big Adventure", is a retelling lesson: the story of slide 4 becomes the material for the chain (first, then, after that, finally) and for slide 10's ordering round.

**My English Book (slide 16).** Three lines. On each, Elina says her sentence and Jonathan taps the matching choice; it appears after the label, with French under it. "🔊 Read my page" reads the three sentences. The choices are saved in this browser's storage under `BOOK_KEY`, so the page is still there next week on the same computer; the next lesson's warm-up traditionally starts from it (tutor note of slide 2: "If she did My English Book page 13, start by asking…").
- `BOOK_KEY` must be `elina_book_l<N>`. A copied key would overwrite another lesson's page.
- The three lines should depend on each other so that choosing is a small logic check (Lesson 14: the animal, what it says, where it lives must match).
- Kicker: `My English Book · Page N`. Title of the page: her own sentences about the topic ("✍️ My Favorite Animal").

## 6. The completion certificate

It exists in one place: the last slide of `Elina_Lesson16_YearEndCapstone.html`. It is plain HTML and CSS; no script is involved.

```html
  <div class="cert">
    <div class="ttl">Certificate · Certificat</div>
    <div class="nm">Elina</div>
    <div class="sub">English Explorer · 16 lessons of English!<span class="fr">Exploratrice de l'anglais · 16 leçons d'anglais !</span></div>
    <div class="sub" style="margin-top:6px;font-size:14px;">KingCretot Experience · Jonathan &amp; Bibi 🦇</div>
  </div>
```
It sits in the ceremony slide between Bibi's bubble and the stars-and-medal row. Its look comes from four CSS rules (`.cert`, `.cert .ttl`, `.cert .nm`, `.cert .sub`) at the end of the Lesson 15–16 CSS.

**To put it on the final lesson (33):** build Lesson 33 from the Lesson 14 template like any other; replace the whole `<style>` block with the one from Lesson 16 (it is the Lesson 14 CSS plus the extra rules, so nothing else changes); paste the block above into slide 17 in the same position and change "16 lessons" / "16 leçons" to the true count; write the ceremony as Lesson 16 does (kicker `Ceremony · Course complete!`, title "🏆 Congratulations, Expert Elina!" / "Félicitations, experte Elina !"). Check with `ee_validate.py --final`.

**It is not printable as it stands.** The plan calls it a printable certificate. The page has no print button and no print style sheet; printing the browser page would print the whole slide with the top bar and the Back / Next bar. A real print view needs new CSS (and a button), which is outside what a lesson writer may change. Flagged in the report.

**To take it out of Lesson 16** (line numbers of the current file), once the course continues:

| Line | Now | Why it must change |
|---|---|---|
| 460–465 | the `<div class="cert">…</div>` block | the certificate itself |
| 457 | kicker `Ceremony · Course complete!` and `2 min` | → `Ceremony · Episode 16 complete`, `1 min` |
| 458 | "🏆 Congratulations, Expert Elina!" / "Félicitations, experte Elina !" | → the usual "🏅 Thank You, Expert Elina!" / "Merci, experte Elina !" |
| 210 | Bibi: "This is the last lesson of our course, so tonight there is a big party for you!" (+ French "C'est la dernière leçon de notre cours…") | not the last lesson any more |
| 215 | tutor note: "the review and celebration of the whole course (Lessons 1–15)" | fine as a review; drop "of the whole course" if wanted |
| 445–446 | kicker `My English Book · Last page`, title "✍️ My Last Page" / "Ma dernière page" | → `Page 16` and a normal title |
| 450 | tutor note: "Line 3 tells you what she wants to learn next: use it to plan the next course." | the next lessons are already planned |
| 738 | spoken praise: "Congratulations, Elina! You finished the whole course! You are an English explorer!" | → the usual "Champion of the day! Great job, Elina!" |
| 8, 208 | title and kicker "Year-End Celebration" | a naming question only (the lesson is dated January 12); the file name also says `YearEndCapstone` |

The CSS rules can stay in Lesson 16 (unused rules do no harm, and the file then still matches Lesson 15's CSS). On the course page, Lesson 16's card carries `<span class="badge-new">NEWEST</span>` and the theme line "A fun review of everything learned this year."; move the badge to the newest card and reword the theme. Lesson 16's slide minutes add up to 59, and Lesson 15's to 57, against 45 in Lessons 12–14.

## 7. File name, `<title>`, and the course page

- **File name:** `elina/Elina_Lesson<N>_<Name>.html`, for example `elina/Elina_Lesson17_MyPets.html`. No spaces, no accents. (Existing names mix `My_Family_My_House` and `WinterWonderland`; use the newer style without underscores inside the name.) Two files in the folder are redirect stubs, not lessons: `Elina_Lesson7_AutumnShapesSizes.html` and `Elina_Lesson8_Halloween.html`.
- **`<title>`:** `Elina's English — Lesson <N>: <Topic>`, for example `Elina's English — Lesson 17: My Pets`. Write `&amp;` for & in the title.
- **Three numbers that must all be N:** the first kicker (`Lesson N · Topic · Episode N`), the book kicker (`My English Book · Page N`) and the ceremony kicker (`Ceremony · Episode N complete`), plus `BOOK_KEY` (`elina_book_l<N>`).

**Adding the lesson to `elina/index.html`.** Each lesson is one card inside the `<div class="grid">` of its month. Copy this block, in date order:

```html
    <a class="lesson" data-date="2027-01-19" href="Elina_Lesson17_MyPets.html" style="--ac:var(--grape); animation-delay:0.10s">
      <div class="row1">
        <div class="num"><small>LESSON</small>17</div>
        <div class="emoji">🐾</div>
      </div>
      <div class="when">📅 Tue, Jan 19 <span class="fr-d">· mar. 19 janv.</span></div>
      <h3>My Pets</h3>
      <div class="theme-en">One line about the lesson.</div>
      <div class="theme-fr">La même ligne en français.</div>
      <span class="go">Start lesson <span class="arr">&rarr;</span></span>
    </a>
```

- **`data-date`** is the lesson date as `YYYY-MM-DD`. It drives everything below.
- **Date text** is bilingual: English `📅 Tue, Jan 19`, then French in the `fr-d` span, `· mar. 19 janv.` French day abbreviations: lun., mar., mer., jeu., ven., sam., dim. French months: the page already writes sept., oct., nov., déc., janv.; continue with févr., mars, avr., mai, juin. The first of the month is `1er` (existing: `mar. 1er déc.`). A make-up lesson adds `<span class="mk">Make-up lesson · Cours de rattrapage</span>` inside the `when` line.
- **Month grouping:** a new month needs its own header and grid: `<div class="seclabel"><h2>February / Février</h2><span class="line"></span></div>` followed by `<div class="grid"> … </div>`. Headers so far run from September / Septembre to January / Janvier.
- **Card color:** one of `--sky`, `--berry`, `--grape`, `--grass`, `--tangerine`, `--sun`; the existing cards do not follow a strict cycle, so just avoid the color of the card before (Lesson 16 is `--berry`). **`animation-delay`** restarts in every month: 0.02s, 0.06s, 0.10s, 0.14s.
- **`<span class="badge-new">NEWEST</span>`** is the first line inside the `<a>` of Lesson 16's card. Only one card may carry it.
- **Update the header chip** `📚 16 lessons` to the new total.
- **Finished / Next is computed, never typed.** The script at the bottom of the page compares each card's `data-date` with today's date in the viewer's browser: earlier dates get the class `done` and the tag "✓ Finished · Terminé"; the first card dated today or later gets the class `next` and "⭐ Next lesson · Prochaine leçon" (or "⭐ Today · Aujourd'hui" on the day). Cards must therefore sit in date order. Do not edit that script, the CSS, or the protection notice of the course page.
- The dates themselves come from the approved calendar, not from this spec. The existing cards already run to **Tuesday, January 12, 2027 (Lesson 16)**.

## 8. Already used: do not repeat

Lessons 1–4 are in retired designs (not templates). What they taught: **1 Hello, ABC & My Favorites** (greetings, the alphabet, feelings "I am happy / tired / excited / sad", shapes and colors with "I like / I prefer / I do not like", sizes); **2 My Family & My House** (mom, dad, sister, brother, baby, grandma, grandpa, aunt, uncle, cousin; house, bedroom, kitchen, bathroom, living room, door); **3 Numbers & More Colors** (counting, "I like… because…", "I need…", and / but, which is more); **4 More Letters & Sounds**.

**Sentence patterns already taught, lesson by lesson:** 5 "In the morning, I wake up." (daily routine, first / then / next / after that / finally) · 6 "On Monday, it's sunny." · 7 "I am a witch. I have a black hat." · 8 "It's a big orange circle." (size, color, thing) · 9 "I'm thankful for … because …" · 10 "My head hurts. I feel tired." · 11 "It's cold, so I wear a coat." · 12 "In winter, I can build a snowman." · 13 "In Mexico, people eat tamales." · 14 "A cow says moo. It lives on a farm." (third-person -s) · 15 "There are twenty-five pencils." (there is / there are, numbers to 50) · 16 "I can count to fifty: …" (review).

**Sounds already done on the Sound-spot slide** (pick a new one each time): TH (5), AY as in rain (6), long and short OO (7), American R against L (8), short U against A (9), H (10), SH against CH (11), NG (12), J against Y (13), final -S (14), -TEEN against -TY (15); Lesson 16 reviewed TH, short U, SH / CH and -TEEN.

**Against the plan.** Several planned lessons return to ground already covered; each must bring new words and a longer sentence, and can use its review wheel for the old lesson:

| Planned lesson | Already seen in | Watch out for |
|---|---|---|
| 17 My Pets | L14 (16 animals, "Do you have a pet?", dog / cat / hamster) | new pet words (rabbit, fish, turtle, bird…); the new pattern is "I like… but I don't like…" |
| 20 Carnival Costumes — I am wearing… | L7 (costumes: "I am a witch. I have…"), L11 ("I wear a coat") | "I am wearing" is new; do not reuse the L7 costume list |
| 21 My Room — There is a… on / under / next to | L2 (rooms), L15 (there is / there are) | prepositions are new |
| 22 My Friends — She is kind and funny. He can… | L12 ("I can…") | "she / he" + adjectives is new |
| 26 At the Zoo — Can it…? | L14 (lion, monkey, snake, elephant, owl, frog, wolf) | use other zoo animals, or the same animals with new verbs |
| 27 My School Day — When do you…? At eight o'clock | L5 (daily routine) | telling the time is new |
| 30 My Weekend — First…, then…, because… | L5 connectors, L9 "because" | the past tense from L29 is the new part |

The lists below were extracted by script from Lessons 5–16.

### A. Lesson by lesson (current design, Lessons 5–16)

**5. My Day** (`Elina_Lesson5_MyDay.html`)
- Goal box: tell my whole day in English: morning, afternoon, evening, and night! / FR: raconter toute ma journée en anglais : le matin, l'après-midi, le soir et la nuit !
- Bibi story: “🦇 Bibi's Upside-Down Day”: Hi! I'm Bibi. I am a bat. / In the evening, I wake up! / Then I eat breakfast. Yum, bugs! / At night, I fly to the park and play. / In the morning, I go to bed. I sleep all day!
- Words (15): wake up; brush my teeth; get dressed; eat breakfast; go to school; come home; have a snack; do my homework; play outside; eat dinner; watch TV; take a bath; put on my pajamas; read a book; go to bed
- Sort boxes: ☀️ In the morning | 🌤️ In the afternoon | 🌆 In the evening | 🌙 At night
- Sound spot: 👅 The Tongue-Out Sound: TH — pairs: three, tree, think, sink, thank, tank, then, den — twister: Then I brush my teeth three times! 🦷🦷🦷
- Big talk: 📖 Tell Bibi Your Whole Day! · Book page: ✍️ My Sentences About Me · Chain: 🔗 The Sentence Chain
- Wheel (review) questions: What's your name? / What's your favorite color? / Where do you live? / Who is in your family? / How old are you? / What do you like? What don't you like?
- Warm-up questions: 😊 How are you today? / 🥐 What did you eat for breakfast today? / 🎒 How is school this week? / 🎉 What did you do this weekend?
- Story quiz: When does Bibi wake up? / What does Bibi eat for breakfast? / When does Bibi go to bed? / Is Bibi's day like YOUR day? Why?
- Would you rather: Would you rather eat breakfast in bed or at the table? / Would you rather take a bath in the morning or at night? / Would you rather do your homework before dinner or after dinner? / Would you rather wake up early or late? / Would you rather be a bat like Bibi or a girl like you?
- Fix Bibi: cards a_school, a_wake, a_bed, a_breakfast, a_brush (intruder: a_bed) || cards a_bed, a_dinner, a_school, a_bath, a_brush (intruder: a_school)

**6. Weather & Days** (`Elina_Lesson6_Weather_Days.html`)
- Goal box: say the weather for every day of the week: "On Monday, it's sunny." / FR: dire la météo pour chaque jour de la semaine : « On Monday, it's sunny. » (Lundi, il y a du soleil.)
- Bibi story: “🦇 Bibi's Crazy Weather Week”: On Monday, it's sunny and warm. At night, I fly to the park! / On Tuesday, it's rainy. My wings are wet! I stay in my cave. / On Wednesday, it's windy. Whoosh! I can't fly. / On Thursday, it's cloudy. I fly with my friends. / On Friday, it's stormy. Boom! I'm scared. I stay in my cave. / On Saturday, it's snowy and cold. Brrr! I wear my scarf. / On Sunday, it's sunny again. I fly all night. I'm happy!
- Words (18): Monday; Tuesday; Wednesday; Thursday; Friday; Saturday; Sunday; sunny; cloudy; rainy; windy; snowy; stormy; foggy; hot; warm; cool; cold
- Sort boxes: 🎒 I go to school. | 🏡 No school!
- Sound spot: 🌧️ The Rainy-Day Sound: AY — pairs: wait, wet, late, let, pain, pen, gate, get — twister: Rain, rain, go away! Come again another day! ☔
- Big talk: 📺 Elina's Weather Report! · Book page: ✍️ My Sentences About Me · Chain: 🔗 My Crazy Weather Week
- Warm-up questions: 😊 How are you today? / 📖 Read me your English Book page: tell me your day! / 📅 What day is it today? / 🪟 Look out the window. What's the weather like?
- Story quiz: What's the weather like on Tuesday? / Which day is windy? / Why does Bibi stay in her cave on Friday? / When does Bibi wear her scarf? / What is the best day for Bibi? Why?

**7. Halloween** (`Elina_Lesson7_Halloween.html`)
- Goal box: say my costume and what I have: "I am a witch. I have a black hat." / FR: dire mon déguisement et ce que j'ai : « I am a witch. I have a black hat. » (Je suis une sorcière. J'ai un chapeau noir.)
- Bibi story: “🦇 Bibi's Halloween Party”: It's Halloween! Tonight, there's a party in my cave. My friends wear costumes. / My friend Mia says, "I am a witch. I have a black hat and a broom." / My friend Leo says, "I am a ghost. I have a big white sheet. Boo!" / My friend Sam says, "I am a vampire. I have a long black cape." / And me? I am a bat, but tonight, I am a pumpkin! I have an orange costume. / At night, we knock on doors and say, "Trick or treat!" We get candy. Yum!
- Words (25): witch; ghost; vampire; zombie; skeleton; pirate; princess; superhero; black cat; pumpkin; black hat; broom; magic wand; gold crown; mask; sword; lollipop; flashlight; candy basket; Trick or treat!; candy; haunted house; spider web; full moon; owl
- Sort boxes: 🎭 I am a… | 🎒 I have a…
- Sound spot: 👻 The Ghost Sound: Boo or Book? — pairs: pool, pull, fool, full, Luke, look, food, foot — twister: Look! A good ghost on a broom says "Boo!" 👻🧹
- Big talk: 🎭 Elina's Costume Show! · Book page: ✍️ My Sentences About Me · Chain: 🔗 The Costume Chain
- Warm-up questions: 😊 How are you today? / 📖 Read me your English Book page from last time! / 🎃 Do people celebrate Halloween in France? / 🎭 Do you like to dress up? What's your favorite costume?
- Story quiz: Who is the witch? / What does the ghost have? / What is Bibi's costume tonight? / Which sentences are right? / Which costume do you like best? Why?

**8. Autumn Shapes & Sizes** (`Elina_Lesson8_AutumnShapesSizes.html`)
- Goal box: describe things in the English order (size, color, thing): "It's a big orange circle." / FR: décrire des choses dans l'ordre anglais (taille, couleur, chose) : « It's a big orange circle. » (C'est un grand cercle orange.)
- Bibi story: “🦇 Bibi's Autumn Treasure Hunt”: It's autumn. Tonight, I fly to the forest. I'm looking for treasures! / It's a big orange pumpkin. It's round! / It's a small brown leaf. Crunch, crunch! / It's a tiny brown acorn. A squirrel wants it! / It's a small red mushroom with white dots. Don't eat it! / Look up! In the sky, there's a big yellow circle. It's the moon!
- Words (22): tiny; small; big; giant; long; circle; square; triangle; rectangle; star; heart; oval; diamond; pumpkin; red leaf; brown leaf; acorn; apple; mushroom; squirrel; scarf; pear
- Sort boxes: ⚪ circle | 🔺 triangle | ▭ rectangle
- Sound spot: 🐯 The Tiger Sound: R — pairs: rake, lake, rock, lock, right, light, fry, fly — twister: A round red leaf on a big brown rock! 🍁🪨
- Big talk: 🖼️ Describe Bibi's Treasures! · Book page: ✍️ My Sentences About Me · Chain: 🔗 The Treasure Basket Chain
- Warm-up questions: 😊 How are you today? / 📖 Read me your English Book page from last time! / 🌦️ What's the weather like today? / 🍂 Do you like autumn? Why?
- Story quiz: What color is the pumpkin? / Which treasure is tiny? / What is the big yellow circle in the sky? / Which sentence is in the right English order? / Which treasure do you want? Why?

**9. Thanksgiving & Gratitude** (`Elina_Lesson9_Thanksgiving_Gratitude.html`)
- Goal box: say what I'm thankful for and why: "I'm thankful for my family because…" / FR: dire pour quoi je suis reconnaissante et pourquoi : « I'm thankful for my family because… »
- Bibi story: “🦇 Bibi's First Thanksgiving”: Hi! I'm Bibi. This evening, I'm at my friend Sam's house in America. / It's Thanksgiving! On the table, there is turkey, corn, and pumpkin pie. / Sam says: "I'm thankful for my family because they love me." / Then I say: "I'm thankful for my friends because they help me!" Everyone smiles. / Finally, we eat pumpkin pie. I say: "Thank you, Sam!"
- Words (20): my family; my mom; my dad; my grandma; my friends; my teacher; my house; my pet; my toys; my books; turkey; mashed potatoes; corn; bread; salad; pumpkin pie; a big dinner; a parade; football; say thank you
- Sort boxes: 😍 I love it! | 🙂 I like it. | 😝 I don't like it. | 🤔 I want to try it!
- Sound spot: 😮 The Surprise Sound: U (uh) — pairs: cup, cap, fun, fan, bug, bag, cut, cat — twister: My brother loves yummy pumpkin muffins! 🎃🧁
- Big talk: 🙏 Tell Bibi Your Thank-You Speech! · Book page: ✍️ What I'm Thankful For · Chain: 🔗 The Thank-You Chain
- Wheel (review) questions: What time do you go to bed? / Do you like rainy days? Why? / What's your favorite day of the week? Why? / What color are autumn leaves? / Describe a shape: size, color, shape! / Choose a costume! What are you? What do you have?
- Warm-up questions: 😊 How are you today? / 📖 Read me your English Book page from last time! / 👨‍👩‍👧 Who is in your family? / 🌈 What makes you happy?
- Story quiz: Where is Bibi? / What is on the table? / Why is Sam thankful for his family? / What is Bibi thankful for? / What are YOU thankful for? Why?
- Would you rather: Would you rather eat turkey or pizza for a big dinner? / Would you rather watch a parade or watch football? / Would you rather cook the dinner or wash the dishes? / Would you rather say thank you with a card or with a hug? / Would you rather eat pumpkin pie or chocolate cake?

**10. My Body & Feelings** (`Elina_Lesson10_MyBody_Feelings.html`)
- Goal box: say what hurts and how I feel: "My head hurts. I feel tired." / FR: dire où j'ai mal et comment je me sens : « My head hurts. I feel tired. »
- Bibi story: “🦇 Bibi Feels Sick”: In the evening, I wake up. I feel very tired. / Ouch! My head hurts and my ears hurt. / At night, I go to see Doctor Owl. She looks at my ears. / Doctor Owl says, "You are sick. Drink water and sleep!" / In the morning, I go to bed. I sleep all day. / The next evening, I wake up. My head doesn't hurt anymore. I feel happy!
- Words (20): head; eyes; ears; nose; tooth; arm; hand; tummy; leg; foot; angry; scared; surprised; shy; worried; tired; sick; hungry; thirsty; cold
- Sort boxes: 😊 happy | 😢 sad | 😨 scared | 😠 angry
- Sound spot: 🌬️ The Breath Sound: H — pairs: hear, ear, hair, air, heart, art, hand, and — twister: Help! My head hurts and my hand hurts! 🤕✋
- Big talk: 🩺 Doctor Elina: Tell Bibi How You Feel! · Book page: ✍️ How I Feel · Chain: 🔗 The Ouch Chain
- Wheel (review) questions: What's the weather like today? / What day is it today? / Look around you. Find something small and round! / Choose a costume! What are you? What do you have? / What are you thankful for? Why? / Do you like turkey? And pumpkin pie?
- Warm-up questions: 😊 How are you today? / 🛏️ Did you sleep well last night? / ⚽ What sport or game did you play this week? / 🍎 Are you hungry or thirsty right now?
- Story quiz: At the start of the story, how does Bibi feel? / What hurts? / What does Doctor Owl say? / When YOU are sick, what do you want? Why?
- Would you rather: Would you rather have eyes like an owl or ears like a bat? / Would you rather have very long arms or very long legs? / When you are sad, would you rather get a hug or eat ice cream? / When you are tired, would you rather sleep or watch TV? / Would you rather have three eyes or four arms?

**11. Clothes & Weather** (`Elina_Lesson11_Clothes_Weather.html`)
- Goal box: say the weather and what I wear: "It's cold, so I wear a coat." / FR: dire le temps qu'il fait et ce que je porte : « It's cold, so I wear a coat. »
- Bibi story: “🦇 Bibi's Snowy Surprise”: In the evening, I pack my bag. I'm going to the mountains! / I pack shorts, a T-shirt, and sunglasses. I love the sun! / At night, I fly to the mountains. Oh no! It's snowy and very cold! / Brrr! I'm cold! Shorts are not good for the snow. / My friend Snowy the rabbit says: "It's cold, so wear my coat and my scarf!" / It's cold, so I wear a coat and a scarf. Now I'm warm and happy!
- Words (18): a coat; a sweater; a scarf; gloves; boots; a T-shirt; shorts; a dress; flip-flops; sunglasses; a cap; a sun hat; a swimsuit; a shirt; jeans; sneakers; socks; an umbrella
- Sort boxes: ☀️ It's hot | 🥶 It's cold | 🌧️ It's rainy | 🌨️ It's snowy
- Sound spot: 🤫 Shh or Achoo? SH or CH — pairs: shoes, choose, ship, chip, sheep, cheap, wash, watch — twister: She chooses shorts and a shirt! 🩳👕
- Big talk: 🌦️ Dress Bibi for Every Weather! · Book page: ✍️ What I Wear · Chain: 🔗 The Suitcase Chain
- Wheel (review) questions: Describe a shape: size, color, shape! / You are a ghost! What do you have? / Who are you thankful for? Why? / What do you like at a big dinner? What don't you like? / Ouch! What hurts? / How do you feel today? Why?
- Warm-up questions: 😊 How are you today? / 🌤️ What's the weather like today? / 👕 What are you wearing right now? / 🎨 What color clothes do you like?
- Story quiz: Where is Bibi going? / What does Bibi pack? / Why is Bibi cold? / YOU are going to the mountains in winter. What do you pack? Why?
- Would you rather: Would you rather wear only T-shirts or only sweaters all year? / Would you rather wear rain boots or flip-flops every day? / Would you rather wear a dress or jeans? / Would you rather wear a big coat in summer or shorts in winter? / Would you rather live where it's always hot or always cold?

**12. Winter Wonderland** (`Elina_Lesson12_WinterWonderland.html`)
- Goal box: say what I can do in winter: "In winter, I can build a snowman!" / FR: dire ce que je peux faire en hiver : « En hiver, je peux faire un bonhomme de neige ! »
- Bibi story: “🦇 Bibi Wakes Up in Winter”: Many bats sleep all winter. But tonight, I wake up! / I look outside. Everything is white. It's snow! / In the morning, I see a girl. She can build a snowman! / In the afternoon, she can go sledding. Wheee! / In the evening, she drinks hot chocolate by the fire. Elina, what can I do in winter?
- Words (15): build a snowman; go sledding; make a snow angel; catch snowflakes; go skiing; go snowboarding; go ice skating; play ice hockey; go ice fishing; slide like a penguin; drink hot chocolate; sit by the fire; bake cookies; play board games; read under a blanket
- Sort boxes: ❄️ In the snow | 🧊 On the ice | 🏠 Inside
- Sound spot: 🔔 The Bell Sound: NG — pairs: wing, win, fang, fan, rang, ran, sung, sun — twister: We sing a song while skating and sledding! 🎶⛸️🛷
- Big talk: 📖 Tell Bibi About Your Winter! · Book page: ✍️ My Winter Sentences · Chain: 🔗 The Winter Chain
- Wheel (review) questions: What day is tomorrow? / What's your favorite weather? Why? / Find something square in your room. Describe it! / Describe a jack-o'-lantern! / When do you feel worried? Why? / It's cold! What do you wear?
- Warm-up questions: 😊 How are you today? / 🏔️ Is there snow where you live? / ❄️ Do you like winter? Why? / 🧥 What do you wear when it's cold?
- Story quiz: What do many bats do in winter? / What can the girl do in the morning? / Where does she drink hot chocolate? / Would YOU like to play in the snow with Bibi? Why?
- Would you rather: Would you rather build a snowman or have a snowball fight? / Would you rather go skiing or go ice skating? / Would you rather drink hot chocolate or eat cookies? / Would you rather live in an igloo or in a tree house? / Would you rather sleep all winter like Bibi or play in the snow? / Would you rather be a penguin or a polar bear?
- Fix Bibi: cards put on my coat, go outside, roll a big snowball, add a carrot nose, go to the beach (intruder: f_beach) || cards put on my gloves, walk up the hill, sit on my sled, slide down the hill, plant flowers (intruder: f_flowers)

**13. Holiday Traditions Around the World** (`Elina_Lesson13_HolidayTraditions.html`)
- Goal box: say what people do for holidays around the world: "In Mexico, people eat tamales." / FR: dire ce que les gens font pour les fêtes dans le monde : « Au Mexique, les gens mangent des tamales. »
- Bibi story: “🦇 Bibi's Trip Around the World”: I'm Bibi. I can fly very far! Now I fly around the world to see how people celebrate. / Stop 1: Mexico. People break a piñata. Candy for everyone! / Stop 2: India. For Diwali, people light little lamps. So pretty at night! / Stop 3: China. For the New Year, children get red envelopes with money inside! / Last stop: France! Elina, you are the expert. What do people do in France?
- Words (15): eat tamales; break a piñata; make sugar skulls; light little lamps; draw colorful patterns; share sweets for Diwali; give red envelopes; watch a dragon dance; eat dumplings; watch a parade on Thanksgiving; hang stockings; give Valentine's cards to the class; eat a galette des rois; stick paper fish on backs; eat chocolate bells
- Sort boxes: 🇲🇽 Mexico | 🇮🇳 India | 🇨🇳 China | 🇺🇸 the USA | 🇫🇷 France
- Sound spot: 🦘 Jump or Yes? J or Y — pairs: jet, yet, jam, yam, joke, yolk, jello, yellow — twister: Yes! We jump for joy for the New Year! 🎉
- Big talk: 📖 Be Bibi's Tour Guide! · Book page: ✍️ My Holiday Sentences · Chain: 🔗 My Family's Holiday Chain
- Wheel (review) questions: Look outside! Is it sunny or cloudy? / Choose a Halloween costume for me! What am I? / Say thank you to someone in your family. Why? / You are sick! What hurts? How do you feel? / It's rainy! What do you wear? / What can you do in winter?
- Warm-up questions: 😊 How are you today? / 🎉 What's your favorite holiday? Why? / 🍰 What do you eat at a big family party? / 👵 Who do you see on holidays?
- Story quiz: Where do people break a piñata? / What do people light for Diwali in India? / What is inside the red envelopes in China? / Which country would YOU like to visit with Bibi? Why?
- Would you rather: Would you rather break a piñata or get a red envelope? / Would you rather eat tamales or eat dumplings? / Would you rather light lamps for Diwali or watch a dragon dance? / Would you rather open your presents in the morning or in the evening? / Would you rather celebrate at home or in another country? / Would you rather find the charm in the king cake or make a sugar skull?
- Fix Bibi: cards leave cookies and milk for Santa, go to bed, wake up early, open presents, light lamps for Diwali (intruder: f_diwali) || cards clean the house, hang red lanterns, eat a big family dinner, watch fireworks at midnight, eat a galette des rois (intruder: f_galette)

**14. Animals & Their Sounds** (`Elina_Lesson14_Animals_Sounds.html`)
- Goal box: say what an animal says and where it lives: "A cow says moo. It lives on a farm." / FR: dire le cri d'un animal et où il vit : « Une vache fait meuh. Elle vit dans une ferme. »
- Bibi story: “🦇 Bibi's Night at the Farm”: Tonight, I fly to a farm. It's dark, but I can hear animals! / Moo! A cow says moo. It lives on the farm. / Hoo-hoo! An owl says hoo-hoo. It lives in the forest, next to the farm. / In the morning: cock-a-doodle-doo! The rooster wakes up the farm. But it's my bedtime! / Now I know the cow, the owl, and the rooster. Elina, what do the other animals say?
- Words (16): a cow: "moo"; a pig: "oink"; a sheep: "baa"; a horse: "neigh"; a chicken: "cluck"; a rooster: "cock-a-doodle-doo"; a duck: "quack"; a dog: "woof"; a cat: "meow"; a hamster: "squeak"; a lion: "roar"; a monkey: "ooh-ooh-ah-ah"; a snake: "hiss"; an owl: "hoo-hoo"; a wolf: "awoo"; a frog: "ribbit"
- Sort boxes: 🚜 On a farm | 🏠 In a house | 🌍 In the wild
- Sound spot: 🐍 Don't Forget the -S! — pairs: eats, eat, sleeps, sleep, lives, live, says, say — twister: A snake eats, sleeps, and says hiss! 🐍
- Big talk: 📖 Teach Bibi About the Animals! · Book page: ✍️ My Favorite Animal · Chain: 🔗 The Animal Concert
- Wheel (review) questions: What day is it today? What's the weather like? / What are you thankful for? / Oh no! What hurts? How do you feel? / It's cold! What do you wear? / What can you do in winter? / What do people do in Mexico? In China?
- Warm-up questions: 😊 How are you today? / 🐶 Do you have a pet? / 🦁 What's your favorite animal? Why? / 🏡 What animals can you see near your house?
- Story quiz: What does a cow say in English? / In the story, where does the owl live? / Who says cock-a-doodle-doo in the morning? / Would YOU like to live on a farm? Why?
- Would you rather: Would you rather be a lion or an elephant? / Would you rather have a dog or a cat? / Would you rather have a hamster or a horse? / Would you rather fly like an owl or swim like a frog? / Would you rather ride an elephant or swim with a whale? / Would you rather sleep all day like Bibi or wake up with the rooster?
- Fix Bibi: cards a mouse, a chicken, a sheep, a horse, a lion (intruder: f_lion) || cards a frog, a monkey, a lion, an elephant, a cow (intruder: f_cow)

**15. Counting to 50** (`Elina_Lesson15_CountingTo50.html`)
- Goal box: count to fifty and say how many: "There are twenty-five pencils!" / FR: compter jusqu'à cinquante et dire combien il y en a : « There are twenty-five pencils! » (Il y a vingt-cinq crayons !)
- Bibi story: “🦇 Bibi Counts at Bat School”: Hi! I'm Bibi. In the evening, I go to Bat School. / My teacher says: “Count the pencils, Bibi!” There are twenty-five pencils. / Then I count the books. There are forty books! / There is one teacher, and there are fifty bats in my school. Wow! / In the morning, I go to bed. I count sheep: one, two, three… zzz!
- Words (19): ten; twenty; thirty; forty; fifty; twenty-one; twenty-five; thirty-three; thirty-eight; forty-six; forty-nine; pencils; books; cookies; balloons; stars; apples; chairs; flowers
- Sort boxes: 🚫 There are no… | 1️⃣ There is one… | 🔢 There are a few (2–10) | 🤩 There are lots! (11–50)
- Sound spot: 👂 ThirTEEN or THIRty? — pairs: 13 · thirteen, 30 · thirty, 14 · fourteen, 40 · forty, 15 · fifteen, 50 · fifty — twister: Thirteen bats and thirty cats! 🦇🐱
- Big talk: 📖 Tell Bibi: How Many? · Book page: ✍️ My Number Sentences · Chain: 🔗 The Counting Chain
- Wheel (review) questions: What do you do in the morning? / What's the weather like today? / Pick a Halloween costume! What are you? What do you have? / How do you feel today? Why? / It's cold outside. What do you wear? / What does a cow say? Where does it live?
- Warm-up questions: 😊 How are you today? / 🎂 How old are you? / 👨‍👩‍👧 How many people are there in your family? / 🎉 What did you do this weekend?
- Story quiz: How many pencils are there? / How many books are there? / How many teachers are there? / Would you like to go to Bat School? Why?
- Would you rather: Would you rather have fifty cookies or fifty balloons? / Would you rather count to fifty in English or in French? / Would you rather have twenty dogs or one horse? / Would you rather be in a class with fifty kids or with five kids? / Would you rather live in a house with forty rooms or with four rooms?
- Fix Bibi: cards 10, 20, 15, 30, 40 (intruder: 15) || cards 25, 33, 30, 35, 40 (intruder: 33)

**16. Year-End Celebration** (`Elina_Lesson16_YearEndCapstone.html`)
- Goal box: say what I learned with "I can…" sentences, and give an example for each: "I can count to fifty: ten, twenty, thirty…" / FR: dire ce que j'ai appris avec des phrases « I can… » (je sais…), et donner un exemple pour chacune : « Je sais compter jusqu'à cinquante : dix, vingt, trente… »
- Bibi story: “🦇 Bibi's Memory Box”: Hi Elina! It's Bibi. Tonight there is a big party for you! / Look! I have a memory box. There are five things in it. / There is a pumpkin for Halloween and a snowman for winter. / There is a cow, a coat, and a card with the number fifty! / In the morning, I'm tired, but I'm happy. You can say so much in English now!
- Words (15): I can say hello and my name; I can spell my name; I can talk about my family; I can count to fifty; I can name colors and shapes; I can tell my day; I can talk about the weather; I can say what I wear; I can say how I feel; I can talk about winter; I can talk about Halloween; I can say what I'm thankful for; I can talk about traditions around the world; I can talk about animals; I can say why with “because”
- Sort boxes: 🌦️ Weather & clothes | 😊 My body & feelings | 🐾 Animals | 🎉 Holidays
- Sound spot: 👂 The Big Sound Review! — pairs: three, tree, cup, cap, ship, chip, 13 · thirteen, 30 · thirty — twister: Three pups share thirteen chips! 🐶
- Big talk: 🎤 My Big English Speech! · Book page: ✍️ My Last Page · Chain: 🔗 The "I Can" Chain
- Wheel (review) questions: What's your name? Can you spell it? / Who is in your family? / What do you do in the morning? / What's the weather like today? / What are you thankful for? Why? / Count by tens to fifty!
- Warm-up questions: 😊 How are you today? / ⭐ What was your favorite lesson? Why? / 💪 What is easy in English for you? What is hard? / 🎉 What did you do this weekend?
- Story quiz: When is Bibi's party? / How many things are in the memory box? / Which thing is for winter? / What is your favorite thing in Bibi's box? Why?
- Would you rather: Would you rather have Halloween or Thanksgiving two times a year? / Would you rather have winter all year or summer all year? / Would you rather be a cow or a duck for one day? / Would you rather count to fifty or say the ABC? / Would you rather learn more English or teach Bibi French?
- Fix Bibi: cards Monday, Tuesday, sunny, Wednesday, Thursday (intruder: sun) || cards The chick grows up., A mother hen lays an egg., A cow gives milk., A little chick comes out., The egg cracks. (intruder: cow)

### B. True-or-silly sentences already used (T = true fact, S = silly)

- **L5:** not listed here (older script layout); open the file's “true or silly” block before reusing a fact on this topic.
- **L6:** not listed here (older script layout); open the file's “true or silly” block before reusing a fact on this topic.
- **L7:** not listed here (older script layout); open the file's “true or silly” block before reusing a fact on this topic.
- **L8:** not listed here (older script layout); open the file's “true or silly” block before reusing a fact on this topic.
- **L9:**
  - [T] A turkey is a bird. — Yes! A turkey is a big bird.
  - [T] Thanksgiving is a big holiday in the USA. — True! In the USA, families eat a big dinner together.
  - [T] Pumpkin pie is a dessert. — True! You eat pumpkin pie at the end of the dinner.
  - [T] On Thanksgiving, there is a big parade in New York. — True! There are giant balloons in the parade!
  - [S] A turkey says "Moo!" — Silly! A cow says "moo." A turkey says "gobble, gobble!"
  - [S] On Thanksgiving, kids say "Trick or treat!" — Silly! "Trick or treat" is for Halloween. On Thanksgiving, we say "Thank you!"
  - [S] Pumpkin pie is blue. — Silly! Pumpkin pie is orange.
  - [S] When you get a present, you say "Go away!" — Silly! You say "Thank you!"
- **L10:**
  - [T] You see with your eyes. — True! You see with your eyes.
  - [T] You hear with your ears. — True! You hear music with your ears.
  - [T] One hand has five fingers. — True! Count them with your thumb: one, two, three, four, five!
  - [T] You have two eyes and one nose. — True! Two eyes and one nose. Touch them!
  - [S] You hear with your nose. — Silly! You smell with your nose. You hear with your ears.
  - [S] You taste food with your ears. — Silly! You taste food with your mouth and your tongue.
  - [S] A person has eight arms. — Silly! A person has two arms. An octopus has eight!
  - [S] When you are sick, you go to a big party. — Silly! When you are sick, you rest and drink water.
- **L11:**
  - [T] Snow is cold. — True! Snow is cold. Brrr!
  - [T] On a sunny day, you can wear sunglasses. — True! Sunglasses protect your eyes from the sun.
  - [T] You wear gloves on your hands. — True! Gloves keep your hands warm.
  - [T] An umbrella keeps you dry in the rain. — True! No rain on your head!
  - [S] It's hot, so I wear a big coat. — Silly! It's hot, so I wear a T-shirt and shorts!
  - [S] You wear boots on your head. — Silly! You wear boots on your feet.
  - [S] It's snowy, so I wear a swimsuit. — Silly! It's snowy, so I wear a coat, a scarf, and gloves.
  - [S] You wear a scarf on your feet. — Silly! You wear a scarf around your neck.
- **L12:**
  - [T] In winter, you can build a snowman with snow. — Snow is perfect for a snowman!
  - [S] You can make a snowball with sand. — A snowball is made with snow, not sand!
  - [S] Penguins can fly. — Penguins can't fly, but they can swim very well!
  - [T] Polar bears can swim. — Polar bears are great swimmers!
  - [T] Ice is frozen water. — When water gets very cold, it becomes ice!
  - [S] Hot chocolate is green. — Hot chocolate is brown!
  - [S] A snowman can eat cookies. — A snowman can't eat. It's made of snow!
  - [T] Snow melts in the sun. — When it's warm, snow becomes water.
  - [T] Many bats sleep all winter. — They sleep until spring. It's called hibernation!
  - [S] You can go sledding on a hot, sunny beach. — You go sledding on a snowy hill, not on a hot beach!
  - [T] You can ice skate at an ice rink. — That's what an ice rink is for!
- **L13:**
  - [T] In Japan, many families eat fried chicken at Christmas. — It's really true! It's a famous tradition in Japan.
  - [S] In Mexico, people fill piñatas with rocks. — Piñatas are full of candy, not rocks!
  - [T] In India, people light lamps for Diwali. — Diwali is the festival of lights!
  - [S] In China, the lucky New Year color is green. — The lucky color is red!
  - [T] For Hanukkah, Jewish families light candles for eight nights. — Hanukkah lasts eight nights, and families light one more candle each night.
  - [T] In France, the person who finds the charm in the king cake wears a crown. — Yes! She or he is the king or queen!
  - [T] In Spain, people eat twelve grapes at midnight for the New Year. — It's true! One grape for each of the twelve bells at midnight.
  - [S] In the stories, Santa Claus lives at the beach. — In the stories, Santa lives at the North Pole!
  - [T] In France, people stick paper fish on friends' backs for April Fools' Day. — Poisson d'avril! In English, it's "April Fools' Day".
  - [T] In China, people watch a dragon dance for the New Year. — The dragon dance brings good luck!
  - [S] In India, people carve pumpkins for Diwali. — For Diwali, people light lamps. Pumpkins are for Halloween!
  - [T] In Mexico, people eat tamales. — Tamales are made with corn. Yum!
- **L14:**
  - [T] A cow says moo. — In English, a cow says moo!
  - [S] A duck says woof. — A dog says woof. A duck says quack!
  - [S] A lion lives on a farm. — A lion lives on the savanna, in Africa.
  - [T] A chicken lays eggs. — Yes! We eat chicken eggs for breakfast.
  - [S] A snake has four legs. — A snake has no legs!
  - [T] An elephant has a long trunk. — Its long nose is called a trunk!
  - [S] A whale is a fish. — A whale lives in the sea, but it isn't a fish. It's a mammal, like you!
  - [T] In English, a rooster says cock-a-doodle-doo. — And in French, it says cocorico!
  - [T] An owl is awake at night. — Owls hunt at night, like Bibi!
  - [T] A cow gives milk. — Yes! And with cow's milk, we make cheese and yogurt.
  - [S] A frog has feathers. — Birds have feathers. A frog has smooth, wet skin!
  - [S] A bat is a bird. — A bat can fly, but it isn't a bird. It's a mammal, like Bibi!
  - [T] A cat says meow. — Meow! Almost like "miaou" in French.
- **L15:**
  - [T] On the French flag, there are three colors. — Blue, white, and red: three colors!
  - [S] In the English alphabet, there are fifty letters. — There are twenty-six letters in the English alphabet.
  - [T] An ant has six legs. — Yes! An ant has six legs, like all insects.
  - [T] In the USA, there are fifty states. — The USA has fifty states.
  - [S] On one hand, there are ten fingers. — On one hand, there are five fingers. On two hands, there are ten!
  - [T] In one day, there are twenty-four hours. — Yes! A day has twenty-four hours.
  - [T] A dog has four legs. — Yes, a dog has four legs.
  - [T] In a year, there are twelve months. — January to December: twelve months!
  - [S] A bird has four legs. — A bird has two legs.
  - [T] On the field, a soccer team has eleven players. — Yes! Eleven players for each team on the field.
  - [T] On the US flag, there are fifty stars. — Yes! One star for each state: fifty stars!
  - [S] A bike has three wheels. — A bike has two wheels.
- **L16:**
  - [T] In autumn, many leaves turn red, orange, and yellow. — Yes! Then they fall from the trees.
  - [S] A duck says woof. — A duck says quack. A dog says woof!
  - [T] In a week, there are seven days. — Monday to Sunday: seven days!
  - [S] Snow is hot. — Snow is cold!
  - [T] On Thanksgiving, many American families eat turkey. — Yes! Turkey is the famous Thanksgiving dinner.
  - [T] A triangle has three sides. — Yes! Tri = three.
  - [S] Thirty is bigger than forty. — Forty is bigger than thirty.
  - [S] When it's hot, I wear a big coat. — When it's cold, I wear a big coat. When it's hot, I wear shorts!
  - [T] Bats sleep in the day. — Yes! Bats sleep in the day and fly at night, like Bibi.
  - [T] A spider has eight legs. — Yes, a spider has eight legs!
  - [T] In Mexico, people eat tamales. — Yes! Tamales are a famous food in Mexico.
  - [T] Red and yellow make orange. — Yes! Mix red and yellow, and you get orange.
## 9. Running time and pacing

- The lesson is **45 minutes**. In Lessons 12–14 the slide minutes add up to exactly 45 (1 + 3 + 2 + 3 + 3 + 3 + 2 + 4 + 3 + 4 + 3 + 2 + 3 + 3 + 3 + 2 + 1); use those numbers. Lessons 9–11 add up to 46. Lessons 5–8 add up to 56, Lesson 15 to 57 and Lesson 16 to 59, although their own tutor notes say "≈45 min"; do not copy their minutes. `ee_validate.py` fails a new lesson whose total is outside 43–47.
- No slide is longer than 4 minutes. The pace is a change of activity every 2–3 minutes, which is what holds a young child on Zoom.
- The arc inside a lesson: talk about herself (2) → remember (3) → listen and understand (4–5) → new words (6–7) → build a long sentence (8) → think (9–11) → pronounce (12) → play (13) → give an opinion (14) → say it all without stopping (15) → keep it (16) → celebrate (17).
- The star goal is 40 for gold in every lesson. The page's own buttons give a good share of them (in Lesson 14: 16 sorted cards, 6 for the two Fix rounds, up to 3 per chain, 1 per right true-or-silly answer, up to 9 per picture reveal); the rest come from Jonathan's +1.
- The plan's stage targets: Stage 1 (5–6 words joined with and / but) fits the chain and the Big Talk boxes as they are. Stage 2 (a question and a full-sentence answer) fits the warm-up "ask me back", the wheel and the sort's closing line ("Now ask me: …"). Stage 3 (2–3 linked sentences with because / first / then) fits the chain connectors, the ordering round of slide 10 and the Big Talk. No new slide is needed for any of them.

## 10. Before you hand a lesson in

```
python3 /home/claude/work/ee/ee_validate.py elina/Elina_Lesson<N>_<Name>.html          # add --final for Lesson 33
NODE_PATH=$(npm root -g) node /home/claude/work/ee/ee_test.js elina/Elina_Lesson<N>_<Name>.html
```

`ee_validate.py` checks the fixed blocks byte for byte, the noindex tag, the protection notice, the word "session", the British-spelling list, typing fields, audio files, the 17 slides and their minutes, every data constant, that every 🔊 key has text, other students' names and the certificate rule. `ee_test.js` opens the page at 1280×800 and 390×844, plays every slide with the right answers taken from the data, and fails on any console error, failed request, sideways overflow or unreachable last slide. Both must print `OK`. Then run the lesson once in the browser with the sound on: the scripts cannot hear whether the voice reads a sentence well, judge whether a fact is true, or tell whether a second order would also be right on slide 10.

House rules from the approved plan, in one place: American English; the word "lesson", never "session"; never name another student; no medical or learning history; no holiday wording or dates in Bibi's hello and goodbye; facts true and checkable, no invented statistics; no audio files and no paid voice, only the browser voice the template already has; French under everything, typed the way the existing lessons type it (accents, « guillemets » with a space inside, a space before ! ? : and straight apostrophes); the completion certificate only on Lesson 33.
