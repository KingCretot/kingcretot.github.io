# SPEC — Hugo's lessons (Lessons 18–29)

Hugo is 12, a football fan, and a level above his sister's course. Jonathan shares his screen on Zoom and clicks everything; Hugo only talks. Read `PLAN.md` first for the twelve topics and the three stages. This spec says how to build a lesson that cannot be told apart from Lessons 6–17 in structure.

Studied closely: Lessons 15, 16 and 17. Skimmed: Lessons 5, 6, 9 and 14. All data shapes below were read from the engine code, not guessed.

## 1. Template, and what you may touch

**Copy this file:** `hugo/Hugo_Lesson17_WhoDoIWantToBecome.html` (the newest lesson). Save the copy under the new name (section 7) and change exactly two lines:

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
const L = {"brand": "Hugo • Lesson 18", "student": "Hugo Carreau", "lesson": "Lesson 18 — <Title>", "slides": [ … ]};
```

- Double quotes only, no trailing commas, no comments, no line breaks, `true` / `false` in lower case. The easiest safe way is to build the object in a scratch script and print it with `json.dumps(obj, ensure_ascii=False)`; that reproduces the spacing of the existing files (`", "` and `": "`).
- Inside the text use curly quotes “like this” for English and « guillemets » for French, as the existing lessons do. There is not a single escaped `\"` in the newest lessons; keep it that way.
- **Escaped fields (plain text only):** almost everything, including every French string. The engine passes them through `esc()`, so a tag such as `<b>` would show on screen as text.
- **Raw fields (inserted as HTML):** every slide `title`, `sub` and `tutor`, the intro `emojis`, the first half of each intro `how` pair, and every emoji field (`e`, `icon`, `hub`, tier emoji). Do not put `<` or `>` in them. A bare `&` is fine (existing titles have it).
- The header strip reads `L.brand` (top left), `L.student` (Name) and `L.lesson` (Lesson). The date shown is today's date, written by the engine as MM/DD/YYYY.

## 2. The 13 slides, in order

Every existing lesson (6–17) has exactly these 13 slides in this order, with these minutes. Keep the order and the types.

| # | `type` | What it is for | min |
|---|---|---|---|
| 1 | `intro` | Title, "I can…" goal, how the lesson works. Tutor note = lesson brief. | 2 |
| 2 | `chat` | Warm-Up Chat: 4 questions with answer starters; Hugo asks Jonathan back. | 4 |
| 3 | `vocab` | 12 flip cards for the topic. | 5 |
| 4 | `wheel` | The conversation wheel: 12 questions, at least two sentences per answer. | 6 |
| 5 | `sort` | Grammar sort: the lesson's grammar target as 2–3 buckets. | 5 |
| 6 | `builder` | Sentence Builder: 6 model sentences of the target. | 5 |
| 7 | `mcq` | "Fix the Mistake!": French-speaker traps, which sentence is correct. | 5 |
| 8 | `tot` | Would You Rather / This or That: opinion with a reason; Jonathan takes the other side. | 4 |
| 9 | `tos` | True or Silly: real facts about the topic. | 3 |
| 10 | `plan` | Story maker: four parts chained into a short text he then retells in his own words. | 4 |
| 11 | `ttl` | Two Truths and a Lie: practice round, then his own three sentences. | 4 |
| 12 | `talk` | Big Talk Challenge: one minute of speaking against a 6-line checklist. | 3 |
| 13 | `victory` | Stars, medal, goodbye. | 1 |

Total on the slides: **51 minutes** (see section 9: the plan says 30).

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

**sort**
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
`c` is the index of the one right answer. The answers are NOT shuffled, so spread the right answer over positions 0, 1 and 2 across the questions. A wrong tap shows `no["<index>"]` (write one for each wrong answer); the student can try again, but the ⭐ is only for a first-try answer. `ofr` holds the French under each answer: in Hugo's lessons it is `["","",""]` on every question (the French answers were removed on purpose so they cannot give the grammar away). Keep it empty.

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

**ttl** (Two Truths and a Lie)
```
{"type":"ttl",…,"example":{"who":"Marcus, 13, from Chicago","lines":["…","…","…"],"lie":2,"why":"…","linesFr":["…","…","…"],"whyFr":"…"},
 "turn":"Your turn! Tell Jonathan 3 sentences about … (2 true, 1 lie).","turnFr":"…"}
```
A practice round with an invented character: three sentences, `lie` is the index (0–2) of the false one, and the lie must be detectable from the sentence itself or from the lesson, as in the existing ones. Finding it = +1 ⭐. Then the student's own three sentences, scored with two fixed buttons: "😎 Hugo fooled Jonathan! (+2 ⭐)" and "🔎 Jonathan found the lie (+1 ⭐)". The name on the first button is written inside the fixed engine; it is right for Hugo and must not be edited.

**talk** (Big Talk checklist)
```
{"type":"talk",…,"items":[["Use “going to” for a plan.","Utilise « going to » pour un projet."] ×6]}
```
Six things to do in one stretch of speaking; a tap ticks a line (+1 ⭐). This is the home of the plan's "stretch sentence" and of the longer turns (one sentence → a few linked sentences → a short talk the student leads): put the stretch sentence in as one of the six lines and say so in `sub`.

**victory**
```
{"type":"victory","min":1,"title":"🏆 …, Hugo!","sub":"…","subFr":"…","tiers":[[0,"🌟","Rookie"],[18,"🥉","Bronze"],[30,"🥈","Silver"],[42,"🥇","Gold"]],"msg":"See you next week! …","msgFr":"À la semaine prochaine ! …","tutor":"…"}
```
Shows the medal for the stars earned when the slide opens, the tier list and the goodbye line. Keep the tiers exactly as written here. Per the plan, the goodbye must not carry holiday or date wording; "See you next week!" is fine. Existing lessons say "See you next Friday! …" with "À vendredi prochain ! …".

**What the page does on its own:** the **+1 ⭐ Full sentence** button in the top bar (Jonathan's main scoring tool), confetti on every star, the FR switch, the progress bar, dots that jump to any slide. Next is never locked, so a slide can be skipped. Nothing is saved: a reload starts the lesson again at zero stars.

## 4. Audio and voice

None. Hugo's lessons contain no sound of any kind: no browser speech, no audio element, no sound file. Jonathan is the voice. Do not add audio files, do not add speech code (the engine is fixed), and do not use any paid voice service.

## 5. The conversation wheel

The wheel is the `wheel` slide (slide 4) of every lesson. It is drawn by the engine from `items`: one colored segment per question with its emoji and its number, and `hub` is the emoji in the middle. SPIN turns for about 4 seconds, then shows the emoji and question, "Start with: “…”" (`st`) and the French question (`fr`). Each question comes up once before any repeats, and the counter shows "Questions asked: n of 12".

- Write **12** questions (every existing wheel has 12; the canvas labels get tight beyond that).
- Questions must suit a 12-year-old boy and the lesson's topic, and force the target grammar. Existing sub line: "Spin, then answer with at least TWO sentences."
- `st` is an English answer starter only; there is no French for it.
- No question already asked (section 8, list C).
- The stand-alone pages `conversation-wheel/KCE_English_ConversationWheel_Bilingual_v1.html` and `hugo/KCE_ThisOrThat_Hugo_S1.html` are separate tools. No lesson links to them; leave them alone.

## 6. Completion certificate, and "course finished" wording

**There is no certificate in this engine.** The `victory` slide shows a medal, the star count, the tiers and one goodbye line, nothing else. The plan puts a completion certificate on Lesson 29. That needs new code and new CSS, which the "fixed blocks" rule forbids, so it has to be decided before Lesson 29 is written (see the report that came with this spec). Until then, write Lessons 18–28 on the fixed engine and do not improvise a certificate.

**Lesson 17 as it stands.** It contains no certificate and no sentence telling Hugo the course is over. What it does contain:
- the tutor note of slide 1 starts "Last lesson of this set: …" and the tutor note of slide 13 says "Last lesson of this set. Celebrate his progress…" (tutor-only text; worth rewording once Lesson 18 exists);
- the goodbye is "See you next Friday! Keep dreaming big — in English!", which stays true;
- slide 13's sub line "Look how far you've come — your English future is bright!" is harmless.

Three more things to know about the existing lessons, so they are not copied:
- ten tutor notes (Lessons 5, 6, 10–17) say "FR helper lines start OFF", but the page opens with French ON;
- Lesson 14's story maker offers "my sister, Camille." as an option. The plan says a lesson never names another student; write "my sister";
- Lesson 10's goodbye is "See you after winter break! Happy holidays! …" and Lesson 13 opens with "Happy New Year! Tell me everything about your break!". The plan allows no holiday or date wording in the hello and goodbye of new lessons, and `ee_validate.py` rejects it.

## 7. File name, `<title>`, and the course page

- **File name:** `hugo/Hugo_Lesson<N>_<NameInPascalCase>.html`, for example `hugo/Hugo_Lesson18_RecordsAndLegends.html`. No spaces, no accents, no hyphens. Two old files in the folder are leftovers and are not templates: `Hugo_Lesson5_HistoryPart1.html` (retired design) and `Hugo_Lesson8_ToussaintVsHalloween.html` (a redirect stub).
- **`<title>`:** `Hugo • Lesson <N> — <Title>` — the same text as `L.lesson` with "Hugo • " in front. Example: `Hugo • Lesson 18 — Records and Legends`.
- **`L.brand`:** `Hugo • Lesson <N>` · **`L.student`:** `Hugo Carreau` · **`L.lesson`:** `Lesson <N> — <Title>`.

**Adding the lesson to `hugo/index.html`.** Each lesson is one card inside the `<div class="grid">` of its month. Copy this block, in date order:

```html
    <a class="lesson" data-date="2027-03-05" href="Hugo_Lesson<N>_<Name>.html" style="--ac:var(--grass); animation-delay:0.02s">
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

Lessons 1–4 are in the retired design (not templates). Their topics: 1 Football Around the World (money, ownership and history of the sport; leagues), 2 Games: France vs. America (board games, video games, Ubisoft), 3 Who Am I? (growing up bilingual and bicultural), 4 Cheese & Food Traditions (AOC, fast food). The old `Hugo_Lesson5_HistoryPart1.html` is "History of the World, Part 1".

**Grammar already taught, against the plan.** Several planned targets were introduced once already; the new lesson must go further, with new examples, and can recycle the old lesson in its warm-up:

| Planned lesson | Already seen in | So the new lesson should |
|---|---|---|
| 18 superlatives + present perfect (has won) | L6 and L13 comparatives; L12 and L15 present perfect | add superlatives (new) and "has won / has scored" for records |
| 19 present perfect vs. past simple | L12 (Have you ever…), L15 (just / never) | make the contrast the whole point, with longer two-sentence answers |
| 20 I think… because… although… | L15 opinions, agree / disagree | add "although" and two-clause opinions |
| 21 passive | L14 (was built, was written, was led by) | new verbs and present passive (is made, are used) |
| 23 if… will / would | L10, L16, L17 | survival choices, chains of consequences |
| 24 must / might / can't be | L7 (same three modals) | a new case; add "could be" and past clues only if the stage allows |
| 25 will / might / won't | L5, L17 | predictions with reasons and "probably / definitely" |
| 26 going to; persuading | L5, L17 (going to) | the persuading language is the new part |

**Characters already used** (pick new names): Two-Truths characters are listed per lesson in list A below. Other invented people in the lessons: Max (5), Jake (6), Ava (7, 10, 16), Lisa (7, 9), Lucas (7), Mia (7), Walter (8), Noah (9), Jayden (11, 14), Liam (12), Emma (13), Olivia (15), Marcus (17).

The lists below were extracted by script from the `L` data of Lessons 5–17.

### A. Lesson by lesson: goal, grammar target, guest/characters

**5. Fall Break: Plans, Predictions & Maybes** (`Hugo_Lesson5_FallBreakPlans.html`)
- Goal: I can talk about what I decided, what I think will happen, and my “maybes” for fall break.
- Sort buckets: 📅 I DECIDED — going to | 🔮 I THINK — will | 🤷 MAYBE — might
- Two-Truths character: Max, 13, from Texas
- Screen titles: 🍂 Fall Break Game Plan 🎮 · 💬 Warm-Up Chat · 🧳 Fall Break Vocabulary · 🎡 Spin the Fall Break Wheel! · 🧠 Decided, Guess, or Maybe? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Fall Break Edition · 🎃 True or Silly? Fall in America · 🗓️ Design Your Perfect Fall Break Day · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Job, Hugo!
- Goodbye line: See you Friday, November 6! Be ready to tell me what you DID on your break.

**6. Teen Life: Europe vs. America** (`Hugo_Lesson6_TeenLife.html`)
- Goal: I can say what I did on fall break and compare teen life in France and the U.S. with more / less … than, both, and while.
- Sort buckets: 📏 -ER than | 📐 MORE … than | 🤝 BOTH / AS … AS
- Two-Truths character: Jake, 13, from Ohio
- Screen titles: 🇫🇷 Teen Life: Europe vs. America 🇺🇸 · 💬 Welcome Back Chat · 🏫 American Teen Life Vocabulary · 🎡 Spin the Teen Life Wheel! · 🧠 Which Comparison Fits? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? France vs. America · 🇺🇸 True or Silly? American School Life · 🗓️ My Day as an American Teen (Yesterday!) · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Job, Hugo!
- Goodbye line: See you next Friday! Next time, you're the detective: mysteries, clues, and logic puzzles. 🕵️

**7. Mysteries & Logic** (`Hugo_Lesson7_MysteriesAndLogic.html`)
- Goal: I can use clues to make deductions with must, might, and can't be — and explain my logic with because and so.
- Sort buckets: 💯 MUST | 🤷 MIGHT | 🚫 CAN'T
- Two-Truths character: Ava, 12, from Seattle
- Screen titles: 🕵️ Mysteries & Logic 🔍 · 💬 Warm-Up Chat · 🔍 Detective Vocabulary · 🎡 Spin the Mystery Wheel! · 🧠 Must, Might, or Can't? · 🧩 Sentence Builder: Detective Edition · 🛠️ Fix the Mistake & Solve It! · ⚖️ Would You Rather? Detective Edition · 🔎 True or Silly? Real Mysteries · 🗝️ Write Your Own Mystery · 😎 Two Truths and a Lie · 🎤 Detective Talk Challenge · 🏆 Case Closed, Hugo!
- Goodbye line: See you in December! Next time: Time Travel — how did people live 100 years ago, and what did you use to do when you were little? 🕰️

**8. Time Travel: Life 100 Years Ago** (`Hugo_Lesson8_TimeTravel100YearsAgo.html`)
- Goal: I can talk about how people used to live 100 years ago, compare it with life today, and say what I used to do when I was little.
- Sort buckets: 🔁 USED TO | 📌 PAST SIMPLE ONLY | 🟢 PRESENT SIMPLE
- Two-Truths character: Walter, 88, from Ohio
- Screen titles: 🕰️ Time Travel: Life 100 Years Ago 🚂 · 💬 Warm-Up Chat · 📻 Time Travel Vocabulary · 🎡 Spin the Then & Now Wheel! · 🧠 Used To, Past Simple, or Present? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Time Machine Edition · 🕰️ True or Silly? Life 100 Years Ago · 🕰️ My Time-Travel Story: Then & Now · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Job, Hugo!
- Goodbye line: See you next Friday! Next time: History of the World, Part 2 — knights, the Black Death, and the Renaissance! 🏰

**9. History of the World, Part 2** (`Hugo_Lesson9_HistoryPart2.html`)
- Goal: I can talk about the Middle Ages and the Renaissance, and tell what was happening when something important happened (was doing … when …).
- Sort buckets: 🎞️ PAST CONTINUOUS | ⚡ PAST SIMPLE
- Two-Truths character: Noah, 13, from Boston
- Screen titles: 🏰 History of the World, Part 2 🎨 · 💬 Warm-Up Chat · ⚔️ Middle Ages & Renaissance Vocabulary · 🎡 Spin the Time Machine Wheel! · 🧠 Background or Event? · 🧩 Sentence Builder: History Edition · 🛠️ Fix the Mistake & Spot the Fake! · ⚖️ Would You Rather? Time Travel Edition · 🏰 True or Silly? Middle Ages & Renaissance · ⏳ Time Travel Story: A Day in 1450 · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Well Done, Historian!
- Goodbye line: See you next Friday! Next time: Space & Big Questions — what will happen if…? What would you do if you could…? 🚀

**10. Space & Big Questions** (`Hugo_Lesson10_SpaceAndBigQuestions.html`)
- Goal: I can talk about real possibilities with “If … will” and imaginary situations with “If I could … I would.”
- Sort buckets: 🌍 REAL — If + present, … will | 🦄 IMAGINARY — If + past, … would
- Two-Truths character: Ava, 13, from Florida
- Screen titles: 🚀 Space & Big Questions 🌌 · 💬 Warm-Up Chat · 🛰️ Space Vocabulary · 🎡 Spin the Space Wheel! · 🧠 Real or Imaginary? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Space Edition · 🌌 True or Silly? Space Facts · 🛸 Plan Your Mission to Mars · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Mission Complete, Hugo!
- Goodbye line: See you after winter break! Happy holidays! Next time: money and work — what should you do with your first paycheck?

**11. Money, Work & the Future** (`Hugo_Lesson11_MoneyWorkFuture.html`)
- Goal: I can give money advice with “should / shouldn't” and talk about my wishes with “I'd like to…”.
- Sort buckets: 👍 should | 👎 shouldn't | 💭 'd like to
- Two-Truths character: Jayden, 14, from Ohio
- Screen titles: 💰 Money, Work & the Future 💼 · 💬 Warm-Up Chat · 💵 Money & Work Vocabulary · 🎡 Spin the Money Wheel! · 🧠 Advice, Warning, or Wish? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Money Edition · 💸 True or Silly? Money Around the World · 📅 Plan Your First Paycheck · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Job, Hugo!
- Goodbye line: See you next Friday! Next time: sports beyond soccer — have you ever tried baseball?

**12. Sports Beyond Soccer** (`Hugo_Lesson12_SportsBeyondSoccer.html`)
- Goal: I can ask and answer about experiences with “Have you ever…?”, “I've…” and “I've never…”.
- Sort buckets: 🌟 EXPERIENCE — have / has + past participle | 📅 FINISHED TIME — past simple
- Two-Truths character: Liam, 12, from Chicago
- Screen titles: 🏈 Sports Beyond Soccer 🏀 · 💬 Warm-Up Chat · 🏟️ American Sports Vocabulary · 🎡 Spin the “Have You Ever…?” Wheel! · 🧠 Experience or Finished Time? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Sports Edition · 🏈 True or Silly? American Sports · 🏟️ Your Ultimate American Sports Day · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Job, Hugo!
- Goodbye line: See you next Friday! Next time: winter holidays, Europe vs. America — be ready to tell me what you DID over the break.

**13. Winter Holidays: Europe vs. America** (`Hugo_Lesson13_WinterHolidays.html`)
- Goal: I can tell what I did over winter break in the past simple and compare French and American traditions.
- Sort buckets: 📏 -er than | ➕ more … than | ⭐ irregular
- Two-Truths character: Emma, 13, from Minnesota
- Screen titles: ❄️ Winter Holidays: Europe vs. America 🎄 · 💬 Warm-Up Chat · 🎁 Winter Holiday Vocabulary · 🎡 Spin the Holiday Wheel! · 🧠 How Do You Compare It? · 🧩 Sentence Builder Pro · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Holiday Edition · 🎄 True or Silly? Holidays Around the World · 📸 Tell Your Winter Break Story · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Job, Hugo!
- Goodbye line: See you next Friday! Next time: History of the World, Part 3 — the age of revolutions. Who built it? Who invented it?

**14. History of the World, Part 3: The Age of Revolutions** (`Hugo_Lesson14_HistoryPart3.html`)
- Goal: I can talk about three revolutions using the passive: was built, was written, was led by…
- Sort buckets: 💪 ACTIVE | 🏛️ PASSIVE | 🛠️ BROKEN
- Two-Truths character: Jayden, 13, from Philadelphia
- Screen titles: ⚔️ The Age of Revolutions 🗽 · 💬 Warm-Up Chat · 📜 Revolution Vocabulary · 🎡 Spin the History Wheel! · 🔍 Active, Passive, or Broken? · 🧩 Sentence Builder: History Edition · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Revolution Edition · 🏛️ True or Silly? Revolution Facts · 🏛️ Design Your Revolution Museum · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Revolution Complete, Hugo!
- Goodbye line: See you next Friday! Next time: Media & Technology — get ready to give your opinion and debate!

**15. Media & Technology: Opinions & Debate** (`Hugo_Lesson15_MediaAndTechnology.html`)
- Goal: I can give my opinion, agree or disagree with reasons, and say what I've just done or never done online.
- Sort buckets: 🆕 UP TO NOW — have/has + participle | 📅 FINISHED TIME — past simple
- Two-Truths character: Olivia, 12, from Seattle
- Screen titles: 📱 Screens, Feeds & Big Opinions 💬 · 💬 Warm-Up Chat · 💻 Tech & Media Vocabulary · 🎡 Spin the Debate Wheel! · ⏱️ Up to Now or Finished? · 🧩 Sentence Builder: Debate Club · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Tech Edition · 🤖 True or Silly? Tech Edition · 🎬 Record Your Tech Review · 😎 Two Truths and a Lie · 🎤 Big Debate Challenge · 🏆 Great Debate, Hugo!
- Goodbye line: See you next Friday! Next time: the Environment — how can we protect the planet?

**16. Environment & the Planet** (`Hugo_Lesson16_EnvironmentAndPlanet.html`)
- Goal: I can give rules and advice for the planet (must, mustn't, should) and talk about consequences (If we…, … will…).
- Sort buckets: ✅ MUST | ⛔ MUSTN'T | 💡 SHOULD
- Two-Truths character: Ava, 12, from Portland, Oregon
- Screen titles: 🌍 Mission: Save the Planet ♻️ · 💬 Warm-Up Chat · 🌱 Planet Vocabulary · 🎡 Spin the Planet Wheel! · ⚖️ Must, Mustn't, or Should? · 🧩 Sentence Builder: Eco Edition · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Green Edition · 🌊 True or Silly? Planet Facts · 🏙️ Design a Greener Town · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Planet Hero, Hugo!
- Goodbye line: See you next Friday! Next time: Who do you want to become? Start thinking about your dreams!

**17. Who Do I Want to Become?** (`Hugo_Lesson17_WhoDoIWantToBecome.html`)
- Goal: I can talk about my future with going to, will and might — and imagine big dreams with “If I were…, I would…”.
- Sort buckets: 🎯 REAL — If + present → will | 💭 IMAGINARY — If + past → would
- Two-Truths character: Marcus, 13, from Chicago
- Screen titles: 🚀 Future Me 🌟 · 💬 Warm-Up Chat · 💼 Future & Career Vocabulary · 🎡 Spin the Future Wheel! · 💭 Real Life or Just a Dream? · 🧩 Sentence Builder: Future Me · 🛠️ Fix the Mistake! · ⚖️ Would You Rather? Future Edition · 🎓 True or Silly? Future & Jobs · 🗺️ Map Your Future · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Future Star, Hugo!
- Goodbye line: See you next Friday! Keep dreaming big — in English!

### B. Vocabulary already taught (flip cards)

- **L5:** sleep in; stay up late; catch up on sleep; hang out; sleepover; binge-watch; road trip; amusement park; haunted house; carve a pumpkin; trick-or-treat; check out
- **L6:** middle school; grade; homeroom; locker; cafeteria; school bus; after-school club; allowance; chores; curfew; screen time; driver's license
- **L7:** clue; detective; suspect; evidence; alibi; witness; fingerprint; footprint; motive; solve; figure out; riddle
- **L8:** invention; icebox; radio; telegram; operator; silent movie; inkwell; typewriter; horse-drawn cart; chores; to change; nowadays
- **L9:** the Middle Ages; knight; armor; lord; peasant; monk; cathedral; siege; plague; printing press; masterpiece; set sail
- **L10:** launch; orbit; gravity; weightless; spacesuit; crew; telescope; galaxy; black hole; light-year; alien life; explore
- **L11:** earn; save; spend; budget; tip; change; paycheck; part-time job; afford; waste; lend / borrow; worth it
- **L12:** touchdown; home run; slam dunk; bat; helmet; coach; tournament; score; tie; cheer; league; skateboarding
- **L13:** stocking; wrap; decorate; relatives; ugly sweater; gingerbread house; leftovers; snowball fight; New Year's Eve; countdown; fireworks; resolution
- **L14:** monarchy; colony; tax; rebel; independence; declaration; storm (a building); rights; citizen; enslaved; overthrow; uprising
- **L15:** download; post; notification; algorithm; go viral; influencer; fake news; stream; password; AI (artificial intelligence); subscribe; update
- **L16:** pollution; recycle; litter; climate change; greenhouse gases; single-use plastic; deforestation; endangered species; renewable energy; reusable; compost; carbon footprint
- **L17:** graduate; career; ambition; skill; role model; apply for (a job); salary; college; start a business; move abroad; internship; change your mind

### C. Wheel questions already asked

- **L5** (🎡 Spin the Fall Break Wheel!): What video game are you going to play the most this break? Why? / Which soccer team do you think will win this weekend? / What's the latest you're going to stay up? What will you do? / Would you go into a haunted house alone? Why or why not? / What series or movie are you going to binge-watch? / If someone gave you 100 dollars for the break, how would you spend it? / If you could take a trip anywhere for fall break, where would you go? / What's the best food to eat while gaming or watching a movie? / Who are you going to hang out with, and what will you do? / Is Halloween big in France? Would you like to trick-or-treat in America? / How many hours a day will you be on a screen? Be honest! / What's one goal you want to reach before school starts again?
- **L6** (🎡 Spin the Teen Life Wheel!): What's one thing about American schools you'd like to try? Why? / What's one thing you did on break that you'll remember for a long time? / What did you eat for lunch at school this week? Was it good? / Do you get an allowance? What was the last thing you bought with it? / Which chores do you do at home? Which one do you hate the most? / Should 12-year-olds have a curfew? What time is fair? / Is your screen time more or less than your parents'? Be honest! / What was the best game, movie, or show you discovered on break? / Do American teens have more freedom than French teens? Why do you think so? / What's an American food you love, and one you'd never eat? / In the U.S., teens often play sports for their school. In France, it's usually a club. Which is better? / Did you sleep more or less than usual on break? Why?
- **L7** (🎡 Spin the Mystery Wheel!): Your friend didn't answer your texts all day. What might be the reason? / The cookie jar is empty and your little sister has chocolate on her face. Who's the thief? Make your case! / Would you be good at an escape room? Why or why not? / What's the best mystery movie, book, or game you know? What happens? / Is there life on other planets? Answer with must, might, or can't! / Your teacher walks in with a huge smile and a box of candy. What might be happening? / What's harder for you: a riddle, a math puzzle, or a video game puzzle? Why? / Your dog is hiding under the bed, and the trash is all over the kitchen. Who's guilty? / Do you think ghosts might be real? Why or why not? / Are you good at noticing small details? Give an example. / Imagine PSG lost 4–0 at home. What might be the reasons? / Pick one detective superpower: perfect memory, lie detection, or X-ray vision. Why?
- **L8** (🎡 Spin the Then & Now Wheel!): Could you live one week with no phone and no internet, like in 1926? Why or why not? / What cartoon did you use to watch when you were six? / What toy did you use to take everywhere? / 100 years ago, French kids had school on Saturday mornings. Would you like that? / What do you think your grandparents used to do after school? / Which invention could you NOT live without? Why? / What food did you use to hate? Do you like it now? / If you could travel back to 1926 for one day, where would you go? / What game did you use to play with your friends when you were little? / Was life better 100 years ago or now? Give two reasons. / What used to scare you when you were little? Does it still scare you? / In 100 years, what will kids think is old-fashioned about our life?
- **L9** (🎡 Spin the Time Machine Wheel!): What were you doing when your alarm rang this morning? / In the Middle Ages, would you rather live in a castle or in a big city? Why? / Would you be a good knight? What would be the hardest part? / The Black Death killed millions of people. How do you think people felt? / Before printing, monks copied books by hand. How long would it take you to copy one? / Would you sail with an explorer into the unknown? Why or why not? / If you could meet Leonardo da Vinci, what would you ask him? / What were you doing the last time your phone died? / Before 1492, Europeans had no potatoes, tomatoes, or chocolate. Which would you miss most? / What were you doing when your favorite team scored its last big goal? / Which invention from history changed the world the most? Why? / If you were a medieval king, what would your first law be?
- **L10** (🎡 Spin the Space Wheel!): If NASA offered you a seat on a trip to the Moon, would you go? Why? / If aliens landed in your town tomorrow, what would you do first? / Which planet would you visit if you could? Why? / What food would you miss most if you lived on the space station for six months? / If it's clear tonight, what will you look for in the sky? / If you could take only three things to Mars, what would you take? / If you played soccer on the Moon, what would be different? / If we send humans to Mars, what problems will they have? / If you were the boss of a space agency, what would you spend money on first? / If you saw Earth from space, how do you think you would feel? / Do you think you will travel to space one day? What will you do if you go? / If scientists found a message from aliens, should we answer it?
- **L11** (🎡 Spin the Money Wheel!): If you earned 50 dollars this weekend, should you save it or spend it? / Should kids get money for good grades? Why or why not? / Should parents pay kids for doing chores? / What job would you like to try for just one day? / At what age should kids get their own phone? / Would you like to live in France or in the U.S. as an adult? Why? / What's something you'd like to buy but can't afford yet? / Do pro soccer players earn too much money? What should change? / Your friend always runs out of money. What advice would you give? / Would you like to be your own boss one day? What business would you start? / Is it better to have a job you love or a job that pays a lot? / What's the best thing you've ever bought with your own money?
- **L12** (🎡 Spin the “Have You Ever…?” Wheel!): Have you ever hit a ball with a baseball bat? How did it go? / Have you ever made a basket from really far away? / Have you ever been to a big stadium? Which one? / What's the best game you've ever watched? / Have you ever gotten hurt playing a sport? What happened? / Have you ever been skiing? Did you like it? / Which American sport would you most like to try? Why? / Have you ever met a famous athlete? Who would you like to meet? / Have you ever won a medal or a trophy? What for? / Have you ever played a sports video game that isn't soccer? / What's the hardest sport you've ever tried? / Is there a sport you've never tried but really want to?
- **L13** (🎡 Spin the Holiday Wheel!): What was the best gift you gave someone? Did they like it? / What did you eat on Christmas Eve? Was it better than last year? / What were you doing at midnight on New Year's Eve? / What time did you go to bed on New Year's Eve? / Did you spend more time on screens or outside this break? / Which do you think is better: a French Christmas or an American Christmas? / Did it snow where you were? What did you do? / Did you make a New Year's resolution? Will you keep it? / Which relatives did you see? Who was the funniest? / What was the best thing you played or watched over the break? / Was this break more relaxing or more tiring than fall break? / What's one thing you ate way too much of?
- **L14** (🎡 Spin the History Wheel!): If you lived in Paris in 1789, would you join the crowd at the Bastille? Why? / Is it fair for one king to make all the decisions for a whole country? / The American colonists shouted: “No taxation without representation!” What do you think it means? / Which French monument would you show an American tourist? When was it built? / What's the most important invention ever? Who was it invented by? / If you could protest against one rule today, which rule would it be? / Why do you think the Haitian Revolution is less famous than the French one? / Have you ever played a video game set in the past? What happened in it? / If you wrote a list of rights for kids, what would be right number one? / Which period of history would you visit for one day? What would you do? / The Statue of Liberty was a gift from France. What gift would you give the U.S. today? / Is history class boring or interesting? What would make it better?
- **L15** (🎡 Spin the Debate Wheel!): At what age should kids get their first phone? Why? / Should students be allowed to use AI for homework? / Are video games a waste of time, or can they teach you things? / What's the coolest thing you've just discovered online? / Would you rather be a famous YouTuber or a famous soccer player? Why? / Have you ever believed fake news? What happened? / Could you live without the internet for one week? What would you miss most? / In France, phones aren't allowed in middle school. Do you agree with that rule? / What's the best invention of the last 20 years? / Where do you get your news: TV, social media, or your parents? / What technology do you think will change the world next? / Do notifications help you, or do they drive you crazy?
- **L16** (🎡 Spin the Planet Wheel!): What's one thing every family should do to save water? / Should cars be banned in city centers? Why or why not? / If summers keep getting hotter, what will change in France? / What rule should your school make to be greener? / Would you eat less meat to help the planet? Be honest! / Should people stop taking planes for vacations? / What will happen if bees disappear? / What's something your family could stop buying? / Should huge events like the World Cup be greener? How? / If you were Minister of the Environment for one day, what would you change? / Is it OK to get a new phone every year? Why or why not? / Are you optimistic or pessimistic about the planet's future?
- **L17** (🎡 Spin the Future Wheel!): If you were famous, what would you be famous for? / When you're an adult, are you going to live in a city or in the countryside? / Would you rather have a job you love with a small salary, or a boring job with a huge salary? / Who is your role model? Why? / What do you think jobs will look like in 2050? / If you were a pro soccer player, which club would you play for? / Would you like to study in the U.S. one day? Why or why not? / What skill are you going to learn before you're 18? / If you were President of France for a week, what would you change first? / What job will you definitely NEVER do? Why not? / What do you think you'll be doing ten years from now? / If you could have any job for just one day, what would it be?

### D. Warm-up chat questions already asked

- **L5:** How was your week at school? / What's the first thing you're going to do on fall break? / Are you looking forward to anything special? / Do you have any homework over the break?
- **L6:** Hey Hugo, welcome back! How are you today? / How was your fall break? What was the best part? / Before the break, you made predictions. Did they come true? / Was there anything you wanted to do but didn't?
- **L7:** Hi Hugo! How's it going today? / Do you like mystery movies, books, or games? / Are you good at riddles and puzzles? / Did you ever lose something important? Where was it?
- **L8:** Hey Hugo! It's been three weeks! How are you? / What was the best thing you did while I was away? / What's the oldest thing in your house? / When you were little, what did you use to do every weekend?
- **L9:** Hi Hugo! How are you today? / What were you doing at this time last Friday? / When you think of the Middle Ages, what do you picture? / Do you know any famous people from the Middle Ages or the Renaissance?
- **L10:** How's it going today? / Do you ever look at the stars at night? / Do you think humans will live on Mars one day? / If you could ask an astronaut one question, what would you ask?
- **L11:** How are you today? / Do you get an allowance? / What was the last thing you spent money on? / What would you like to do as a job one day?
- **L12:** How's your week going? / Did you play or watch any soccer this week? / What sports do you do in P.E. at school right now? / Have you ever watched an American sport on TV?
- **L13:** Happy New Year! How are you? / How was your winter break? / What was the best gift you got? / Did you eat a galette des rois this year? Who got the fève?
- **L14:** How are you doing today, Hugo? / What are you studying in history class right now? / Is there an old building or monument near your home? / If you could ask one famous person from history a question, who would it be?
- **L15:** Hey Hugo, how's it going? / What's the last video you watched online? / Do you have a phone? What do you use it for most? / Do you think kids spend too much time on screens?
- **L16:** Hi Hugo! How has your week been? / Do you recycle at home? What goes in which bin? / How do you get to school: by car, by bus, by bike, or on foot? / What worries you most about the planet?
- **L17:** Hey Hugo! How are things going? / When you were little, what did you want to be? / What subject are you best at? Could it help you in a job one day? / Where do you think you'll live when you're 25?

### E. True-or-Silly facts already used (T = true, S = silly; the explanation carries the real fact)

- **L5** (🎃 True or Silly? Fall in America):
  - [T] In the U.S., “football” is played with an oval ball and helmets. — American football is huge in the fall — high school, college, and NFL games every weekend.
  - [S] Americans celebrate Thanksgiving in July. — Thanksgiving is the fourth Thursday in November.
  - [T] A carved pumpkin with a light inside is called a jack-o'-lantern. — Americans put them on their porches for Halloween.
  - [T] Many adults dress up in costumes for Halloween too. — Halloween parties for adults are very popular in the U.S.
  - [S] On Halloween, American schools are closed for two weeks. — There's no two-week fall break in most U.S. schools — that's a French thing! Some schools have a few days off.
  - [T] In America, the season after summer is called “fall.” — Because the leaves fall from the trees!
- **L6** (🇺🇸 True or Silly? American School Life):
  - [T] Many American high schools have their own football stadium and marching band. — Friday night high school football games are a big tradition in many U.S. towns.
  - [S] American students usually have a two-hour lunch break. — U.S. school lunch usually lasts about 20 to 30 minutes — much shorter than in France!
  - [T] Prom is a big formal dance for high school students, usually in the spring. — Students dress up in suits and gowns. It's a huge event in American high schools.
  - [S] American students usually go to school on Saturday mornings. — U.S. schools are closed on weekends. School is Monday to Friday.
  - [S] American students take the bac at the end of high school. — The bac is French! In the U.S., students earn a high school diploma, and many take the SAT or ACT for college.
  - [T] U.S. school buses are yellow so other drivers can see them easily. — That yellow-orange color is easy to see, even early in the morning or in bad weather.
  - [T] In the U.S., twelfth grade is the last year of high school. — Students in twelfth grade are called seniors. In France, that's terminale.
- **L7** (🔎 True or Silly? Real Mysteries):
  - [S] Sherlock Holmes was a real detective who lived in London. — He's a fictional character. The writer Arthur Conan Doyle created him in 1887.
  - [T] Stonehenge, in England, is more than 4,000 years old. — Its first parts are about 5,000 years old — and people still debate exactly why it was built.
  - [T] Even identical twins have different fingerprints. — Identical twins have almost the same DNA, but their fingerprints are still different.
  - [T] The Mona Lisa was once stolen from the Louvre and was missing for more than two years. — A man stole it in 1911. It was found in Italy in 1913.
  - [S] Scientists proved that the Bermuda Triangle makes ships disappear. — No proof at all! Experts say ships and planes don't disappear there more often than in other busy parts of the ocean.
  - [S] Agatha Christie, the famous mystery writer, was French. — She was English. But her famous detective, Hercule Poirot, is Belgian!
  - [T] Scientists still don't fully agree on why we dream. — There are several theories — memory, emotions, practice for real life — but no final answer yet.
- **L8** (🕰️ True or Silly? Life 100 Years Ago):
  - [T] Paris hosted the Summer Olympics in 1924 — exactly 100 years before Paris 2024. — Paris hosted the Games in 1900, 1924, and 2024.
  - [S] In the 1920s, most American families watched TV every evening. — Families didn't have TVs yet — they listened to the radio! TV came into homes much later, mostly after World War II.
  - [T] In 1920s France, primary school kids had Thursdays off, not Wednesdays. — The day off was Thursday for almost 90 years. It only moved to Wednesday in 1972.
  - [T] Sliced bread was first sold in stores in 1928. — It was first sold in Missouri in 1928. That's why Americans say something new is “the best thing since sliced bread!”
  - [S] French women could vote in the 1920s. — French women got the right to vote in 1944. American women got it earlier, in 1920.
  - [T] The first Winter Olympics took place in Chamonix, France, in 1924. — Chamonix, in the French Alps, hosted the very first Winter Games.
  - [S] In 1926, teenagers used to send each other text messages by telegraph. — Totally silly! A telegram was for important news and cost money per word. Teenagers wrote letters or talked in person.
- **L9** (🏰 True or Silly? Middle Ages & Renaissance):
  - [S] Most educated people in the Middle Ages thought the Earth was flat. — That's a myth! Educated people knew the Earth was round — Greek scholars had shown it more than 1,500 years earlier.
  - [T] The Hundred Years' War between France and England actually lasted 116 years. — It went from 1337 to 1453 — with some long breaks in the fighting.
  - [T] Before 1492, nobody in Europe had ever eaten a potato or chocolate. — Potatoes, tomatoes, corn, and chocolate all came from the Americas after Columbus's voyages.
  - [S] Michelangelo painted the Sistine Chapel ceiling lying on his back. — Another myth! He painted standing up on a scaffold, bending his head back — for about four years.
  - [T] Leonardo da Vinci, an Italian, died in France. — King Francis I invited him to France. He spent his last years in Amboise — and that's one reason the Mona Lisa is in the Louvre.
  - [S] Christopher Columbus knew he had found a new continent. — He believed he had reached islands near Asia — that's why he called the people there “Indians.”
  - [T] The Bayeux Tapestry, which tells the story of the Battle of Hastings, is about 70 meters long. — It was made about 950 years ago. Fun fact: it's actually embroidery, not a real tapestry!
- **L10** (🌌 True or Silly? Space Facts):
  - [T] A day on Venus is longer than a year on Venus. — Venus turns very slowly: one spin takes about 243 Earth days, but one trip around the Sun takes only about 225.
  - [T] Sunlight takes about eight minutes to reach Earth. — So when you look at the Sun, you see it as it was about eight minutes ago!
  - [S] You can clearly see the Great Wall of China from the Moon. — That's a famous myth! From the Moon, you can't see any single human-made building.
  - [S] Mars is red because it's extremely hot. — Mars is actually very cold. It's red because its dust contains iron oxide — basically rust!
  - [T] Saturn is less dense than water — in a giant bathtub, it would float! — Its average density is lower than water's. Of course, no bathtub is that big!
  - [S] Venus is the closest planet to the Sun. — Mercury is the closest. But Venus is the HOTTEST planet, because its thick clouds trap the heat.
  - [T] Astronauts can get a little taller in space. — Without gravity, their spine stretches — some grow about 2 inches (5 cm). They shrink back on Earth.
  - [T] The Moon is moving slowly away from Earth. — About 1.5 inches (3.8 cm) every year — about as fast as your fingernails grow.
- **L11** (💸 True or Silly? Money Around the World):
  - [T] All U.S. paper bills are the same size, from $1 to $100. — Euro bills get bigger as the value goes up — U.S. bills don't!
  - [T] In France, the law gives workers at least five weeks of paid vacation a year. — Yes — five weeks by law. That's one of the most generous systems in the world.
  - [S] In the U.S., the law gives every worker four weeks of paid vacation. — There's no national law for paid vacation in the U.S. Many companies give about two weeks.
  - [S] The euro is used in every country in Europe. — No! The U.K. uses the pound and Switzerland uses the franc, for example.
  - [T] Most of the faces on U.S. bills are former presidents. — Most of them! But Alexander Hamilton ($10) and Benjamin Franklin ($100) were never presidents.
  - [T] In most U.S. stores, the price on the tag doesn't include sales tax. — The tax is added at the register, so you pay a little more. In France, the TVA is already in the price.
  - [S] In the U.S., leaving a tip at a restaurant is considered rude. — It's the opposite! People usually tip 15 to 20%, and servers count on tips.
  - [T] Making one U.S. penny costs more than one cent. — It costs almost four cents to make one — that's one reason the U.S. stopped making new pennies.
- **L12** (🏈 True or Silly? American Sports):
  - [T] The Super Bowl is the final game of the NFL season. — It's the championship game, and one of the most-watched TV events in the U.S. every year.
  - [T] Basketball was invented in the U.S. — by a Canadian! — James Naismith, a Canadian teacher, invented it in Massachusetts in 1891.
  - [S] A baseball game always lasts exactly 90 minutes. — Baseball has no game clock! A game usually lasts between two and a half and three hours.
  - [S] In American football, players mostly move the ball with their feet. — They mostly carry it and throw it with their hands. Only the kickers use their feet.
  - [T] An ice hockey team has six players on the ice, including the goalie. — Five skaters plus one goalie.
  - [S] In the NBA, a shot from very far behind the 3-point line is worth 4 points. — Even from the middle of the court, it's still 3 points.
  - [T] The U.S. co-hosted the 2026 soccer World Cup with Canada and Mexico. — It was the first World Cup with 48 teams.
  - [T] The US Open tennis tournament is played in New York. — It's one of the four Grand Slam tournaments, like Roland-Garros in Paris.
- **L13** (🎄 True or Silly? Holidays Around the World):
  - [T] On New Year's Eve, a giant ball drops in Times Square, New York, at midnight. — Millions of people watch the “ball drop” on TV every year.
  - [T] In France, kids traditionally put their shoes by the fireplace for Père Noël. — American kids use stockings instead.
  - [T] The galette des rois is eaten for Epiphany, in January. — Whoever finds the fève becomes king or queen for the day.
  - [T] American kids often leave cookies and milk out for Santa. — Some also leave carrots for the reindeer!
  - [S] In December, it's winter everywhere on Earth. — In Australia and Brazil, December is summer! Some people spend Christmas at the beach.
  - [S] Santa Claus's red-and-white look was invented by a French company. — Red Santas already existed in American drawings. Coca-Cola ads in the 1930s made that image famous worldwide.
  - [S] In the U.S., kids usually go back to school on New Year's Day. — New Year's Day is a national holiday in the U.S. Schools usually start again a few days later.
  - [T] The tradition of the Christmas tree came to America from Germany. — German immigrants brought it to the U.S. in the 1800s.
- **L14** (🏛️ True or Silly? Revolution Facts):
  - [T] When the Bastille was stormed in 1789, only seven prisoners were inside. — It's true! The crowd mostly wanted the gunpowder stored there. The Bastille was a symbol of the king's power.
  - [S] The American Revolution started after the French Revolution. — The American Revolution came first (1775–1783). The French Revolution started in 1789.
  - [T] A young French nobleman, Lafayette, fought in George Washington's army. — Lafayette was only 19 when he arrived in America in 1777. Americans still call him a hero.
  - [S] The metric system (meters, kilograms) was created in Britain. — It was created in France during the Revolution, in the 1790s. Funny thing: the U.S. still mostly uses feet and pounds!
  - [T] Haiti was the first country founded by people who freed themselves from slavery. — In 1804, after a 13-year revolution, Haiti became independent — the first country born from a successful revolt of enslaved people.
  - [T] The guillotine was named after a French doctor called Guillotin. — Dr. Guillotin suggested using a machine for executions — but he didn't build it himself.
  - [T] The Marseillaise got its name because volunteers from Marseille sang it in Paris. — It was written in 1792 in Strasbourg, but soldiers from Marseille made it famous when they marched into Paris.
  - [S] Napoleon was much shorter than most men of his time. — That's a myth! He was about 1.69 m (5 feet 7 inches) — normal for his time. French inches were longer than English inches, which confused people.
- **L15** (🤖 True or Silly? Tech Edition):
  - [T] The World Wide Web was invented at CERN, a lab on the border between France and Switzerland. — A British scientist, Tim Berners-Lee, invented it there in 1989.
  - [S] The first iPhone came out in 2015. — It came out in 2007 — before you were born!
  - [T] The word “emoji” comes from Japanese. — E = picture, moji = character. One of the first emoji sets was made in Japan in 1999.
  - [S] The internet and the World Wide Web are exactly the same thing. — The internet is the giant network of computers. The Web (websites) is just one thing that runs on it — like email or online games.
  - [T] Netflix started by sending DVDs to people in the mail. — It started in 1997. Streaming came about ten years later.
  - [T] Before the internet, France had its own online network called the Minitel. — Millions of French homes used it from the 1980s. It was shut down in 2012.
  - [T] Minecraft is the best-selling video game of all time. — It has sold more than 300 million copies.
  - [S] The first text message ever sent said “Happy New Year!” — It said “Merry Christmas” and was sent in the U.K. in 1992.
- **L16** (🌊 True or Silly? Planet Facts):
  - [T] Tiny ocean plants called phytoplankton make about half of the oxygen on Earth. — Scientists estimate that ocean plankton produce around 50% of our oxygen.
  - [S] The Great Pacific Garbage Patch is a solid island of trash you can walk on. — It's mostly tiny pieces of plastic floating in the water, like a cloudy soup — you can't walk on it.
  - [T] Glass can be recycled again and again without losing quality. — A glass bottle can become a new bottle over and over.
  - [T] Most of France's electricity comes from nuclear power plants. — Around two-thirds of it — a bigger share than in any other country.
  - [S] French stores have been giving out free plastic bags at the checkout since 2016. — It's the opposite: single-use plastic bags at the checkout were banned in France in 2016.
  - [T] Polar bears need sea ice to hunt seals. — When the ice melts earlier in the year, they have less time to hunt.
  - [T] The Paris Agreement on climate was signed by almost every country in the world. — It was adopted in Paris in 2015. Countries agreed to try to keep global warming well below 2°C.
  - [S] Turning off the faucet while you brush your teeth doesn't save any water. — A running faucet can waste several liters every minute — that adds up fast!
- **L17** (🎓 True or Silly? Future & Jobs):
  - [T] To become President of the United States, you must be at least 35 years old. — It's written in the U.S. Constitution.
  - [S] To run for President of France, you also must be at least 35. — In France, the minimum age is just 18!
  - [T] Thomas Pesquet is a French astronaut who has lived on the International Space Station. — He went to the ISS twice: in 2016–2017 and in 2021.
  - [T] Pilots who fly international flights must be able to speak English. — English is the international language of aviation, for pilots and air traffic controllers.
  - [S] Bill Gates finished his degree at Harvard before he started Microsoft. — He left Harvard to start Microsoft in 1975. Harvard finally gave him an honorary degree in 2007!
  - [T] In Paris, the firefighters are soldiers in the French Army. — The Paris Fire Brigade (Brigade de sapeurs-pompiers de Paris) is a unit of the French Army.
  - [T] In France, you can start learning to drive with a parent at 15. — It's called « la conduite accompagnée ». And since 2024, you can get your license at 17!
  - [S] In the U.S., teens can't have any job until they're 18. — Many American teens get their first job at 14, 15 or 16 — in restaurants, in stores, or babysitting.

### F. This-or-That / Would-You-Rather pairs already used

- **L5:** No video games for the whole break OR No phone for the whole break / Spend a night in a haunted house OR Hold a giant spider for 1 minute / Watch your team win the final in the stadium OR Meet your favorite player for 10 minutes / A 10-hour road trip to an amazing place OR Stay home and do whatever you want / Trick-or-treat in America OR A free day at Disneyland Paris / Sleep until noon every day OR Get up early and have extra free time
- **L6:** Ride a yellow school bus every day OR Bike to school every day, rain or shine / 30-minute lunch and finish school at 3 p.m. OR Two-hour lunch and finish school at 5 p.m. / Watch a Friday night high school football game OR Watch a PSG match at the Parc des Princes / A big allowance, but lots of chores OR No allowance and no chores / An 11-week summer vacation, but no Wednesday afternoons off OR An 8-week summer vacation, plus Wednesday afternoons off / Your own locker at school OR No locker, but a lighter schedule
- **L7:** Always know when someone is lying OR Always find anything you lose / Do an escape room with your friends OR Help the police solve a real mystery / Be a famous detective like Sherlock Holmes OR Be a famous thief who never gets caught / Always guess the ending of every movie OR Never be able to guess any ending / Have a perfect memory OR Always know what people are feeling / Solve 100 riddles in one day OR Finish one 5,000-piece puzzle
- **L8:** Spend a day in Paris in 1926 OR Spend a day in New York in 1926 / Watch a silent movie with a live pianist OR Watch a new movie on a tiny phone screen / Write letters and wait two weeks for an answer OR Have a phone but no internet / Ride a horse to school OR Ride a bike 10 kilometers to school / School on Saturday morning, but Thursdays off (1920s France) OR Today's French school week / Live one month with no fridge OR Live one month with no internet
- **L9:** Be a knight in training OR Be a monk copying books all day / Live in a cold castle with no heating OR Live in a warm peasant house — with the animals inside / Sail around the world with Magellan's crew (three years at sea) OR Stay in Florence and watch Leonardo da Vinci paint / Meet Joan of Arc OR Meet Michelangelo / Wear full armor for a whole day OR Eat only medieval food for a week — no potatoes, no chocolate! / Be the first person to read a printed book OR Be on Columbus's ship when it reached the Americas
- **L10:** Spend a week on the space station OR Spend a week in a submarine at the bottom of the ocean / Meet a friendly alien OR Meet a real dinosaur / Be the first person to walk on Mars OR Be the 13th person to walk on the Moon / No internet for a month OR Eat only astronaut food for a month / Know what's inside a black hole OR Know for sure if aliens exist / Play soccer on the Moon OR Play soccer weightless on the space station
- **L11:** Get 1,000 dollars today OR Get 10 dollars a day for a whole year / Be a pro soccer player with a normal salary OR Be a millionaire with a boring office job / A job with five weeks of vacation, like in France OR A job that pays double, with only two weeks of vacation / Test new video games all day OR Taste new snacks all day for a food company / Save all your birthday money OR Spend it all on the same day / Live with your parents until 25 and save a lot OR Move out at 18 and pay rent
- **L12:** Be super tall and play in the NBA OR Be average height and play for Real Madrid / Play one game of American football with real tackles OR Play one game of ice hockey against pros / Catch a home run ball in the stands OR Get a high five from an NBA star / Watch the Super Bowl live in the stadium OR Watch the Champions League final live / Win an Olympic gold medal in a sport nobody watches OR Be a famous soccer player who never wins a trophy / Be a pro skateboarder OR Be a pro surfer
- **L13:** Open all your gifts on Christmas Eve OR Open them on Christmas morning, like many Americans / Spend New Year's Eve in Times Square in the freezing cold OR Spend it at home with pizza and a movie / Eat a giant American turkey dinner OR Eat a French réveillon with oysters and a bûche de Noël / Spend a week skiing in the Alps OR Spend a week on a warm beach in Florida / Get the fève every single year OR Get one extra gift every year / Wear an ugly sweater to school for a whole day OR Sing a Christmas song alone in front of your class
- **L14:** Be a king or queen in 1789 OR Be a revolutionary in 1789 / Sign the Declaration of Independence OR Be there when the Bastille was stormed / Write the laws of a new country OR Lead the army of a new country / Travel back to 1789 for one day OR Travel to the year 2100 for one day / Learn history only from video games OR Learn history only from books / Know one big secret from the past OR Know one big event from the future
- **L15:** No phone for a month OR No TV or streaming for a month / Have one million followers OR Have ten really close friends / An AI robot that does your homework OR An AI robot that cleans your room / Only play old video games from the 1990s OR Only play brand-new games — but just one hour a week / Always know when someone is lying online OR Understand every language on the internet / Live in a world with no internet OR Live in a world with no electricity after 8 p.m.
- **L16:** Bike 6 miles (10 km) to school every day OR Take a bus ride that lasts an hour / Never eat meat again OR Never eat chocolate again / Take 2-minute cold showers OR Turn off all screens at 8 p.m. / Spend a week in a tiny cabin in the forest OR Spend a week in a high-tech eco-city / Save the whales OR Save the bees / No plane trips for 10 years OR No car for 1 year
- **L17:** Be a pro soccer player for 5 years OR Be a doctor for 40 years / Live in New York OR Live in a small town by the sea in France / Be the first person on Mars OR Discover a new animal in the deep ocean / Be the boss of a huge company OR Work for yourself, doing what you love / Study for 10 more years and get a great job OR Start working at 18 and learn on the job / Know exactly what your job will be OR Be surprised by your future

### G. Sentence Builder model sentences already used

- **L5:** I'm going to stay up late for a gaming tournament. | I think it will probably rain on the first weekend. | We might go to an amusement park with my friends. | I'm really looking forward to the sleepover on Friday. | I'm not going to think about school at all!
- **L6:** I thought I would sleep in, but I got up early. | We didn't go to the haunted house because it rained. | French school days are longer than American school days. | Soccer is less popular in the U.S. than in France. | My cousin and I both slept until noon during the break. | My break was more relaxing than my first weeks of school.
- **L7:** There are muddy footprints, so the dog must be inside. | It can't be Leo, because he was in London all week. | The thief might be someone who works at the museum. | Every clue points to the butler, but he has an alibi. | That can't be true, so you must be joking! | She might be lying, so let's look for more evidence.
- **L8:** 100 years ago, families used to keep food in an icebox. | Nowadays, almost every teenager has a phone. | Did your grandparents use to have a TV when they were kids? | In silent movies, a pianist used to play the music. | People didn't use to call their friends every day. | In 1924, Paris hosted the Olympics.
- **L9:** Columbus was looking for Asia when he reached the Americas. | The Black Death spread while the Hundred Years' War was going on. | The plague killed millions of people in just a few years. | Gutenberg's printing press made books much cheaper and easier to find. | What were you doing when the fire alarm rang? | Joan of Arc was only seventeen when she led the French army.
- **L10:** If it's clear tonight, we'll see the Moon's craters. | If I could visit any planet, I would choose Saturn. | If aliens called me, I would answer in English. | If it doesn't rain, I'll watch the launch online. | If I kicked a ball on the Moon, it would fly far. | If I were an astronaut, I wouldn't be scared at all.
- **L11:** You should save a little money every week. | You shouldn't spend all your allowance on the first day. | I'd like to work for a video game company one day. | We should make a budget before we go shopping. | What should I do with my birthday money? | I'd like to travel the world before I buy a car.
- **L12:** Have you ever hit a home run? | I've never watched a whole American football game. | I've been to the Parc des Princes twice. | That was the best game I've ever played! | I tried tennis last summer, but I didn't like it. | How many trophies has your team won this year?
- **L13:** I got a new soccer jersey from my grandparents. | We stayed up until one in the morning on New Year's Eve. | I think our Christmas dinner was longer than an American one. | It didn't snow, so we played video games all day. | This break was more relaxing than fall break. | My little sister got the fève, so she was the queen!
- **L14:** In 1789, the Bastille was stormed by Parisians. | The Declaration of Independence was signed in 1776. | The Statue of Liberty was designed by a French sculptor. | The Haitian Revolution was led by Toussaint Louverture. | Louis XVI and Marie Antoinette were executed in 1793. | Was the Eiffel Tower built for the Revolution's 100th anniversary?
- **L15:** I've just downloaded the new update, and it's amazing! | I agree with you, but I think screens are addictive. | I disagree because video games can teach you teamwork. | In my opinion, phones shouldn't be allowed in class. | I've never posted a video online — not yet, anyway! | Have you ever shared a story that was fake news?
- **L16:** We mustn't waste water when we brush our teeth. | If we recycle more, there will be less trash. | You should ride your bike instead of taking the car. | If bees disappear, we won't have as much fruit. | Big companies must reduce their pollution as soon as possible. | If we don't act now, sea levels will keep rising.
- **L17:** I'm going to work hard to get into a good high school. | I think I'll probably live in a big city one day. | I might become an engineer, or maybe a soccer coach. | If I were rich, I would buy my parents a house. | If I spoke five languages, I would travel all over the world. | If I work hard, I will reach my goals.

### I. Story-maker (plan) frames and Big Talk topics already used

- **L5:** plan “🗓️ Design Your Perfect Fall Break Day”: First, I'm going to … → After that, I'll probably … → In the evening, I might … → Finally, I'm going to … · talk: Talk for one minute about your fall break. Can you check all six?
- **L6:** plan “🗓️ My Day as an American Teen (Yesterday!)”: In the morning, I … → At lunch, I … → After school, I … → That night, I … · talk: Talk for one minute: your break + France vs. the U.S. Can you check all six?
- **L7:** plan “🗝️ Write Your Own Mystery”: Last night, someone stole … → The only clue was … → The detective thought it must be … → But in the end, the thief was … · talk: Solve your mystery from the story slide out loud — or invent a new one. Can you check all six?
- **L8:** plan “🕰️ My Time-Travel Story: Then & Now”: 100 years ago, kids used to … → One day, my grandparents … → Nowadays, I usually … → If you ask me, … · talk: Talk for one minute: life 100 years ago and life now. Can you check all six?
- **L9:** plan “⏳ Time Travel Story: A Day in 1450”: When I landed in the year 1450, I was standing … → While I was looking around, I met … → Suddenly, while we were talking, … → In the end, I … · talk: Talk for one minute about the Middle Ages and the Renaissance. Can you check all six?
- **L10:** plan “🛸 Plan Your Mission to Mars”: If I went to Mars, I would … → During the months in space, I would … → After landing, the first thing I would do is … → Back on Earth, I would … · talk: Talk for one minute: Would you go to space? Can you check all six?
- **L11:** plan “📅 Plan Your First Paycheck”: To earn money, I'd like to … → First, I should save … → With the rest, I'd like to … → But I definitely shouldn't … · talk: Talk for one minute: How should a 12-year-old manage money? Can you check all six?
- **L12:** plan “🏟️ Your Ultimate American Sports Day”: I've never … → Then I'll go to … → At the stadium, I'll eat … → It'll be the best day I've ever had, and I'll … · talk: Talk for one minute: your life in sports. Can you check all six?
- **L13:** plan “📸 Tell Your Winter Break Story”: For Christmas, we … → My favorite gift was … → On New Year's Eve, I … → Overall, this break was … · talk: Talk for one minute about your winter break. Can you check all six?
- **L14:** plan “🏛️ Design Your Revolution Museum”: In the first room, you'll see … → In the second room, there's … → In the gift shop, you can buy … → On opening day, the ribbon is cut by … · talk: Talk for one minute about one revolution. Can you check all six?
- **L15:** plan “🎬 Record Your Tech Review”: Hey everyone! I've just … → In my opinion, it's … → But my friend disagrees because … → So before you buy anything, … · talk: Debate for one minute: “Should kids under 15 be allowed on social media?” Can you check all six?
- **L16:** plan “🏙️ Design a Greener Town”: In my green town, people must … → People mustn't … → Everyone should … → If everyone does this, … · talk: Give a one-minute speech: “How to save the planet.” Can you check all six?
- **L17:** plan “🗺️ Map Your Future”: When I'm 18, I'm going to … → At 25, I think I'll probably … → I might also … → And if I were a millionaire, I would … · talk: Talk for one minute: “The future me.” Can you check all six?

### J. Named characters with age and home town found anywhere in the lesson data

- L5: Max, 13, from Texas
- L6: Jake, 13, from Ohio
- L7: Ava, 12, from Seattle
- L8: Walter, 88, from Ohio
- L9: Noah, 13, from Boston
- L10: Ava, 13, from Florida
- L11: Jayden, 14, from Ohio
- L12: Liam, 12, from Chicago
- L13: Emma, 13, from Minnesota
- L14: Jayden, 13, from Philadelphia
- L15: Olivia, 12, from Seattle
- L16: Ava, 12, from Portland
- L17: Marcus, 13, from Chicago

## 9. Running time and pacing

- The slide minutes of every existing lesson add up to **51 minutes** (2 + 4 + 5 + 6 + 5 + 5 + 5 + 4 + 3 + 4 + 4 + 3 + 1). The plan describes Hugo's lesson as **30 minutes**. Both cannot be true. Nothing in the page enforces time, and Next is never locked, so Jonathan can skip slides, but a writer should not decide which. Until the main plan settles it, write the full 13 slides with the existing minutes; `ee_validate.py` warns if the total leaves 49–53.
- Stars: the page can award up to 48 by itself (vocab 1, sort 10–12, builder 12, mcq 6–7, tos 7–8, plan 1, two truths 3, talk 6); Jonathan adds +1 for each full sentence. Gold is 42. Keep the item counts in the ranges of section 3 so the medals stay reachable.
- Speaking load grows inside each lesson: starters (slide 2) → two-sentence answers (4) → single sentences built and corrected (5–7) → defended opinions (8) → a retold four-part text (10) → three free sentences (11) → one minute alone (12). The plan's stage targets ride on slides 8, 10, 11 and 12; raise the demand there (longer frame on `tot`, longer `conn` chains on `plan`, a harder checklist on `talk`) rather than by adding slides.

## 10. Before you hand a lesson in

```
python3 /home/claude/work/ee/ee_validate.py hugo/Hugo_Lesson<N>_<Name>.html          # add --final for the last lesson of the course
NODE_PATH=$(npm root -g) node /home/claude/work/ee/ee_test.js hugo/Hugo_Lesson<N>_<Name>.html
```

`ee_validate.py` checks the fixed blocks byte for byte, the noindex tag, the protection notice, the word "session", the British-spelling list, typing fields, audio files, every data block, other students' names and the certificate rule. `ee_test.js` opens the page at 1280×800 and 390×844, plays every slide with the right answers taken from `L`, and fails on any console error, failed request, sideways overflow or unreachable last slide. Both must print `OK`. Then read the lesson once in the browser as Jonathan would run it: the scripts cannot judge whether a fact is true, whether a builder sentence has a second valid order, or whether the French is good.

House rules from the approved plan, in one place: American English; the word "lesson", never "session"; never name another student; no medical or learning history; no holiday wording or dates in the hello and goodbye text; facts true and checkable, no invented statistics, no recent sports results; no audio of any kind for this student; French typed the way the existing lessons type it (accents, « guillemets » with a space inside, a space before ! ? : and straight apostrophes).
