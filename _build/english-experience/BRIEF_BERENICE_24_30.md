# Brief: write Bérénice's Season Two, Stage 2 episodes (Episodes 24-30), Dec 9, 2026

Bérénice is a French teenager, a competitive swimmer, who learns English on Zoom with her tutor, Jonathan
King-Cretot (KingCretot Experience). Jonathan shares his screen and clicks everything; she only talks and NEVER
types. Her lessons are a talk show with a teen guest each episode, 45 minutes. She is doing very well: strong,
self-correcting pronunciation. Jonathan wants LONGER conversations from her and topics BEYOND swimming and school.

## Read these first (all under /home/claude/ee-src/_build/english-experience/)
1. `PLAN_v2_dec8.md` — the approved plan; your episodes are "BÉRÉNICE", Stage 2, "Argue it".
2. `SPEC_BERENICE.md` — how an episode is built and what is fixed. Follow it exactly. If it gives script paths
   under /home/claude/work/ee/, use /home/claude/ee-src/_build/english-experience/ instead.
3. The newest live episodes as your model for content, tone, length and how French is shown:
   `/home/claude/kingcretot.github.io/berenice/` Episodes 22 and 23 (files `Berenice_Lesson22_*.html`,
   `Berenice_Lesson23_*.html`), and skim 17-21 so you know what Stage 1 taught and which guests and topics are used.
4. Generators used before: `gen_berenice/`. Reuse that approach.

## The seven episodes and dates (Wednesdays, no skips)
24 Bright Ideas — passive (was invented by...) (Mar 10, 2027)
25 Fast Fashion — comparatives and superlatives used to argue (Mar 17)
26 The Great Food Debate — the main reason is..., what's more..., on the other hand... (Mar 24)
27 Small Changes, Big Planet — should / ought to; present passive (is recycled, are thrown away) (Mar 31)
28 School Rules: France vs. the USA — have to, are allowed to, should (Apr 7)
29 Dream Jobs — relative clauses (who / which / that); hope to, would like to (Apr 14)
30 What Would You Have Done? — third conditional (Apr 21)
Episode 23 (Breaking News, the Stage 1 review) comes before yours. Episode 31 (Summer Plans) follows.

## Jonathan's rules (all binding)
- Topics scaffold and grow; she must learn. Sentences get longer and stronger. Each episode reuses language from the
  two before it, has a stated target, and ends with a stretch moment where she speaks longer than in Stage 1:
  in Stage 2 she ARGUES a position with reasons and answers a counter-argument (aim for a 60-90 second turn).
- Fun and interesting for a teenager; real thinking, not follow-along. More talk from her each episode.
- American English. Say "episode" or "lesson", never "session". French shown exactly the way Episodes 22-23 show it;
  correct French.
- Never name another student or a real child; the teen guests are invented characters (keep them clearly fictional;
  do not reuse a guest's name from Episodes 17-23 unless the format brings guests back). If a sibling is needed, say
  "your sister" with no name. No medical or learning history. Nothing she must type.
- Facts must be true and checkable (inventors and dates in 24; fashion and environment figures in 25 and 27;
  school rules in France and the USA in 28: word them carefully, "many schools", not "all"). No invented statistics.
  No results of recent sports events.
- No holiday greetings or dates in hello/goodbye text. No new audio files, no paid services; use exactly the audio
  approach of Episodes 22-23.
- No completion certificate in these episodes.
- Every activity has exactly one correct answer and the key is true. In sentence builders, avoid items where a
  second word order is also correct (the validator warns on movable words; read each warning and fix the item).

## Where to write
- Episodes: `/home/claude/kingcretot.github.io/berenice/Berenice_Lesson<N>_<Name>.html` (same naming as 17-23).
- Generator scripts and notes: `/home/claude/ee-src/_build/english-experience/gen_berenice/ee_e<first>_<last>/`.
- Touch NO other file. Do not edit `berenice/index.html`. No git add, commit or push. No network commands.

## Checks (both must print OK for every episode before you report)
```
cd /home/claude/kingcretot.github.io
python3 /home/claude/ee-src/_build/english-experience/ee_validate.py berenice/Berenice_Lesson<N>_<Name>.html
NODE_PATH=$(npm root -g) node /home/claude/ee-src/_build/english-experience/ee_test.js berenice/Berenice_Lesson<N>_<Name>.html
```

## Report back (short)
For each episode: file name, title, guest, target, stretch task, both check results, and anything you are unsure of
(a fact, a French phrase, an item with two possible right answers, a validator warning you kept). Nothing is live.
