#!/usr/bin/env python3
"""Scratch builder: Lesson 14 template + per-lesson content -> lesson file. Not part of the repo."""
import re, sys

HERE = '/tmp/ee_l20_22/'
REPO = '/home/claude/kingcretot.github.io/elina/'
T = open(REPO + 'Elina_Lesson14_Animals_Sounds.html', encoding='utf-8', newline='').read()

SLIDES = r'''<!-- 1 MISSION -->
<section class="slide active">
<div class="card">
  <div class="top"><span class="kicker">Lesson [[N]] · [[topic]] · Episode [[N]]</span><span class="mins">1 min</span></div>
  <h2 class="t">[[s1_h]]</h2><span class="fr">[[s1_hfr]]</span>
  <div class="bibi"><div class="b">🦇</div><p>[[s1_bibi]]<span class="fr">[[s1_bibifr]]</span></p></div>
  <div class="big-goal"><small>Today I can… / Aujourd'hui, je peux…</small>[[s1_goal]]<span class="fr">[[s1_goalfr]]</span></div>
  <p class="lead">Every full sentence you say = ⭐. Can you get <b>40 stars</b> today?<span class="fr">Chaque phrase complète = une étoile ⭐. Tu peux gagner 40 étoiles aujourd'hui ?</span></p>
  <details class="tutor"><summary>Tutor notes · how this lesson runs (≈45 min)</summary><div class="in">
    <b>Zoom setup:</b> you share the screen and click everything; Elina only talks. Tap <b>⭐ +1</b> in the top bar each time she says a full English sentence (it's the score for the whole lesson). Each slide shows its target minutes.<br>
    <b>Pattern of the day:</b> [[s1_pattern]]<br>
    <b>French-speaker traps:</b> [[s1_traps]]<br>
    <b>Fun fact for her:</b> [[s1_fact]]<br>
    <b>Correcting:</b> never "No." Repeat it back correctly ([[s1_correct]]) and let her say it again for the star.
  </div></details>
</div>
</section>

<!-- 2 WARM-UP -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Warm-Up · On discute</span><span class="mins">3 min</span></div>
  <h2 class="t">👋 Let's Catch Up!</h2><span class="fr">On discute un peu !</span>
  <p class="lead">Answer with a full sentence. Then ask me back!<span class="fr">Réponds avec une phrase complète. Puis pose-moi la question !</span></p>
  <div class="qgrid" id="warmQs">
    <div class="qcard" data-st="w1"><button class="spk" data-a="w1">🔊</button><div class="tx">😊 How are you today?<span class="fr">Comment tu vas aujourd'hui ?</span></div></div>
    <div class="qcard" data-st="w2"><button class="spk" data-a="w2">🔊</button><div class="tx">[[w2]]<span class="fr">[[w2fr]]</span></div></div>
    <div class="qcard" data-st="w3"><button class="spk" data-a="w3">🔊</button><div class="tx">[[w3]]<span class="fr">[[w3fr]]</span></div></div>
    <div class="qcard" data-st="w4"><button class="spk" data-a="w4">🔊</button><div class="tx">[[w4]]<span class="fr">[[w4fr]]</span></div></div>
  </div>
  <p style="font-weight:700;margin:10px 0 4px;">💬 Answer starters <span class="fr inl">Pour commencer ta réponse</span> · <span id="stWhich" style="color:var(--pool1)">tap a question</span></p>
  <div class="starters" id="warmStarters"></div>
  <div class="askback">🔁 <b>Your turn:</b> [[s2_ask]]<span class="fr">[[s2_askfr]]</span></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">
    [[s2_tutor]]
  </div></details>
</div>
</section>

<!-- 3 REMEMBER WHEEL -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Remember? · Spin the wheel</span><span class="mins">2 min</span></div>
  <h2 class="t">🎡 Spin &amp; Answer!</h2><span class="fr">Fais tourner la roue et réponds !</span>
  <p class="lead">[[s3_lead]]<span class="fr">[[s3_leadfr]]</span></p>
  <div class="wheel-wrap"><div class="pointer">👉</div><div class="wheel" id="wheel"></div><div class="wq" id="wq">Press SPIN!<span class="fr">Appuie sur SPIN !</span></div></div>
  <div class="row center"><button class="btn gold" id="spinWheel">🎡 SPIN!</button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s3_tutor]]</div></details>
</div>
</section>

<!-- 4 STORY -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Listen · Story time</span><span class="mins">3 min</span></div>
  <h2 class="t">[[s4_h]]</h2><span class="fr">[[s4_hfr]]</span>
  <p class="lead">Listen and watch the pictures. Look at the time on each picture!<span class="fr">Écoute et regarde les images. Regarde le moment de la journée sur chaque image !</span></p>
  <div class="row"><button class="btn gold" id="playStory">▶ Play the story</button></div>
  <div class="story" id="story"></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s4_tutor]]</div></details>
</div>
</section>

<!-- 5 STORY CHECK -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Did you understand? · Story quiz</span><span class="mins">3 min</span></div>
  <h2 class="t">🤔 Bibi Quiz</h2><span class="fr">Le quiz de Bibi</span>
  <p class="lead">Say the answer in a sentence first. Then choose!<span class="fr">Dis la réponse avec une phrase d'abord. Puis choisis !</span></p>
  <div id="storyQuiz"></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s5_tutor]]</div></details>
</div>
</section>

<!-- 6a WORDS -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">New words · [[s6_kick]]</span><span class="mins">3 min</span></div>
  <h2 class="t">[[s6_h]]</h2><span class="fr">[[s6_hfr]]</span>
  <p class="lead">[[s6_lead]]<span class="fr">[[s6_leadfr]]</span></p>
  <div class="pics" id="wordPics"></div>
  <div class="row center" style="margin-top:10px;"><button class="btn ghost" id="hideWords">🙈 Hide the words <span class="fr inl">Cacher les mots</span></button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s6_tutor]]</div></details>
</div>
</section>

<!-- 6b FLASH -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Game · Flash</span><span class="mins">2 min</span></div>
  <h2 class="t">⚡ Flash Game!</h2><span class="fr">Le jeu Flash !</span>
  <div class="qgrid" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr));">
    <div class="qcard" style="cursor:default">1️⃣ <div class="tx">I press FLASH.<span class="fr">J'appuie sur FLASH.</span></div></div>
    <div class="qcard" style="cursor:default">2️⃣ <div class="tx">A picture shows for 3 seconds.<span class="fr">Une image apparaît 3 secondes.</span></div></div>
    <div class="qcard" style="cursor:default">3️⃣ <div class="tx">Say it fast: "[[s7_model]]"<span class="fr">Dis vite : « [[s7_model]] »</span></div></div>
    <div class="qcard" style="cursor:default">4️⃣ <div class="tx">Then we check the answer!<span class="fr">Puis on vérifie la réponse !</span></div></div>
  </div>
  <div class="flash" id="flash"><span class="e">⚡</span>Ready?<span class="fr" style="color:#d9ccff">Prête ?</span></div>
  <div class="ptsbig" id="flashCount">Round 0</div>
  <div class="row center" style="margin-top:8px;"><button class="btn gold" id="flashGo">⚡ FLASH!</button><button class="btn" id="flashGot">✅ She said it! ⭐</button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s7_tutor]]</div></details>
</div>
</section>

<!-- 7 SENTENCE CHAIN -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Build long sentences · Chain challenge</span><span class="mins">4 min</span></div>
  <h2 class="t">[[s8_h]]</h2><span class="fr">[[s8_hfr]]</span>
  <p class="lead">[[s8_lead]]<span class="fr">[[s8_leadfr]]</span></p>
  <div class="lvlbar" id="chainLv"></div>
  <div class="starters"><span class="starter">first <span class="fr">d'abord</span></span><span class="starter">then <span class="fr">ensuite</span></span><span class="starter">next <span class="fr">après</span></span><span class="starter">after that <span class="fr">puis</span></span><span class="starter">and finally <span class="fr">et enfin</span></span></div>
  <div class="chainbox" id="chainBox"></div>
  <div class="pics" id="chainPics"></div>
  <div class="row center" style="margin-top:10px;"><button class="btn" id="chainFinish">🏁 Finish the chain <span class="fr inl">Terminer</span></button><button class="btn gold" id="chainRead">🔊 Hear my chain</button><button class="btn ghost" id="chainUndo">↶ Undo</button><button class="btn ghost" id="chainReset">↺ New chain</button><button class="btn ghost" id="chainMode"></button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">
    [[s8_tutor]]
  </div></details>
</div>
</section>

<!-- 8 SORT -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">[[s9_kick]]</span><span class="mins">3 min</span></div>
  <h2 class="t">[[s9_h]]</h2><span class="fr">[[s9_hfr]]</span>
  <p class="lead">[[s9_lead]]<span class="fr">[[s9_leadfr]]</span></p>
  <div class="card-now"><div class="big" id="sortNow"></div></div>
  <div class="row center"><button class="btn ghost" id="sortStart">↺ Start over</button></div>
  <div class="board" id="sortBoard"></div>
  <div class="msg" id="sortMsg"></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s9_tutor]]</div></details>
</div>
</section>

<!-- 9 FIX BIBI -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Think! · Fix Bibi's mistakes</span><span class="mins">4 min</span></div>
  <h2 class="t">🕵️ Bibi Is Mixed Up!</h2><span class="fr">Bibi s'est trompée !</span>
  <div class="bibi"><div class="b">🦇</div><p id="fixIntro"></p></div>
  <div class="stepper"><span class="st on" id="fs1">1 · Find the intruder <span class="fr inl">l'intrus</span></span><span class="st" id="fs2">2 · Put it in order <span class="fr inl">dans l'ordre</span></span><span class="st" id="fs3">3 · Tell it! <span class="fr inl">raconte</span></span></div>
  <div class="mixed" id="mixed"></div>
  <div class="order-row" id="fixSlots"></div>
  <div class="msg" id="fixMsg"></div>
  <div class="row center"><button class="btn ghost" id="fixReset">↺ Try again</button><button class="btn gold" id="fixNext">[[s10_next]]</button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">
    [[s10_tutor]]
  </div></details>
</div>
</section>

<!-- 10 TRUE OR SILLY -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">True or silly? · Spin</span><span class="mins">3 min</span></div>
  <h2 class="t">🎰 True or Silly?</h2><span class="fr">Vrai ou rigolo ?</span>
  <p class="lead">Spin! Read the sentence. Is it <b>true</b> or <b>silly</b>? If it's silly, fix it: <b>"[[s11_fix]]"</b><span class="fr">Lis la phrase. C'est vrai ou rigolo ? Si c'est rigolo, corrige-la : « [[s11_fixfr]] »</span></p>
  <div class="slots"><div class="reel" id="r1"><span class="e">[[s11_e1]]</span>[[s11_t1]]<span class="fr">[[s11_t1fr]]</span></div><div class="reel" id="r2"><span class="e">[[s11_e2]]</span>[[s11_t2]]<span class="fr">[[s11_t2fr]]</span></div></div>
  <div class="row center"><button class="btn gold" id="spin">🎰 SPIN!</button><button class="btn ghost" id="sayIt">🔊 Hear it</button></div>
  <div class="row center" style="margin-top:8px;"><button class="btn" data-v="true">✅ True! <span class="fr inl">Vrai !</span></button><button class="btn red" data-v="silly">🤪 That's silly! <span class="fr inl">Rigolo !</span></button></div>
  <div class="msg" id="verdict"></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s11_tutor]]</div></details>
</div>
</section>

<!-- 11 SOUND SPOT -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Sound spot · [[s12_kick]]</span><span class="mins">2 min</span></div>
  <h2 class="t">[[s12_h]]</h2><span class="fr">[[s12_hfr]]</span>
  <div class="tongue">[[s12_tongue]]<span class="fr">[[s12_tonguefr]]</span></div>
  <p class="lead">[[s12_lead]]<span class="fr">[[s12_leadfr]]</span></p>
  <div class="pairs">
[[s12_pairs]]
  </div>
  <div class="twister">[[s12_tw]]<span class="fr">[[s12_twfr]]</span></div>
  <div class="row center"><button class="btn gold" data-a="snd_twister">🔊 Hear it</button><button class="btn ghost" id="mystery">🎲 Mystery word</button></div>
  <div class="msg" id="thMsg"></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s12_tutor]]</div></details>
</div>
</section>

<!-- 12 PICTURE REVEAL -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Game · Picture reveal</span><span class="mins">3 min</span></div>
  <h2 class="t">🧩 What's Behind the Squares?</h2><span class="fr">Qu'est-ce qui se cache derrière les carrés ?</span>
  <p class="lead">I take away one square at a time. Guess with a full sentence: <b>"[[s13_model]]"</b> Fewer squares gone = more points!<span class="fr">J'enlève un carré à la fois. Devine avec une phrase complète. Moins de carrés enlevés = plus de points !</span></p>
  <div class="reveal" id="reveal"><div class="pic-under" id="revealPic">[[s13_e]]</div><div class="tiles" id="tiles"></div></div>
  <div class="ptsbig" id="revealPts">Points for this round: 9</div>
  <div class="row center" style="margin-top:8px;"><button class="btn gold" id="revealNew">🎲 New picture</button><button class="btn" id="revealGot">✅ She got it!</button><button class="btn ghost" id="revealAll">👀 Show all</button></div>
  <div class="msg" id="revealMsg"></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s13_tutor]]</div></details>
</div>
</section>

<!-- 13 WOULD YOU RATHER -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Your opinion · Would you rather?</span><span class="mins">3 min</span></div>
  <h2 class="t">🤷 Would You Rather…?</h2><span class="fr">Tu préfères… ?</span>
  <p class="lead">Choose one and say <b>why</b> with <b>because</b>. Then ask me!<span class="fr">Choisis et dis <b>pourquoi</b> avec « because » (parce que). Puis pose-moi la question !</span></p>
  <div class="mcq" style="text-align:center;"><div class="q" style="justify-content:center;"><button class="spk" id="wyrSpk">🔊</button><span id="wyrQ"></span></div><span class="fr" id="wyrQfr"></span></div>
  <div class="wyr"><div class="side" id="wyrA"></div><div class="or">OR</div><div class="side" id="wyrB"></div></div>
  <div class="because">I'd rather ___ because ___.<span class="fr">Je préfère ___ parce que ___.</span></div>
  <div class="row center" style="margin-top:10px;"><button class="btn gold" id="wyrNext">➡ Next question</button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s14_tutor]]</div></details>
</div>
</section>

<!-- 14 BIG TALK -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">Big talk · [[s15_kick]]</span><span class="mins">3 min</span></div>
  <h2 class="t">[[s15_h]]</h2><span class="fr">[[s15_hfr]]</span>
  <p class="lead">[[s15_lead]]<span class="fr">[[s15_leadfr]]</span></p>
  <div class="storyboard" id="storyboard"></div>
  <p style="font-weight:700;margin:14px 0 2px;text-align:center;">🎭 Voice challenge: Elina says it again in a funny voice! Tap the voice for each round.<span class="fr">Défi des voix : Elina le redit avec une voix rigolote ! Touche la voix pour chaque tour.</span></p>
  <div class="levels" id="levels">
    <div class="lvl"><span class="e">🤫</span>Whisper<span class="fr">en chuchotant</span></div>
    <div class="lvl"><span class="e">🙂</span>Normal<span class="fr">normal</span></div>
    <div class="lvl"><span class="e">[[v3e]]</span>[[v3]]<span class="fr">[[v3fr]]</span></div>
    <div class="lvl"><span class="e">[[v4e]]</span>[[v4]]<span class="fr">[[v4fr]]</span></div>
  </div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s15_tutor]]</div></details>
</div>
</section>

<!-- 15 BOOK -->
<section class="slide">
<div class="card">
  <div class="top"><span class="kicker">My English Book · Page [[N]]</span><span class="mins">2 min</span></div>
  <h2 class="t">[[s16_h]]</h2><span class="fr">[[s16_hfr]]</span>
  <p class="lead">[[s16_lead]]<span class="fr">[[s16_leadfr]]</span></p>
  <div class="book" id="book"></div>
  <div class="row" style="margin-top:10px;"><button class="btn gold" id="readBook">🔊 Read my page</button></div>
  <details class="tutor"><summary>Tutor prompts</summary><div class="in">[[s16_tutor]]</div></details>
</div>
</section>

<!-- 16 CEREMONY -->
<section class="slide">
<div class="card" style="text-align:center;">
  <div class="top"><span class="kicker">Ceremony · Episode [[N]] complete</span><span class="mins">1 min</span></div>
  <h2 class="t">🏅 Thank You, Expert Elina!</h2><span class="fr">Merci, experte Elina !</span>
  <div class="bibi" style="text-align:left;"><div class="b">🦇</div><p>[[s17_bibi]]<span class="fr">[[s17_bibifr]]</span></p></div>
  <div class="stats">
    <div class="stat"><div class="v" id="stStars">0</div><div class="k">⭐ sentences / phrases</div></div>
    <div class="stat"><div class="v" id="stMedal">—</div><div class="k">🏅 medal / médaille</div></div>
  </div>
  <div style="text-align:left;">
    <div class="cando">[[c1]]<span class="fr">[[c1fr]]</span></div>
    <div class="cando">[[c2]]<span class="fr">[[c2fr]]</span></div>
    <div class="cando">[[c3]]<span class="fr">[[c3fr]]</span></div>
    <div class="cando">[[c4]]<span class="fr">[[c4fr]]</span></div>
  </div>
  <div class="row center" style="margin-top:12px;"><button class="btn gold" id="medal">🥇 Open your medal!</button></div>
  <details class="tutor" style="text-align:left;"><summary>Tutor: before you go</summary><div class="in">[[s17_hw]]</div></details>
</div>
</section>
'''

def build(name):
    raw = open(HERE + name + '.txt', encoding='utf-8').read()
    C = {}
    for part in re.split(r'(?m)^@@', raw)[1:]:
        k, _, v = part.partition('\n')
        C[k.strip()] = v.strip('\n')
    FILE = C.pop('FILE'); DATA = C.pop('DATA')
    pairs = [tuple(l.split('|')) for l in C.pop('PAIRS').split('\n') if l.strip()]
    C['s12_pairs'] = '\n'.join('    <div class="pair"><button class="th" data-a="%s">%s</button><button data-a="%s">%s</button></div>' % p for p in pairs)
    i0 = T.index('<!-- 1 MISSION -->'); i1 = T.index('\n</div>\n<div class="nav">')
    D0 = '/* ---------- lesson data ---------- */\n'; E0 = '/* ---------- helpers ---------- */'
    d0 = T.index(D0) + len(D0); d1 = T.index(E0)
    slides = SLIDES
    used = set()
    for k, v in C.items():
        if '[[%s]]' % k in slides: used.add(k)
        slides = slides.replace('[[%s]]' % k, v)
    left = re.findall(r'\[\[[^\]]*\]\]', slides)
    assert not left, left
    unused = set(C) - used - {'title'}
    assert not unused, unused
    assert T[i1 - 11:i1] == '</section>\n', repr(T[i1 - 12:i1])
    out = T[:i0] + slides + T[i1:d0] + DATA.strip('\n') + '\n\n' + T[d1:]
    out = re.sub(r'<title>.*?</title>', lambda m: '<title>Elina\'s English — Lesson %s: %s</title>' % (C['N'], C['title']), out, count=1)
    assert '\r' not in out
    open(REPO + FILE, 'w', encoding='utf-8', newline='').write(out)
    print('wrote', FILE, len(out))

if __name__ == '__main__':
    for n in sys.argv[1:]: build(n)
