# Hugo, Lesson 30 — The Press Conference (Fri May 21, 2027)
# FINALE: the last lesson of the course. Stage 3 (persuade). He is the star at an INVENTED press conference:
# captain of Silverpine FC, which has just won the cup final 2–1 against Thornfield Rovers.
# No real club, player or result. Every reporter question brings back one lesson of the year.
# The goodbye announces NO next lesson. No completion award is built here and no print styles are added:
# one design is inserted afterward into all final lessons (see the note at the bottom of this file).
import sys
sys.path.insert(0, '/home/claude/ee-src/_build/english-experience/gen_hugo/ee_28_30')
from common import *

slides = []

# 1 ---------------------------------------------------------------- intro
slides.append({
    "type": "intro", "min": 2,
    "title": "🎙️ The Press Conference 🏆",
    "sub": "You're the star tonight. The room is full of reporters — and every question is for you!",
    "subFr": "Ce soir, c'est toi la star. La salle est pleine de journalistes — et toutes les questions sont pour toi !",
    "emojis": "🎙️📸🗞️⚽🏆",
    "goal": "I can answer a reporter's questions at length — with stories, opinions, and plans — like a star at a press conference.",
    "goalFr": "Je peux répondre longuement aux questions d'un journaliste — avec des histoires, des opinions et des projets — comme une star en conférence de presse.",
    "how": [STAR,
            ["🎙️ No short answers: stories, opinions, plans", "Pas de réponses courtes : des histoires, des opinions, des projets"],
            ["🎓 Every question brings back a lesson from this year", "Chaque question fait revenir une leçon de cette année"]],
    "tutor": "Lesson 30 is the finale and the last lesson of the course. The scene is INVENTED on purpose: Hugo is the captain of Silverpine FC, which has just won the cup final 2–1 against Thornfield Rovers, and he scored the winning goal. Keep real clubs and real results out of it (if he built his own club in Lesson 26, use its name instead of Silverpine). You are the reporters. Stage 3 target: a talk that HE leads; today every answer is long. The questions review the year: past narration (Lesson 22), have done / so far and superlatives (18, 19), I think… because… although (20), the passive (21), if… will / would (23), must / might / can't be (24), will / might / going to (25, 26), People say that… Actually… (27), firstly / however / in conclusion (28), the pitch (29). Stretch moment (slide 12, line 6): he steps out of the role and looks back on his REAL year of English in five sentences or more, the longest turn of the course. French traps to listen for one last time: “I play since six years,” “we have won last night,” “if we will win,” “he said me,” “he must to be.”"
})

# 2 ---------------------------------------------------------------- chat (recycles Lessons 28 and 29)
slides.append({
    "type": "chat", "min": 4,
    "title": "💬 Warm-Up Chat",
    "sub": CHAT_SUB, "subFr": CHAT_SUBFR,
    "items": [
        C("Hi Hugo! Welcome to the finale. Quick debate: is a press conference fun or stressful for a player?",
          "Salut Hugo ! Bienvenue à la grande finale. Débat express : une conférence de presse, c'est amusant ou stressant pour un joueur ?",
          ["I think it's… Firstly,… However,…", "Je pense que c'est… Premièrement,… Cependant,…"],
          ["In conclusion, I would… because…", "En conclusion, je… parce que…"]),
        C("Pitch me your favorite lesson of this year in three sentences. Why was it the best?",
          "Vends-moi ta leçon préférée de cette année en trois phrases. Pourquoi était-ce la meilleure ?",
          ["Have you ever…? My favorite lesson let me…", "As-tu déjà… ? Ma leçon préférée m'a permis de…"],
          ["It was about… What's more,… So…", "Elle parlait de… De plus,… Alors…"]),
        C("Have you ever watched a press conference after a match? What did the player or the coach say?",
          "As-tu déjà regardé une conférence de presse après un match ? Qu'a dit le joueur ou l'entraîneur ?",
          ["Yes, I have. I watched… He said that…", "Oui. J'ai regardé… Il a dit que…"],
          ["No, I've never watched one, but I think players usually say…", "Non, je n'en ai jamais regardé, mais je pense que les joueurs disent souvent…"]),
        C("Which question would you hate to hear from a reporter?",
          "Quelle question détesterais-tu entendre de la part d'un journaliste ?",
          ["I would hate to hear “…?” because…", "Je détesterais entendre « … ? » parce que…"],
          ["If a reporter asked me that, I would say…", "Si un journaliste me demandait ça, je dirais…"])
    ],
    "tutor": "Recycling. Question 1 = Lesson 28 (firstly, however, in conclusion). Question 2 = Lesson 29 (a three-sentence pitch: hook, benefit, call to action) and starts the year in review: note which lesson he picks and use it again on slide 12. Question 3 = Lesson 19 (Have you ever…? then the past). Question 4 = Lesson 23 (if… would) and leads into today. After each answer, point to “Ask me back!”"
})

# 3 ---------------------------------------------------------------- vocab
slides.append({
    "type": "vocab", "min": 5,
    "title": "🗞️ Press Room Vocabulary",
    "sub": "Tap to flip. Read the example like a champion, then make your own sentence!",
    "subFr": "Touche pour retourner. Lis l'exemple comme un champion, puis fais ta propre phrase !",
    "items": [
        V("🎙️", "press conference", "After the final, the captain gave a press conference.", "une conférence de presse"),
        V("🧑‍💻", "reporter", "A reporter asked me about the winning goal.", "un journaliste / un reporter"),
        V("🗞️", "headline", "Tomorrow's headline: “Silverpine Wins the Cup!”", "un gros titre"),
        V("📜", "statement", "The coach made a short statement before the questions.", "une déclaration"),
        V("💬", "quote", "The reporter wrote down my best quote.", "une citation"),
        V("📢", "announce", "The club is going to announce a new player next week.", "annoncer"),
        V("🤝", "teammate", "I passed the ball to my teammate, and he scored.", "un coéquipier / une coéquipière"),
        V("😊", "proud", "I'm proud of this team: nobody gave up.", "fier / fière"),
        V("🙏", "grateful", "I'm grateful to our fans for their support.", "reconnaissant / reconnaissante"),
        V("🏅", "achievement", "Winning the cup is our biggest achievement so far.", "une réussite / un exploit"),
        V("🌟", "highlight", "The highlight of my season was the goal in the final.", "le temps fort / le meilleur moment"),
        V("🔙", "look back on", "When I look back on this year, I see a lot of progress.", "repenser à / faire le bilan de")
    ],
    "tutor": "Prepositions to drill: proud OF, grateful TO someone FOR something, look back ON. “Make a statement,” “give a press conference,” “ask a question.” The examples review the year by themselves: gave / asked / wrote / passed (past, Lesson 22), is going to announce (Lesson 26), our biggest achievement so far (Lessons 18 and 19). Have him find them. Silverpine is an invented club."
})

# 4 ---------------------------------------------------------------- wheel
slides.append({
    "type": "wheel", "min": 6,
    "title": "🎡 Spin the Reporters' Wheel!",
    "sub": "Each spin is a reporter's question. Answer like a star: at least FIVE sentences. No short answers at a press conference!",
    "subFr": "Chaque tour est une question de journaliste. Réponds comme une star : au moins CINQ phrases. Pas de réponses courtes en conférence de presse !",
    "hub": "🎙️",
    "items": [
        W("⚽", "Captain, tell us about the winning goal. What was happening, and what did you do?", "The fans were… I was… when… Then I… so…", "Capitaine, parle-nous du but de la victoire. Que se passait-il, et qu'as-tu fait ?"),
        W("📈", "What is the most important thing you have learned this season? Who taught you?", "The most important thing I have learned is… … taught me… For example,…", "Quelle est la chose la plus importante que tu aies apprise cette saison ? Qui te l'a apprise ?"),
        W("🥇", "Who is the most talented teammate you have ever played with? Describe that player.", "The most talented teammate I have ever played with is… because… One time,…", "Quel est le coéquipier le plus talentueux avec lequel tu aies joué ? Décris ce joueur."),
        W("🔮", "What are you going to do next season? What will change, and what might stay the same?", "Next season, I'm going to… I think… will… We might…", "Que vas-tu faire la saison prochaine ? Qu'est-ce qui va changer, et qu'est-ce qui pourrait rester pareil ?"),
        W("💸", "People say that you are leaving the club for a giant salary. Is it true?", "People say that… It is true that… Actually,… because…", "On dit que tu quittes le club pour un salaire énorme. Est-ce vrai ?"),
        W("🤐", "Some people say that players should not have to talk to reporters after a loss. Are you in favor of that rule?", "I'm in favor of / against that rule. Firstly,… However,… In conclusion,…", "Certains disent que les joueurs ne devraient pas être obligés de parler aux journalistes après une défaite. Es-tu pour cette règle ?"),
        W("🎉", "If you could invite any three people to the victory party, who would you invite, and what would happen?", "If I could invite anyone, I would invite… because… We would…", "Si tu pouvais inviter trois personnes, n'importe lesquelles, à la fête de la victoire, qui inviterais-tu, et que se passerait-il ?"),
        W("🕵️", "Your coach did not smile once tonight, even after the win. Why? Give us your theories!", "He must be… He might be… He can't be… because…", "Ton entraîneur n'a pas souri une seule fois ce soir, même après la victoire. Pourquoi ? Donne-nous tes théories !"),
        W("🧒", "A young fan wants to quit soccer because it is too hard. Convince that fan to keep playing!", "Have you ever…? Soccer lets you… What's more,… So don't give up!", "Un jeune supporter veut arrêter le foot parce que c'est trop dur. Persuade-le de continuer à jouer !"),
        W("🏟️", "Your club's new stadium was built this year. What is it made of, and what is it used for besides soccer?", "It was built… It is made of… It is also used for…", "Le nouveau stade de ton club a été construit cette année. En quoi est-il fait, et à quoi sert-il en dehors du foot ?"),
        W("✈️", "You have traveled a lot with the team. What is the most surprising place you have been to, and what happened there?", "The most surprising place I've been to is… We went there… One day,…", "Tu as beaucoup voyagé avec l'équipe. Quel est l'endroit le plus surprenant où tu sois allé, et que s'y est-il passé ?"),
        W("🇺🇸", "You are giving this press conference in English! How did you learn it, and what was the hardest part?", "I started learning English… ago. At first,… The hardest part was… although…", "Tu donnes cette conférence de presse en anglais ! Comment l'as-tu appris, et qu'est-ce qui a été le plus difficile ?")
    ],
    "tutor": "FIVE sentences per answer: the longest wheel of the course (count on your fingers, and hold the microphone to him until he gets there). He answers in the role of the captain and may invent everything; real memories are welcome too. Follow up like a reporter: “Can you tell us more?” “How did you feel?” Each card reviews a lesson: goal story = 22 · learned / most talented / most surprising = 18, 19 · next season = 25, 26 · rumor = 27 · the rule = 28 · party = 23 · the coach = 24 · young fan = 29 · stadium = 21 · the last card is about his real English: let him be proud. If he names a real club or a real match, let him talk, but do not confirm or correct real scores."
})

# 5 ---------------------------------------------------------------- sort
slides.append({
    "type": "sort", "min": 5,
    "title": "🧠 Finished, Up to Now, or Next?",
    "sub": "The captain is talking to the press. Read the sentence and the verb in ( ). Which form fills the blank? Then say the full sentence!",
    "subFr": "Le capitaine parle à la presse. Lis la phrase et le verbe entre ( ). Quelle forme complète la phrase ? Puis dis la phrase entière !",
    "how": "Ask yourself: Is that time finished? → PAST SIMPLE · Does it link the past to NOW? → HAVE / HAS + participle · Is it still ahead of us? → WILL / GOING TO",
    "howFr": "Demande-toi : ce moment est-il terminé ? → PRÉTÉRIT · Est-ce que ça relie le passé à MAINTENANT ? → HAVE / HAS + participe · Est-ce encore devant nous ? → WILL / GOING TO",
    "buckets": [
        {"name": "📅 FINISHED — past simple", "rule": "A finished time: it happened, and that time is over.", "fr": "Un moment terminé : c'est arrivé, et ce moment est fini.", "ex": "We won last night.", "c": "#E8573C"},
        {"name": "🔗 UP TO NOW — have / has + participle", "rule": "From the past up to now: so far, ever, never, for three years.", "fr": "Du passé jusqu'à maintenant : so far, ever, never, for three years.", "ex": "I have scored ten goals so far.", "c": "#0F8B8D"},
        {"name": "🔮 WHAT'S NEXT — will / going to", "rule": "Still ahead of us: a plan, a promise, a prediction.", "fr": "Encore devant nous : un projet, une promesse, une prédiction.", "ex": "We are going to celebrate.", "c": "#7c3aed"}
    ],
    "items": [
        S("Last night, we ___ (beat) Thornfield Rovers 2–1 in the final.", 0,
          "“Last night” is finished → BEAT (irregular: beat, beat).",
          "Hier soir, nous ___ (battre) Thornfield Rovers 2–1 en finale.",
          "« Last night » est terminé → BEAT (irrégulier : beat, beat)."),
        S("When I was six, I ___ (want) to be a goalkeeper, not a striker.", 0,
          "“When I was six” is a finished time → WANTED.",
          "Quand j'avais six ans, je ___ (vouloir) être gardien, pas attaquant.",
          "« When I was six » est un moment terminé → WANTED."),
        S("The coach ___ (send) me on in the 60th minute, and I scored ten minutes later.", 0,
          "One action in the story of the final, which is over → SENT.",
          "L'entraîneur m'___ (faire entrer) à la 60e minute, et j'ai marqué dix minutes plus tard.",
          "Une action dans l'histoire de la finale, qui est terminée → SENT."),
        S("Two years ago, nobody ___ (know) the name of our club.", 0,
          "“Two years ago” is finished → KNEW.",
          "Il y a deux ans, personne ne ___ (connaître) le nom de notre club.",
          "« Two years ago » est terminé → KNEW."),
        S("So far this season, I ___ (score) twelve goals.", 1,
          "“So far” = from the start of the season up to now → HAVE SCORED.",
          "Jusqu'à présent cette saison, je ___ (marquer) douze buts.",
          "« So far » = du début de la saison jusqu'à maintenant → HAVE SCORED."),
        S("This is the best team I ___ ever ___ (play) for.", 1,
          "“The best… ever” looks at your whole life up to now → HAVE ever PLAYED.",
          "C'est la meilleure équipe dans laquelle je ___ jamais ___ (jouer).",
          "« The best… ever » regarde toute ta vie jusqu'à maintenant → HAVE ever PLAYED."),
        S("We ___ never ___ (lose) at home since the new stadium opened.", 1,
          "From the opening of the stadium up to now → HAVE never LOST.",
          "Nous ___ jamais ___ (perdre) à domicile depuis l'ouverture du nouveau stade.",
          "De l'ouverture du stade jusqu'à maintenant → HAVE never LOST."),
        S("I ___ (be) the captain for three years now, and I still love it.", 1,
          "It started three years ago and it is still true → HAVE BEEN. French uses the present here; English doesn't!",
          "Je ___ (être) capitaine depuis trois ans maintenant, et j'adore toujours ça.",
          "Ça a commencé il y a trois ans et c'est toujours vrai → HAVE BEEN. Le français met le présent ici ; pas l'anglais !"),
        S("Next season, we ___ (play) in a bigger league.", 2,
          "“Next season” is ahead of us → ARE GOING TO PLAY / WILL PLAY.",
          "La saison prochaine, nous ___ (jouer) dans un championnat plus relevé.",
          "« Next season » est devant nous → ARE GOING TO PLAY / WILL PLAY."),
        S("I promise our fans: we ___ (come) back even stronger.", 2,
          "A promise about the future → WILL COME back.",
          "Je le promets à nos supporters : nous ___ (revenir) encore plus forts.",
          "Une promesse pour l'avenir → WILL COME back."),
        S("The club has just bought some land: next, it ___ (build) a training center.", 2,
          "The land is bought, the building is the plan → IS GOING TO BUILD.",
          "Le club vient d'acheter un terrain : ensuite, il ___ (construire) un centre d'entraînement.",
          "Le terrain est acheté, la construction est le projet → IS GOING TO BUILD."),
        S("Tomorrow morning, the whole team ___ (visit) a school in town.", 2,
          "“Tomorrow morning” is ahead of us → IS GOING TO VISIT / WILL VISIT.",
          "Demain matin, toute l'équipe ___ (rendre visite à) une école de la ville.",
          "« Tomorrow morning » est devant nous → IS GOING TO VISIT / WILL VISIT.")
    ],
    "hint": "Find the TIME of the sentence. Over and done (last night, ago, when I was…) → past simple. From the past up to now (so far, ever, never, for… now, since) → have / has + participle. Still to come → will / going to.",
    "hintFr": "Trouve le TEMPS de la phrase. Fini et terminé (last night, ago, when I was…) → prétérit. Du passé jusqu'à maintenant (so far, ever, never, for… now, since) → have / has + participe. Encore à venir → will / going to.",
    "doneMsg": "🎙️ Three times, one champion! Now say one sentence of each kind about YOUR real year.",
    "doneMsgFr": "🎙️ Trois temps, un seul champion ! Maintenant, dis une phrase de chaque sorte sur TA vraie année.",
    "tutor": "A year in one sort: he names the bucket, you tap it, then he says the full sentence: beat / wanted / sent / knew · have scored / have ever played / have never lost / have been · are going to play (will play) / will come / is going to build / is going to visit (will visit). In the third bucket will and going to are both accepted. The card to slow down on is “I have been the captain for three years”: French says « je suis capitaine depuis trois ans ». The club, the final and the score are invented. The cards come in random order."
})

# 6 ---------------------------------------------------------------- builder
slides.append({
    "type": "builder", "min": 5,
    "title": "🧩 Sentence Builder: Champion's Quotes",
    "sub": "Tap the words in the right order. Then say it into the microphone!",
    "subFr": "Touche les mots dans le bon ordre. Puis dis-le au micro !",
    "rounds": [
        R("🙏", "Firstly — I — want — thank — all the fans — in the stadium", "Premièrement — je — vouloir — remercier — tous les supporters — dans le stade",
          "Firstly, I want to thank all the fans in the stadium.", "Premièrement, je veux remercier tous les supporters présents dans le stade."),
        R("🌟", "This — the best season — I — ever — have", "C'est — la meilleure saison — je — jamais — avoir",
          "This is the best season I have ever had.", "C'est la meilleure saison que j'aie jamais connue."),
        R("⚽", "The first goal — score — by — our youngest player", "Le premier but — marquer — par — notre plus jeune joueur",
          "The first goal was scored by our youngest player.", "Le premier but a été marqué par notre plus jeune joueur."),
        R("🏆", "If — we — win the league — we — celebrate — all night", "Si — nous — gagner le championnat — nous — faire la fête — toute la nuit",
          "If we win the league, we will celebrate all night.", "Si nous gagnons le championnat, nous ferons la fête toute la nuit."),
        R("🗞️", "People say — I — leave — but actually — I — stay", "On dit — je — partir — mais en réalité — je — rester",
          "People say that I am leaving, but actually I am staying.", "On dit que je pars, mais en réalité je reste."),
        R("🔮", "Next year — we — going to — play — in a bigger league", "L'année prochaine — nous — aller — jouer — dans un championnat plus relevé",
          "Next year, we are going to play in a bigger league.", "L'année prochaine, nous allons jouer dans un championnat plus relevé.")
    ],
    "tutor": "First try = 2 ⭐. Six quotes, six lessons: firstly (28) · the best… I have ever had (18, 19) · was scored by (21) · if… will (23) · People say that…, but actually… (27) · going to (26). The commas and capital letters show where each part starts. After each quote, be the reporter and ask one follow-up question: “Why?” “Who?” “How do you know?”"
})

# 7 ---------------------------------------------------------------- mcq
slides.append({
    "type": "mcq", "min": 5,
    "title": "🛠️ Fix the Mistake! Champion's Edition",
    "sub": "The greatest traps of the year, one last time. Which sentence is correct in American English?",
    "subFr": "Les plus grands pièges de l'année, une dernière fois. Quelle phrase est correcte en anglais américain ?",
    "items": [
        Q("⏳", "How do you say « Je joue au foot depuis six ans »?",
          ["I have played soccer for six years.", "I play soccer since six years.", "I am playing soccer since six years."], 0,
          "It started in the past and it is still true: have played + FOR six years.",
          {1: "French trap! « Depuis six ans » = FOR six years, with have played.", 2: "With a length of time, say “for,” and use have played."},
          "Comment dit-on « Je joue au foot depuis six ans » ?",
          "Je joue au foot depuis six ans. — Ça a commencé dans le passé et c'est toujours vrai : have played + FOR six years."),
        Q("🏆", "The final was last night. Which sentence is correct?",
          ["We have won the final last night.", "We did won the final last night.", "We won the final last night."], 2,
          "A finished time (last night) → past simple: won.",
          {0: "With “last night,” use the past simple, not “have won.”", 1: "No “did” in a normal positive sentence: we won."},
          "La finale était hier soir. Quelle phrase est correcte ?",
          "Nous avons gagné la finale hier soir. — Un moment terminé (last night) → prétérit : won."),
        Q("🔮", "You talk about tomorrow's game. Which sentence is correct?",
          ["If we will win tomorrow, we will be champions.", "If we win tomorrow, we will be champions.", "If we would win tomorrow, we will be champions."], 1,
          "If + present, … will: no “will” right after “if.”",
          {0: "No “will” after “if”: If we win…", 2: "For a real possibility: If we win…, we will…"},
          "Tu parles du match de demain. Quelle phrase est correcte ?",
          "Si nous gagnons demain, nous serons champions. — If + présent, … will : pas de « will » juste après « if »."),
        Q("🥇", "How do you say « C'était le meilleur match de ma vie »?",
          ["It was the best game of my life.", "It was the most good game of my life.", "It was the better game of my life."], 0,
          "good → better → THE BEST.",
          {1: "“Good” is irregular: the best, never “the most good.”", 2: "“Better” compares two things. For number one: the best."},
          "Comment dit-on « C'était le meilleur match de ma vie » ?",
          "C'était le meilleur match de ma vie. — good → better → THE BEST."),
        Q("😴", "Your teammate ran for 120 minutes. How do you say « Il doit être fatigué »?",
          ["He must to be tired.", "He musts be tired.", "He must be tired."], 2,
          "must + base verb, and no -s on “must”: he must be.",
          {0: "No “to” after “must”: must be.", 1: "“Must” never takes -s: he must."},
          "Ton coéquipier a couru pendant 120 minutes. Comment dit-on « Il doit être fatigué » ?",
          "Il doit être fatigué. — must + verbe de base, et pas de -s à « must » : he must be."),
        Q("🗣️", "How do you say « L'entraîneur m'a dit de rester calme »?",
          ["The coach said me to stay calm.", "The coach told me to stay calm.", "The coach told to me stay calm."], 1,
          "tell + person + to + verb: told me to stay.",
          {0: "“Say” can't take “me” directly. Use “told me.”", 2: "The order is: told + me + to stay."},
          "Comment dit-on « L'entraîneur m'a dit de rester calme » ?",
          "L'entraîneur m'a dit de rester calme. — tell + personne + to + verbe : told me to stay."),
        Q("🎖️", "The club chose you three years ago. Which sentence is correct?",
          ["I named captain three years ago.", "I am named captain three years ago.", "I was named captain three years ago."], 2,
          "Somebody else did it, in the past → passive: was named.",
          {0: "You didn't name anyone; the club named you: I was named.", 1: "“Three years ago” is the past: was named."},
          "Le club t'a choisi il y a trois ans. Quelle phrase est correcte ?",
          "J'ai été nommé capitaine il y a trois ans. — Quelqu'un d'autre l'a fait, dans le passé → passif : was named.")
    ],
    "tutor": "Seven traps, seven lessons: for / since with have done (19) · past simple with a finished time (19, 22) · if + present (23) · the best (18) · must be (24) · told me to (new today, and useful for every interview answer) · the passive (21). Ask him to say the correct sentence out loud, then answer as the captain with one more sentence."
})

# 8 ---------------------------------------------------------------- tot
slides.append({
    "type": "tot", "min": 4,
    "title": "⚖️ Would You Rather? Star Edition",
    "sub": "Pick one — and answer like a star, in five steps!",
    "subFr": "Choisis — et réponds comme une star, en cinq étapes !",
    "frame": "I'd rather… Firstly,… What's more,… However, it is true that… So in conclusion,…",
    "frameFr": "Je préférerais… Premièrement,… De plus,… Cependant, c'est vrai que… Donc, en conclusion,…",
    "items": [
        T(["🎉", "Answer 50 reporters after a big win", "Répondre à 50 journalistes après une grande victoire"],
          ["😓", "Answer 5 reporters after a terrible loss", "Répondre à 5 journalistes après une terrible défaite"]),
        T(["🎙️", "Give a ten-minute press conference in English", "Donner une conférence de presse de dix minutes en anglais"],
          ["🎶", "Sing your club's song alone on live TV", "Chanter l'hymne de ton club tout seul en direct à la télé"]),
        T(["🗞️", "Be on the front page of a newspaper", "Être à la une d'un journal"],
          ["📱", "Be in a video that ten million people watch", "Être dans une vidéo que dix millions de personnes regardent"]),
        T(["⭐", "Be the star who talks to the press every day", "Être la star qui parle à la presse tous les jours"],
          ["🤫", "Be the quiet hero nobody interviews", "Être le héros discret que personne n'interviewe"]),
        T(["🧐", "A reporter who asks very hard questions", "Un journaliste qui pose des questions très difficiles"],
          ["🥱", "A reporter who asks the same easy question ten times", "Un journaliste qui pose dix fois la même question facile"]),
        T(["😇", "Read only nice headlines about you — but some are false", "Ne lire que des gros titres gentils sur toi — mais certains sont faux"],
          ["📰", "Read only true headlines about you — but some are not nice", "Ne lire que des gros titres vrais sur toi — mais certains ne sont pas gentils"])
    ],
    "tutor": "Five steps, the full Stage 3 answer: his choice · Firstly · What's more · However, it is true that… · So in conclusion… Count them. Then you take the other side in the same five steps and he gives the judge's decision. The last pair is a real thinking question (nice but false, or true but not nice?): give it time."
})

# 9 ---------------------------------------------------------------- tos
slides.append({
    "type": "tos", "min": 3,
    "title": "🗞️ True or Silly? Press Room Facts",
    "sub": "A good reporter checks the facts. Real — or totally silly?",
    "subFr": "Un bon journaliste vérifie les faits. Vrai — ou complètement farfelu ?",
    "items": [
        F("🧭", "The word “news” was made from the first letters of North, East, West, and South.",
          "Le mot « news » a été formé avec les premières lettres de North, East, West et South.", False,
          "That's a popular myth! “News” simply comes from the word “new”: new things.",
          "C'est un mythe très répandu ! « News » vient tout simplement du mot « new » : les choses nouvelles."),
        F("🚴", "The Tour de France was created by a sports newspaper to sell more copies.",
          "Le Tour de France a été créé par un journal sportif pour vendre plus d'exemplaires.", True,
          "The newspaper L'Auto started the race in 1903. It was printed on yellow paper — like the leader's yellow jersey!",
          "Le journal L'Auto a lancé la course en 1903. Il était imprimé sur du papier jaune — comme le maillot jaune du leader !"),
        F("🐶", "The World Cup trophy was once stolen — and a dog found it.",
          "Le trophée de la Coupe du monde a été volé un jour — et c'est un chien qui l'a retrouvé.", True,
          "It happened in London in 1966. A dog named Pickles found the trophy, wrapped in newspaper, on a street, one week after it was stolen.",
          "C'était à Londres en 1966. Un chien nommé Pickles a retrouvé le trophée, emballé dans du papier journal, dans une rue, une semaine après le vol."),
        F("🏛️", "The modern Olympic Games were started by an American.",
          "Les Jeux olympiques modernes ont été lancés par un Américain.", False,
          "A Frenchman, Pierre de Coubertin, had the idea. The first modern Games took place in Athens, Greece, in 1896.",
          "C'est un Français, Pierre de Coubertin, qui a eu l'idée. Les premiers Jeux modernes ont eu lieu à Athènes, en Grèce, en 1896."),
        F("🌍", "More people speak English as a second language than as a first language.",
          "Il y a plus de gens qui parlent anglais comme deuxième langue que comme langue maternelle.", True,
          "Experts estimate that a few hundred million people grew up with English, and that even more learned it later — like you!",
          "Les spécialistes estiment que quelques centaines de millions de personnes ont grandi avec l'anglais, et qu'elles sont encore plus nombreuses à l'avoir appris plus tard — comme toi !"),
        F("📰", "Reporters are called “the press” because they press people for answers.",
          "On appelle les journalistes « the press » parce qu'ils pressent les gens de répondre.", False,
          "The name comes from the printing press, the machine that was used to print newspapers.",
          "Le nom vient de la presse d'imprimerie, la machine qui servait à imprimer les journaux."),
        F("🇫🇷", "The English words “journalist,” “champion,” and “tournament” all came from French.",
          "Les mots anglais « journalist », « champion » et « tournament » viennent tous du français.", True,
          "After 1066, French was the language of the English court for a long time, and over the centuries thousands of French words entered English.",
          "Après 1066, le français a longtemps été la langue de la cour d'Angleterre, et au fil des siècles des milliers de mots français sont entrés dans l'anglais.")
    ],
    "done": "🗞️ Fact-checker of the year!",
    "doneFr": "🗞️ Vérificateur de faits de l'année !",
    "tutor": "For each SILLY card, ask him to correct it in Lesson 27 style: “People say that…, but actually…” The second-language card is an estimate, and it says so. The last card is a nice one to end on: he already knew thousands of English words before his first lesson. Printing press comes back from Lesson 9 and tournament from Lesson 12."
})

# 10 ---------------------------------------------------------------- plan
slides.append({
    "type": "plan", "min": 4,
    "title": "📜 The Captain's Statement",
    "sub": "Choose one for each part and read your statement. Then say it again in your OWN words — and add one more sentence to each part!",
    "subFr": "Choisis une option par partie et lis ta déclaration. Puis redis-la avec TES mots — et ajoute une phrase de plus à chaque partie !",
    "parts": [
        P("🙏", "Thank you", "Les remerciements", "Good evening, everyone. Firstly, I want to thank", "Bonsoir à tous. Premièrement, je tiens à remercier",
          [["🤝", "my teammates, who never gave up.", "mes coéquipiers, qui n'ont jamais baissé les bras."],
           ["🎶", "our fans, who sang for ninety minutes.", "nos supporters, qui ont chanté pendant quatre-vingt-dix minutes."],
           ["📋", "my coach, who believed in me.", "mon entraîneur, qui a cru en moi."],
           ["🏢", "everyone who works at the club.", "toutes les personnes qui travaillent au club."]]),
        P("🔙", "Looking back", "Le retour en arrière", "When the season started,", "Quand la saison a commencé,",
          [["🤷", "nobody thought we could win anything.", "personne ne pensait que nous pouvions gagner quoi que ce soit."],
           ["📉", "we were losing almost every game.", "nous perdions presque tous les matchs."],
           ["🪑", "I was sitting on the bench.", "j'étais assis sur le banc."],
           ["🏟️", "our stadium was half empty.", "notre stade était à moitié vide."]]),
        P("🔗", "Up to now", "Jusqu'à maintenant", "Since then, we have", "Depuis, nous avons",
          [["💪", "worked harder than any other team.", "travaillé plus dur que toutes les autres équipes."],
           ["🔥", "won eleven games in a row.", "gagné onze matchs de suite."],
           ["🛡️", "built the best defense in the league.", "construit la meilleure défense du championnat."],
           ["🫶", "learned to trust each other.", "appris à nous faire confiance."]]),
        P("🔮", "What's next", "La suite", "In conclusion, next season we are going to", "En conclusion, la saison prochaine, nous allons",
          [["🏆", "fight for an even bigger trophy.", "nous battre pour un trophée encore plus grand."],
           ["😊", "make our fans proud again.", "rendre nos supporters fiers une fois de plus."],
           ["😮", "surprise everybody one more time.", "surprendre tout le monde encore une fois."],
           ["⚽", "play every game like a final.", "jouer chaque match comme une finale."]])
    ],
    "tutor": "Four parts, four tenses of the year in one statement: thanks with who + past (gave up, sang, believed) · the past continuous and past simple (Lesson 22) · have + participle up to now (Lessons 18, 19) · going to (Lesson 26), tied together by Firstly and In conclusion (Lesson 28). He reads it once, then stands up (really!) and gives it without reading, adding one sentence of his own to each part: that makes eight sentences. Everything here is in the role of the invented captain."
})

# 11 ---------------------------------------------------------------- ttl
slides.append({
    "type": "ttl", "min": 4,
    "title": "😎 Two Truths and a Lie",
    "sub": "Practice round first — find Elliot's lie! Use what you learned today.",
    "subFr": "D'abord un entraînement — trouve le mensonge d'Elliot ! Utilise ce que tu as appris aujourd'hui.",
    "example": {
        "who": "Elliot, 13, from Milwaukee",
        "lines": ["I've been the captain of my team for two years, and I'm proud of it.",
                  "A reporter from my school newspaper interviewed me after our last game.",
                  "The headline about our win was at the bottom of the page, in tiny letters."],
        "lie": 2,
        "why": "A headline is the big title at the TOP of an article. At the bottom, in tiny letters, it isn't a headline — that's the lie!",
        "linesFr": ["Je suis capitaine de mon équipe depuis deux ans, et j'en suis fier.",
                    "Un journaliste du journal de mon collège m'a interviewé après notre dernier match.",
                    "Le gros titre sur notre victoire était tout en bas de la page, en lettres minuscules."],
        "whyFr": "Un gros titre, c'est le grand titre tout EN HAUT d'un article. En bas, en lettres minuscules, ce n'est pas un gros titre — voilà le mensonge !"},
    "turn": "Your turn! Tell Jonathan 3 things about your year of English (2 true, 1 lie): something you learned, something you have done, and something you are going to do.",
    "turnFr": "À toi ! Dis à Jonathan 3 choses sur ton année d'anglais (2 vraies, 1 fausse) : quelque chose que tu as appris, quelque chose que tu as fait et quelque chose que tu vas faire.",
    "tutor": "Now he is himself again. His three sentences use three times: I learned… (finished) · I have… (up to now) · I'm going to… (next). Ask a follow-up for each, guess, then tap the right button. Swap and give him three of yours about your year of teaching him."
})

# 12 ---------------------------------------------------------------- talk
slides.append({
    "type": "talk", "min": 3,
    "title": "🎤 The Press Conference",
    "sub": "Jonathan is the reporter; you are the captain. Take your time: this is the longest talk of the year. Line 6 is your stretch: there, you are yourself again. Can you check all six?",
    "subFr": "Jonathan est le journaliste ; tu es le capitaine. Prends ton temps : c'est la plus longue prise de parole de l'année. La ligne 6 est ton défi : là, tu redeviens toi-même. Peux-tu tout cocher ?",
    "items": [
        ["Open with a statement: greet the reporters and say who you are grateful to.", "Commence par une déclaration : salue les journalistes et dis à qui tu es reconnaissant."],
        ["Tell the highlight of the final: “We were …ing when… so…”", "Raconte le temps fort de la finale : « We were …ing when… so… »"],
        ["Name your biggest achievement so far: “I have… / We have never…”", "Cite ta plus grande réussite jusqu'ici : « I have… / We have never… »"],
        ["Answer a rumor: “People say that… It is true that… Actually,…”", "Réponds à une rumeur : « People say that… It is true that… Actually,… »"],
        ["Announce your plans: “Next season, we are going to…, and we might…”", "Annonce tes projets : « Next season, we are going to…, and we might… »"],
        ["⭐ Stretch: be the REAL you. Look back on your year of English in FIVE sentences or more: When I look back on this year,… Firstly,… What's more,… However,… In conclusion,…", "⭐ Défi : sois le VRAI toi. Fais le bilan de ton année d'anglais en CINQ phrases ou plus : When I look back on this year,… Firstly,… What's more,… However,… In conclusion,…"]
    ],
    "tutor": "Run it like a real press conference: “Ladies and gentlemen, the captain of Silverpine FC!” Then ask one question per line: 1 “Captain, your opening statement?” 2 “Tell us about the final.” 3 “What have you achieved so far?” 4 “People say that you are leaving. Is it true?” 5 “What's next?” Tap each line when he does it (+1 ⭐) and do not feed him lines. Line 6 is the last and longest stretch of the course: he drops the role and tells you about his real year in five sentences or more (what was hard at first, what he has learned, what he is proud of, what he is going to do with his English). Let him finish without interruption, then tell him two things he does much better than at the start of the year."
})

# 13 ---------------------------------------------------------------- victory
slides.append({
    "type": "victory", "min": 1,
    "title": "🏆 Champion of the Year, Hugo!",
    "sub": "No more questions from the press: you answered them all — in English!",
    "subFr": "Plus de questions de la presse : tu as répondu à toutes — en anglais !",
    "tiers": TIERS,
    "msg": "That's a wrap, Hugo! This year you told stories, debated, pitched, and faced the press — all in English. Be proud, and keep speaking it every chance you get!",
    "msgFr": "Et voilà, Hugo, c'est terminé ! Cette année, tu as raconté des histoires, débattu, présenté tes idées et affronté la presse — tout ça en anglais. Sois fier de toi, et continue à le parler dès que tu en as l'occasion !",
    "tutor": "Final slide of the final lesson: the course ends here, so the goodbye announces nothing. Read the goodbye out loud, tell him his medal, and give him the last word: one sentence that starts “This year, I…”"
})

# NOTE for whoever adds the completion award afterward: it belongs on this last slide (slide 13, type "victory"),
# inside the block that B.victory() builds, between the tiers list (<div class="tiers">…</div>) and the goodbye box
# (<div class="goal" style="margin-top:18px">…</div>), so that it sits ABOVE the goodbye. Validate with --final then.

if __name__ == '__main__':
    write_lesson(30, "The Press Conference", 'Hugo_Lesson30_ThePressConference.html', slides)
