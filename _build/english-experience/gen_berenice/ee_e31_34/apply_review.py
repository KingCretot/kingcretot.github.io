# Applies the independent review of Episodes 31-34 (Dec 10) to e31.py-e34.py. Run once, then rebuild.
def rep(p, pairs):
    t = open(p, encoding='utf-8').read()
    for x in pairs:
        a, b = x[0], x[1]; n = x[2] if len(x) > 2 else 1
        if t.count(a) != n and b in t: continue   # already applied on an earlier run
        assert t.count(a) == n, (p, a[:70], t.count(a))
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)

rep('e31.py', [
 ('{"s": "A friend bought her train ticket last week: she ___ (spend) ten days in the mountains.", "b": 0, "why": "The ticket is bought: the plan already exists → is going to spend.", "fr": "Une amie a acheté son billet de train la semaine dernière : elle ___ (passer) dix jours à la montagne.", "whyFr": "Le billet est acheté : le projet existe déjà → is going to spend."}',
  '{"s": "“I can\'t come to the lake on Saturday. I bought my train ticket last week: I ___ (spend) ten days in the mountains.”", "b": 0, "why": "The ticket is bought: the plan already exists → I\'m going to spend.", "fr": "« Je ne peux pas venir au lac samedi. J\'ai acheté mon billet de train la semaine dernière : je ___ (passer) dix jours à la montagne. »", "whyFr": "Le billet est acheté : le projet existe déjà → I\'m going to spend."}'),
 ('"fr": "Quels sont tes projets certains pour cet été ? Et qu\'est-ce qui pourrait les changer ?"', '"fr": "Qu\'est-ce que tu vas faire à coup sûr cet été ? Et qu\'est-ce qui pourrait changer tes projets ?"'),
 ('{"e": "🌦️", "q": "Imagine it rains for a whole week in July. What will you do?", "st": "If it rains all week, I\'ll… I might also…", "fr": "Imagine qu\'il pleuve pendant toute une semaine en juillet. Que feras-tu ?"}',
  '{"e": "🎫", "q": "Imagine you win a free train ticket to anywhere in France for one day in July. Where will you go, and what will you do there?", "st": "I\'ll go to… I\'ll probably… I might even…", "fr": "Imagine que tu gagnes un billet de train gratuit pour n\'importe où en France, pour une journée en juillet. Où iras-tu, et qu\'y feras-tu ?"}'),
 ('S("vocab", 4,', 'S("vocab", 3,'), ('S("mcq", 5,', 'S("mcq", 4,'), ('S("talk", 4,', 'S("talk", 6,'),
 ('the woman from the bookshop down the street', 'the woman from the bookstore down the street'),
])

rep('e32.py', [
 ('bookshop', 'bookstore', 8),
 ('Declan Byrne', 'Declan Nolan', 2),
 ('Guest: Declan Nolan, 16, from Galway, Ireland —', 'Guest: Declan Nolan, 16, from Galway, Ireland (in Ireland and Britain people say “bookshop”; Americans say “bookstore.”) —'),
 ('anyone on the street', 'anyone on her street', 3),
 ('children of the street', 'children on her street', 3),
 ("Les enfants de la rue l'adorent", "Les enfants de sa rue l'adorent"),
 ("n'importe qui dans la rue", "n'importe qui dans sa rue", 2),
 ('She is generous with her time. Her generosity is famous on the street.', 'She is generous with her time. Everyone on her street knows her generosity.'),
 ("Qui t'a aidée, appris quelque chose ou fait rire cette semaine ? Qu'a fait cette personne ?", "Qui t'a aidée, t'a appris quelque chose ou t'a fait rire cette semaine ? Qu'a fait cette personne ?"),
 ('Which character from a book, a film or a series do you admire?', 'Which character from a book, a movie or a TV show do you admire?'),
 ('"whyFr": "She is so… → le mot la décrit : kind."}],',
  '"whyFr": "She is so… → le mot la décrit : kind."},\n'
  '   {"s": "For Declan, the most important quality in a friend is ___. (honest / honesty)", "b": 1, "why": "It names the quality: “very honesty” doesn\'t work → honesty.", "fr": "Pour Declan, la qualité la plus importante chez un ami, c\'est ___. (honest / honesty)", "whyFr": "Le mot nomme la qualité : « very honesty » ne fonctionne pas → honesty."},\n'
  '   {"s": "Maggie is a ___ woman who never counts her time. (generous / generosity)", "b": 0, "why": "It describes the woman (a ___ woman) → generous.", "fr": "Maggie est une femme ___ qui ne compte jamais son temps. (generous / generosity)", "whyFr": "Le mot décrit la femme (a ___ woman) → generous."}],'),
 ('Notice the tense with her: all of these stories are told in the past simple.', 'Notice the tense with her: the finished stories are told in the past simple. Jane Goodall: she died in 2025, so everything about her is in the past simple (she studied, not she has studied).'),
])

rep('e33.py', [
 ('The patterns differ: persuade someone TO do something; convince someone THAT something is true.', 'The patterns differ: persuade someone TO do something; convince someone THAT something is true. Both verbs can take both patterns (convince someone to go; persuade someone that it\'s true): never correct those.'),
 ('(most likely “persuade that” or “a so beautiful…”)', '(most likely “persuade him that he comes” or “a so beautiful…”)'),
 ('{"s": "“I know what you\'re thinking: a tent is uncomfortable. But you\'ll sleep better than at home.”", "b": 1, "why": "It says the objection out loud (a tent is uncomfortable), then answers it → a doubt answered.", "fr": "« Je sais ce que vous pensez : une tente, c\'est inconfortable. Mais vous dormirez mieux qu\'à la maison. »", "whyFr": "Elle dit l\'objection à voix haute (une tente, c\'est inconfortable), puis y répond → un doute levé."}',
  '{"s": "“A tent? Yes, the ground is hard — and you\'ll still sleep better than at home.”", "b": 1, "why": "It says the objection out loud (a tent is hard), then answers it → a doubt answered.", "fr": "« Une tente ? Oui, le sol est dur — et vous dormirez quand même mieux qu\'à la maison. »", "whyFr": "Elle dit l\'objection à voix haute (le sol est dur), puis y répond → un doute levé."}'),
 ('{"s": "“In short, it\'s the one trip that all four of us will enjoy.”", "b": 2, "why": "The whole pitch in one sentence → a sum-up.", "fr": "« En bref, c\'est le seul voyage qui nous plaira à tous les quatre. »", "whyFr": "Tout l\'argumentaire en une phrase → un résumé."}',
  '{"s": "“Close, affordable, and something for each of us: that\'s the island.”", "b": 2, "why": "The main points again, in ten words, and nothing new → a sum-up.", "fr": "« Proche, abordable, et quelque chose pour chacun de nous : voilà l\'île. »", "whyFr": "Les points principaux, en dix mots, et rien de nouveau → un résumé."}'),
 ('"nothing there looks like our everyday life."', '"nothing there is like our everyday life."'),
 ('"q": "Pitch a book, a film or a series that Jonathan absolutely has to discover.", "st": "You have to… What makes it special is…", "fr": "Vends un livre, un film ou une série que Jonathan doit absolument découvrir."',
  '"q": "Pitch a book, a movie or a TV show that Jonathan absolutely has to see or read.", "st": "You have to… What makes it special is…", "fr": "Vends un livre, un film ou une série que Jonathan doit absolument voir ou lire."'),
 ('"q": "Liv pitched an island. Pitch the destination of YOUR dreams in thirty seconds.", "st": "Picture this: … To sum up, it\'s…", "fr": "Liv a vendu une île. Vends la destination de TES rêves en trente secondes."',
  '"q": "Pitch a place you have never been to, but dream of seeing.", "st": "Picture this: … To sum up, it\'s…", "fr": "Vends un endroit où tu n\'es jamais allée, mais que tu rêves de voir."'),
 ("avant qu'il le répète", "avant qu'il ne le répète"),
 ('"s": "LEGO bricks were invented in Denmark.", "fr": "Les briques LEGO ont été inventées au Danemark."', '"s": "LEGO bricks come from Denmark.", "fr": "Les briques LEGO viennent du Danemark."'),
 ('like always', 'as always'),
 ('{"a": ["⏪", "A trip into the past: one hundred years back", "Un voyage dans le passé : cent ans en arrière"], "b": ["⏩", "A trip into the future: one hundred years ahead", "Un voyage dans le futur : cent ans en avant"]}',
  '{"a": ["🏔️", "A trip to the top of a very high mountain", "Un voyage au sommet d\'une très haute montagne"], "b": ["🌊", "A trip to the bottom of the ocean in a submarine", "Un voyage au fond de l\'océan en sous-marin"]}'),
])

rep('e34.py', [
 ('S("chat", 4,', 'S("chat", 3,'), ('S("vocab", 4,', 'S("vocab", 3,'), ('S("sort", 5,', 'S("sort", 4,'), ('S("mcq", 5,', 'S("mcq", 4,'),
 ('S("tot", 3,', 'S("tot", 2,'), ('S("tos", 3,', 'S("tos", 2,'), ('S("plan", 4,', 'S("plan", 3,'), ('S("ttl", 3,', 'S("ttl", 2,'), ('S("talk", 4,', 'S("talk", 12,'),
 (' FR lines are ON by default.",\n  emojis="🎙️🪑❓👂🎬"', ' Protect the interview: start the “On Air” slide by minute 32 at the latest. Two wheel rounds, two This-or-That cards and the practice round of Two Truths are enough; skip True or Silly if you are late. FR lines are ON by default.",\n  emojis="🎙️🪑❓👂🎬"'),
 ('Three or four rounds are enough.', 'Two rounds are enough.'),
 ('"s": "“The Tonight Show” has been on American television since 1954.", "fr": "« The Tonight Show » passe à la télévision américaine depuis 1954.", "t": True,\n    "why": "It is one of the longest-running talk shows in the world.", "whyFr": "C\'est l\'un des talk-shows les plus anciens du monde encore à l\'antenne."',
  '"s": "“The Tonight Show” first went on the air on American television in 1954.", "fr": "« The Tonight Show » a été diffusé pour la première fois à la télévision américaine en 1954.", "t": True,\n    "why": "It is one of the longest-running talk shows in television history.", "whyFr": "C\'est l\'un des talk-shows qui ont duré le plus longtemps dans l\'histoire de la télévision."'),
 ("and has never once sat in the guest's chair. Today", "and has never once been the guest. Today"),
 ("et ne s'est jamais assis dans le fauteuil de l'invité. Aujourd'hui", "et n'a encore jamais été l'invité. Aujourd'hui"),
 ('"a man who has never sat in the guest\'s chair.", "un homme qui ne s\'est jamais assis dans le fauteuil de l\'invité."', '"a man who has never been the guest on this show.", "un homme qui n\'a encore jamais été l\'invité de cette émission."'),
 ('"p": "Question — how long — you — teach English (up to now)?", "fr": "Question — depuis combien de temps — tu — enseigner l\'anglais (jusqu\'à maintenant) ?",\n    "a": "How long have you been teaching English?", "afr": "Depuis combien de temps enseignes-tu l\'anglais ?"',
  '"p": "Question — how long — you — be a teacher (up to now)?", "fr": "Question — depuis combien de temps — tu — être professeur (jusqu\'à maintenant) ?",\n    "a": "How long have you been a teacher?", "afr": "Depuis combien de temps es-tu professeur ?"'),
 ('Round 3: How long have you been …ing? (not “Since how long…”).', 'Round 3: How long have you been…? (not “Since how long…”).'),
 ('["🗼", "Live in France for a year", "Vivre un an en France"]', '["🗼", "Live for a year in a country you already know", "Vivre un an dans un pays que tu connais déjà"]'),
 ('so that the guest can say “Exactly!” After each line', 'so that the guest can say “Exactly!” The guest in these lines is imaginary. After each line'),
 ('{"s": "“How did you feel when you heard the news?”", "b": 0, "why": "The host asks for more: the feeling behind the fact → a follow-up.", "fr": "« Qu\'as-tu ressenti quand tu as appris la nouvelle ? »", "whyFr": "L\'animatrice en demande plus : l\'émotion derrière le fait → une relance."}',
  '{"s": "“Tell me more about the day you heard the news.”", "b": 0, "why": "No question mark, but the host asks for more → a follow-up.", "fr": "« Dis-m\'en plus sur le jour où tu as appris la nouvelle. »", "whyFr": "Pas de point d\'interrogation, mais l\'animatrice en demande plus → une relance."}'),
 ('"s": "“To sum up: three countries, two jobs and no regrets.”"', '"s": "“If I\'ve understood correctly, you moved three times, changed jobs twice and regret nothing.”"'),
 ('"fr": "« Pour résumer : trois pays, deux métiers et aucun regret. »"', '"fr": "« Si j\'ai bien compris, tu as déménagé trois fois, changé deux fois de métier et tu ne regrettes rien. »"'),
 ('"rule": "A question that comes from the answer.", "fr": "Une question qui naît de la réponse."', '"rule": "A request for more that comes from the answer.", "fr": "Une demande de précisions qui naît de la réponse."'),
 ("« Et que s'est-il passé après que tu as ouvert la lettre ? »", "« Et que s'est-il passé quand tu as ouvert la lettre ? »"),
 ('brings back one block of the season (used to,', 'brings back one block of the show (used to,'),
 ('Each topic brings back one block of the season: 1 used to (13)', 'Each topic brings back one block of the show: 1 used to (13)'),
])
print('review applied')
