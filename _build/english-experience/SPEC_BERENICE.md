# SPEC — Bérénice's episodes (Season Two, Episodes 17–33)

Bérénice is a teenager and a swimmer. Her course is a talk show: each lesson is an "episode" with a teen guest. Jonathan shares his screen on Zoom and clicks everything; Bérénice only talks. Read `PLAN.md` first for the seventeen topics and the three stages ("Tell the story", "Argue it", "Host it"). This spec says how to build an episode that cannot be told apart from Episodes 5–16 in structure.

Studied closely: Episodes 14, 15 and 16. Skimmed: Episodes 5, 9 and 12. All data shapes below were read from the engine code, not guessed.

A note on words: the files, the `<title>` and the header strip say "Lesson 16"; the slides and the course page say "Episode 16" and "Season One". Keep both habits exactly as they are (section 7).

## 1. Template, and what you may touch

**Copy this file:** `berenice/Berenice_Lesson16_LookingBackMovingForward.html` (the newest lesson). Save the copy under the new name (section 7) and change exactly two lines:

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

I compared the files: for this student the CSS, the page shell, the engine and the protection notice are byte-identical in every lesson from Lesson 6 to the newest one (for Bérénice this holds from Lesson 5 on). `ee_validate.py` re-checks this on every new file.

**The `const L = …;` line.** It is strict JSON written on ONE physical line and ended with `;`:

```
const L = {"brand": "Bérénice • Lesson 17", "student": "Bérénice", "lesson": "Lesson 17 — <Title>", "slides": [ … ]};
```

- Double quotes only, no trailing commas, no comments, no line breaks, `true` / `false` in lower case. The easiest safe way is to build the object in a scratch script and print it with `json.dumps(obj, ensure_ascii=False)`; that reproduces the spacing of the existing files (`", "` and `": "`).
- Inside the text use curly quotes “like this” for English and « guillemets » for French, as the existing lessons do. There is not a single escaped `\"` in the newest lessons; keep it that way.
- **Escaped fields (plain text only):** almost everything, including every French string. The engine passes them through `esc()`, so a tag such as `<b>` would show on screen as text.
- **Raw fields (inserted as HTML):** every slide `title`, `sub` and `tutor`, the intro `emojis`, the first half of each intro `how` pair, and every emoji field (`e`, `icon`, `hub`, tier emoji). Do not put `<` or `>` in them. A bare `&` is fine (existing titles have it).
- The header strip reads `L.brand` (top left), `L.student` (Name) and `L.lesson` (Lesson). The date shown is today's date, written by the engine as MM/DD/YYYY.

## 2. The 13 slides, in order

Every existing episode (5–16) has exactly these 13 slides in this order. Keep the order and the types. Minutes are those of Episodes 13–16.

| # | `type` | What it is for | min |
|---|---|---|---|
| 1 | `intro` | "Season …, Episode N" line, today's guest in one sentence, the "I can…" goal. Tutor note = guest brief + targets. | 2 |
| 2 | `chat` | Warm-Up Chat: 4 questions with starters; she asks Jonathan back. | 4 |
| 3 | `vocab` | 12 flip cards; examples are about the guest. | 4 |
| 4 | `wheel` | The episode's wheel: 12 questions, at least three sentences per answer. | 5 |
| 5 | `sort` | Grammar sort: the episode's target as 2–3 buckets, sentences about the guest and about her. | 5 |
| 6 | `builder` | Sentence Builder Pro: 6 sentences that retell the guest's story with the target. | 4 |
| 7 | `mcq` | Story check + grammar traps: what the guest meant, and which sentence is correct. | 5 |
| 8 | `tot` | Would You Rather / This or That: defend a choice with two reasons. | 3 |
| 9 | `tos` | True or Silly: facts from the guest's world, or about English. | 3 |
| 10 | `plan` | Story maker: four parts chained into a short speech she then delivers in her own words. | 4 |
| 11 | `ttl` | Two Truths and a Lie: find the guest's lie, then her own three sentences. | 3 |
| 12 | `talk` | "On Air": the long turn, against a 6-line checklist. | 4 |
| 13 | `victory` | "That's a Wrap": stars, medal, and a teaser for the next episode and guest. | 1 |

Total on the slides: **47 minutes** for a 45-minute lesson (Episodes 5–12 put 5 minutes on vocabulary and total 48).

## 3. Every slide type in this engine: data shape, rules, pitfalls

Every slide object has `"type"`, `"min"` (whole minutes, shown as "⏱ about N min"), `"title"`, `"sub"` + `"subFr"` (instruction line and its French) and `"tutor"` (English notes for Jonathan, hidden under "Tutor notes"). French is always supplied in a sibling field: `fr`, `…Fr`, `afr`, `ofr`, or as the last string of a pair. It is shown in a lighter line under the English and can be hidden with the **FR: ON / OFF** button (it starts ON).

Nothing in this engine is typed and nothing is spoken by the computer. Every activity is a tap by Jonathan while the student talks.

**intro**
```
{"type":"intro","min":2,"title":"…","sub":"…","subFr":"…","emojis":"🚀🎓⚽💼🌟",
 "goal":"I can …","goalFr":"Je peux …",
 "how":[["⭐ Full sentence = star","Phrase complète = étoile"],["…","…"],["…","…"]],"tutor":"…"}
```
Shows the emoji row, the "🎯 Today's goal" box and three "how it works" lines. `goal` always starts with "I can". Exactly three `how` pairs. The tutor note of the intro carries the lesson brief: target patterns, French-speaker traps, and for Bérénice the guest's full story ("Guest: Noah Petit, 16, from Strasbourg — …").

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
`c` is the index of the one right answer. The answers are NOT shuffled, so spread the right answer over positions 0, 1 and 2 across the questions. A wrong tap shows `no["<index>"]` (write one for each wrong answer); the student can try again, but the ⭐ is only for a first-try answer. `ofr` holds the French under each answer: in Bérénice's lessons it is filled in for comprehension questions about the guest and left as `["","",""]` for grammar-trap questions, where the French would give the answer away (11 of the 18 questions in Episodes 14–16 are empty).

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
{"type":"ttl",…,"example":{"who":"Noah Petit, 16, from Strasbourg","lines":["…","…","…"],"lie":2,"why":"…","linesFr":["…","…","…"],"whyFr":"…"},
 "turn":"Your turn! Tell Jonathan 3 sentences about … (2 true, 1 lie).","turnFr":"…"}
```
A practice round with an invented character: three sentences, `lie` is the index (0–2) of the false one, and the lie must be detectable from the sentence itself or from the lesson, as in the existing ones. Finding it = +1 ⭐. Then the student's own three sentences, scored with two fixed buttons: "😎 Bérénice fooled Jonathan! (+2 ⭐)" and "🔎 Jonathan found the lie (+1 ⭐)". In this engine the first name on the button is taken from `L.student`. For Bérénice the practice round is always spoken by the episode's guest, and the lie is something that contradicts the guest's story.

**talk** (Big Talk checklist)
```
{"type":"talk",…,"items":[["Use “going to” for a plan.","Utilise « going to » pour un projet."] ×6]}
```
Six things to do in one stretch of speaking; a tap ticks a line (+1 ⭐). This is the home of the plan's "stretch sentence" and of the longer turns (one sentence → a few linked sentences → a short talk the student leads): put the stretch sentence in as one of the six lines and say so in `sub`.

**victory**
```
{"type":"victory","min":1,"title":"🏆 …, Bérénice!","sub":"…","subFr":"…","tiers":[[0,"🌟","Rookie"],[18,"🥉","Bronze"],[30,"🥈","Silver"],[42,"🥇","Gold"]],"msg":"See you next week! …","msgFr":"À la semaine prochaine ! …","tutor":"…"}
```
Shows the medal for the stars earned when the slide opens, the tier list and the goodbye line. Keep the tiers exactly as written here. Per the plan, the goodbye must not carry holiday or date wording; "See you next week!" is fine. Existing lessons say "See you next time! Next episode: “…” — …" with "À la prochaine ! Prochain épisode : …".

**What the page does on its own:** the **+1 ⭐ Full sentence** button in the top bar (Jonathan's main scoring tool), confetti on every star, the FR switch, the progress bar, dots that jump to any slide. Next is never locked, so a slide can be skipped. Nothing is saved: a reload starts the lesson again at zero stars.

## 4. Audio and voice

None. Bérénice's episodes contain no sound of any kind: no browser speech, no audio element, no sound file. Jonathan is the voice. Do not add audio files, do not add speech code (the engine is fixed), and do not use any paid voice service.

## 5. The talk-show and guest frame (and the wheel)

The talk show is not a separate component. It is a way of writing the same 13 slides, and the guest is threaded through seven of them. To match Episodes 13–16:

1. **Invent one guest per episode:** a teenager of 15–16 with a first name, a family name, a home town and ONE small true-to-life story that naturally needs the episode's grammar (Noah used to avoid speaking up and now runs his team's meetings → present perfect and "used to"). Seasons so far used guests from abroad (Episodes 5–11) and then from French cities (12–16).
2. **Slide 1, `title` and `sub`:** follow Episodes 13–16: the title is the episode name between two emojis ("⏳ Then vs. Now 🔄") and the sub line is "Season Two, Episode 17 — today's guest …" with `subFr` "Saison 2, épisode 17 — l'invité(e) du jour …", a one-sentence hook that does not give the name. (Episodes 5–12 did it the other way round: title "🎬 Season One, Episode 5: What Happens If…?" and sub "Today's guest: Diego Fernández, 15, from Buenos Aires. …". Use the newer form.)
3. **Slide 1, `tutor`:** the full guest brief starting "Guest: First Last, age, from Town — story…", then "Targets: …". Everything later in the episode must agree with this brief.
4. **Slide 3:** several vocabulary examples are sentences about the guest.
5. **Slides 5 and 6:** sort and builder sentences are about the guest, about Bérénice ("So far, Bérénice ___ …") and about everyday teen life.
6. **Slide 7:** the first questions check that she understood the guest ("What does he mean?"); the rest are grammar traps.
7. **Slide 9:** the title often carries the guest's world ("🇦🇷 True or Silly? Diego's World").
8. **Slide 11:** the practice round is the guest speaking; the lie contradicts the brief.
9. **Slide 13, `msg`:** a teaser, "See you next time! Next episode: “Title” — one line about the next guest." It must name the real next episode from the plan.

The plan asks for longer conversations and topics beyond swimming and school. The frame supports that through the wheel's sub line ("answer with at least THREE sentences"), the two-reason rule on slide 8 and the "On Air" checklist on slide 12. The plan's "she tells one full story for 60–90 seconds" (Episode 23), the "two-minute turn" (31) and "she interviews Jonathan" (33) are all slide-12 checklists plus a wheel whose questions she asks; no new slide type is needed for them.

**The wheel** is the `wheel` slide (slide 4), drawn by the engine from `items`: one colored segment per question with its emoji and number; `hub` is the emoji in the middle. SPIN turns for about 4 seconds, then shows the question, "Start with: “…”" (`st`, English only) and the French question. Each question comes up once before any repeats. Write 12 questions; none may repeat list C in section 8. The course page promises "🎡 Conversation Wheel every episode". The stand-alone `berenice/KCE_ThisOrThat_Berenice_S1.html` and `conversation-wheel/…` pages are separate tools that no episode links to.

## 6. Completion certificate, and "course finished" wording

**There is no certificate in this engine.** The `victory` slide shows a medal, the star count, the tiers and one goodbye line, nothing else. The plan puts a completion certificate on Episode 33. That needs new code and new CSS, which the "fixed blocks" rule forbids, so it has to be decided before Episode 33 is written (see the report that came with this spec). Until then, write Episodes 17–32 on the fixed engine and do not improvise a certificate.

**Episode 16 as it stands.** It has no certificate. It is written throughout as the **Season One finale**, not as the end of the course, and since the plan calls the new block "Season Two", almost all of it stays true:
- slide 1: "Season One, Episode 16 — the season finale!"; slide 13: "🏆 Season One Complete, Bérénice!", "That's a wrap on Season One — what a season!", "You've finished all 16 episodes of Season One — be proud of how far you've come." All correct with a Season Two to follow.
- It already points forward: the wheel asks "If Season Two had a theme, what should it be?" and a This-or-That card offers "Get a sneak peek of Season Two".
- The one line that reads as a final goodbye is a warm-up starter on slide 2: "A little sad it's the last episode, but…" / "Un peu triste que ce soit le dernier épisode, mais…". Changing it to "the last episode of the season" / "le dernier épisode de la saison" removes the doubt.
- The goodbye does not announce Episode 17. Episodes 5–15 all end with a teaser; adding one here is optional.

**Another student's name.** The plan says a lesson never mentions another student. Five existing episodes name Elina: Episode 6 (wheel: "Describe Elina in three words."), Episode 7 (warm-up: "Do you and Elina argue a lot?"), Episode 8 (wheel question and a tutor note), Episode 14 (warm-up starter "Yes! I taught Elina how to…") and Episode 16 (sort: "Two days ago, Elina ___ (ask) me to help her with…"), each with its French. `ee_validate.py` reports them all. New episodes must not do this; say "your sister" or "my little sister" without a name if a sibling is needed.

**The word "session".** Episode 8 uses "morning study session" three times (sort and builder). It is about Priya's studying, not about the lesson, but the checker flags the word wherever it appears; in new episodes write "study time" or "practice".

## 7. File name, `<title>`, and the course page

- **File name:** `berenice/Berenice_Lesson<N>_<NameInPascalCase>.html`, for example `berenice/Berenice_Lesson17_RaceDayNerves.html`. No spaces, no accents, no hyphens. The file name has no accent ("Berenice") and says "Lesson" even though the course page says "Episode".
- **`<title>`:** `Bérénice • Lesson <N> — <Title>` — the same text as `L.lesson` with "Bérénice • " in front. Example: `Bérénice • Lesson 17 — Race Day Nerves`.
- **`L.brand`:** `Bérénice • Lesson <N>` · **`L.student`:** `Bérénice` · **`L.lesson`:** `Lesson <N> — <Title>`.

**Adding the lesson to `berenice/index.html`.** Each lesson is one card inside the `<div class="grid">` of its month. Copy this block, in date order:

```html
    <a class="lesson" data-date="2027-03-03" href="Berenice_Lesson<N>_<Name>.html" style="--ac:var(--coral); animation-delay:0.02s">
      <div class="row1">
        <div class="num"><small>EPISODE</small><N></div>
        <div class="emoji">🎯</div>
      </div>
      <div class="when">📅 Wed, Mar 3 <span class="fr-d">· mer. 3 mars</span></div>
      <h3>Title of the Lesson</h3>
      <div class="theme-en">I can … (the intro goal, word for word)</div>
      <div class="theme-fr">Je peux … (goalFr, word for word)</div>
      <span class="go">Start episode <span class="arr">&rarr;</span></span>
    </a>
```

- **`data-date`** is the lesson date as `YYYY-MM-DD`. It drives everything below; a card without it is never marked.
- **Date text** is bilingual: English `📅 Wed, Mar 3`, then French in the `fr-d` span, `· mer. 3 mars`. French day abbreviations: lun., mar., mer., jeu., ven., sam., dim. French months: the page already writes sept., oct., nov., déc., janv., févr.; continue with mars, avr., mai, juin. The first of the month is `1er` (existing: `mar. 1er déc.`). A make-up lesson adds `<span class="mk">Make-up lesson · Cours de rattrapage</span>` inside the `when` line.
- **Month grouping:** a new month needs its own header and grid, in this exact shape: `<div class="seclabel"><h2>March / Mars</h2><span class="line"></span></div>` followed by `<div class="grid"> … </div>`. Headers so far run from September / Septembre to January / Janvier.
- **Card color** cycles through `teal → coral → violet → amber → lime`; the newest card is `--teal`, so the next one is `--coral`. **`animation-delay`** restarts in every month: 0.02s, 0.06s, 0.10s, 0.14s, 0.18s.
- In `theme-en` / `theme-fr` write `&amp;` for &, and `&#x27;` for an apostrophe (the convention of the cards from Lesson 5 on).
- **Update the header chip** `📚 16 episodes` to the new total.
- **Move the badge.** Episode 16's card carries `<span class="badge-new">FINALE</span>` as the first line inside the `<a>`. Once Season Two cards exist, that badge belongs on Episode 33 only (keep "FINALE" on 16 only if Jonathan wants a Season One finale marked).
- **Season wording in the header.** The lead paragraph of the course page begins "Season One: a talk-show format…" / "Saison Un : …". It needs a Season Two mention once Episode 17 is listed. The header also says "📅 Wednesdays, 2:15 PM ET"; leave it unless the calendar says otherwise.
- Episode 9's card has no `data-date` (make-up, date to be set), so it is never marked Finished. That is existing behavior.
- **Finished / Next is computed, never typed.** The script at the bottom of the page compares each card's `data-date` with today's date in the viewer's browser: earlier dates get the class `done` and the tag "✓ Finished · Terminé"; the first card dated today or later gets the class `next` and "⭐ Next lesson · Prochaine leçon" (or "⭐ Today · Aujourd'hui" on the day). Cards must therefore sit in date order. Do not edit that script, the CSS, or the protection notice of the course page.
- The course page also carries the `noindex` tag and the protection notice; leave both.
- The dates themselves come from the approved calendar, not from this spec. The existing cards already run to **Wednesday, January 13, 2027 (Episode 16)**.

## 8. Already used: do not repeat

**Guests so far** (never reuse a name or a home town for a new guest):

| Ep. | Guest | From | Story in one line |
|---|---|---|---|
| 1 | Léa Toussaint, 16 | Marseille | middle child, rock climber |
| 2 | Théo Marchand, 15 | Lyon | broke his leg on a ski trip, long recovery |
| 3 | Amara Diallo, 15 | Dakar → Bordeaux | compares her two cities |
| 4 | Sofia Marchetti, 15 | Milan | disagrees with her school's phone rule (and with her grandmother) |
| 5 | Diego Fernández, 15 | Buenos Aires | soccer academy tryout; a plan for both outcomes |
| 6 | Yuki Tanaka, 15 | Osaka | shy at school, rock drummer on weekends |
| 7 | Marco Silva, 15 | Lisbon | plays chess every Saturday with his best friend Tomás; they never agree |
| 8 | Priya Patel, 15 | Mumbai | up at 5:30 to study, except on meteor-shower nights |
| 9 | Kwame, 15 | Accra | what he would do if he were mayor |
| 10 | Lucía, 15 | Buenos Aires | new school in the middle of the year |
| 11 | Amélie, 15 | Montreal | runs a peer-tutoring program |
| 12 | Théo, 16 | Lyon | violin audition in three months (a second Théo from Lyon) |
| 13 | Manon Rousseau, 15 | Bordeaux | was terrified of public speaking, now on the debate team |
| 14 | Léo Dubois, 15 | Nice | teaches his little cousin Max skateboard tricks |
| 15 | Zoé Lambert, 15 | Toulouse | must choose between two volunteer clubs |
| 16 | Noah Petit, 16 | Strasbourg | used to avoid speaking up, now runs his team's meetings |

Other invented people: Tomás (7), Inès (11), Max (14).

Episodes 1–4 are in the retired design (not templates). Their targets: 1 curious follow-up questions (I was wondering…, how come…); 2 telling a story in order (at first, then, eventually, ended up); 3 comparing two things (compared to, unlike, similar, different from); 4 opinions with reasons and answering someone who disagrees. Their vocabulary: curious, assume, mention, turns out, impressed; injury, recover, determined, eventually, progress; compared to, unlike, quieter, crowded, similar, different from, miss someone, get used to.

**Grammar already taught, against the plan:**

| Planned episode | Already seen in | So the new episode should |
|---|---|---|
| 17 past simple vs. past continuous | Ep. 2 (story connectors) | new: was …ing when… |
| 18 present perfect vs. past simple | Ep. 16 (achievements: I've learned / I learned) | "Have you ever…?" and travel stories |
| 19 while, as soon as, suddenly, in the end | Ep. 2, Ep. 14 (first, then, once you've…) | new connectors only |
| 26 the main reason is…, on the other hand… | Ep. 7 (polite disagreement), Ep. 15 (on one hand / on the other hand, whereas) | "the main reason", "what's more"; treat "on the other hand" as recycling |
| 27 have to, are allowed to, should | Ep. 4 (school phone rule), Ep. 11 (advice) | obligation and permission are new |
| 29 third conditional | Ep. 9 (second conditional), Ep. 10 (must have been) | new; recycle Ep. 10's "must have" |
| 30 going to, will, might | Ep. 5 (If…, I'll…), Ep. 12 (arrangements, going to, will) | "might" is the new part |
| 25 comparatives and superlatives to argue | Ep. 3 (comparing) | superlatives and arguing are new |

The lists below were extracted by script from the `L` data of Episodes 5–16.

### A. Lesson by lesson: goal, grammar target, guest/characters

**5. What Happens If…?** (`Berenice_Lesson5_WhatHappensIf.html`)
- Goal: I can talk about real possibilities with “If…, I'll…” and explain my plan B.
- Sort buckets: 🤷 IF — not sure | ✅ WHEN — sure | 🚫 UNLESS — if… not
- Two-Truths character: Diego, 15, from Buenos Aires
- Screen titles: 🎬 Season One, Episode 5: What Happens If…? · 💬 Warm-Up Chat · 🅱️ Plan A, Plan B Vocabulary · 🎡 Spin: What Will You Do If…? · 🧠 If, When, or Unless? · 🧩 Sentence Builder Pro · 🛠️ Diego's Dilemma + Grammar Traps · ⚖️ This or That: Risk Edition · 🇦🇷 True or Silly? Diego's World · 🗓️ Your Saturday: Plan A + Plan B · 😎 Two Truths and a Lie · 🎤 On Air: Plan A, Plan B · 🏆 That's a Wrap, Bérénice!
- Goodbye line: See you next time! Next episode: “Two Sides of Yuki” — a shy student who turns into a rock drummer on stage. Get ready to describe people with nuance.

**6. Two Sides of Yuki** (`Berenice_Lesson6_TwoSidesOfYuki.html`)
- Goal: I can describe people with nuance: how much (a bit, quite, really, extremely, not very) and what they're like on the outside vs. deep down.
- Sort buckets: 🫥 NOT VERY | 🤏 A BIT | 🔥 EXTREMELY
- Two-Truths character: Yuki, 15, from Osaka
- Screen titles: 🎬 Season One, Episode 6: Two Sides of Yuki · 💬 Warm-Up Chat · 🎭 Personality Vocabulary · 🎡 Spin: Describe Them! · 🧠 How Much? Not Very, A Bit, or Extremely? · 🧩 Sentence Builder Pro · 🛠️ Yuki's Two Sides + Nuance Traps · ⚖️ This or That: Personality Edition · 🇯🇵 True or Silly? Yuki's World · 🎨 Create a Character With Two Sides · 😎 Two Truths and a Lie · 🎤 On Air: Two Sides of Someone · 🏆 That's a Wrap, Bérénice!
- Goodbye line: See you next time! Next episode: “I See Your Point, But…” — meet Marco, a chess player who disagrees with his best friend every week without ever fighting.

**7. I See Your Point, But…** (`Berenice_Lesson7_ISeeYourPointBut.html`)
- Goal: I can disagree politely: I recognize the other person's point first, then I give my own opinion with a reason.
- Sort buckets: ✅ AGREE | 🤝 POLITE DISAGREEMENT | 💥 TOO BLUNT
- Two-Truths character: Marco, 15, from Lisbon
- Screen titles: 🎬 Season One, Episode 7: I See Your Point, But… · 💬 Warm-Up Chat · ♟️ Polite Disagreement Vocabulary · 🎡 Spin: Agree or Disagree? · 🧠 Agree, Polite, or Too Blunt? · 🧩 Sentence Builder Pro · 🛠️ Marco's Method + Grammar Traps · ⚖️ This or That: Debate Edition · 🇵🇹 True or Silly? Marco's World · 🗣️ Build Your Debate Answer · 😎 Two Truths and a Lie · 🎤 On Air: The Friendly Debate · 🏆 That's a Wrap, Bérénice!
- Goodbye line: See you next time! Next episode: “Usually… But Sometimes…” — meet Priya, who has a super-strict routine… with one big exception.

**8. Usually… But Sometimes…** (`Berenice_Lesson8_UsuallyButSometimes.html`)
- Goal: I can describe my habits with nuance — how often I do things, and the exceptions that break the routine.
- Sort buckets: 🔁 USUALLY | 🌗 SOMETIMES | 🕳️ HARDLY EVER
- Two-Truths character: Priya, 15, from Mumbai
- Screen titles: 🎬 Season One, Episode 8: Usually… But Sometimes… · 💬 Warm-Up Chat · 🔭 Habits & Exceptions Vocabulary · 🎡 Spin: How Often…? · 🧠 Usually, Sometimes, or Hardly Ever? · 🧩 Sentence Builder Pro · 🛠️ Priya's Routine + Grammar Traps · ⚖️ This or That: Routine Edition · 🇮🇳 True or Silly? Priya's World · 🗓️ My Week: The Rule and the Exceptions · 😎 Two Truths and a Lie · 🎤 On Air: My Routine… and Its Exceptions · 🏆 That's a Wrap, Bérénice!
- Goodbye line: See you next time! Next episode: “If I Were…” — meet Kwame from Accra, who knows exactly what he would do if he were mayor. Get ready to imagine situations that aren't real.

**9. If I Were…** (`Berenice_Lesson9_IfIWere.html`)
- Goal: I can talk about imaginary situations with “If I were… / If I had…, I would…” and explain my choices.
- Sort buckets: 🌱 REAL — If + present, will | ☁️ IMAGINARY — If + past, would
- Two-Truths character: Kwame, 15, from Accra, Ghana
- Screen titles: 🏛️ Episode 9: If I Were… · 💬 Warm-Up Chat · 🌍 Imagine-It Vocabulary · 🎡 Spin the What-If Wheel! · 🧠 Real or Imaginary? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? Imagination Edition · 🇬🇭 True or Silly? Kwame's World · 🌈 Design Your Dream World · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! Next episode: “That Must Have Been…” — how to react with real empathy when someone tells you a tough story.

**10. That Must Have Been…** (`Berenice_Lesson10_ThatMustHaveBeen.html`)
- Goal: I can react to someone's story with real empathy: “That must have been…”, “You must have felt…”, “I can't imagine…”.
- Sort buckets: ⏳ NOW — must be / must feel | ⏪ PAST — must have been / must have felt
- Two-Truths character: Lucía, 15, from Buenos Aires, Argentina
- Screen titles: 🫂 Episode 10: That Must Have Been… · 💬 Warm-Up Chat · 💛 Feelings & Empathy Vocabulary · 🎡 Spin the Feelings Wheel! · 🧠 Now or Past? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? Tough Moments Edition · 🇦🇷 True or Silly? Lucía's Argentina · 🤝 Be a Great Friend · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! Next episode: “Have You Thought About…?” — how to give advice that people can actually use.

**11. Have You Thought About…?** (`Berenice_Lesson11_HaveYouThoughtAbout.html`)
- Goal: I can give useful, specific advice: “Have you thought about…ing?”, “Why don't you…?”, “You could…”, “If I were you, I'd…”.
- Sort buckets: 🔁 + -ING | 🧱 + BASE VERB
- Two-Truths character: Amélie, 15, from Montreal, Canada
- Screen titles: 💡 Episode 11: Have You Thought About…? · 💬 Warm-Up Chat · 🧭 Advice & Study Vocabulary · 🎡 Spin the Advice Wheel! · 🧠 -ing or Base Verb? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? Study Edition · 🇨🇦 True or Silly? Amélie's Montreal · 🧭 Build Your Advice · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! Next episode: “Big Plans Ahead” — your plans, your arrangements, and the decisions you make on the spot.

**12. Big Plans Ahead** (`Berenice_Lesson12_BigPlansAhead.html`)
- Goal: I can talk about the future the right way: arrangements (I'm meeting…), plans (I'm going to…), and quick decisions (I'll…).
- Sort buckets: 📅 ARRANGEMENT — I'm …ing | 🎯 INTENTION — going to | ⚡ INSTANT DECISION — will
- Two-Truths character: Théo, 16, from Lyon, France
- Screen titles: 🗓️ Episode 12: Big Plans Ahead · 💬 Warm-Up Chat · 🚀 Plans & Goals Vocabulary · 🎡 Spin the Future Wheel! · 🧠 Booked, Decided, or Right Now? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? Future Edition · 🎻 True or Silly? Théo's World · 🗓️ My Next Few Months · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! Next episode: “Then vs. Now” — how your life used to be, and how it is today.

**13. Then vs. Now** (`Berenice_Lesson13_ThenVsNow.html`)
- Goal: I can describe how things have changed — what I used to do, think, or feel, and what's true now.
- Sort buckets: ⏪ USED TO + verb | ❓ did / didn't + USE TO | ▶️ PRESENT SIMPLE
- Two-Truths character: Manon Rousseau, 15, from Bordeaux
- Guest: Manon Rousseau, 15, from Bordeaux — used to be terrified of public speaking; now she's on her school's debate team and competes almost every week, thanks to her older sister, who made her practice speeches in front of the family, one small step at a time
- Screen titles: ⏳ Then vs. Now 🔄 · 💬 Warm-Up Chat · 🗂️ Then & Now Vocabulary · 🎡 Spin the Then & Now Wheel! · 🧠 Used To, Use To, or Now? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? Then vs. Now Edition · 🕰️ True or Silly? Things That Used to Be · 🗺️ My Then & Now Portrait · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! In Episode 14, our guest teaches his younger cousin a skateboard trick — and you'll explain how to do something step by step.

**14. First, Then, Finally** (`Berenice_Lesson14_FirstThenFinally.html`)
- Goal: I can explain how to do something clearly, step by step, so someone could actually follow it.
- Sort buckets: 👉 IMPERATIVE | ⛔ DON'T + verb | ✅ ONCE YOU'VE + past participle
- Two-Truths character: Léo Dubois, 15, from Nice
- Guest: Léo Dubois, 15, from Nice — every Saturday he teaches his younger cousin Max the ollie (a basic jumping trick)
- Screen titles: 🛹 First, Then, Finally 🪜 · 💬 Warm-Up Chat · 🪜 Step-by-Step Vocabulary · 🎡 Spin the How-To Wheel! · 🧠 Do It, Don't, or Once You've? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? How-To Edition · 🍯 True or Silly? How Things Are Made · 🗺️ Perfect Saturday Guide for an Exchange Student · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge: Teach Me! · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! In Episode 15, our guest is torn between two great choices — and you'll learn to weigh the pros and cons.

**15. On One Hand…** (`Berenice_Lesson15_OnOneHand.html`)
- Goal: I can weigh the pros and cons of a choice out loud — clearly and with nuance — and then say what I'd choose.
- Sort buckets: 1️⃣ On one hand, | 2️⃣ On the other hand, | ↔️ whereas
- Two-Truths character: Zoé Lambert, 15, from Toulouse
- Guest: Zoé Lambert, 15, from Toulouse — invited to join two volunteer clubs at school, but she can only pick one
- Screen titles: ⚖️ On One Hand… 🤔 · 💬 Warm-Up Chat · ⚖️ Pros & Cons Vocabulary · 🎡 Spin the Dilemma Wheel! · 🧠 One Hand, Other Hand, or Whereas? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Fix the Mistake · ⚖️ Would You Rather? Tough Choices Edition · 🔍 True or Silly? Two Sides of Everyday Things · 🗺️ Weigh Your Dream Weekend Trip · 😎 Two Truths and a Lie · 🎤 Big Talk Challenge: Weigh It Up! · 🏆 Great Episode, Bérénice!
- Goodbye line: See you next time! Episode 16 is our season finale — we'll look back at everything you've learned and talk about what's next.

**16. Looking Back, Moving Forward** (`Berenice_Lesson16_LookingBackMovingForward.html`)
- Goal: I can talk about what I've achieved this season (I've learned… / I've gotten better at…) and set clear goals for what's next — using the season's best skills.
- Sort buckets: 🏆 PRESENT PERFECT — I've learned | 📅 PAST SIMPLE — I learned | 🚀 GOING TO — I'm going to
- Two-Truths character: Noah Petit, 16, from Strasbourg
- Guest: Noah Petit, 16, from Strasbourg — a year ago he used to avoid speaking up in group projects because he was scared of saying something wrong; now he's the one who organizes his team's meetings
- Screen titles: 🌱 Looking Back, Moving Forward 🚀 · 💬 Warm-Up Chat · 🌱 Looking Back Vocabulary · 🎡 Spin the Season Finale Wheel! · 🧠 Achievement, Finished Past, or Plan? · 🧩 Sentence Builder Pro · 🛠️ Story Check & Season Remix · ⚖️ Would You Rather? Season Finale Edition · 🔤 True or Silly? English & French Connections · 🎬 My Season One Finale Speech · 😎 Two Truths and a Lie · 🎤 Season Finale Speech · 🏆 Season One Complete, Bérénice!
- Goodbye line: See you next time! You've finished all 16 episodes of Season One — be proud of how far you've come. 🎬

### B. Vocabulary already taught (flip cards)

- **L5:** a tryout; make the team; a backup plan; in case; unless; as long as; either way; get your hopes up; worst-case scenario; fingers crossed; give it a shot; if all goes well
- **L6:** shy; outgoing; stubborn; easygoing; bossy; sensitive; a bit; quite / pretty; extremely; not very; on the outside; deep down
- **L7:** I see your point; however; I'm not sure I agree; to be fair; you have a point; the way I see it; I could be wrong, but…; push back; blunt; agree to disagree; a strategy; take it personally
- **L8:** usually; most of the time; once in a while; hardly ever; every other day; except when; on weekdays; wake up / get up; hit snooze; stick to a routine; break the routine; a meteor shower
- **L9:** mayor; in charge (of); unlimited; afford; make a difference; get rid of; sugarcoat; heat wave; go back in time; superpower; win the lottery; write to
- **L10:** lonely; awkward; feel out of place; left out; fit in; reach out (to); relieved; frustrating; heartbroken; brave; comfort zone; get through
- **L11:** a piece of advice; specific; vague; next step; struggle with; peer tutor; procrastinate; cram; a tip; keep track of; burn out; ask for help
- **L12:** audition; be planning to; be thinking about …ing; make up your mind; book; schedule; deadline; apply for; follow through; gap year; no matter what; goal
- **L13:** used to; didn't use to; be terrified of; public speaking; debate team; one small step at a time; grow out of; get into; these days; not anymore; back then; a turning point
- **L14:** first of all; next; once you've…; finally; a step; skip a step; a trick; bend your knees; land it; make sure; patient; get the hang of it
- **L15:** on one hand; on the other hand; the advantage is that…; the downside is that…; whereas; be torn between; a time commitment; go back and forth; what matters most; it's worth it; pros and cons; tip the balance
- **L16:** growth; looking back; get better at; be proud of; be willing to try; push yourself; speak up; a milestone; keep it up; so far; confident; from now on

### C. Wheel questions already asked

- **L5** (🎡 Spin: What Will You Do If…?): If it rains all weekend, what will you do? / What will you do if your phone dies in the middle of the day? / If you get a bad grade on your next test, how will you react? / If you miss the bus tomorrow morning, what's your plan B? / If your favorite artist announces a concert in Paris, will you try to go? / If friends show up at your house tonight, what will you cook or order? / If the weather is nice this weekend, where will you go? / What will happen if you stay up too late tonight? / If a friend tells you a secret, will you keep it — no matter what? / What will you do if you forget your homework at home? / If you get the chance to study abroad one day, will you take it? / If your family gets a pet, who will take care of it?
- **L6** (🎡 Spin: Describe Them!): Describe yourself in three adjectives — with an adverb for each. / Who in your family are you most similar to? How? / Are you different in front of the class than with your friends? / Describe a teacher you like — without saying their name. / Describe the personality of a pet you know. / What's your best friend like on the outside — and deep down? / Think of a movie or series character. Describe them with nuance. / What's a personality trait you find a bit annoying in other people? / What personality do you need to be good at an instrument or a sport? / Are you a different person in the morning and at night? / What kind of person is easy for you to get along with? / Describe Elina in three words. Would she agree?
- **L7** (🎡 Spin: Agree or Disagree?): “Summer vacation is too long.” Agree or disagree? / “Homework should be optional.” Agree or disagree? / “Video games are a waste of time.” / “Dogs are better pets than cats.” / “Pineapple belongs on pizza.” / “The book is always better than the movie.” / “School should start at ten in the morning.” / “It's better to live in a big city than in the countryside.” / “Old music is better than today's music.” / “Everyone should live in another country for a year.” / “Students should wear school uniforms.” / “Teens should get paid for good grades.”
- **L8** (🎡 Spin: How Often…?): How often do you check your phone in the morning? Be honest! / What do you usually have for breakfast — and what's the exception? / What time do you usually go to bed? When do you break that rule? / What do you always do on the way to school? / How often does your family eat dinner together? / What do you do once in a while, just for fun? / Which chore do you hardly ever do? Why? / What do you usually do on a rainy Wednesday afternoon? / How often do you see your grandparents? What do you usually do together? / How often do you exercise? What do you do? / How often do you stay up past midnight? What for? / What do you and Elina usually do together — and what do you never agree on?
- **L9** (🎡 Spin the What-If Wheel!): If you had one superpower, which one would you choose and why? / If you were the principal of your school for a week, what would you change? / If you could live in any country for a year, where would you go? / If you could go back in time for one day, where and when would you go? / If you won a million dollars, what's the first thing you'd do? / If you could speak any language perfectly tomorrow, which one would you pick? / If you were an animal, which one would you be? Why? / If your life were a movie, what kind of movie would it be? / If you had no phone for a month, what would you miss the most? / If you were president of France for a day, what's one law you'd make? / If you could meet any famous person, alive or not, who would it be? / If you didn't need to sleep, what would you do with the extra hours?
- **L10** (🎡 Spin the Feelings Wheel!): Have you ever been the new person somewhere? How did it feel? / What's an awkward moment you remember (that you're OK sharing)? / What's the bravest thing you've ever done? / Has someone ever reached out to you when you really needed it? / How would you feel if your family moved to another country next month? / What's the best way to cheer up a friend after a bad day? / What's something small that really frustrates you? / Tell me about a time you felt really relieved. / What's something outside your comfort zone that you'd like to try? / At your school, is it easy for new students to fit in? Why or why not? / Have you ever had to speak in front of a lot of people? How did it go? / When a friend is upset, are you better at listening or giving advice?
- **L11** (🎡 Spin the Advice Wheel!): A friend wants to learn Spanish but says she has no time. What's your advice? / Your cousin spends six hours a day on his phone and always feels tired. What should he do? / A classmate gets super nervous before oral presentations. Any tips? / Your friend wants concert tickets but spends all his money on snacks. Advice? / Someone wants to get in shape but hates the gym. What would you suggest? / A friend started guitar two weeks ago and already wants to quit. What do you tell her? / A friend can't fall asleep before 1 a.m. What should he try? / Someone in your class is shy and wants to make more friends. What's your advice? / A friend has three tests next week and doesn't know where to start. What should she do first? / Your friend's parents say he plays video games too much. How could they agree on a deal? / An American is visiting Paris for the first time. What should they absolutely do — and avoid? / A student is moving abroad for a year and feels scared. What would you tell her?
- **L12** (🎡 Spin the Future Wheel!): What are you doing after school tomorrow? / What's one habit you're going to change this year? / Where are you going to travel one day, no matter what? / Have you made up your mind about what you want to study later? / Is your weekend schedule packed or totally free? / Is there a skill you're going to work on this year, like Théo with his violin? / Would you ever take a gap year? What would you do with it? / Who are you seeing this week outside of school? / What's a goal you're planning to reach before the end of the school year? / Are you going to buy anything special soon? What? / Do you usually make plans early, or decide at the last minute? / Where do you think you'll be in ten years?
- **L13** (🎡 Spin the Then & Now Wheel!): What toy or game were you obsessed with as a kid? Do you still have it? / What food did you use to hate that you like now? / What music did you use to listen to? Would you admit it in public? / How has your style changed in the last few years? / What did kids your age use to do before everyone had a phone? / Were you afraid of anything as a kid that seems silly now? / What's one thing about school that used to be easy but is harder now? / How is your relationship with your little sister different now? / How has your town changed since you were little? / What's a hobby you grew out of? Why did you stop? / What did you use to think adults did all day? / How was life different for your grandparents when they were teens?
- **L14** (🎡 Spin the How-To Wheel!): How do you make crêpes? Teach me! / How do you take a great photo with a phone? / How do you pack a bag for a weekend trip? / How does someone get from your house to your school? / How do you make a paper airplane that really flies? / Explain the rules of a game or sport you love. / How do you take care of a plant or a pet? / How do you wrap a present perfectly? / What do you do to calm down before something stressful? / How do you make a really good hot chocolate? / How do you set up a new phone? / What's your go-to snack, and how do you make it?
- **L15** (🎡 Spin the Dilemma Wheel!): Being the oldest child or the youngest — which is better? / At 20, would you rather live with roommates or alone? / In a group project, is it better to be the leader or just a member? / Getting a dog: great idea or too much work? / A big birthday party or a small dinner with family — which is better? / Should teens have a part-time job? / Shopping online or in real stores — which is better? / Paper books or e-books? / Does social media do more good than harm for teens? / A big group of friends, or two or three close friends? / Being famous: dream or nightmare? / Is it better to be a morning person or a night owl?
- **L16** (🎡 Spin the Season Finale Wheel!): What are you proudest of this season? / What did you use to find hard in English that's easier now? / If you were the teacher, what would you change about our lessons? / A friend wants to improve her English. What advice would you give her? / Learning with a teacher vs. learning alone with apps: pros and cons? / What are you going to do to keep your English going between lessons? / Which guest from this season would you most like to meet? Why? / What's one mistake you've stopped making? / What's the most surprising thing you've learned about American life? / Explain how to have a good conversation in English, step by step. / Where do you hope your English will take you one day? / If Season Two had a theme, what should it be?

### D. Warm-up chat questions already asked

- **L5:** How's your week going so far? / Do you have anything big coming up — a test, a match, a trip? / Are you someone who always has a plan B, or do you improvise? / What will you do this weekend if the weather is bad?
- **L6:** How are you feeling today — a bit tired, really good, or somewhere in between? / Who's the funniest person in your family? / Would your friends describe you as shy or outgoing? / Do you know someone who's completely different at home and at school?
- **L7:** How's it going? Anything new since last time? / Do you and Elina argue a lot? About what? / Do you usually say what you think, or keep it to yourself? / Have you ever changed your mind after a discussion?
- **L8:** How's your day been so far? / What time do you usually get up on school days? / Is your weekend routine very different from your week? / What's one thing you do every single day, no matter what?
- **L9:** How are you doing this week — busy or calm? / If you could be anywhere in the world right now, where would you be? / If you had a free afternoon today, what would you do? / Who would you love to have dinner with — a real person or a character?
- **L10:** How are you doing today — really? / What was the best part of your week? / Was anything in your week a little stressful? / When you tell a friend about a problem, what do you want them to say?
- **L11:** How's everything going this week? / What's one thing you find hard at school right now? / Who do you usually go to when you need advice? / What's the best advice anyone has ever given you?
- **L12:** How are you today? / What are you doing this weekend? Is anything already planned? / Is there something you're going to start — or stop — doing soon? / What's something you're looking forward to in the next few months?
- **L13:** How are you doing today? / What's something you're into right now that you weren't into a year ago? / Do you still have the same best friend as when you were little? / What about me — what do you think I was like as a teenager?
- **L14:** How have you been since our last episode? / What's something you're really good at? / Who taught you to ride a bike — or to swim? / Have you ever taught your little sister how to do something?
- **L15:** How are things with you today? / What's the last decision that took you forever to make? / Are you more of a quick decider or an overthinker? / Do you do any clubs or activities outside of school?
- **L16:** How are you feeling today — ready for the finale? / Which episode of the season was your favorite? / What's something in English that's easier for you now? / What do you think I've learned from teaching you?

### E. True-or-Silly facts already used (T = true, S = silly; the explanation carries the real fact)

- **L5** (🇦🇷 True or Silly? Diego's World):
  - [T] Buenos Aires is the capital of Argentina. — Yes — it's also the country's biggest city, on the Río de la Plata.
  - [S] In Argentina, the main language is Portuguese. — Argentinians speak Spanish. Portuguese is the language of Brazil, next door.
  - [T] Argentina has won the FIFA World Cup three times. — In 1978, 1986 and 2022 — the last one in a final against France!
  - [T] Lionel Messi was born in Argentina. — He was born in Rosario, Argentina, and moved to Barcelona as a young teen.
  - [S] Argentina is in the Northern Hemisphere, so December is winter there. — Argentina is in the Southern Hemisphere: December is summer there!
  - [T] The tango was born around the Río de la Plata, in Argentina and Uruguay. — It started in the neighborhoods of Buenos Aires and Montevideo.
- **L6** (🇯🇵 True or Silly? Yuki's World):
  - [T] Osaka is one of the biggest cities in Japan. — It's a huge city in western Japan, famous for its street food.
  - [S] The capital of Japan is Kyoto. — The capital is Tokyo. Kyoto WAS the capital for more than a thousand years, though!
  - [T] Japan is made up of thousands of islands. — There are four main islands and thousands of smaller ones.
  - [S] In Japan, people drive on the right side of the road, like in France. — In Japan, people drive on the left, like in the U.K.
  - [T] Taiko are traditional Japanese drums. — Taiko groups play huge drums in powerful, very physical performances.
  - [S] A standard drum kit has 88 drums. — 88 is the number of keys on a standard piano! A basic drum kit has about four or five drums, plus cymbals.
- **L7** (🇵🇹 True or Silly? Marco's World):
  - [T] Lisbon is the capital of Portugal. — Yes — it's built on hills next to the Tagus River, near the Atlantic Ocean.
  - [S] In Portugal, people speak Spanish. — They speak Portuguese — the same language as in Brazil.
  - [T] Portuguese is the official language of Brazil. — Brazil was a Portuguese colony, so today it has more Portuguese speakers than Portugal itself.
  - [T] A chessboard has 64 squares. — Eight rows of eight squares: 8 × 8 = 64.
  - [S] In chess, the queen can only move one square at a time. — That's the king! The queen is the most powerful piece: she can move any number of squares in a straight line — forward, backward, sideways or diagonally.
  - [T] Each chess player starts the game with 16 pieces. — 8 pawns, 2 rooks, 2 knights, 2 bishops, 1 queen and 1 king.
- **L8** (🇮🇳 True or Silly? Priya's World):
  - [T] Mumbai is on India's west coast, by the Arabian Sea. — It's a huge port city on the Arabian Sea.
  - [T] Bollywood, India's famous Hindi-language movie industry, is based in Mumbai. — The name mixes “Bombay” (Mumbai's old name) and “Hollywood.”
  - [T] India has the biggest population in the world. — India passed China a few years ago, with more than 1.4 billion people.
  - [S] Shooting stars are real stars falling to Earth. — They're tiny bits of space dust burning up in our atmosphere — not stars at all.
  - [S] A meteor shower happens when the Moon passes in front of the Sun. — That's a solar eclipse! A meteor shower happens when Earth passes through dust left behind by a comet (or, more rarely, an asteroid).
  - [S] You need a telescope to see a meteor shower. — Your eyes are best — meteors move too fast and cover too much sky for a telescope. Just find a dark place!
- **L9** (🇬🇭 True or Silly? Kwame's World):
  - [T] Accra is the capital of Ghana. — Accra is Ghana's capital and biggest city, on the Atlantic coast.
  - [S] Ghana is in South America. — Ghana is in West Africa.
  - [T] English is the official language of Ghana. — English is official, and many local languages are spoken too, like Twi and Ewe.
  - [T] Ghana is one of the world's biggest producers of cocoa, the main ingredient in chocolate. — Ghana and its neighbor, Côte d'Ivoire, grow a huge share of the world's cocoa.
  - [T] Ghana's flag has a black star in the middle. — Red, gold, and green stripes with a black star — and the national soccer team is called the Black Stars.
  - [S] In the U.S., a mayor is the leader of the whole country. — A mayor leads a city or town. The president leads the country.
  - [T] Trees can make city streets cooler on hot days. — Their shade blocks the sun, and they release water vapor through their leaves — that's why Kwame wants them!
- **L10** (🇦🇷 True or Silly? Lucía's Argentina):
  - [T] Argentina's flag has a sun with a face in the middle. — It's called the Sun of May, between two light blue stripes.
  - [T] Argentina is one of the ten biggest countries in the world. — It's the eighth largest by area — about five times bigger than mainland France.
  - [S] In Argentina, people drive on the left side of the road. — They drive on the right, just like in France.
  - [T] Mate is a hot drink that Argentines often share with friends. — Friends pass around one cup with a metal straw called a “bombilla.”
  - [S] Buenos Aires is a small town high up in the Andes mountains. — It's a huge, flat city by the water. The Andes are far to the west, along the border with Chile.
  - [T] The Iguazú Falls are on the border between Argentina and Brazil. — They're made of hundreds of waterfalls — one of the most amazing sights in South America.
  - [S] “Buenos Aires” means “cold winds” in Spanish. — It means “good airs” — fresh, healthy air.
- **L11** (🇨🇦 True or Silly? Amélie's Montreal):
  - [S] Montreal is the capital of Canada. — The capital is Ottawa. Montreal is the biggest city in Quebec.
  - [T] Montreal is built on an island. — The city is mostly on the Island of Montreal, in the St. Lawrence River.
  - [T] French is the only official language of Quebec. — Quebec has one official language: French. (Canada as a whole has two.)
  - [S] Canada has only one official language: English. — Canada has two official languages: English and French.
  - [T] In Quebec, people often call a car a « char ». — It's everyday Quebec French — just like « blonde » for a girlfriend!
  - [S] Winters in Montreal are usually milder than in Paris. — Montreal winters are much colder and snowier — often well below 0 °C.
  - [T] In Quebec, many students go to CEGEP after high school, before university. — CEGEP is a type of college between high school and university — only in Quebec.
- **L12** (🎻 True or Silly? Théo's World):
  - [T] Two rivers meet in Lyon: the Rhône and the Saône. — They meet at the southern tip of the Presqu'île, in the Confluence district.
  - [T] The Fête des Lumières is a famous festival of lights in Lyon. — Every year, light shows cover the city's buildings, and millions of visitors come to see them.
  - [S] A violin usually has six strings. — A violin has four strings. A guitar usually has six.
  - [T] A symphony orchestra has four families of instruments: strings, woodwinds, brass, and percussion. — The violins belong to the strings — the biggest family in the orchestra.
  - [S] In a concert, the conductor usually plays the violin while leading the orchestra. — The conductor leads with hands or a baton — no instrument.
  - [T] Lyon is often called France's capital of gastronomy. — It's famous for its traditional restaurants, called « bouchons ».
  - [S] A cello is smaller than a violin. — A cello is much bigger — you play it sitting down, with the instrument between your knees.
- **L13** (🕰️ True or Silly? Things That Used to Be):
  - [T] Pluto used to be called a planet, but now scientists call it a dwarf planet. — Astronomers reclassified Pluto as a dwarf planet in 2006.
  - [T] The Statue of Liberty used to be a shiny copper-brown color — it slowly turned green. — It's covered in copper. Over the years, air and rain created a green layer called a patina.
  - [T] Carrots used to be mostly purple or yellow before orange carrots became common. — Orange carrots became popular in Europe a few hundred years ago, thanks to Dutch growers.
  - [S] Humans and dinosaurs used to live at the same time. — The last big dinosaurs disappeared about 66 million years ago — long before the first humans.
  - [T] The first movies had no recorded sound — they were called “silent movies.” — The actors' lines appeared on cards, and a pianist often played live music in the theater.
  - [S] The first cell phones were tiny — smaller than a credit card. — The first ones were big and heavy — people called them “bricks”!
  - [T] Before refrigerators, many families used to keep food cold with big blocks of ice. — They had an “icebox,” and an iceman delivered fresh ice to their homes.
- **L14** (🍯 True or Silly? How Things Are Made):
  - [T] To make maple syrup, you boil the sap of maple trees until most of the water is gone. — The sap is mostly water. Boiling it for hours leaves the sweet syrup.
  - [T] It takes about 40 gallons of maple sap to make just 1 gallon of syrup. — That's why real maple syrup is so expensive!
  - [T] Popcorn pops because the water inside each kernel turns into steam. — The steam builds up pressure until the kernel bursts open.
  - [S] The “lead” in a pencil is made of real lead. — It's a mix of graphite and clay — no lead at all!
  - [S] Bees make honey from the leaves of trees. — Bees make honey from nectar, the sweet liquid inside flowers.
  - [T] To make croissants, bakers fold butter into the dough again and again to create thin layers. — That folding is called lamination — it makes croissants flaky.
  - [T] Chocolate is made from the beans of the cacao tree. — The beans are fermented, dried, roasted, and ground.
- **L15** (🔍 True or Silly? Two Sides of Everyday Things):
  - [T] Electric cars don't produce any exhaust from a tailpipe. — They don't even have a tailpipe! On the other hand, making their batteries uses a lot of energy and resources.
  - [S] Sitting very close to the TV permanently damages your eyes. — Eye doctors say it can make your eyes tired, but it doesn't cause permanent damage.
  - [T] A short nap of about 20 minutes can help you feel more alert. — Short naps can boost alertness. The downside of long naps: you can wake up groggy.
  - [S] Paper bags are always better for the environment than plastic bags. — It's complicated! Making paper bags uses a lot of water and energy, so you need to reuse them many times.
  - [T] After water, tea is the most popular drink in the world. — Billions of cups are drunk every day, especially in Asia and the Middle East.
  - [S] Most of the plastic ever made has been recycled. — Studies estimate that only around 9% of all plastic ever made has been recycled.
  - [T] Wind turbines can't make electricity when there's no wind. — That's one downside of wind power — so it's combined with other energy sources.
- **L16** (🔤 True or Silly? English & French Connections):
  - [T] For centuries after the Norman Conquest, French was the language of the English royal court. — After 1066, the kings of England spoke French — that's one reason English has so many French words!
  - [S] In English, “pain” means bread. — False friend! “Pain” means douleur. Bread is “bread.”
  - [S] In English, “actually” means “currently” (actuellement). — False friend! “Actually” = en fait. “Currently” = actuellement.
  - [T] In English, a “sensible” person is reasonable and makes good decisions. — False friend! “Sensible” = raisonnable. The French word « sensible » is “sensitive” in English.
  - [S] In English, a “library” is a store where you buy books. — A library = une bibliothèque (you borrow books). A store that sells books = a bookstore (une librairie).
  - [T] The most common letter in written English is “e.” — “E” appears more than any other letter — and it's the most common letter in French too!
  - [T] English is an official language in more than 50 countries. — Including Canada, India, Nigeria, Ireland, and many more.

### F. This-or-That / Would-You-Rather pairs already used

- **L5:** Get your tryout results right away, in front of everyone OR Wait a week and get them privately / One perfect plan A with no plan B OR Three OK plans you can switch between / Take a big risk that could pay off big OR Play it safe and get a small sure reward / Travel with no plans at all OR Plan every hour of the trip / Try out for something you love — and might fail OR Do something easy you're sure to succeed at / Know tomorrow's weather perfectly, every day OR Know your test grades one day early
- **L6:** Be extremely outgoing for a day OR Be extremely calm for a day / A friend who's a bit bossy but super loyal OR A friend who's really fun but not very reliable / Play the drums in front of 500 people OR Give a speech in front of your class / Be known as the funniest person in school OR Be known as the kindest person in school / A teacher who's extremely strict but fair OR A teacher who's really relaxed but disorganized / Everyone knows who you are deep down OR Keep a little mystery
- **L7:** In a game: attack early OR In a game: build a strong defense first / Always say exactly what you think OR Sometimes keep your opinion to yourself / Win an argument but annoy your friend OR Lose the argument but keep the peace / A friend who always agrees with you OR A friend who always challenges you / A live debate in English in front of the class OR A one-minute speech in English, alone, on camera / Play chess OR Play a strategy video game
- **L8:** Have exactly the same routine every day OR Never know what tomorrow will bring / Get up at 5:30 and have the whole afternoon free OR Sleep until 9:00 and study in the evening / Stay up all night to watch a meteor shower OR Get a full night's sleep before a big test / Eat the same breakfast every day forever OR Never eat the same breakfast twice / Live in a city that never sleeps OR Live in a quiet village where everything closes at 7:00 p.m. / Exercise for 10 minutes every day OR Exercise for 2 hours once a week
- **L9:** Be able to fly OR Be able to become invisible / Speak every language perfectly OR Play every instrument perfectly / Go back 500 years for one day OR Go 500 years into the future for one day / Be mayor of your city for a year OR Run your school for a year / Live on a quiet island with no internet OR Live in a huge city with no nature / Have lots of money but little free time OR Have lots of free time but little money
- **L10:** Start at a new school in your city, knowing no one OR Move abroad with your best friend / Trip and fall in front of the whole school OR Forget your words in the middle of a speech / Eat lunch alone for a week OR Have no phone for a month / One best friend you can tell everything OR A big group of fun friends / A friend who always listens but never gives advice OR A friend who always gives advice but rarely listens / Say sorry first, even if it's not your fault OR Wait for the other person to say sorry
- **L11:** Get advice from a friend your age OR Get advice from an adult with experience / Study a little every day OR Study a lot the weekend before / A strict but super clear teacher OR A fun but disorganized teacher / Study in total silence OR Study with music on / Be a peer tutor and help others OR Have a peer tutor help you / Hear the honest truth, even if it hurts OR Hear something kind, even if it's not the whole truth
- **L12:** Plan your whole weekend in advance OR Decide everything at the last minute / Study abroad for a year in high school OR Take a gap year after high school / Practice something one hour every day OR Practice seven hours once a week / Know exactly what job you'll have in ten years OR Have no idea and be surprised / Perform on stage for 1,000 people OR Perform for three strict judges / Make big plans and sometimes fail OR Make small plans and always succeed
- **L13:** Be a teen in the 1980s, with no internet OR Be a teen today, with everything online / Be 8 years old again for a week OR Jump ahead to age 25 for a week / Only write letters to your friends OR Only call your friends on a landline / Travel with a paper map only OR Travel with a GPS, but take no photos at all / Get back every toy you've ever owned OR Get back every photo you've ever deleted / Do a live interview on the radio OR Ride the scariest roller coaster in the world
- **L14:** Learn to skateboard from a pro in one day OR Learn to surf slowly over three months / Learn something new from a written guide OR Learn it from a video tutorial / Cook a three-course meal with a recipe OR Cook something with no recipe at all / Teach a 6-year-old to read OR Teach your grandparents to use social media / Build furniture with instructions in Swedish OR Find your way in a new city with no phone / Learn to drive with your parents OR Learn to drive with an instructor you've never met
- **L15:** Join a club that meets once a month, with nobody you know OR Join a club that meets three times a week, with your best friend / Live by the ocean, but far from your friends OR Live in a gray city, next to all your friends / A weekend job that pays well but is boring OR A weekend job you love that pays very little / Be brilliant but always forgetful OR Be average but always in a great mood / Travel the world alone OR Explore your own country with friends / No social media for a year OR No sugar for a year
- **L16:** Rewatch your favorite episode of the season OR Get a sneak peek of Season Two / Speak perfect English, but with a strong French accent OR Have a perfect American accent, but make small mistakes / Spend a month at an American high school OR Spend a week in each of five English-speaking countries / Only watch shows in English from now on OR Only listen to music in English from now on / Be a guest on a real talk show OR Host your own podcast in English / Remember every word you've ever learned OR Never feel nervous speaking English again

### G. Sentence Builder model sentences already used

- **L5:** If I make the team, I'll train five days a week. | If I don't make it this year, I'll try again. | If it rains on Saturday, we'll watch a movie instead. | Take a jacket in case it gets cold. | I won't sign up unless my best friend does too. | When I get home, I'll text you right away.
- **L6:** On the outside she seems shy, but deep down she's confident. | Yuki is surprisingly confident when she plays the drums. | My best friend can be a bit bossy sometimes. | He's not very talkative until he gets to know you. | Deep down, my dad is extremely sensitive. | She's easygoing about most things, but not about music.
- **L7:** I see your point, but defense works better for me. | That's true; however, there's another way to look at it. | I'm not sure I agree with that idea. | To be fair, Tomás wins a lot of games. | I could be wrong, but I think that's a bit unfair. | Let's agree to disagree and finish the game.
- **L8:** I usually get up at seven, but not on Sundays. | Priya hardly ever misses her morning study session. | Once in a while, she stays up until sunrise. | We always eat together, except when my mom works late. | I'm hardly ever late for school. | Most of the time, I do my homework right after school.
- **L9:** If Kwame were mayor, he would plant trees everywhere. | If I had unlimited money, I would build a skatepark. | If I didn't have my phone, I would feel lost. | What would you do if you were me? | If he wrote the letter, he wouldn't sugarcoat anything. | If I lived in Accra, I would learn to speak Twi.
- **L10:** That must have been so hard for you. | You must have felt so lonely at lunch. | I can't imagine how you felt that day. | She must have been relieved when someone invited her. | Starting over in a new city must be exhausting. | It sounds like a really frustrating situation.
- **L11:** Have you thought about breaking your notes into sections? | Why don't you put your phone in another room? | You could try saving five euros every week. | If I were you, I'd join a club to meet people. | What if you tried teaching it to a friend? | Good advice always includes a next step.
- **L12:** Théo is meeting his violin teacher tomorrow afternoon. | He's going to record himself to hear his mistakes. | I'm thinking about joining the school orchestra. | Don't worry, I'll lend you my umbrella. | Are you doing anything special this weekend? | What are you going to do after high school?
- **L13:** Manon used to be terrified of public speaking. | Now she loves being on the debate team. | There used to be a video store on my street. | I didn't use to drink coffee at all. | Did you use to play an instrument as a kid? | I used to hate mushrooms, but these days I love them.
- **L14:** First, put your back foot on the tail. | Next, slide your front foot toward the nose. | Once you've jumped, keep the board flat under your feet. | Don't look down at your feet while you jump. | Finally, bend your knees again when you land. | Never skip a step, even a small one.
- **L15:** On one hand, the nature club meets outdoors. | On the other hand, it meets once a month. | The downside is that it takes three afternoons a week. | Zoé loves nature, whereas her best friend loves math. | I keep going back and forth between the two clubs. | For Zoé, the most important thing is her friends.
- **L16:** Noah used to avoid speaking up in group projects. | Now he organizes his team's meetings. | This season, I've gotten much better at giving my opinion. | Have you thought about starting with one sentence? | Next season, I'm going to watch a series in English. | If I were Noah, I would try the competition.

### I. Story-maker (plan) frames and Big Talk topics already used

- **L5:** plan “🗓️ Your Saturday: Plan A + Plan B”: If the weather's nice, I'll … → If it rains, I'll … → I'll also visit my grandparents unless … → Either way, at night I'll … · talk: You're the guest now! Talk for 90 seconds about something real coming up for you. Can you check all six?
- **L6:** plan “🎨 Create a Character With Two Sides”: On the outside, she seems … → But deep down, she's … → Nobody at school knows that she … → With her close friends, she's … · talk: Describe someone you know well for 90 seconds — their two sides. Can you check all six?
- **L7:** plan “🗣️ Build Your Debate Answer”: I see your point: it's true that … → However, I'm not sure a total ban is fair, because … → Maybe a better idea is to … → In the end, … · talk: Jonathan gives a strong opinion. Disagree politely for 90 seconds. Can you check all six?
- **L8:** plan “🗓️ My Week: The Rule and the Exceptions”: On weekdays, I usually … → But once in a while, I … → I hardly ever … → I always go to bed before eleven, except when … · talk: Describe your typical week for 90 seconds — and what breaks the routine. Can you check all six?
- **L9:** plan “🌈 Design Your Dream World”: If I were mayor, I would … → If I had all the money I wanted, I would … → If I had a superpower, I would … → But honestly, I wouldn't … · talk: Talk for one minute: if you were in charge of your town, what would you change? Can you check all six?
- **L10:** plan “🤝 Be a Great Friend”: First, I'd say: … → Then I'd ask: … → After that, I'd offer to … → But I wouldn't say: … · talk: Jonathan tells you about a tough day he had. React for one minute — can you check all six?
- **L11:** plan “🧭 Build Your Advice”: First, I'd say: … → Then I'd ask: “Have you thought about … → If I were her, tonight I'd … → Finally, I'd tell her: … · talk: Jonathan tells you about a real problem he has. Give him advice for one minute — can you check all six?
- **L12:** plan “🗓️ My Next Few Months”: This week, I'm … → Over the next few months, I'm going to … → I'm also thinking about … → And I promise I'll … · talk: Talk for one minute about your next few months. Can you check all six?
- **L13:** plan “🗺️ My Then & Now Portrait”: When I was little, I used to … → But these days, I … → Things changed when … → But one thing hasn't changed: I still … · talk: Talk for one to two minutes: how have YOU changed in the last few years? Can you check all six?
- **L14:** plan “🗺️ Perfect Saturday Guide for an Exchange Student”: First, … → Next, … → Once you've done that, … → Finally, … · talk: Teach Jonathan how to do something you know well — a recipe, a game, a skill. Can you check all six?
- **L15:** plan “🗺️ Weigh Your Dream Weekend Trip”: I'd love to … → On one hand, it would be … → On the other hand, the downside is that … → All things considered, I think I'd … · talk: Talk about a real choice you're facing — big or small. Weigh both sides, then decide. Can you check all six?
- **L16:** plan “🎬 My Season One Finale Speech”: This season, I've … → Looking back, something that's easier now is … → Next season, I'm going to … → And if I could do anything in English, I would … · talk: This is your big moment. Talk for two minutes about your English journey this season. Can you check all six?

### J. Named characters with age and home town found anywhere in the lesson data

- L5: Diego, 15, from Buenos Aires
- L6: Yuki, 15, from Osaka
- L6: Yuki Tanaka, 15, from Osaka
- L7: Marco, 15, from Lisbon
- L7: Marco Silva, 15, from Lisbon
- L8: Priya, 15, from Mumbai
- L8: Priya Patel, 15, from Mumbai
- L9: Kwame, 15, from Accra
- L11: Amélie, 15, from Montreal
- L12: Théo, 16, from Lyon
- L13: Manon Rousseau, 15, from Bordeaux
- L14: Léo Dubois, 15, from Nice
- L15: Zoé Lambert, 15, from Toulouse
- L16: Noah Petit, 16, from Strasbourg

## 9. Running time and pacing

- The lesson is 45 minutes. The slide minutes of Episodes 13–16 add up to **47** (2 + 4 + 4 + 5 + 5 + 4 + 5 + 3 + 3 + 4 + 3 + 4 + 1); Episodes 5–12 add up to 48. `ee_validate.py` warns if a new episode's total leaves 45–49.
- Stars: the page can award up to 45 by itself (vocab 1, sort 9–10, builder 12, mcq 6, true or silly 6–7, speech 1, two truths 3, talk 6); Jonathan adds +1 for each detailed answer. Gold is 42.
- Speaking load grows inside each episode: starters (slide 2) → three-sentence answers on the wheel (4) → the guest's story rebuilt sentence by sentence (5–7) → a defended choice (8) → a four-part speech delivered in her own words (10) → three free sentences (11) → the long turn (12). Season Two's stages change what slide 12 demands: a full story of 60–90 seconds (Stage 1), an argued position (Stage 2), then hosting (Stage 3). Write the checklist and the wheel for that demand; do not add slides.

## 10. Before you hand a lesson in

```
python3 /home/claude/work/ee/ee_validate.py berenice/Berenice_Lesson<N>_<Name>.html          # add --final for the last lesson of the course
NODE_PATH=$(npm root -g) node /home/claude/work/ee/ee_test.js berenice/Berenice_Lesson<N>_<Name>.html
```

`ee_validate.py` checks the fixed blocks byte for byte, the noindex tag, the protection notice, the word "session", the British-spelling list, typing fields, audio files, every data block, other students' names and the certificate rule. `ee_test.js` opens the page at 1280×800 and 390×844, plays every slide with the right answers taken from `L`, and fails on any console error, failed request, sideways overflow or unreachable last slide. Both must print `OK`. Then read the lesson once in the browser as Jonathan would run it: the scripts cannot judge whether a fact is true, whether a builder sentence has a second valid order, or whether the French is good.

House rules from the approved plan, in one place: American English; the word "lesson" in file names, the title and the header strip, "episode" in what Bérénice reads on the slides, never "session"; never name another student; no medical or learning history; no holiday wording or dates in the hello and goodbye text; facts true and checkable, no invented statistics, no recent sports results; no audio of any kind for this student; French typed the way the existing lessons type it (accents, « guillemets » with a space inside, a space before ! ? : and straight apostrophes).
