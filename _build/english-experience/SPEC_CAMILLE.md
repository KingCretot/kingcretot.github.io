# SPEC — Camille's lessons (Lessons 18–29)

Camille is 10. Jonathan shares his screen on Zoom and clicks everything; Camille only talks. Read `PLAN.md` first for the twelve topics and the three stages. This spec says how to build a lesson that cannot be told apart from Lessons 6–17 in structure.

Studied closely: Lessons 15, 16 and 17. Skimmed: Lessons 5, 7, 9 and 14. All data shapes below were read from the engine code, not guessed.

## 1. Template, and what you may touch

**Copy this file:** `camille/Camille_Lesson17_FeelingsAndEmotions.html` (the newest lesson). Save the copy under the new name (section 7) and change exactly two lines:

| Line | What | Content or fixed? |
|---|---|---|
| 4 | `<meta name="robots" content="noindex, nofollow">` | FIXED. Must stay. |
| 8 | `<title>…</title>` | CONTENT (pattern in section 7). |
| 1–11 except 8 | doctype, charset, viewport, `notranslate`, Google Fonts links | FIXED. |
| 12 to `</style>` | the whole CSS block | FIXED, byte for byte. |
| `<body …>` to the line before `<script>` | confetti canvas, toast, KingCretot masthead and color band, star HUD, Name / Date / Lesson strip, progress bar, empty `<div id="slides">`, Back / dots / Next, footer with the KCE address and provider line | FIXED, byte for byte. |
| the line that starts `const L = ` | **all lesson content**, one line of JSON | CONTENT. |
| the line after it, down to `</script>` | the engine (builders `B.intro` … `B.victory`, navigation, stars, FR switch) | FIXED, byte for byte. |
| `<div id="kce-legal" …>` and the small script after it | protection notice ("© 2026 KingCretot Experience. All rights reserved. Licensed for KCE students only. Do not copy, share or distribute.") | FIXED. Must stay. |

I compared the files: for this student the CSS, the page shell, the engine and the protection notice are byte-identical in every lesson from Lesson 6 to the newest one (Lesson 5 has the same CSS and shell but an older engine with Lesson 5 wording built in; never copy Lesson 5). `ee_validate.py` re-checks this on every new file.

**The `const L = …;` line.** It is strict JSON written on ONE physical line and ended with `;`:

```
const L = {"brand": "Camille • Lesson 18", "student": "Camille Carreau", "lesson": "Lesson 18 — <Title>", "slides": [ … ]};
```

- Double quotes only, no trailing commas, no comments, no line breaks, `true` / `false` in lower case. The easiest safe way is to build the object in a scratch script and print it with `json.dumps(obj, ensure_ascii=False)`; that reproduces the spacing of the existing files (`", "` and `": "`).
- Inside the text use curly quotes “like this” for English and « guillemets » for French, as the existing lessons do. There is not a single escaped `\"` in the newest lessons; keep it that way.
- **Escaped fields (plain text only):** almost everything, including every French string. The engine passes them through `esc()`, so a tag such as `<b>` would show on screen as text.
- **Raw fields (inserted as HTML):** every slide `title`, `sub` and `tutor`, the intro `emojis`, the first half of each intro `how` pair, and every emoji field (`e`, `icon`, `hub`, tier emoji). Do not put `<` or `>` in them. A bare `&` is fine (existing titles have it).
- The header strip reads `L.brand` (top left), `L.student` (Name) and `L.lesson` (Lesson). The date shown is today's date, written by the engine as MM/DD/YYYY.

## 2. The 12 slides, in order

Every existing lesson (5–17) has exactly these 12 slides in this order, with these minutes. Keep the order and the types.

| # | `type` | What it is for | min |
|---|---|---|---|
| 1 | `intro` | Title, "I can…" goal, how the lesson works. Tutor note = lesson brief. | 2 |
| 2 | `chat` | Warm-Up Chat: 4 questions with answer starters; she asks Jonathan back. | 4 |
| 3 | `vocab` | 12 flip cards for the topic ("Say the word, then read the sentence!"). | 5 |
| 4 | `wheel` | The conversation wheel: 12 questions, a full sentence each. | 6 |
| 5 | `builder` | Build the Sentence!: 6 model sentences of the day's pattern. | 6 |
| 6 | `mcq` | A reading quiz: tiny stories or situations, pick the best answer. | 4 |
| 7 | `memory` | Memory Match: 6 picture-and-word pairs from the lesson. | 4 |
| 8 | `tot` | This or That?: choose and explain why. | 4 |
| 9 | `tos` | True or Silly?: real facts about the topic. | 3 |
| 10 | `plan` | Story maker: four parts chained into a little story she reads, then tells without looking. | 4 |
| 11 | `talk` | Big Talk Challenge: a 6-line speaking checklist. | 3 |
| 12 | `victory` | Stars, medal, goodbye. | 1 |

Total on the slides: **46 minutes** (see section 9: the plan says 30).

## 3. Every slide type in this engine: data shape, rules, pitfalls

Every slide object has `"type"`, `"min"` (whole minutes, shown as "⏱ about N min"), `"title"`, `"sub"` + `"subFr"` (instruction line and its French) and `"tutor"` (English notes for Jonathan, hidden under "Tutor notes"). French is always supplied in a sibling field: `fr`, `…Fr`, `afr`, `ofr`, or as the last string of a pair. It is shown in a lighter line under the English and can be hidden with the **FR: ON / OFF** button (it starts ON).

Nothing in this engine is typed and nothing is spoken by the computer. Every activity is a tap by Jonathan while the student talks.

**intro**
```
{"type":"intro","min":2,"title":"…","sub":"…","subFr":"…","emojis":"🚀🎓⚽💼🌟",
 "goal":"I can …","goalFr":"Je peux …",
 "how":[["⭐ Full sentence = star","Phrase complète = étoile"],["…","…"],["…","…"]],"tutor":"…"}
```
Shows the emoji row, the "🎯 Today's goal" box and three "how it works" lines. `goal` always starts with "I can". Exactly three `how` pairs. The tutor note of the intro carries the lesson brief: target patterns, French-speaker traps.

**chat** (warm-up)
```
{"type":"chat",…,"items":[{"q":"…","fr":"…","starters":[["English starter…","French…"],["…","…"]]} ×4]}
```
Four question cards. A tap opens 2–3 answer starters and a fixed "🔁 Ask me back!" tag. No stars from the page; Jonathan uses the +1 ⭐ button. This is the natural place for the recycling the plan asks for (questions that bring back the language of the two lessons before).

**vocab**
```
{"type":"vocab",…,"items":[{"e":"🎓","w":"graduate","ex":"My cousin is going to graduate next year.","fr":"obtenir son diplôme"} ×12]}
```
Twelve flip cards: emoji + word on the front, example sentence + French on the back. `fr` is the French of the WORD, not of the example. +1 ⭐ once all twelve have been flipped. Words must be new (section 8) and each used again later in the same lesson.

**wheel** (the conversation wheel; see section 5)
```
{"type":"wheel",…,"hub":"🚀","items":[{"e":"🌟","q":"If you were famous, what would you be famous for?","st":"If I were famous, I'd be famous for…","fr":"Si tu étais célèbre, …"} ×12]}
```

**sort** — **not used in Camille's lessons** (her sequence has no `sort` slide; the code for it is in the engine, so it is described here for completeness, with an example from the older course)
```
{"type":"sort",…,"how":"Ask yourself: … → A · … → B","howFr":"…",
 "buckets":[{"name":"🎯 REAL — If + present → will","rule":"It's possible or likely to happen.","fr":"C'est possible ou probable.","ex":"If I study, I'll pass the test.","c":"#0F8B8D"}, …],
 "items":[{"s":"You have a math test next week. → If I study this weekend, I ___ a good grade.","b":0,"why":"…","fr":"…","whyFr":"…"} ×9–12],
 "hint":"Clue words: …","hintFr":"…","doneMsg":"…","doneMsgFr":"…"}
```
One sentence at a time, in random order; Jonathan taps the bucket the student names. `b` is the index of the ONE right bucket (0 = first). Right: `why` is shown and +1 ⭐ if it was the first try. Wrong: the bucket shakes and the same `hint` is shown for every item. The end card says "🧠 Grammar Boss!" plus `doneMsg`.
- 2 or 3 buckets. Colors used so far: `#0F8B8D` (teal), `#7c3aed` (purple), `#E8573C` (coral).
- **Every sentence must fit exactly one bucket.** If a native speaker could defend two, rewrite the sentence.
- Every bucket needs at least one sentence; aim for an even split.
- The French line must not give the answer away: blank the same slot (`___`) in French.
- Sentences must all be different (the page and the test tell them apart by their text).

**builder**
```
{"type":"builder",…,"rounds":[{"e":"🎓","p":"Plan: work hard — get into — good high school","fr":"Projet : travailler dur — entrer — bon lycée",
  "a":"I'm going to work hard to get into a good high school.","afr":"Je vais travailler dur pour entrer dans un bon lycée."} ×6]}
```
`a` is cut at every space into tiles and shuffled. The check is an exact match with `a`: right on the first check = +2 ⭐; a wrong check shows the right sentence at once (there is no second try), then "Read it out loud".
- **Exactly one right order.** Avoid anything that can move: time words and adverbs (yesterday, usually, also, probably, now), two items joined by "and" that could swap, a clause that could come first or last. `ee_validate.py` warns on the common movable words; read the warning and decide.
- One single space between words, none at the ends (a double space makes an empty tile).
- Punctuation stays glued to its word ("goals." is one tile). Keep 5 to 12 tiles.
- `p` is the prompt in chunks separated by " — "; `fr` is the French of the prompt; `afr` (French of the answer) appears only after the check.

**mcq**
```
{"type":"mcq",…,"items":[{"e":"💭","q":"…","o":["…","…","…"],"c":1,"why":"…","no":{"0":"…","2":"…"},
  "fr":"…","ofr":["","",""],"whyFr":"…"} ×6–7]}
```
`c` is the index of the one right answer. The answers are NOT shuffled, so spread the right answer over positions 0, 1 and 2 across the questions. A wrong tap shows `no["<index>"]` (write one for each wrong answer); the student can try again, but the ⭐ is only for a first-try answer. `ofr` holds the French under each answer: in Camille's lessons it is filled in for every answer (her questions are little stories, and the French helps her read). Leave an entry empty (`""`) only where the French would hand her the answer.

**memory** (Memory Match)
```
{"type":"memory",…,"pairs":[["🤩","excited"],["😬","nervous"] ×6]}
```
Twelve numbered cards (six pictures, six words). Jonathan turns over the two numbers the student says. A match stays open ("Match! Say the word! 🎤"); all six = +2 ⭐ and a "Play again" button.
- Six pairs. Every emoji and every word must be different, and no word may look like another card.
- Keep each word to **10 letters or fewer**. Lesson 7's "thermometer" (11) pushes the grid 3 px past a 390 px screen; `ee_test.js` reports it.
- This game shows no French. That is how the existing lessons are; put the French of these six words on the vocabulary cards.

**tot** (This or That / Would You Rather)
```
{"type":"tot",…,"frame":"If I had to choose, I'd… because…","frameFr":"…","items":[{"a":["⚽","Be a pro soccer player for 5 years","Être footballeur pro pendant 5 ans"],"b":["🩺","…","…"]} ×6]}
```
No right answer and no stars from the page. `frame` is the sentence frame shown under every round; it is where the stage's sentence target belongs.

**tos** (True or Silly)
```
{"type":"tos",…,"items":[{"e":"🇺🇸","s":"To become President of the United States, you must be at least 35 years old.","fr":"…","t":true,"why":"It's written in the U.S. Constitution.","whyFr":"…"} ×6–8],"done":"🎓 …","doneFr":"…"}
```
One tap per card (TRUE or SILLY), +1 ⭐ if right, then "It's TRUE / SILLY." + `why`. The cards come in the order written, so mix true and silly. **Every TRUE card must be a real, checkable fact, and the `why` of every SILLY card must state the real fact.** No invented statistics; no result of a recent sports event.

**plan** (story maker)
```
{"type":"plan",…,"parts":[{"icon":"🎓","label":"At 18","fr":"À 18 ans","conn":"When I'm 18, I'm going to","connFr":"Quand j'aurai 18 ans, je vais",
  "opts":[["🚗","get my driver's license.","passer mon permis de conduire."], ×4]} ×4]}
```
Jonathan taps one option per column, then "✨ Make my story!" (+1 ⭐): the page prints `conn` + option for each part, and the same in French. **Every `conn` must make a correct sentence with EVERY option of its column, in English and in French** (4 × 4 × 4 × 4 combinations are possible, and "🎲 Surprise me" picks at random). Options end with a period; `conn` has no space at the end.

**ttl** (Two Truths and a Lie) — **do not use for Camille.** Her sequence has no such slide, and the engine she shares with her brother's course has his first name written into the button of this game.

**talk** (Big Talk checklist)
```
{"type":"talk",…,"items":[["Use “going to” for a plan.","Utilise « going to » pour un projet."] ×6]}
```
Six things to do in one stretch of speaking; a tap ticks a line (+1 ⭐). This is the home of the plan's "stretch sentence" and of the longer turns (one sentence → a few linked sentences → a short talk the student leads): put the stretch sentence in as one of the six lines and say so in `sub`.

**victory**
```
{"type":"victory","min":1,"title":"🏆 …, Camille!","sub":"…","subFr":"…","tiers":[[0,"🌟","Star"],[15,"🥉","Bronze"],[25,"🥈","Silver"],[35,"🥇","Gold"]],"msg":"See you next week! …","msgFr":"À la semaine prochaine ! …","tutor":"…"}
```
Shows the medal for the stars earned when the slide opens, the tier list and the goodbye line. Keep the tiers exactly as written here. Per the plan, the goodbye must not carry holiday or date wording; "See you next week!" is fine. Existing lessons say "See you next Friday! …" with "À vendredi prochain ! …".

**What the page does on its own:** the **+1 ⭐ Full sentence** button in the top bar (Jonathan's main scoring tool), confetti on every star, the FR switch, the progress bar, dots that jump to any slide. Next is never locked, so a slide can be skipped. Nothing is saved: a reload starts the lesson again at zero stars.

## 4. Audio and voice

None. Camille's lessons contain no sound of any kind: no browser speech, no audio element, no sound file. Jonathan is the voice. Do not add audio files, do not add speech code (the engine is fixed), and do not use any paid voice service.

## 5. The conversation wheel

The wheel is the one thing Jonathan asked to keep when this course was redesigned. It is the `wheel` slide (slide 4) of every lesson, drawn by the engine from `items`: one colored segment per question with its emoji and its number, and `hub` is the emoji in the middle. SPIN turns for about 4 seconds, then shows the emoji and question, "Start with: “…”" (`st`) and the French question (`fr`). Each question comes up once before any repeats, and the counter shows "Questions asked: n of 12".

- Write **12** questions (every existing wheel has 12).
- Questions must be relevant for a 10-year-old girl and tied to the lesson's topic and pattern. Existing sub line: "Spin, read the question, and answer in a full sentence."
- `st` is an English answer starter only; there is no French for it.
- No question already asked (section 8, list C).
- The stand-alone pages `conversation-wheel/KCE_English_ConversationWheel_Bilingual_v1.html` and `camille/KCE_ThisOrThat_Camille_S1.html` are separate tools. No lesson links to them; leave them alone.

## 6. Completion certificate, and "course finished" wording

**There is no certificate in this engine.** The `victory` slide shows a medal, the star count, the tiers and one goodbye line, nothing else. The plan puts a completion certificate on Lesson 29. That needs new code and new CSS, which the "fixed blocks" rule forbids, so it has to be decided before Lesson 29 is written (see the report that came with this spec). Until then, write Lessons 18–28 on the fixed engine and do not improvise a certificate.

**Lesson 17 as it stands.** It contains no certificate and no sentence telling Camille the course is over. Two things in its last slide will be wrong once Lesson 18 exists:
- the goodbye promises something the plan does not deliver: "See you next Friday! I'm so proud of you! **Next time, we play a big review game with your favorite words!**" (French: "La prochaine fois, on fait un grand jeu de révision avec tes mots préférés !"). Lesson 18 in the plan is "My Best Friend" (comparatives). Either Lesson 17's line is changed to announce Lesson 18, or Lesson 18's warm-up opens with that review game;
- the tutor note says "Last lesson of this set. Before you plan the next one, ask which topic she liked most…" (tutor-only text).

Every existing goodbye from Lesson 5 on announces the next lesson's topic ("Next time, we talk about…"). Keep doing that, with the real next topic from the plan, and without holiday wording.

Two habits of the existing lessons that the plan now forbids, so do not copy them:
- **Naming her brother.** Lessons 6, 8, 9 and 11 use "Hugo" as the he-example ("Hugo takes a shower every morning.", "What sport does Hugo play?", "A big bedroom to share with Hugo"). The plan says a lesson never names another student. Use "your brother", "my brother", or Max.
- **Holiday wording.** Lesson 10's goodbye is "See you after winter break! Have a wonderful Christmas! …" and Lesson 13 opens with "Happy New Year! Tell me all about your vacation". `ee_validate.py` rejects such wording in the hello and goodbye of a new lesson.

## 7. File name, `<title>`, and the course page

- **File name:** `camille/Camille_Lesson<N>_<NameInPascalCase>.html`, for example `camille/Camille_Lesson18_MyBestFriend.html`. No spaces, no accents, no hyphens. One old file in the folder is a leftover and is not a template: `Camille_Lesson5_HistoryDetectives.html` (retired design).
- **`<title>`:** `Camille • Lesson <N> — <Title>` — the same text as `L.lesson` with "Camille • " in front. Example: `Camille • Lesson 18 — My Best Friend`.
- **`L.brand`:** `Camille • Lesson <N>` · **`L.student`:** `Camille Carreau` · **`L.lesson`:** `Lesson <N> — <Title>`.

**Adding the lesson to `camille/index.html`.** Each lesson is one card inside the `<div class="grid">` of its month. Copy this block, in date order:

```html
    <a class="lesson" data-date="2027-03-05" href="Camille_Lesson<N>_<Name>.html" style="--ac:var(--grass); animation-delay:0.02s">
      <div class="row1">
        <div class="num"><small>LESSON</small><N></div>
        <div class="emoji">🎯</div>
      </div>
      <div class="when">📅 Fri, Mar 5 <span class="fr-d">· ven. 5 mars</span></div>
      <h3>Title of the Lesson</h3>
      <div class="theme-en">I can … (the intro goal, word for word)</div>
      <div class="theme-fr">Je peux … (goalFr, word for word)</div>
      <span class="go">Start lesson <span class="arr">&rarr;</span></span>
    </a>
```

- **`data-date`** is the lesson date as `YYYY-MM-DD`. It drives everything below; a card without it is never marked.
- **Date text** is bilingual: English `📅 Fri, Mar 5`, then French in the `fr-d` span, `· ven. 5 mars`. French day abbreviations: lun., mar., mer., jeu., ven., sam., dim. French months: the page already writes sept., oct., nov., déc., janv., févr.; continue with mars, avr., mai, juin. The first of the month is `1er` (existing: `mar. 1er déc.`). A make-up lesson adds `<span class="mk">Make-up lesson · Cours de rattrapage</span>` inside the `when` line.
- **Month grouping:** a new month needs its own header and grid, in this exact shape: `<div class="seclabel"><h2>March / Mars</h2><span class="line"></span></div>` followed by `<div class="grid"> … </div>`. Headers so far run from September / Septembre to February / Février.
- **Card color** cycles through `sky → berry → grass → grape → tangerine`; the newest card is `--berry`, so the next one is `--grass`. **`animation-delay`** restarts in every month: 0.02s, 0.06s, 0.10s, 0.14s, 0.18s.
- In `theme-en` / `theme-fr` write `&amp;` for &, and `&#x27;` for an apostrophe (the convention of the cards from Lesson 5 on).
- **Update the header chip** `📚 17 lessons` to the new total.
- **Finished / Next is computed, never typed.** The script at the bottom of the page compares each card's `data-date` with today's date in the viewer's browser: earlier dates get the class `done` and the tag "✓ Finished · Terminé"; the first card dated today or later gets the class `next` and "⭐ Next lesson · Prochaine leçon" (or "⭐ Today · Aujourd'hui" on the day). Cards must therefore sit in date order. Do not edit that script, the CSS, or the protection notice of the course page.
- The course page also carries the `noindex` tag and the protection notice; leave both.
- The dates themselves come from the approved calendar, not from this spec. The existing cards already run to **Friday, February 19, 2027 (Lesson 17)**.

## 8. Already used: do not repeat

Lessons 1–4 are in the retired design (not templates). Their topics: 1 Welcome to My World (me, my town, a guided visit), 2 My Free Time (hobbies, weekend), 3 Animals & Pets, 4 Books & Stories. The old `Camille_Lesson5_HistoryDetectives.html` is "History Detectives".

**Grammar and topics already taught, against the plan:**

| Planned lesson | Already seen in | So the new lesson should |
|---|---|---|
| 18 My Best Friend — comparatives | L10 (bigger, hotter, farther than), L12 (the fastest, the biggest) | compare PEOPLE (taller, funnier, more patient than) and add "because" |
| 19 Animal Champions — superlatives | L12 superlatives for transport; L3 animals | superlatives about animals, with real records |
| 20 At the Restaurant | L8 (foods I like, ordering politely) | a full restaurant exchange; new food words only (list B, L8) |
| 21 Spring Is Here — present continuous + because | L7 (weather, seasons, what to wear) | describe what is happening now; spring words not in L7 |
| 22–26 past tense | L13 (I got, I ate, I opened, I went) | regular -ed first, then the irregulars; recycle L13's four verbs |
| 27 My Summer Plans — going to | L5 (plans for fall vacation) | longer plans with reasons |
| 28 If I Could… — I would like to… because | L16 (what I will be when I grow up) | wishes, not jobs |

**Characters already used:** two invented children come back again and again in the quiz stories and builder sentences: **Lily** (Lessons 5–8, 10–14, 17) and **Max** (5, 6, 9–12, 16, 17). They are the course's running characters and may be reused; do not give them new facts that contradict old ones. Others: Zoe (10), Léa (13), and Lesson 15's children of the world (Amani, Ana, Chloé, Eleni, Emma, Jack, Luca, Mateo, Omar, Priya, Sora, Wei, Yuki).

The lists below were extracted by script from the `L` data of Lessons 5–17.

### A. Lesson by lesson: goal, grammar target, guest/characters

**5. My Fall Vacation** (`Camille_Lesson5_MyFallVacation.html`)
- Goal: I can talk about my plans for my fall vacation.
- Screen titles: 🍂 My Fall Vacation! 🎃 · 💬 Warm-Up Chat · 🧳 Vacation Words · 🎡 Spin the Vacation Wheel! · 🧩 Build the Sentence! · 🔍 What Are They Going to Do? · 🧠 Memory Match! · ⚖️ This or That? Vacation Edition · 🎃 True or Silly? Halloween in America · 🗓️ My Dream Vacation Day · 🎤 Big Talk Challenge! · 🏆 Amazing Work, Camille!
- Goodbye line: See you on Friday, November 6! Tell me all about your vacation!

**6. Getting Ready for the Day** (`Camille_Lesson6_MorningRoutine.html`)
- Goal: I can talk about my morning routine and tell the time.
- Screen titles: ⏰ Getting Ready for the Day! 🪥 · 💬 Welcome Back Chat · 🪥 Morning Words · 🎡 Spin the Morning Wheel! · 🧩 Build the Sentence! · 🔍 Clock Detective · 🧠 Memory Match! · ⚖️ This or That? Morning Edition · 🌞 True or Silly? Mornings & Time · 🗓️ My Perfect School Morning · 🎤 Big Talk Challenge! · 🏆 Great Job, Camille!
- Goodbye line: See you next Friday! Next time: the weather and the seasons — sunny, rainy, or snowy? ☀️🌧️❄️

**7. Weather & Seasons** (`Camille_Lesson7_WeatherAndSeasons.html`)
- Goal: I can talk about the weather, the seasons, and what to wear.
- Screen titles: ☀️ Weather & Seasons! ❄️ · 💬 Warm-Up Chat · 🌦️ Weather Words · 🎡 Spin the Weather Wheel! · 🧩 Build the Sentence! · 🔍 Weather Detective · 🧠 Memory Match! · ⚖️ This or That? Weather Edition · ⚡ True or Silly? Wild Weather · 📺 My Weather Report · 🎤 Big Talk Challenge! · 🏆 Super Work, Camille!
- Goodbye line: See you next Friday! Next time: food — what do you love, and what can't you stand? 🍓🍝

**8. My Favorite Foods** (`Camille_Lesson8_FavoriteFoods.html`)
- Goal: I can say what foods I like and order food politely.
- Screen titles: 🍓 My Favorite Foods! 🍝 · 💬 Warm-Up Chat · 🍽️ Food Words · 🎡 Spin the Food Wheel! · 🧩 Build the Sentence! · 🔍 Food Detective · 🧠 Memory Match! · ⚖️ This or That? Food Edition · 🍍 True or Silly? Food Facts · 🍽️ Camille's Café · 🎤 Big Talk Challenge! · 🏆 Yummy Work, Camille!
- Goodbye line: See you next Friday! Next time: sports — what can you do? Can you do a cartwheel? 🤸‍♀️⚽

**9. Sports I Like** (`Camille_Lesson9_SportsILike.html`)
- Goal: I can talk about sports and say what I can and can't do.
- Screen titles: ⚽ Sports I Like! 🤸‍♀️ · 💬 Warm-Up Chat · 🏅 Sports Words · 🎡 Spin the Sports Wheel! · 🧩 Build the Sentence! · 🔍 Sports Detective · 🧠 Memory Match! · ⚖️ This or That? Sports Edition · 🏆 True or Silly? Sports Facts · 🏟️ My Super Sports Week · 🎤 Big Talk Challenge! · 🏆 Champion Work, Camille!
- Goodbye line: See you next Friday! Next time: we're going to space — planets, stars, and rockets! 🚀🪐

**10. Space Explorers** (`Camille_Lesson10_SpaceExplorers.html`)
- Goal: I can describe space with There is / There are and compare planets (bigger, hotter, farther than).
- Screen titles: 🚀 Space Explorers! 🪐 · 💬 Warm-Up Chat · 🌌 Space Words · 🎡 Spin the Space Wheel! · 🧩 Build the Sentence! · 🔍 Space Detective · 🧠 Memory Match! · ⚖️ This or That? Space Edition · 🔭 True or Silly? Space Facts · 🛸 My Space Mission · 🎤 Big Talk Challenge! · 🏆 Stellar Work, Camille!
- Goodbye line: See you after winter break! Have a wonderful Christmas! Next time, we're going to explore your house and your bedroom.

**11. My House & Bedroom** (`Camille_Lesson11_MyHouseAndBedroom.html`)
- Goal: I can say where things are in my house (in, on, under, next to, behind, between).
- Screen titles: 🏠 My House & Bedroom! 🛏️ · 💬 Warm-Up Chat · 🛋️ House Words · 🎡 Spin the House Wheel! · 🧩 Build the Sentence! · 🔍 Where Is It? · 🧠 Memory Match! · ⚖️ This or That? Home Edition · 🏡 True or Silly? Homes Around the World · 🛏️ My Dream Bedroom · 🎤 Big Talk Challenge! · 🏆 Super Work, Camille!
- Goodbye line: See you next Friday! We're going to travel by train, plane, and boat — and find the fastest way to go!

**12. Transportation & Travel** (`Camille_Lesson12_Transportation.html`)
- Goal: I can say how I travel (by bus, by car, on foot) and compare with the fastest, the biggest…
- Screen titles: 🚆 Transportation & Travel! ✈️ · 💬 Warm-Up Chat · 🚦 Transportation Words · 🎡 Spin the Travel Wheel! · 🧩 Build the Sentence! · 🔍 Travel Detective · 🧠 Memory Match! · ⚖️ This or That? Travel Edition · 🌍 True or Silly? Amazing Travel Facts · 🧳 My Amazing Trip · 🎤 Big Talk Challenge! · 🏆 First-Class Work, Camille!
- Goodbye line: See you next Friday! Get ready to tell me all about your winter holidays and traditions!

**13. Winter Traditions & Holidays** (`Camille_Lesson13_WinterTraditions.html`)
- Goal: I can say what I did for the holidays (I got, I ate, I opened, I went) and compare American and French traditions.
- Screen titles: ❄️ Winter Traditions & Holidays! 🎁 · 💬 Warm-Up Chat · 🎁 Holiday Words (Past!) · 🎡 Spin the Holiday Wheel! · 🧩 Build the Sentence! · 🔍 Holiday Detective · 🧠 Memory Match! · ⚖️ This or That? Holiday Edition · 🎄 True or Silly? Holidays in America and France · 📖 My Holiday Story · 🎤 Big Talk Challenge! · 🏆 Fantastic Work, Camille!
- Goodbye line: See you next Friday! We're going to explore the five senses: how things look, smell, taste, sound, and feel!

**14. The Five Senses** (`Camille_Lesson14_FiveSenses.html`)
- Goal: I can describe things with my five senses: It looks… It smells… It tastes…
- Screen titles: 👀 The Five Senses! 👂 · 💬 Warm-Up Chat · 🖐️ Sense Words · 🎡 Spin the Senses Wheel! · 🧩 Build the Sentence! · 🔍 Which Sense? · 🧠 Memory Match: My Senses · ⚖️ This or That? Senses Edition · 👃 True or Silly? Amazing Senses · 🎡 My Day at the Fair · 🎤 Big Talk Challenge! · 🏆 Amazing Work, Camille!
- Goodbye line: See you next Friday! Next time, we travel around the world to discover new countries and cultures!

**15. Cultures of the World** (`Camille_Lesson15_CulturesOfTheWorld.html`)
- Goal: I can talk about countries, nationalities, and languages — and say what people do there.
- Screen titles: 🌍 Cultures of the World! 🗺️ · 💬 Warm-Up Chat · 🗺️ Countries & Nationalities · 🎡 Spin the World Wheel! · 🧩 Build the Sentence! · 🔍 World Explorer Quiz · 🧠 Memory Match: Around the World · ⚖️ This or That? World Edition · 🌍 True or Silly? Around the World · ✉️ My Pen Pal · 🎤 Big Talk Challenge! · 🏆 Amazing Work, Camille!
- Goodbye line: See you next Friday! Next time, we talk about jobs and what you want to be when you grow up!

**16. Jobs & When I Grow Up** (`Camille_Lesson16_JobsAndFuture.html`)
- Goal: I can say what people do in their jobs and what I will be when I grow up.
- Screen titles: 💼 Jobs & When I Grow Up! 🚀 · 💬 Warm-Up Chat · 👩‍🔧 Job Words · 🎡 Spin the Future Wheel! · 🧩 Build the Sentence! · 🔍 Who Am I? Jobs Quiz · 🧠 Memory Match: Jobs · ⚖️ This or That? Job Edition · 🚀 True or Silly? Amazing Jobs · 🔮 My Future Me · 🎤 Big Talk Challenge! · 🏆 Amazing Work, Camille!
- Goodbye line: See you next Friday! Next time, we talk about feelings and emotions — and how to give good advice!

**17. My Feelings & Emotions** (`Camille_Lesson17_FeelingsAndEmotions.html`)
- Goal: I can say how I feel and why, and give a friend good advice.
- Screen titles: 💛 My Feelings & Emotions! 🎭 · 💬 Warm-Up Chat · 🎭 Feeling Words · 🎡 Spin the Feelings Wheel! · 🧩 Build the Sentence! · 🔍 How Do They Feel? · 🧠 Memory Match: Feelings · ⚖️ This or That? Feelings Edition · 💛 True or Silly? Feelings Facts · 💛 My Feelings Story · 🎤 Big Talk Challenge! · 🏆 Amazing Work, Camille!
- Goodbye line: See you next Friday! I'm so proud of you! Next time, we play a big review game with your favorite words!

### B. Vocabulary already taught (flip cards)

- **L5:** sleep in; visit my grandparents; go to the movies; ride my bike; bake cookies; carve a pumpkin; wear a costume; trick-or-treat; hang out with friends; play video games; stay home; take a trip
- **L6:** wake up; get up; take a shower; wash my face; brush my teeth; get dressed; brush my hair; eat breakfast; make my bed; pack my backpack; put on my shoes; leave the house
- **L7:** sunny; cloudy; rainy; windy; snowy; foggy; a thunderstorm; freezing; a raincoat; rain boots; gloves; sunglasses
- **L8:** a burger; French fries; spaghetti; soup; a salad; mushrooms; carrots; strawberries; pineapple; cheese; a sandwich; ice cream
- **L9:** play soccer; play basketball; play tennis; play volleyball; go swimming; go skiing; go ice skating; go horseback riding; go rock climbing; do gymnastics; do judo; do yoga
- **L10:** the Sun; planet; the Moon; star; rocket; astronaut; space station; telescope; comet; crater; galaxy; alien
- **L11:** bed; chair; bookshelf; closet; window; lamp; couch; stuffed animal; mirror; poster; drawer; plant
- **L12:** bike; school bus; car; train; plane; ship; subway; taxi; on foot; helicopter; scooter; hot-air balloon
- **L13:** opened presents; decorated the tree; ate a big dinner; found the fève; watched fireworks; stayed up late; went ice skating; built a snowman; sang songs; got a gift; wrote a letter; played board games
- **L14:** sweet; sour; salty; spicy; soft; prickly; sticky; stinky; delicious; loud; beautiful; colorful
- **L15:** Japan → Japanese; Mexico → Mexican; Brazil → Brazilian; China → Chinese; India → Indian; Egypt → Egyptian; Canada → Canadian; Kenya → Kenyan; the United States → American; Italy → Italian; Greece → Greek; Australia → Australian
- **L16:** vet; firefighter; pilot; chef; dentist; baker; architect; farmer; scientist; mail carrier; photographer; nurse
- **L17:** proud; nervous; excited; bored; frustrated; embarrassed; surprised; grumpy; worried; relieved; confused; calm

### B2. Memory-match pairs already used

- **L5:** 🎃 pumpkin; 🍬 candy; 👻 costume; 🚲 bike; 🍪 cookies; 🎬 movies
- **L6:** ⏰ alarm clock; 🪥 toothbrush; 🚿 shower; 🎒 backpack; 🥣 cereal; 👟 sneakers
- **L7:** 🌈 rainbow; ☂️ umbrella; 🧣 scarf; ⛄ snowman; ⚡ lightning; 🌡️ thermometer
- **L8:** 🍅 tomato; 🥚 eggs; 🍌 banana; 🥛 milk; 🍞 bread; 🍯 honey
- **L9:** 🏆 trophy; 🥇 medal; 🏓 ping-pong; 🏈 football; ⛳ golf; 🛹 skateboard
- **L10:** 🚀 rocket; 🪐 planet; 🌙 moon; ☄️ comet; 🔭 telescope; 👩‍🚀 astronaut
- **L11:** 🛏️ bed; 🛋️ couch; 🪟 window; 🚪 door; 🪞 mirror; 🧸 teddy bear
- **L12:** 🚲 bike; 🚌 bus; 🚆 train; ✈️ plane; 🚢 ship; 🚁 helicopter
- **L13:** 🎁 present; ⛄ snowman; 🦌 reindeer; 🧦 stocking; 👑 crown; 🎆 fireworks
- **L14:** 👀 eyes; 👂 ears; 👃 nose; 👅 tongue; ✋ hand; 🧠 brain
- **L15:** 🍣 sushi; 🌮 tacos; 🥢 chopsticks; 🐨 koala; 🐼 panda; 🦘 kangaroo
- **L16:** 🚒 firefighter; 🔬 scientist; 📷 photographer; 🧑‍🍳 chef; 🦷 dentist; 🌾 farmer
- **L17:** 🤩 excited; 😬 nervous; 🥱 bored; 😳 embarrassed; 😮‍💨 relieved; 😠 grumpy

### C. Wheel questions already asked

- **L5** (🎡 Spin the Vacation Wheel!): What costume would you like to wear on Halloween? / What is your favorite candy? / What time are you going to wake up on vacation? / What movie do you want to watch? / Who are you going to see on vacation? / What is your favorite food to cook or bake? / If you could have any pet for one week, what would it be? / What do you like to do on a rainy day? / If you could go anywhere in the world, where would you go? / What is something creative you want to make? / What is the best book or show for a lazy day? / What is one thing that will make this vacation special?
- **L6** (🎡 Spin the Morning Wheel!): What time do you wake up on school days? / What do you usually eat for breakfast? / Are you fast or slow in the morning? Why? / What wakes you up: an alarm, music, or your mom? / Who chooses your clothes in the morning? / Do you take a shower in the morning or at night? / What is the hardest part of your morning? / What time do you leave for school? / What does Hugo do in the morning? / What time do you get up on Sundays? / Do you listen to music when you get ready? / If you had a robot helper, what would it do for you in the morning?
- **L7** (🎡 Spin the Weather Wheel!): What do you like to do on a sunny day? / What do you like to do in the snow? / What colors can you see in a rainbow? / What's the weather like in fall where you live? / Do you prefer hot weather or cold weather? Why? / Are you scared of thunderstorms? / What is your favorite thing to wear in winter? / What is the weather going to be like tomorrow? / What is your favorite thing about spring? / Do you like to jump in puddles? / What's the weather usually like on your birthday? / What do you do at home when the weather is bad?
- **L8** (🎡 Spin the Food Wheel!): What is your favorite dinner? / What food can't you stand? / What is the best ice cream flavor? / What do you want to eat on your birthday? / What is your favorite French cheese? / Do you like trying new foods? / What is something you know how to cook? / What is the best snack after school? / Do you like spicy food? / If you had a restaurant, what would you call it? / What French food would an American love? / What food would you eat every day if you could?
- **L9** (🎡 Spin the Sports Wheel!): What sport are you best at? / Can you do a cartwheel? / Can you swim underwater? / Can you ski? Where do you go skiing? / Do you like team sports or solo sports better? / What sport do you like to watch? / If you could win an Olympic medal, which sport would it be? / What sport does Hugo play? / What sport is too scary for you? / What can an animal do that you can't? / What do you wear for your favorite sport? / What new sport do you want to learn?
- **L10** (🎡 Spin the Space Wheel!): If you could visit one planet, which one would you choose? / What do you think an alien looks like? / What would you do on the Moon? / What food would you take to space? / Which animal would be the best astronaut? Why? / Where can you see more stars: in the city or in the countryside? / Which is bigger: your bedroom or your kitchen? / Who is taller: you or your mom? / Is today warmer or colder than yesterday? / If you met an alien, what would you say first? / If you named a new planet, what would you call it? / What is in your school bag today?
- **L11** (🎡 Spin the House Wheel!): What is under your bed right now? / What is on the walls of your bedroom? / If you could add a secret room to your house, what would it be? / What color are your bedroom walls? / What is your favorite thing in your bedroom? Where is it? / What can you see from your bedroom window? / Where is the best hiding place in your house? / Who sits next to you at dinner? / Would you like to live in a treehouse? Why? / Is your bedroom tidy or messy today? / What is on your desk right now? / What would your dream house have?
- **L12** (🎡 Spin the Travel Wheel!): What is the fastest way to get to your school? / What was the longest trip of your life? / If you could drive any vehicle, what would it be? / What is the most beautiful place you know? / Who is the tallest person in your family? / What is the fastest animal you know? / What do you always take on a trip? / What do you do on a long car ride? / Which city would you like to visit by train? / If you could invent a new vehicle, what would it look like? / Who is the youngest person in your family? / What is the best snack for a long trip?
- **L13** (🎡 Spin the Holiday Wheel!): What was the best present you got? / What did you eat for the holidays? / Did you eat a galette des rois? Who found the fève? / What time did you go to bed on New Year's Eve? / What did you give to someone in your family? / Did you see any snow this winter? / What movie or show did you watch on vacation? / What was the funniest moment of your vacation? / What is your New Year's resolution? / Who did you see during the holidays? / Did you sing or dance at a party? / Did you travel? How did you get there?
- **L14** (🎡 Spin the Senses Wheel!): What is your favorite smell in the whole world? / What sound can't you stand? / What food is too spicy for you? / What is the softest thing in your house? / What does your school cafeteria smell like? / What sound wakes you up in the morning? / What is the loudest place you know? / What animal would you like to touch? Why? / What does snow feel like? / What food looks strange but tastes good? / What sound makes you happy? / If you could eat only one dessert forever, what would it be?
- **L15** (🎡 Spin the World Wheel!): Which country do you want to visit the most? Why? / What language would you like to learn after English? / What food from another country do you love? / What French food would you give to an American friend? / If you had a pen pal, where would your pen pal live? / What French tradition would you teach to a kid from another country? / Which flag do you think is the most beautiful? / How do you say “hello” in another language? / What famous place in the world do you want to see? / Who in your family speaks another language? / What is your best friend's favorite food? / If you could live in another country for one year, where would you live?
- **L16** (🎡 Spin the Future Wheel!): What does someone in your family do for work? / Which job would be the most fun for one day? / Which job looks the hardest? Why? / Will you live in a city or in the countryside when you are older? / Would you rather work inside or outside? Why? / Which job helps people the most? / Which job would you NEVER want to do? Why? / Do you think robots will do our jobs one day? / What will you buy with your first paycheck? / What will you do on your 18th birthday? / Who has a job you really admire? / If you were a vet, what animal would you love to help?
- **L17** (🎡 Spin the Feelings Wheel!): What makes you laugh really hard? / When do you feel proud of yourself? / What do you do when you feel bored? / What makes you feel calm? / What surprise would make you super happy? / What should a friend do when she feels nervous? / What makes you grumpy? / What song puts you in a good mood? / How do you feel on Sunday evenings? Why? / What should you do if a friend is sad? / How do you think a dog feels when its family comes home? / What is one thing that made you happy this week?

### D. Warm-up chat questions already asked

- **L5:** How are you today? / When does your vacation start? / How long is your vacation? / What do you love about vacation?
- **L6:** How are you today? / How was your vacation? / What did you do on vacation? / What was the best part?
- **L7:** How are you today? / What's the weather like today? / What's your favorite season? / What do you wear when it's cold?
- **L8:** How are you today? Are you hungry? / What did you eat today? / What's your favorite food? / Is there a food you don't like?
- **L9:** How are you today? / Do you do any sports? / Can you swim? / What sports does your family watch on TV?
- **L10:** How are you today? / Do you like looking at the stars at night? / What can you see in the sky at night? / Would you like to go to space one day?
- **L11:** How are you today? / Do you live in a house or an apartment? / What is your favorite room in your house? / Did you get anything new for your bedroom over the holidays?
- **L12:** How are you today? / How do you go to school? / Do you like traveling by plane? / Did you travel anywhere during winter break?
- **L13:** How are you today? Happy New Year! / Did you have a good vacation? / Where did you go for the holidays? / What did you do on New Year's Eve?
- **L14:** How are you today? / What did you do last weekend? / What does it look like outside today? / What did you eat for breakfast? How did it taste?
- **L15:** How are you today? / What languages do you speak? / Have you ever visited another country? / Do you know someone from another country?
- **L16:** How are you today? / What did you do after school this week? / What is your favorite subject at school? / What do you want to be when you grow up?
- **L17:** How are you feeling today? / What was the best part of your week? / What do you do to relax? / Who makes you laugh the most?

### E. True-or-Silly facts already used (T = true, S = silly; the explanation carries the real fact)

- **L5** (🎃 True or Silly? Halloween in America):
  - [T] American kids go trick-or-treating to get candy. — They knock on doors and say “Trick or treat!”
  - [T] In America, people carve faces into pumpkins. — A carved pumpkin is called a jack-o'-lantern.
  - [S] On Halloween, everyone must dress up as a penguin. — You can be anything you want — a witch, a superhero, a cat…
  - [T] Halloween is on October 31st. — Every year, Halloween is on October 31st.
  - [S] Kids love to get broccoli when they trick-or-treat. — They want candy — not broccoli!
  - [T] In America, the season after summer is called “fall.” — Leaves fall from the trees — so Americans call it “fall.”
- **L6** (🌞 True or Silly? Mornings & Time):
  - [T] Dentists say we should brush our teeth for about two minutes. — Two minutes, two times a day — morning and night!
  - [S] Roosters only crow in the morning. — Roosters can crow at any time of the day!
  - [S] The sun comes up in the west. — The sun comes up in the east and goes down in the west.
  - [T] In the US, people usually say “3 p.m.” instead of “15:00.” — Americans usually use a 12-hour clock: a.m. = morning, p.m. = afternoon and evening.
  - [T] Many American kids ride a yellow school bus to school. — Yellow school buses are easy to see — that's why they're yellow!
  - [S] Most American kids go to school on Saturdays. — American kids usually go to school from Monday to Friday.
- **L7** (⚡ True or Silly? Wild Weather):
  - [T] Lightning is hotter than the surface of the sun. — Lightning can be about five times hotter than the surface of the sun!
  - [S] Penguins live at the North Pole. — Almost all penguins live in the southern half of the world — Antarctica, South America, Africa, and more. No penguins at the North Pole!
  - [T] In the US, the weather report usually gives the temperature in Fahrenheit. — In France we use Celsius, but Americans use Fahrenheit.
  - [S] It never rains in a desert. — Deserts get very little rain — but it does rain sometimes!
  - [T] Water freezes at 32 degrees Fahrenheit. — 32°F = 0°C. That's when water turns into ice.
  - [T] When it's summer in France, it's winter in Australia. — The seasons are opposite in the north and the south of the world.
  - [S] It snows a lot in Florida every winter. — Florida is warm in winter. Snow there is very, very rare!
- **L8** (🍍 True or Silly? Food Facts):
  - [T] Strawberries have their seeds on the outside. — Look closely: the tiny dots on a strawberry are its seeds!
  - [S] Pineapples grow on tall trees. — A pineapple grows on a short, spiky plant, close to the ground.
  - [T] Long ago, carrots were purple or yellow, not orange. — Orange carrots came later. The first carrots were purple or yellow!
  - [S] Honey goes bad after one week. — Honey can last for years and years in a closed jar!
  - [T] Scientists say a tomato is a fruit. — It has seeds inside, so it's a fruit — but we cook it like a vegetable.
  - [T] Many American families eat turkey on Thanksgiving. — Turkey is the star of the Thanksgiving dinner, with mashed potatoes and pie!
  - [S] In America, French fries are called “chips.” — Americans say “French fries” or “fries.” Chips are the thin, crunchy ones in a bag!
- **L9** (🏆 True or Silly? Sports Facts):
  - [T] Basketball was invented in the United States. — A teacher named James Naismith invented it in Massachusetts in 1891.
  - [T] Paris hosted the Summer Olympic Games in 2024. — It was the third time! Paris also hosted in 1900 and 1924.
  - [S] In American football, players kick the ball most of the time. — They mostly run with the ball and throw it. Kicking is only a small part of the game!
  - [T] Golf balls have lots of little dimples. — The dimples help the ball fly farther!
  - [S] Usain Bolt is a famous swimmer. — He's a runner from Jamaica — one of the fastest people ever!
  - [S] The Summer Olympics happen every two years. — The Summer Olympics happen every four years.
  - [T] Horses can sleep standing up. — Horses can doze standing up, but they lie down for deep sleep.
- **L10** (🔭 True or Silly? Space Facts):
  - [T] The Sun is a star. — It is the closest star to Earth — that's why it looks so big and bright.
  - [S] Saturn is the only planet with rings. — Saturn's rings are the most famous, but Jupiter, Uranus, and Neptune have thin rings too!
  - [T] Venus takes longer to spin around once than to go all the way around the Sun. — Venus spins very, very slowly: one spin takes 243 Earth days, but one trip around the Sun takes only 225!
  - [S] The Moon is made of cheese. — It's made of rock and dust — no cheese, sorry!
  - [T] There is no wind on the Moon, so the astronauts' footprints are still there. — With no wind and no rain, nothing blows the footprints away.
  - [S] Mars is red because it is very hot. — Mars is actually colder than Earth! It's red because of rusty dust on the ground.
  - [T] Thomas Pesquet is a French astronaut who lived on the International Space Station. — He went to the space station two times, in 2016 and in 2021.
  - [S] You can see the Great Wall of China from the Moon. — That's a famous myth! From the Moon, you can't see any buildings at all.
- **L11** (🏡 True or Silly? Homes Around the World):
  - [T] In America, the ground floor is called the “first floor.” — So the French “premier étage” is the American “second floor”!
  - [T] In Japan, people usually take off their shoes before they go inside a home. — They leave their shoes at the door to keep the house clean.
  - [T] An igloo is a shelter made of blocks of snow. — Inuit hunters in the Arctic built igloos to stay warm in winter.
  - [S] The White House, where the U.S. president lives, has only two rooms. — It has 132 rooms and 35 bathrooms!
  - [S] In America, most people live in houses made of chocolate. — Only in fairy tales! Most American houses are made of wood or brick.
  - [T] Many American houses have a basement, a room under the ground. — People use it to store things, play, or do laundry.
  - [S] Families live in apartments on every floor of the Eiffel Tower. — No families live there! But Gustave Eiffel had a small private apartment near the top.
- **L12** (🌍 True or Silly? Amazing Travel Facts):
  - [T] The French TGV is one of the fastest trains in the world. — In 2007, a special TGV went 574.8 kilometers per hour — a world record!
  - [T] The first people to fly in a hot-air balloon flew over Paris. — It happened in 1783, in a balloon made by the Montgolfier brothers — that's why it's called a “montgolfière” in French!
  - [T] In America, most school buses are yellow. — Bright yellow is easy to see, so it keeps kids safe.
  - [S] A snail is faster than a car. — A snail is one of the slowest animals — a car is much, much faster!
  - [S] In England, people drive on the right side of the road, like in France. — In England, people drive on the LEFT. In France and America, they drive on the right.
  - [T] The Wright brothers flew the first airplane in 1903, in America. — Their very first flight lasted only 12 seconds!
  - [S] A rocket is slower than a bike. — A rocket is one of the fastest machines ever made!
- **L13** (🎄 True or Silly? Holidays in America and France):
  - [T] In America, many families hang stockings by the fireplace for Santa to fill. — On Christmas morning, kids find small presents and candy inside.
  - [T] In France, children traditionally put their shoes by the fireplace or under the tree. — It's an old tradition: the Père Noël puts the presents next to the shoes.
  - [S] In France, people eat the galette des rois in July. — They eat it in January, for Epiphany (l'Épiphanie)!
  - [T] Santa's reindeer with a red nose is called Rudolph. — “Rudolph the Red-Nosed Reindeer” is a famous American Christmas song.
  - [S] In America, everyone eats pizza for Christmas dinner. — Many American families eat turkey or ham for Christmas dinner.
  - [T] Hanukkah, a Jewish holiday, lasts eight nights. — Families light one more candle every night.
  - [T] In Spain, many children get presents from the Three Kings in January. — The Three Kings bring presents on the night before Epiphany.
  - [S] People built the very first snowman in 2010. — People have built snowmen for hundreds of years!
- **L14** (👃 True or Silly? Amazing Senses):
  - [T] Most people have five main senses: sight, hearing, smell, taste, and touch. — Those are the five senses we learn about at school.
  - [T] A dog's nose is much better at smelling than a person's nose. — Dogs can smell things people can't smell at all. That's why they help police and rescue teams!
  - [T] Butterflies taste with their feet. — They have taste sensors on their feet, so they can taste a leaf just by standing on it!
  - [S] Your skin is the smallest organ of your body. — It's the BIGGEST organ — it covers your whole body!
  - [S] Your eyes can see in total darkness. — Your eyes need some light to see. In total darkness, everything is black!
  - [S] An owl can turn its head all the way around, in a full circle. — Not quite! An owl can turn its head about three-quarters of the way around. Still amazing!
  - [T] When you have a cold, food often tastes less strong. — Your nose helps you taste. When it's blocked, food tastes less strong!
- **L15** (🌍 True or Silly? Around the World):
  - [T] In Japan, cars drive on the left side of the road. — In Japan, cars drive on the left — not on the right like in France!
  - [T] Brazil is the biggest country in South America. — Brazil is huge — it's almost half of South America!
  - [S] People in Mexico speak a language called “Mexican.” — Most people in Mexico speak Spanish. Mexican is the nationality!
  - [S] The Great Wall is in Japan. — The Great Wall is in China — and it is very, very long!
  - [T] India has more people than any other country. — India has more than 1.4 billion people!
  - [S] Australia is in Europe. — Australia is very far from Europe. It's in the southern half of the world!
  - [T] You can see wild kangaroos in Australia. — Australia is famous for its kangaroos — they hop around in the wild!
- **L16** (🚀 True or Silly? Amazing Jobs):
  - [T] In France, firefighters also help people who are hurt or sick, not only when there is a fire. — Most of the time, French firefighters help people who are hurt or sick — fires are only a small part of their job!
  - [T] Dentists say you should brush your teeth two times a day. — Two minutes, two times a day — in the morning and at night!
  - [T] The first woman in space was Valentina Tereshkova, in 1963. — She was from the Soviet Union (today's Russia), and she went around Earth 48 times!
  - [S] In America, every fire truck is red. — Most are red, but some fire trucks are yellow, white, or even lime green!
  - [S] Pilots sleep during the whole flight because the plane flies itself. — The autopilot helps, but pilots always watch the plane. On very long flights, they take turns resting.
  - [S] Good chefs never taste their food while they cook. — Chefs taste their food all the time to check the flavor!
  - [T] A vet can take care of horses and cows, too. — Some vets work with pets, and some work with farm animals or even zoo animals!
- **L17** (💛 True or Silly? Feelings Facts):
  - [T] Your heart beats faster when you feel scared. — Your body gets ready to run or to be brave — so your heart speeds up!
  - [S] When a dog wags its tail, it always means it's happy. — Dogs wag their tails for many feelings — happy, excited, and sometimes nervous!
  - [S] Cats purr only when they are happy. — Cats usually purr when they are happy, but sometimes they purr when they are scared or hurt, too.
  - [T] Yawning is contagious: when you see someone yawn, you often yawn too. — Try it! Sometimes just reading about yawning makes people yawn…
  - [T] Laughing can help you feel less stressed. — Laughing is good for your body and your mood!
  - [S] Only babies cry. — Everyone cries sometimes — kids, adults, even grandparents! It's normal.
  - [T] Chimpanzees laugh when they play and tickle each other. — Scientists have heard chimps make a laughing sound when they play!

### F. This-or-That / Would-You-Rather pairs already used

- **L5:** Sleep in until 11 OR Wake up early for a fun trip / Chocolate candy OR Gummy candy / Be a witch for Halloween OR Be a unicorn for Halloween / Watch a movie at home OR Watch a movie at the theater / Go to the beach OR Go to the mountains / Bake cookies OR Paint a picture
- **L6:** Wake up with a loud alarm OR Wake up with your favorite song / A croissant for breakfast OR Cereal for breakfast / Get up early and take your time OR Sleep 15 more minutes and hurry / Choose your clothes the night before OR Choose your clothes in the morning / A shower in the morning OR A bath at night / A robot that makes your bed OR A magic brush that does your hair
- **L7:** Build a snowman OR Have a snowball fight / A hot summer day OR A snowy winter day / Jump in puddles OR Read inside by the window / Spring OR Fall / Watch a thunderstorm from the window OR Hide under a blanket / Live where it's always hot OR Live where it's always cold
- **L8:** A sweet snack OR A salty snack / A burger and fries OR A big plate of spaghetti / Dinner at home OR Dinner at a restaurant / Breakfast food for dinner OR Dinner food for breakfast / A bowl of strawberries OR A bowl of pineapple / A crazy new food OR Your favorite food again
- **L9:** Play a sport OR Watch a sport on TV / Be on a team OR Do a sport alone / Go skiing OR Go ice skating / Swim in the sea OR Swim in a pool / Win a gold medal OR Make a new best friend on your team / Ride a horse OR Climb a rock wall
- **L10:** Live on the Moon for a week OR Live under the sea for a week / Be an astronaut OR Be an astronomer who studies stars / Float with no gravity OR Jump really high on the Moon / Meet a friendly alien OR Discover a new planet / Watch a rocket launch OR See a shooting star / Visit super-hot Venus OR Visit super-cold Neptune
- **L11:** A bedroom in a castle tower OR A bedroom on a boat / A big bedroom to share with Hugo OR A small bedroom just for you / A bunk bed OR A hammock / Walls covered in posters OR Walls painted like the sky / A slide from your bedroom to the kitchen OR A secret door behind the bookshelf / A big house in the countryside OR An apartment in Paris
- **L12:** Sleep on a night train OR Sleep on a big ship / Ride a horse OR Ride a camel / Fly in a hot-air balloon OR Fly in a helicopter / Go to school by bike OR Go to school on a scooter / Drive a race car OR Drive a fire truck / Travel to the North Pole by sled OR Travel to a desert island by boat
- **L13:** Open presents on Christmas Eve OR Open presents on Christmas morning / Christmas in the snow OR Christmas on a sunny beach / Bûche de Noël OR Gingerbread cookies / Stay up until midnight OR Go to bed early and wake up first / Build a snowman OR Have a snowball fight / Find the fève OR Get the biggest piece of galette
- **L14:** The smell of popcorn OR The smell of fresh bread / The sound of rain OR The sound of the ocean / Eat something super sour OR Eat something super spicy / Pet a fluffy sheep OR Pet a smooth dolphin / Listen to loud music OR Listen to quiet music / Lose your sense of smell for a day OR Lose your sense of taste for a day
- **L15:** Visit Japan OR Visit Brazil / Eat tacos OR Eat sushi / Learn Chinese OR Learn Spanish / See the pyramids in Egypt OR See kangaroos in Australia / Live in a big city like Tokyo OR Live in a small village in Italy / Go to Carnival in Brazil OR Celebrate Diwali in India
- **L16:** Work in an office OR Work outside / Be a famous singer OR Be a famous scientist / Work with animals OR Work with kids / Travel all the time for work OR Work close to home / Be a chef in Paris OR Be a pilot around the world / Be the boss of your own company OR Work in a big team
- **L17:** Talk to someone when you're sad OR Listen to music alone / Have a surprise party OR Plan your own party / Calm down with a book OR Calm down with a walk outside / Get a big hug OR Hear a funny joke / Watch a funny movie OR Watch a sad movie / Sing in front of the class OR Give a talk in front of the class

### G. Sentence Builder model sentences already used

- **L5:** Lily is going to go to the movies this weekend. | I am going to visit my grandparents. | We are going to carve a big pumpkin. | I am going to sleep in every morning. | My mom and I are going to bake cookies. | I am not going to do homework all day!
- **L6:** First, I wake up at seven o'clock. | Then I brush my teeth for two minutes. | Hugo takes a shower every morning. | After that, we eat breakfast at seven thirty. | I don't watch TV before school. | What time do you get up on Saturdays?
- **L7:** What's the weather like today? | It's cloudy, so we can't see the sun. | There are dark clouds, so it's going to rain. | I wear my raincoat when it's rainy. | In summer, it's usually sunny in Nice. | Take your gloves because it's going to snow!
- **L8:** I love strawberries, but I can't stand mushrooms. | Hugo doesn't like carrots at all. | I'd like some tomato soup, please. | Is there any cheese in the fridge? | We don't have any milk today. | Can I have some water, please?
- **L9:** I can swim, but I can't ski. | Hugo plays soccer every Saturday. | We go ice skating in the winter. | Can your brother play basketball? | Lily does judo on Wednesday afternoons. | I can't play tennis very well yet.
- **L10:** Jupiter is much bigger than Earth. | There are big storms on Jupiter. | Venus is hotter than Mercury. | There is a telescope in my bedroom. | Neptune is farther from the Sun than Mars. | My rocket is faster than your rocket!
- **L11:** The cat is sleeping under my bed. | My shoes are on the floor of my closet. | My desk is between the window and my bed. | There is a teddy bear behind my pillow. | My desk is next to the big window. | There are four chairs in the kitchen.
- **L12:** The plane is the fastest way to travel. | My best friend and I go to school on foot. | We are going to Paris by train. | The cheetah is the fastest animal on land. | This ship is the biggest one in the harbor. | Grandpa's car is the slowest car on the road!
- **L13:** Grandma gave me a red sweater for Christmas. | My dad made a big dinner on Christmas Eve. | My cousin found the fève in the galette! | We saw beautiful fireworks at midnight. | I got a new bike from Santa! | I didn't go to school for two weeks!
- **L14:** This cheese pizza smells delicious! | My dog's fur feels so soft. | This lemon tastes very sour! | My brother's drums sound too loud! | That cloud looks like a big white rabbit. | This medicine doesn't taste good at all.
- **L15:** People in Japan often eat with chopsticks. | Ana is Brazilian, and she speaks Portuguese. | In Canada, many people speak English and French. | Priya lives in India and celebrates Diwali. | Many Mexican families eat tamales at Christmas. | Tom doesn't speak Chinese, but he speaks Italian.
- **L16:** A vet helps sick animals feel better. | Firefighters put out fires and save people. | When I grow up, I will travel to space. | My aunt is a baker, and she makes bread. | A pilot flies planes all over the world. | I won't be a pilot because I'm scared of flying.
- **L17:** I feel nervous when I have a test. | She feels proud because she won the race. | You should go to bed early tonight. | I feel bored when it rains all weekend. | When my friend is sad, I give her a hug. | You shouldn't shout when you feel angry.

### I. Story-maker (plan) frames and Big Talk topics already used

- **L5:** plan “🗓️ My Dream Vacation Day”: First, in the morning, I'm going to … → Then, in the afternoon, I'm going to … → After that, in the evening, I'm going to … → And finally, I'm going to … · talk: Tell Jonathan about your fall vacation. Can you do all six?
- **L6:** plan “🗓️ My Perfect School Morning”: First, at seven o'clock, I … → Then I … → After that, I … → Finally, at quarter to eight, I … · talk: Tell Jonathan about your mornings. Can you do all six?
- **L7:** plan “📺 My Weather Report”: Good morning! Today in Paris, it's … → This afternoon, it's going to … → So don't forget your … → And tomorrow, it's going to … · talk: Tell Jonathan about the weather and the seasons. Can you do all six?
- **L8:** plan “🍽️ Camille's Café”: To start, I'd like … → For my main dish, I'd like … → To drink, I'd like … → And for dessert, I'd like … · talk: Tell Jonathan about the foods you like. Can you do all six?
- **L9:** plan “🏟️ My Super Sports Week”: On Wednesday afternoons, I … → I'm really good — I can … → But I can't … → One day, I want to … · talk: Tell Jonathan about sports. Can you do all six?
- **L10:** plan “🛸 My Space Mission”: First, my rocket flies past … → Then I land on a new planet. There is … → There are also … → Finally, I fly home and say: “My planet is … · talk: Tell Jonathan about space. Can you do all six?
- **L11:** plan “🛏️ My Dream Bedroom”: In my dream bedroom, there is … → Next to my bed, there is … → Under my bed, there are … → And on the ceiling, there are … · talk: Tell Jonathan about your house and bedroom. Can you do all six?
- **L12:** plan “🧳 My Amazing Trip”: For my dream trip, I'm going to go to … → I'm going to travel … → It's going to be the … → And I'm going to take … · talk: Tell Jonathan about how you travel. Can you do all six?
- **L13:** plan “📖 My Holiday Story”: Before Christmas, I … → On Christmas Day, I … → On New Year's Eve, I … → And in January, I … · talk: Tell Jonathan about your holidays. Can you do all six?
- **L14:** plan “🎡 My Day at the Fair”: First, I look around. Everything looks … → Then I listen. The music sounds … → After that, I smell the food. It smells … → Finally, I taste a treat. It tastes … · talk: Describe your world with your five senses. Can you do all six?
- **L15:** plan “✉️ My Pen Pal”: My pen pal lives in … → Every day, my pen pal … → On weekends, my pen pal likes to … → One day, my pen pal wants to … · talk: Tell Jonathan about the world. Can you do all six?
- **L16:** plan “🔮 My Future Me”: When I grow up, I will be … → Every day, I will … → I will work … → And on weekends, I will … · talk: Tell Jonathan about your future. Can you do all six?
- **L17:** plan “💛 My Feelings Story”: I feel happy when … → I feel nervous when … → When I feel sad, I … → My advice for a sad friend: you should … · talk: Tell Jonathan about your feelings. Can you do all six?

## 9. Running time and pacing

- The slide minutes of every existing lesson add up to **46 minutes** (2 + 4 + 5 + 6 + 6 + 4 + 4 + 4 + 3 + 4 + 3 + 1). The plan describes Camille's lesson as **30 minutes**. Both cannot be true. Nothing in the page enforces time, and Next is never locked, so Jonathan can skip slides, but a writer should not decide which. Until the main plan settles it, write the full 12 slides with the existing minutes; `ee_validate.py` warns if the total leaves 44–48.
- Stars: the page can award up to 35 by itself (vocab 1, builder 12, quiz 6–7, memory 2, true or silly 6–8, story 1, talk 6); Jonathan adds +1 for each full sentence. Gold is 35, so Gold always needs spoken sentences. Keep the item counts in the ranges of section 3.
- Speaking load grows inside each lesson: starters (slide 2) → one full sentence per wheel question (4) → built sentences read aloud and made true for her (5) → reading aloud (6) → a sentence per matched word (7) → a choice with a reason (8) → a four-part story read, then told without looking (10) → six speaking tasks (11). The plan's stage targets (a comparison with "because" → three linked past sentences → her own short talk) ride on slides 8, 10 and 11: raise the demand there rather than by adding slides.

## 10. Before you hand a lesson in

```
python3 /home/claude/work/ee/ee_validate.py camille/Camille_Lesson<N>_<Name>.html          # add --final for the last lesson of the course
NODE_PATH=$(npm root -g) node /home/claude/work/ee/ee_test.js camille/Camille_Lesson<N>_<Name>.html
```

`ee_validate.py` checks the fixed blocks byte for byte, the noindex tag, the protection notice, the word "session", the British-spelling list, typing fields, audio files, every data block, other students' names and the certificate rule. `ee_test.js` opens the page at 1280×800 and 390×844, plays every slide with the right answers taken from `L`, and fails on any console error, failed request, sideways overflow or unreachable last slide. Both must print `OK`. Then read the lesson once in the browser as Jonathan would run it: the scripts cannot judge whether a fact is true, whether a builder sentence has a second valid order, or whether the French is good.

House rules from the approved plan, in one place: American English; the word "lesson", never "session"; never name another student; no medical or learning history; no holiday wording or dates in the hello and goodbye text; facts true and checkable, no invented statistics, no recent sports results; no audio of any kind for this student; French typed the way the existing lessons type it (accents, « guillemets » with a space inside, a space before ! ? : and straight apostrophes).
