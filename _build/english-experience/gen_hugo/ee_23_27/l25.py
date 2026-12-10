# Hugo, Lesson 25 — Cities of the Future (Fri Apr 16, 2027)
# Grammar: will / might / won't for predictions, with definitely and probably, and a reason. Stage 2.
# "Futura City" in the sort game is an invented city.
# Recycles Lesson 24 (must / might / can't be) and Lesson 23 (if... will / would) in the warm-up.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append(slide(
    "intro",
    title="🏙️ Cities of the Future 🚁",
    sub="Flying taxis? Underground gardens? A stadium in the sky? You decide what will happen — and what won't!",
    subFr="Des taxis volants ? Des jardins souterrains ? Un stade dans le ciel ? À toi de dire ce qui arrivera — et ce qui n'arrivera pas !",
    emojis="🏙️🚁🚲🌳🤖",
    goal="I can predict the future of cities with will, might, and won't, say how sure I am with definitely and probably, and give my reasons.",
    goalFr="Je peux prédire l'avenir des villes avec will, might et won't, dire à quel point j'en suis sûr avec definitely et probably, et donner mes raisons.",
    how=[STAR,
         ["🔮 How sure are you? definitely, probably, might…", "Tu en es sûr ? definitely, probably, might…"],
         ["😎 Fool Jonathan with a fake prediction", "Piège Jonathan avec une fausse prédiction"]],
    tutor="Lesson 25, Stage 2 (narrate and imagine). Stage 2 sentence target: three or more linked sentences; today they are three linked predictions (one will, one might, one won't), each with a reason. Stretch sentence (slide 12, line 5): a sure prediction + because, a negative prediction, and an “if… might” in one sentence. Grammar: will / might / going to were in Lessons 5 and 17. New today: the scale of certainty (will definitely, will probably, might, probably won't, definitely won't), the word order (will probably BUT probably won't), might not, there will be, and “in fifty years.” French traps: « il y aura » = there will be; « dans 50 ans » = in 50 years; « de plus en plus de » = more and more; fewer cars. Recycling: the warm-up brings back Lesson 24 (deductions) and Lesson 23 (if… will / would). Futura City in the sort game is invented."
))

# 2 ---------------------------------------------------------------- chat (recycles Lessons 23 and 24)
slides.append(slide(
    "chat",
    title="💬 Warm-Up Chat",
    sub=CHAT_SUB, subFr=CHAT_SUBFR,
    items=[
        C("Hi Hugo! Detective warm-up: look at Jonathan and listen to his voice. What kind of day must he be having? Make two deductions!",
          "Salut Hugo ! Échauffement de détective : regarde Jonathan et écoute sa voix. Quel genre de journée doit-il passer ? Fais deux déductions !",
          ["You must be… because you're…", "Tu dois être… parce que tu es…"],
          ["You might be… You can't be… because…", "Tu es peut-être… Tu ne peux pas être… parce que…"]),
        C("If you could change one thing in your town tomorrow, what would you change?",
          "Si tu pouvais changer une chose dans ta ville demain, que changerais-tu ?",
          ["If I could change one thing, I would… because…", "Si je pouvais changer une chose, je… parce que…"],
          ["I wouldn't change…, but I would add…", "Je ne changerais pas…, mais j'ajouterais…"]),
        C("If the weather is nice this weekend, where in your town will you go?",
          "S'il fait beau ce week-end, où iras-tu dans ta ville ?",
          ["If the weather is nice, I'll go to… And if it rains, I'll…", "S'il fait beau, j'irai à… Et s'il pleut, je…"],
          ["I'll go to… unless…", "J'irai à… sauf si…"]),
        C("What is the best thing about the place where you live? And the most annoying thing?",
          "Quelle est la meilleure chose là où tu habites ? Et la plus pénible ?",
          ["The best thing is… The most annoying thing is…", "Le mieux, c'est… Le plus pénible, c'est…"],
          ["I like… because…, although…", "J'aime… parce que…, même si…"])
    ],
    tutor="Recycling. Question 1 brings back Lesson 24: must be / might be / can't be + because (play along and tell him if he is right). Questions 2 and 3 bring back Lesson 23: an imaginary “if” (would) and a real one (will), plus “unless.” Question 4 leads into today: his own town now, before we imagine it in fifty years. After each answer, point to “Ask me back!”"
))

# 3 ---------------------------------------------------------------- vocab
slides.append(slide(
    "vocab",
    title="🌆 Future City Vocabulary",
    sub="Tap to flip. Read the prediction, then say if YOU agree!",
    subFr="Touche pour retourner. Lis la prédiction, puis dis si TU es d'accord !",
    items=[
        V("🏙️", "skyscraper", "Some skyscrapers will probably have parks on the 50th floor.", "un gratte-ciel"),
        V("🏬", "downtown", "There won't be any cars downtown: only bikes and streetcars.", "le centre-ville"),
        V("🏘️", "neighborhood", "Every neighborhood will have its own soccer field.", "un quartier"),
        V("🚦", "traffic jam", "If cars drive themselves, there might be no more traffic jams.", "un embouteillage"),
        V("🚇", "public transportation", "Public transportation will probably be free in many cities.", "les transports en commun"),
        V("🚲", "bike lane", "My town will definitely need more bike lanes.", "une piste cyclable"),
        V("🚗", "driverless car", "A driverless car won't need a steering wheel.", "une voiture sans conducteur"),
        V("🛸", "drone", "Drones might deliver your pizza in ten minutes.", "un drone"),
        V("☀️", "solar panel", "Many roofs will have solar panels to make electricity.", "un panneau solaire"),
        V("🌿", "rooftop garden", "People might grow tomatoes in rooftop gardens.", "un jardin sur le toit"),
        V("👥", "crowded", "Big cities will be more crowded, so buildings will get taller.", "bondé, surpeuplé"),
        V("🚧", "underground", "Some stores might move underground to save space.", "souterrain ; sous terre")
    ],
    tutor="Every card is a prediction, not a fact: after each one he says “I agree / I don't agree because…” and changes the certainty word (will definitely, will probably, might, probably won't). Word notes: “downtown” takes no preposition (go downtown, live downtown); Americans say “public transportation” (the British say “transport”) and “neighborhood” with no u; “crowded” = full of people."
))

# 4 ---------------------------------------------------------------- wheel
slides.append(slide(
    "wheel",
    title="🎡 Spin the Future Wheel!",
    sub="Spin, then make at least THREE linked predictions: one “will,” one “might,” one “won't” — and say why!",
    subFr="Fais tourner, puis fais au moins TROIS prédictions reliées : une avec « will », une avec « might », une avec « won't » — et dis pourquoi !",
    hub="🏙️",
    items=[
        W("🚗", "Will people still drive their own cars in 2060? What might replace them?",
          "I think people will probably… because… They might… instead.",
          "Les gens conduiront-ils encore leur propre voiture en 2060 ? Qu'est-ce qui pourrait la remplacer ?"),
        W("🏫", "What will schools look like in fifty years? What definitely won't change?",
          "Schools will probably… Students might… But… definitely won't change.",
          "À quoi ressembleront les écoles dans cinquante ans ? Qu'est-ce qui ne changera pas, c'est sûr ?"),
        W("🏟️", "What will soccer stadiums be like in 2075? What might be new for the fans?",
          "Stadiums will definitely… Fans might… There won't be…",
          "Comment seront les stades de foot en 2075 ? Qu'est-ce qui pourrait être nouveau pour les supporters ?"),
        W("🍔", "What will people eat in the cities of the future? What probably won't be on the menu anymore?",
          "People will probably eat… They might… There probably won't be…",
          "Que mangera-t-on dans les villes du futur ? Qu'est-ce qui ne sera probablement plus au menu ?"),
        W("🏠", "Describe your street in 2070. What will be there? What won't?",
          "In 2070, my street will have… There won't be… There might be…",
          "Décris ta rue en 2070. Qu'est-ce qu'il y aura ? Qu'est-ce qu'il n'y aura plus ?"),
        W("🤖", "Which jobs in a city will robots probably do? Which jobs will they never do?",
          "Robots will probably… because… But they will never… because…",
          "Quels métiers de la ville les robots feront-ils probablement ? Lesquels ne feront-ils jamais ?"),
        W("🌊", "Some cities are right next to the sea. What might happen to them if the sea keeps rising? What will people do?",
          "If the sea keeps rising, some streets might… People will probably… They won't…",
          "Certaines villes sont juste au bord de la mer. Que pourrait-il leur arriver si le niveau de la mer continue de monter ? Que feront les habitants ?"),
        W("🌳", "Will cities have more trees or fewer trees in the future? Give two reasons.",
          "I think cities will have… because… and because… They might even…",
          "Les villes auront-elles plus d'arbres ou moins d'arbres à l'avenir ? Donne deux raisons."),
        W("👥", "Will big cities be more crowded or less crowded in 2080? Where might people move?",
          "I think big cities will be… because… People might move to… They won't…",
          "Les grandes villes seront-elles plus ou moins bondées en 2080 ? Où les gens pourraient-ils s'installer ?"),
        W("🚲", "How will kids get to school in 2050: by bike, by drone, or in a driverless bus?",
          "Kids will probably… because… Some might… They definitely won't…",
          "Comment les enfants iront-ils à l'école en 2050 : à vélo, en drone ou en bus sans conducteur ?"),
        W("🛍️", "Will there still be stores downtown, or will everything be delivered? What will you miss?",
          "I think stores will probably… because… I'll miss… / I won't miss…",
          "Y aura-t-il encore des magasins en centre-ville, ou tout sera-t-il livré ? Qu'est-ce qui te manquera ?"),
        W("👑", "You are the mayor of a brand-new city. What will you definitely build first, and what won't you allow?",
          "First, I'll definitely build… because… I won't allow… I might also…",
          "Tu es le maire d'une ville toute neuve. Que construiras-tu en premier, sans hésiter, et qu'interdiras-tu ?")
    ],
    tutor="Three linked predictions, counted on your fingers: a will, a might, a won't, and at least one “because.” Nobody knows the future, so every answer is right if the grammar is: listen for the word order (will probably / probably won't) and for “there will be.” Push back as the skeptic (“Really? I think that definitely won't happen because…”) so he has to defend his prediction."
))

# 5 ---------------------------------------------------------------- sort
slides.append(slide(
    "sort",
    title="🧠 Will, Might, or Won't?",
    sub="Welcome to Futura City! Read the news on each card: is it decided, is it still a maybe, or is the answer no?",
    subFr="Bienvenue à Futura City ! Lis la nouvelle sur chaque carte : est-ce décidé, est-ce encore un « peut-être », ou la réponse est-elle non ?",
    how="Ask yourself: Is it decided, paid for, or the law? → WILL · Still tested, still studied, or “it depends”? → MIGHT · Refused, forbidden, or closed? → WON'T",
    howFr="Demande-toi : c'est décidé, payé ou c'est la loi ? → WILL · C'est encore en test, à l'étude, ou « ça dépend » ? → MIGHT · C'est refusé, interdit ou fermé ? → WON'T",
    buckets=[
        {"name": "✅ WILL", "rule": "It's decided or sure: it is going to happen.", "fr": "C'est décidé ou sûr : ça va arriver.", "ex": "The new park will open in May.", "c": "#0F8B8D"},
        {"name": "🤷 MIGHT", "rule": "Maybe yes, maybe no: nobody knows yet.", "fr": "Peut-être que oui, peut-être que non : personne ne le sait encore.", "ex": "The city might build a tower.", "c": "#7c3aed"},
        {"name": "❌ WON'T", "rule": "The answer is no: it is not going to happen.", "fr": "La réponse est non : ça n'arrivera pas.", "ex": "There won't be a zoo.", "c": "#E8573C"}
    ],
    items=[
        S("The city voted yes, and the workers started last month. The new streetcar line ___ open in 2030.", 0,
          "The decision is made and the work has started → it WILL open.",
          "La ville a voté oui, et les ouvriers ont commencé le mois dernier. La nouvelle ligne de tramway ___ (ouvrir) en 2030.",
          "La décision est prise et les travaux ont commencé → it WILL open."),
        S("It's the law now: every new building must have solar panels. In ten years, many more roofs ___ make electricity.", 0,
          "It's the law, so it's sure → many more roofs WILL make electricity.",
          "C'est la loi maintenant : chaque nouvel immeuble doit avoir des panneaux solaires. Dans dix ans, beaucoup plus de toits ___ (produire) de l'électricité.",
          "C'est la loi, donc c'est sûr → many more roofs WILL make electricity."),
        S("The mayor has already bought 200 electric buses, and they arrive in June. Next year, the buses ___ be much quieter.", 0,
          "The buses are already bought → they WILL be quieter.",
          "La maire a déjà acheté 200 bus électriques, et ils arrivent en juin. L'année prochaine, les bus ___ (être) beaucoup plus silencieux.",
          "Les bus sont déjà achetés → they WILL be quieter."),
        S("The city has already started building 5,000 new homes, and families have bought them all. In 2040, the city ___ be bigger than today.", 0,
          "The homes are already being built, and they are all sold → the city WILL be bigger.",
          "La ville a déjà commencé à construire 5 000 logements, et des familles les ont tous achetés. En 2040, la ville ___ (être) plus grande qu'aujourd'hui.",
          "Les logements sont déjà en construction, et ils sont tous vendus → the city WILL be bigger."),
        S("Engineers are testing flying taxis, but they don't know yet if they are safe. One day, people ___ fly to work.", 1,
          "Nobody knows yet → people MIGHT fly to work.",
          "Des ingénieurs testent des taxis volants, mais ils ne savent pas encore s'ils sont sûrs. Un jour, les gens ___ (aller) au travail en volant.",
          "Personne ne le sait encore → people MIGHT fly to work."),
        S("The city is still studying the idea, and the vote is next year. There ___ be a cable car over the river.", 1,
          "No decision yet: yes and no are both possible → there MIGHT be a cable car.",
          "La ville étudie encore l'idée, et le vote aura lieu l'an prochain. Il y ___ (avoir) un téléphérique au-dessus de la rivière.",
          "Pas encore de décision : le oui et le non sont possibles → there MIGHT be a cable car."),
        S("Half of the experts say yes, and half say no. In 2070, robots ___ clean all the streets.", 1,
          "Even the experts are split → robots MIGHT clean the streets.",
          "La moitié des experts dit oui, l'autre moitié dit non. En 2070, des robots ___ (nettoyer) toutes les rues.",
          "Même les experts sont partagés → robots MIGHT clean the streets."),
        S("It depends on the price, and nobody knows the price yet. Families ___ buy driverless cars.", 1,
          "It depends on something we don't know → families MIGHT buy them.",
          "Tout dépend du prix, et personne ne le connaît encore. Les familles ___ (acheter) des voitures sans conducteur.",
          "Ça dépend de quelque chose qu'on ne connaît pas → families MIGHT buy them."),
        S("The city voted no, and the plan is in the trash. There ___ be a new airport downtown.", 2,
          "The city said no → there WON'T be a new airport.",
          "La ville a voté non, et le projet est à la poubelle. Il y ___ (avoir) un nouvel aéroport en centre-ville.",
          "La ville a dit non → there WON'T be a new airport."),
        S("From 2035, gas cars are forbidden downtown, and the police check every street. After that, drivers ___ bring a gas car to Main Street.", 2,
          "It's forbidden and checked → drivers WON'T bring a gas car.",
          "À partir de 2035, les voitures à essence sont interdites en centre-ville, et la police contrôle toutes les rues. Après ça, les conducteurs ___ (venir) en voiture à essence dans la rue principale.",
          "C'est interdit et contrôlé → drivers WON'T bring a gas car."),
        S("The old stadium is dangerous, and it closes forever on Sunday. After Sunday, fans ___ watch another match there.", 2,
          "It closes forever → fans WON'T watch another match there.",
          "Le vieux stade est dangereux, et il ferme définitivement dimanche. Après dimanche, les supporters ___ (voir) un autre match là-bas.",
          "Il ferme définitivement → fans WON'T watch another match there."),
        S("The river is protected by law, so the company ___ build its factory next to it.", 2,
          "The law protects the river → the company WON'T build there.",
          "La rivière est protégée par la loi, donc l'entreprise ___ (construire) son usine juste à côté.",
          "La loi protège la rivière → the company WON'T build there.")
    ],
    hint="Look at the news, not at one word. Voted yes, bought, the law says so → will. Still testing, still studying, it depends → might. Voted no, forbidden, closed → won't.",
    hintFr="Regarde la nouvelle, pas un seul mot. Voté oui, acheté, la loi le dit → will. Encore en test, à l'étude, ça dépend → might. Voté non, interdit, fermé → won't.",
    doneMsg="🏙️ City planner! Now say three of them again with “definitely” or “probably”: will definitely…, will probably…, probably won't…",
    doneMsgFr="🏙️ Urbaniste ! Maintenant, redis-en trois avec « definitely » ou « probably » : will definitely…, will probably…, probably won't…",
    tutor="He names the bucket, you tap it, then he says the whole sentence. The answer comes from the news on the card (decided / not decided yet / refused), so make him say WHY each time. Futura City is invented. At the end, the word-order drill: will definitely open · will probably be bigger · probably won't… · definitely won't… (the adverb goes AFTER will but BEFORE won't)."
))

# 6 ---------------------------------------------------------------- builder
slides.append(slide(
    "builder",
    title="🧩 Sentence Builder: City Planner",
    sub="Tap the words in the right order. Then say it — and say how sure you are!",
    subFr="Touche les mots dans le bon ordre. Puis dis la phrase — et dis à quel point tu en es sûr !",
    rounds=[
        R("🚌", "I think — every bus — be electric — in 2050", "Je pense — tous les bus — être électriques — en 2050",
          "I think every bus will be electric in 2050.", "Je pense que tous les bus seront électriques en 2050."),
        R("⛽", "There — not be — any gas stations — in my city", "Il — ne pas y avoir — de stations-service — dans ma ville",
          "There won't be any gas stations in my city.", "Il n'y aura pas de stations-service dans ma ville."),
        R("🐠", "Some people — might — live — under the sea", "Certaines personnes — peut-être — vivre — sous la mer",
          "Some people might live under the sea.", "Certaines personnes vivront peut-être sous la mer."),
        R("🚁", "Will — there — be — flying taxis — when — I — thirty?", "Y aura-t-il — des taxis volants — quand — je — trente ans ?",
          "Will there be flying taxis when I am thirty?", "Y aura-t-il des taxis volants quand j'aurai trente ans ?"),
        R("💧", "Some cities — might not — have — enough water — for everyone", "Certaines villes — peut-être pas — avoir — assez d'eau — pour tout le monde",
          "Some cities might not have enough water for everyone.", "Certaines villes n'auront peut-être pas assez d'eau pour tout le monde."),
        R("🔇", "Cities — be quieter — because — electric cars — make less noise", "Les villes — être plus calmes — parce que — voitures électriques — faire moins de bruit",
          "Cities will be quieter because electric cars make less noise.", "Les villes seront plus calmes parce que les voitures électriques font moins de bruit.")
    ],
    tutor="First try = 2 ⭐. Round 1: will. Round 2: there won't be any. Rounds 3 and 5: might and might not (never “might don't”). Round 4: the question, and “when I am thirty” (present after when, as in Lesson 17). Round 6: a prediction with its reason. After each one, he says it again with a certainty word in the right place: “will definitely be,” “probably won't be.” These are predictions and opinions, not facts."
))

# 7 ---------------------------------------------------------------- mcq
slides.append(slide(
    "mcq",
    title="🛠️ Fix the Mistake!",
    sub=MCQ_SUB, subFr=MCQ_SUBFR,
    items=[
        Q("🚌", "You're almost sure about it. Which sentence is correct?",
          ["Buses will be probably free.", "Buses will probably be free.", "Buses will probably to be free."], 1,
          "“Probably” goes right after “will”: will probably be.",
          {0: "The adverb goes between “will” and the verb: will probably be.", 2: "Never “to” after will."},
          "Tu en es presque sûr. Quelle phrase est correcte ?",
          "Les bus seront probablement gratuits. — « Probably » se place juste après « will » : will probably be."),
        Q("⛽", "Now the negative. Which sentence is correct?",
          ["We probably won't need gas stations.", "We won't probably need gas stations.", "We don't will probably need gas stations."], 0,
          "With “won't,” the adverb moves in front: probably won't, definitely won't.",
          {1: "Before “won't,” not after it: probably won't.", 2: "“Don't will” doesn't exist. The negative of will is won't."},
          "Maintenant à la forme négative. Quelle phrase est correcte ?",
          "Nous n'aurons probablement plus besoin de stations-service. — Avec « won't », l'adverbe passe devant : probably won't, definitely won't."),
        Q("🌳", "How do you say « Il y aura plus de parcs »?",
          ["It will have more parks.", "There will have more parks.", "There will be more parks."], 2,
          "« Il y a » is there is / there are, so « il y aura » is there will be.",
          {0: "French trap (« il y aura »): English says “there will be.”", 1: "The verb is “be”: there will be."},
          "Comment dit-on « Il y aura plus de parcs » ?",
          "« Il y a » = there is / there are, donc « il y aura » = there will be."),
        Q("❄️", "It's possible that it won't happen. Which sentence is correct?",
          ["We might don't have snow in winter.", "We might not have snow in winter.", "We don't might have snow in winter."], 1,
          "The negative of might is might not + base verb. No “don't.”",
          {0: "No “don't” after might: might not have.", 2: "Might makes its own negative: might not."},
          "Il est possible que ça n'arrive pas. Quelle phrase est correcte ?",
          "Nous n'aurons peut-être pas de neige en hiver. — La forme négative de might, c'est might not + verbe de base. Pas de « don't »."),
        Q("⏳", "How do you say « Les villes seront plus vertes dans cinquante ans »?",
          ["Cities will be greener in fifty years.", "Cities will be greener since fifty years.", "Cities will be greener on fifty years."], 0,
          "For a moment in the future, use “in”: in fifty years, in two weeks.",
          {1: "“Since” looks back at the past. For the future: in fifty years.", 2: "Not “on”: in fifty years."},
          "Comment dit-on « Les villes seront plus vertes dans cinquante ans » ?",
          "Pour un moment dans le futur, on utilise « in » : in fifty years, in two weeks."),
        Q("👥", "How do you say « De plus en plus de gens vivront en ville »?",
          ["More and more of people will live in cities.", "Always more people will live in cities.", "More and more people will live in cities."], 2,
          "« De plus en plus de » is more and more + noun, with no “of.”",
          {0: "No “of” here: more and more people.", 1: "French trap (« toujours plus »): English says more and more."},
          "Comment dit-on « De plus en plus de gens vivront en ville » ?",
          "« De plus en plus de » = more and more + nom, sans « of »."),
        Q("🚗", "How do you say « Il y aura moins de voitures »?",
          ["There will be less of cars.", "There will be fewer cars.", "There will be fewer of car."], 1,
          "For things you can count (cars, buses, people), use fewer + plural noun, with no “of.”",
          {0: "No “of,” and with things you can count, say fewer.", 2: "No “of,” and the noun is plural: fewer cars."},
          "Comment dit-on « Il y aura moins de voitures » ?",
          "Pour ce qu'on peut compter (cars, buses, people) : fewer + nom au pluriel, sans « of ».")
    ],
    tutor="Ask him to say the correct sentence out loud, then make a new one with the same rule about his own town (There will be…; We probably won't…; In ten years,…). Questions 1 and 2 are the heart of the lesson: will probably, but probably won't."
))

# 8 ---------------------------------------------------------------- tot
slides.append(slide(
    "tot",
    title="⚖️ Would You Rather? Future City Edition",
    sub="Pick one — and predict what life there will be like!",
    subFr="Choisis — et prédis comment sera la vie là-bas !",
    frame="I'd rather… because it will probably…, and it definitely won't… It might even…",
    frameFr="Je préférerais… parce que ce sera probablement…, et c'est sûr, ce ne sera pas… Peut-être même que…",
    items=[
        T(["🏙️", "Live on the 100th floor of a skyscraper", "Vivre au 100e étage d'un gratte-ciel"],
          ["🌱", "Live in an underground house with a garden on top", "Vivre dans une maison souterraine avec un jardin au-dessus"]),
        T(["🚶", "A city with no cars at all", "Une ville sans aucune voiture"],
          ["🚗", "A city where every car is a driverless car", "Une ville où toutes les voitures roulent sans conducteur"]),
        T(["🚌", "Go to school in a driverless bus", "Aller à l'école en bus sans conducteur"],
          ["🚁", "Go to school in a flying taxi", "Aller à l'école en taxi volant"]),
        T(["🌊", "A floating city on the ocean", "Une ville flottante sur l'océan"],
          ["🏜️", "A city in the desert under a giant glass roof", "Une ville dans le désert sous un immense toit de verre"]),
        T(["🏟️", "A stadium with a roof that closes in two minutes", "Un stade dont le toit se ferme en deux minutes"],
          ["📺", "A stadium where every seat has its own screen", "Un stade où chaque siège a son propre écran"]),
        T(["🎟️", "Free public transportation for everyone", "Les transports en commun gratuits pour tous"],
          ["🍦", "Free ice cream in every park on Sundays", "Des glaces gratuites dans tous les parcs le dimanche"])
    ],
    tutor="Three linked predictions about his choice: will probably (+), definitely won't (–), might even (a bonus). You take the other side and model it: “I'd rather live underground because it will probably be cooler in summer, and it definitely won't be noisy. It might even be cheaper!”"
))

# 9 ---------------------------------------------------------------- tos
slides.append(slide(
    "tos",
    title="🌍 True or Silly? City Facts",
    sub="The future is a guess — but these are facts about real cities. Or are they?",
    subFr="L'avenir, on le devine — mais voici des faits sur de vraies villes. Ou pas ?",
    items=[
        F("🌍", "Today, more people in the world live in cities than in the countryside.",
          "Aujourd'hui, dans le monde, plus de gens vivent en ville qu'à la campagne.", True,
          "According to a 2025 United Nations report, about 45% of people live in cities and only about 20% in the countryside; the rest live in towns. In 1950, only about 20% lived in cities.",
          "D'après un rapport des Nations unies de 2025, environ 45 % des gens vivent dans des grandes villes et seulement 20 % environ à la campagne ; les autres vivent dans des petites villes. En 1950, seulement 20 % environ vivaient dans des grandes villes."),
        F("🚇", "The first subway in the world opened in Paris.",
          "Le premier métro du monde a ouvert à Paris.", False,
          "It opened in London in 1863, with steam trains! The Paris Métro opened in 1900.",
          "Il a ouvert à Londres en 1863, avec des trains à vapeur ! Le métro de Paris a ouvert en 1900."),
        F("🛶", "Venice, in Italy, is built on one big island.",
          "Venise, en Italie, est construite sur une seule grande île.", False,
          "Venice is built on more than 100 small islands, with canals instead of roads.",
          "Venise est construite sur plus de 100 petites îles, avec des canaux à la place des routes."),
        F("⚡", "The first car that went faster than 100 km/h (62 mph) was an electric car.",
          "La première voiture à dépasser les 100 km/h était une voiture électrique.", True,
          "It happened near Paris in 1899. The car was called « La Jamais Contente » (“The Never Satisfied”).",
          "C'était près de Paris, en 1899. La voiture s'appelait « La Jamais Contente »."),
        F("🚲", "The Netherlands has more bicycles than people.",
          "Aux Pays-Bas, il y a plus de vélos que d'habitants.", True,
          "More than 22 million bikes for about 18 million people (estimates). Many Dutch kids ride to school every day.",
          "Plus de 22 millions de vélos pour environ 18 millions d'habitants (estimations). Beaucoup d'enfants néerlandais vont à l'école à vélo tous les jours."),
        F("🗼", "The Eiffel Tower was built to stay in Paris forever.",
          "La tour Eiffel a été construite pour rester à Paris pour toujours.", False,
          "It was built for the 1889 World's Fair and was supposed to be taken down after 20 years. It was saved partly because it was useful as a radio antenna.",
          "Elle a été construite pour l'Exposition universelle de 1889 et devait être démontée au bout de 20 ans. Elle a été sauvée en partie parce qu'elle servait d'antenne radio."),
        F("🇸🇬", "Singapore is a city and a country at the same time.",
          "Singapour est à la fois une ville et un pays.", True,
          "It's called a city-state: one city that is also a whole country, in Southeast Asia.",
          "On appelle ça une cité-État : une ville qui est aussi un pays entier, en Asie du Sud-Est."),
        F("🏢", "The first skyscraper in the world was built in New York.",
          "Le premier gratte-ciel du monde a été construit à New York.", False,
          "Most historians give that title to the Home Insurance Building in Chicago, finished in 1885. It had only ten floors!",
          "La plupart des historiens donnent ce titre au Home Insurance Building de Chicago, terminé en 1885. Il n'avait que dix étages !")
    ],
    done="🌍 You know your cities!",
    doneFr="🌍 Tu connais bien les villes !",
    tutor="After each card, one prediction as a follow-up: “Will Paris have more bikes than people one day? Will the Eiffel Tower still be there in 2200?” The bike and population numbers for the Netherlands are estimates. The 1899 record was set in Achères, west of Paris."
))

# 10 ---------------------------------------------------------------- plan
slides.append(slide(
    "plan",
    title="🏗️ Design Your City of the Future",
    sub="Choose one for each part. Read your plan — then present your city in your OWN words!",
    subFr="Choisis une option par partie. Lis ton projet — puis présente ta ville avec TES mots !",
    parts=[
        P("📍", "The place", "Le lieu", "My city of the future will be built", "Ma ville du futur sera construite",
          [["🌊", "on the ocean, on giant floating islands.", "sur l'océan, sur d'immenses îles flottantes."],
           ["⛏️", "underground, to stay cool in summer.", "sous terre, pour rester au frais en été."],
           ["🏔️", "in the mountains, above the clouds.", "dans les montagnes, au-dessus des nuages."],
           ["🏜️", "in the desert, under a huge glass roof.", "dans le désert, sous un immense toit de verre."]]),
        P("✅", "For sure", "C'est sûr", "People will definitely", "C'est sûr, les habitants",
          [["🚌", "travel in driverless buses.", "se déplaceront en bus sans conducteur."],
           ["🌿", "grow vegetables in rooftop gardens.", "cultiveront des légumes dans des jardins sur les toits."],
           ["🛸", "get their packages by drone.", "recevront leurs colis par drone."],
           ["🚲", "ride bikes on wide bike lanes.", "rouleront à vélo sur de larges pistes cyclables."]]),
        P("❌", "No more", "Fini", "There won't be any", "Il n'y aura pas",
          [["🚦", "traffic jams, because nobody will own a car.", "d'embouteillages, parce que personne n'aura de voiture."],
           ["🔇", "noise at night, because everything will be electric.", "de bruit la nuit, parce que tout sera électrique."],
           ["🧹", "trash in the streets, because robots will clean all day.", "de déchets dans les rues, parce que des robots nettoieront toute la journée."],
           ["⚽", "boring Sundays, because every neighborhood will have a soccer field.", "de dimanches ennuyeux, parce que chaque quartier aura son terrain de foot."]]),
        P("🤷", "Maybe", "Peut-être", "And one day, we might even", "Et un jour, on pourra peut-être même",
          [["🏟️", "have a stadium that floats in the sky.", "avoir un stade qui flotte dans le ciel."],
           ["🚀", "take an elevator to space.", "prendre un ascenseur pour l'espace."],
           ["🏠", "talk to our houses, and they will answer.", "parler à nos maisons, et elles nous répondront."],
           ["🏫", "go to school only three days a week.", "aller à l'école seulement trois jours par semaine."]])
    ],
    tutor="Four linked predictions: will be built → will definitely → won't be any… because → might even. He retells it WITHOUT reading, gives the city a name, changes two parts, and adds one “probably won't.” Then you play a visitor: “Will there be a school? What might go wrong in your city?”"
))

# 11 ---------------------------------------------------------------- ttl
slides.append(slide(
    "ttl",
    title="😎 Two Truths and a Lie",
    sub="Practice round first — find Owen's lie!",
    subFr="D'abord un entraînement — trouve le mensonge d'Owen !",
    example={
        "who": "Owen, 13, from Houston",
        "lines": ["Next year, I'll be in eighth grade, and I'll probably take the bus to school.",
                  "My family will definitely move downtown in June: we might move, but nothing is decided yet.",
                  "I won't have a driver's license for a few more years, so I'll keep riding my bike."],
        "lie": 1,
        "why": "“Definitely” means 100% sure — but he says nothing is decided yet. It can't be both!",
        "linesFr": ["L'année prochaine, je serai en quatrième, et je prendrai probablement le bus pour aller au collège.",
                    "C'est sûr, ma famille déménagera en centre-ville en juin : on déménagera peut-être, mais rien n'est encore décidé.",
                    "Je n'aurai pas le permis avant quelques années, alors je continuerai à rouler à vélo."],
        "whyFr": "« Definitely » veut dire sûr à 100 % — mais il dit que rien n'est encore décidé. Ça ne peut pas être les deux !"},
    turn="Your turn! Tell Jonathan 3 predictions about your own future (2 that you really believe, 1 that you don't). Use will definitely, will probably, might, or won't.",
    turnFr="À toi ! Dis à Jonathan 3 prédictions sur ton propre avenir (2 auxquelles tu crois vraiment, 1 à laquelle tu ne crois pas). Utilise will definitely, will probably, might ou won't.",
    tutor="Then he gives you his 3 predictions. Ask “How sure are you? Why?” for each one, guess the one he doesn't believe, then tap the right button. Swap and give him 3 predictions about your own future."
))

# 12 ---------------------------------------------------------------- talk
slides.append(slide(
    "talk",
    title="🎤 Big Talk Challenge",
    sub="Talk for one minute: “My city of the future.” Line 5 is your stretch sentence. Can you check all six?",
    subFr="Parle pendant une minute : « Ma ville du futur ». La ligne 5 est ta phrase défi. Peux-tu tout cocher ?",
    items=[
        ["Say where your city will be built, and give it a name.", "Dis où ta ville sera construite, et donne-lui un nom."],
        ["Two sure things, with a reason: “People will definitely… because…”", "Deux choses sûres, avec une raison : « People will definitely… because… »"],
        ["One thing that will disappear: “There won't be any…”", "Une chose qui disparaîtra : « There won't be any… »"],
        ["One “maybe”: “We might…” or “We might not…”", "Un « peut-être » : « We might… » ou « We might not… »"],
        ["⭐ Stretch sentence: “I think cities will definitely… because…, but they probably won't…, and if…, people might…”", "⭐ Phrase défi : « I think cities will definitely… because…, but they probably won't…, and if…, people might… »"],
        ["Ask Jonathan: “Will there be…? What do you think will happen to…?”", "Demande à Jonathan : « Will there be…? What do you think will happen to…? »"]
    ],
    tutor="Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “I think cities will definitely be greener because people want clean air, but they probably won't be quieter, and if drones deliver everything, people might stay home too much.” Four parts in one sentence, with last week's “because” and Lesson 23's “if”: the longest so far. He leads; do not feed him lines. Note 2–3 mistakes (watch for “will be probably,” “won't probably,” “it will have”) to fix at the end."
))

# 13 ---------------------------------------------------------------- victory
slides.append(slide(
    "victory",
    title="🏆 Future Architect, Hugo!",
    sub="Your city of the future is ready — and it definitely sounds great!",
    subFr="Ta ville du futur est prête — et elle donne vraiment envie !",
    tiers=TIERS,
    msg="See you next week! Next time: Build Your Own Club — you're the president, and you have to convince the fans!",
    msgFr="À la semaine prochaine ! La prochaine fois : crée ton propre club — c'est toi le président, et tu dois convaincre les supporters !",
    tutor="Stage 2, lesson 4 of 6. Next lesson: Build Your Own Club (going to + persuading language) with an invented club. Before he leaves: three quick predictions about next week's lesson, one will, one might, one won't."
))

if __name__ == '__main__':
    write_lesson(25, "Cities of the Future", "Hugo_Lesson25_CitiesOfTheFuture.html", slides)
