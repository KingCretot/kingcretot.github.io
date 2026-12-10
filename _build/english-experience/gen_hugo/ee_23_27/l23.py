# Hugo, Lesson 23 — Survival Island (Fri Apr 2, 2027)
# Grammar: if… will / would, in chains of consequences. Stage 2 (narrate and imagine).
# Recycles Lesson 22 (past narration) and Lesson 21 (is used to / is made of) in the warm-up.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append(slide(
    "intro",
    title="🏝️ Survival Island 🔥",
    sub="You're stranded on a desert island. What will you do — and what would you do if…?",
    subFr="Tu es bloqué sur une île déserte. Que feras-tu — et que ferais-tu si… ?",
    emojis="🏝️🔥🛶🥥🆘",
    goal="I can make a survival plan with “If…, I will…” and imagine wild situations with “If I had…, I would…” — one “if” after another, like a chain.",
    goalFr="Je peux faire un plan de survie avec « If…, I will… » et imaginer des situations folles avec « If I had…, I would… » — un « if » après l'autre, comme une chaîne.",
    how=[STAR,
         ["🔗 One “if” leads to the next: build a chain", "Un « if » mène au suivant : construis une chaîne"],
         ["😎 Fool Jonathan with an “if” lie", "Piège Jonathan avec un mensonge en « if »"]],
    tutor="Lesson 23, Stage 2 (narrate and imagine). Stage 2 sentence target: three or more linked sentences. Today the link is the chain of consequences: one “if” leads to the next (If we find water, we'll survive. If we survive, we'll build a raft.). Stretch sentence (slide 12, line 4): a chain with TWO ifs and “so” in one long sentence, a step longer than Lesson 22's background + action + result. Grammar: he met real and imaginary conditionals in Lessons 10, 16 and 17. New today: chains, “unless,” “will be able to,” “If I were you,” and choosing will or would from the situation itself (is it possible on the island, or not?). French traps: no “will” or “would” right after “if”; « avoir soif » = be thirsty; « rester » = stay; “survive the storm” (no “to”). Recycling: the warm-up brings back Lesson 22 (past narration) and Lesson 21 (is used to, is made of)."
))

# 2 ---------------------------------------------------------------- chat (recycles Lessons 21 and 22)
slides.append(slide(
    "chat",
    title="💬 Warm-Up Chat",
    sub=CHAT_SUB, subFr=CHAT_SUBFR,
    items=[
        C("Hi Hugo! Tell me one good thing and one annoying thing that happened this week.",
          "Salut Hugo ! Raconte-moi une bonne chose et une chose pénible qui te sont arrivées cette semaine.",
          ["The good thing was… The annoying thing was…", "La bonne chose, c'était… La chose pénible, c'était…"],
          ["I was… when…, so…", "J'étais en train de… quand…, alors…"]),
        C("You're the commentator again: tell me about a goal, a point, or a win you remember. What was happening, and what happened next?",
          "Tu es de nouveau commentateur : raconte-moi un but, un point ou une victoire dont tu te souviens. Que se passait-il, et que s'est-il passé ensuite ?",
          ["We were …ing when… Then…, and in the end…", "On était en train de… quand… Ensuite…, et à la fin…"],
          ["It was raining / sunny. I was… Suddenly,…", "Il pleuvait / Il faisait beau. J'étais… Tout à coup,…"]),
        C("Survival kit quiz: pick a compass, a knife, or a whistle. What is it used for, and what is it made of?",
          "Quiz du kit de survie : choisis une boussole, un couteau ou un sifflet. À quoi ça sert, et en quoi est-ce fait ?",
          ["A… is used to… It is made of…", "Un(e)… sert à… C'est fait en…"],
          ["I think it was invented to…", "Je pense que ça a été inventé pour…"]),
        C("Do you think you would be good at surviving on a desert island? Why or why not?",
          "Penses-tu que tu serais doué pour survivre sur une île déserte ? Pourquoi ?",
          ["I think I would be… because…, although…", "Je pense que je serais… parce que…, même si…"],
          ["Honestly, I wouldn't last long because…", "Franchement, je ne tiendrais pas longtemps parce que…"])
    ],
    tutor="Recycling. Question 2 brings back Lesson 22: a background (was / were + -ing), then the actions (past simple), three linked sentences. Question 3 brings back Lesson 21: is used to + verb, is made of. Question 4 opens today's lesson (would) and brings back “because…, although…” from Lesson 20. After each answer, point to “Ask me back!”"
))

# 3 ---------------------------------------------------------------- vocab
slides.append(slide(
    "vocab",
    title="🧭 Survival Vocabulary",
    sub="Tap to flip. Read the “if” sentence, then make your own!",
    subFr="Touche pour retourner. Lis la phrase en « if », puis fais la tienne !",
    items=[
        V("🏝️", "stranded", "If our boat sinks, we'll be stranded on the island.", "bloqué, échoué (sans moyen de repartir)"),
        V("🌊", "shore", "If you walk along the shore, you'll find useful things.", "le rivage"),
        V("🛖", "shelter", "If we build a shelter today, we'll stay dry tonight.", "un abri"),
        V("💧", "fresh water", "If we don't find fresh water, we'll be in trouble.", "l'eau douce"),
        V("🎒", "supplies", "If we had more supplies, we wouldn't be so worried.", "les provisions, le matériel"),
        V("📉", "run out of", "If we run out of food, we'll have to fish.", "ne plus avoir de, tomber à court de"),
        V("🔥", "match (matches)", "If the matches get wet, we won't be able to light a fire.", "une allumette (et aussi : un match)"),
        V("🛶", "raft", "If I had a long rope, I would build a raft.", "un radeau"),
        V("🌙", "tide", "If the tide comes in, the sea will cover our footprints.", "la marée"),
        V("🪞", "signal", "If we see a ship, we'll make a smoke signal.", "un signal"),
        V("🚁", "rescue", "If a ship saw our fire, it would rescue us.", "secourir ; les secours"),
        V("💪", "survive", "If we stay together, we will survive.", "survivre")
    ],
    tutor="Every card is an “if” sentence: have him say which ones are REAL plans (if + present, will) and which are IMAGINARY (if + past, would): supplies, raft and rescue are the three imaginary ones. Word notes: “matches” here are for fire (the same word as a soccer match); “fresh water” is water that is not salty (rain, rivers, lakes); it is not always safe to drink; “rescue” is a verb and a noun; “the tide comes in / goes out.” Then he makes his own sentence with each word."
))

# 4 ---------------------------------------------------------------- wheel
slides.append(slide(
    "wheel",
    title="🎡 Spin the Survival Wheel!",
    sub="Spin, then answer with at least THREE linked sentences. Build a chain: if…, then if…",
    subFr="Fais tourner, puis réponds avec au moins TROIS phrases reliées. Construis une chaîne : if…, puis if…",
    hub="🏝️",
    items=[
        W("🎒", "You can bring ONE object from your room to the island. Which one will you choose, and what will you do with it?",
          "I'll bring my… If I have it, I'll… And if…, I'll…",
          "Tu peux emporter UN objet de ta chambre sur l'île. Lequel choisiras-tu, et qu'en feras-tu ?"),
        W("🔥", "If you had to make a fire without matches, how would you try?",
          "If I had no matches, I would… If that didn't work, I would…",
          "Si tu devais faire un feu sans allumettes, comment t'y prendrais-tu ?"),
        W("🦟", "What would be the hardest thing for you on the island: the food, the silence, or the insects? Why?",
          "The hardest thing would be… because if…, I would…",
          "Qu'est-ce qui serait le plus dur pour toi sur l'île : la nourriture, le silence ou les insectes ? Pourquoi ?"),
        W("👥", "Which two people would you want on your island team? What would each one do?",
          "I would want… and… If we were stranded, … would…",
          "Quelles sont les deux personnes que tu voudrais dans ton équipe sur l'île ? Que ferait chacune ?"),
        W("🚢", "You see a ship far away. What will you do if it doesn't see you?",
          "First, I'll… If it doesn't see me, I'll… And if that doesn't work,…",
          "Tu vois un bateau au loin. Que feras-tu s'il ne te voit pas ?"),
        W("⛈️", "A big storm is coming tonight. What will happen if your shelter breaks?",
          "If my shelter breaks, I'll… Then, if…, I'll…",
          "Une grosse tempête arrive ce soir. Que se passera-t-il si ton abri casse ?"),
        W("👑", "If you were the leader of the island team, what would your first decision be?",
          "If I were the leader, I would… because if we…, we would…",
          "Si tu étais le chef de l'équipe de l'île, quelle serait ta première décision ?"),
        W("🦈", "Would you swim to another island if you saw sharks in the water? What would you do instead?",
          "No way! If I saw sharks, I would… Instead, I'd…",
          "Nagerais-tu jusqu'à une autre île si tu voyais des requins dans l'eau ? Que ferais-tu à la place ?"),
        W("⚽", "If you had no ball on the island, how would you play soccer?",
          "If I had no ball, I would make one with… Then we would…",
          "Si tu n'avais pas de ballon sur l'île, comment jouerais-tu au foot ?"),
        W("📅", "If you stayed on the island for a whole year, how would you change?",
          "If I stayed a whole year, I would become… I wouldn't… anymore.",
          "Si tu restais sur l'île pendant toute une année, comment changerais-tu ?"),
        W("💡", "Real life: if the electricity goes out at home tonight, what will you do?",
          "If the electricity goes out, I'll… If it stays dark for hours, we'll…",
          "Dans la vraie vie : s'il y a une coupure de courant chez toi ce soir, que feras-tu ?"),
        W("🗺️", "If you found a treasure map on the island, would you follow it or keep building your raft? Why?",
          "If I found a map, I would… because if…, I would…",
          "Si tu trouvais une carte au trésor sur l'île, la suivrais-tu ou continuerais-tu à construire ton radeau ? Pourquoi ?")
    ],
    tutor="Three linked sentences, as in Lesson 22, but now the link is “if”: count them on your fingers. Questions with “will” (the object, the ship, the storm, the electricity) are real plans: if + present, will. The others are imaginary: if + past, would. When he stops after one sentence, push the chain: “And if that happens? And if it doesn't work?” Watch for “if I will” and “if I would.”"
))

# 5 ---------------------------------------------------------------- sort
slides.append(slide(
    "sort",
    title="🧠 Possible Plan or Wild Dream?",
    sub="You're on the island with your team. Read the facts on the card: can it really happen here? Then fill in BOTH verbs.",
    subFr="Tu es sur l'île avec ton équipe. Lis les faits sur la carte : est-ce que ça peut vraiment arriver ici ? Puis complète les DEUX verbes.",
    how="Ask yourself: Can it really happen on the island? → REAL (if + present, … will) · Is it impossible or not true here? → IMAGINARY (if + past, … would)",
    howFr="Demande-toi : ça peut vraiment arriver sur l'île ? → RÉEL (if + présent, … will) · C'est impossible ou faux ici ? → IMAGINAIRE (if + prétérit, … would)",
    buckets=[
        {"name": "🎯 REAL — If + present, … will", "rule": "It can really happen on the island.", "fr": "Ça peut vraiment arriver sur l'île.", "ex": "If we find water, we will survive.", "c": "#0F8B8D"},
        {"name": "💭 IMAGINARY — If + past, … would", "rule": "It's impossible or not true here: we're only imagining.", "fr": "C'est impossible ou faux ici : on imagine seulement.", "ex": "If we had a boat, we would leave.", "c": "#7c3aed"}
    ],
    items=[
        S("Dark clouds are coming toward the island. If it ___ (rain) tonight, we ___ (fill) all our bottles.", 0,
          "The clouds are really coming, so it's possible → If it RAINS, we WILL FILL.",
          "De gros nuages noirs arrivent sur l'île. S'il ___ (pleuvoir) ce soir, nous ___ (remplir) toutes nos bouteilles.",
          "Les nuages arrivent vraiment, donc c'est possible → If it RAINS, we WILL FILL."),
        S("The tide comes in every evening. If we ___ (leave) the raft on the shore, the sea ___ (take) it.", 0,
          "It happens every evening, so the danger is real → If we LEAVE, the sea WILL TAKE.",
          "La marée monte tous les soirs. Si nous ___ (laisser) le radeau sur le rivage, la mer l'___ (emporter).",
          "Ça arrive tous les soirs, donc le danger est réel → If we LEAVE, the sea WILL TAKE."),
        S("We have no more clean water, but we do have a pot and a fire. If we ___ (boil) the river water for a few minutes, it ___ (be) much safer to drink.", 0,
          "We have a pot and a fire, so we can really do it → If we BOIL, it WILL BE. (Boiling kills germs; it does not take out chemicals or salt.)",
          "Nous n'avons plus d'eau propre, mais nous avons une casserole et un feu. Si nous ___ (faire bouillir) l'eau de la rivière quelques minutes, elle ___ (être) beaucoup moins dangereuse à boire.",
          "On a une casserole et un feu, donc on peut vraiment le faire → If we BOIL, it WILL BE. (Faire bouillir tue les microbes, mais n'enlève ni les produits chimiques ni le sel.)"),
        S("There are fish near the rocks, and I have a line. If I ___ (catch) two fish, we ___ (eat) well tonight.", 0,
          "The fish and the line are really there → If I CATCH, we WILL EAT.",
          "Il y a des poissons près des rochers, et j'ai une ligne. Si j'___ (attraper) deux poissons, nous ___ (manger) bien ce soir.",
          "Les poissons et la ligne sont vraiment là → If I CATCH, we WILL EAT."),
        S("A plane flies over the island every morning. If we ___ (write) HELP on the beach, the pilot ___ (see) it.", 0,
          "The plane really comes every morning → If we WRITE, the pilot WILL SEE.",
          "Un avion survole l'île tous les matins. Si nous ___ (écrire) HELP sur la plage, le pilote le ___ (voir).",
          "L'avion passe vraiment tous les matins → If we WRITE, the pilot WILL SEE."),
        S("The sun goes down in one hour, and the shelter has no roof yet. If we ___ (not hurry), we ___ (sleep) under the stars.", 0,
          "It can really happen tonight → If we DON'T HURRY, we WILL SLEEP.",
          "Le soleil se couche dans une heure, et l'abri n'a pas encore de toit. Si nous ___ (ne pas se dépêcher), nous ___ (dormir) à la belle étoile.",
          "Ça peut vraiment arriver ce soir → If we DON'T HURRY, we WILL SLEEP."),
        S("We lost our phones in the sea. If we ___ (have) a phone, we ___ (call) for help.", 1,
          "We have no phone: we're only imagining → If we HAD, we WOULD CALL.",
          "Nous avons perdu nos téléphones dans la mer. Si nous ___ (avoir) un téléphone, nous ___ (appeler) les secours.",
          "On n'a pas de téléphone : on imagine seulement → If we HAD, we WOULD CALL."),
        S("There are no bears on this island. If a bear ___ (walk) into our camp, I ___ (climb) the tallest tree.", 1,
          "No bears here, so it can't happen → If a bear WALKED, I WOULD CLIMB.",
          "Il n'y a pas d'ours sur cette île. Si un ours ___ (entrer) dans notre camp, je ___ (grimper) dans le plus grand arbre.",
          "Pas d'ours ici, donc ça ne peut pas arriver → If a bear WALKED, I WOULD CLIMB."),
        S("The nearest town is 500 miles away. If it ___ (be) only one mile away, we ___ (swim) there.", 1,
          "The town is NOT one mile away → If it WERE, we WOULD SWIM.",
          "La ville la plus proche est à 800 kilomètres. Si elle ___ (être) à moins de deux kilomètres, nous y ___ (aller) à la nage.",
          "La ville n'est PAS tout près → If it WERE, we WOULD SWIM."),
        S("Our team's dog is at home, on his couch. If he ___ (be) here, he ___ (find) fresh water in two minutes.", 1,
          "The dog isn't here → If he WERE here, he WOULD FIND.",
          "Le chien de l'équipe est à la maison, sur son canapé. S'il ___ (être) ici, il ___ (trouver) de l'eau douce en deux minutes.",
          "Le chien n'est pas ici → If he WERE here, he WOULD FIND."),
        S("I'm a kid, not a pilot. If I ___ (know) how to fly a plane, I ___ (build) one with palm trees!", 1,
          "I don't know how to fly a plane → If I KNEW, I WOULD BUILD.",
          "Je suis un enfant, pas un pilote. Si je ___ (savoir) piloter un avion, j'en ___ (construire) un avec des palmiers !",
          "Je ne sais pas piloter un avion → If I KNEW, I WOULD BUILD."),
        S("This island is tiny and empty. If there ___ (be) a pizza place here, I ___ (order) ten pizzas.", 1,
          "There is no pizza place here → If there WERE, I WOULD ORDER.",
          "Cette île est minuscule et déserte. S'il y ___ (avoir) une pizzeria ici, je ___ (commander) dix pizzas.",
          "Il n'y a pas de pizzeria ici → If there WERE, I WOULD ORDER.")
    ],
    hint="Read the facts first. Is the thing really there, or really coming? → present + will. Is it missing, far away, or impossible? → past + would.",
    hintFr="Lis d'abord les faits. La chose est vraiment là, ou arrive vraiment ? → présent + will. Elle manque, elle est loin ou c'est impossible ? → prétérit + would.",
    doneMsg="🏝️ Island expert! Now make a chain: pick one REAL card and add “And if that happens, we will…”",
    doneMsgFr="🏝️ Expert de l'île ! Maintenant, fais une chaîne : choisis une carte RÉELLE et ajoute « And if that happens, we will… »",
    tutor="He names the bucket, you tap it, then he says the whole sentence with both verbs: rains / will fill · leave / will take · boil / will be · catch / will eat · write / will see · don't hurry / will sleep · had / would call · walked / would climb · were / would swim · were / would find · knew / would build · were / would order. The answer comes from the facts on the card, not from a clue word: ask “Can it really happen on the island?” each time. After “If I / he / it,” American English prefers “were” in imaginary sentences. At the end, he chains one real card: “If it rains, we'll fill our bottles. If we fill our bottles, we'll…”"
))

# 6 ---------------------------------------------------------------- builder
slides.append(slide(
    "builder",
    title="🧩 Sentence Builder: Island Rules",
    sub="Tap the words in the right order. Then say it — and add the next “if”!",
    subFr="Touche les mots dans le bon ordre. Puis dis la phrase — et ajoute le « if » suivant !",
    rounds=[
        R("💧", "If — find fresh water — survive", "Si — trouver de l'eau douce — survivre",
          "If we find fresh water, we will survive.", "Si nous trouvons de l'eau douce, nous survivrons."),
        R("🛖", "If — not build a shelter — get wet", "Si — ne pas construire d'abri — être mouillés",
          "If we don't build a shelter, we will get wet.", "Si nous ne construisons pas d'abri, nous serons mouillés."),
        R("🔪", "If — have a knife — cut some branches", "Si — avoir un couteau — couper des branches",
          "If I had a knife, I would cut some branches.", "Si j'avais un couteau, je couperais des branches."),
        R("⛵", "leave the island — if — have a boat", "quitter l'île — si — avoir un bateau",
          "We would leave the island if we had a boat.", "Nous quitterions l'île si nous avions un bateau."),
        R("🦈", "What — you — do — if — see a shark?", "Que — tu — faire — si — voir un requin ?",
          "What would you do if you saw a shark?", "Que ferais-tu si tu voyais un requin ?"),
        R("🌧️", "If — rain — have water — so — not be thirsty", "Si — pleuvoir — avoir de l'eau — donc — ne pas avoir soif",
          "If it rains, we'll have water, so we won't be thirsty.", "S'il pleut, nous aurons de l'eau, donc nous n'aurons pas soif.")
    ],
    tutor="First try = 2 ⭐. The capital letter, the comma and the period show where each half starts and ends. Rounds 1–2: real (present, will). Rounds 3–5: imaginary (past, would); in round 4 the “if” half comes second, so there is no comma. Round 6 is the chain: if → result → second result with “so.” After each one, ask “And then?” so he adds the next link out loud."
))

# 7 ---------------------------------------------------------------- mcq
slides.append(slide(
    "mcq",
    title="🛠️ Fix the Mistake!",
    sub=MCQ_SUB, subFr=MCQ_SUBFR,
    items=[
        Q("🥥", "How do you say « Si j'ai soif, je boirai de l'eau de coco »?",
          ["If I have thirst, I'll drink coconut water.", "If I'm thirsty, I'll drink coconut water.", "If I will be thirsty, I drink coconut water."], 1,
          "English says “I'm thirsty” (with be), and after “if” the verb is in the present, not with “will.”",
          {0: "French trap: « avoir soif » is “to BE thirsty.”", 2: "No “will” right after “if”: If I'm thirsty, I'll drink…"},
          "Comment dit-on « Si j'ai soif, je boirai de l'eau de coco » ?",
          "L'anglais dit « I'm thirsty » (avec be), et après « if » le verbe est au présent, pas avec « will »."),
        Q("🧍", "You're not really alone: you're only imagining. Which question is correct?",
          ["What would you do if you were alone?", "What would you do if you would be alone?", "What will you do if you were alone?"], 0,
          "Imaginary: would + if + past (were). Never “would” right after “if.”",
          {1: "No “would” after “if”: if you WERE alone.", 2: "Don't mix them. Imaginary: would… if + past."},
          "Tu n'es pas vraiment seul : tu imagines seulement. Quelle question est correcte ?",
          "Que ferais-tu si tu étais seul ? — Imaginaire : would + if + prétérit (were). Jamais « would » juste après « if »."),
        Q("💧", "Which sentence with “unless” means « On ne survivra pas si on ne trouve pas d'eau »?",
          ["We won't survive unless we don't find water.", "We won't survive unless we will find water.", "We won't survive unless we find water."], 2,
          "“Unless” already means “if… not,” so the verb after it stays positive, and in the present.",
          {0: "“Unless” already has the “not” inside: unless we find water.", 1: "No “will” after “unless,” just like after “if.”"},
          "Quelle phrase avec « unless » veut dire « On ne survivra pas si on ne trouve pas d'eau » ?",
          "« Unless » veut déjà dire « if… not » (sauf si) : le verbe qui suit reste à la forme positive, et au présent."),
        Q("🤝", "How do you say « Si j'étais toi, je resterais près de la plage »?",
          ["If I am you, I will stay near the beach.", "If I were you, I would stay near the beach.", "If I was being you, I would stay near the beach."], 1,
          "“If I were you, I would…” is how English gives friendly advice.",
          {0: "I'm not you, so it's imaginary: If I were you, I would…", 2: "No -ing here: If I were you."},
          "Comment dit-on « Si j'étais toi, je resterais près de la plage » ?",
          "« If I were you, I would… » : c'est la formule anglaise pour donner un conseil amical."),
        Q("🛶", "How do you say « Si on construit un radeau, on pourra partir »?",
          ["If we build a raft, we will be able to leave.", "If we build a raft, we will can leave.", "If we will build a raft, we can to leave."], 0,
          "“Will can” doesn't exist. The future of “can” is “will be able to.”",
          {1: "Two modals can't go together: will be able to.", 2: "No “will” after “if,” and no “to” after “can.”"},
          "Comment dit-on « Si on construit un radeau, on pourra partir » ?",
          "« Will can » n'existe pas. Le futur de « can », c'est « will be able to »."),
        Q("⛈️", "How do you say « Nous avons survécu à la tempête »?",
          ["We survived to the storm.", "We have survive at the storm.", "We survived the storm."], 2,
          "“Survive” takes no preposition in English: survive the storm, survive the night.",
          {0: "French trap (« survivre à »): no “to” in English.", 1: "No “at,” and the verb needs -d: survived."},
          "Comment dit-on « Nous avons survécu à la tempête » ?",
          "« Survive » se construit sans préposition en anglais : survive the storm, survive the night."),
        Q("🏕️", "How do you say « Si on reste ici, on sera en sécurité »?",
          ["If we rest here, we'll be in security.", "If we stay here, we'll be safe.", "If we will stay here, we are safe."], 1,
          "« Rester » is “stay” (“rest” means « se reposer »), and « en sécurité » is “safe.”",
          {0: "Two false friends: rest = se reposer, and we say “safe,” not “in security.”", 2: "No “will” after “if.” The “will” goes in the other half."},
          "Comment dit-on « Si on reste ici, on sera en sécurité » ?",
          "« Rester » se dit « stay » (« rest » veut dire se reposer), et « en sécurité » se dit « safe ».")
    ],
    tutor="Ask him to say the correct sentence out loud, then make a new one with the same rule about the island (If I'm hungry, I'll…; We won't leave unless…; If I were you, I would…). “Unless” and “will be able to” are new today: one more example each before you move on."
))

# 8 ---------------------------------------------------------------- tot
slides.append(slide(
    "tot",
    title="⚖️ Would You Rather? Island Edition",
    sub="Pick one — then explain what would happen next, and next!",
    subFr="Choisis — puis explique ce qui se passerait ensuite, et encore ensuite !",
    frame="I'd rather… because if I…, I would… And then, if…, I'd…",
    frameFr="Je préférerais… parce que si je…, je… Et ensuite, si…, je…",
    items=[
        T(["🎒", "Be stranded alone with all the supplies you want", "Être bloqué seul sur l'île avec toutes les provisions que tu veux"],
          ["🧑‍🤝‍🧑", "Be stranded with your best friend and almost no supplies", "Être bloqué avec ton meilleur ami et presque aucune provision"]),
        T(["🥵", "A hot island with no shade", "Une île très chaude sans ombre"],
          ["🌧️", "A cool island where it rains every day", "Une île fraîche où il pleut tous les jours"]),
        T(["🐟", "Eat only fish for a month", "Ne manger que du poisson pendant un mois"],
          ["🥥", "Eat only coconuts for a month", "Ne manger que des noix de coco pendant un mois"]),
        T(["🔪", "Have a knife but no matches", "Avoir un couteau mais pas d'allumettes"],
          ["🔥", "Have matches but no knife", "Avoir des allumettes mais pas de couteau"]),
        T(["🛶", "Build a raft and try to leave", "Construire un radeau et essayer de partir"],
          ["⏳", "Stay on the island and wait for rescue", "Rester sur l'île et attendre les secours"]),
        T(["🐕", "Find a friendly dog on the island", "Trouver un gentil chien sur l'île"],
          ["📻", "Find a radio that can only receive messages", "Trouver une radio qui ne peut que recevoir des messages"])
    ],
    tutor="The frame is a chain of two imaginary ifs: that is today's Stage 2 habit. You take the other side every time and build your own chain so he hears the model (“I'd rather have matches, because if I had matches, I would light a fire. And if a ship saw the smoke, it would rescue me.”)."
))

# 9 ---------------------------------------------------------------- tos
slides.append(slide(
    "tos",
    title="🆘 True or Silly? Survival Facts",
    sub="Would this fact help you survive — or is it totally silly?",
    subFr="Ce fait t'aiderait-il à survivre — ou est-ce complètement absurde ?",
    items=[
        F("🆘", "The distress signal SOS doesn't really stand for any words.",
          "Le signal de détresse SOS n'est en réalité l'abréviation d'aucun mot.", True,
          "It was chosen because it is quick and easy in Morse code: three dots, three dashes, three dots. “Save Our Souls” was made up later.",
          "Il a été choisi parce qu'il est rapide et facile en morse : trois points, trois traits, trois points. « Save Our Souls » a été inventé après coup."),
        F("🌊", "If you run out of fresh water at sea, drinking seawater will keep you alive.",
          "Si tu n'as plus d'eau douce en mer, boire de l'eau de mer te maintiendra en vie.", False,
          "Seawater is so salty that it makes your body lose even more water. If you drink it, you'll get thirstier.",
          "L'eau de mer est tellement salée qu'elle fait perdre encore plus d'eau à ton corps. Si tu en bois, tu auras encore plus soif."),
        F("🏜️", "A “desert island” is called that because it is covered with sand, like a desert.",
          "Une « desert island » (île déserte) s'appelle ainsi parce qu'elle est couverte de sable, comme un désert.", False,
          "Here, “desert” is an old word for “deserted”: an island with no people. It can be green and full of trees!",
          "Ici, « desert » est un vieux mot pour « deserted » : une île sans habitants. Elle peut être verte et pleine d'arbres !"),
        F("⛵", "A real sailor once lived alone on an island for more than four years.",
          "Un vrai marin a vécu seul sur une île pendant plus de quatre ans.", True,
          "Alexander Selkirk, from Scotland, lived alone on an island off the coast of Chile from 1704 to 1709. Many people think his story inspired the novel “Robinson Crusoe.”",
          "Alexander Selkirk, un Écossais, a vécu seul sur une île au large du Chili de 1704 à 1709. Beaucoup pensent que son histoire a inspiré le roman « Robinson Crusoé »."),
        F("⭐", "In the Northern Hemisphere, one star can show you where north is.",
          "Dans l'hémisphère Nord, une étoile peut t'indiquer le nord.", True,
          "The North Star (Polaris) sits almost exactly above the North Pole, so it always points north. You can't see it from the Southern Hemisphere.",
          "L'étoile Polaire se trouve presque exactement au-dessus du pôle Nord, donc elle indique toujours le nord. On ne la voit pas depuis l'hémisphère Sud."),
        F("🍽️", "A person can survive longer without water than without food.",
          "On peut survivre plus longtemps sans eau que sans nourriture.", False,
          "It's the opposite. Survival guides give estimates: about three days without water, but about three weeks without food. So if you're stranded, look for water first.",
          "C'est le contraire. Les guides de survie donnent des estimations : environ trois jours sans eau, mais environ trois semaines sans nourriture. Donc, si tu es bloqué quelque part, cherche d'abord de l'eau."),
        F("🥥", "A coconut can float across the sea and grow into a tree on a new beach.",
          "Une noix de coco peut traverser la mer en flottant et donner un arbre sur une nouvelle plage.", True,
          "Coconuts float, and their thick shell protects the seed. That is one way coconut palms travel from island to island.",
          "Les noix de coco flottent, et leur coque épaisse protège la graine. C'est une des façons dont les cocotiers voyagent d'île en île.")
    ],
    done="🆘 You'd survive the quiz!",
    doneFr="🆘 Tu survivrais au quiz !",
    tutor="After each card, one “if” follow-up: “So if you were stranded at sea, what would you drink?” / “If you got lost at night, what would you look for?” The three days / three weeks numbers are rough survival-guide estimates, not exact limits: say so. Selkirk was rescued in 1709; the novel came out in 1719."
))

# 10 ---------------------------------------------------------------- plan
slides.append(slide(
    "plan",
    title="🗺️ Write Your Survival Plan",
    sub="Choose one for each part. Read your plan — then tell it again in your OWN words, and add one more “if”!",
    subFr="Choisis une option par partie. Lis ton plan — puis redis-le avec TES mots, et ajoute encore un « if » !",
    parts=[
        P("🌅", "Day 1", "Le premier jour", "On the first day, I will", "Le premier jour, je vais",
          [["💧", "look for fresh water.", "chercher de l'eau douce."],
           ["🛖", "build a shelter near the trees.", "construire un abri près des arbres."],
           ["🆘", "write a giant HELP on the shore.", "écrire un HELP géant sur le rivage."],
           ["🎒", "collect supplies along the beach.", "ramasser du matériel le long de la plage."]]),
        P("🔗", "If it works", "Si ça marche", "If that works, I will", "Si ça marche, je vais",
          [["🔥", "light a fire with my last three matches.", "allumer un feu avec mes trois dernières allumettes."],
           ["🛶", "start building a raft.", "commencer à construire un radeau."],
           ["🐟", "catch some fish for dinner.", "pêcher du poisson pour le dîner."],
           ["😴", "sleep like a baby.", "dormir comme un bébé."]]),
        P("⛈️", "If a storm comes", "Si une tempête arrive", "But if a storm comes during the night, I will", "Mais si une tempête arrive pendant la nuit, je vais",
          [["🛖", "stay inside my shelter and wait.", "rester dans mon abri et attendre."],
           ["🪢", "tie everything to a big rock.", "tout attacher à un gros rocher."],
           ["🔥", "save the matches first.", "sauver les allumettes en premier."],
           ["🎶", "sing loudly so I'm not scared.", "chanter très fort pour ne pas avoir peur."]]),
        P("💭", "One wish", "Un vœu", "And if I had one wish on the island, I would", "Et si j'avais un seul vœu sur l'île, je",
          [["⛵", "ask for a boat with a full tank of gas.", "demanderais un bateau avec le plein d'essence."],
           ["📞", "call home and say I'm fine.", "téléphonerais à la maison pour dire que je vais bien."],
           ["🍕", "order a giant pizza with extra cheese.", "commanderais une pizza géante avec un supplément de fromage."],
           ["⚽", "bring a whole soccer team here.", "ferais venir toute une équipe de foot ici."]])
    ],
    tutor="Four linked sentences, and a chain: plan (will) → if that works (will) → if a storm comes (will) → one wish (would). Have him notice where it switches from real to imaginary, and why (the storm can happen; the wish can't). He retells it WITHOUT reading, changes two parts, and adds a fifth link: “And if my wish came true, I would…”"
))

# 11 ---------------------------------------------------------------- ttl
slides.append(slide(
    "ttl",
    title="😎 Two Truths and a Lie",
    sub="Practice round first — find Mason's lie!",
    subFr="D'abord un entraînement — trouve le mensonge de Mason !",
    example={
        "who": "Mason, 13, from San Diego",
        "lines": ["I live near the beach, so if the weather is nice tomorrow, I'll go surfing.",
                  "If I had a boat, I would sail to an island with my cousins.",
                  "I have never seen the ocean, but if it's sunny on Saturday, I'll swim in it like I do every week."],
        "lie": 2,
        "why": "He has NEVER seen the ocean — but he swims in it every week, and he lives near the beach? That can't be true!",
        "linesFr": ["J'habite près de la plage, alors s'il fait beau demain, j'irai surfer.",
                    "Si j'avais un bateau, j'irais sur une île avec mes cousins.",
                    "Je n'ai jamais vu l'océan, mais s'il fait beau samedi, je m'y baignerai comme toutes les semaines."],
        "whyFr": "Il n'a JAMAIS vu l'océan — mais il s'y baigne toutes les semaines, et il habite près de la plage ? Impossible !"},
    turn="Your turn! Tell Jonathan 3 “if” sentences about you (2 true, 1 lie): at least one real plan with “will” and one dream with “would.”",
    turnFr="À toi ! Dis à Jonathan 3 phrases en « if » sur toi (2 vraies, 1 fausse) : au moins un vrai projet avec « will » et un rêve avec « would ».",
    tutor="Then he tells you his 3 sentences. Ask a follow-up “if” for each one (And if it rains? And if you could choose?), guess, then tap the right button. Swap and give him 3 of yours."
))

# 12 ---------------------------------------------------------------- talk
slides.append(slide(
    "talk",
    title="🎤 Big Talk Challenge",
    sub="Talk for one minute: “My survival plan.” Line 4 is your stretch sentence. Can you check all six?",
    subFr="Parle pendant une minute : « Mon plan de survie ». La ligne 4 est ta phrase défi. Peux-tu tout cocher ?",
    items=[
        ["Set the scene: “I'm stranded on… I have…, but I don't have…”", "Plante le décor : « I'm stranded on… I have…, but I don't have… »"],
        ["Give a real plan: “If I find…, I will…”", "Donne un vrai plan : « If I find…, I will… »"],
        ["Name a danger with “unless” or “if… don't”: “We won't survive unless…”", "Cite un danger avec « unless » ou « if… don't » : « We won't survive unless… »"],
        ["⭐ Stretch sentence: a chain with TWO ifs and “so”: “If I…, I'll…, and if…, I'll…, so…”", "⭐ Phrase défi : une chaîne avec DEUX « if » et « so » : « If I…, I'll…, and if…, I'll…, so… »"],
        ["Imagine: “If I had…, I would…”", "Imagine : « If I had…, I would… »"],
        ["Ask Jonathan: “What would you do if…?”", "Demande à Jonathan : « What would you do if…? »"]
    ],
    tutor="Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “If I find fresh water, I'll build my shelter next to it, and if the shelter is strong, I'll stay dry, so I'll have the energy to build a raft.” He leads; do not feed him lines. Let him speak without interruption and note 2–3 mistakes (watch for “if I will,” “if I would have,” “I have thirst”) to fix at the end."
))

# 13 ---------------------------------------------------------------- victory
slides.append(slide(
    "victory",
    title="🏆 Island Survivor, Hugo!",
    sub="You survived the island — one “if” at a time!",
    subFr="Tu as survécu à l'île — un « if » à la fois !",
    tiers=TIERS,
    msg="See you next week! Next time: The Detective Case — a trophy is missing, and only your logic can find the thief!",
    msgFr="À la semaine prochaine ! La prochaine fois : l'enquête du détective — un trophée a disparu, et seule ta logique peut retrouver le voleur !",
    tutor="Stage 2, lesson 2 of 6. Next lesson: The Detective Case (must / might / could / can't be) with one invented case to solve. Before he leaves, ask for one last chain in three links: “If I…, I'll… If…, I'll… And if…”"
))

if __name__ == '__main__':
    write_lesson(23, "Survival Island", "Hugo_Lesson23_SurvivalIsland.html", slides)
