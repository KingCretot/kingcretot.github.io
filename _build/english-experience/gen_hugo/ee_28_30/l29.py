# Hugo, Lesson 29 — Pitch It (Fri May 14, 2027)
# Stage 3 (persuade). Target: a one-minute pitch he leads: hook → what it is → benefits → answer a doubt → call to action.
# Pitch language: It lets you + verb · It helps you + verb · It is perfect for + -ing · You might think…, however… · imperatives.
# Recycles Lesson 27 (People say that…, It is true that…, Actually…) and Lesson 28 (firstly, what's more, however, in conclusion).
# Every product, show and person in the lesson is INVENTED (Boomerang Ball, Pocket Coach, “The Idea Arena”, Naomi).
import sys
sys.path.insert(0, '/home/claude/ee-src/_build/english-experience/gen_hugo/ee_28_30')
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append({
    "type": "intro", "min": 2,
    "title": "💡 Pitch It! 🎤",
    "sub": "You have one minute, one idea, and one goal: get a YES!",
    "subFr": "Tu as une minute, une idée et un seul but : obtenir un OUI !",
    "emojis": "💡🎤⏱️🤝🚀",
    "goal": "I can give a one-minute pitch: catch attention, explain my idea with strong reasons, and ask for a yes.",
    "goalFr": "Je peux faire un pitch d'une minute : capter l'attention, expliquer mon idée avec de bonnes raisons et demander un oui.",
    "how": [STAR,
            ["🎣 Hook → benefits → call to action", "Accroche → avantages → appel à l'action"],
            ["⏱️ One minute on the clock: pitch it!", "Une minute au chrono : à toi de convaincre !"]],
    "tutor": "Lesson 29, Stage 3 (persuade). Stage 3 target: a short talk that HE leads. Today it has a clock: one minute, five moves. 1) Hook: a question (“Have you ever…?”), “Imagine…”, or a problem. 2) What it is: “That's why I created…” 3) Benefits: “It lets you + verb,” “It helps you + verb,” “It is perfect for + -ing.” 4) A doubt: “You might think…, however…” 5) Call to action: an imperative (“Try it!”) and a slogan. Stretch moment (slide 12, line 6): he speaks for the full minute without a long silence. Last week's stretch was three closing sentences, so this is a real step up. Recycled from Lessons 27 and 28 in the warm-up and on slides 8 and 12: People say that… / Actually…, firstly, what's more, however, in conclusion. French traps: “lets you play,” never “lets you to play”; “allows you to play,” never “allows to play” or “permits to play”; « une publicité » = an ad or a commercial, never “a publicity”; “I have an idea for you,” never “I propose you an idea.” Every product, show and person in this lesson is invented, except on slide 9. If he already has an idea to sell (you asked him last week), use it everywhere instead of the examples."
})

# 2 ---------------------------------------------------------------- chat (recycles Lessons 27 and 28)
slides.append({
    "type": "chat", "min": 4,
    "title": "💬 Warm-Up Chat",
    "sub": CHAT_SUB, "subFr": CHAT_SUBFR,
    "items": [
        C("Hi Hugo! Quick debate: should the lunch break at school be longer? Give me a “Firstly,” and a “However,”!",
          "Salut Hugo ! Débat express : la pause déjeuner devrait-elle être plus longue au collège ? Donne-moi un « Firstly, » et un « However, » !",
          ["I'm in favor of… Firstly,… However,…", "Je suis pour… Premièrement,… Cependant,…"],
          ["I'm against it. Firstly,… In conclusion,…", "Je suis contre. Premièrement,… En conclusion,…"]),
        C("People say that ads never work on smart kids. Myth or fact for you?",
          "On dit que les publicités ne marchent jamais sur les enfants malins. Mythe ou réalité pour toi ?",
          ["People say that…, and it is true that… Actually,…", "On dit que…, et c'est vrai que… En réalité,…"],
          ["I think it's a myth because one time I…", "Je pense que c'est un mythe parce qu'une fois, j'ai…"]),
        C("What is the last ad you remember? What was it selling?",
          "Quelle est la dernière publicité dont tu te souviens ? Que vendait-elle ?",
          ["The last ad I remember was for… It showed…", "La dernière publicité dont je me souviens était pour… Elle montrait…"],
          ["I don't remember the product, but I remember…", "Je ne me souviens pas du produit, mais je me souviens de…"]),
        C("Have you ever convinced someone at home to say yes to something? How did you do it?",
          "As-tu déjà convaincu quelqu'un à la maison de te dire oui pour quelque chose ? Comment as-tu fait ?",
          ["Yes, I have. I wanted…, so I said that…", "Oui. Je voulais…, alors j'ai dit que…"],
          ["Not yet! Next time, I'm going to say that…", "Pas encore ! La prochaine fois, je vais dire que…"])
    ],
    "tutor": "Recycling. Question 1 = Lesson 28 (firstly, however, in conclusion, in favor of, against). Question 2 = Lesson 27 (People say that…, It is true that…, Actually…). Questions 3 and 4 lead into today: an ad is a pitch on a screen, and he has already pitched at home without knowing it. Question 4 also brings back Lesson 19 (Have you ever…? then the story in the past). After each answer, point to “Ask me back!”"
})

# 3 ---------------------------------------------------------------- vocab
slides.append({
    "type": "vocab", "min": 5,
    "title": "💼 Pitch Vocabulary",
    "sub": "Tap to flip. Read the example like a seller, then make your own sentence!",
    "subFr": "Touche pour retourner. Lis l'exemple comme un vendeur, puis fais ta propre phrase !",
    "items": [
        V("🎤", "pitch", "Her pitch was only one minute long, but everybody loved it.", "un pitch (une présentation courte pour convaincre)"),
        V("🎣", "hook", "A good hook makes people stop and listen.", "une accroche"),
        V("💰", "investor", "The investor liked the idea and asked about the price.", "un investisseur"),
        V("🛒", "customer", "Our first customer bought three balls for his team.", "un client"),
        V("📦", "product", "The product is simple: a ball that always comes back.", "un produit"),
        V("📣", "slogan", "Our slogan is “Kick it. It comes back.”", "un slogan"),
        V("✨", "feature", "My favorite feature is the light inside the ball.", "une caractéristique / une fonctionnalité"),
        V("🏷️", "brand", "Kids trust this brand because the products last a long time.", "une marque"),
        V("🤝", "deal", "The two investors smiled and said, “It's a deal!”", "un accord / un marché"),
        V("📈", "profit", "We made a small profit in our first month.", "un bénéfice"),
        V("🎵", "catchy", "The song in the ad is so catchy that I sing it all day.", "accrocheur / entraînant"),
        V("👀", "eye contact", "Make eye contact with the audience when you speak.", "le contact visuel (regarder les gens dans les yeux)")
    ],
    "tutor": "“Pitch” is also the British word for a soccer field: Americans say “field,” so in our lessons a pitch is a short speech that sells an idea. “Customer” is the everyday word for someone who buys in a store or online. “It's a deal!” = « Marché conclu ! » The examples already tell the story of an invented product, the Boomerang Ball, which comes back on slide 5. Ask him for one sentence with “catchy” and one with “feature.” Audience comes back from Lesson 28."
})

# 4 ---------------------------------------------------------------- wheel
slides.append({
    "type": "wheel", "min": 6,
    "title": "🎡 Spin the Pitch Wheel!",
    "sub": "Spin, then pitch it in at least FOUR sentences: a hook, two benefits, and a call to action.",
    "subFr": "Fais tourner, puis fais ton pitch en au moins QUATRE phrases : une accroche, deux avantages et un appel à l'action.",
    "hub": "💡",
    "items": [
        W("🎮", "Pitch your favorite video game to someone who has never played it.", "Have you ever…? This game lets you… What's more,… So try it!", "Présente ton jeu vidéo préféré à quelqu'un qui n'y a jamais joué, et donne-lui envie d'essayer."),
        W("🗺️", "Pitch your town to a tourist who has only one day.", "Imagine a town where… You can… What's more,… So come and…", "Vends ta ville à un touriste qui n'a qu'une journée."),
        W("🍽️", "Pitch your favorite food to a person who is afraid to try it.", "You might think…, however… It is perfect for… So taste it!", "Donne envie de goûter ton plat préféré à une personne qui a peur d'essayer."),
        W("📏", "Pitch one new rule for soccer to the referees.", "Here is a problem:… My rule lets players… What's more,… So vote for it!", "Présente une nouvelle règle de foot aux arbitres et convaincs-les."),
        W("🏀", "Pitch soccer to an American friend who only watches basketball.", "Have you ever watched…? Soccer lets you… What's more,… So watch one game with me!", "Donne envie de regarder du foot à un ami américain qui ne regarde que du basket."),
        W("🍕", "Pitch a pizza-and-movie night to the grown-ups at home.", "Imagine a Friday night with… A movie night helps us… What's more,… So please say yes!", "Convaincs les adultes de la maison d'organiser une soirée pizza et film."),
        W("🐶", "Pitch a new pet to a family that says no. Choose the animal!", "Have you ever wanted…? A… helps you… You might think…, however…", "Convaincs une famille qui dit non d'adopter un nouvel animal de compagnie. Choisis l'animal !"),
        W("🎬", "Pitch your favorite movie or series without telling the ending.", "Imagine… This story lets you… What's more,… So watch it tonight!", "Donne envie de voir ton film ou ta série préférée sans raconter la fin."),
        W("🚌", "Pitch a school trip to your principal. Where should the class go?", "Imagine our class in… This trip helps us… What's more,… So please say yes!", "Convaincs ton principal d'organiser une sortie scolaire. Où la classe devrait-elle aller ?"),
        W("🎖️", "Pitch yourself as team captain to your coach.", "Coach, have you ever needed…? I can help the team… What's more,… So pick me!", "Convaincs ton entraîneur de te nommer capitaine."),
        W("🧑‍🏫", "Pitch a new subject that every school should teach.", "Here is a problem:… This subject helps students… What's more,… So add it!", "Présente une nouvelle matière que tous les collèges devraient enseigner."),
        W("🇫🇷", "Pitch learning French to an American kid.", "Have you ever dreamed of…? French lets you… What's more,… So start today!", "Donne envie à un jeune Américain d'apprendre le français.")
    ],
    "tutor": "FOUR sentences again, with four jobs: a hook · benefit one · benefit two · a call to action (count on your fingers). The step up from last week is the form: he is not arguing with an opponent now, he is selling to a listener, so listen for “lets you / helps you + verb” and an imperative at the end. You play the listener named on the card (the tourist, the coach, the grown-up) and answer with a doubt: “Hmm, I'm not sure because…” He answers with “You might think…, however…”"
})

# 5 ---------------------------------------------------------------- sort
slides.append({
    "type": "sort", "min": 5,
    "title": "🧠 Hook, Benefit, or Call to Action?",
    "sub": "A girl named Naomi is pitching the Boomerang Ball on the TV show “The Idea Arena.” What job does each sentence do?",
    "subFr": "Une fille prénommée Naomi présente le Boomerang Ball dans l'émission « The Idea Arena ». Quel est le rôle de chaque phrase ?",
    "how": "Ask yourself: Does it catch your attention BEFORE you know the product? → HOOK · Does it say what the product does for you? → BENEFIT · Does it tell the listener what to do next? → CALL TO ACTION",
    "howFr": "Demande-toi : la phrase capte-t-elle ton attention AVANT que tu connaisses le produit ? → ACCROCHE · Dit-elle ce que le produit fait pour toi ? → AVANTAGE · Dit-elle à la personne qui écoute ce qu'elle doit faire ensuite ? → APPEL À L'ACTION",
    "buckets": [
        {"name": "🎣 HOOK", "rule": "Catches attention with a problem, a question, or a picture in your head.", "fr": "Capte l'attention avec un problème, une question ou une image dans la tête.", "ex": "Have you ever lost a ball?", "c": "#0F8B8D"},
        {"name": "💪 BENEFIT", "rule": "Says what the product does for you.", "fr": "Dit ce que le produit fait pour toi.", "ex": "It lets you train alone.", "c": "#7c3aed"},
        {"name": "📣 CALL TO ACTION", "rule": "Tells the listener what to do next.", "fr": "Dit à la personne qui écoute ce qu'elle doit faire ensuite.", "ex": "Try it this week!", "c": "#E8573C"}
    ],
    "items": [
        S("Have you ever lost your ball in the neighbor's yard?", 0,
          "A question about a problem everybody knows. No product yet → HOOK.",
          "As-tu déjà perdu ton ballon dans le jardin du voisin ?",
          "Une question sur un problème que tout le monde connaît. Pas encore de produit → ACCROCHE."),
        S("Imagine a practice with no time wasted running after the ball.", 0,
          "“Imagine…” puts a picture in your head before the product arrives → HOOK.",
          "Imagine un entraînement où l'on ne perd pas de temps à courir après le ballon.",
          "« Imagine… » met une image dans ta tête avant l'arrivée du produit → ACCROCHE."),
        S("Here is a problem that every player knows: the ball rolls into the street.", 0,
          "She names the problem first. The solution comes later → HOOK.",
          "Voici un problème que tous les joueurs connaissent : le ballon roule dans la rue.",
          "Elle nomme d'abord le problème. La solution vient après → ACCROCHE."),
        S("What if a ball could find its way back to your feet?", 0,
          "A surprising question that makes you curious → HOOK.",
          "Et si un ballon pouvait retrouver tout seul le chemin de tes pieds ?",
          "Une question surprenante qui rend curieux → ACCROCHE."),
        S("The Boomerang Ball lets you practice alone for hours.", 1,
          "What the product does for you: lets you + base verb → BENEFIT.",
          "Le Boomerang Ball te permet de t'entraîner seul pendant des heures.",
          "Ce que le produit fait pour toi : lets you + verbe de base → AVANTAGE."),
        S("It is made of recycled rubber, so it is good for the planet.", 1,
          "A feature and why it is good → BENEFIT.",
          "Il est fabriqué en caoutchouc recyclé, donc il est bon pour la planète.",
          "Une caractéristique et pourquoi elle est utile → AVANTAGE."),
        S("It helps goalkeepers train without a partner.", 1,
          "It helps + person + base verb: what it does for goalkeepers → BENEFIT.",
          "Il aide les gardiens à s'entraîner sans partenaire.",
          "It helps + personne + verbe de base : ce qu'il apporte aux gardiens → AVANTAGE."),
        S("It is cheaper than three normal balls, and it lasts longer.", 1,
          "Two reasons to like the product: price and quality → BENEFIT.",
          "Il coûte moins cher que trois ballons normaux, et il dure plus longtemps.",
          "Deux raisons d'aimer le produit : le prix et la qualité → AVANTAGE."),
        S("Try it for one week with your team.", 2,
          "An imperative: she tells the listener what to do → CALL TO ACTION.",
          "Essayez-le pendant une semaine avec votre équipe.",
          "Un impératif : elle dit à la personne qui écoute ce qu'elle doit faire → APPEL À L'ACTION."),
        S("So, what are you waiting for? Order yours before the next match!", 2,
          "The question pushes the listener to act, and “Order” is an imperative → CALL TO ACTION.",
          "Alors, qu'attendez-vous ? Commandez le vôtre avant le prochain match !",
          "La question pousse à agir, et « Order » est un impératif → APPEL À L'ACTION."),
        S("Invest in my idea, and let's change soccer practice together.", 2,
          "She asks the investors to do something → CALL TO ACTION.",
          "Investissez dans mon idée, et changeons l'entraînement de foot ensemble.",
          "Elle demande aux investisseurs de faire quelque chose → APPEL À L'ACTION."),
        S("Vote for the Boomerang Ball, and tell your friends about it.", 2,
          "Two imperatives for the audience: vote and tell → CALL TO ACTION.",
          "Votez pour le Boomerang Ball, et parlez-en à vos amis.",
          "Deux impératifs pour le public : vote et tell → APPEL À L'ACTION.")
    ],
    "hint": "Think about the JOB of the sentence, not its shape: a question can be a hook or a call to action. Attention first → hook. What it does for you → benefit. What to do next → call to action.",
    "hintFr": "Pense au RÔLE de la phrase, pas à sa forme : une question peut être une accroche ou un appel à l'action. D'abord l'attention → accroche. Ce que ça t'apporte → avantage. Ce qu'il faut faire ensuite → appel à l'action.",
    "doneMsg": "🎤 You know the three jobs! Now give Naomi's whole pitch from memory: one hook, two benefits, one call to action.",
    "doneMsgFr": "🎤 Tu connais les trois rôles ! Maintenant, refais toute la présentation de Naomi de mémoire : une accroche, deux avantages, un appel à l'action.",
    "tutor": "He names the bucket, you tap it, then he reads the sentence like a seller. This sort is about meaning: two of the hooks are questions and one call to action is a question too, so the question mark is no help. Point out the grammar inside the benefits (lets you practice, helps goalkeepers train, is made of, cheaper than) and the imperatives in the calls to action. Naomi, the Boomerang Ball and the show “The Idea Arena” are invented. The cards come in random order; at the end he rebuilds her pitch out loud."
})

# 6 ---------------------------------------------------------------- builder
slides.append({
    "type": "builder", "min": 5,
    "title": "🧩 Sentence Builder: Pitch Edition",
    "sub": "Tap the words in the right order. Then say it like you want a YES!",
    "subFr": "Touche les mots dans le bon ordre. Puis dis-le comme si tu voulais un OUI !",
    "rounds": [
        R("🎣", "Hook: you — ever — lose — a ball — in the street?", "Accroche : tu — déjà — perdre — un ballon — dans la rue ?",
          "Have you ever lost a ball in the street?", "As-tu déjà perdu un ballon dans la rue ?"),
        R("⚽", "This ball — let — you — practice — without a partner", "Ce ballon — permettre — toi — s'entraîner — sans partenaire",
          "This ball lets you practice without a partner.", "Ce ballon te permet de t'entraîner sans partenaire."),
        R("🌱", "It — help — young players — improve — their first touch", "Il — aider — les jeunes joueurs — améliorer — leur premier contrôle",
          "It helps young players improve their first touch.", "Il aide les jeunes joueurs à améliorer leur premier contrôle."),
        R("🌧️", "It — perfect for — train — on rainy days", "Il — parfait pour — s'entraîner — les jours de pluie",
          "It is perfect for training on rainy days.", "Il est parfait pour s'entraîner les jours de pluie."),
        R("🤔", "You might think — expensive — but — it is not", "Vous pensez peut-être — cher — mais — ce n'est pas le cas",
          "You might think it is expensive, but it is not.", "Vous pensez peut-être qu'il est cher, mais ce n'est pas le cas."),
        R("📣", "Call to action: try it — this week — and — tell — all your friends", "Appel à l'action : l'essayer — cette semaine — et — en parler — à tous tes amis",
          "Try it this week, and tell all your friends.", "Essaie-le cette semaine, et parles-en à tous tes amis.")
    ],
    "tutor": "First try = 2 ⭐. The six sentences in order ARE a pitch: hook, benefit, benefit, benefit, doubt, call to action. When all six are done, he says them in a row from memory. Patterns to point at: lets you + base verb (no “to”); helps players improve; perfect for + -ing; You might think…, but… “First touch” = le premier contrôle (de balle)."
})

# 7 ---------------------------------------------------------------- mcq
slides.append({
    "type": "mcq", "min": 5,
    "title": "🛠️ Fix the Mistake!",
    "sub": MCQ_SUB, "subFr": MCQ_SUBFR,
    "items": [
        Q("⚽", "You explain what the ball does. Which sentence is correct?",
          ["It lets you to play at night.", "It lets you play at night.", "It lets you playing at night."], 1,
          "let + person + base verb: lets you play.",
          {0: "No “to” after “let”: lets you play.", 2: "After “lets you,” use the base verb, not -ing."},
          "Tu expliques ce que fait le ballon. Quelle phrase est correcte ?",
          "Il te permet de jouer la nuit. — let + personne + verbe de base : lets you play."),
        Q("🌙", "How do you say « Ça permet de jouer la nuit »?",
          ["It allows you to play at night.", "It permits to play at night.", "It allows to play at night."], 0,
          "allow + person + to + verb. English needs the person: allows YOU to play.",
          {1: "French trap! English needs a person: it allows you to play.", 2: "Who can play? Add the person: allows you to play."},
          "Comment dit-on « Ça permet de jouer la nuit » ?",
          "Ça permet de jouer la nuit. — allow + personne + to + verbe. L'anglais a besoin de la personne : allows YOU to play."),
        Q("🌧️", "Which sentence is correct?",
          ["It is perfect for train indoors.", "It is perfect for to train indoors.", "It is perfect for training indoors."], 2,
          "After a preposition (for), the verb takes -ing: for training.",
          {0: "After “for,” the verb needs -ing: for training.", 1: "Never “for to.” Say: for training."},
          "Quelle phrase est correcte ?",
          "Il est parfait pour s'entraîner à l'intérieur. — Après une préposition (for), le verbe prend -ing : for training."),
        Q("🏷️", "You compare the prices. Which sentence is correct?",
          ["It is cheaper than a normal ball.", "It is more cheap than a normal ball.", "It is cheaper that a normal ball."], 0,
          "Short adjective + -er + THAN: cheaper than.",
          {1: "“Cheap” is short: cheaper, not “more cheap.”", 2: "The comparison word is THAN, with an N."},
          "Tu compares les prix. Quelle phrase est correcte ?",
          "Il est moins cher qu'un ballon normal. — Adjectif court + -er + THAN : cheaper than."),
        Q("📺", "How do you say « J'ai vu une publicité pour ce ballon à la télé »?",
          ["I saw a publicity for this ball on TV.", "I saw an ad for this ball on TV.", "I saw an advertising for this ball on TV."], 1,
          "« Une publicité » = an ad (or a commercial, on TV).",
          {0: "False friend! “Publicity” is the attention something gets. One « publicité » = an ad.", 2: "“Advertising” is the activity in general. One « publicité » = an ad."},
          "Comment dit-on « J'ai vu une publicité pour ce ballon à la télé » ?",
          "J'ai vu une publicité pour ce ballon à la télé. — « Une publicité » = an ad (ou a commercial, à la télé)."),
        Q("😉", "How do you say « Vous ne le regretterez pas »?",
          ["You will not regret.", "You won't regret of it.", "You won't regret it."], 2,
          "“Regret” needs an object, with no preposition: regret it.",
          {0: "Regret what? Add the object: regret it.", 1: "No “of”: regret it."},
          "Comment dit-on « Vous ne le regretterez pas » ?",
          "Vous ne le regretterez pas. — « Regret » a besoin d'un complément, sans préposition : regret it."),
        Q("💡", "How do you say « Je vous propose une nouvelle idée »?",
          ["I propose you a new idea.", "I have a new idea for you.", "I propose you to a new idea."], 1,
          "English doesn't say “propose you something.” Say: I have an idea for you.",
          {0: "French trap (« je vous propose »). Say: I have a new idea for you.", 2: "Not “propose you to.” Say: I have a new idea for you."},
          "Comment dit-on « Je vous propose une nouvelle idée » ?",
          "Je vous propose une nouvelle idée. — L'anglais ne dit pas « propose you something ». Dis : I have an idea for you.")
    ],
    "tutor": "Ask him to say the correct sentence out loud, then make a new one with the same rule about HIS product. Questions 1 to 3 are the three benefit patterns of the day side by side: lets you play · allows you to play · perfect for playing. Question 4 recycles the comparative."
})

# 8 ---------------------------------------------------------------- tot
slides.append({
    "type": "tot", "min": 4,
    "title": "⚖️ Would You Rather? Pitch Edition",
    "sub": "Pick one — then SELL your choice to Jonathan in three steps!",
    "subFr": "Choisis — puis VENDS ton choix à Jonathan en trois étapes !",
    "frame": "I'd pick… Firstly, it lets me… What's more,… You might think…, however…",
    "frameFr": "Je choisirais… Premièrement, ça me permet de… De plus,… Tu penses peut-être que…, cependant…",
    "items": [
        T(["📺", "Pitch your idea to five investors on TV", "Présenter ton idée à cinq investisseurs à la télé"],
          ["🏫", "Pitch your idea to your whole school in the gym", "Présenter ton idée à tout ton collège dans le gymnase"]),
        T(["⚽", "Invent a product that helps soccer players", "Inventer un produit qui aide les footballeurs"],
          ["🎒", "Invent a product that helps students", "Inventer un produit qui aide les élèves"]),
        T(["🙈", "A great product with a terrible name", "Un super produit avec un nom horrible"],
          ["🎵", "A normal product with the catchiest name ever", "Un produit ordinaire avec le nom le plus accrocheur du monde"]),
        T(["🥱", "Sell a boring product that makes a big profit", "Vendre un produit ennuyeux qui rapporte un gros bénéfice"],
          ["😍", "Sell a product you love that makes almost no profit", "Vendre un produit que tu adores et qui ne rapporte presque aucun bénéfice"]),
        T(["🧠", "Be the inventor who has the ideas", "Être l'inventeur qui a les idées"],
          ["🗣️", "Be the seller who pitches them", "Être le vendeur qui les présente"]),
        T(["🎬", "Be the star of a funny TV ad", "Être la vedette d'une publicité drôle à la télé"],
          ["✍️", "Write a slogan that everybody remembers", "Écrire un slogan dont tout le monde se souvient"])
    ],
    "tutor": "Three steps out loud, and Lesson 28's signposts carry them: Firstly + “it lets me…” · What's more + a second benefit · “You might think…, however…” (he answers your doubt before you say it). Then you sell the other choice the same way, and he says which pitch was stronger and why."
})

# 9 ---------------------------------------------------------------- tos
slides.append({
    "type": "tos", "min": 3,
    "title": "💼 True or Silly? Brands and Bright Ideas",
    "sub": "Real fact — or a pitch that's too good to be true?",
    "subFr": "Vrai — ou une présentation trop belle pour être vraie ?",
    "items": [
        F("🇯🇵", "The TV show where people pitch their ideas to rich investors was first made in Japan.",
          "L'émission de télé où des gens présentent leurs idées à de riches investisseurs a d'abord été créée au Japon.", True,
          "It started in Japan in 2001. Later, other countries made their own versions: “Shark Tank” in the U.S., « Qui veut être mon associé ? » in France.",
          "Elle a débuté au Japon en 2001. Plus tard, d'autres pays ont créé leur propre version : « Shark Tank » aux États-Unis, « Qui veut être mon associé ? » en France."),
        F("👟", "Nike's slogan “Just Do It” is more than 100 years old.",
          "Le slogan de Nike « Just Do It » a plus de 100 ans.", False,
          "Nike first used it in an ad in 1988.",
          "Nike l'a utilisé pour la première fois dans une publicité en 1988."),
        F("🛗", "An “elevator pitch” is a pitch short enough to give during an elevator ride.",
          "Un « elevator pitch » est une présentation assez courte pour être faite pendant un trajet en ascenseur.", True,
          "That means about a minute or less — exactly your challenge today!",
          "Ça veut dire environ une minute ou moins — exactement ton défi d'aujourd'hui !"),
        F("🎧", "Modern earmuffs were invented by a teenager.",
          "Les cache-oreilles modernes ont été inventés par un adolescent.", True,
          "Chester Greenwood, from Maine, had the idea in 1873, at about fifteen, because his ears got cold when he went ice skating. He got a patent for his design in 1877.",
          "Chester Greenwood, du Maine, a eu l'idée en 1873, vers quinze ans, parce qu'il avait froid aux oreilles quand il faisait du patin à glace. Il a obtenu un brevet pour son modèle en 1877."),
        F("📺", "The first TV commercial in the United States was for a soccer ball.",
          "La première publicité télévisée aux États-Unis était pour un ballon de foot.", False,
          "It was for a watch company, Bulova, in 1941. The short ad was shown just before a baseball game.",
          "Elle était pour une marque de montres, Bulova, en 1941. Cette courte publicité est passée juste avant un match de baseball."),
        F("🍽️", "The Michelin Guide, famous for its restaurant stars, was created by a tire company.",
          "Le Guide Michelin, célèbre pour ses étoiles de restaurants, a été créé par un fabricant de pneus.", True,
          "The Michelin brothers started it in France in 1900, so that drivers would travel more — and use more tires!",
          "Les frères Michelin l'ont lancé en France en 1900, pour que les automobilistes voyagent davantage — et usent plus de pneus !"),
        F("🧱", "LEGO is an American brand.",
          "LEGO est une marque américaine.", False,
          "LEGO comes from Denmark. The name comes from the Danish words “leg godt,” which mean “play well.”",
          "LEGO vient du Danemark. Le nom vient des mots danois « leg godt », qui veulent dire « joue bien »."),
        F("👟", "Adidas and Puma were started by two brothers.",
          "Adidas et Puma ont été créées par deux frères.", True,
          "Adolf and Rudolf Dassler, from the same small town in Germany. They had an argument, and each one started his own brand!",
          "Adolf et Rudolf Dassler, de la même petite ville d'Allemagne. Ils se sont disputés, et chacun a créé sa propre marque !")
    ],
    "done": "💼 You know your brands!",
    "doneFr": "💼 Tu connais tes marques !",
    "tutor": "After each card, one pitch question: “Is that a good slogan? Why?” / “Would you buy it?” The last card uses “an argument” in its other meaning, a fight with words (Lesson 28). The Michelin card recycles the passive from Lesson 21 (was created by); patent comes back from Lesson 21 too."
})

# 10 ---------------------------------------------------------------- plan
slides.append({
    "type": "plan", "min": 4,
    "title": "🚀 Pitch Lab: The Pocket Coach",
    "sub": "Choose one for each part and read the pitch. Then pitch YOUR OWN product with the same four moves!",
    "subFr": "Choisis une option par partie et lis la présentation. Ensuite, présente TON PROPRE produit avec les quatre mêmes étapes !",
    "parts": [
        P("🎣", "The hook", "L'accroche", "Have you ever", "As-tu déjà",
          [["🏠", "wanted to train like a pro at home?", "voulu t'entraîner comme un pro à la maison ?"],
           ["🌧️", "missed practice because of the rain?", "raté l'entraînement à cause de la pluie ?"],
           ["😴", "practiced alone and gotten bored?", "trouvé le temps long en t'entraînant tout seul ?"],
           ["🧑‍🏫", "wished your coach could come home with you?", "rêvé que ton entraîneur rentre à la maison avec toi ?"]]),
        P("💪", "Benefit one", "Premier avantage", "That's why I created the Pocket Coach. It lets you", "C'est pour ça que j'ai créé le Pocket Coach. Il te permet de",
          [["⏱️", "train in your room for ten minutes a day.", "t'entraîner dans ta chambre dix minutes par jour."],
           ["✨", "learn a new trick every week.", "apprendre un nouveau geste technique chaque semaine."],
           ["📈", "see your progress after every practice.", "voir tes progrès après chaque entraînement."],
           ["🎯", "work on your weakest skill.", "travailler ton point le plus faible."]]),
        P("➕", "Benefit two", "Deuxième avantage", "What's more, it is", "De plus, il est",
          [["🏷️", "cheaper than a pair of cleats.", "moins cher qu'une paire de crampons."],
           ["👶", "so easy that a six-year-old can use it.", "si simple qu'un enfant de six ans peut l'utiliser."],
           ["🌧️", "perfect for training on rainy days.", "parfait pour s'entraîner les jours de pluie."],
           ["🤏", "small enough to fit in your pocket.", "assez petit pour tenir dans ta poche."]]),
        P("📣", "Call to action", "L'appel à l'action", "So", "Alors",
          [["😉", "try it for one week, and you won't regret it.", "essaie-le pendant une semaine, et tu ne le regretteras pas."],
           ["🤝", "invest in my idea, and let's build the brand together.", "investis dans mon idée, et construisons la marque ensemble."],
           ["🛒", "tell your friends, and become my first customers.", "parles-en à tes amis, et devenez mes premiers clients."],
           ["⏳", "don't wait: this deal ends tonight!", "n'attends pas : cette offre se termine ce soir !"]])
    ],
    "tutor": "The Pocket Coach is an invented product (he decides what it is: an app, a little robot, a watch…). He reads the pitch once, then the real work: he invents HIS OWN product, gives it a name, and pitches it with the same four moves, without reading. Help with vocabulary only. If he has no idea, offer three starting points: something for soccer, something for school, something for his room. This product is the one he pitches against the clock on slide 12."
})

# 11 ---------------------------------------------------------------- ttl
slides.append({
    "type": "ttl", "min": 4,
    "title": "😎 Two Truths and a Lie",
    "sub": "Practice round first — find Naomi's lie! Use what you learned today.",
    "subFr": "D'abord un entraînement — trouve le mensonge de Naomi ! Utilise ce que tu as appris aujourd'hui.",
    "example": {
        "who": "Naomi, 12, from Sacramento",
        "lines": ["I pitched my idea to my class, and I made eye contact with the audience.",
                  "My product is a reusable snack box, and my first customer was my neighbor.",
                  "My slogan is very catchy: nobody can remember it."],
        "lie": 2,
        "why": "“Catchy” means easy to remember. If nobody can remember her slogan, it isn't catchy — that's the lie!",
        "linesFr": ["J'ai présenté mon idée à ma classe, et j'ai regardé le public dans les yeux.",
                    "Mon produit est une boîte à goûter réutilisable, et mon premier client était mon voisin.",
                    "Mon slogan est très accrocheur : personne n'arrive à s'en souvenir."],
        "whyFr": "« Catchy » veut dire facile à retenir. Si personne n'arrive à se souvenir de son slogan, il n'est pas accrocheur — voilà le mensonge !"},
    "turn": "Your turn! Tell Jonathan about 3 times you tried to get a YES (2 true, 1 lie): “I asked… for… I said that…”",
    "turnFr": "À toi ! Raconte à Jonathan 3 fois où tu as essayé d'obtenir un OUI (2 vraies, 1 fausse) : « I asked… for… I said that… »",
    "tutor": "Three little stories of persuasion in the past: a later bedtime, a new game, a place on the team, a second dessert… For each one, ask: “What was your best argument? Did you get a yes?” Guess, then tap the right button. Swap and give him three of yours. Reusable comes back from Lesson 16."
})

# 12 ---------------------------------------------------------------- talk
slides.append({
    "type": "talk", "min": 3,
    "title": "🎤 The One-Minute Pitch",
    "sub": "Jonathan is the investor and starts a timer. Pitch your own product for one full minute. Line 6 is your stretch. Can you check all six?",
    "subFr": "Jonathan est l'investisseur et lance un chrono. Présente ton propre produit pendant une minute entière. La ligne 6 est ton défi. Peux-tu tout cocher ?",
    "items": [
        ["Start with a hook: “Have you ever…?” or “Imagine…”", "Commence par une accroche : « Have you ever…? » ou « Imagine… »"],
        ["Name your product and say what it is: “That's why I created…”", "Nomme ton produit et dis ce que c'est : « That's why I created… »"],
        ["Give two benefits: “It lets you…” and “What's more, it helps you…”", "Donne deux avantages : « It lets you… » et « What's more, it helps you… »"],
        ["Answer a doubt: “You might think…, however…”", "Réponds à un doute : « You might think…, however… »"],
        ["End with a call to action and a catchy slogan.", "Termine par un appel à l'action et un slogan accrocheur."],
        ["⭐ Stretch: keep talking for the FULL minute — no long silence, and look at the camera!", "⭐ Défi : parle pendant la minute ENTIÈRE — pas de long silence, et regarde la caméra !"]
    ],
    "tutor": "Use a real timer (your phone) and say “Go!” Tap each line when he does it (+1 ⭐); tap line 6 only if he fills the minute. Do not feed him lines: if he stops, hold up your fingers for the move he is on. The stretch is the longest turn of the course so far: sixty seconds that he leads from the first word to the last. Then be a tough investor and ask two questions (“How much does it cost?” “Who is going to buy it?”) before you say “It's a deal!” If there is time, he pitches again and tries to beat his first version. Note 2–3 mistakes (watch for “lets you to,” “for train,” “a publicity”) and fix them at the end."
})

# 13 ---------------------------------------------------------------- victory
slides.append({
    "type": "victory", "min": 1,
    "title": "🏆 It's a Deal, Hugo!",
    "sub": "One minute, one idea, and a big YES from the investor!",
    "subFr": "Une minute, une idée et un grand OUI de l'investisseur !",
    "tiers": TIERS,
    "msg": "See you next week! Next time is our grand finale: the Press Conference — you're the star, and the reporters have a lot of questions!",
    "msgFr": "À la semaine prochaine ! La prochaine fois, c'est notre grande finale : la conférence de presse — c'est toi la star, et les journalistes ont beaucoup de questions !",
    "tutor": "Second lesson of Stage 3 (persuade). Next lesson is the finale of the course: The Press Conference. He will be the captain of a team that has just won a cup and will answer reporters' questions at length; the questions review the whole year. Before he leaves, ask for his slogan one last time."
})

if __name__ == '__main__':
    write_lesson(29, "Pitch It", 'Hugo_Lesson29_PitchIt.html', slides)
