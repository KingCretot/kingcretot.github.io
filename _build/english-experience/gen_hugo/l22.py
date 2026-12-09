# Hugo, Lesson 22 — The Greatest Match Ever (Fri Mar 26, 2027)
# Grammar: past narration, commentary style (past simple + past continuous). Opens Stage 2 (narrate and imagine).
# The match is INVENTED: Redrock FC vs. Stormhaven United, Golden Star Cup final. No real team, player or result.
import sys
sys.path.insert(0, '/home/claude/work/ee/gen_hugo')
from common_21_22 import write_lesson, TIERS, OFR

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append({
    "type": "intro", "min": 2,
    "title": "🎙️ The Greatest Match Ever ⚽",
    "sub": "You're the commentator: tell the story of a final that never happened!",
    "subFr": "C'est toi le commentateur : raconte une finale qui n'a jamais existé !",
    "emojis": "🎙️⚽🏟️🥅🏆",
    "goal": "I can tell the story of a match like a commentator: what was happening, and what happened next.",
    "goalFr": "Je peux raconter un match comme un commentateur : ce qui était en train de se passer, et ce qui s'est passé ensuite.",
    "how": [["⭐ Full sentence = star", "Phrase complète = étoile"],
            ["🎞️ Background (was …ing) or action (scored)?", "Arrière-plan (was …ing) ou action (scored) ?"],
            ["😎 Fool Jonathan with a match story", "Piège Jonathan avec une histoire de match"]],
    "tutor": "Lesson 22 opens Stage 2 (narrate and imagine). Stage 2 sentence target: three or more linked past sentences (while, when, suddenly, then, so, in the end). Stretch sentence today (slide 12, line 4): one long sentence with a background, an action and a result. The match is INVENTED on purpose: Redrock FC against Stormhaven United in the Golden Star Cup final, with invented players (Vega, Okoro, Marsh, Stone). Keep real clubs and real results out of it. Grammar: Lesson 9 introduced was / were + -ing for history; today it becomes storytelling. Background in progress = past continuous; each action of the story = past simple. French traps: the imparfait is NOT always -ing (states: was, knew, wanted — never “was knowing”); one short finished action is never continuous (“Vega scored,” not “was scoring”); « pendant le match » = during the match, « pendant que » = while. Irregular verbs to drill: shoot–shot, run–ran, hit–hit, win–won, lose–lost, send–sent, beat–beat, blow–blew."
})

# 2 ---------------------------------------------------------------- chat (recycles Lessons 20 and 21)
slides.append({
    "type": "chat", "min": 4,
    "title": "💬 Warm-Up Chat",
    "sub": "Tap a question for answer starters. Then ask Jonathan back!",
    "subFr": "Touche une question pour des débuts de réponse. Puis pose-la à Jonathan !",
    "items": [
        {"q": "Hey Hugo! How was your week? Give me the highlights!",
         "fr": "Salut Hugo ! Comment s'est passée ta semaine ? Raconte-moi les meilleurs moments !",
         "starters": [["The highlight was… After that, I…", "Le meilleur moment, c'était… Après ça, j'ai…"],
                      ["Nothing special happened, but on Wednesday I…", "Il ne s'est rien passé de spécial, mais mercredi j'ai…"]]},
        {"q": "Quick review: name one thing in soccer that was invented to help the referee.",
         "fr": "Petite révision : cite une chose dans le foot qui a été inventée pour aider l'arbitre.",
         "starters": [["… was invented to help the referee. It is used to…", "… a été inventé(e) pour aider l'arbitre. Ça sert à…"],
                      ["I remember that… were first used in…", "Je me souviens que… ont été utilisés pour la première fois en…"]]},
        {"q": "Do you think a match is better in the stadium or on TV?",
         "fr": "Penses-tu qu'un match est mieux au stade ou à la télé ?",
         "starters": [["I think it's better… because…, although…", "Je pense que c'est mieux… parce que…, même si…"],
                      ["Although the stadium is…, I prefer… because…", "Même si le stade est…, je préfère… parce que…"]]},
        {"q": "When you watch a match, do you listen to the commentators? What do they shout when there's a goal?",
         "fr": "Quand tu regardes un match, est-ce que tu écoutes les commentateurs ? Que crient-ils quand il y a un but ?",
         "starters": [["Yes, I do. They usually shout…", "Oui. En général, ils crient…"],
                      ["Not really. I prefer to…", "Pas vraiment. Je préfère…"]]}
    ],
    "tutor": "Recycling. Question 2 brings back Lesson 21 (the passive: yellow and red cards, goal-line technology, VAR, vanishing spray, the whistle). Question 3 brings back Lesson 20: I think… because…, although… Question 4 leads into today: he is the commentator. After each answer, point to “Ask me back!”"
})

# 3 ---------------------------------------------------------------- vocab
slides.append({
    "type": "vocab", "min": 5,
    "title": "🏟️ Match Day Vocabulary",
    "sub": "Tap to flip. Read the example like a commentator, then make your own sentence!",
    "subFr": "Touche pour retourner. Lis l'exemple comme un commentateur, puis fais ta propre phrase !",
    "items": [
        {"e": "🕐", "w": "kickoff", "ex": "At kickoff, the fans were already singing.", "fr": "le coup d'envoi"},
        {"e": "⏸️", "w": "halftime", "ex": "At halftime, Redrock was losing 2–0.", "fr": "la mi-temps"},
        {"e": "⏱️", "w": "stoppage time", "ex": "The referee added five minutes of stoppage time.", "fr": "le temps additionnel"},
        {"e": "🚫", "w": "foul", "ex": "The referee saw the foul and gave a free kick.", "fr": "une faute"},
        {"e": "🛡️", "w": "defender", "ex": "Two defenders were running after him.", "fr": "un défenseur"},
        {"e": "🚪", "w": "locker room", "ex": "At halftime, nobody was talking in the locker room.", "fr": "le vestiaire"},
        {"e": "↗️", "w": "cross", "ex": "He sent a perfect cross from the left side.", "fr": "un centre"},
        {"e": "🙆", "w": "header", "ex": "Vega scored with a header in the last minute.", "fr": "une tête"},
        {"e": "🦶", "w": "tackle", "ex": "The captain won the ball with a clean tackle.", "fr": "un tacle"},
        {"e": "🥅", "w": "crossbar", "ex": "The ball hit the crossbar and bounced out.", "fr": "la barre transversale"},
        {"e": "🔥", "w": "comeback", "ex": "From 0–2 to 3–2: what a comeback!", "fr": "une remontée (une « remontada »)"},
        {"e": "🔄", "w": "substitute", "ex": "The coach sent on a substitute in the second half.", "fr": "un remplaçant"}
    ],
    "tutor": "American commentators say “soccer,” “field,” “tie” and “locker room”; “kickoff,” “halftime” and “comeback” are written as one word. Have him find the tense on each card: were singing / was losing / were running / was talking = background; added, saw, gave, sent, scored, won, hit = actions. “Striker” and “goalkeeper” come back from Lesson 18. “Sub” is the short form of substitute."
})

# 4 ---------------------------------------------------------------- wheel
slides.append({
    "type": "wheel", "min": 6,
    "title": "🎡 Spin the Commentator Wheel!",
    "sub": "Spin, then tell it with at least THREE linked sentences.",
    "subFr": "Fais tourner, puis raconte avec au moins TROIS phrases reliées.",
    "hub": "🎙️",
    "items": [
        {"e": "⚽", "q": "Tell me about your first practice with a real team. What was happening when you arrived?", "st": "When I arrived, the other kids were… Then the coach…", "fr": "Raconte-moi ton premier entraînement dans une vraie équipe. Que se passait-il quand tu es arrivé ?"},
        {"e": "🌧️", "q": "Tell me about a match or a P.E. class in terrible weather. What happened?", "st": "It was raining and we were… Suddenly…", "fr": "Raconte-moi un match ou un cours d'EPS par un temps horrible. Que s'est-il passé ?"},
        {"e": "😂", "q": "What is the funniest thing that happened during one of your games?", "st": "We were playing… when suddenly…", "fr": "Quelle est la chose la plus drôle qui soit arrivée pendant un de tes matchs ?"},
        {"e": "📺", "q": "The last time you watched a match on TV, who were you watching with, and what happened?", "st": "I was watching with… In the first half,… Then…", "fr": "La dernière fois que tu as regardé un match à la télé, avec qui le regardais-tu, et que s'est-il passé ?"},
        {"e": "🟥", "q": "Tell me about a time a referee made a decision you didn't like. What happened next?", "st": "We were… when the referee… After that,…", "fr": "Raconte-moi une fois où un arbitre a pris une décision qui ne t'a pas plu. Que s'est-il passé ensuite ?"},
        {"e": "🎮", "q": "Tell the story of your last video game match like a commentator.", "st": "I was winning / losing… when… In the end,…", "fr": "Raconte ta dernière partie de jeu vidéo comme un commentateur."},
        {"e": "🏫", "q": "What was happening around you when you arrived at school this morning?", "st": "When I arrived, some kids were…, and… Then…", "fr": "Que se passait-il autour de toi quand tu es arrivé au collège ce matin ?"},
        {"e": "😱", "q": "Tell me about a time you almost won — but lost at the end.", "st": "We were winning… but then… In the end,…", "fr": "Raconte-moi une fois où tu as failli gagner — mais où tu as perdu à la fin."},
        {"e": "🧤", "q": "Imagine it: last night, you were the goalkeeper in a penalty shootout. What happened?", "st": "The striker was walking to the ball. I… and then…", "fr": "Imagine : hier soir, tu étais le gardien pendant une séance de tirs au but. Que s'est-il passé ?"},
        {"e": "🏟️", "q": "Imagine it: yesterday, you walked onto the field with your favorite team. What was the crowd doing?", "st": "The crowd was… I was… Then the referee…", "fr": "Imagine : hier, tu es entré sur le terrain avec ton équipe préférée. Que faisait le public ?"},
        {"e": "🔔", "q": "Tell me about your last break at school, minute by minute.", "st": "First, we were… Then… After that,…", "fr": "Raconte-moi ta dernière récré, minute par minute."},
        {"e": "🎉", "q": "Tell me about the last time you celebrated something. Who was there, and what did you do?", "st": "We were celebrating… Everyone was… Then we…", "fr": "Raconte-moi la dernière fois que tu as fêté quelque chose. Qui était là, et qu'avez-vous fait ?"}
    ],
    "tutor": "Stage 2 raises the bar from two sentences to THREE linked ones: count them on your fingers. Listen for one background (was / were + -ing) and at least two actions (past simple), joined with when, then, suddenly, so, in the end. The two “Imagine it” questions are invented stories told in the past. If he names a real match, let him tell it, but do not correct or confirm real scores."
})

# 5 ---------------------------------------------------------------- sort
slides.append({
    "type": "sort", "min": 5,
    "title": "🧠 Background, Action, or Feeling?",
    "sub": "The Golden Star Cup final! Read the sentence and the verb in ( ). Which kind of verb fills the blank?",
    "subFr": "La finale de la Golden Star Cup ! Lis la phrase et le verbe entre ( ). Quel type de verbe complète la phrase ?",
    "how": "Ask yourself: Was it an action already IN PROGRESS? → BACKGROUND (was / were + -ing) · Was it one action in the story? → ACTION (past simple) · Is it a feeling or a fact (be, know, want, seem)? → past simple, NEVER -ing",
    "howFr": "Demande-toi : c'était une action déjà EN COURS ? → ARRIÈRE-PLAN (was / were + -ing) · C'était une action de l'histoire ? → ACTION (prétérit) · C'est un sentiment ou un fait (be, know, want, seem) ? → prétérit, JAMAIS -ing",
    "buckets": [
        {"name": "🎞️ BACKGROUND — was / were + -ing", "rule": "An action in progress: the picture behind the story.", "fr": "Une action en cours : le décor de l'histoire.", "ex": "The fans were singing.", "c": "#0F8B8D"},
        {"name": "⚡ ACTION — past simple", "rule": "One action in the story: it happened, and it was over.", "fr": "Une action de l'histoire : elle a eu lieu, et c'est fini.", "ex": "Vega scored.", "c": "#E8573C"},
        {"name": "🧊 FEELING or FACT — past simple, never -ing", "rule": "be, know, want, seem: these verbs don't take -ing.", "fr": "be, know, want, seem : ces verbes ne prennent pas -ing.", "ex": "Everybody knew his name.", "c": "#7c3aed"}
    ],
    "items": [
        {"s": "While thousands of fans ___ (sing) in the rain, the two captains shook hands.", "b": 0,
         "why": "“While” + an action in progress → WERE SINGING.",
         "fr": "Pendant que des milliers de supporters ___ (chanter) sous la pluie, les deux capitaines se sont serré la main.",
         "whyFr": "« While » + une action en cours → WERE SINGING."},
        {"s": "In the 10th minute, Stormhaven ___ (score) the first goal.", "b": 1,
         "why": "One action at one moment (the 10th minute) → SCORED.",
         "fr": "À la 10e minute, Stormhaven ___ (marquer) le premier but.",
         "whyFr": "Une action à un moment précis (la 10e minute) → SCORED."},
        {"s": "At halftime, the Redrock players ___ (be) angry and very quiet.", "b": 2,
         "why": "A feeling, with “be” → WERE. Never “were being angry.”",
         "fr": "À la mi-temps, les joueurs de Redrock ___ (être) en colère et très silencieux.",
         "whyFr": "Un sentiment, avec « be » → WERE. Jamais « were being angry »."},
        {"s": "The coach ___ (talk) quietly in the locker room when one player suddenly stood up.", "b": 0,
         "why": "The talk was in progress when something interrupted it → WAS TALKING.",
         "fr": "L'entraîneur ___ (parler) calmement dans le vestiaire quand un joueur s'est levé d'un coup.",
         "whyFr": "Le discours était en cours quand quelque chose l'a interrompu → WAS TALKING."},
        {"s": "Everybody in the stadium ___ (know) that Redrock needed a miracle.", "b": 2,
         "why": "“Know” is a fact in your head, not an action → KNEW. Never “was knowing.”",
         "fr": "Tout le monde dans le stade ___ (savoir) que Redrock avait besoin d'un miracle.",
         "whyFr": "« Know » est un fait dans la tête, pas une action → KNEW. Jamais « was knowing »."},
        {"s": "In the 60th minute, the Redrock coach ___ (send) on a 17-year-old substitute.", "b": 1,
         "why": "One action at one moment → SENT (irregular: send, sent).",
         "fr": "À la 60e minute, l'entraîneur de Redrock ___ (faire entrer) un remplaçant de 17 ans.",
         "whyFr": "Une action à un moment précis → SENT (irrégulier : send, sent)."},
        {"s": "The defenders ___ (watch) Vega when the young substitute ran behind them.", "b": 0,
         "why": "They were busy watching Vega at that moment → WERE WATCHING.",
         "fr": "Les défenseurs ___ (surveiller) Vega quand le jeune remplaçant est passé dans leur dos.",
         "whyFr": "Ils étaient occupés à surveiller Vega à ce moment-là → WERE WATCHING."},
        {"s": "The young substitute ___ (want) the ball every single time.", "b": 2,
         "why": "“Want” is a feeling → WANTED. Never “was wanting.”",
         "fr": "Le jeune remplaçant ___ (vouloir) le ballon à chaque fois.",
         "whyFr": "« Want » est un sentiment → WANTED. Jamais « was wanting »."},
        {"s": "The goalkeeper ___ (jump), but the ball hit the crossbar and went in.", "b": 1,
         "why": "Three quick actions in a row: JUMPED, hit, went in.",
         "fr": "Le gardien ___ (sauter), mais le ballon a touché la barre transversale et il est entré.",
         "whyFr": "Trois actions rapides à la suite : JUMPED, hit, went in."},
        {"s": "It ___ (rain) hard when the referee added five minutes of stoppage time.", "b": 0,
         "why": "The rain was in progress — the weather is the background → WAS RAINING.",
         "fr": "Il ___ (pleuvoir) fort quand l'arbitre a ajouté cinq minutes de temps additionnel.",
         "whyFr": "La pluie était en cours — la météo, c'est le décor → WAS RAINING."},
        {"s": "In the last minute, Vega ___ (shoot) from far outside the box and won the final.", "b": 1,
         "why": "One action, then another one → SHOT (irregular: shoot, shot).",
         "fr": "À la dernière minute, Vega ___ (tirer) de très loin et a gagné la finale.",
         "whyFr": "Une action, puis une autre → SHOT (irrégulier : shoot, shot)."},
        {"s": "After the third goal, the Stormhaven captain ___ (seem) completely lost.", "b": 2,
         "why": "“Seem” describes how he looked, not an action → SEEMED. Never “was seeming.”",
         "fr": "Après le troisième but, le capitaine de Stormhaven ___ (sembler) complètement perdu.",
         "whyFr": "« Seem » décrit son air, pas une action → SEEMED. Jamais « was seeming »."}
    ],
    "hint": "Clues: “while” or “when + another action” with something in progress → was / were + -ing. A minute on the clock, or quick actions in a row → past simple. And be, know, want, seem → past simple, never -ing.",
    "hintFr": "Indices : « while » ou « when + une autre action » avec quelque chose en cours → was / were + -ing. Une minute au chrono, ou des actions rapides à la suite → prétérit. Et be, know, want, seem → prétérit, jamais -ing.",
    "doneMsg": "🎙️ Star commentator! Now tell Jonathan the whole final from memory: Redrock 3, Stormhaven 2.",
    "doneMsgFr": "🎙️ Commentateur vedette ! Maintenant, raconte toute la finale à Jonathan de mémoire : Redrock 3, Stormhaven 2.",
    "tutor": "He names the bucket, you tap it, then he says the whole sentence: were singing / scored / were / was talking / knew / sent / were watching / wanted / jumped / was raining / shot / seemed. The third bucket is the new step after Lesson 9: French imparfait (« savait », « voulait », « était ») is past SIMPLE in English for these verbs. The cards come in random order; at the end he puts the story back in order out loud. Everything here is invented."
})

# 6 ---------------------------------------------------------------- builder
slides.append({
    "type": "builder", "min": 5,
    "title": "🧩 Sentence Builder: Live Commentary",
    "sub": "Tap the words in the right order. Then shout it like a commentator!",
    "subFr": "Touche les mots dans le bon ordre. Puis crie-le comme un commentateur !",
    "rounds": [
        {"e": "🎶", "p": "fans — sing — when — match — start", "fr": "supporters — chanter — quand — match — commencer",
         "a": "The fans were singing when the match started.", "afr": "Les supporters chantaient quand le match a commencé."},
        {"e": "👕", "p": "While — Vega — run — a defender — pull his shirt", "fr": "Pendant que — Vega — courir — un défenseur — tirer son maillot",
         "a": "While Vega was running, a defender pulled his shirt.", "afr": "Pendant que Vega courait, un défenseur lui a tiré le maillot."},
        {"e": "🧤", "p": "goalkeeper — jump — but — not fast enough", "fr": "gardien — sauter — mais — pas assez rapide",
         "a": "The goalkeeper jumped, but he was not fast enough.", "afr": "Le gardien a sauté, mais il n'a pas été assez rapide."},
        {"e": "👀", "p": "defenders — not watch — the young substitute", "fr": "défenseurs — ne pas surveiller — le jeune remplaçant",
         "a": "The defenders were not watching the young substitute.", "afr": "Les défenseurs ne surveillaient pas le jeune remplaçant."},
        {"e": "⚡", "p": "After — stop the ball — score the winner", "fr": "Après — arrêter le ballon — marquer le but de la victoire",
         "a": "After he stopped the ball, he scored the winner.", "afr": "Après avoir arrêté le ballon, il a marqué le but de la victoire."},
        {"e": "🔥", "p": "Redrock — lose — at halftime — but — win — in the end", "fr": "Redrock — perdre — à la mi-temps — mais — gagner — à la fin",
         "a": "Redrock was losing at halftime, but they won in the end.", "afr": "Redrock perdait à la mi-temps, mais ils ont gagné à la fin."}
    ],
    "tutor": "First try = 2 ⭐. The capital letter and the comma show where each half starts and ends. Rounds 1, 2 and 6 mix both tenses; round 4 is the negative (were not watching); round 5 is two actions in order, both past simple (“the winner” = the winning goal). After each one, ask “What happened next?” so he adds one more sentence: that is the Stage 2 habit."
})

# 7 ---------------------------------------------------------------- mcq
slides.append({
    "type": "mcq", "min": 5,
    "title": "🛠️ Fix the Mistake!",
    "sub": "French speakers often make these mistakes. Which sentence is correct in American English?",
    "subFr": "Les francophones font souvent ces erreurs. Quelle phrase est correcte en anglais américain ?",
    "items": [
        {"e": "⚽", "q": "Vega's goal took one second. Which sentence is correct?",
         "o": ["Vega was scoring in the 89th minute.", "Vega scored in the 89th minute.", "Vega has scored in the 89th minute."], "c": 1,
         "why": "One short, finished action at a clear time → past simple: scored.",
         "no": {"0": "A goal is one quick action, not a long one in progress: scored.", "2": "With a finished time (in the 89th minute), use the past simple."},
         "fr": "Le but de Vega a duré une seconde. Quelle phrase est correcte ?", "ofr": OFR,
         "whyFr": "Vega a marqué à la 89e minute. — Une action courte et terminée, à un moment précis → prétérit : scored."},
        {"e": "🙋", "q": "How do you say « Il voulait le ballon »?",
         "o": ["He wanted the ball.", "He was wanting the ball.", "He did wanted the ball."], "c": 0,
         "why": "“Want” is a feeling: past simple, never -ing.",
         "no": {"1": "French trap: « voulait » is not “was wanting.” Feelings don't take -ing.", "2": "No “did” in a normal positive sentence: He wanted."},
         "fr": "Comment dit-on « Il voulait le ballon » ?", "ofr": OFR,
         "whyFr": "Il voulait le ballon. — « Want » est un sentiment : prétérit, jamais -ing."},
        {"e": "🎯", "q": "Which past form of “shoot” is correct?",
         "o": ["He shooted from far away.", "He shoot from far away.", "He shot from far away."], "c": 2,
         "why": "“Shoot” is irregular: shoot → shot.",
         "no": {"0": "Not “shooted”: the past of shoot is shot.", "1": "That's the present. Yesterday: he shot."},
         "fr": "Quel passé de « shoot » est correct ?", "ofr": OFR,
         "whyFr": "Il a tiré de loin. — « Shoot » est irrégulier : shoot → shot."},
        {"e": "🌧️", "q": "How do you say « Pendant le match, il s'est mis à pleuvoir »?",
         "o": ["While the match, it started to rain.", "During the match, it started to rain.", "During the match was going, it started to rain."], "c": 1,
         "why": "During + a noun (during the match). While + a subject and a verb (while they were playing).",
         "no": {"0": "“While” needs a subject and a verb: While they were playing…", "2": "“During” goes with a noun only: during the match."},
         "fr": "Comment dit-on « Pendant le match, il s'est mis à pleuvoir » ?", "ofr": OFR,
         "whyFr": "Pendant le match, il s'est mis à pleuvoir. — During + un nom (during the match). While + un sujet et un verbe (while they were playing)."},
        {"e": "🧑‍⚖️", "q": "The referee missed it. Which sentence is correct?",
         "o": ["The referee didn't saw the foul.", "The referee not saw the foul.", "The referee didn't see the foul."], "c": 2,
         "why": "didn't + base verb: didn't see.",
         "no": {"0": "After “didn't,” use the base verb: see, not saw.", "1": "In the past, the negative needs “didn't”: didn't see."},
         "fr": "L'arbitre ne l'a pas vue. Quelle phrase est correcte ?", "ofr": OFR,
         "whyFr": "L'arbitre n'a pas vu la faute. — didn't + verbe de base : didn't see."},
        {"e": "🏟️", "q": "How do you say « Il y avait beaucoup de supporters dans le stade »?",
         "o": ["There were a lot of fans in the stadium.", "It had a lot of fans in the stadium.", "There was having a lot of fans in the stadium."], "c": 0,
         "why": "« Il y avait » + plural = there WERE. It's a fact, so no -ing.",
         "no": {"1": "French trap (« il y avait »). English says “there were,” not “it had.”", "2": "“There were” is a fact, not an action in progress: no -ing."},
         "fr": "Comment dit-on « Il y avait beaucoup de supporters dans le stade » ?", "ofr": OFR,
         "whyFr": "Il y avait beaucoup de supporters dans le stade. — « Il y avait » + pluriel = there WERE. C'est un fait, donc pas de -ing."},
        {"e": "🎶", "q": "Two things were happening at the same time. Which sentence is correct?",
         "o": ["The fans was singing while the players were warming up.", "The fans were singing while the players were warming up.", "The fans were sing while the players were warming up."], "c": 1,
         "why": "Plural subject → were + -ing, on both sides of “while.”",
         "no": {"0": "“Fans” is plural: were singing.", "2": "After “were,” you need -ing: were singing."},
         "fr": "Deux choses se passaient en même temps. Quelle phrase est correcte ?", "ofr": OFR,
         "whyFr": "Les supporters chantaient pendant que les joueurs s'échauffaient. — Sujet pluriel → were + -ing, des deux côtés de « while »."}
    ],
    "tutor": "Ask him to say the correct sentence out loud, then make a new one with the same rule about the invented final. Scores: Americans read 3–2 as “three to two.” Reminder from Lesson 18: you win a match, but you beat a team (Redrock beat Stormhaven). The match and the score are invented."
})

# 8 ---------------------------------------------------------------- tot
slides.append({
    "type": "tot", "min": 4,
    "title": "⚖️ Would You Rather? Match Day Edition",
    "sub": "Pick one — defend your choice, then tell a tiny story!",
    "subFr": "Choisis — défends ton choix, puis raconte une mini-histoire !",
    "frame": "I'd rather… because… One time, I was… when…",
    "frameFr": "Je préférerais… parce que… Une fois, j'étais en train de… quand…",
    "items": [
        {"a": ["🏠", "Play a final at home, in front of your own fans", "Jouer une finale à domicile, devant tes supporters"],
         "b": ["✈️", "Play a final far away, in a huge, famous stadium", "Jouer une finale très loin, dans un immense stade célèbre"]},
        {"a": ["🎙️", "Be the commentator of a big final", "Être le commentateur d'une grande finale"],
         "b": ["🧑‍⚖️", "Be the referee of a big final", "Être l'arbitre d'une grande finale"]},
        {"a": ["😎", "Win 5–0 in an easy match", "Gagner 5–0 dans un match facile"],
         "b": ["🔥", "Win 4–3 after a crazy comeback", "Gagner 4–3 après une remontée folle"]},
        {"a": ["🌧️", "Play a final in pouring rain", "Jouer une finale sous une pluie battante"],
         "b": ["🥵", "Play a final in terrible heat", "Jouer une finale par une chaleur terrible"]},
        {"a": ["🔄", "Come on as a substitute and score", "Entrer comme remplaçant et marquer"],
         "b": ["⏱️", "Play the whole match and never touch the ball", "Jouer tout le match sans jamais toucher le ballon"]},
        {"a": ["🥈", "Lose a final after the match of your life", "Perdre une finale après le match de ta vie"],
         "b": ["🏆", "Win a final without leaving the bench", "Gagner une finale sans quitter le banc"]}
    ],
    "tutor": "Stage 2 on a small scale: the reason, then a mini story in the past (“One time, I was playing goalkeeper when…”). A real memory or an invented one are both fine. You take the other side and tell your own two-sentence story so he hears the model."
})

# 9 ---------------------------------------------------------------- tos
slides.append({
    "type": "tos", "min": 3,
    "title": "📣 True or Silly? Match Facts",
    "sub": "Our final was invented — but these facts are real. Or are they?",
    "subFr": "Notre finale était inventée — mais ces faits sont vrais. Ou pas ?",
    "items": [
        {"e": "🇬🇧", "s": "The word “soccer” was invented in England, not in the United States.",
         "fr": "Le mot « soccer » a été inventé en Angleterre, pas aux États-Unis.", "t": True,
         "why": "Students at Oxford University made it from “association football” in the 1880s.",
         "whyFr": "Des étudiants de l'université d'Oxford l'ont formé à partir de « association football » dans les années 1880."},
        {"e": "⏱️", "s": "A soccer match is played in four quarters of 20 minutes.",
         "fr": "Un match de foot se joue en quatre quart-temps de 20 minutes.", "t": False,
         "why": "The rules say two halves of 45 minutes. Basketball is the sport with quarters!",
         "whyFr": "Les règles disent deux mi-temps de 45 minutes. C'est le basket qui se joue en quart-temps !"},
        {"e": "📻", "s": "The first live radio commentary of an English league match was in 1927.",
         "fr": "Le premier commentaire radio en direct d'un match du championnat anglais date de 1927.", "t": True,
         "why": "The BBC broadcast Arsenal against Sheffield United on January 22, 1927.",
         "whyFr": "La BBC a diffusé Arsenal contre Sheffield United le 22 janvier 1927."},
        {"e": "🎩", "s": "A “hat trick” means two goals by the same player in one match.",
         "fr": "Un « hat trick » (un coup du chapeau), c'est deux buts du même joueur dans un match.", "t": False,
         "why": "A hat trick is THREE goals by the same player in one match.",
         "whyFr": "Un coup du chapeau, c'est TROIS buts du même joueur dans un match."},
        {"e": "🎯", "s": "The first World Cup goal confirmed by goal-line technology was a goal for France.",
         "fr": "Le premier but de Coupe du monde confirmé par la technologie sur la ligne de but était un but pour la France.", "t": True,
         "why": "It happened against Honduras in 2014. The ball had only just crossed the goal line.",
         "whyFr": "C'était contre le Honduras en 2014. Le ballon venait tout juste de franchir la ligne de but."},
        {"e": "🧤", "s": "A goalkeeper can pick up the ball with his hands when a teammate kicks it back to him.",
         "fr": "Un gardien peut prendre le ballon avec les mains quand un coéquipier le lui passe au pied.", "t": False,
         "why": "Not since 1992! The back-pass rule was added to stop teams from wasting time.",
         "whyFr": "Plus depuis 1992 ! La règle de la passe en retrait a été ajoutée pour empêcher les équipes de gagner du temps."},
        {"e": "🇫🇷", "s": "The first penalty shootout in World Cup history was between West Germany and France.",
         "fr": "La première séance de tirs au but de l'histoire de la Coupe du monde a opposé la RFA et la France.", "t": True,
         "why": "It happened in a semifinal in Seville, Spain, in 1982.",
         "whyFr": "C'était en demi-finale à Séville, en Espagne, en 1982."},
        {"e": "⌚", "s": "The referee decides how much stoppage time is added.",
         "fr": "C'est l'arbitre qui décide de la durée du temps additionnel.", "t": True,
         "why": "The fourth official only shows the minimum on the board. The referee can add more, but not less.",
         "whyFr": "Le quatrième arbitre ne fait qu'afficher le minimum sur le panneau. L'arbitre peut en ajouter, mais pas en enlever."}
    ],
    "done": "📣 You know the game!",
    "doneFr": "📣 Tu connais le jeu !",
    "tutor": "These are long-standing facts about the game, not results. After each card, one follow-up in the past: “Did you know that before?” / “Who told you?” The 1982 semifinal is a famous one in France: if he knows the story, let him tell it in the past."
})

# 10 ---------------------------------------------------------------- plan
slides.append({
    "type": "plan", "min": 4,
    "title": "🎙️ Call the Final!",
    "sub": "Choose one for each part. Read your match report — then commentate it in your OWN words!",
    "subFr": "Choisis une option par partie. Lis ton résumé du match — puis commente-le avec TES mots !",
    "parts": [
        {"icon": "🕐", "label": "Kickoff", "fr": "Le coup d'envoi", "conn": "When the match started,", "connFr": "Quand le match a commencé,",
         "opts": [["🌧️", "it was raining hard.", "il pleuvait à verse."],
                  ["🎶", "the fans were singing.", "les supporters chantaient."],
                  ["🤝", "the two captains were still shaking hands.", "les deux capitaines se serraient encore la main."],
                  ["📢", "the Redrock coach was shouting orders.", "l'entraîneur de Redrock criait ses consignes."]]},
        {"icon": "⚡", "label": "First half", "fr": "La première mi-temps", "conn": "While Redrock was attacking,", "connFr": "Pendant que Redrock attaquait,",
         "opts": [["😮", "Stormhaven stole the ball and scored.", "Stormhaven a récupéré le ballon et a marqué."],
                  ["🦶", "a defender made a terrible tackle.", "un défenseur a fait un tacle terrible."],
                  ["📣", "the referee blew his whistle for a penalty.", "l'arbitre a sifflé un penalty."],
                  ["💦", "the goalkeeper slipped in the mud.", "le gardien a glissé dans la boue."]]},
        {"icon": "🔄", "label": "Second half", "fr": "La deuxième mi-temps", "conn": "In the second half, the substitute came on and", "connFr": "En deuxième mi-temps, le remplaçant est entré et",
         "opts": [["⚽", "scored with his first touch.", "a marqué sur son premier ballon."],
                  ["🥅", "hit the crossbar twice.", "a touché deux fois la barre transversale."],
                  ["↗️", "sent a perfect cross to Vega.", "a adressé un centre parfait à Vega."],
                  ["💨", "ran past three defenders.", "a dribblé trois défenseurs."]]},
        {"icon": "🏁", "label": "The ending", "fr": "La fin", "conn": "In stoppage time,", "connFr": "Dans le temps additionnel,",
         "opts": [["🙆", "Vega scored with a header, and the stadium exploded.", "Vega a marqué de la tête, et le stade a explosé."],
                  ["🧤", "the goalkeeper stopped a penalty, and Redrock won.", "le gardien a arrêté un penalty, et Redrock a gagné."],
                  ["😭", "everyone was crying when the referee ended the match.", "tout le monde pleurait quand l'arbitre a sifflé la fin du match."],
                  ["🎉", "the fans ran onto the field and carried the players.", "les supporters ont envahi le terrain et ont porté les joueurs."]]}
    ],
    "tutor": "Four linked sentences = the Stage 2 target. Point out the pattern: was raining / were singing / was attacking (background) + stole, scored, blew, slipped, came on, hit, ran (actions). He retells it in his own words WITHOUT reading, changes two parts, and adds the final score. The match is invented: any score he likes is right."
})

# 11 ---------------------------------------------------------------- ttl
slides.append({
    "type": "ttl", "min": 4,
    "title": "😎 Two Truths and a Lie",
    "sub": "Practice round first — find Caleb's lie! Use what you learned today.",
    "subFr": "D'abord un entraînement — trouve le mensonge de Caleb ! Utilise ce que tu as appris aujourd'hui.",
    "example": {
        "who": "Caleb, 13, from Nashville",
        "lines": ["Last Saturday, I was playing goalkeeper when it started to rain.",
                  "I was sitting on the bench when our coach called my name.",
                  "Then I scored a hat trick: one goal in the first half and one in the second."],
        "lie": 2,
        "why": "One goal + one goal = two goals. A hat trick is THREE goals — that's the lie!",
        "linesFr": ["Samedi dernier, je jouais gardien quand il s'est mis à pleuvoir.",
                    "J'étais assis sur le banc quand notre entraîneur m'a appelé.",
                    "Ensuite, j'ai réussi un coup du chapeau : un but en première mi-temps et un en deuxième."],
        "whyFr": "Un but + un but = deux buts. Un coup du chapeau, c'est TROIS buts — voilà le mensonge !"},
    "turn": "Your turn! Tell Jonathan 3 short match stories (2 true, 1 lie). Use “I was …ing when…” at least once.",
    "turnFr": "À toi ! Raconte à Jonathan 3 petites histoires de match (2 vraies, 1 fausse). Utilise « I was …ing when… » au moins une fois.",
    "tutor": "Then he tells you his 3 stories (soccer, P.E., video games: anything he played). Ask follow-ups in the past (What were you doing? What happened next?), guess, then tap the right button. Swap and give him 3 of yours."
})

# 12 ---------------------------------------------------------------- talk
slides.append({
    "type": "talk", "min": 3,
    "title": "🎤 Live Commentary Challenge",
    "sub": "You're live! Commentate the end of the final for one minute. Line 4 is your stretch sentence. Can you check all six?",
    "subFr": "Tu es en direct ! Commente la fin de la finale pendant une minute. La ligne 4 est ta phrase défi. Peux-tu tout cocher ?",
    "items": [
        ["Set the scene with was / were + -ing: “The fans were singing…”", "Plante le décor avec was / were + -ing : « The fans were singing… »"],
        ["Say three actions in a row: “He ran, he shot, he scored!”", "Dis trois actions à la suite : « He ran, he shot, he scored! »"],
        ["Link two sentences with “while,” “when,” or “suddenly.”", "Relie deux phrases avec « while », « when » ou « suddenly »."],
        ["⭐ Stretch sentence: a background, an action, AND a result with “so.”", "⭐ Phrase défi : un décor, une action ET un résultat avec « so »."],
        ["Use two words from today: crossbar, header, comeback…", "Utilise deux mots du jour : crossbar, header, comeback…"],
        ["Give the final score, then ask Jonathan: “What were you doing when…?”", "Donne le score final, puis demande à Jonathan : « What were you doing when…? »"]
    ],
    "tutor": "Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “While the crowd was singing, Vega ran past two defenders and scored, so the stadium went wild.” Stage 2 starts here: he leads a few linked sentences on his own; do not feed him lines. Let him speak without interruption; note 2–3 mistakes (watch for “was scoring,” “shooted,” “while the match”) to fix at the end."
})

# 13 ---------------------------------------------------------------- victory
slides.append({
    "type": "victory", "min": 1,
    "title": "🏆 What a Match, Hugo!",
    "sub": "You told a whole final like a real commentator!",
    "subFr": "Tu as raconté toute une finale comme un vrai commentateur !",
    "tiers": TIERS,
    "msg": "See you next week! Next time: Survival Island — what will you do if you're alone on an island?",
    "msgFr": "À la semaine prochaine ! La prochaine fois : l'île de la survie — que feras-tu si tu es seul sur une île ?",
    "tutor": "First lesson of Stage 2 (narrate and imagine). Next lesson: Survival Island, if… will / would (chains of consequences). Before he leaves, ask for the story of the final one last time in three sentences."
})

L = {"brand": "Hugo • Lesson 22", "student": "Hugo Carreau", "lesson": "Lesson 22 — The Greatest Match Ever", "slides": slides}

if __name__ == '__main__':
    write_lesson(L, 'Hugo_Lesson22_TheGreatestMatchEver.html')
