def rep(p, pairs):
    t = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert t.count(a) == 1, (p, a, t.count(a))
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)

rep('e28.py', [
 ("Spin, then answer in at least FOUR sentences: the rule, your opinion, your main reason, and an example.", "Spin, then answer in at least FIVE sentences: the rule, your opinion, your main reason, an example, and what the other side would say."),
 ("Fais tourner, puis réponds en au moins QUATRE phrases : la règle, ton avis, ta raison principale et un exemple.", "Fais tourner, puis réponds en au moins CINQ phrases : la règle, ton avis, ta raison principale, un exemple et ce que dirait l'avis contraire."),
 ("FOUR sentences minimum: rule → opinion → main reason → example.", "FIVE sentences minimum: rule → opinion → main reason → example → the other side."),
 ("The law was passed in 2018. For high schools, it let each lycée write its own rule.", "The 2018 law covered elementary and middle schools. Since September 2026, a new law has banned phones in lycées too; each lycée writes the exceptions into its own rules."),
 ("La loi a été votée en 2018. Pour les lycées, elle a laissé chaque établissement fixer sa propre règle.", "La loi de 2018 concernait les écoles et les collèges. Depuis la rentrée 2026, une nouvelle loi interdit aussi le portable au lycée ; chaque lycée précise les exceptions dans son règlement intérieur."),
 ("Phone card: it only speaks about the 2018 law for elementary and middle schools — ask her what the rule is at her own school today.", "Phone card: the 2018 law covered elementary and middle schools; since September 2026 the ban also applies in lycées, with exceptions written by each school — ask her what the rule is at her own school today."),
 ("her lycée has no school sports teams — her host sister plays handball at a club in town.", "school sports are much smaller at her lycée: there is a sports association (the UNSS, on Wednesday afternoons), but no big school teams that everyone comes to watch — her host sister plays handball at a club in town."),
 ("Her opinion: French schools should have clubs and teams, and American schools should give students a real lunch break.", "Her opinion: French schools should make much more room for clubs and teams, and American schools should give students a real lunch break."),
 ("Many American high schools have their own sports teams, bands and clubs. Should French schools do the same?", "In many American high schools, school life is built around sports teams, bands and clubs. Should French schools give them as much room?"),
 ("Beaucoup de lycées américains ont leurs propres équipes de sport, orchestres et clubs. Les établissements français devraient-ils faire pareil ?", "Dans beaucoup de lycées américains, la vie de l'établissement tourne autour des équipes de sport, des orchestres et des clubs. Les établissements français devraient-ils leur donner autant de place ?"),
 ("In most U.S. states, teens are allowed to drive at 16. In France, you have to be 17. Which rule is better?", "In most U.S. states, teens can get a driver's license at 16. In France, you have to be 17. Which rule is better?"),
 ("Dans la plupart des États américains, les jeunes ont le droit de conduire à 16 ans. En France, il faut avoir 17 ans. Quelle règle est la meilleure ?", "Dans la plupart des États américains, on peut avoir le permis à 16 ans. En France, il faut avoir 17 ans. Quelle règle est la meilleure ?"),
 ("« Dream Jobs » — rencontre une invitée qui a découvert un métier dont elle n'avait jamais entendu parler… et tout y est question de bruit.", "« Dream Jobs » — tu vas rencontrer une invitée qui a découvert un métier dont elle n'avait jamais entendu parler… et où tout est question de bruit."),
 ("lui a dit que 11, c'était très correct.", "lui a dit que 11, c'était correct."),
 ("I don't have to eat at the cafeteria.", "I don't have to eat in the cafeteria."),
 ("Que devrait-il mieux faire ?", "Qu'est-ce qu'il devrait mieux faire ?"),
 ("les casquettes restent au casier", "les casquettes restent dans le casier"),
 ("55 % est une note insuffisante — elle ne savait pas", "55 %, c'est en dessous de la moyenne — elle ne savait pas"),
 ("= tu n'as pas le droit de venir. Have her read", "= tu n'as pas le droit de venir. Americans rarely say ‘mustn't’; they say ‘can't’ or ‘aren't allowed to’. Have her read"),
])
rep('e29.py', [
 ("Spin, then answer in at least FOUR sentences: your answer, a definition with who / which / that, your main reason, and an example.", "Spin, then answer in at least FIVE sentences: your answer, a definition with who / which / that, your main reason, an example, and your answer to someone who disagrees."),
 ("Fais tourner, puis réponds en au moins QUATRE phrases : ta réponse, une définition avec who / which / that, ta raison principale et un exemple.", "Fais tourner, puis réponds en au moins CINQ phrases : ta réponse, une définition avec who / which / that, ta raison principale, un exemple et ta réponse à quelqu'un qui n'est pas d'accord."),
 ("FOUR sentences minimum, and one of them", "FIVE sentences minimum, and one of them"),
 ("Have her read each “drop it” sentence aloud both ways.", "Have her read each “drop it” sentence aloud both ways. American note: in everyday American English, ‘that’ is more common than ‘which’ in these sentences (a job that mixes…); ‘which’ is correct and she will hear it, especially after a comma. For people as objects, formal writing uses ‘whom’ (the artist whom Nour shadowed); in conversation Americans say ‘who,’ ‘that’ or nothing. Never drop the word after a comma."),
 ("\"s\": \"A cartographer is a person who draws cartoons.\"", "\"s\": \"A cartographer is a person who draws comics and cartoons.\""),
 ("Un « cartographer » est une personne qui dessine des dessins animés.", "Un « cartographer » est une personne qui dessine des BD et des dessins humoristiques."),
 ("A person who draws cartoons is a cartoonist.", "A person who draws comics and cartoons is a cartoonist."),
 ("Une personne qui dessine des « cartoons » est un « cartoonist ».", "Une personne qui dessine des « cartoons » (BD, dessins humoristiques) est un « cartoonist »."),
 ("\"create video games that teach something.\", \"créer des jeux vidéo qui apprennent quelque chose.\"", "\"create video games that teach you something.\", \"créer des jeux vidéo qui nous apprennent quelque chose.\""),
 ("dans un petit studio de son.", "dans un petit studio d'enregistrement."),
])
rep('e30.py', [
 ("Then answer in at least FOUR sentences: what you would have done, your main reason, and what would have happened next.", "Then answer in at least FIVE sentences: what you would have done, your main reason, what would have happened next, and your answer to someone who disagrees."),
 ("Puis réponds en au moins QUATRE phrases : ce que tu aurais fait, ta raison principale et ce qui se serait passé ensuite.", "Puis réponds en au moins CINQ phrases : ce que tu aurais fait, ta raison principale, ce qui se serait passé ensuite et ta réponse à quelqu'un qui n'est pas d'accord."),
 ("FOUR sentences minimum: I would have… → The main reason is that… → If I had…, … would have… → one more.", "FIVE sentences minimum: I would have… → The main reason is that… → If I had…, … would have… → two more."),
 ("\"p\": \"If — Rafael — not stop — he — catch his train\", \"fr\": \"Si — Rafael — ne pas s'arrêter — il — avoir son train\"", "\"p\": \"If — he — not stop — he — catch his train\", \"fr\": \"Si — il — ne pas s'arrêter — il — avoir son train\""),
 ("\"a\": \"If Rafael hadn't stopped, he would have caught his train.\", \"afr\": \"Si Rafael ne s'était pas arrêté, il aurait eu son train.\"", "\"a\": \"If he hadn't stopped, he would have caught his train.\", \"afr\": \"S'il ne s'était pas arrêté, il aurait eu son train.\""),
 ("Street signs are often written in both languages.", "You can see both languages on signs around the city."),
 ("Les panneaux dans les rues sont souvent écrits dans les deux langues.", "On voit les deux langues sur les panneaux de la ville."),
 ("and argue what I would have done for a full 90 seconds.", "and argue for a full 90 seconds about what I would have done."),
 ("et défendre ce que j'aurais fait pendant 90 secondes entières.", "et défendre pendant 90 secondes entières ce que j'aurais fait."),
 ("and argue what you would have done for a full 90 seconds.", "and argue for a full 90 seconds about what you would have done."),
 ("et défends ce que tu aurais fait pendant 90 secondes entières.", "et défends pendant 90 secondes entières ce que tu aurais fait."),
 ("If Rafael entered the contest again next year, his whole family ___ (come) to watch.", "If Rafael opened a restaurant next year, his whole family ___ (come) to eat there."),
 ("“Next year” + “if he entered” = imaginary future", "“Next year” + “if he opened” = imaginary future"),
 ("Si Rafael participait de nouveau au concours l'année prochaine, toute sa famille ___ (venir) le voir.", "Si Rafael ouvrait un restaurant l'année prochaine, toute sa famille ___ (venir) y manger."),
 ("« Next year » + « if he entered » = futur imaginaire", "« Next year » + « if he opened » = futur imaginaire"),
 ("We can: “If I had…” always tells us that it didn't happen.", "We can: “If I had…, I would have…” tells us that it didn't happen."),
])
