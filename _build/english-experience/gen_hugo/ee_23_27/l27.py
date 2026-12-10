# Hugo, Lesson 27 — Myth or Fact? (Fri Apr 30, 2027)
# Language: People say that..., It is true that..., Actually... / In fact... (report a belief, concede, correct).
# Last lesson of Stage 2 (narrate and imagine). Lesson 28 opens Stage 3 with The Big Debate.
# Every MYTH below is really false and every FACT really true; all are long-established and checkable.
# Recycles Lesson 26 (going to + persuading) and Lesson 25 (will / might / won't) in the warm-up.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append(slide(
    "intro",
    title="🔍 Myth or Fact? 🧠",
    sub="People say a lot of things. Today, you check them — and you set the record straight!",
    subFr="On dit beaucoup de choses. Aujourd'hui, tu les vérifies — et tu rétablis la vérité !",
    emojis="🔍🧠🦇🐪⚡",
    goal="I can say what people believe, admit what is true, and correct a myth: “People say that…,” “It is true that…,” “Actually,…”",
    goalFr="Je peux dire ce que les gens croient, reconnaître ce qui est vrai et corriger un mythe : « People say that… », « It is true that… », « Actually,… »",
    how=[STAR,
         ["🔍 People say that… → It is true that… → Actually,…", "People say that… → It is true that… → Actually,…"],
         ["😎 Fool Jonathan with a myth you made up", "Piège Jonathan avec un mythe que tu as inventé"]],
    tutor="Lesson 27 closes Stage 2 (narrate and imagine). Stage 2 sentence target: three or more linked sentences; today the three links are the belief (People say that…), the true part (It is true that…) and the correction (Actually,… / In fact,…). Stretch sentence (slide 12, line 5): all three in ONE sentence, plus “so… I'm going to…” Language notes: “People say that” + a normal sentence (people SAY, plural); “It is true that…, but…”; “Actually” comes first, with a comma. Biggest French trap of the day: “actually” means « en réalité », NOT « actuellement » (= currently). Also: according TO; everybody believeS; I don't believe it. Every myth in this lesson is really false and every fact really true, and each “why” line gives the real fact: read it out. Recycling: the warm-up brings back Lesson 25 (predictions) and Lesson 26 (going to + persuading)."
))

# 2 ---------------------------------------------------------------- chat (recycles Lessons 25 and 26)
slides.append(slide(
    "chat",
    title="💬 Warm-Up Chat",
    sub=CHAT_SUB, subFr=CHAT_SUBFR,
    items=[
        C("Hi Hugo! What will you probably do this weekend? What definitely won't happen?",
          "Salut Hugo ! Que vas-tu probablement faire ce week-end ? Qu'est-ce qui n'arrivera pas, c'est sûr ?",
          ["I'll probably… because…", "Je vais probablement… parce que…"],
          ["I definitely won't… I might…", "C'est sûr, je ne vais pas… Je vais peut-être…"]),
        C("Last time, you built a club. Quick: convince me again to join it!",
          "La dernière fois, tu as créé un club. Vite : convaincs-moi encore de m'y inscrire !",
          ["You should join… because we're going to…", "Tu devrais rejoindre… parce que nous allons…"],
          ["Trust me, you're going to… Why don't you…?", "Crois-moi, tu vas… Pourquoi ne pas… ?"]),
        C("Is there a rumor at your school right now? Do you think it's true?",
          "Y a-t-il une rumeur dans ton collège en ce moment ? Penses-tu qu'elle est vraie ?",
          ["There's a rumor that… I think it might be…", "Il y a une rumeur qui dit que… Je pense que c'est peut-être…"],
          ["I don't believe it because…", "Je n'y crois pas parce que…"]),
        C("When you're not sure that something is true, how do you check?",
          "Quand tu n'es pas sûr qu'une chose soit vraie, comment vérifies-tu ?",
          ["I usually ask… or I look…", "En général, je demande à… ou je regarde…"],
          ["I don't believe it unless…", "Je n'y crois pas, sauf si…"])
    ],
    tutor="Recycling. Question 1 brings back Lesson 25: will probably / definitely won't / might, with a reason. Question 2 brings back Lesson 26: You should… because we're going to…, Trust me…, Why don't you…? Questions 3 and 4 lead into today (and “might be” and “unless” come back from Lessons 24 and 23). Keep the rumor question light: no names needed. After each answer, point to “Ask me back!”"
))

# 3 ---------------------------------------------------------------- vocab
slides.append(slide(
    "vocab",
    title="📚 Myth Buster Vocabulary",
    sub="Tap to flip. Read the example, then make your own sentence!",
    subFr="Touche pour retourner. Lis l'exemple, puis fais ta propre phrase !",
    items=[
        V("🐉", "myth", "Is it a myth, or is it true? Let's check.", "un mythe, une idée reçue"),
        V("✅", "fact", "It is a fact that water freezes at 0°C (32°F).", "un fait"),
        V("🗣️", "rumor", "There's a rumor that the coach is leaving, but nobody knows if it's true.", "une rumeur"),
        V("📸", "proof", "It is true that he was there: this photo is the proof.", "une preuve"),
        V("📖", "source", "A good source tells you where its information comes from.", "une source"),
        V("🧑‍🔬", "expert", "People say that she is a shark expert, and it's true: she has studied sharks for 30 years.", "un expert, une experte"),
        V("👉", "according to", "According to my teacher, the test is going to be easy.", "selon, d'après"),
        V("❗", "actually", "People think that I'm 14. Actually, I'm 12.", "en réalité (≠ actuellement !)"),
        V("☝️", "in fact", "He says that he hates vegetables. In fact, he eats them every day.", "en fait"),
        V("🔄", "turn out", "The rumor turned out to be true: we really got a new coach.", "se révéler, s'avérer"),
        V("🤥", "make up", "He didn't read that story anywhere: he made it up!", "inventer (une histoire)"),
        V("🤨", "doubt", "It sounds logical, but I doubt it.", "douter (de) ; un doute"),
    ],
    tutor="The key card is “actually”: it never means « actuellement » (that is “currently” or “right now”). Have him say two sentences: “People think that… Actually,…” Other notes: “proof” has no plural here (some proof, not “proofs”); “according to” + a person or a source, never “according to me” (say “in my opinion”); make up, made up; “doubt” has a silent b (dowt)."
))

# 4 ---------------------------------------------------------------- wheel
slides.append(slide(
    "wheel",
    title="🎡 Spin the Myth Wheel!",
    sub="Spin, then answer with at least THREE linked sentences: People say that… It's true that… But actually…",
    subFr="Fais tourner, puis réponds avec au moins TROIS phrases reliées : People say that… It's true that… But actually…",
    hub="🔍",
    items=[
        W("📱", "People say that kids today can't live without screens. Is it true for you?",
          "People say that… It's true that I…, but actually…",
          "On dit que les jeunes d'aujourd'hui ne peuvent pas vivre sans écrans. Est-ce vrai pour toi ?"),
        W("⚽", "People say that great players are born with talent. Is hard work actually more important?",
          "People say that… It's true that talent…, but actually…",
          "On dit que les grands joueurs naissent avec du talent. Le travail est-il en réalité plus important ?"),
        W("⏳", "People say that time flies when you're having fun. What's true, and what's a myth?",
          "People say that… It's true that time…, but actually…",
          "On dit que le temps passe plus vite quand on s'amuse. Qu'est-ce qui est vrai, et qu'est-ce qui est un mythe ?"),
        W("📝", "People say that teachers love giving homework. Ask Jonathan — then tell me what's actually true.",
          "People say that… Is it true that…? Actually,…",
          "On dit que les profs adorent donner des devoirs. Demande à Jonathan — puis dis-moi ce qui est vrai en réalité."),
        W("📚", "People say that you can't be good at both sports and school. Is that a myth? Give an example.",
          "People say that…, but actually… For example, I…",
          "On dit qu'on ne peut pas être bon à la fois en sport et à l'école. Est-ce un mythe ? Donne un exemple."),
        W("🥇", "People say that winning isn't important, only playing is. Do you actually agree?",
          "People say that… It's true that…, but actually, I think…",
          "On dit que l'important n'est pas de gagner, mais de participer. Es-tu vraiment d'accord ?"),
        W("😴", "People say that teenagers are lazy in the morning. What's actually going on?",
          "People say that… It's true that we…, but actually…",
          "On dit que les ados sont paresseux le matin. Que se passe-t-il en réalité ?"),
        W("🍀", "Some players have a lucky object or a lucky routine. Does luck really exist, or is it a myth?",
          "I think luck is… It's true that…, but actually…",
          "Certains joueurs ont un objet ou un rituel porte-bonheur. La chance existe-t-elle vraiment, ou est-ce un mythe ?"),
        W("🏫", "People say that school was harder for our grandparents. What do you think?",
          "People say that… It's true that they…, but actually, we…",
          "On dit que l'école était plus dure pour nos grands-parents. Qu'en penses-tu ?"),
        W("🤖", "People say that AI knows everything. Is that true? Why should you still check?",
          "People say that… It's true that AI can…, but actually…",
          "On dit que l'IA sait tout. Est-ce vrai ? Pourquoi faut-il quand même vérifier ?"),
        W("🐕", "People say that dogs are smarter than cats. What's your opinion, and what's your proof?",
          "People say that… In my opinion,… My proof is that…",
          "On dit que les chiens sont plus intelligents que les chats. Quel est ton avis, et quelle est ta preuve ?"),
        W("🧒", "What is something you believed when you were little that turned out to be false? When did you find out?",
          "When I was little, I believed that… Actually,… I found out when…",
          "Qu'est-ce que tu croyais quand tu étais petit et qui s'est révélé faux ? Quand l'as-tu découvert ?")
    ],
    tutor="These are opinions and sayings, not quiz facts: there is no right answer, only good reasoning. Three linked sentences, counted on your fingers: the belief (People say that…), the true part (It's true that…), the correction or his own view (but actually…). For the homework question, he interviews you first, then reports: “Jonathan says that…” Ask for an example each time."
))

# 5 ---------------------------------------------------------------- sort
slides.append(slide(
    "sort",
    title="🧠 Myth or Fact?",
    sub="Read the sentence. Is it a myth that people repeat, or a real fact? Then say it the right way!",
    subFr="Lis la phrase. Est-ce un mythe que les gens répètent, ou un fait réel ? Puis dis-le de la bonne façon !",
    how="MYTH → say: “People say that…, but actually, it's a myth.” · FACT → say: “It is true that…”",
    howFr="MYTHE → dis : « People say that…, but actually, it's a myth. » · FAIT → dis : « It is true that… »",
    buckets=[
        {"name": "❌ MYTH — People say it, but it's false", "rule": "Many people repeat it, but experts have shown that it's false.", "fr": "Beaucoup de gens le répètent, mais les experts ont montré que c'est faux.", "ex": "People say that…, but actually…", "c": "#E8573C"},
        {"name": "✅ FACT — It is true", "rule": "It sounds strange, but there is real proof.", "fr": "Ça paraît bizarre, mais il y a de vraies preuves.", "ex": "It is true that…", "c": "#0F8B8D"}
    ],
    items=[
        S("Bulls get angry when they see the color red.", 0,
          "Myth! Bulls can't tell red from green. Actually, it is the movement of the cape that makes them charge.",
          "Les taureaux s'énervent quand ils voient la couleur rouge.",
          "Mythe ! Les taureaux ne distinguent pas le rouge du vert. En réalité, c'est le mouvement de la cape qui les fait charger."),
        S("A goldfish has a memory of only three seconds.", 0,
          "Myth! In experiments, goldfish have remembered things for months.",
          "Un poisson rouge n'a que trois secondes de mémoire.",
          "Mythe ! Dans des expériences, des poissons rouges se sont souvenus de choses pendant des mois."),
        S("Bats are blind.", 0,
          "Myth! All bats can see. Many of them also use sound to find their way in the dark.",
          "Les chauves-souris sont aveugles.",
          "Mythe ! Toutes les chauves-souris voient. Beaucoup utilisent aussi les sons pour se repérer dans le noir."),
        S("Camels store water in their humps.", 0,
          "Myth! A camel's hump is full of fat, which gives the camel energy when there is no food.",
          "Les chameaux stockent de l'eau dans leurs bosses.",
          "Mythe ! La bosse du chameau est pleine de graisse, qui lui donne de l'énergie quand il n'y a rien à manger."),
        S("Ostriches hide their heads in the sand when they are scared.", 0,
          "Myth! A scared ostrich runs away or lies flat on the ground. From far away, its head can look buried.",
          "Les autruches cachent leur tête dans le sable quand elles ont peur.",
          "Mythe ! Une autruche qui a peur s'enfuit ou se couche à plat sur le sol. De loin, on peut croire que sa tête est enterrée."),
        S("Lightning never strikes the same place twice.", 0,
          "Myth! Tall buildings are struck again and again: the Empire State Building is hit about 20 to 25 times a year.",
          "La foudre ne tombe jamais deux fois au même endroit.",
          "Mythe ! Les grands immeubles sont frappés encore et encore : l'Empire State Building est touché 20 à 25 fois par an environ."),
        S("An octopus has three hearts.", 1,
          "Fact! Two hearts pump blood through the gills, and the third one pumps it to the rest of the body.",
          "Une pieuvre a trois cœurs.",
          "Vrai ! Deux cœurs envoient le sang dans les branchies, et le troisième l'envoie dans le reste du corps."),
        S("Honey in a closed jar almost never goes bad.", 1,
          "Fact! Honey has very little water and a lot of sugar, so germs can't grow in it. The ancient Egyptians already put jars of honey in their tombs.",
          "Dans un pot bien fermé, le miel ne se périme presque jamais.",
          "Vrai ! Le miel contient très peu d'eau et beaucoup de sucre : les microbes ne peuvent pas s'y développer. Les anciens Égyptiens déposaient déjà des pots de miel dans leurs tombes."),
        S("For scientists, a banana is a berry, but a strawberry is not.", 1,
          "Fact! In botany, a berry keeps its seeds inside and grows from one single part of a flower. A banana fits the rule; a strawberry doesn't.",
          "Pour les scientifiques, la banane est une baie, mais pas la fraise.",
          "Vrai ! En botanique, une baie garde ses graines à l'intérieur et se forme à partir d'une seule partie de la fleur. La banane respecte la règle ; la fraise, non."),
        S("The Eiffel Tower is a little taller in summer than in winter.", 1,
          "Fact! Heat makes the iron expand, so the tower gains a few centimeters in summer and loses them again in winter.",
          "La tour Eiffel est un peu plus haute en été qu'en hiver.",
          "Vrai ! La chaleur dilate le fer : la tour gagne quelques centimètres en été et les reperd en hiver."),
        S("Sharks have existed longer than trees.", 1,
          "Fact! Scientists estimate that the first sharks appeared about 450 million years ago, tens of millions of years before the first trees.",
          "Les requins existent depuis plus longtemps que les arbres.",
          "Vrai ! Les scientifiques estiment que les premiers requins sont apparus il y a environ 450 millions d'années, des dizaines de millions d'années avant les premiers arbres."),
        S("Wombats make poop in the shape of cubes.", 1,
          "Fact! Wombats, in Australia, are the only animals known to do it. Scientists think the cubes don't roll away, which helps wombats mark their territory.",
          "Les wombats font des crottes en forme de cube.",
          "Vrai ! Les wombats, en Australie, sont les seuls animaux connus à le faire. Les scientifiques pensent que les cubes ne roulent pas, ce qui aide les wombats à marquer leur territoire.")
    ],
    hint="Think like a scientist: is there proof, or did you just hear it somewhere? A story that everybody repeats is not proof!",
    hintFr="Pense comme un scientifique : y a-t-il une preuve, ou l'as-tu juste entendu quelque part ? Une histoire que tout le monde répète n'est pas une preuve !",
    doneMsg="🧠 Myth buster! Now pick your favorite myth and say all three steps: “People say that… It is true that… Actually,…”",
    doneMsgFr="🧠 Chasseur de mythes ! Maintenant, choisis ton mythe préféré et dis les trois étapes : « People say that… It is true that… Actually,… »",
    tutor="Six myths and six facts, in random order. He names the bucket, you tap it, then he says it the right way: for a myth, “People say that bats are blind, but actually, all bats can see”; for a fact, “It is true that an octopus has three hearts.” Read the real fact out loud each time: it is the model for “Actually,…” Before each tap, ask “How sure are you?” so will probably / might / can't be come back. The shark and tree dates and the lightning number are scientists' estimates and averages."
))

# 6 ---------------------------------------------------------------- builder
slides.append(slide(
    "builder",
    title="🧩 Sentence Builder: Set the Record Straight",
    sub="Tap the words in the right order. Then say it like a scientist on TV!",
    subFr="Touche les mots dans le bon ordre. Puis dis la phrase comme un scientifique à la télé !",
    rounds=[
        R("🦇", "People — say — that — bats — blind", "On — dire — que — les chauves-souris — aveugles",
          "People say that bats are blind.", "On dit que les chauves-souris sont aveugles."),
        R("👀", "Actually — no bat — completely blind", "En réalité — aucune chauve-souris — complètement aveugle",
          "Actually, no bat is completely blind.", "En réalité, aucune chauve-souris n'est complètement aveugle."),
        R("🐪", "It is true — that — camels — survive — without water — for days", "C'est vrai — que — les chameaux — survivre — sans eau — pendant des jours",
          "It is true that camels can survive without water for days.", "C'est vrai que les chameaux peuvent survivre sans eau pendant des jours."),
        R("🏜️", "In fact — a camel's hump — full of fat", "En fait — la bosse du chameau — pleine de graisse",
          "In fact, a camel's hump is full of fat.", "En fait, la bosse du chameau est pleine de graisse."),
        R("🐟", "Is — it — true — that — goldfish — have — a bad memory?", "Est-ce — vrai — que — les poissons rouges — avoir — une mauvaise mémoire ?",
          "Is it true that goldfish have a bad memory?", "Est-ce vrai que les poissons rouges ont une mauvaise mémoire ?"),
        R("🗞️", "Everybody — believe — the rumor — but — turn out — false", "Tout le monde — croire — la rumeur — mais — se révéler — fausse",
          "Everybody believed the rumor, but it turned out to be false.", "Tout le monde a cru à la rumeur, mais elle s'est révélée fausse.")
    ],
    tutor="First try = 2 ⭐. Rounds 1–2 and 3–4 are two pairs: the belief or the true part, then the correction. “Actually,” and “In fact,” come first, with a comma. Round 5 is the question (answer: no, it's a myth). Round 6 tells the story of a rumor in the past. After each pair, he does the same with another myth from the sort game."
))

# 7 ---------------------------------------------------------------- mcq
slides.append(slide(
    "mcq",
    title="🛠️ Fix the Mistake!",
    sub=MCQ_SUB, subFr=MCQ_SUBFR,
    items=[
        Q("🏠", "How do you say « Actuellement, j'habite en France »?",
          ["Actually, I live in France.", "Currently, I live in France.", "Actual, I live in France."], 1,
          "« Actuellement » is currently or right now. “Actually” means « en réalité ».",
          {0: "False friend! Actually = en réalité. « Actuellement » = currently.", 2: "“Actual” is an adjective (the actual price). « Actuellement » = currently."},
          "Comment dit-on « Actuellement, j'habite en France » ?",
          "« Actuellement » se dit currently ou right now. « Actually » veut dire « en réalité »."),
        Q("❌", "How do you say « En fait, c'est faux »?",
          ["In fact, it's false.", "In effect, it's false.", "In fact, it's falsed."], 0,
          "« En fait » is in fact or actually. And “false” is already an adjective.",
          {1: "“In effect” is not « en fait »: say in fact.", 2: "“False” never takes -d."},
          "Comment dit-on « En fait, c'est faux » ?",
          "« En fait » se dit in fact ou actually. Et « false » est déjà un adjectif."),
        Q("🐈", "You're talking about a common belief. Which sentence is correct?",
          ["People says that cats have nine lives.", "Peoples say that cats have nine lives.", "People say that cats have nine lives."], 2,
          "“People” is already plural: people say, people think, people believe.",
          {0: "“People” is plural, so no -s on the verb: people say.", 1: "“People” is already the plural of person."},
          "Tu parles d'une croyance courante. Quelle phrase est correcte ?",
          "On dit que les chats ont neuf vies. — « People » est déjà un pluriel : people say, people think, people believe."),
        Q("✅", "How do you say « C'est vrai qu'il est rapide »?",
          ["It's truth that he is fast.", "It's true that he is fast.", "It's true than he is fast."], 1,
          "True is the adjective; truth is the noun (tell the truth). And « que » here is that, not than.",
          {0: "Truth is the noun. After “it's,” use the adjective: true.", 2: "“Than” is for comparing (faster than). Here: that."},
          "Comment dit-on « C'est vrai qu'il est rapide » ?",
          "True est l'adjectif ; truth est le nom (tell the truth). Et « que » se dit ici that, pas than."),
        Q("🌍", "How do you say « Tout le monde croit que c'est vrai »?",
          ["Everybody believes that it's true.", "Everybody believe that it's true.", "All the world believes that it's true."], 0,
          "“Everybody” takes a singular verb: everybody believes, everybody knows.",
          {1: "Everybody = he / she form: believes, with -s.", 2: "French trap (« tout le monde »): English says everybody or everyone."},
          "Comment dit-on « Tout le monde croit que c'est vrai » ?",
          "« Everybody » prend un verbe au singulier : everybody believes, everybody knows."),
        Q("🔬", "How do you say « D'après les scientifiques, c'est un mythe »?",
          ["According scientists, it's a myth.", "After the scientists, it's a myth.", "According to scientists, it's a myth."], 2,
          "« D'après » and « selon » are according TO.",
          {0: "Don't forget “to”: according to scientists.", 1: "French trap (« d'après »): “after” is only for time."},
          "Comment dit-on « D'après les scientifiques, c'est un mythe » ?",
          "« D'après » et « selon » se disent according TO."),
        Q("🤨", "Somebody tells you a strange story. How do you say « Je n'y crois pas »?",
          ["I don't believe to it.", "I don't believe it.", "I don't believe there."], 1,
          "believe + it, with no preposition: I believe it, I don't believe it.",
          {0: "No “to” after believe: I don't believe it.", 2: "French trap (« y »): here « y » is simply it."},
          "Quelqu'un te raconte une histoire bizarre. Comment dit-on « Je n'y crois pas » ?",
          "believe + it, sans préposition : I believe it, I don't believe it.")
    ],
    tutor="Ask him to say the correct sentence out loud, then make a new one with the same rule (Currently, I'm learning…; People say that…; According to my coach,…). Question 1 is the famous false friend: test it again at the end of the lesson. “Cats have nine lives” is a saying, not a fact: a good moment for “People say that…, but actually…”"
))

# 8 ---------------------------------------------------------------- tot
slides.append(slide(
    "tot",
    title="⚖️ Would You Rather? Truth Edition",
    sub="Pick one — and explain it in three steps!",
    subFr="Choisis — et explique en trois étapes !",
    frame="People say that…, and it's true that…, but actually, I'd rather… because…",
    frameFr="On dit que…, et c'est vrai que…, mais en réalité, je préférerais… parce que…",
    items=[
        T(["📢", "Know the truth about every rumor at school", "Connaître la vérité sur toutes les rumeurs du collège"],
          ["🙉", "Never hear a rumor again", "Ne plus jamais entendre une seule rumeur"]),
        T(["🌈", "Believe a wonderful story that is false", "Croire une histoire merveilleuse qui est fausse"],
          ["📏", "Know a boring fact that is true", "Connaître un fait ennuyeux qui est vrai"]),
        T(["🏰", "Make up a funny legend about your town", "Inventer une légende amusante sur ta ville"],
          ["🔎", "Discover the true story behind an old legend", "Découvrir la vraie histoire derrière une vieille légende"]),
        T(["📚", "Own a book with the answer to every question", "Avoir un livre avec la réponse à toutes les questions"],
          ["🧑‍🤝‍🧑", "Have a friend who always tells you the truth", "Avoir un ami qui te dit toujours la vérité"]),
        T(["👣", "Find proof that a famous monster is real", "Trouver la preuve qu'un monstre célèbre existe vraiment"],
          ["🧪", "Prove that the monster is only a myth", "Prouver que ce monstre n'est qu'un mythe"]),
        T(["🎯", "Always be right, but nobody believes you", "Avoir toujours raison, mais personne ne te croit"],
          ["🤷", "Be wrong sometimes, but everybody trusts you", "Te tromper parfois, mais tout le monde te fait confiance"])
    ],
    tutor="The frame is the whole lesson in one sentence: what people say, the true part, then his real choice with a reason. Model it: “People say that the truth is always best, and it's true that lies cause problems, but actually, I'd rather never hear a rumor again because rumors hurt people.” You take the other side and use the same three steps."
))

# 9 ---------------------------------------------------------------- tos
slides.append(slide(
    "tos",
    title="🏛️ True or Silly? Soccer & History",
    sub="Everybody has heard these. But which ones are actually true?",
    subFr="Tout le monde a déjà entendu ces histoires. Mais lesquelles sont vraies en réalité ?",
    items=[
        F("⚽", "In the first World Cup final, in 1930, the two teams played with two different balls.",
          "Lors de la première finale de Coupe du monde, en 1930, les deux équipes ont joué avec deux ballons différents.", True,
          "Each team wanted its own ball! So they used Argentina's ball in the first half and Uruguay's ball in the second half.",
          "Chaque équipe voulait son propre ballon ! On a donc utilisé celui de l'Argentine en première mi-temps et celui de l'Uruguay en deuxième."),
        F("📏", "In soccer, the ball is out as soon as it touches the line.",
          "Au foot, le ballon est sorti dès qu'il touche la ligne.", False,
          "The lines are part of the field. The ball is out only when ALL of it has crossed ALL of the line.",
          "Les lignes font partie du terrain. Le ballon n'est sorti que lorsqu'il a ENTIÈREMENT franchi la ligne."),
        F("🍰", "Queen Marie Antoinette said, “Let them eat cake,” when she heard that the people had no bread.",
          "La reine Marie-Antoinette a dit « Qu'ils mangent de la brioche ! » en apprenant que le peuple n'avait plus de pain.", False,
          "People say that she said it, but actually historians have found no proof at all. The sentence was already in a book by Rousseau, written when she was still a child.",
          "On dit qu'elle l'a dit, mais en réalité les historiens n'en ont trouvé aucune preuve. La phrase figurait déjà dans un livre de Rousseau, écrit quand elle était encore enfant."),
        F("🌙", "Cleopatra lived closer in time to the first Moon landing than to the building of the Great Pyramid.",
          "Cléopâtre a vécu plus près, dans le temps, du premier pas sur la Lune que de la construction de la Grande Pyramide.", True,
          "The Great Pyramid was built about 2,500 years before Cleopatra was born. The Moon landing came about 2,000 years after she died.",
          "La Grande Pyramide a été construite environ 2 500 ans avant la naissance de Cléopâtre. Le premier pas sur la Lune a eu lieu environ 2 000 ans après sa mort."),
        F("⛑️", "Viking warriors wore helmets with horns.",
          "Les guerriers vikings portaient des casques à cornes.", False,
          "No Viking helmet with horns has ever been found. The horns became famous through opera costumes of the 1800s.",
          "On n'a jamais retrouvé de casque viking à cornes. Les cornes sont devenues célèbres grâce à des costumes d'opéra du XIXe siècle."),
        F("🧮", "Albert Einstein was bad at math when he was in school.",
          "Albert Einstein était nul en maths à l'école.", False,
          "He was excellent at math! As a young teenager, he was already doing very advanced math.",
          "Il était excellent en maths ! Jeune adolescent, il faisait déjà des mathématiques de très haut niveau."),
        F("⏱️", "The shortest war in history lasted less than one hour.",
          "La guerre la plus courte de l'histoire a duré moins d'une heure.", True,
          "In 1896, a war between Britain and Zanzibar lasted about 40 minutes.",
          "En 1896, une guerre entre la Grande-Bretagne et Zanzibar a duré environ 40 minutes."),
        F("🧟", "In the famous novel, Frankenstein is the name of the monster.",
          "Dans le célèbre roman, Frankenstein est le nom du monstre.", False,
          "Frankenstein is the scientist, Victor Frankenstein. In Mary Shelley's novel (1818), the creature has no name.",
          "Frankenstein, c'est le savant, Victor Frankenstein. Dans le roman de Mary Shelley (1818), la créature n'a pas de nom.")
    ],
    done="🏛️ Nobody can fool you now!",
    doneFr="🏛️ Plus personne ne peut te piéger !",
    tutor="After each card, he says it the right way: “People say that Einstein was bad at math, but actually, he was excellent.” / “It is true that the shortest war lasted less than an hour.” Dates for you: the Great Pyramid, about 2560 BC; Cleopatra, 69–30 BC; the Moon landing, 1969; the war between Britain and Zanzibar, August 27, 1896 (38 to 45 minutes, depending on the source); Rousseau wrote the “cake” line around 1765, when Marie Antoinette was nine and still living in Austria. The 1930 final is a long-established story, not a recent result."
))

# 10 ---------------------------------------------------------------- plan
slides.append(slide(
    "plan",
    title="💥 Bust the Myth!",
    sub="Choose one for each part. Read your report — then say it again in your OWN words, and add the real fact!",
    subFr="Choisis une option par partie. Lis ton rapport — puis redis-le avec TES mots, et ajoute le vrai fait !",
    parts=[
        P("🗣️", "The myth", "Le mythe", "People say that", "On dit que",
          [["🐂", "bulls hate the color red.", "les taureaux détestent le rouge."],
           ["🐟", "goldfish forget everything in three seconds.", "les poissons rouges oublient tout en trois secondes."],
           ["🦇", "bats are blind.", "les chauves-souris sont aveugles."],
           ["⚡", "lightning never strikes the same place twice.", "la foudre ne tombe jamais deux fois au même endroit."]]),
        P("🤏", "The true part", "La part de vrai", "It is true that", "C'est vrai que",
          [["👥", "a lot of people believe it.", "beaucoup de gens y croient."],
           ["🧠", "it sounds logical.", "ça paraît logique."],
           ["🌐", "you can read it all over the internet.", "ça se lit partout sur Internet."],
           ["👨‍👩‍👧", "even some adults repeat it.", "même certains adultes le répètent."]]),
        P("❗", "The truth", "La vérité", "Actually,", "En réalité,",
          [["🔬", "experts have shown that it is false.", "les experts ont montré que c'est faux."],
           ["🐉", "it is only a myth.", "ce n'est qu'un mythe."],
           ["🔎", "nobody has ever found any proof of it.", "personne n'en a jamais trouvé la moindre preuve."],
           ["📖", "the real story is very different.", "la vraie histoire est très différente."]]),
        P("✅", "My plan", "Mon plan", "So before I believe a story, I am going to", "Alors, avant de croire une histoire, je vais",
          [["📚", "check two different sources.", "vérifier deux sources différentes."],
           ["🧑‍🔬", "ask an expert.", "demander à un expert."],
           ["📸", "look for real proof.", "chercher de vraies preuves."],
           ["❓", "ask, “Who said that, and how do they know?”", "demander : « Qui a dit ça, et comment le sait-il ? »"]])
    ],
    tutor="Every combination is true: the four myths are all really false, and the other parts fit any of them. Four linked sentences: People say that… → It is true that… → Actually,… → So… I am going to… (Lesson 26). Then he says it again WITHOUT reading and adds the real fact for his myth: bulls can't tell red from green and follow the cape's movement; goldfish remember for months; all bats can see; tall buildings are struck many times a year."
))

# 11 ---------------------------------------------------------------- ttl
slides.append(slide(
    "ttl",
    title="😎 Two Truths and a Lie",
    sub="Practice round first — find Ruby's lie! Use what you learned today.",
    subFr="D'abord un entraînement — trouve le mensonge de Ruby ! Utilise ce que tu as appris aujourd'hui.",
    example={
        "who": "Ruby, 13, from Salt Lake City",
        "lines": ["People say that I look like my mom, and it's true: we have the same smile.",
                  "I have a goldfish, and it actually knows when it's time to eat: it swims to the top.",
                  "My uncle found a real Viking helmet with two big horns, and experts say that it is 1,000 years old."],
        "lie": 2,
        "why": "Remember the Viking card: no Viking helmet with horns has ever been found. So this “real” one can't be real — she made it up!",
        "linesFr": ["On dit que je ressemble à ma mère, et c'est vrai : on a le même sourire.",
                    "J'ai un poisson rouge, et il sait vraiment quand c'est l'heure de manger : il monte à la surface.",
                    "Mon oncle a trouvé un vrai casque viking avec deux grandes cornes, et les experts disent qu'il a 1 000 ans."],
        "whyFr": "Souviens-toi de la carte sur les Vikings : on n'a jamais retrouvé de casque viking à cornes. Donc ce « vrai » casque ne peut pas être vrai — elle l'a inventé !"},
    turn="Your turn! Tell Jonathan 3 “facts” about animals, sports, or yourself (2 true, 1 myth that you made up). Start with “It is true that…” or “People say that…”",
    turnFr="À toi ! Dis à Jonathan 3 « faits » sur les animaux, le sport ou toi-même (2 vrais, 1 mythe que tu as inventé). Commence par « It is true that… » ou « People say that… »",
    tutor="The goldfish line is believable on purpose (goldfish do remember). Then he tells you his 3 “facts.” Think out loud with today's language (“It might be true that… Actually, I doubt it because…”), guess, then tap the right button. Swap and give him 3 of yours. If he states a real-world “fact” that you can't check on the spot, say so: “I'm going to check two sources!”"
))

# 12 ---------------------------------------------------------------- talk
slides.append(slide(
    "talk",
    title="🎤 Myth Buster Challenge",
    sub="Choose a myth from today (or your own) and bust it in one minute. Line 5 is your stretch sentence. Can you check all six?",
    subFr="Choisis un mythe du jour (ou le tien) et démonte-le en une minute. La ligne 5 est ta phrase défi. Peux-tu tout cocher ?",
    items=[
        ["Present the myth: “People say that…” or “Everybody believes that…”", "Présente le mythe : « People say that… » ou « Everybody believes that… »"],
        ["Admit the true part: “It is true that…”", "Reconnais la part de vrai : « It is true that… »"],
        ["Correct it: “Actually,…” or “In fact,…”", "Corrige : « Actually,… » ou « In fact,… »"],
        ["Give your proof: “According to…” or “Experts have shown that…”", "Donne ta preuve : « According to… » ou « Experts have shown that… »"],
        ["⭐ Stretch sentence: “People say that…, and it is true that…, but actually…, so before I believe a story, I'm going to…”", "⭐ Phrase défi : « People say that…, and it is true that…, but actually…, so before I believe a story, I'm going to… »"],
        ["Test Jonathan: “Is it true that…?” Then tell him if he's right.", "Teste Jonathan : « Is it true that…? » Puis dis-lui s'il a raison."]
    ],
    tutor="Tap each line when he does it (+1 ⭐). Stretch sentence model, if he needs one: “People say that camels store water in their humps, and it is true that they can survive for days without drinking, but actually the hump is full of fat, so before I believe a story, I'm going to check it.” Belief, true part, correction and plan in one sentence: the longest of Stage 2, and the exact shape of a debate argument for next week. He leads; do not feed him lines. Note 2–3 mistakes (watch for “actually” used for « actuellement », “people says,” “according scientists”) to fix at the end."
))

# 13 ---------------------------------------------------------------- victory
slides.append(slide(
    "victory",
    title="🏆 Myth Buster, Hugo!",
    sub="You don't believe everything you hear — and you can explain why in English!",
    subFr="Tu ne crois pas tout ce qu'on te dit — et tu sais expliquer pourquoi en anglais !",
    tiers=TIERS,
    msg="See you next week! Next time: The Big Debate — pick a side and defend it like a pro: firstly, however, in conclusion!",
    msgFr="À la semaine prochaine ! La prochaine fois : le grand débat — choisis ton camp et défends-le comme un pro : firstly, however, in conclusion !",
    tutor="End of Stage 2 (narrate and imagine): tell him what he can do now that he couldn't in Lesson 22 (tell a story, chain ifs, deduce, predict, persuade, correct a myth, all in three or more linked sentences). Next lesson opens Stage 3 (persuade): The Big Debate, with firstly, however, in conclusion. Before he leaves, the false-friend check: “How do you say « actuellement »? And what does “actually” mean?”"
))

if __name__ == '__main__':
    write_lesson(27, "Myth or Fact?", "Hugo_Lesson27_MythOrFact.html", slides)
