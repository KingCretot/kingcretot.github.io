# Hugo, Lesson 24 — The Detective Case (Fri Apr 9, 2027)
# Grammar: must / might / could / can't be (deductions), with alibis told in the past. Stage 2.
# ONE invented case with exactly one solution:
#   The Lightning Cup disappears from the clubhouse of the Bluebell Badgers (invented club) on Saturday
#   between 3:00 and 4:00. Locked door, windows closed from the inside, nothing broken -> the thief has a key.
#   Four key holders: Coach Dalton, Mr. Finch, Nina, Gus.
#   Coach Dalton: coaching the younger team at Field 2, twenty parents watching, 3:00-4:00 -> can't be him.
#   Only four keys exist, no copies, none lent; the thief acted alone.
#   Nina: playing a match 40 miles away all afternoon (referee's report)     -> can't be her.
#   Mr. Finch: the thief ran up the stairs; he has had a broken leg 2 weeks  -> can't be him.
#   Gus: says he was selling hot dogs at Field 2; the twenty parents say nobody was selling anything
#        -> his story can't be true; mustard on the shelf (lab) -> it must be Gus.
# Recycles Lesson 22 (past narration: alibis) and Lesson 23 (if... will / would) in the warm-up.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append(slide(
    "intro",
    title="🕵️ The Detective Case 🏆",
    sub="The Lightning Cup is missing! Four suspects, one thief — and only logic can prove who did it.",
    subFr="La Lightning Cup a disparu ! Quatre suspects, un seul voleur — et seule la logique peut prouver qui a fait le coup.",
    emojis="🕵️🏆🔑🎥🌭",
    goal="I can solve a case out loud: say what must be true, what might be true, and what can't be true — and prove it with because and so.",
    goalFr="Je peux résoudre une enquête à voix haute : dire ce qui est forcément vrai (must), ce qui est peut-être vrai (might) et ce qui est impossible (can't) — et le prouver avec because et so.",
    how=[STAR,
         ["🔎 Clue → might → can't → must", "Indice → might → can't → must"],
         ["😎 Give Jonathan a false alibi", "Donne un faux alibi à Jonathan"]],
    tutor="Lesson 24, Stage 2 (narrate and imagine). Stage 2 sentence target: three or more linked sentences; today they are three linked deductions. Stretch sentence (slide 12, line 5): THREE deductions with their reasons in one sentence. Grammar: Lesson 7 taught must / might / can't be. New today: “could be,” “must be lying” (must be + -ing), the question “Who could it be?”, and alibis told in the past (was …ing, from Lesson 22) as the reason. Trap: the opposite of “must be” is “can't be,” never “mustn't be.” THE CASE (invented; one solution). The Lightning Cup disappeared from the clubhouse of the Bluebell Badgers on Saturday between 3:00 and 4:00. The door was locked, the windows were closed from the inside and nothing was broken, so the thief must have a key. Only four keys exist, no copies, none lent; the thief acted alone. The four owners: Coach Dalton, Mr. Finch (groundskeeper), Nina (captain) and Gus (snack bar cook). It can't be Coach Dalton (coaching the younger team at Field 2 in front of twenty parents from 3:00 to 4:00), it can't be Nina (playing a match 40 miles away), it can't be Mr. Finch (the thief ran up the stairs; he has a broken leg). Gus's story can't be true (nobody was selling hot dogs at Field 2), and the yellow spot on the shelf is mustard. So it must be Gus. His motive is left open on purpose: Hugo guesses it with “might.”"
))

# 2 ---------------------------------------------------------------- chat (recycles Lessons 22 and 23)
slides.append(slide(
    "chat",
    title="💬 Warm-Up Chat",
    sub=CHAT_SUB, subFr=CHAT_SUBFR,
    items=[
        C("Hi Hugo! Where were you last night at 7:00, and what were you doing? Give me your alibi in three sentences!",
          "Salut Hugo ! Où étais-tu hier soir à 19 h, et que faisais-tu ? Donne-moi ton alibi en trois phrases !",
          ["At 7:00, I was …ing. Then I… After that,…", "À 19 h, j'étais en train de… Ensuite, j'ai… Après ça,…"],
          ["I was at… with… We were …ing when…", "J'étais à… avec… On était en train de… quand…"]),
        C("If your phone disappears at school tomorrow, what will you do first?",
          "Si ton téléphone disparaît au collège demain, que feras-tu en premier ?",
          ["If my phone disappears, I'll… And if I don't find it, I'll…", "Si mon téléphone disparaît, je… Et si je ne le retrouve pas, je…"],
          ["First, I'll look… If it isn't there, I'll…", "D'abord, je chercherai… S'il n'y est pas, je…"]),
        C("If you found a wallet full of money on the street, what would you do?",
          "Si tu trouvais un portefeuille plein d'argent dans la rue, que ferais-tu ?",
          ["If I found a wallet, I would… because…", "Si je trouvais un portefeuille, je… parce que…"],
          ["I wouldn't… If there were a name inside, I would…", "Je ne… pas. S'il y avait un nom dedans, je…"]),
        C("Would you be a better detective or a better thief? Why?",
          "Ferais-tu un meilleur détective ou un meilleur voleur ? Pourquoi ?",
          ["I think I would be a better… because I'm good at…", "Je pense que je ferais un meilleur… parce que je suis doué pour…"],
          ["I couldn't be a… because I always…", "Je ne pourrais pas être… parce que je… toujours…"])
    ],
    tutor="Recycling. Question 1 brings back Lesson 22: his alibi is a story in the past (was …ing for the background, past simple for the actions), three linked sentences. Questions 2 and 3 bring back Lesson 23: a real “if” (will) and an imaginary one (would), each with a second link. Question 4 opens today's lesson. After each answer, point to “Ask me back!”"
))

# 3 ---------------------------------------------------------------- vocab (the case file)
slides.append(slide(
    "vocab",
    title="🗂️ The Case File",
    sub="Tap to flip. Every card is a piece of the case. Read it like a detective and remember the facts!",
    subFr="Touche pour retourner. Chaque carte est un élément de l'enquête. Lis-la comme un détective et retiens les faits !",
    items=[
        V("🗂️", "case", "Detective Hugo, here is your new case: the Lightning Cup is gone.", "une affaire, une enquête"),
        V("❓", "missing", "At 3:00, the cup was in its glass case. At 4:00, it was missing.", "disparu, manquant"),
        V("🏆", "steal (stole, stolen)", "Somebody stole the cup from the Bluebell Badgers' clubhouse on Saturday.", "voler (quelque chose)"),
        V("🏃", "thief", "The thief ran up the stairs at 3:35.", "un voleur"),
        V("🔒", "lock", "The door was locked, and the lock wasn't broken.", "une serrure ; fermer à clé"),
        V("🎥", "security camera", "The security camera shows someone on the stairs, but the picture is very dark.", "une caméra de surveillance"),
        V("🔎", "investigate", "Let's investigate: only four keys exist, there are no copies, and each key stayed with its owner all day.", "enquêter"),
        V("😇", "innocent", "Coach Dalton, Mr. Finch, Nina, and Gus all say they are innocent.", "innocent"),
        V("⚖️", "guilty", "One of the four must be guilty.", "coupable"),
        V("🤥", "liar", "If one alibi is false, that person is a liar.", "un menteur"),
        V("🗣️", "confess", "The thief won't confess unless we show real proof.", "avouer"),
        V("✋", "red-handed", "Nobody caught the thief red-handed, so we need logic.", "la main dans le sac")
    ],
    tutor="This slide gives him the facts of the case: after the twelve cards, he sums it up without looking (What is missing? When? Who has a key?). The four key holders: Coach Dalton (the coach), Mr. Finch (the groundskeeper), Nina (the team captain), Gus (the snack bar cook). Word notes: you steal a thing but rob a place; one thief, two thieves; “guilty” (GIL-tee); “catch someone red-handed” = at the very moment. “Unless” comes back from Lesson 23. Everything in this case is invented."
))

# 4 ---------------------------------------------------------------- wheel
slides.append(slide(
    "wheel",
    title="🎡 Spin the Deduction Wheel!",
    sub="Spin, then make at least THREE deductions: one “might” or “could,” one “can't,” and your final “must.”",
    subFr="Fais tourner, puis fais au moins TROIS déductions : une avec « might » ou « could », une avec « can't », et ton « must » final.",
    hub="🕵️",
    items=[
        W("🎒", "Your backpack feels much heavier than usual this morning. What might be inside? What can't it be?",
          "It might be… or it could be… It can't be… because…",
          "Ton sac à dos te paraît beaucoup plus lourd que d'habitude ce matin. Qu'est-ce qu'il pourrait y avoir dedans ? Qu'est-ce que ça ne peut pas être ?"),
        W("😂", "The whole class starts laughing when you walk in. What might be the reason?",
          "There might be… or they could be… It can't be… because…",
          "Toute la classe se met à rire quand tu entres. Quelle pourrait être la raison ?"),
        W("🏫", "It's midnight, and all the lights are on at your school. Who could be inside?",
          "It could be… or it might be… It can't be… because…",
          "Il est minuit, et toutes les lumières de ton collège sont allumées. Qui pourrait être à l'intérieur ?"),
        W("⚽", "Imagine it: a team's best player isn't on the field today. What might be the reason?",
          "He might be… or he could be… He can't be… because…",
          "Imagine : le meilleur joueur d'une équipe n'est pas sur le terrain aujourd'hui. Quelle pourrait être la raison ?"),
        W("📦", "There's a big package at your door with no name on it. What could be in it? Make three guesses.",
          "It could be… It might be… It can't be… because it's too…",
          "Il y a un gros colis devant ta porte, sans nom dessus. Qu'est-ce qu'il pourrait y avoir dedans ? Fais trois hypothèses."),
        W("🕶️", "A classmate is wearing sunglasses in class, in the middle of winter. Why? Give me your deductions.",
          "He might… or he could… He can't be… So he must…",
          "Un camarade porte des lunettes de soleil en classe, en plein hiver. Pourquoi ? Donne-moi tes déductions."),
        W("💻", "One day, Jonathan's camera is off at the start of the lesson. What might be happening?",
          "The camera might be… or Jonathan could be… It can't be… because…",
          "Un jour, la caméra de Jonathan est éteinte au début de la leçon. Qu'est-ce qui pourrait se passer ?"),
        W("🕳️", "One morning, the soccer field is covered with small holes. Which animal might be guilty?",
          "It might be… or it could be… It can't be… because… So it must be…",
          "Un matin, le terrain de foot est couvert de petits trous. Quel animal pourrait être coupable ?"),
        W("📺", "The TV remote is missing again. Where could it be? Where can't it be?",
          "It could be… or it might be… It can't be… because…",
          "La télécommande a encore disparu. Où pourrait-elle être ? Où ne peut-elle pas être ?"),
        W("🌙", "You hear a strange noise above your room at night. What could it be? What must it be?",
          "It could be… It can't be… because… So it must be…",
          "Tu entends un bruit bizarre au-dessus de ta chambre, la nuit. Qu'est-ce que ça pourrait être ? Qu'est-ce que ça doit être, logiquement ?"),
        W("👔", "Your teacher is absent, and a stranger in a suit is sitting at her desk. Who might he be? Who can't he be?",
          "He might be… or he could be… He can't be… because…",
          "Ta prof est absente, et un inconnu en costume est assis à son bureau. Qui pourrait-il être ? Qui ne peut-il pas être ?"),
        W("🚌", "The bus arrives 30 minutes late, and it's completely empty. What might be the explanation?",
          "There might be… or the driver could… It can't be… because…",
          "Le bus arrive avec 30 minutes de retard, et il est complètement vide. Quelle pourrait être l'explication ?")
    ],
    tutor="Three linked deductions, counted on your fingers: a possibility (might / could), something impossible (can't + because), and a conclusion (so it must…). After every answer, ask “How do you know?” If he says “mustn't be” for something impossible, stop him: mustn't = not allowed; impossible = can't be. These are invented situations: any logical answer is right."
))

# 5 ---------------------------------------------------------------- sort
slides.append(slide(
    "sort",
    title="🧠 Must, Might, or Can't?",
    sub="The clues are in! Read each one: how strong is the proof? Then say the full sentence.",
    subFr="Les indices sont arrivés ! Lis chacun d'eux : la preuve est-elle solide ? Puis dis la phrase complète.",
    how="Ask yourself: Does the clue PROVE it's true? → MUST · Is it only possible? → MIGHT / COULD · Does the clue PROVE it's impossible? → CAN'T",
    howFr="Demande-toi : l'indice PROUVE que c'est vrai ? → MUST · C'est seulement possible ? → MIGHT / COULD · L'indice PROUVE que c'est impossible ? → CAN'T",
    buckets=[
        {"name": "💯 MUST", "rule": "The clue proves it: I'm sure it's true.", "fr": "L'indice le prouve : je suis sûr que c'est vrai.", "ex": "The cup must be somewhere.", "c": "#0F8B8D"},
        {"name": "🤷 MIGHT / COULD", "rule": "It's possible, but there's no proof yet.", "fr": "C'est possible, mais il n'y a pas encore de preuve.", "ex": "It could be anyone.", "c": "#7c3aed"},
        {"name": "🚫 CAN'T", "rule": "The clue proves it's impossible.", "fr": "L'indice prouve que c'est impossible.", "ex": "It can't be a ghost.", "c": "#E8573C"}
    ],
    items=[
        S("The door was locked, the windows were closed from the inside, and nothing is broken. The thief ___ have a key.", 0,
          "There is no other way in → the thief MUST have a key.",
          "La porte était fermée à clé, les fenêtres étaient fermées de l'intérieur, et rien n'est cassé. Le voleur ___ avoir une clé.",
          "Il n'y a aucun autre moyen d'entrer → the thief MUST have a key."),
        S("The cup was in its glass case at 3:00, and it was missing at 4:00. So the time of the crime ___ be between 3:00 and 4:00.", 0,
          "It was there at 3:00 and gone at 4:00 → it MUST be between 3:00 and 4:00.",
          "La coupe était dans sa vitrine à 15 h, et elle avait disparu à 16 h. Donc l'heure du vol ___ être entre 15 h et 16 h.",
          "Elle était là à 15 h et plus là à 16 h → it MUST be between 3:00 and 4:00."),
        S("Only four keys exist, with no copies, and nobody lent a key. All four owners say they are innocent. One of them ___ be lying.", 0,
          "The thief has a key, so one of the four is the thief → one of them MUST be lying.",
          "Il n'existe que quatre clés, sans aucun double, et personne n'a prêté la sienne. Les quatre propriétaires se disent innocents. L'un d'eux ___ mentir.",
          "Le voleur a une clé, donc c'est l'un des quatre → one of them MUST be lying."),
        S("Nina's name is in the referee's report: she scored at 3:30, 40 miles away. Her alibi ___ be true.", 0,
          "A referee's report is solid proof → her alibi MUST be true.",
          "Le nom de Nina est dans le rapport de l'arbitre : elle a marqué à 15 h 30, à 65 kilomètres d'ici. Son alibi ___ être vrai.",
          "Un rapport d'arbitre, c'est une preuve solide → her alibi MUST be true."),
        S("We haven't checked any alibis yet. For now, the thief ___ be any of the four.", 1,
          "No proof yet, so all four are possible → the thief MIGHT (or COULD) be any of them.",
          "Nous n'avons encore vérifié aucun alibi. Pour l'instant, le voleur ___ être n'importe lequel des quatre.",
          "Pas encore de preuve, donc les quatre sont possibles → the thief MIGHT (ou COULD) be any of them."),
        S("There is a yellow spot on the empty shelf. It ___ be mustard, but we need to test it.", 1,
          "We haven't tested it yet → it MIGHT (or COULD) be mustard.",
          "Il y a une tache jaune sur l'étagère vide. Ça ___ être de la moutarde, mais il faut l'analyser.",
          "On ne l'a pas encore analysée → it MIGHT (ou COULD) be mustard."),
        S("The security camera picture is very dark. The person on the stairs ___ be a man: the picture doesn't show enough.", 1,
          "The picture proves nothing → it MIGHT (or COULD) be a man.",
          "L'image de la caméra de surveillance est très sombre. La personne dans l'escalier ___ être un homme : l'image ne montre pas assez de détails.",
          "L'image ne prouve rien → it MIGHT (ou COULD) be a man."),
        S("The cup isn't in the clubhouse anymore. It ___ be in somebody's car: let's look.", 1,
          "It's one possible place, nothing more → it MIGHT (or COULD) be in a car.",
          "La coupe n'est plus dans le club-house. Elle ___ être dans la voiture de quelqu'un : allons voir.",
          "C'est un endroit possible, rien de plus → it MIGHT (ou COULD) be in a car."),
        S("Coach Dalton was coaching the younger team at Field 2, in front of twenty parents, from 3:00 to 4:00. The thief ___ be the coach.", 2,
          "Twenty witnesses saw him for the whole hour → it CAN'T be the coach.",
          "Coach Dalton entraînait les plus jeunes sur le terrain 2, devant vingt parents, de 15 h à 16 h. Le voleur ___ être l'entraîneur.",
          "Vingt témoins l'ont vu pendant toute l'heure → it CAN'T be the coach."),
        S("Nina was playing a match 40 miles away all afternoon. It ___ be Nina.", 2,
          "Nobody can be in two places at the same time → it CAN'T be Nina.",
          "Nina jouait un match à 65 kilomètres d'ici tout l'après-midi. Ça ___ être Nina.",
          "Personne ne peut être à deux endroits en même temps → it CAN'T be Nina."),
        S("The thief ran up the stairs, and Mr. Finch has had a broken leg for two weeks. It ___ be Mr. Finch.", 2,
          "You can't run up the stairs with a broken leg → it CAN'T be Mr. Finch.",
          "Le voleur a monté l'escalier en courant, et M. Finch a la jambe cassée depuis deux semaines. Ça ___ être M. Finch.",
          "On ne monte pas un escalier en courant avec une jambe cassée → it CAN'T be Mr. Finch."),
        S("Gus says he was selling hot dogs next to Field 2 from 3:00 to 4:00, but the twenty parents there say nobody was selling anything. His story ___ be true.", 2,
          "Twenty people say the opposite → his story CAN'T be true.",
          "Gus dit qu'il vendait des hot-dogs à côté du terrain 2 de 15 h à 16 h, mais les vingt parents présents disent que personne ne vendait rien. Son histoire ___ être vraie.",
          "Vingt personnes disent le contraire → his story CAN'T be true.")
    ],
    hint="How strong is the clue? Solid proof that it's true → must. Solid proof that it's impossible → can't. Not enough proof yet → might or could.",
    hintFr="L'indice est-il solide ? Une preuve que c'est vrai → must. Une preuve que c'est impossible → can't. Pas encore assez de preuves → might ou could.",
    doneMsg="🕵️ All the clues are sorted! News from the lab: the yellow spot IS mustard. So who can't it be, and who must it be? Say it, then prove it in your report.",
    doneMsgFr="🕵️ Tous les indices sont classés ! Nouvelle du laboratoire : la tache jaune, c'est bien de la moutarde. Alors, qui ne peut pas être le voleur, et qui est-ce forcément ? Dis-le, puis prouve-le dans ton rapport.",
    tutor="He names the bucket, you tap it, then he says the whole sentence with the modal. For the middle bucket, “might” and “could” are both right: have him use each at least once. The cards come in random order; when the board is done, he lines the clues up out loud. Solution for you: it can't be Coach Dalton, Nina or Mr. Finch, Gus's story can't be true, and the spot is mustard, so the thief must be Gus. Let him name the thief himself here, before the builder. If he says “mustn't be,” correct it: impossible = can't be."
))

# 6 ---------------------------------------------------------------- builder
slides.append(slide(
    "builder",
    title="🧩 Sentence Builder: Detective Notes",
    sub="Tap the words in the right order. Then say it like a detective — and add “because” or “so”!",
    subFr="Touche les mots dans le bon ordre. Puis dis la phrase comme un détective — et ajoute « because » ou « so » !",
    rounds=[
        R("🔑", "thief — must — have — one of the four keys", "voleur — devoir — avoir — une des quatre clés",
          "The thief must have one of the four keys.", "Le voleur doit avoir une des quatre clés."),
        R("🧑‍🏫", "can't — the coach — because — he — coach", "ne pas pouvoir — l'entraîneur — parce que — il — entraîner",
          "It can't be the coach because he was coaching.", "Ça ne peut pas être l'entraîneur parce qu'il entraînait."),
        R("⚽", "Nina — could — innocent — so — check her alibi", "Nina — pouvoir — innocente — alors — vérifier son alibi",
          "Nina could be innocent, so let's check her alibi.", "Nina pourrait être innocente, alors vérifions son alibi."),
        R("🌭", "Gus — must — lie — because — nobody — see him there", "Gus — devoir — mentir — parce que — personne — le voir là-bas",
          "Gus must be lying because nobody saw him there.", "Gus doit mentir parce que personne ne l'a vu là-bas."),
        R("🏆", "Where — could — the missing cup — be?", "Où — pouvoir — la coupe disparue — être ?",
          "Where could the missing cup be?", "Où la coupe disparue pourrait-elle être ?"),
        R("🦵", "can't — Mr. Finch — because — have — a broken leg", "ne pas pouvoir — M. Finch — parce que — avoir — une jambe cassée",
          "It can't be Mr. Finch because he has a broken leg.", "Ça ne peut pas être M. Finch parce qu'il a la jambe cassée.")
    ],
    tutor="First try = 2 ⭐. Rounds 2 and 6: can't be + because + the alibi or the fact. Round 3: could be (possible), then “so let's…”. Round 4 is new: must be + -ing for a deduction about what someone is doing (“He must lie” would mean he is obliged to lie). Round 5: the question form, modal before the subject. After each one, he adds one more deduction about the case."
))

# 7 ---------------------------------------------------------------- mcq
slides.append(slide(
    "mcq",
    title="🛠️ Fix the Mistake!",
    sub=MCQ_SUB, subFr=MCQ_SUBFR,
    items=[
        Q("🤥", "You're sure Gus isn't telling the truth. How do you say « Il doit mentir »?",
          ["He must lie.", "He must be lying.", "He must to lie."], 1,
          "For a deduction about right now, use must be + -ing. “He must lie” would mean that lying is his duty!",
          {0: "That means he is obliged to lie. For a deduction: he must be lying.", 2: "Never “to” after must."},
          "Tu es sûr que Gus ne dit pas la vérité. Comment dit-on « Il doit mentir » ?",
          "Pour une déduction sur ce qui se passe maintenant : must be + -ing. « He must lie » voudrait dire qu'il est obligé de mentir !"),
        Q("🤷", "How do you say « C'est peut-être Nina »?",
          ["It can be Nina.", "It maybe Nina.", "It might be Nina."], 2,
          "For a guess, English uses might be or could be. “Can be” is for things that are possible in general.",
          {0: "French trap (« ça peut être »): for a guess, say might be or could be.", 1: "“Maybe” needs a full sentence after it: Maybe it's Nina. Here you need a verb: might be."},
          "Comment dit-on « C'est peut-être Nina » ?",
          "Pour une hypothèse, l'anglais utilise might be ou could be. « Can be » sert pour ce qui est possible en général."),
        Q("👤", "How do you say « Ça pourrait être n'importe qui »?",
          ["It could be anyone.", "It could to be anyone.", "It would can be anyone."], 0,
          "could + base verb, with no “to”: It could be anyone.",
          {1: "Never “to” after could.", 2: "“Would can” doesn't exist: « pourrait » is simply could."},
          "Comment dit-on « Ça pourrait être n'importe qui » ?",
          "could + verbe de base, sans « to » : It could be anyone."),
        Q("❓", "You have no idea who the thief is. Which question is correct?",
          ["Who it could be?", "Who could it be?", "Who could be it?"], 1,
          "In a question, the modal comes before the subject: Who could it be?",
          {0: "Question order: could comes before “it.”", 2: "The subject “it” goes right after could: Who could it be?"},
          "Tu n'as aucune idée de l'identité du voleur. Quelle question est correcte ?",
          "Qui cela pourrait-il être ? — Dans une question, le modal passe avant le sujet : Who could it be?"),
        Q("🏆", "How do you say « Quelqu'un a volé la coupe »?",
          ["Someone flew the cup.", "Someone robbed the cup.", "Someone stole the cup."], 2,
          "You steal a thing (steal, stole, stolen). You rob a place or a person: They robbed the bank.",
          {0: "« Voler » has two meanings! Fly is for birds and planes. Here: stole.", 1: "You rob a place or a person, but you steal an object."},
          "Comment dit-on « Quelqu'un a volé la coupe » ?",
          "On « steal » un objet (steal, stole, stolen). On « rob » un lieu ou une personne : They robbed the bank."),
        Q("🗣️", "How do you say « Il dit la vérité »?",
          ["He is telling the truth.", "He is saying the truth.", "He is telling true."], 0,
          "English says tell the truth and tell a lie, never “say the truth.”",
          {1: "French trap (« dire »): with truth and lie, the verb is tell.", 2: "You need the noun: the truth."},
          "Comment dit-on « Il dit la vérité » ?",
          "L'anglais dit « tell the truth » et « tell a lie », jamais « say the truth »."),
        Q("😇", "The proof is solid: it's impossible. How do you say « Elle ne peut pas être coupable »?",
          ["She can't be guilty.", "She mustn't be guilty.", "She doesn't can be guilty."], 0,
          "Impossible = can't be. “Mustn't” means “not allowed.”",
          {1: "Mustn't = not allowed. For something impossible: can't be.", 2: "No “doesn't” with can: She can't."},
          "La preuve est solide : c'est impossible. Comment dit-on « Elle ne peut pas être coupable » ?",
          "Impossible = can't be. « Mustn't » veut dire « ne pas avoir le droit ».")
    ],
    tutor="Ask him to say the correct sentence out loud, then make a new one with the same rule about the case (He must be hiding something. It might be Gus. Who could it be? Somebody stole the cup. Nina is telling the truth.). The last question is the old trap from Lesson 7: check that it has stuck."
))

# 8 ---------------------------------------------------------------- tot
slides.append(slide(
    "tot",
    title="⚖️ Would You Rather? Detective Edition",
    sub="Pick one — and defend your choice with a deduction!",
    subFr="Choisis — et défends ton choix avec une déduction !",
    frame="I'd rather… because it must be…, and it can't be as… as… It might even be…",
    frameFr="Je préférerais… parce que ça doit être…, et ça ne peut pas être aussi… que… C'est peut-être même…",
    items=[
        T(["🗣️", "Be the detective who questions the suspects", "Être le détective qui interroge les suspects"],
          ["🔬", "Be the lab expert who studies the clues", "Être l'expert du laboratoire qui analyse les indices"]),
        T(["🏟️", "Investigate a case in a soccer stadium", "Enquêter sur une affaire dans un stade de foot"],
          ["🚂", "Investigate a case on a night train", "Enquêter sur une affaire dans un train de nuit"]),
        T(["🐕", "Work with a dog that has a perfect nose", "Travailler avec un chien au flair parfait"],
          ["📷", "Work with a camera that sees in the dark", "Travailler avec une caméra qui voit dans le noir"]),
        T(["🤐", "Question a suspect who never talks", "Interroger un suspect qui ne parle jamais"],
          ["🗯️", "Question a suspect who never stops talking", "Interroger un suspect qui n'arrête jamais de parler"]),
        T(["🏃", "Catch a thief red-handed after a long chase", "Prendre un voleur la main dans le sac après une longue poursuite"],
          ["🧠", "Find the thief with pure logic, without leaving your desk", "Trouver le voleur par la seule logique, sans quitter ton bureau"]),
        T(["🌟", "Solve one huge case and become famous", "Résoudre une seule énorme affaire et devenir célèbre"],
          ["🗂️", "Solve ten small cases that nobody hears about", "Résoudre dix petites affaires dont personne n'entend parler"])
    ],
    tutor="Three linked sentences again: must be (I'm sure), can't be (comparison), might even be (a bonus). You take the other side and model it: “I'd rather work with the dog because it must be fun, and a camera can't be as friendly as a dog. It might even be faster!”"
))

# 9 ---------------------------------------------------------------- tos
slides.append(slide(
    "tos",
    title="🔎 True or Silly? Detective Facts",
    sub="Before you answer, guess out loud: “It might be true…” or “It can't be true because…”",
    subFr="Avant de répondre, fais une hypothèse à voix haute : « It might be true… » ou « It can't be true because… »",
    items=[
        F("🐨", "Koalas have fingerprints that look almost exactly like human fingerprints.",
          "Les koalas ont des empreintes digitales presque identiques à celles des humains.", True,
          "It's true! Even under a microscope, they are very hard to tell apart.",
          "C'est vrai ! Même au microscope, elles sont très difficiles à distinguer."),
        F("📖", "One of the very first detective stories was written by an American — and its detective was French.",
          "L'une des toutes premières histoires de détective a été écrite par un Américain — et son détective était français.", True,
          "Edgar Allan Poe wrote “The Murders in the Rue Morgue” in 1841. His detective, Dupin, lives in Paris.",
          "Edgar Allan Poe a écrit « Double assassinat dans la rue Morgue » en 1841. Son détective, Dupin, vit à Paris."),
        F("🎩", "In the original books, Sherlock Holmes often says, “Elementary, my dear Watson.”",
          "Dans les livres d'origine, Sherlock Holmes dit souvent : « Élémentaire, mon cher Watson. »", False,
          "Surprise: that exact sentence is not in any of Arthur Conan Doyle's stories. It became famous later, thanks to movies.",
          "Surprise : cette phrase exacte ne figure dans aucune des histoires d'Arthur Conan Doyle. Elle est devenue célèbre plus tard, grâce au cinéma."),
        F("📈", "A lie detector machine can always tell when a person is lying.",
          "Un détecteur de mensonges sait toujours quand une personne ment.", False,
          "It only measures things like your heartbeat and your breathing. A nervous person who is telling the truth might fail, so it can't be real proof.",
          "Il mesure seulement des choses comme les battements du cœur et la respiration. Une personne nerveuse qui dit la vérité peut échouer au test, donc ce n'est pas une vraie preuve."),
        F("🧶", "The word “clue” used to mean a ball of thread.",
          "Le mot « clue » (indice) voulait dire autrefois « pelote de fil ».", True,
          "In old English, a “clew” was a ball of thread. In a Greek myth, a hero uses one to find his way out of a maze — and the word became “clue.”",
          "En vieil anglais, un « clew » était une pelote de fil. Dans un mythe grec, un héros en utilise une pour sortir d'un labyrinthe — et le mot est devenu « clue »."),
        F("🏴", "Scotland Yard, the famous police headquarters, is in Scotland.",
          "Scotland Yard, le célèbre quartier général de la police, se trouve en Écosse.", False,
          "It's in London! The first police office had an entrance on a street called Great Scotland Yard.",
          "Il est à Londres ! Le premier bureau de la police avait une entrée dans une rue appelée Great Scotland Yard."),
        F("🐕", "Some dogs can follow a person's smell many hours after that person walked by.",
          "Certains chiens peuvent suivre l'odeur d'une personne plusieurs heures après son passage.", True,
          "Bloodhounds are famous for it. Scientists estimate that a bloodhound's nose has hundreds of millions of smell sensors; a human nose has only a few million.",
          "Les chiens de Saint-Hubert (bloodhounds) sont célèbres pour ça. Les scientifiques estiment que leur nez a des centaines de millions de capteurs d'odeurs ; un nez humain n'en a que quelques millions.")
    ],
    done="🔎 Sharp eyes, detective!",
    doneFr="🔎 Tu as l'œil, détective !",
    tutor="Before each tap, he guesses with a modal (It might be true… / It can't be true because… / It must be true because…), then you reveal. The Greek hero is Theseus, with Ariadne's thread, if he asks. The numbers for the dog's nose are scientists' estimates. Sherlock Holmes himself was already in Lesson 7 (a fictional character): this is a different fact."
))

# 10 ---------------------------------------------------------------- plan
slides.append(slide(
    "plan",
    title="🗂️ File Your Case Report",
    sub="Choose one for each part. Read your report — then explain the whole case in your OWN words!",
    subFr="Choisis une option par partie. Lis ton rapport — puis explique toute l'enquête avec TES mots !",
    parts=[
        P("🚫", "Not guilty", "Innocent", "The thief can't be", "Le voleur ne peut pas être",
          [["🧑‍🏫", "Coach Dalton, because he was coaching at Field 2 in front of twenty parents.", "Coach Dalton, parce qu'il entraînait sur le terrain 2 devant vingt parents."],
           ["⚽", "Nina, because she was playing a match 40 miles away.", "Nina, parce qu'elle jouait un match à 65 kilomètres d'ici."],
           ["🦵", "Mr. Finch, because he has a broken leg and the thief was running.", "M. Finch, parce qu'il a la jambe cassée et que le voleur courait."],
           ["🚪", "a stranger, because the door was locked and nothing was broken.", "un inconnu, parce que la porte était fermée à clé et que rien n'était cassé."]]),
        P("🤔", "First idea", "Première idée", "At first, I thought it might be", "Au début, je pensais que c'était peut-être",
          [["🪟", "someone who climbed in through a window, but the windows were closed from the inside.", "quelqu'un qui était entré par une fenêtre, mais les fenêtres étaient fermées de l'intérieur."],
           ["🧑‍🏫", "the coach, but he has twenty witnesses.", "l'entraîneur, mais il a vingt témoins."],
           ["⚽", "Nina, but she scored at 3:30, 40 miles away.", "Nina, mais elle a marqué à 15 h 30, à 65 kilomètres d'ici."],
           ["🩼", "Mr. Finch, but he can't run up the stairs.", "M. Finch, mais il ne peut pas monter l'escalier en courant."]]),
        P("💯", "The thief", "Le voleur", "The thief must be Gus because", "Le voleur, c'est forcément Gus :",
          [["🔑", "he is the only person with a key and no real alibi.", "il est le seul à avoir une clé sans avoir de véritable alibi."],
           ["🌭", "nobody saw him at Field 2, so he must be a liar.", "personne ne l'a vu au terrain 2, donc c'est forcément un menteur."],
           ["🟡", "there was mustard on the shelf, and he makes the hot dogs.", "il y avait de la moutarde sur l'étagère, et c'est lui qui prépare les hot-dogs."],
           ["3️⃣", "the other three people with a key can't be guilty.", "les trois autres personnes qui ont une clé ne peuvent pas être coupables."]]),
        P("⚖️", "What's next", "La suite", "If Gus confesses, the club will", "Si Gus avoue, le club va",
          [["🧽", "forgive him, but he will have to polish the cup every week.", "lui pardonner, mais il devra faire briller la coupe toutes les semaines."],
           ["🌭", "ask him to make free hot dogs for a month.", "lui demander de faire des hot-dogs gratuits pendant un mois."],
           ["🔒", "put a second lock on the glass case.", "mettre une deuxième serrure sur la vitrine."],
           ["🏆", "ask him to bring the cup back before the next match.", "lui demander de rapporter la coupe avant le prochain match."]])
    ],
    tutor="Every option is a true piece of the same case, so any four choices make a correct report: can't be (+ because) → might be (+ but) → must be (+ because) → if… will (Lesson 23). After he reads it, question him like a chief of police: “Why can't it be Nina? Who else can't it be? How do you know Gus is lying?” Then he retells the case WITHOUT reading and clears all three innocent suspects. Last, the open question: “Why did Gus take the cup? He might…” Any motive is fine; it is his invention."
))

# 11 ---------------------------------------------------------------- ttl
slides.append(slide(
    "ttl",
    title="😎 Two Truths and a Lie",
    sub="Practice round first — find Nora's lie! Guess out loud with must, might, and can't.",
    subFr="D'abord un entraînement — trouve le mensonge de Nora ! Fais tes hypothèses à voix haute avec must, might et can't.",
    example={
        "who": "Nora, 13, from Pittsburgh",
        "lines": ["My brother says I can't be a good detective, but I found his lost phone in two minutes.",
                  "I was home alone all Saturday afternoon, playing cards with my mom and my dad.",
                  "I might become a police officer one day, or I could be a lawyer."],
        "lie": 1,
        "why": "She can't be home ALONE and playing cards with her mom and dad at the same time. She must be lying!",
        "linesFr": ["Mon frère dit que je ne peux pas être une bonne détective, mais j'ai retrouvé son téléphone perdu en deux minutes.",
                    "J'étais seule à la maison tout le samedi après-midi, en train de jouer aux cartes avec ma mère et mon père.",
                    "Je deviendrai peut-être policière un jour, ou je pourrais être avocate."],
        "whyFr": "Elle ne peut pas être SEULE à la maison et jouer aux cartes avec sa mère et son père en même temps. Elle ment forcément !"},
    turn="Your turn! Give Jonathan 3 alibis for last weekend: “I was …ing…” (2 true, 1 false). He guesses out loud with must, might, and can't — then you swap!",
    turnFr="À toi ! Donne à Jonathan 3 alibis pour le week-end dernier : « I was …ing… » (2 vrais, 1 faux). Il devine à voix haute avec must, might et can't — puis vous échangez !",
    tutor="Model the guessing out loud: “The first one might be true… the second one can't be true because… so the third one must be true.” Ask him follow-up questions like a detective (Who was with you? What were you eating?). Tap the right button, then swap: you give 3 alibis and he deduces out loud."
))

# 12 ---------------------------------------------------------------- talk
slides.append(slide(
    "talk",
    title="🎤 Close the Case!",
    sub="You're the detective: explain who took the Lightning Cup, in one minute. Line 5 is your stretch sentence. Can you check all six?",
    subFr="C'est toi le détective : explique qui a pris la Lightning Cup, en une minute. La ligne 5 est ta phrase défi. Peux-tu tout cocher ?",
    items=[
        ["Start with the facts: “The cup was missing at… The door was…”", "Commence par les faits : « The cup was missing at… The door was… »"],
        ["Say what was possible at first: “It might be… / It could be…”", "Dis ce qui était possible au début : « It might be… / It could be… »"],
        ["Clear one suspect: “It can't be… because he / she was …ing.”", "Innocente un suspect : « It can't be… because he / she was …ing. »"],
        ["Name the thief with proof: “It must be… because…”", "Nomme le voleur avec une preuve : « It must be… because… »"],
        ["⭐ Stretch sentence: THREE deductions in one: “It can't be… because…, and it can't be… because…, so it must be…”", "⭐ Phrase défi : TROIS déductions en une : « It can't be… because…, and it can't be… because…, so it must be… »"],
        ["Guess the motive, then ask Jonathan: “He might… What do you think?”", "Imagine le mobile, puis demande à Jonathan : « He might… What do you think? »"]
    ],
    tutor="Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “It can't be Coach Dalton because twenty parents saw him, and it can't be Nina because she was playing 40 miles away, so it must be Gus.” Then ask: “And Mr. Finch?” so he clears the third. Three deductions with their reasons: longer than last week's chain. He leads; do not feed him lines. Note 2–3 mistakes (watch for “mustn't be,” “must to be,” “he must lie”) to fix at the end. If he is ready for more, show him the past form once: “Gus must have taken it.”"
))

# 13 ---------------------------------------------------------------- victory
slides.append(slide(
    "victory",
    title="🏆 Top Detective, Hugo!",
    sub="You didn't guess — you proved it!",
    subFr="Tu n'as pas deviné — tu l'as prouvé !",
    tiers=TIERS,
    msg="See you next week! Next time: Cities of the Future — what will your city look like in fifty years?",
    msgFr="À la semaine prochaine ! La prochaine fois : les villes du futur — à quoi ressemblera ta ville dans cinquante ans ?",
    tutor="Stage 2, lesson 3 of 6. Next lesson: Cities of the Future (will / might / won't, with definitely and probably). Before he leaves, one last deduction about you: “Jonathan must be… because…”"
))

if __name__ == '__main__':
    write_lesson(24, "The Detective Case", "Hugo_Lesson24_TheDetectiveCase.html", slides)
