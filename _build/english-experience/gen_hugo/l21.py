# Hugo, Lesson 21 — Inventions That Changed the Game (Fri Mar 19, 2027)
# Grammar: the passive (was invented by… / is used to… / is made of…). Closes Stage 1 (opinions with reasons).
import sys
sys.path.insert(0, '/home/claude/work/ee/gen_hugo')
from common_21_22 import write_lesson, TIERS, OFR

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append({
    "type": "intro", "min": 2,
    "title": "💡 Inventions That Changed the Game ⚽",
    "sub": "Who invented it? What is it used for? And which invention is the best?",
    "subFr": "Qui l'a inventé ? À quoi ça sert ? Et quelle est la meilleure invention ?",
    "emojis": "💡🥅🟨📺⚽",
    "goal": "I can say who something was invented by and what it is used for — and defend my favorite invention with a reason.",
    "goalFr": "Je peux dire par qui une chose a été inventée et à quoi elle sert — et défendre mon invention préférée avec une raison.",
    "how": [["⭐ Full sentence = star", "Phrase complète = étoile"],
            ["🔧 Was invented by… / is used to…", "Was invented by… / is used to…"],
            ["😎 Fool Jonathan with an invention lie", "Piège Jonathan avec un mensonge sur une invention"]],
    "tutor": "Lesson 21 closes Stage 1 (opinions with reasons). Stage 1 sentence target: an opinion with a reason (I think… because…). Stretch sentence today (slide 12, line 5): one sentence with because AND although, with a passive inside. Grammar: Lesson 14 taught the past passive (was built, was led by). New today: the present passive (is used to + verb, is made of, are shown) next to the past passive (was invented by, were first used in), plus the question with the preposition at the end (What is it used for? Who was it invented by?). French traps: « on utilise » → is used; « est en cuir » → is made of leather; « a été inventé en 1889 » → was invented, not has been invented. Do not mix up “is used to mark” (passive) with “used to play” (old habit, Lesson 8). Every date and inventor in this lesson was checked; soccer's own origins and the vanishing spray's inventor are left out on purpose because they are disputed."
})

# 2 ---------------------------------------------------------------- chat (recycles Lessons 19 and 20)
slides.append({
    "type": "chat", "min": 4,
    "title": "💬 Warm-Up Chat",
    "sub": "Tap a question for answer starters. Then ask Jonathan back!",
    "subFr": "Touche une question pour des débuts de réponse. Puis pose-la à Jonathan !",
    "items": [
        {"q": "Hi Hugo! Have you done anything new since last Friday? What did you do?",
         "fr": "Salut Hugo ! As-tu fait quelque chose de nouveau depuis vendredi dernier ? Qu'as-tu fait ?",
         "starters": [["Yes, I have! On Saturday, I tried…", "Oui ! Samedi, j'ai essayé…"],
                      ["Not really. I haven't done anything new, but yesterday I…", "Pas vraiment. Je n'ai rien fait de nouveau, mais hier j'ai…"]]},
        {"q": "Have you ever built or fixed something yourself? When did you do it?",
         "fr": "As-tu déjà construit ou réparé quelque chose toi-même ? Quand l'as-tu fait ?",
         "starters": [["Yes, I have! I built… when I was…", "Oui ! J'ai construit… quand j'avais…"],
                      ["No, I've never built anything, but last year I fixed…", "Non, je n'ai jamais rien construit, mais l'an dernier j'ai réparé…"]]},
        {"q": "Do you think soccer was better before all the new technology?",
         "fr": "Penses-tu que le foot était mieux avant toutes les nouvelles technologies ?",
         "starters": [["I think it was better before because…, although…", "Je pense que c'était mieux avant parce que…, même si…"],
                      ["I don't think so because…, although…", "Je ne pense pas parce que…, même si…"]]},
        {"q": "Look around your room. Can you find something that was made in another country?",
         "fr": "Regarde autour de toi dans ta chambre. Peux-tu trouver un objet qui a été fabriqué dans un autre pays ?",
         "starters": [["My… was made in…", "Mon / Ma… a été fabriqué(e) en…"],
                      ["I'm not sure where my… was made, but I think…", "Je ne sais pas où mon / ma… a été fabriqué(e), mais je pense…"]]}
    ],
    "tutor": "Recycling. Question 1 and 2 bring back Lesson 19: present perfect for the experience (Have you done…? Have you ever built…?), then past simple as soon as he gives a time (On Saturday, I tried…; I built it when I was nine). Question 3 brings back Lesson 20: I think… because…, although… Question 4 is a first taste of today's passive: help him say “It was made in…”. After each answer, point to “Ask me back!”"
})

# 3 ---------------------------------------------------------------- vocab
slides.append({
    "type": "vocab", "min": 5,
    "title": "🔧 Invention Vocabulary",
    "sub": "Tap to flip. Read the example, then make your own sentence!",
    "subFr": "Touche pour retourner. Lis l'exemple, puis fais ta propre phrase !",
    "items": [
        {"e": "💡", "w": "inventor", "ex": "The inventor of the goal net was an engineer from Liverpool.", "fr": "un inventeur / une inventrice"},
        {"e": "📟", "w": "device", "ex": "A phone is a device that is used by people all over the world.", "fr": "un appareil"},
        {"e": "📜", "w": "patent", "ex": "A patent says: this idea is mine, and it can't be copied.", "fr": "un brevet"},
        {"e": "✏️", "w": "design", "ex": "The 1970 World Cup ball was designed to be easy to see on TV.", "fr": "concevoir"},
        {"e": "📈", "w": "improve", "ex": "New technology is used to improve the referee's decisions.", "fr": "améliorer"},
        {"e": "🧵", "w": "be made of", "ex": "Old soccer balls were made of leather.", "fr": "être fait de / être en"},
        {"e": "🧑‍⚖️", "w": "referee", "ex": "The referee is helped by two assistants on the sidelines.", "fr": "un arbitre"},
        {"e": "📣", "w": "whistle", "ex": "A whistle is blown to start the match.", "fr": "un sifflet"},
        {"e": "🥅", "w": "goal net", "ex": "Goal nets were invented in 1889.", "fr": "le filet (du but)"},
        {"e": "🦵", "w": "shin guards", "ex": "Shin guards must be worn in every official match.", "fr": "des protège-tibias"},
        {"e": "📏", "w": "goal line", "ex": "A goal is given when the whole ball crosses the goal line.", "fr": "la ligne de but"},
        {"e": "🔁", "w": "replay", "ex": "The goal was shown again in a slow-motion replay.", "fr": "un ralenti"}
    ],
    "tutor": "Every example is a passive on purpose: have him find “is / are / was / were + participle” on each card. Pronunciation: referee (ref-uh-REE), design (dih-ZYN, silent g), device (dih-VYS), whistle (silent t). “Referee” is often shortened to “ref.”"
})

# 4 ---------------------------------------------------------------- wheel
slides.append({
    "type": "wheel", "min": 6,
    "title": "🎡 Spin the Invention Wheel!",
    "sub": "Spin, then answer with at least TWO sentences.",
    "subFr": "Fais tourner, puis réponds avec au moins DEUX phrases.",
    "hub": "💡",
    "items": [
        {"e": "⚽", "q": "What is your soccer ball made of? What about your cleats?", "st": "I think my ball is made of… My cleats are made of…", "fr": "En quoi est fait ton ballon de foot ? Et tes crampons ?"},
        {"e": "🟨", "q": "Yellow and red cards were first used in 1970. How do you think referees warned players before that?", "st": "Before 1970, I think players were told…", "fr": "Les cartons jaunes et rouges ont été utilisés pour la première fois en 1970. À ton avis, comment les arbitres avertissaient-ils les joueurs avant ?"},
        {"e": "📺", "q": "Is VAR good or bad for soccer? Give a reason.", "st": "I think VAR is… because…, although…", "fr": "La VAR, c'est bien ou mauvais pour le foot ? Donne une raison."},
        {"e": "🎮", "q": "Which game or app would you love to be the inventor of? Why?", "st": "I'd love to be the inventor of… because…", "fr": "De quel jeu ou de quelle appli aimerais-tu être l'inventeur ? Pourquoi ?"},
        {"e": "🤖", "q": "Invent a robot for your house. What is it used for?", "st": "My robot is called… It is used to…", "fr": "Invente un robot pour ta maison. À quoi sert-il ?"},
        {"e": "🏫", "q": "What should be invented to make school easier?", "st": "A… should be invented. It would be used to…", "fr": "Que faudrait-il inventer pour rendre l'école plus facile ?"},
        {"e": "🇫🇷", "q": "Name something that was invented or created in France. What do you know about it?", "st": "… was invented in France. It is used to…", "fr": "Cite une chose qui a été inventée ou créée en France. Que sais-tu sur elle ?"},
        {"e": "🥅", "q": "Before 1889, soccer goals had no nets. What problems do you think that caused?", "st": "Without nets, I think… because…", "fr": "Avant 1889, les buts de foot n'avaient pas de filets. Quels problèmes cela posait-il, à ton avis ?"},
        {"e": "📱", "q": "Which device in your home is used the most? What is it used for?", "st": "The… is used the most. It's used to…", "fr": "Quel appareil est le plus utilisé chez toi ? À quoi sert-il ?"},
        {"e": "🚫", "q": "Which invention do you think the world would be better without?", "st": "I think the world would be better without… because…", "fr": "Sans quelle invention le monde serait-il meilleur, à ton avis ?"},
        {"e": "👟", "q": "If you could improve soccer cleats, what would you add?", "st": "If I could improve them, I would add… because…", "fr": "Si tu pouvais améliorer les crampons de foot, qu'ajouterais-tu ?"},
        {"e": "🔮", "q": "What do you think will be invented before you are 30?", "st": "I think… will be invented. It will be used to…", "fr": "À ton avis, qu'est-ce qui sera inventé avant tes 30 ans ?"}
    ],
    "tutor": "Listen for the passive in every answer: is made of, is used to, was invented, will be invented. Facts for you: goal nets, 1889 (John Brodie, Liverpool); cards first used at the 1970 World Cup. For the France question, two safe answers: braille (Louis Braille) and the Ballon d'Or (France Football magazine, 1956). The VAR question is the Stage 1 target: opinion + because (+ although)."
})

# 5 ---------------------------------------------------------------- sort
slides.append({
    "type": "sort", "min": 5,
    "title": "🧠 Was, Is, or Active?",
    "sub": "Read the sentence and the verb in ( ). Which form fills the blank? Then say the full sentence!",
    "subFr": "Lis la phrase et le verbe entre ( ). Quelle forme complète la phrase ? Puis dis la phrase entière !",
    "how": "Ask yourself: Does the subject DO the action? → ACTIVE · Was it done at a finished time in the past? → WAS / WERE + participle · Is it done now, or in general? → IS / ARE + participle",
    "howFr": "Demande-toi : le sujet FAIT l'action ? → ACTIVE · Ça a été fait à un moment terminé du passé ? → WAS / WERE + participe · Ça se fait maintenant, ou en général ? → IS / ARE + participe",
    "buckets": [
        {"name": "⏳ PAST PASSIVE — was / were + participle", "rule": "Something was done at a finished time in the past.", "fr": "Quelque chose a été fait à un moment terminé du passé.", "ex": "The first cards were shown in 1970.", "c": "#7c3aed"},
        {"name": "🔧 PRESENT PASSIVE — is / are + participle", "rule": "Something is done now, or in general.", "fr": "Quelque chose se fait maintenant, ou en général.", "ex": "A whistle is used by the referee.", "c": "#0F8B8D"},
        {"name": "💪 ACTIVE — the subject does it", "rule": "The doer is the subject: no was / were / is / are.", "fr": "Celui qui fait l'action est le sujet : pas de was / were / is / are.", "ex": "An engineer invented the goal net.", "c": "#E8573C"}
    ],
    "items": [
        {"s": "Goal nets ___ (invent) by an engineer from Liverpool in 1889.", "b": 0,
         "why": "A finished date (in 1889), and the nets didn't do anything → WERE INVENTED.",
         "fr": "Les filets de but ___ (inventer) par un ingénieur de Liverpool en 1889.",
         "whyFr": "Une date terminée (en 1889), et les filets n'ont rien fait → WERE INVENTED."},
        {"s": "Today, goal-line technology ___ (use) in many big competitions.", "b": 1,
         "why": "“Today” = now, and the technology doesn't act by itself → IS USED.",
         "fr": "Aujourd'hui, la technologie sur la ligne de but ___ (utiliser) dans beaucoup de grandes compétitions.",
         "whyFr": "« Today » = maintenant, et la technologie n'agit pas toute seule → IS USED."},
        {"s": "An English referee, Ken Aston, ___ (invent) yellow and red cards.", "b": 2,
         "why": "Ken Aston is the doer, so the verb is a normal past simple → INVENTED.",
         "fr": "Un arbitre anglais, Ken Aston, ___ (inventer) les cartons jaunes et rouges.",
         "whyFr": "Ken Aston fait l'action, donc le verbe est un simple prétérit → INVENTED."},
        {"s": "Yellow and red cards ___ (show) for the first time at the 1970 World Cup.", "b": 0,
         "why": "A finished time (1970), a plural subject → WERE SHOWN.",
         "fr": "Les cartons jaunes et rouges ___ (montrer) pour la première fois à la Coupe du monde 1970.",
         "whyFr": "Un moment terminé (1970), un sujet pluriel → WERE SHOWN."},
        {"s": "Most modern soccer balls ___ (make) of plastic materials, not leather.", "b": 1,
         "why": "True in general, a plural subject → ARE MADE of plastic materials.",
         "fr": "La plupart des ballons de foot modernes ___ (fabriquer) en matières plastiques, pas en cuir.",
         "whyFr": "Vrai en général, sujet pluriel → ARE MADE of plastic materials."},
        {"s": "As a teenager, Louis Braille ___ (invent) a reading system for blind people.", "b": 2,
         "why": "Louis Braille is the doer → INVENTED. In the passive: “Braille was invented by a teenager.”",
         "fr": "Adolescent, Louis Braille ___ (inventer) un système de lecture pour les personnes aveugles.",
         "whyFr": "Louis Braille fait l'action → INVENTED. Au passif : « Braille was invented by a teenager. »"},
        {"s": "The video game Tetris ___ (create) in Moscow in 1984.", "b": 0,
         "why": "A finished date (in 1984), and the game didn't create itself → WAS CREATED.",
         "fr": "Le jeu vidéo Tetris ___ (créer) à Moscou en 1984.",
         "whyFr": "Une date terminée (en 1984), et le jeu ne s'est pas créé tout seul → WAS CREATED."},
        {"s": "Every weekend, soccer matches ___ (show) on TV all over the world.", "b": 1,
         "why": "“Every weekend” = in general, a plural subject → ARE SHOWN.",
         "fr": "Chaque week-end, des matchs de foot ___ (diffuser) à la télé dans le monde entier.",
         "whyFr": "« Every weekend » = en général, sujet pluriel → ARE SHOWN."},
        {"s": "The Ballon d'Or ___ (create) by a French magazine in 1956.", "b": 0,
         "why": "A finished date (in 1956) + by → WAS CREATED by France Football.",
         "fr": "Le Ballon d'Or ___ (créer) par un magazine français en 1956.",
         "whyFr": "Une date terminée (en 1956) + by → WAS CREATED by France Football."},
        {"s": "In soccer today, a whistle ___ (use) to start and stop the game.", "b": 1,
         "why": "True now and in general → IS USED to start and stop the game.",
         "fr": "Dans le foot d'aujourd'hui, un sifflet ___ (utiliser) pour lancer et arrêter le jeu.",
         "whyFr": "Vrai maintenant et en général → IS USED to start and stop the game."},
        {"s": "In 1874, Sam Widdowson ___ (cut) a pair of cricket pads to make the first shin guards.", "b": 2,
         "why": "Tricky! Sam is the doer → CUT (past simple: cut, cut, cut — it never changes).",
         "fr": "En 1874, Sam Widdowson ___ (couper) une paire de jambières de cricket pour fabriquer les premiers protège-tibias.",
         "whyFr": "Piège ! Sam fait l'action → CUT (prétérit : cut, cut, cut — il ne change jamais)."},
        {"s": "The Telstar ball ___ (design) for the 1970 World Cup.", "b": 0,
         "why": "A finished time (1970), and the ball didn't design itself → WAS DESIGNED.",
         "fr": "Le ballon Telstar ___ (concevoir) pour la Coupe du monde 1970.",
         "whyFr": "Un moment terminé (1970), et le ballon ne s'est pas conçu tout seul → WAS DESIGNED."}
    ],
    "hint": "Find the subject. Does it DO the action (a person: Ken Aston, Louis Braille, Sam Widdowson)? → ACTIVE. If not: a finished date (in 1889, in 1970, in 1984) → was / were. “Today,” “every weekend,” “most modern…” → is / are.",
    "hintFr": "Trouve le sujet. Est-ce qu'il FAIT l'action (une personne : Ken Aston, Louis Braille, Sam Widdowson) ? → ACTIVE. Sinon : une date terminée (in 1889, in 1970, in 1984) → was / were. « Today », « every weekend », « most modern… » → is / are.",
    "doneMsg": "🔧 Passive pro! Now choose one object on your desk: say where it was made and what it is used for.",
    "doneMsgFr": "🔧 Pro du passif ! Maintenant, choisis un objet sur ton bureau : dis où il a été fabriqué et à quoi il sert.",
    "tutor": "He names the bucket, you tap it, then he says the whole sentence with the verb: were invented / is used / invented / were shown / are made / invented / was created / are shown / was created / is used / cut / was designed. Extension: turn the three ACTIVE sentences into passives (Yellow and red cards were invented by Ken Aston. The first shin guards were made from cricket pads)."
})

# 6 ---------------------------------------------------------------- builder
slides.append({
    "type": "builder", "min": 5,
    "title": "🧩 Sentence Builder: Inventor Edition",
    "sub": "Tap the words in the right order. Then say it like a science reporter!",
    "subFr": "Touche les mots dans le bon ordre. Puis dis-le comme un journaliste scientifique !",
    "rounds": [
        {"e": "🥅", "p": "first goal nets — invent — an engineer", "fr": "premiers filets de but — inventer — un ingénieur",
         "a": "The first goal nets were invented by an engineer.", "afr": "Les premiers filets de but ont été inventés par un ingénieur."},
        {"e": "🟥", "p": "red cards — not use — before the 1970 World Cup", "fr": "cartons rouges — ne pas utiliser — avant la Coupe du monde 1970",
         "a": "Red cards were not used before the 1970 World Cup.", "afr": "Les cartons rouges n'étaient pas utilisés avant la Coupe du monde 1970."},
        {"e": "🧴", "p": "vanishing spray — use — mark the line", "fr": "spray temporaire — utiliser — marquer la ligne",
         "a": "Vanishing spray is used to mark the line.", "afr": "Le spray temporaire sert à marquer la ligne."},
        {"e": "⚽", "p": "modern soccer ball — make — plastic, not leather", "fr": "ballon de foot moderne — fabriquer — plastique, pas cuir",
         "a": "A modern soccer ball is made of plastic, not leather.", "afr": "Un ballon de foot moderne est en plastique, pas en cuir."},
        {"e": "❓", "p": "Question! penalty kick — invent — by who?", "fr": "Question ! penalty — inventer — par qui ?",
         "a": "Who was the penalty kick invented by?", "afr": "Par qui le penalty a-t-il été inventé ?"},
        {"e": "📺", "p": "Opinion: VAR — useful — because — big mistakes — correct", "fr": "Avis : VAR — utile — parce que — grosses erreurs — corriger",
         "a": "I think VAR is useful because big mistakes are corrected.", "afr": "Je pense que la VAR est utile parce que les grosses erreurs sont corrigées."}
    ],
    "tutor": "First try = 2 ⭐. Rounds 1–2: past passive (were, were not). Rounds 3–4: present passive (is used to + verb, is made of). Round 5: in English the preposition goes to the END (Who was it invented by?); answer: by William McCrum, an Irish goalkeeper, in 1890. Round 6 is the Stage 1 target sentence: opinion + because, with a passive inside. Vanishing spray: the foam the referee sprays on the grass for a free kick; it disappears within minutes."
})

# 7 ---------------------------------------------------------------- mcq
slides.append({
    "type": "mcq", "min": 5,
    "title": "🛠️ Fix the Mistake!",
    "sub": "French speakers often make these mistakes. Which sentence is correct in American English?",
    "subFr": "Les francophones font souvent ces erreurs. Quelle phrase est correcte en anglais américain ?",
    "items": [
        {"e": "📣", "q": "You see a strange device. How do you ask « Ça sert à quoi ? »",
         "o": ["What is it used for?", "For what is it serving?", "What it is used for?"], "c": 0,
         "why": "What + is + it + used + FOR? The preposition goes at the end.",
         "no": {"1": "That's French word order. English: What is it used for?", "2": "In a question, “is” goes BEFORE “it”: What is it…?"},
         "fr": "Tu vois un appareil bizarre. Comment demandes-tu « Ça sert à quoi ? »", "ofr": OFR,
         "whyFr": "À quoi ça sert ? — What + is + it + used + FOR ? La préposition va à la fin."},
        {"e": "🧴", "q": "What does the referee do with vanishing spray? Which sentence is correct?",
         "o": ["It is used for mark the line.", "It is used to mark the line.", "It is used to marking the line."], "c": 1,
         "why": "is used TO + base verb (to mark) — or is used FOR + -ing (for marking).",
         "no": {"0": "After “for,” you need -ing: for marking. Or say: to mark.", "2": "After “is used to,” use the base verb: to mark."},
         "fr": "Que fait l'arbitre avec le spray temporaire ? Quelle phrase est correcte ?", "ofr": OFR,
         "whyFr": "Il sert à marquer la ligne. — is used TO + verbe de base (to mark) — ou is used FOR + -ing (for marking)."},
        {"e": "⚽", "q": "How do you say « Ce vieux ballon est en cuir »?",
         "o": ["This old ball is in leather.", "This old ball is made by leather.", "This old ball is made of leather."], "c": 2,
         "why": "Material → made OF: made of leather, made of plastic.",
         "no": {"0": "French trap (« en cuir »). English: made of leather.", "1": "“By” is for the person who made it: made by a company."},
         "fr": "Comment dit-on « Ce vieux ballon est en cuir » ?", "ofr": OFR,
         "whyFr": "Ce vieux ballon est en cuir. — Matière → made OF : made of leather, made of plastic."},
        {"e": "🌍", "q": "How do you say « On joue au foot dans le monde entier »?",
         "o": ["Soccer is play all over the world.", "Soccer plays all over the world.", "Soccer is played all over the world."], "c": 2,
         "why": "French « on » is often a passive in English: is + played.",
         "no": {"0": "After “is,” you need the participle: playED.", "1": "Soccer can't play — people play it. So: soccer IS PLAYED."},
         "fr": "Comment dit-on « On joue au foot dans le monde entier » ?", "ofr": OFR,
         "whyFr": "On joue au foot dans le monde entier. — Le « on » français devient souvent un passif en anglais : is + played."},
        {"e": "🥅", "q": "You want to know the inventor's name. Which question is correct?",
         "o": ["Who did invent the goal net?", "Who invented the goal net?", "Who was invent the goal net?"], "c": 1,
         "why": "When “who” is the subject, there's no “did”: Who invented…?",
         "no": {"0": "No “did” when “who” is the doer: Who invented…?", "2": "For the passive you need the participle and “by”: Who was the goal net invented by?"},
         "fr": "Tu veux connaître le nom de l'inventeur. Quelle question est correcte ?", "ofr": OFR,
         "whyFr": "Qui a inventé le filet de but ? — Quand « who » est le sujet, pas de « did » : Who invented… ?"},
        {"e": "🇫🇷", "q": "How do you say « Je suis né en France »?",
         "o": ["I was born in France.", "I am born in France.", "I have born in France."], "c": 0,
         "why": "“To be born” is a passive, and it's finished: I WAS born.",
         "no": {"1": "French trap (« je suis né »). It's in the past: I WAS born.", "2": "Not “have”: it's the passive with be → I was born."},
         "fr": "Comment dit-on « Je suis né en France » ?", "ofr": OFR,
         "whyFr": "Je suis né en France. — « To be born » est un passif, et c'est terminé : I WAS born."},
        {"e": "🟨", "q": "Which sentence about the first yellow and red cards is correct?",
         "o": ["The first cards were make of paper.", "The first cards were made of paper.", "The first cards were maked of paper."], "c": 1,
         "why": "make → made → MADE. After “were,” use the participle: were made.",
         "no": {"0": "“Make” is the base verb. After “were”: made.", "2": "“Make” is irregular: made, never “maked.”"},
         "fr": "Quelle phrase sur les premiers cartons jaunes et rouges est correcte ?", "ofr": OFR,
         "whyFr": "Les premiers cartons étaient en papier. — make → made → MADE. Après « were », on met le participe : were made."}
    ],
    "tutor": "Ask him to say the correct sentence out loud, then make a new one with the same rule (What is a goal net used for? My shirt is made of…). Question 2: don't confuse “is used to mark” (passive) with “I used to play” (Lesson 8). Question 7 is a true story: Ken Aston's wife made his first two cards out of paper."
})

# 8 ---------------------------------------------------------------- tot
slides.append({
    "type": "tot", "min": 4,
    "title": "⚖️ This or That? Invention Edition",
    "sub": "Pick one — and defend your choice!",
    "subFr": "Choisis — et défends ton choix !",
    "frame": "I think… is the better choice because…, although…",
    "frameFr": "Je pense que… est le meilleur choix parce que…, même si…",
    "items": [
        {"a": ["🥅", "Soccer with no goal nets", "Le foot sans filets de but"],
         "b": ["🟨", "Soccer with no yellow or red cards", "Le foot sans cartons jaunes ni rouges"]},
        {"a": ["📺", "Keep VAR, with long video replays", "Garder la VAR, avec de longs ralentis"],
         "b": ["🧑‍⚖️", "No VAR: the referee is always right", "Pas de VAR : l'arbitre a toujours raison"]},
        {"a": ["🤖", "A robot referee that never makes a mistake", "Un arbitre robot qui ne se trompe jamais"],
         "b": ["🙋", "A human referee who can be wrong", "Un arbitre humain qui peut se tromper"]},
        {"a": ["🏅", "Be the inventor of a brand-new sport", "Être l'inventeur d'un tout nouveau sport"],
         "b": ["🍕", "Be the inventor of a brand-new snack", "Être l'inventeur d'un tout nouveau snack"]},
        {"a": ["💰", "Sell your patent for a million dollars", "Vendre ton brevet pour un million de dollars"],
         "b": ["🛠️", "Keep your patent and build the device yourself", "Garder ton brevet et fabriquer l'appareil toi-même"]},
        {"a": ["👟", "Cleats that were designed to make you faster", "Des crampons conçus pour te rendre plus rapide"],
         "b": ["🧤", "Gloves that were designed to catch every ball", "Des gants conçus pour attraper tous les ballons"]}
    ],
    "tutor": "This is where Stage 1 pays off: every answer is an opinion + because, and he adds “although” for the weak point of his own choice. You take the other side every time. Push one passive per answer (…because fewer mistakes are made; …although the game is stopped)."
})

# 9 ---------------------------------------------------------------- tos
slides.append({
    "type": "tos", "min": 3,
    "title": "💡 True or Silly? Invention Facts",
    "sub": "Real fact — or totally silly?",
    "subFr": "Vrai fait — ou complètement faux ?",
    "items": [
        {"e": "🚦", "s": "Yellow and red cards were inspired by traffic lights.",
         "fr": "Les cartons jaunes et rouges ont été inspirés par les feux de signalisation.", "t": True,
         "why": "An English referee, Ken Aston, got the idea from the colors of a traffic light. The cards were first used at the 1970 World Cup.",
         "whyFr": "Un arbitre anglais, Ken Aston, a eu l'idée grâce aux couleurs d'un feu de signalisation. Les cartons ont été utilisés pour la première fois à la Coupe du monde 1970."},
        {"e": "🥅", "s": "Goal nets were used in the very first official soccer matches.",
         "fr": "Les filets de but étaient utilisés dès les tout premiers matchs de foot officiels.", "t": False,
         "why": "Goal nets were only invented in 1889, by John Brodie, an engineer from Liverpool. Before that, goals had no nets at all.",
         "whyFr": "Les filets de but n'ont été inventés qu'en 1889, par John Brodie, un ingénieur de Liverpool. Avant, les buts n'avaient pas de filets du tout."},
        {"e": "🧤", "s": "The penalty kick was invented by a goalkeeper.",
         "fr": "Le penalty a été inventé par un gardien de but.", "t": True,
         "why": "William McCrum, an Irish goalkeeper, had the idea in 1890. It was added to the rules in 1891.",
         "whyFr": "William McCrum, un gardien de but irlandais, a eu l'idée en 1890. Elle a été ajoutée aux règles en 1891."},
        {"e": "📺", "s": "Video assistant referees (VAR) were first used at a World Cup in 1998.",
         "fr": "L'assistance vidéo à l'arbitrage (VAR) a été utilisée pour la première fois en Coupe du monde en 1998.", "t": False,
         "why": "VAR was first used at a World Cup in 2018. The first penalty given after a video replay was for France!",
         "whyFr": "La VAR a été utilisée pour la première fois en Coupe du monde en 2018. Le premier penalty accordé après un ralenti vidéo a été pour la France !"},
        {"e": "🦵", "s": "The first shin guards were made from cricket pads.",
         "fr": "Les premiers protège-tibias ont été fabriqués à partir de jambières de cricket.", "t": True,
         "why": "In 1874, an English player, Sam Widdowson, cut down a pair of cricket pads and wore them over his socks. People laughed at first!",
         "whyFr": "En 1874, un joueur anglais, Sam Widdowson, a raccourci une paire de jambières de cricket et les a portées par-dessus ses chaussettes. Au début, on s'est moqué de lui !"},
        {"e": "⚫", "s": "The classic soccer ball is black and white because those were the cheapest colors.",
         "fr": "Le ballon de foot classique est noir et blanc parce que c'étaient les couleurs les moins chères.", "t": False,
         "why": "The 1970 World Cup ball, the Telstar, was designed in black and white so that it was easy to see on black-and-white TVs.",
         "whyFr": "Le ballon de la Coupe du monde 1970, le Telstar, a été conçu en noir et blanc pour être bien visible sur les télés en noir et blanc."},
        {"e": "📖", "s": "Braille, the reading system for blind people, was invented by a French teenager.",
         "fr": "Le braille, le système de lecture pour les personnes aveugles, a été inventé par un adolescent français.", "t": True,
         "why": "Louis Braille was born near Paris in 1809. He presented his system of raised dots in 1824, when he was 15.",
         "whyFr": "Louis Braille est né près de Paris en 1809. Il a présenté son système de points en relief en 1824, à 15 ans."},
        {"e": "🧱", "s": "The video game Tetris was created in Moscow in 1984.",
         "fr": "Le jeu vidéo Tetris a été créé à Moscou en 1984.", "t": True,
         "why": "It was designed by Alexey Pajitnov, who worked at a science academy in Moscow.",
         "whyFr": "Il a été conçu par Alexey Pajitnov, qui travaillait dans une académie des sciences à Moscou."}
    ],
    "done": "💡 Invention expert!",
    "doneFr": "💡 Expert en inventions !",
    "tutor": "After each card, he says the real fact as a passive (Goal nets were invented in 1889 by John Brodie). The VAR card: the first World Cup penalty given after a video review was France's, against Australia, in 2018. Follow-up: “Which of these inventions changed the game the most? Why?”"
})

# 10 ---------------------------------------------------------------- plan
slides.append({
    "type": "plan", "min": 4,
    "title": "🛠️ Pitch Your Invention",
    "sub": "Choose one for each part. Read your pitch — then present it in your OWN words!",
    "subFr": "Choisis une option par partie. Lis ta présentation — puis présente-la avec TES mots !",
    "parts": [
        {"icon": "💡", "label": "The name", "fr": "Le nom", "conn": "My invention is called", "connFr": "Mon invention s'appelle",
         "opts": [["⚽", "the Smart Ball.", "le Ballon intelligent."],
                  ["🤖", "the Robo-Ref.", "le Robo-Arbitre."],
                  ["👟", "the Never-Lost Cleats.", "les Crampons jamais perdus."],
                  ["⛑️", "the Homework Helmet.", "le Casque à devoirs."]]},
        {"icon": "🔧", "label": "What it's for", "fr": "À quoi elle sert", "conn": "It is used to", "connFr": "Elle sert à",
         "opts": [["🧑‍⚖️", "show the referee every mistake.", "montrer chaque erreur à l'arbitre."],
                  ["🔎", "find your things in three seconds.", "retrouver tes affaires en trois secondes."],
                  ["➗", "explain math while you play.", "expliquer les maths pendant que tu joues."],
                  ["🔢", "count every pass and every goal.", "compter chaque passe et chaque but."]]},
        {"icon": "🧵", "label": "The material", "fr": "La matière", "conn": "It is made of", "connFr": "Elle est faite de",
         "opts": [["♻️", "recycled plastic.", "plastique recyclé."],
                  ["🔩", "light metal and rubber.", "métal léger et de caoutchouc."],
                  ["📷", "leather and tiny cameras.", "cuir et de minuscules caméras."],
                  ["📱", "soft fabric with a small screen.", "tissu doux avec un petit écran."]]},
        {"icon": "🏆", "label": "Why it's great", "fr": "Pourquoi elle est géniale", "conn": "I think it will change the game because", "connFr": "Je pense qu'elle va tout changer parce que",
         "opts": [["✅", "fewer mistakes will be made.", "moins d'erreurs seront commises."],
                  ["🌍", "it can be used by everyone.", "elle peut être utilisée par tout le monde."],
                  ["🆕", "nothing like it was ever invented before.", "rien de tel n'a jamais été inventé."],
                  ["🧒", "kids will be helped every day.", "les enfants seront aidés tous les jours."]]}
    ],
    "tutor": "A four-sentence pitch: is called · is used to · is made of · I think… because… (the Stage 1 target). The funny mixes are part of the game (a Homework Helmet that counts every goal). He retells it in his own words, changes two parts, and adds one weak point with “although.” Ask: “What is it used for?” and “What is it made of?” so he hears the question form."
})

# 11 ---------------------------------------------------------------- ttl
slides.append({
    "type": "ttl", "min": 4,
    "title": "😎 Two Truths and a Lie",
    "sub": "Practice round first — find Zoe's lie! Use what you learned today.",
    "subFr": "D'abord un entraînement — trouve le mensonge de Zoe ! Utilise ce que tu as appris aujourd'hui.",
    "example": {
        "who": "Zoe, 12, from Denver",
        "lines": ["My phone was made in China, and it is used mostly for music.",
                  "My soccer cleats were given to me by my aunt.",
                  "Goal nets were invented in 1989, so my grandpa played without them."],
        "lie": 2,
        "why": "Goal nets were invented in 1889, not 1989 — a hundred years earlier. Her grandpa's goals had nets!",
        "linesFr": ["Mon téléphone a été fabriqué en Chine, et il sert surtout à écouter de la musique.",
                    "Mes crampons de foot m'ont été offerts par ma tante.",
                    "Les filets de but ont été inventés en 1989, donc mon grand-père jouait sans filets."],
        "whyFr": "Les filets de but ont été inventés en 1889, pas en 1989 — cent ans plus tôt. Les buts de son grand-père avaient des filets !"},
    "turn": "Your turn! Tell Jonathan 3 sentences about things you own or use (2 true, 1 lie). Use the passive: “… was made in… / … is used to… / … was given to me by…”",
    "turnFr": "À toi ! Dis à Jonathan 3 phrases sur des objets que tu possèdes ou que tu utilises (2 vraies, 1 fausse). Utilise le passif : « … was made in… / … is used to… / … was given to me by… »",
    "tutor": "Then he tells you his 3 sentences. Ask follow-up questions in the passive (Where was it made? Who was it given to you by?), guess, then tap the right button. Swap: give him 3 passive sentences about your own things."
})

# 12 ---------------------------------------------------------------- talk
slides.append({
    "type": "talk", "min": 3,
    "title": "🎤 Big Talk Challenge",
    "sub": "Talk for one minute: “The best invention in soccer — or in the world.” Line 5 is your stretch sentence. Can you check all six?",
    "subFr": "Parle une minute : « La meilleure invention du foot — ou du monde ». La ligne 5 est ta phrase défi. Peux-tu tout cocher ?",
    "items": [
        ["Say when it was invented, or who it was invented by.", "Dis quand elle a été inventée, ou par qui."],
        ["Say what it is used for: “It is used to…”", "Dis à quoi elle sert : « It is used to… »"],
        ["Say what it is made of, or where it is made.", "Dis en quoi elle est faite, ou où elle est fabriquée."],
        ["Give your opinion with a reason: “I think… because…”", "Donne ton avis avec une raison : « I think… because… »"],
        ["⭐ Stretch sentence: one long sentence with “because” AND “although.”", "⭐ Phrase défi : une longue phrase avec « because » ET « although »."],
        ["Ask Jonathan a passive question: “What is … used for?”", "Pose une question au passif à Jonathan : « What is … used for? »"]
    ],
    "tutor": "Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “I think VAR is a great invention because big mistakes are corrected, although the game is stopped too often.” This is the last lesson of Stage 1, so expect the opinion + reason without help; the “although” half is the stretch. Let him speak without interruption; note 2–3 mistakes (watch for “has been invented in 1889” and “is used for mark”) to fix at the end."
})

# 13 ---------------------------------------------------------------- victory
slides.append({
    "type": "victory", "min": 1,
    "title": "🏆 Top Inventor, Hugo!",
    "sub": "You can explain an invention AND defend your opinion — that's a big step!",
    "subFr": "Tu sais expliquer une invention ET défendre ton avis — c'est un grand pas !",
    "tiers": TIERS,
    "msg": "See you next week! Next time: The Greatest Match Ever — you're the commentator!",
    "msgFr": "À la semaine prochaine ! La prochaine fois : le plus grand match de tous les temps — c'est toi le commentateur !",
    "tutor": "End of Stage 1 (opinions with reasons): tell him what he can do now that he couldn't in Lesson 18. Next lesson opens Stage 2 (narrate and imagine): past simple and past continuous, commentary style, with an invented match."
})

L = {"brand": "Hugo • Lesson 21", "student": "Hugo Carreau", "lesson": "Lesson 21 — Inventions That Changed the Game", "slides": slides}

if __name__ == '__main__':
    write_lesson(L, 'Hugo_Lesson21_InventionsThatChangedTheGame.html')
