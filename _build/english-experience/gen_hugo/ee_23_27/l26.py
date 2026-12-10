# Hugo, Lesson 26 — Build Your Own Club (Fri Apr 23, 2027)
# Grammar: going to (plans) + persuading language (You should..., Why don't you...?, How about ...ing?,
# Imagine ...ing, Trust me, we want you to...). Stage 2.
# Every club Hugo builds is INVENTED (Turbo Turtles, Galaxy Goats FC, Midnight Otters, Thunder Baguette United).
# The True-or-Silly facts are founding facts of real clubs (1857-1970): no results, nothing recent.
# Recycles Lesson 25 (will / might / won't) and Lesson 24 (must / might / can't be) in the warm-up.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append(slide(
    "intro",
    title="🏟️ Build Your Own Club 📣",
    sub="You're the president! Invent your club, make your plans — and convince everyone to join.",
    subFr="C'est toi le président ! Invente ton club, fais tes projets — et convaincs tout le monde de s'inscrire.",
    emojis="🏟️👕🦔📣🤝",
    goal="I can present my own club with “going to” and convince people to join it with “You should…,” “Why don't you…?” and “Trust me…”",
    goalFr="Je peux présenter mon propre club avec « going to » et convaincre les gens de s'y inscrire avec « You should… », « Why don't you…? » et « Trust me… »",
    how=[STAR,
         ["📣 Plan it, then sell it: going to… You should…", "Prévois, puis convaincs : going to… You should…"],
         ["😎 Fool Jonathan with a fake plan", "Piège Jonathan avec un faux projet"]],
    tutor="Lesson 26, Stage 2 (narrate and imagine). Stage 2 sentence target: three or more linked sentences; today they are a plan, a reason, and a sentence that persuades. Stretch sentence (slide 12, line 5): You should… because we're going to…, and if you sign up today, you'll…, so why don't you…? Grammar: “going to” for plans was in Lessons 5 and 17. New today is the persuading language and the verb form after each phrase: Let's / You should / Why don't you + verb; How about / Imagine / enjoy + verb-ing; want you / would like you / don't forget + to + verb; plus “Trust me,” and “convince someone to.” French traps: « je vais créer » is not “I go to create”; « je te propose de » is not “I propose you to”; « assister à » = watch; « s'inscrire » = sign up; « gagner un match » = win a game. The club is INVENTED on purpose: keep real clubs' results out of it. Recycling: the warm-up brings back Lesson 24 (deductions) and Lesson 25 (predictions)."
))

# 2 ---------------------------------------------------------------- chat (recycles Lessons 24 and 25)
slides.append(slide(
    "chat",
    title="💬 Warm-Up Chat",
    sub=CHAT_SUB, subFr=CHAT_SUBFR,
    items=[
        C("Hi Hugo! Look at today's title. What might we do today? What can't this lesson be about?",
          "Salut Hugo ! Regarde le titre du jour. Qu'allons-nous peut-être faire aujourd'hui ? De quoi cette leçon ne peut-elle pas parler ?",
          ["We might… or we could…", "On va peut-être… ou on pourrait…"],
          ["It can't be about… because… So it must be about…", "Ça ne peut pas parler de… parce que… Donc ça doit parler de…"]),
        C("Prediction time: what will soccer clubs be like in fifty years? What probably won't change?",
          "L'heure des prédictions : comment seront les clubs de foot dans cinquante ans ? Qu'est-ce qui ne changera probablement pas ?",
          ["Clubs will probably… because…", "Les clubs… probablement… parce que…"],
          ["Fans definitely won't… They might…", "C'est sûr, les supporters ne… pas… Ils… peut-être…"]),
        C("Are you in a club or on a team right now, or were you before? What do you like about it?",
          "Es-tu dans un club ou dans une équipe en ce moment, ou l'as-tu été avant ? Qu'est-ce qui te plaît ?",
          ["I'm in… / I was in… I like it because…", "Je suis dans… / J'étais dans… Ça me plaît parce que…"],
          ["I'm not in a club right now, but I'd like to join…", "Je ne suis pas dans un club en ce moment, mais j'aimerais m'inscrire à…"]),
        C("What is the last thing somebody convinced you to do? How did they do it?",
          "Quelle est la dernière chose que quelqu'un t'a convaincu de faire ? Comment s'y est-il pris ?",
          ["… convinced me to… He / She said…", "… m'a convaincu de… Il / Elle a dit…"],
          ["At first, I didn't want to, but then…", "Au début, je ne voulais pas, mais ensuite…"])
    ],
    tutor="Recycling. Question 1 brings back Lesson 24: might / could / can't be / must be about the title. Question 2 brings back Lesson 25: will probably, definitely won't, might, with a reason. Questions 3 and 4 lead into today; he tells the answer to question 4 as a short story in the past (Lesson 22). After each answer, point to “Ask me back!”"
))

# 3 ---------------------------------------------------------------- vocab
slides.append(slide(
    "vocab",
    title="👕 Club Vocabulary",
    sub="Tap to flip. Read the example like a club president, then make your own sentence!",
    subFr="Touche pour retourner. Lis l'exemple comme un président de club, puis fais ta propre phrase !",
    items=[
        V("🤝", "join", "Why don't you join our club? We need a goalkeeper.", "rejoindre, entrer dans (un club)"),
        V("✍️", "sign up", "I'm going to sign up for the summer tournament.", "s'inscrire"),
        V("🪪", "member", "Our club is going to have fifty members by June.", "un membre"),
        V("🏃", "tryout", "The tryouts are on Saturday: you should come!", "un essai, une journée de détection"),
        V("🧲", "recruit", "We're going to recruit ten new players before summer.", "recruter ; une recrue"),
        V("👕", "jersey", "We're going to play in green and gold jerseys.", "un maillot"),
        V("🦔", "mascot", "Our mascot is going to be a hedgehog with a cape.", "une mascotte"),
        V("📣", "motto", "Our motto is going to be “Never give up.”", "une devise"),
        V("🎨", "logo", "A good logo is simple: imagine seeing it on every jersey.", "un logo"),
        V("💼", "sponsor", "We're going to look for a sponsor to pay for the balls.", "un sponsor"),
        V("💶", "fee", "There is no fee for the first month, so why don't you try?", "une cotisation, des frais"),
        V("💬", "convince", "Give me one minute, and I'm going to convince you.", "convaincre")
    ],
    tutor="Have him sort the cards out loud: which examples are PLANS (going to) and which ones PERSUADE (Why don't you…? You should… Trust me… imagine …ing)? Word notes: you join a club (no preposition), but you sign up FOR a team or a tournament; a tryout is the day a club tests new players; “recruit” is a verb (to bring in new members) and a noun (a new recruit); “jersey” is the American word for a team shirt; “fee” = the money you pay to be a member."
))

# 4 ---------------------------------------------------------------- wheel
slides.append(slide(
    "wheel",
    title="🎡 Spin the President's Wheel!",
    sub="Spin, then answer with at least THREE linked sentences: your plan, your reason, and one sentence to convince Jonathan!",
    subFr="Fais tourner, puis réponds avec au moins TROIS phrases reliées : ton projet, ta raison, et une phrase pour convaincre Jonathan !",
    hub="🏟️",
    items=[
        W("🏷️", "You're the president of a brand-new club. What are you going to call it, and why?",
          "I'm going to call it… because… People are going to…",
          "Tu es le président d'un tout nouveau club. Comment vas-tu l'appeler, et pourquoi ?"),
        W("🎨", "What colors is your team going to wear? Convince me they're the best colors.",
          "We're going to wear… because… Trust me, they're going to look…",
          "Quelles couleurs ton équipe va-t-elle porter ? Convaincs-moi que ce sont les meilleures."),
        W("🦔", "Which animal is going to be your mascot? Why are fans going to love it?",
          "Our mascot is going to be… because… Fans are going to…",
          "Quel animal sera ta mascotte ? Pourquoi les supporters vont-ils l'adorer ?"),
        W("🏟️", "Where is your club going to play its home games? Describe the place.",
          "We're going to play at… It's going to have… You should see…",
          "Où ton club va-t-il jouer ses matchs à domicile ? Décris l'endroit."),
        W("⭐", "A great player wants to join another club. What are you going to say to recruit him?",
          "I'm going to tell him: “You should… because… If you join us, you'll…”",
          "Un super joueur veut s'inscrire dans un autre club. Que vas-tu lui dire pour le recruter ?"),
        W("💵", "Your club has only 100 dollars. What are you going to buy first, and what isn't important?",
          "First, I'm going to buy… because… I'm not going to buy…",
          "Ton club n'a que 100 dollars. Que vas-tu acheter en premier, et qu'est-ce qui n'est pas important ?"),
        W("🎟️", "Convince Jonathan to buy a ticket for your first match. Give him three reasons.",
          "You should come because… Imagine …ing… Trust me, you're going to…",
          "Convaincs Jonathan d'acheter un billet pour ton premier match. Donne-lui trois raisons."),
        W("🚫", "What is one thing your players are never going to do? Why not?",
          "My players are never going to… because… Instead, they're going to…",
          "Quelle est la chose que tes joueurs ne feront jamais ? Pourquoi ?"),
        W("🤝", "Is your club going to be only for the best players, or for everybody? Defend your choice.",
          "My club is going to be for… because… I'm not going to…",
          "Ton club sera-t-il réservé aux meilleurs joueurs, ou ouvert à tout le monde ? Défends ton choix."),
        W("📣", "What is going to be your club's motto? Explain what it means.",
          "Our motto is going to be “…” It means that… So we're going to…",
          "Quelle sera la devise de ton club ? Explique ce qu'elle veut dire."),
        W("🚗", "Convince someone at home to drive you to practice three times a week.",
          "Why don't you…? If you drive me, I'll… I promise I'm going to…",
          "Convaincs quelqu'un à la maison de t'emmener à l'entraînement trois fois par semaine."),
        W("🎂", "What special event is your club going to organize for its first birthday?",
          "We're going to organize… Everybody is going to… You should come because…",
          "Quel événement spécial ton club va-t-il organiser pour son premier anniversaire ?")
    ],
    tutor="Three linked sentences, counted on your fingers: the plan (going to), the reason (because), and the push (You should… / Trust me… / Why don't you…?). Play a hard customer: “I'm not sure… Why should I?” so he has to find one more argument. The club is his invention: there are no wrong answers, only weak arguments. Listen for “I go to” (wrong) and “I'm going to” (right)."
))

# 5 ---------------------------------------------------------------- sort
slides.append(slide(
    "sort",
    title="🧠 Join, Joining, or To Join?",
    sub="A good argument needs good grammar! Look at the verb in ( ): which form goes in the blank? Then say the full sentence. Is it a plan, an invitation, or a promise?",
    subFr="Un bon argument a besoin d'une bonne grammaire ! Regarde le verbe entre ( ) : quelle forme va dans le trou ? Puis dis la phrase complète. Est-ce un projet, une invitation ou une promesse ?",
    how="Read the words just before the blank, say the sentence in your head, and listen: join, joining, or to join?",
    howFr="Lis les mots juste avant le trou, dis la phrase dans ta tête, et écoute : join, joining ou to join ?",
    buckets=[
        {"name": "🟢 VERB — join", "rule": "The simple verb, with nothing in front.", "fr": "Le verbe simple, sans rien devant.", "ex": "You can join today.", "c": "#0F8B8D"},
        {"name": "🟣 VERB + ING — joining", "rule": "The verb with -ing.", "fr": "Le verbe avec -ing.", "ex": "Thanks for joining.", "c": "#7c3aed"},
        {"name": "🟠 TO + VERB — to join", "rule": "“To” and the verb.", "fr": "« To » et le verbe.", "ex": "I'd like to join.", "c": "#E8573C"}
    ],
    items=[
        S("If you join us, you'll ___ (play) in every match.", 0,
          "After will ('ll): the simple verb → you'll PLAY.",
          "Si tu nous rejoins, tu ___ (jouer) à tous les matchs.",
          "Après will ('ll) : le verbe simple → you'll PLAY."),
        S("Why don't you ___ (come) to our first practice on Saturday?", 0,
          "After “Why don't you…?”: the simple verb → COME.",
          "Et si tu ___ (venir) à notre premier entraînement samedi ?",
          "Après « Why don't you…? » : le verbe simple → COME."),
        S("We're looking forward to ___ (meet) you on Saturday.", 1,
          "Here “to” is a preposition (looking forward to + something), so: verb + -ing → MEETING.",
          "Nous avons hâte de te ___ (rencontrer) samedi.",
          "Ici, « to » est une préposition (looking forward to + quelque chose), donc : verbe + -ing → MEETING."),
        S("Let's ___ (choose) the team colors together.", 0,
          "After let's: the simple verb → CHOOSE.",
          "___ (choisir) ensemble les couleurs de l'équipe.",
          "Après let's : le verbe simple → CHOOSE."),
        S("How about ___ (join) a club where everybody plays?", 1,
          "After “How about…?”: verb + -ing → JOINING.",
          "Et si tu ___ (s'inscrire) dans un club où tout le monde joue ?",
          "Après « How about…? » : verbe + -ing → JOINING."),
        S("Imagine ___ (score) the first goal in our new stadium.", 1,
          "After imagine: verb + -ing → SCORING.",
          "Imagine-toi en train de ___ (marquer) le premier but dans notre nouveau stade.",
          "Après imagine : verbe + -ing → SCORING."),
        S("You're going to enjoy ___ (train) with our coach: she's funny and fair.", 1,
          "After enjoy: verb + -ing → TRAINING.",
          "Tu vas adorer ___ (s'entraîner) avec notre coach : elle est drôle et juste.",
          "Après enjoy : verbe + -ing → TRAINING."),
        S("We're thinking about ___ (open) a snack bar next to the field.", 1,
          "After a preposition (about): verb + -ing → OPENING.",
          "Nous envisageons d'___ (ouvrir) une buvette à côté du terrain.",
          "Après une préposition (about) : verbe + -ing → OPENING."),
        S("We want every kid in town ___ (feel) welcome.", 2,
          "want + someone + to + verb → TO FEEL. Never “want that.”",
          "Nous voulons que tous les enfants de la ville ___ (se sentir) les bienvenus.",
          "want + quelqu'un + to + verbe → TO FEEL. Jamais « want that »."),
        S("We would like you ___ (be) our first goalkeeper.", 2,
          "would like + someone + to + verb → TO BE.",
          "Nous aimerions que tu ___ (être) notre premier gardien.",
          "would like + quelqu'un + to + verbe → TO BE."),
        S("Our coach will help you ___ (become) a better player.", 0,
          "After help + someone: the simple verb → BECOME.",
          "Notre coach t'aidera à ___ (devenir) un meilleur joueur.",
          "Après help + quelqu'un : le verbe simple → BECOME."),
        S("Don't forget ___ (bring) a friend on Saturday!", 2,
          "After “don't forget”: to + verb → TO BRING.",
          "N'oublie pas d'___ (amener) un ami samedi !",
          "Après « don't forget » : to + verbe → TO BRING.")
    ],
    hint="Say it out loud both ways and listen. After a modal, let's, why don't you or help you → the simple verb. After a preposition or enjoy / imagine → -ing. After want / would like / forget → to + verb.",
    hintFr="Dis-la à voix haute des deux façons et écoute. Après un modal, let's, why don't you ou help you → le verbe simple. Après une préposition ou enjoy / imagine → -ing. Après want / would like / forget → to + verbe.",
    doneMsg="📣 Your grammar is ready! Now use three of these to convince Jonathan: Why don't you…? How about …ing? We want you to…",
    doneMsgFr="📣 Ta grammaire est prête ! Maintenant, utilise trois de ces formules pour convaincre Jonathan : Why don't you…? How about …ing? We want you to…",
    tutor="He names the bucket, you tap it, then he says the whole sentence and the job it does (a plan, an invitation or a promise): play · come · meeting · choose · joining · scoring · training · opening · to feel · to be · become · to bring (4 simple verbs, 5 with -ing, 3 with to). The buckets show only the three forms, so he has to know (or hear) which form each phrase takes; a general rule comes up as a hint after a mistake. Two cards are there to make him think: “looking forward to meeting” (here “to” is a preposition, so -ing) and “help you become” (no “to” needed). Big French traps: “want that every kid feels” (no: want every kid TO feel), “Why don't you to come,” “How about to join.” At the end, he reuses three of the phrases about his own club."
))

# 6 ---------------------------------------------------------------- builder
slides.append(slide(
    "builder",
    title="🧩 Sentence Builder: Club President",
    sub="Tap the words in the right order. Then say it like a president who wants new members!",
    subFr="Touche les mots dans le bon ordre. Puis dis la phrase comme un président qui veut de nouveaux membres !",
    rounds=[
        R("🏗️", "We — going to — build — a club — for everyone", "Nous — aller — construire — un club — pour tout le monde",
          "We are going to build a club for everyone.", "Nous allons construire un club pour tout le monde."),
        R("💸", "We — not going to — charge — any money — for practice", "Nous — ne pas aller — faire payer — l'entraînement",
          "We aren't going to charge any money for practice.", "Nous n'allons pas faire payer l'entraînement."),
        R("🙋", "Why — not — you — join — our club — this year?", "Pourquoi — ne pas — tu — s'inscrire — notre club — cette année ?",
          "Why don't you join our club this year?", "Pourquoi ne t'inscris-tu pas dans notre club cette année ?"),
        R("📅", "you — going to — play — for us — next season?", "tu — aller — jouer — pour nous — la saison prochaine ?",
          "Are you going to play for us next season?", "Est-ce que tu vas jouer pour nous la saison prochaine ?"),
        R("😍", "Trust me — you — going to — love — this team", "Crois-moi — tu — aller — adorer — cette équipe",
          "Trust me, you are going to love this team.", "Crois-moi, tu vas adorer cette équipe."),
        R("⚽", "You — should — join us — because — every player — gets to play", "Tu — devoir — nous rejoindre — parce que — chaque joueur — avoir du temps de jeu",
          "You should join us because every player gets to play.", "Tu devrais nous rejoindre parce que chaque joueur a du temps de jeu.")
    ],
    tutor="First try = 2 ⭐. Rounds 1, 2 and 4: going to in the positive, the negative and the question. Round 3: Why don't you + verb. Round 5: “Trust me,” + a prediction with going to. Round 6: You should… because… (“gets to play” = has the chance to play). After each one, he says the same thing about HIS club."
))

# 7 ---------------------------------------------------------------- mcq
slides.append(slide(
    "mcq",
    title="🛠️ Fix the Mistake!",
    sub=MCQ_SUB, subFr=MCQ_SUBFR,
    items=[
        Q("🏗️", "How do you say « Je vais créer un club »?",
          ["I go to start a club.", "I'm going start a club.", "I'm going to start a club."], 2,
          "A plan is be + going to + verb: I'm going to start.",
          {0: "« Je vais » + verb is not “I go to.” Say: I'm going to.", 1: "Don't drop the “to”: going to start."},
          "Comment dit-on « Je vais créer un club » ?",
          "Un projet, c'est be + going to + verbe : I'm going to start."),
        Q("🗣️", "How do you say « Je vais te convaincre de venir »?",
          ["I'm going to convince you to come.", "I'm going to convince you of coming.", "I'm going to convince you come."], 0,
          "convince + someone + to + verb.",
          {1: "French trap (« convaincre de »): English says convince you TO come.", 2: "You need “to” before the second verb: to come."},
          "Comment dit-on « Je vais te convaincre de venir » ?",
          "convince + quelqu'un + to + verbe."),
        Q("😍", "How do you say « Tu vas adorer ! »?",
          ["You're going to love!", "You're going to love it!", "You go to love it!"], 1,
          "In English, “love” needs an object: love it, love this club.",
          {0: "English can't stop at “love”: say love it.", 2: "« Tu vas » + verb = you're going to."},
          "Comment dit-on « Tu vas adorer ! » ?",
          "En anglais, « love » a besoin d'un complément : love it, love this club."),
        Q("📅", "How do you say « Je te propose de venir samedi »?",
          ["I propose you to come on Saturday.", "Why don't you come on Saturday?", "I suggest you to come on Saturday."], 1,
          "For a friendly suggestion, English says “Why don't you…?” or “How about …ing?”",
          {0: "French trap (« je te propose de »): English doesn't say “propose you to.”", 2: "“Suggest you to” is not English. Say: Why don't you come?"},
          "Comment dit-on « Je te propose de venir samedi » ?",
          "Pour une suggestion amicale, l'anglais dit « Why don't you…? » ou « How about …ing? »"),
        Q("🏟️", "How do you say « Vous allez assister à un grand match »?",
          ["You're going to assist to a great match.", "You're going to attend to a great match.", "You're going to watch a great match."], 2,
          "« Assister à » is watch, see, or attend (with no “to”). “Assist” means to help.",
          {0: "False friend: assist = help.", 1: "“Attend” takes no “to”: attend a match."},
          "Comment dit-on « Vous allez assister à un grand match » ?",
          "« Assister à » se dit watch, see ou attend (sans « to »). « Assist » veut dire aider."),
        Q("✍️", "How do you say « Tu peux t'inscrire en ligne »?",
          ["You can sign up online.", "You can inscribe yourself online.", "You can subscribe you online."], 0,
          "« S'inscrire » is sign up. “Subscribe” is for a channel or a magazine.",
          {1: "“Inscribe” means to carve words into stone or metal!", 2: "Subscribe = s'abonner. For a club or a team: sign up."},
          "Comment dit-on « Tu peux t'inscrire en ligne » ?",
          "« S'inscrire » se dit sign up. « Subscribe » sert pour une chaîne ou un magazine."),
        Q("🏆", "How do you say « On va gagner le match »?",
          ["We're going to gain the game.", "We're going to win the game.", "We're going to earn the game."], 1,
          "You win a game. You gain speed or weight, and you earn money.",
          {0: "French trap (« gagner »): gain is for speed or weight. A game: win.", 2: "You earn money or respect. A game: win."},
          "Comment dit-on « On va gagner le match » ?",
          "On « win » un match. On « gain » de la vitesse ou du poids, et on « earn » de l'argent.")
    ],
    tutor="Ask him to say the correct sentence out loud, then make a new one with the same rule about his club (I'm going to design…; I'm going to convince my friends to…; Why don't you…?). Questions 2 and 4 are the persuading patterns: one more example each."
))

# 8 ---------------------------------------------------------------- tot
slides.append(slide(
    "tot",
    title="⚖️ This or That? Club Edition",
    sub="Pick one — then convince Jonathan to choose it too!",
    subFr="Choisis — puis convaincs Jonathan de faire le même choix !",
    frame="You should choose… because… Trust me, you're going to… And if you don't, you'll…",
    frameFr="Tu devrais choisir… parce que… Crois-moi, tu vas… Et sinon, tu…",
    items=[
        T(["🧑‍🏫", "A club with the best coach and an old field", "Un club avec le meilleur entraîneur et un vieux terrain"],
          ["🌱", "A club with a perfect field and a boring coach", "Un club avec un terrain parfait et un entraîneur ennuyeux"]),
        T(["🕺", "A funny mascot that dances", "Une mascotte rigolote qui danse"],
          ["😈", "A scary mascot that never smiles", "Une mascotte effrayante qui ne sourit jamais"]),
        T(["👕", "Jerseys in classic colors", "Des maillots aux couleurs classiques"],
          ["🌈", "Jerseys in colors nobody else wears", "Des maillots aux couleurs que personne d'autre ne porte"]),
        T(["💰", "A rich sponsor and an ugly logo", "Un sponsor riche et un logo moche"],
          ["✨", "No sponsor and the best logo in the league", "Pas de sponsor et le plus beau logo du championnat"]),
        T(["🌅", "Practice at 7 a.m., before school", "L'entraînement à 7 h, avant les cours"],
          ["🌙", "Practice at 8 p.m., after homework", "L'entraînement à 20 h, après les devoirs"]),
        T(["🎶", "A club song that everybody sings", "Un chant du club que tout le monde chante"],
          ["🤝", "A secret handshake that only members know", "Une poignée de main secrète que seuls les membres connaissent"])
    ],
    tutor="New today: he doesn't only defend his choice, he tries to change YOURS. You pick the other side and resist; he needs a reason (because), a promise (you're going to) and a warning (if you don't, you'll…, from Lesson 23). Give in when the three parts are there."
))

# 9 ---------------------------------------------------------------- tos
slides.append(slide(
    "tos",
    title="🏟️ True or Silly? Club Stories",
    sub="Your club is invented — but these stories are about real clubs. True or silly?",
    subFr="Ton club est inventé — mais ces histoires parlent de vrais clubs. Vrai ou absurde ?",
    items=[
        F("🏴", "The oldest soccer club in the world was founded in England in 1857.",
          "Le plus vieux club de foot du monde a été fondé en Angleterre en 1857.", True,
          "It's Sheffield FC, in the north of England — and the club still exists today.",
          "C'est le Sheffield FC, dans le nord de l'Angleterre — et le club existe toujours."),
        F("🦓", "The Italian club Juventus has worn black and white since its very first match.",
          "Le club italien de la Juventus porte du noir et blanc depuis son tout premier match.", False,
          "At first, Juventus played in pink! The black-and-white stripes came in 1903, copied from an English club, Notts County.",
          "Au début, la Juventus jouait en rose ! Les rayures noires et blanches sont arrivées en 1903, copiées sur un club anglais, Notts County."),
        F("🇨🇭", "FC Barcelona was founded by a man from Switzerland.",
          "Le FC Barcelone a été fondé par un Suisse.", True,
          "Hans Gamper, a Swiss player, founded the club in 1899. In Barcelona, he is known as Joan Gamper.",
          "Hans Gamper, un joueur suisse, a fondé le club en 1899. À Barcelone, on l'appelle Joan Gamper."),
        F("🔤", "In a club's name, “FC” stands for “Fan Club.”",
          "Dans le nom d'un club, « FC » veut dire « Fan Club ».", False,
          "FC stands for “Football Club.” That's why some American teams write FC too, even though Americans say soccer!",
          "FC veut dire « Football Club ». C'est pour ça que certaines équipes américaines écrivent FC aussi, alors que les Américains disent soccer !"),
        F("🗼", "Paris Saint-Germain is more than 100 years old.",
          "Le Paris Saint-Germain a plus de 100 ans.", False,
          "PSG was founded in 1970, when two clubs joined together. It is much younger than most big European clubs.",
          "Le PSG a été fondé en 1970, quand deux clubs se sont réunis. Il est bien plus jeune que la plupart des grands clubs européens."),
        F("💣", "The English club Arsenal got its name from a weapons factory.",
          "Le club anglais d'Arsenal doit son nom à une fabrique d'armes.", True,
          "The club was started in 1886 by workers at the Royal Arsenal in Woolwich, now part of London. That's why the players are called the Gunners.",
          "Le club a été créé en 1886 par des ouvriers du Royal Arsenal de Woolwich, aujourd'hui dans Londres. C'est pour ça qu'on surnomme les joueurs les Gunners (les canonniers)."),
        F("👑", "In “Real Madrid,” the word “Real” means “royal.”",
          "Dans « Real Madrid », le mot « Real » veut dire « royal ».", True,
          "In 1920, the King of Spain gave the club the right to use the title “Real” and to put a crown on its logo.",
          "En 1920, le roi d'Espagne a donné au club le droit de porter le titre « Real » et de mettre une couronne sur son logo.")
    ],
    done="🏟️ You know your club history!",
    doneFr="🏟️ Tu connais l'histoire des clubs !",
    tutor="These are founding stories, not results: nothing here can go out of date. After each card, link it to HIS club with going to: “So where is your club's name going to come from? Are you going to change your colors one day?” If he brings up a real club's recent results, let him talk, but do not confirm or correct scores."
))

# 10 ---------------------------------------------------------------- plan
slides.append(slide(
    "plan",
    title="🚀 Launch Your Club!",
    sub="Choose one for each part. Read your speech — then give it again in your OWN words, and make Jonathan want to join!",
    subFr="Choisis une option par partie. Lis ton discours — puis refais-le avec TES mots, et donne envie à Jonathan de s'inscrire !",
    parts=[
        P("🏷️", "The name", "Le nom", "My club is going to be called", "Mon club va s'appeler",
          [["🐢", "the Turbo Turtles.", "les Turbo Turtles."],
           ["🐐", "Galaxy Goats FC.", "le Galaxy Goats FC."],
           ["🦦", "the Midnight Otters.", "les Midnight Otters."],
           ["🥖", "Thunder Baguette United.", "le Thunder Baguette United."]]),
        P("📋", "The plan", "Le projet", "We are going to", "Nous allons",
          [["👕", "play in orange jerseys with a giant logo.", "jouer en maillot orange avec un logo géant."],
           ["🌧️", "practice three times a week, even in the rain.", "nous entraîner trois fois par semaine, même sous la pluie."],
           ["🤝", "welcome every kid who wants to join.", "accueillir tous les enfants qui veulent s'inscrire."],
           ["🏟️", "build a small stadium next to the school.", "construire un petit stade à côté de l'école."]]),
        P("📣", "The reason", "La raison", "You should join us because", "Tu devrais nous rejoindre parce que",
          [["⚽", "every member plays in every match.", "chaque membre joue à tous les matchs."],
           ["😄", "our coach makes practice fun.", "notre entraîneur rend l'entraînement amusant."],
           ["🦔", "our mascot is the funniest in the league.", "notre mascotte est la plus drôle du championnat."],
           ["💶", "there is no fee for the first year.", "la première année est gratuite."]]),
        P("🤝", "The promise", "La promesse", "Trust me: if you sign up today, you're going to", "Crois-moi : si tu t'inscris aujourd'hui, tu vas",
          [["🧑‍🤝‍🧑", "make friends for life.", "te faire des amis pour la vie."],
           ["🥅", "score your first goal before summer.", "marquer ton premier but avant l'été."],
           ["🎁", "get a free jersey with your name on it.", "recevoir un maillot gratuit à ton nom."],
           ["😍", "love every minute of it.", "adorer chaque minute."]])
    ],
    tutor="A four-sentence speech: the name (going to be called) → the plan (going to) → the reason (You should… because…) → the promise (Trust me: if…, you're going to…). The four club names are invented and silly on purpose; he can swap in his own. He gives the speech again WITHOUT reading, changes two parts, and adds one invitation: “Why don't you come to our tryouts?” Then you answer as a doubtful parent: “Hmm, how much is it going to cost?”"
))

# 11 ---------------------------------------------------------------- ttl
slides.append(slide(
    "ttl",
    title="😎 Two Truths and a Lie",
    sub="Practice round first — find Isaac's lie!",
    subFr="D'abord un entraînement — trouve le mensonge d'Isaac !",
    example={
        "who": "Isaac, 12, from Kansas City",
        "lines": ["I'm going to try out for the school team next week: the tryouts are on Tuesday.",
                  "My best friend convinced me to join the chess club, and I'm going to play my first game tomorrow.",
                  "I'm never going to join a club, and I'm going to sign up for three clubs on Monday."],
        "lie": 2,
        "why": "He is NEVER going to join a club — and he is going to sign up for three on Monday? And he's already in the chess club! It can't be true.",
        "linesFr": ["Je vais passer les essais pour l'équipe du collège la semaine prochaine : ils ont lieu mardi.",
                    "Mon meilleur ami m'a convaincu de m'inscrire au club d'échecs, et je vais jouer ma première partie demain.",
                    "Je ne m'inscrirai jamais dans un club, et je vais m'inscrire à trois clubs lundi."],
        "whyFr": "Il ne s'inscrira JAMAIS dans un club — et il va s'inscrire à trois clubs lundi ? En plus, il est déjà au club d'échecs ! Impossible."},
    turn="Your turn! Tell Jonathan 3 plans with “I'm going to…” (2 real plans, 1 lie). Then try to convince him that all three are true!",
    turnFr="À toi ! Dis à Jonathan 3 projets avec « I'm going to… » (2 vrais projets, 1 faux). Puis essaie de le convaincre que les trois sont vrais !",
    tutor="Then he tells you his 3 plans. Doubt each one (“Really? When are you going to do that?”) so he has to persuade you with details, guess, then tap the right button. Swap and give him 3 plans of yours."
))

# 12 ---------------------------------------------------------------- talk
slides.append(slide(
    "talk",
    title="🎤 The President's Speech",
    sub="One minute, one goal: make Jonathan join your club! Line 5 is your stretch sentence. Can you check all six?",
    subFr="Une minute, un seul but : donner envie à Jonathan de rejoindre ton club ! La ligne 5 est ta phrase défi. Peux-tu tout cocher ?",
    items=[
        ["Name your club: “My club is going to be called…”", "Donne le nom de ton club : « My club is going to be called… »"],
        ["Give two plans with “going to”: jerseys, stadium, practice…", "Donne deux projets avec « going to » : maillots, stade, entraînement…"],
        ["Say one thing you are NOT going to do: “We aren't going to…”", "Dis une chose que vous n'allez PAS faire : « We aren't going to… »"],
        ["Persuade: “You should… because…” or “Imagine …ing…”", "Convaincs : « You should… because… » ou « Imagine …ing… »"],
        ["⭐ Stretch sentence: “You should join us because we're going to…, and if you sign up today, you'll…, so why don't you…?”", "⭐ Phrase défi : « You should join us because we're going to…, and if you sign up today, you'll…, so why don't you…? »"],
        ["Finish with a question for Jonathan: “Are you going to…?”", "Termine par une question à Jonathan : « Are you going to…? »"]
    ],
    tutor="Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “You should join us because we're going to win the league, and if you sign up today, you'll get a free jersey, so why don't you come to our tryouts on Saturday?” Advice, reason, plan, condition, result and invitation in one breath: the longest sentence of Stage 2 so far. He leads; do not feed him lines. Note 2–3 mistakes (watch for “I go to,” “convince you of,” “want that you”) to fix at the end. Then tell him honestly: did he convince you?"
))

# 13 ---------------------------------------------------------------- victory
slides.append(slide(
    "victory",
    title="🏆 Club President, Hugo!",
    sub="Your club is open — and Jonathan wants a jersey!",
    subFr="Ton club est ouvert — et Jonathan veut un maillot !",
    tiers=TIERS,
    msg="See you next week! Next time: Myth or Fact? People say a lot of things… but are they actually true?",
    msgFr="À la semaine prochaine ! La prochaine fois : mythe ou réalité ? On dit beaucoup de choses… mais est-ce bien vrai ?",
    tutor="Stage 2, lesson 5 of 6. Next lesson: Myth or Fact? (People say that…, It is true that…, Actually…), the last lesson of Stage 2. Before he leaves: one sentence to convince you to come back next week."
))

if __name__ == '__main__':
    write_lesson(26, "Build Your Own Club", "Hugo_Lesson26_BuildYourOwnClub.html", slides)
