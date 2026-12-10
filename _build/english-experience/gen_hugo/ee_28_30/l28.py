# Hugo, Lesson 28 — The Big Debate (Fri May 7, 2027)
# Opens Stage 3 (persuade). Target: a short speech he leads, held together by
# firstly / secondly / what's more / however / in conclusion.
# Recycles Lesson 26 (going to; persuading) and Lesson 27 (People say that…, It is true that…, Actually…).
import sys
sys.path.insert(0, '/home/claude/ee-src/_build/english-experience/gen_hugo/ee_28_30')
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append({
    "type": "intro", "min": 2,
    "title": "🗣️ The Big Debate ⚖️",
    "sub": "One topic, two sides, one winner. Build your speech step by step!",
    "subFr": "Un sujet, deux camps, un gagnant. Construis ton discours étape par étape !",
    "emojis": "🗣️⚖️🏫⚽🏆",
    "goal": "I can argue for or against an idea in a short speech with firstly, secondly, however, and in conclusion.",
    "goalFr": "Je peux défendre ou critiquer une idée dans un petit discours avec firstly, secondly, however et in conclusion.",
    "how": [STAR,
            ["🪜 Firstly → Secondly → However → In conclusion", "Firstly → Secondly → However → In conclusion"],
            ["😎 Fool Jonathan with a fake opinion", "Piège Jonathan avec une fausse opinion"]],
    "tutor": "Lesson 28 opens Stage 3 (persuade). Stage 3 target: a short talk that HE leads, four linked sentences or more, in a clear order. Today's tools: Firstly, / Secondly, / What's more, (one more reason) · However, / On the other hand, (the other side) · In conclusion, / To conclude, (the final decision). Lesson 20 gave him one long sentence with because and although; today each idea gets its own sentence and a signpost word. Stretch moment (slide 12, line 6): a closing statement of three sentences. Recycled from Lessons 26 and 27 in the warm-up, on slide 8 and on slide 10: going to, persuading, and People say that… / It is true that… / Actually… French traps: “at first” (au début) is not “firstly” (premièrement); “on the other hand,” never “in the other hand”; “I am in favor OF”; “I think so,” never “I think yes”; « assister à » = attend; and an “argument” is also a fight between two people. Say the comma after each signpost word: a short pause makes him sound like a speaker."
})

# 2 ---------------------------------------------------------------- chat (recycles Lessons 26 and 27)
slides.append({
    "type": "chat", "min": 4,
    "title": "💬 Warm-Up Chat",
    "sub": CHAT_SUB, "subFr": CHAT_SUBFR,
    "items": [
        C("Hey Hugo! What are you going to do this weekend? Persuade me that it's a great plan!",
          "Salut Hugo ! Que vas-tu faire ce week-end ? Persuade-moi que c'est un super programme !",
          ["I'm going to… You should try it because…", "Je vais… Tu devrais essayer parce que…"],
          ["I'm not going to… because… I'm going to… instead.", "Je ne vais pas… parce que… Je vais plutôt…"]),
        C("People say that goalkeepers are the craziest players on a team. Myth or fact?",
          "On dit que les gardiens de but sont les joueurs les plus fous d'une équipe. Mythe ou réalité ?",
          ["People say that…, and it is true that… Actually,…", "On dit que…, et c'est vrai que… En réalité,…"],
          ["I think it's a myth because…", "Je pense que c'est un mythe parce que…"]),
        C("Imagine your own club again. Who are you going to recruit first: a striker, a defender, or a goalkeeper?",
          "Imagine de nouveau ton propre club. Qui vas-tu recruter en premier : un attaquant, un défenseur ou un gardien ?",
          ["I'm going to recruit a… first because…", "Je vais d'abord recruter un… parce que…"],
          ["People say that strikers win games. Actually, I think…", "On dit que ce sont les attaquants qui font gagner les matchs. En réalité, je pense que…"]),
        C("Do you ever argue about soccer with your friends? Who usually wins?",
          "Est-ce qu'il t'arrive de te chamailler avec tes amis à propos de foot ? Qui gagne, en général ?",
          ["Yes, we argue about… I usually win because…", "Oui, on se chamaille à propos de… En général, je gagne parce que…"],
          ["Not really. We usually agree that…", "Pas vraiment. En général, on est d'accord pour dire que…"])
    ],
    "tutor": "Recycling. Question 1 = Lesson 26 (going to + persuading). Questions 2 and 3 = Lesson 27 (People say that…, It is true that…, Actually…) with words from Lessons 18 and 22 (goalkeeper, striker, defender). Question 4 leads into today: “argue” is the verb, “an argument” is the noun. After each answer, point to “Ask me back!”"
})

# 3 ---------------------------------------------------------------- vocab
slides.append({
    "type": "vocab", "min": 5,
    "title": "⚖️ Debate Vocabulary",
    "sub": "Tap to flip. Read the example, then make your own sentence!",
    "subFr": "Touche pour retourner. Lis l'exemple, puis fais ta propre phrase !",
    "items": [
        V("📌", "topic", "Today's topic is homework: are you for or against it?", "un sujet"),
        V("💬", "argument", "That's a strong argument, but I have a better one.", "un argument (attention : « an argument », c'est aussi une dispute)"),
        V("🆚", "opponent", "My opponent spoke first, and then it was my turn.", "un adversaire"),
        V("👥", "audience", "The audience clapped at the end of my speech.", "le public"),
        V("🧑‍⚖️", "judge", "The judge listens to both sides and picks the winner.", "un juge"),
        V("👍", "in favor of", "I'm in favor of a longer lunch break.", "pour / en faveur de"),
        V("👎", "against", "She is against homework on weekends.", "contre"),
        V("🚫", "ban", "Some coaches ban phones in the locker room.", "interdire"),
        V("✅", "allow", "Many parents allow one hour of gaming on school days.", "autoriser / permettre"),
        V("🤝", "fair", "It's not fair: the other team had more time than us!", "juste / équitable"),
        V("👀", "point of view", "From my point of view, uniforms are a good idea.", "un point de vue"),
        V("🗳️", "vote", "At the end of the debate, the audience votes.", "voter")
    ],
    "tutor": "False friends: “audience” = le public (the people who listen), and “an argument” is a reason in a debate AND a fight with words (“I had an argument with my brother”). “In favor of” takes OF: in favor of the rule. “Allow” takes a person + to: “The coach allows us to drink water.” Ask him for one sentence with “in favor of” and one with “against.” Locker room comes back from Lesson 22."
})

# 4 ---------------------------------------------------------------- wheel
slides.append({
    "type": "wheel", "min": 6,
    "title": "🎡 Spin the Debate Wheel!",
    "sub": "Spin, then give a mini-speech of at least FOUR sentences: your side, Firstly…, However…, In conclusion…",
    "subFr": "Fais tourner, puis fais un mini-discours d'au moins QUATRE phrases : ton camp, Firstly…, However…, In conclusion…",
    "hub": "⚖️",
    "items": [
        W("👔", "Should students wear a school uniform?", "I'm in favor of / against uniforms. Firstly,… However,… In conclusion,…", "Les élèves devraient-ils porter un uniforme ?"),
        W("⏰", "Should school start at 9 a.m. instead of 8 a.m.?", "I'm in favor of a later start. Firstly,… However,… In conclusion,…", "Les cours devraient-ils commencer à 9 h au lieu de 8 h ?"),
        W("📝", "Should students give grades to their teachers?", "I think students should / shouldn't… Firstly,… However,…", "Les élèves devraient-ils noter leurs professeurs ?"),
        W("🥅", "Should a tied final go straight to penalty kicks, with no extra time?", "I'm in favor of / against that rule. Firstly,… However,…", "Une finale à égalité devrait-elle passer directement aux tirs au but, sans prolongation ?"),
        W("📅", "Should the school week be only four days long?", "From my point of view,… Firstly,… However,…", "La semaine d'école devrait-elle durer seulement quatre jours ?"),
        W("🎸", "Should every student learn a musical instrument at school?", "I'm against / in favor of it. Firstly,… However,…", "Tous les élèves devraient-ils apprendre un instrument de musique à l'école ?"),
        W("🏃", "Should there be P.E. every day at school?", "I think there should / shouldn't be… Firstly,… However,…", "Devrait-on avoir EPS tous les jours au collège ?"),
        W("🌙", "Should 12-year-olds be allowed to choose their own bedtime?", "I think parents should allow… Firstly,… However,…", "Les enfants de 12 ans devraient-ils avoir le droit de choisir l'heure à laquelle ils se couchent ?"),
        W("🦁", "Should zoos be banned?", "I'm in favor of / against a ban. Firstly,… However,…", "Faut-il interdire les zoos ?"),
        W("🍔", "Should the school cafeteria serve burgers and fries every Friday?", "I'm in favor of it. Firstly,… However, it is true that…", "La cantine devrait-elle servir des burgers et des frites tous les vendredis ?"),
        W("🗳️", "Should 12-year-olds be allowed to vote for the mayor of their town?", "I think they should / shouldn't vote. Firstly,… However,…", "Les enfants de 12 ans devraient-ils avoir le droit de voter pour élire le maire de leur ville ?"),
        W("🎭", "Should a player who fakes a foul get a red card?", "I think it's fair / not fair. Firstly,… However,…", "Un joueur qui simule une faute devrait-il recevoir un carton rouge ?")
    ],
    "tutor": "Stage 3 raises the bar again: FOUR sentences, each with its own job. Count them on your fingers: his side · Firstly + a reason · However + the other side · In conclusion + his decision. If he joins everything with “and,” stop him and ask for the signpost word. After his mini-speech, take the other side for 20 seconds so he hears a real opponent, then ask: “Did I change your mind?”"
})

# 5 ---------------------------------------------------------------- sort
slides.append({
    "type": "sort", "min": 5,
    "title": "🧠 Same Way, Other Way, or the End?",
    "sub": "Read both sentences. What does the second one do? Choose the word for the blank, then say it all.",
    "subFr": "Lis les deux phrases. Que fait la deuxième ? Choisis le mot qui manque, puis dis le tout.",
    "how": "Ask yourself: Does the second sentence push the SAME way? → SECONDLY / WHAT'S MORE · Does it push the OTHER way? → HOWEVER · Is it the speaker's final decision? → IN CONCLUSION",
    "howFr": "Demande-toi : la deuxième phrase va-t-elle dans le MÊME sens ? → SECONDLY / WHAT'S MORE · Va-t-elle dans l'AUTRE sens ? → HOWEVER · Est-ce la décision finale de l'orateur ? → IN CONCLUSION",
    "buckets": [
        {"name": "➕ SECONDLY / WHAT'S MORE", "rule": "One more reason for the same side.", "fr": "Une raison de plus pour le même camp.", "ex": "Firstly, it is cheap. Secondly, it is easy.", "c": "#0F8B8D"},
        {"name": "↩️ HOWEVER", "rule": "The other side: a contrast.", "fr": "L'autre camp : un contraste.", "ex": "It is cheap. However, it is ugly.", "c": "#E8573C"},
        {"name": "🏁 IN CONCLUSION", "rule": "The end: the speaker's final decision.", "fr": "La fin : la décision finale de l'orateur.", "ex": "In conclusion, I vote yes.", "c": "#7c3aed"}
    ],
    "items": [
        S("Firstly, a uniform saves time in the morning. ___, it costs less than fashionable clothes.", 0,
          "Saving time and costing less are two reasons FOR uniforms → Secondly, / What's more,",
          "Premièrement, un uniforme fait gagner du temps le matin. ___, il coûte moins cher que des vêtements à la mode.",
          "Gagner du temps et coûter moins cher, ce sont deux raisons POUR l'uniforme → Secondly, / What's more,"),
        S("Tired students cannot focus in class. ___, they forget what they learn.", 0,
          "Two problems that go the same way → What's more, / Secondly,",
          "Les élèves fatigués n'arrivent pas à se concentrer en classe. ___, ils oublient ce qu'ils apprennent.",
          "Deux problèmes qui vont dans le même sens → What's more, / Secondly,"),
        S("A longer lunch break gives us time to eat slowly. ___, it gives us time to play soccer.", 0,
          "Two good things about a longer break → What's more, / Secondly,",
          "Une pause déjeuner plus longue nous laisse le temps de manger lentement. ___, elle nous laisse le temps de jouer au foot.",
          "Deux avantages d'une pause plus longue → What's more, / Secondly,"),
        S("Penalty kicks are exciting for the audience. ___, the players do not get as tired as in extra time.", 0,
          "Exciting AND less tiring: two reasons for penalty kicks → What's more, / Secondly,",
          "Les tirs au but sont passionnants pour le public. ___, les joueurs se fatiguent moins qu'en prolongation.",
          "Passionnants ET moins fatigants : deux raisons pour les tirs au but → What's more, / Secondly,"),
        S("A uniform is cheap and practical. ___, many students find it boring.", 1,
          "Good news, then bad news: the second sentence goes the other way → However,",
          "Un uniforme, c'est pratique et pas cher. ___, beaucoup d'élèves le trouvent ennuyeux.",
          "Une bonne nouvelle, puis une mauvaise : la deuxième phrase va dans l'autre sens → However,"),
        S("Starting school at nine sounds great. ___, the school day would finish later.", 1,
          "A good point, then a downside → However,",
          "Commencer les cours à neuf heures, ça a l'air génial. ___, la journée finirait plus tard.",
          "Un point positif, puis un inconvénient → However,"),
        S("As a fan, I love penalty kicks. ___, they are not always fair for the better team.", 1,
          "“I love them” against “not always fair”: a contrast → However,",
          "En tant que supporter, j'adore les tirs au but. ___, ils ne sont pas toujours justes pour la meilleure équipe.",
          "« Je les adore » face à « pas toujours justes » : un contraste → However,"),
        S("My opponent says that homework is useless. ___, a little practice helps before a test.", 1,
          "The speaker answers the opponent with the opposite idea → However,",
          "Mon adversaire dit que les devoirs ne servent à rien. ___, un peu d'entraînement aide avant un contrôle.",
          "L'orateur répond à son adversaire par l'idée contraire → However,"),
        S("It costs less, it saves time, and students like it. ___, the school should say yes.", 2,
          "Three reasons, and then the final decision → In conclusion,",
          "Ça coûte moins cher, ça fait gagner du temps et ça plaît aux élèves. ___, le collège devrait dire oui.",
          "Trois raisons, puis la décision finale → In conclusion,"),
        S("I have listened to both sides, and now I must decide. ___, I vote against the ban.", 2,
          "“Now I must decide”: here comes the final decision → In conclusion,",
          "J'ai écouté les deux camps, et maintenant je dois décider. ___, je vote contre l'interdiction.",
          "« Maintenant je dois décider » : voici la décision finale → In conclusion,"),
        S("I have given you my two reasons and my answer to the other side. ___, weekends should be free of homework.", 2,
          "The reasons are finished; this is the end of the speech → In conclusion,",
          "Je vous ai donné mes deux raisons et ma réponse à l'autre camp. ___, les week-ends devraient être sans devoirs.",
          "Les raisons sont terminées ; c'est la fin du discours → In conclusion,"),
        S("So, what is my final point of view? ___, every school needs a longer break.", 2,
          "He asks for his own final point of view and gives it → In conclusion,",
          "Alors, quel est mon point de vue final ? ___, tous les collèges ont besoin d'une pause plus longue.",
          "Il demande son propre point de vue final et le donne → In conclusion,")
    ],
    "hint": "Read the MEANING. Same direction → Secondly / What's more. Opposite direction → However. The final decision → In conclusion.",
    "hintFr": "Lis le SENS. Même direction → Secondly / What's more. Direction opposée → However. La décision finale → In conclusion.",
    "doneMsg": "⚖️ You can steer a speech! Now choose one card and add the next sentence yourself.",
    "doneMsgFr": "⚖️ Tu sais piloter un discours ! Maintenant, choisis une carte et ajoute toi-même la phrase suivante.",
    "tutor": "He names the bucket, you tap it, then he reads both sentences with the signpost word and a pause at the comma. In the first bucket both “Secondly,” and “What's more,” are right; let him alternate. The cards have no clue word: he has to compare the two ideas. When he hesitates, ask: “Is the second sentence good news or bad news for the same side?” The cards come in random order."
})

# 6 ---------------------------------------------------------------- builder
slides.append({
    "type": "builder", "min": 5,
    "title": "🧩 Sentence Builder: Speech Edition",
    "sub": "Tap the words in the right order. Then say it like a speaker in front of an audience!",
    "subFr": "Touche les mots dans le bon ordre. Puis dis-le comme un orateur devant un public !",
    "rounds": [
        R("😴", "Firstly — tired students — cannot focus — in class", "Premièrement — élèves fatigués — ne pas pouvoir se concentrer — en classe",
          "Firstly, tired students cannot focus in class.", "Premièrement, les élèves fatigués n'arrivent pas à se concentrer en classe."),
        R("📚", "Secondly — I — against — homework — on the weekend", "Deuxièmement — je — contre — les devoirs — le week-end",
          "Secondly, I am against homework on the weekend.", "Deuxièmement, je suis contre les devoirs le week-end."),
        R("🆚", "However — my opponent — have — a different point of view", "Cependant — mon adversaire — avoir — un point de vue différent",
          "However, my opponent has a different point of view.", "Cependant, mon adversaire a un point de vue différent."),
        R("👔", "I — in favor of — uniforms — because — save money", "Je — pour — les uniformes — parce que — faire économiser de l'argent",
          "I am in favor of uniforms because they save money.", "Je suis pour les uniformes parce qu'ils font économiser de l'argent."),
        R("🧑‍⚖️", "Which argument — the judge — find — the strongest?", "Quel argument — le juge — trouver — le plus fort ?",
          "Which argument did the judge find the strongest?", "Quel argument le juge a-t-il trouvé le plus fort ?"),
        R("🏁", "In conclusion — schools — should — allow — longer breaks", "En conclusion — les collèges — devoir — autoriser — des pauses plus longues",
          "In conclusion, schools should allow longer breaks.", "En conclusion, les collèges devraient autoriser des pauses plus longues.")
    ],
    "tutor": "First try = 2 ⭐. The signpost word has a capital letter and a comma, so it always goes first. Round 5 recycles the superlative (Lesson 18) and a past question with “did.” After each sentence, ask him for the NEXT sentence of the speech: after “Firstly,” he gives a “Secondly,”; after “However,” he answers the opponent. Rounds 1, 2, 3 and 6 read in a row make a tiny speech."
})

# 7 ---------------------------------------------------------------- mcq
slides.append({
    "type": "mcq", "min": 5,
    "title": "🛠️ Fix the Mistake!",
    "sub": MCQ_SUB, "subFr": MCQ_SUBFR,
    "items": [
        Q("1️⃣", "You start your speech with your first reason. Which sentence is correct?",
          ["At first, uniforms save money.", "Firstly, uniforms save money.", "In first, uniforms save money."], 1,
          "“Firstly,” (or “First,”) introduces reason number one.",
          {0: "“At first” means « au début », when things changed later: “At first, I was nervous.”", 2: "“In first” doesn't exist. Say “Firstly,” or “First,”."},
          "Tu commences ton discours par ta première raison. Quelle phrase est correcte ?",
          "Premièrement, les uniformes font économiser de l'argent. — « Firstly, » (ou « First, ») présente la raison numéro un."),
        Q("↩️", "How do you say « D'un autre côté, c'est cher »?",
          ["In the other hand, it is expensive.", "On the other side, it is expensive.", "On the other hand, it is expensive."], 2,
          "The expression is “on the other hand.”",
          {0: "It's ON the other hand, not “in.”", 1: "English says “hand” here: on the other hand."},
          "Comment dit-on « D'un autre côté, c'est cher » ?",
          "D'un autre côté, c'est cher. — L'expression est « on the other hand »."),
        Q("👍", "How do you say « Je suis pour cette règle »?",
          ["I am in favor of this rule.", "I am in favor to this rule.", "I am on favor of this rule."], 0,
          "in favor OF + noun.",
          {1: "The preposition is OF: in favor of.", 2: "It starts with IN: in favor of."},
          "Comment dit-on « Je suis pour cette règle » ?",
          "Je suis pour cette règle. — in favor OF + nom."),
        Q("🤔", "Jonathan asks: “Is homework useful?” How do you answer « Je pense que oui »?",
          ["I think yes.", "I think so.", "I think that yes."], 1,
          "English says “I think so” (and “I don't think so”).",
          {0: "French trap! « Je pense que oui » = I think so.", 2: "No “that yes” in English: I think so."},
          "Jonathan demande : « Is homework useful? » Comment réponds-tu « Je pense que oui » ?",
          "Je pense que oui. — L'anglais dit « I think so » (et « I don't think so »)."),
        Q("🎟️", "How do you say « J'ai assisté à un débat au collège »?",
          ["I assisted to a debate at school.", "I assisted a debate at school.", "I attended a debate at school."], 2,
          "« Assister à » = attend. “Assist” means help.",
          {0: "False friend! “Assist” means help. « Assister à » = attend.", 1: "“I assisted a debate” would mean you helped it. Say “attended.”"},
          "Comment dit-on « J'ai assisté à un débat au collège » ?",
          "J'ai assisté à un débat au collège. — « Assister à » = attend. « Assist » veut dire aider."),
        Q("🚫", "Your conclusion is a piece of advice. Which sentence is correct?",
          ["Schools should ban homework on weekends.", "Schools should to ban homework on weekends.", "Schools should banning homework on weekends."], 0,
          "should + base verb: should ban.",
          {1: "No “to” after “should”: should ban.", 2: "After “should,” use the base verb, not -ing."},
          "Ta conclusion est un conseil. Quelle phrase est correcte ?",
          "Les écoles devraient interdire les devoirs le week-end. — should + verbe de base : should ban."),
        Q("🏁", "How do you say « Pour conclure, je vote contre »?",
          ["For conclude, I vote against.", "To conclude, I vote against it.", "For to conclude, I vote against it."], 1,
          "“To conclude,” or “In conclusion,” — and “against” needs an object: against it.",
          {0: "« Pour » + verb = TO + verb: To conclude. And say “against it.”", 2: "Never “for to.” Just: To conclude,"},
          "Comment dit-on « Pour conclure, je vote contre » ?",
          "Pour conclure, je vote contre. — « To conclude, » ou « In conclusion, » — et « against » a besoin d'un complément : against it.")
    ],
    "tutor": "Ask him to say the correct sentence out loud, then make a new one with the same rule on another topic from the wheel. Question 1 is the big one: “at first” tells a story (At first I was against uniforms, but then…), “firstly” counts reasons."
})

# 8 ---------------------------------------------------------------- tot
slides.append({
    "type": "tot", "min": 4,
    "title": "⚖️ Take a Side!",
    "sub": "Pick one and defend it in three steps. Then Jonathan is your opponent!",
    "subFr": "Choisis et défends ton choix en trois étapes. Ensuite, Jonathan est ton adversaire !",
    "frame": "I choose… Firstly,… What's more,… However, it is true that…",
    "frameFr": "Je choisis… Premièrement,… De plus,… Cependant, c'est vrai que…",
    "items": [
        T(["👔", "A school with uniforms and no homework", "Un collège avec uniforme et sans devoirs"],
          ["📚", "A school with no uniforms and homework every day", "Un collège sans uniforme et avec des devoirs tous les jours"]),
        T(["🌅", "Start school at 7 a.m. and finish at noon", "Commencer les cours à 7 h et finir à midi"],
          ["🌇", "Start school at 10 a.m. and finish at 5 p.m.", "Commencer les cours à 10 h et finir à 17 h"]),
        T(["🧑‍⚖️", "Be the judge of a big debate", "Être le juge d'un grand débat"],
          ["🎤", "Be the star speaker in a big debate", "Être l'orateur vedette d'un grand débat"]),
        T(["🥅", "A tied final decided by penalty kicks", "Une finale à égalité qui se joue aux tirs au but"],
          ["🔁", "A tied final played again the next day", "Une finale à égalité rejouée le lendemain"]),
        T(["📣", "A coach who is strict but fair", "Un entraîneur sévère mais juste"],
          ["😄", "A coach who is fun but always picks his favorite players", "Un entraîneur sympa mais qui choisit toujours ses joueurs préférés"]),
        T(["🗳️", "All the students vote for the class rules", "Tous les élèves votent pour choisir les règles de la classe"],
          ["👑", "One class president decides every rule", "Un seul délégué décide de toutes les règles"])
    ],
    "tutor": "Three steps out loud: Firstly (a reason), What's more (a second reason), However, it is true that… (he admits one good point for the other choice: Lesson 27's “It is true that…” comes back here). Then you defend the other choice in the same three steps, and he decides who would get the judge's vote."
})

# 9 ---------------------------------------------------------------- tos
slides.append({
    "type": "tos", "min": 3,
    "title": "🏛️ True or Silly? Debate Facts",
    "sub": "Real fact — or totally silly? Be the judge!",
    "subFr": "Vrai — ou complètement farfelu ? C'est toi le juge !",
    "items": [
        F("📚", "In France, written homework has been officially banned in elementary school since 1956.",
          "En France, les devoirs écrits sont officiellement interdits à l'école primaire depuis 1956.", True,
          "An official 1956 rule says so — although many teachers still give a little!",
          "Un texte officiel de 1956 le dit — même si beaucoup de professeurs en donnent encore un peu !"),
        F("🏛️", "The word “democracy” comes from an old English word.",
          "Le mot « démocratie » vient d'un vieux mot anglais.", False,
          "It comes from Greek: “demos” (the people) and “kratos” (power).",
          "Il vient du grec : « demos » (le peuple) et « kratos » (le pouvoir)."),
        F("📺", "The first TV debate between the two main candidates for U.S. president took place in 1960.",
          "Le premier débat télévisé entre les deux principaux candidats à la présidence des États-Unis a eu lieu en 1960.", True,
          "John F. Kennedy and Richard Nixon debated on TV in September 1960. France had its first one in 1974.",
          "John F. Kennedy et Richard Nixon ont débattu à la télévision en septembre 1960. La France a eu le sien en 1974."),
        F("📢", "In a school debate competition, the team that speaks the loudest wins.",
          "Dans un concours de débat scolaire, l'équipe qui parle le plus fort gagne.", False,
          "The judges score the arguments, the evidence, and how clearly you speak — not the volume!",
          "Les juges notent les arguments, les preuves et la clarté — pas le volume !"),
        F("🇬🇧", "In a London park, there is a famous corner where anyone can stand up and give a speech.",
          "Dans un parc de Londres, il y a un coin célèbre où n'importe qui peut se lever et faire un discours.", True,
          "It is called Speakers' Corner, in Hyde Park. People have given speeches there since the 1800s.",
          "Il s'appelle Speakers' Corner, à Hyde Park. On y fait des discours depuis le XIXe siècle."),
        F("👔", "In the United States, students wear a uniform in every public school.",
          "Aux États-Unis, les élèves portent un uniforme dans toutes les écoles publiques.", False,
          "Most American public schools have no uniform. Students choose their clothes, with a few rules.",
          "La plupart des écoles publiques américaines n'ont pas d'uniforme. Les élèves choisissent leurs vêtements, avec quelques règles."),
        F("🏆", "Many American high schools have a debate team that competes against other schools.",
          "Beaucoup de lycées américains ont une équipe de débat qui affronte d'autres lycées.", True,
          "Debate teams travel to tournaments and win trophies, just like sports teams.",
          "Les équipes de débat se déplacent pour des tournois et gagnent des trophées, exactement comme les équipes de sport.")
    ],
    "done": "🏛️ The judge has spoken!",
    "doneFr": "🏛️ Le juge a tranché !",
    "tutor": "After each card, one opinion question: “Is that fair?” / “Are you in favor of that?” The homework card is a good mini-debate: the 1956 rule is about WRITTEN homework in elementary school only (lessons to learn are allowed), and middle school is not concerned. Evidence and tournament come back from Lessons 7 and 12."
})

# 10 ---------------------------------------------------------------- plan
slides.append({
    "type": "plan", "min": 4,
    "title": "🎙️ Speech Lab: No Homework on Weekends!",
    "sub": "Choose one for each part and read your speech. Then give the OPPOSITE speech in your own words!",
    "subFr": "Choisis une option par partie et lis ton discours. Ensuite, fais le discours OPPOSÉ avec tes mots !",
    "parts": [
        P("1️⃣", "Reason one", "Première raison", "I am in favor of weekends without homework. Firstly,", "Je suis pour les week-ends sans devoirs. Premièrement,",
          [["😴", "students need time to rest.", "les élèves ont besoin de temps pour se reposer."],
           ["👨‍👩‍👦", "families want to spend time together.", "les familles veulent passer du temps ensemble."],
           ["⚽", "kids need time for sports and hobbies.", "les jeunes ont besoin de temps pour le sport et les loisirs."],
           ["🧠", "tired students cannot focus on Monday.", "les élèves fatigués n'arrivent pas à se concentrer le lundi."]]),
        P("2️⃣", "Reason two", "Deuxième raison", "Secondly,", "Deuxièmement,",
          [["😀", "a free weekend makes students happier.", "un week-end libre rend les élèves plus heureux."],
           ["💪", "most students already work hard all week.", "la plupart des élèves travaillent déjà dur toute la semaine."],
           ["📖", "kids can read for fun when they have free time.", "les jeunes peuvent lire pour le plaisir quand ils ont du temps libre."],
           ["🌙", "homework on Sunday night is stressful.", "les devoirs du dimanche soir, c'est stressant."]]),
        P("↩️", "The other side", "L'autre camp", "However, it is true that", "Cependant, c'est vrai que",
          [["✏️", "some students need more practice.", "certains élèves ont besoin de plus d'entraînement."],
           ["👩‍🏫", "teachers want us to remember the lessons.", "les professeurs veulent que nous retenions les leçons."],
           ["📝", "a little review can help before a test.", "une petite révision peut aider avant un contrôle."],
           ["🆚", "my opponent has one or two good arguments.", "mon adversaire a un ou deux bons arguments."]]),
        P("🏁", "Conclusion", "Conclusion", "In conclusion,", "En conclusion,",
          [["🎉", "I believe that weekends should be free.", "je crois que les week-ends devraient être libres."],
           ["🗳️", "I ask the audience to vote for my idea.", "je demande au public de voter pour mon idée."],
           ["🤝", "the fair solution is a weekend with no homework.", "la solution juste, c'est un week-end sans devoirs."],
           ["🚫", "schools should ban homework on weekends.", "les collèges devraient interdire les devoirs le week-end."]])
    ],
    "tutor": "Four signposted sentences plus the opening = today's target on one screen. He reads the speech once, then gives it again without reading. Then the real thinking: he is the OPPONENT and argues AGAINST free weekends with the same four signposts and his own ideas (you can lend him one from “The other side”). Tap “Surprise me” for a second speech to react to. The speaker says “us” and “my idea”: he is playing a role, so no real family fact is needed."
})

# 11 ---------------------------------------------------------------- ttl
slides.append({
    "type": "ttl", "min": 4,
    "title": "😎 Two Truths and a Lie",
    "sub": "Practice round first — find Wyatt's lie! Use what you learned today.",
    "subFr": "D'abord un entraînement — trouve le mensonge de Wyatt ! Utilise ce que tu as appris aujourd'hui.",
    "example": {
        "who": "Wyatt, 13, from Omaha",
        "lines": ["I'm on my school's debate team, and our last topic was the four-day school week.",
                  "I am against school uniforms. In conclusion, every student should wear one.",
                  "I was nervous in front of the audience. However, the judge voted for my team."],
        "lie": 1,
        "why": "If he is AGAINST uniforms, his conclusion can't be that every student should wear one. His speech fights with itself — that's the lie!",
        "linesFr": ["Je fais partie de l'équipe de débat de mon collège, et notre dernier sujet était la semaine de quatre jours.",
                    "Je suis contre les uniformes. En conclusion, tous les élèves devraient en porter un.",
                    "J'étais stressé devant le public. Cependant, le juge a voté pour mon équipe."],
        "whyFr": "S'il est CONTRE les uniformes, sa conclusion ne peut pas être que tous les élèves devraient en porter un. Son discours se contredit — voilà le mensonge !"},
    "turn": "Your turn! Give Jonathan 3 opinions with a reason (2 true, 1 lie). Use “Firstly,” “However,” or “In conclusion,” in each one.",
    "turnFr": "À toi ! Donne à Jonathan 3 opinions avec une raison (2 vraies, 1 fausse). Utilise « Firstly, », « However, » ou « In conclusion, » dans chacune.",
    "tutor": "His three opinions can be about school, soccer, food, games: two he really believes, one he does not. Ask a follow-up for each (“Why? Give me a second reason.”): the fake opinion usually has the weakest reasons. Guess, then tap the right button. Swap and give him three of yours."
})

# 12 ---------------------------------------------------------------- talk
slides.append({
    "type": "talk", "min": 3,
    "title": "🎤 The Big Debate",
    "sub": "Topic: “Students should choose all their school subjects.” Pick your side and speak for one minute. Line 6 is your stretch. Can you check all six?",
    "subFr": "Sujet : « Les élèves devraient choisir toutes leurs matières. » Choisis ton camp et parle pendant une minute. La ligne 6 est ton défi. Peux-tu tout cocher ?",
    "items": [
        ["Name the topic and your side: “I am in favor of… / I am against…”", "Annonce le sujet et ton camp : « I am in favor of… / I am against… »"],
        ["Give your first reason with “Firstly,”", "Donne ta première raison avec « Firstly, »"],
        ["Add a second reason with “Secondly,” or “What's more,”", "Ajoute une deuxième raison avec « Secondly, » ou « What's more, »"],
        ["Give the other side: “However, it is true that…” — then answer it.", "Donne l'autre camp : « However, it is true that… » — puis réponds-y."],
        ["Use two words from today: fair, allow, ban, opponent, point of view…", "Utilise deux mots du jour : fair, allow, ban, opponent, point of view…"],
        ["⭐ Stretch: a closing statement of THREE sentences: “In conclusion,… That is why… So I ask you to vote…”", "⭐ Défi : une conclusion en TROIS phrases : « In conclusion,… That is why… So I ask you to vote… »"]
    ],
    "tutor": "Tap each line when he does it (+1 ⭐). Stage 3 starts here: he leads a whole speech on his own; do not feed him lines. The stretch is longer than anything in Stage 2: three linked sentences in a row to close (model, if he needs one: “In conclusion, students work harder when they choose. That is why schools should allow more choice. So I ask you to vote for my side.”). Then you give a 20-second speech for the other side and he answers with one “However,…” Note 2–3 mistakes (watch for “at first,” “in the other hand,” “I am agree”) and fix them at the end."
})

# 13 ---------------------------------------------------------------- victory
slides.append({
    "type": "victory", "min": 1,
    "title": "🏆 Debate Won, Hugo!",
    "sub": "Firstly, you had reasons. Secondly, you answered your opponent. In conclusion: great speech!",
    "subFr": "Premièrement, tu avais des raisons. Deuxièmement, tu as répondu à ton adversaire. En conclusion : super discours !",
    "tiers": TIERS,
    "msg": "See you next week! Next time: Pitch It — you have one minute to sell me your best idea!",
    "msgFr": "À la semaine prochaine ! La prochaine fois : « Pitch It » — tu as une minute pour me vendre ta meilleure idée !",
    "tutor": "First lesson of Stage 3 (persuade). Next lesson: Pitch It, a one-minute pitch. Before he leaves, ask him to think of one product, app or idea he would love to sell; he will pitch it next time."
})

if __name__ == '__main__':
    write_lesson(28, "The Big Debate", 'Hugo_Lesson28_TheBigDebate.html', slides)
