# Elina, Lesson 30: Yesterday — Yesterday I played / watched / went... (first lesson of Stage 3, "I can tell a little story")
# The past is kept small: six regular verbs (walked, watched, cooked = -ed sounds like T; played, cleaned, climbed = -ed sounds like D)
# plus one special verb, went. No verb whose -ed is a full syllable (painted, visited) is used.
# "was" appears only in ready-made blocks ("It was fun!", "My kite was up in a tree"); it is not taught as grammar here.
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))
def clock(h): return chr(0x1F550 + h - 1)

C = dict(
FILE='Elina_Lesson30_Yesterday.html', N='30', title='Yesterday', topic='Yesterday',
s1_h='Mimi\'s Big Yesterday ⏪', s1_hfr='La grande journée d\'hier de Mimi',
s1_bibi='Hi Elina! Do you remember my new kite? Yesterday, it was up in a big tree! I want to tell you all about my day, but in English I only know how to talk about today. How do I talk about yesterday? You are the expert! Can you help me?',
s1_bibifr='Salut Elina ! Tu te souviens de mon nouveau cerf-volant ? Hier, il était tout en haut d\'un grand arbre ! Je veux te raconter toute ma journée, mais en anglais, je sais seulement parler d\'aujourd\'hui. Comment on parle d\'hier ? C\'est toi l\'experte ! Tu peux m\'aider ?',
s1_goal='say what I did yesterday: "Yesterday, I played soccer, and then I watched a movie."',
s1_goalfr='dire ce que j\'ai fait hier : « Hier, j\'ai joué au foot, et ensuite j\'ai regardé un film. »',
s1_pattern='"<b>Yesterday</b>, I play<b>ed</b> soccer." For yesterday, the action word gets <b>-ed</b>: walk → walked, watch → watched, cook → cooked, play → played, clean → cleaned, climb → climbed. One special word: go → <b>went</b>. That is all the past we do today: six -ed words and "went". This lesson opens Stage 3 ("I can tell a little story"): the <b>stretch</b> on the Big talk slide is two linked sentences: "Yesterday, I played soccer, <b>and then</b> I watched a movie. <b>It was fun!</b>" ("It was fun!" is a ready-made block, like "I found" in Lesson 26; "was" is not explained yet.) The warm-up and the wheel bring back Lessons 28 and 29.',
s1_traps='"Yesterday, I <i>have</i> played" (j\'ai joué) → Yesterday, I <b>played</b>: one word, no "have"; "play-ED", "walk-ED" in two beats → the E is silent: <b>walkt</b>, <b>playd</b> (Sound spot); "I goed" → I <b>went</b>; "Mimi playeds" → no -s for yesterday: I played, Mimi played; "I walked <i>at</i> the park" → I walked <b>to</b> the park; "I looked a movie" (regarder) → I <b>watched</b> a movie; "I went to <i>the</i> bed" → I went <b>to bed</b>; "climbed": the B is silent ("climd"); "the yesterday" → just <b>yesterday</b>.',
s1_fact='cats sleep a lot: about twelve to sixteen hours a day! So yesterday, Mimi napped for more than half the day.',
s1_correct='"Yes! Yesterday, I <i>played</i> soccer!"',
w2='🛍️ You are at the toy shop. What would you like?', w2fr='Tu es au magasin de jouets. Qu\'est-ce que tu voudrais ?',
w3='⏰ When do you go to bed?', w3fr='Quand est-ce que tu vas te coucher ?',
w4='📅 What day is it today? What day was it yesterday?', w4fr='Quel jour sommes-nous aujourd\'hui ? Et hier, c\'était quel jour ?',
s2_ask='"And you? When do you go to bed?" · "What would you like at the toy shop?"',
s2_askfr='À toi : « Et toi ? Quand est-ce que tu vas te coucher ? » · « Qu\'est-ce que tu voudrais au magasin de jouets ? »',
s2_tutor='Push for full sentences ("The kite." → "I would like the kite, please."). Questions 2 and 3 bring back the last two lessons: "I would like…, please." and "How much is…? It is … dollars." (Lesson 29), "When do you…? At … o\'clock, I…" (Lesson 28). If she did My English Book page 29, start by asking her what she would like at the shop and how much it is. Question 4 opens today\'s topic: point behind you for <b>yesterday</b> and down for <b>today</b>; keep the gesture all lesson. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 26 to 29!',
s3_leadfr='Six questions des leçons 26 à 29 !',
s3_tutor='The wheel picks at random; spin again when a question comes back. 💵 "How much is…? It is … dollars." and "Yes, I can." (L29: the kite is four dollars) · 🛍️ "I would like the … and the …, please." (L29) · ⏰ "When do you…? At … o\'clock, I…" (L28) · 🏫 she asks YOU a "When do you…?" question and you answer (L28) · 🐱 "Can it…? Yes, it can. / No, it can\'t." (L27; it also sets up today\'s story: Mimi climbs a tree) · 🔎 "How many … did you find? I found…" (L26: "found" is already a word for the past, a good bridge to today). ⭐ for each full sentence; a second ⭐ when she asks you a question back.',
s4_h='🐱 Mimi, the Kite, and the Big Tree', s4_hfr='Mimi, le cerf-volant et le grand arbre',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the time tag: morning → morning → afternoon → evening → night: it is all <b>yesterday</b>. Have her listen for the words that end in -ed and raise her hand: walked, climbed, played, cooked, watched (and the special one: went). Thinking questions: after picture 2, "Why can Mimi climb the tree?" (She is a cat: a cat can climb, Lesson 27). After picture 5, "When did Mimi go to bed?" (At nine o\'clock, Lesson 28).',
s5_tutor='She says the full answer before you click, with the -ed word: "She walked to the park." / "She climbed the big tree." Note for her: the question uses "did" and the plain word ("What did Mimi climb?"), but the answer uses -ed ("She climbed…"); she only needs the answer today, as with "did you find" in Lesson 26. Last question has no wrong answer: it\'s her opinion with <b>because</b>.',
s6_kick='16 things I did yesterday',
s6_h='⏪ What Did You Do Yesterday?', s6_hfr='Qu\'est-ce que tu as fait hier ?',
s6_lead='Tap a picture to hear the sentence. For yesterday, the action word gets <b>-ed</b>: play → play<b>ed</b>. Say: <b>"Yesterday, I played soccer."</b>',
s6_leadfr='Touche une image pour écouter la phrase. Pour hier, le verbe prend <b>-ed</b> : play → play<b>ed</b>. Dis : « Yesterday, I played soccer. » (Hier, j\'ai joué au foot.)',
s6_tutor='Round 1: tap each card; she repeats the sentence (⭐ each). There are three groups: -ed that sounds like <b>T</b> (walked, watched, cooked), -ed that sounds like <b>D</b> (played, cleaned, climbed), and the special one, go → <b>went</b> (never "goed"). Clap the beats with her: "walked" is ONE clap, not two. Show two hands: this hand is today ("I play"), this hand is yesterday ("I played"). The -ed word is the same for everyone: I played, you played, Mimi played (no -s). Round 2: press <b>Hide the words</b>, point to a picture and ask "What did you do yesterday?"; she answers from memory. New words: yesterday, a movie, a cartoon, a board game, a hill, the ducks.',
s7_model='Yesterday, I played soccer!',
s7_modelfr='Yesterday, I played soccer ! » (Hier, j\'ai joué au foot !) N\'oublie pas le -ed : « play<b>ed</b>',
s7_tutor='Play 8–10 rounds. If she says the sentence with "Yesterday" and the -ed word before the picture hides, press <b>She said it!</b> (adds a star). Then the page shows and reads the sentence; she repeats it. If she says "I play soccer", point behind you (yesterday) and wait: she fixes it herself. Make it harder: she adds "It was fun!" after each one.',
s8_h='🔗 The Yesterday Chain', s8_hfr='La chaîne d\'hier',
s8_lead='What a busy day! Choose one thing at a time. Each time, say the <b>whole chain again</b> from the start and add one more. We finish with <b>"and"</b>!',
s8_leadfr='Quelle journée bien remplie ! Choisis une action à la fois. À chaque fois, redis <b>toute la chaîne</b> depuis le début et ajoute une action. On termine avec « and » (et) !',
STARTERS=[('Yesterday, I…', 'Hier, j\'ai…'), ('… , … ,', 'une virgule entre chaque action'), ('and… !', 'et… !')],
s8_tutor='It\'s a memory game: she chooses the next action; you click what she says. The chain is one long sentence with a list of -ed words: "Yesterday, I played soccer, watched a movie, and went to bed!" The commas appear on their own. When she\'s finished, press <b>Finish the chain</b>: <b>and</b> comes before the last action; she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Goal: 5 actions with no help. Listen for every -ed. Then the thinking part: "Is your chain in a good order? Can you go to bed first and then play soccer?" Then switch to <b>Mimi\'s yesterday</b>: the same game about Mimi. Point out that nothing changes: "Mimi walk<b>ed</b>", with no -s.',
s9_kick='Inside or outside? · Sort yesterday',
s9_h='🏠 Inside or Outside? 🌳', s9_hfr='À l\'intérieur ou dehors ?',
s9_lead='Look at the card. Say it for yesterday: <b>"Yesterday, I played soccer."</b> Was it <b>inside</b> or <b>outside</b>? Then I put it where you say.',
s9_leadfr='Regarde la carte. Dis-le pour hier : « Yesterday, I played soccer. » C\'était <b>à l\'intérieur</b> (inside) ou <b>dehors</b> (outside) ? Puis je la place où tu dis.',
s9_tutor='This is her matching game, with a little thinking: each thing happens inside (in a house or a building) or outside. No timer. She says the whole sentence with "Yesterday" first (⭐), then decides. If the box doesn\'t work, the page gives a clue; she tries again. Follow-up after a right answer: "And you? Did you play soccer yesterday?" → "Yes, I played soccer." / "No, I watched a cartoon." (she only needs the -ed answer). When all 16 are sorted, she tells you one thing she really did inside yesterday and one thing outside.',
s10_next='➡ Round 2: Mia\'s yesterday',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> ("No dinosaur! That is silly." / "Tomorrow is not yesterday!"; accept a short reason like these: she does not have to say "did not"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is Mimi\'s story from first to last; round 2 goes from the morning to the evening (Lesson 28). The page checks and explains. <b>Step 3:</b> she tells it ("First, I walked to the park. Then I climbed the big tree…" / "In the morning, Mia cleaned her room…"). ⭐ for the reason and for each sentence. First and then come back next lesson.',
s11_fix='No! A snake can\'t walk!', s11_fixfr='Non ! Un serpent ne peut pas marcher !',
s11_e1='🐍', s11_t1='A snake', s11_t1fr='Un serpent', s11_e2='🏞️', s11_t2='walked to the park yesterday.', s11_t2fr='a marché jusqu\'au parc hier.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact: Monday is the day before Tuesday; yesterday is the day before today; a cat can climb a tree; the big dinosaurs lived millions of years ago; astronauts walked on the Moon (the first time was in 1969); every butterfly was a caterpillar first. She <b>fixes silly ones in a full sentence</b> (⭐): "A snake can\'t walk!" / "The day before Saturday is Friday." Then swap: she makes up a silly sentence about yesterday ("Yesterday, my cat cooked pizza!") and you fix it.',
s12_kick='-ED: T or D',
s12_h='⏪ The Yesterday Sound: -ED', s12_hfr='Le son d\'hier : -ED',
s12_tongue='For yesterday, we write <b>-ed</b>, but careful: the <b>E is silent</b>! Do not say "walk-ED". After <b>walk, watch, cook</b>, -ed is a quick little <b>T</b>: "walkt". After <b>play, clean, climb</b>, it is a soft little <b>D</b>: "playd". One clap for each word!',
s12_tonguefr='Pour hier, on écrit <b>-ed</b>, mais attention : le <b>E ne se prononce pas</b> ! Ne dis pas « walk-ED ». Après walk, watch, cook, -ed est un petit « T » rapide : « walkt ». Après play, clean, climb, c\'est un petit « D » tout doux : « playd ». On tape une seule fois dans les mains pour chaque mot !',
s12_lead='Listen. Which one did you hear: the word for <b>today</b> or the word for <b>yesterday</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot pour aujourd\'hui ou le mot pour hier ? Puis dis les deux !',
PAIRS=[('ed_walked', 'walked', 'ed_walk', 'walk'), ('ed_watched', 'watched', 'ed_watch', 'watch'), ('ed_played', 'played', 'ed_play', 'play'), ('ed_cleaned', 'cleaned', 'ed_clean', 'clean')],
s12_tw='Yesterday, Mimi walked, cooked, cleaned, and played all day! 🐱',
s12_twfr='Hier, Mimi a marché, cuisiné, nettoyé et joué toute la journée !',
s12_tutor='The purple word in each pair is the word for yesterday. French speakers either drop the ending ("Yesterday I walk") or say it as a full syllable ("walk-ED"). The ending is one small sound stuck to the word: T after walk, watch, cook; D after play, clean, climb. Do not explain the rule; let her copy and clap: one clap per word. Press <b>Mystery word</b>: it plays one word; she says "today" or "yesterday", then says the word. Then she says one and <b>you</b> guess: if you cannot hear her -ed, "guess" the today word so she hears why it matters. Finish with the twister: slow, normal, fast. Listen for four clear endings: walked, cooked, cleaned, played.',
s13_model='I think it\'s soccer! Yesterday, I played soccer.', s13_e='⚽',
s13_tutor='Click squares one by one until she guesses with a full sentence in the past. Then press <b>She got it!</b> (points = squares still covering; stars added): the page shows and reads the sentence. Follow-up each round: "Inside or outside?" and "It was fun!" or "It was not fun!" (her opinion).',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather cook pancakes because I love pancakes!"). After "would rather" the action word has no -ed: it is not yesterday. After each answer she asks you the same question, then you bring back the past: "And yesterday? What did you do?" → "Yesterday, I…". ⭐ for each "because" sentence.',
s15_kick='Tell me about yesterday',
s15_h='⏪ Tell Mimi About Yesterday!', s15_hfr='Raconte la journée d\'hier à Mimi !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping! Card 3 is <b>the big one</b>, a little story in two sentences: <b>"Yesterday, I played soccer, and then I watched a movie. It was fun!"</b>',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter ! La carte 3, c\'est <b>la grande</b>, une petite histoire en deux phrases : « Yesterday, I played soccer, and then I watched a movie. It was fun ! » (Hier, j\'ai joué au foot, et ensuite j\'ai regardé un film. C\'était amusant !)',
v3e='😴', v3='Sleepy voice (yawn!)', v3fr='voix endormie (en bâillant !)',
v4e='⏩', v4='Fast-forward voice (fast!)', v4fr='voix en avance rapide (vite !)',
s15_tutor='This is the goal of the lesson and the first step of Stage 3. Card 1: one thing she did. Card 2: two things joined with <b>and then</b>. <b>Card 3 is the stretch</b>: two linked sentences, two actions in order and then a short second sentence ("It was fun!" or "Then I went to bed."). Card 4 is about HER real yesterday: she picks the closest one, then changes the words to make it true. Then do it with nothing on the screen: "What did you do yesterday?" and she answers with two linked sentences. Do it 2–3 times in different voices. ⭐ per sentence.',
s16_h='✍️ My Yesterday Page', s16_hfr='Ma page d\'hier',
s16_lead='Say your three sentences about yesterday. I tap your choice and it goes in your book! Think: line 2 must go with line 1!',
s16_leadfr='Dis tes trois phrases sur hier. Je touche ton choix et il va dans ton livre ! Réfléchis : la ligne 2 doit aller avec la ligne 1 !',
s16_tutor='She says each sentence; you tap the matching choice. Line 1 is what she did. Line 2 must fit line 1: "It was yummy!" only fits the pasta; "It was hard!" fits the tree or cleaning her room; "It was fun!" and "It was great!" fit almost everything. Line 3 is what came next; it must be a different action. That is the logic check. Then she reads the whole page aloud once: three linked sentences (⭐ ×3). It saves in this browser, and next lesson\'s warm-up can start with these three sentences.',
s17_bibi='Thank you, Elina! Now I can talk about yesterday: I walked to the park, and then I climbed the big tree. It was fun! You can tell a little story about your day now. Bravo! But I have a secret: yesterday, after the movie, I napped. And after my nap? I napped again! I am a cat! Meow! 😂 Next time, tell me about your weekend!',
s17_bibifr='Merci, Elina ! Maintenant, je sais parler d\'hier : j\'ai marché jusqu\'au parc, et ensuite j\'ai grimpé dans le grand arbre. C\'était amusant ! Maintenant, tu sais raconter une petite histoire sur ta journée. Bravo ! Mais j\'ai un secret : hier, après le film, j\'ai fait la sieste. Et après ma sieste ? J\'ai encore fait la sieste ! Je suis un chat ! Miaou ! 😂 La prochaine fois, raconte-moi ton week-end !',
c1='I can say what I did yesterday: "Yesterday, I played soccer."', c1fr='Je peux dire ce que j\'ai fait hier : « Yesterday, I played soccer. »',
c2='I can say two things in order: "Yesterday, I walked to the park, and then I climbed a tree."', c2fr='Je peux dire deux actions dans l\'ordre : « Yesterday, I walked to the park, and then I climbed a tree. »',
c3='I can tell a little story: "Yesterday, I played soccer, and then I watched a movie. It was fun!"', c3fr='Je peux raconter une petite histoire : « Yesterday, I played soccer, and then I watched a movie. It was fun ! »',
c4='I can say -ed the right way: walked, watched, played.', c4fr='Je peux bien prononcer -ed : walked, watched, played.',
s17_hw='Mini homework (tell her mom in French): every morning this week, Elina says one thing she did the day before, in English: "Yesterday, I played…", "Yesterday, I watched…", "Yesterday, I went to…". On the weekend she can say two: "Yesterday, I …, and then I …".',
)

# ---------------------------------------------------------------- data
PART = {'in': ('inside', 'à l\'intérieur'), 'out': ('outside', 'dehors')}
RAW = [
 # key, emoji, English (past), French (passé composé, "je"), sound group, box, clue EN, clue FR
 ('walkpark', '🏞️', 'walked to the park', 'j\'ai marché jusqu\'au parc', 't', 'out', 'The park is outside, with trees and grass.', 'Le parc est dehors, avec des arbres et de l\'herbe.'),
 ('walkdog', '🐕', 'walked with my dog', 'je me suis promenée avec mon chien', 't', 'out', 'You walk with a dog in the street or in the park. That is outside!', 'On se promène avec un chien dans la rue ou au parc. C\'est dehors !'),
 ('movie', '🎬', 'watched a movie at home', 'j\'ai regardé un film à la maison', 't', 'in', 'You watch a movie on a screen, in a room.', 'On regarde un film sur un écran, dans une pièce.'),
 ('cartoon', '📺', 'watched a cartoon', 'j\'ai regardé un dessin animé', 't', 'in', 'You watch a cartoon on TV. The TV is in the house!', 'On regarde un dessin animé à la télé. La télé est dans la maison !'),
 ('ducks', '🦆', 'watched the ducks', 'j\'ai regardé les canards', 't', 'out', 'Ducks swim on the pond. The pond is outside!', 'Les canards nagent sur la mare. La mare est dehors !'),
 ('pasta', '🍝', 'cooked pasta', 'j\'ai préparé des pâtes', 't', 'in', 'You cook in the kitchen. The kitchen is in the house!', 'On cuisine dans la cuisine. La cuisine est dans la maison !'),
 ('pancakes', '🥞', 'cooked pancakes', 'j\'ai préparé des pancakes', 't', 'in', 'You cook in the kitchen. The kitchen is in the house!', 'On cuisine dans la cuisine. La cuisine est dans la maison !'),
 ('soccer', '⚽', 'played soccer', 'j\'ai joué au foot', 'd', 'out', 'You need a lot of space to play soccer: a field or a park.', 'Il faut beaucoup de place pour jouer au foot : un terrain ou un parc.'),
 ('tag', '🏃‍♀️', 'played tag in the park', 'j\'ai joué à chat au parc', 'd', 'out', 'You run a lot when you play tag: you need a lot of space!', 'On court beaucoup quand on joue à chat : il faut beaucoup de place !'),
 ('game', '🎲', 'played a board game', 'j\'ai joué à un jeu de société', 'd', 'in', 'You play a board game on a table, in the house.', 'On joue à un jeu de société sur une table, dans la maison.'),
 ('room', '🧹', 'cleaned my room', 'j\'ai rangé ma chambre', 'd', 'in', 'Your room is in the house.', 'Ta chambre est dans la maison.'),
 ('table', '🧽', 'cleaned the kitchen table', 'j\'ai nettoyé la table de la cuisine', 'd', 'in', 'The kitchen is in the house.', 'La cuisine est dans la maison.'),
 ('tree', '🌳', 'climbed a tree', 'j\'ai grimpé dans un arbre', 'd', 'out', 'Trees grow outside!', 'Les arbres poussent dehors !'),
 ('hill', '⛰️', 'climbed a hill', 'j\'ai grimpé en haut d\'une colline', 'd', 'out', 'A hill is like a little mountain. It is outside!', 'Une colline, c\'est comme une petite montagne. C\'est dehors !'),
 ('bed', '🛏️', 'went to bed', 'je suis allée me coucher', 'went', 'in', 'Your bed is in your room, in the house.', 'Ton lit est dans ta chambre, dans la maison.'),
 ('beach', '🏖️', 'went to the beach', 'je suis allée à la plage', 'went', 'out', 'The beach is outside, next to the sea.', 'La plage est dehors, au bord de la mer.'),
]
# the sort cards say where (in the park, at home, the kitchen table); the chain, Big talk and book keep the short form
SHORT = {'tag': ('played tag', 'j\'ai joué à chat'), 'movie': ('watched a movie', 'j\'ai regardé un film'), 'table': ('cleaned the table', 'j\'ai nettoyé la table')}
A = []; IT = {}
for k, e, en, fr, z, box, hint, hintfr in RAW:
    a = dict(k='a_' + k, e=e, w=en, fr=fr, s='Yesterday, I %s.' % en, sfr='Hier, %s.' % fr, z=z, box=box, part=PART[box][0], partfr=PART[box][1], hint=hint, hintfr=hintfr)
    a['sh'], a['shfr'] = SHORT.get(k, (en, fr))
    A.append(a); IT[k] = a

G = [dict(z='t', em='🤫', name='-ed sounds like T: walked, watched, cooked', fr='-ed se prononce « t »'),
     dict(z='d', em='🥁', name='-ed sounds like D: played, cleaned, climbed', fr='-ed se prononce « d »'),
     dict(z='went', em='⭐', name='The special one: go → went', fr='le verbe spécial : go → went')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['You are at the toy shop. What would you like?', [["I would like the …, please.", "Je voudrais …, s'il vous plaît."], ["I would like the kite, please.", "Je voudrais le cerf-volant, s'il vous plaît."], ["How much is the …? It is … dollars.", "Combien coûte … ? Ça coûte … dollars."]]],
 w3=['When do you go to bed?', [["At … o'clock, I go to bed.", "À … heures, je vais me coucher."], ["At nine o'clock, I go to bed.", "À neuf heures, je vais me coucher."], ["At … o'clock, I take a bath, and then I go to bed.", "À … heures, je prends un bain, et ensuite je vais me coucher."]]],
 w4=['What day is it today? What day was it yesterday?', [["Today is …", "Aujourd'hui, c'est …"], ["Yesterday was …", "Hier, c'était …"], ["Today is …, and yesterday was …", "Aujourd'hui, c'est …, et hier, c'était …"]]])

W = [
 ["💵", "You have five dollars. The kite is four dollars. Can you buy it? What do you say?", "Tu as cinq dollars. Le cerf-volant coûte quatre dollars. Tu peux l'acheter ? Qu'est-ce que tu dis ?", "Yes, I can. I would like the kite, please.", "Oui, je peux. Je voudrais le cerf-volant, s'il vous plaît."],
 ["🛍️", "You are the customer! Ask me the price of a toy.", "C'est toi la cliente ! Demande-moi le prix d'un jouet.", "How much is the …?", "Combien coûte … ?"],
 ["⏰", "When do you wake up? When do you eat dinner?", "Quand est-ce que tu te réveilles ? Quand est-ce que tu dînes ?", "At … o'clock, I wake up. At … o'clock, I eat dinner.", "À … heures, je me réveille. À … heures, je dîne."],
 ["🏫", "You are the teacher! Ask me a question about my day with \"When do you\".", "C'est toi la maîtresse ! Pose-moi une question sur ma journée avec « When do you ».", "When do you eat lunch?", "Quand est-ce que tu déjeunes ?"],
 ["🐱", "Can a cat climb a tree? Can a cow climb a tree?", "Est-ce qu'un chat peut grimper aux arbres ? Est-ce qu'une vache peut grimper aux arbres ?", "Yes, it can. / No, it can't.", "Oui, il peut. / Non, elle ne peut pas."],
 ["🔎", "Look around your room! How many books did you find?", "Regarde dans ta chambre ! Tu as trouvé combien de livres ?", "I found … books.", "J'ai trouvé … livres."]]

MORN = '☀️ morning · le matin'
S = [
 ['s1', 'day', MORN, '🏞️', "Yesterday, my kite was up in a big tree. In the morning, I walked to the park.", "Hier, mon cerf-volant était tout en haut d'un grand arbre. Le matin, j'ai marché jusqu'au parc."],
 ['s2', 'day', MORN, '🌳', "I climbed the big tree. I am a cat: I can climb! Look, my kite!", "J'ai grimpé dans le grand arbre. Je suis un chat : je sais grimper ! Regarde, mon cerf-volant !"],
 ['s3', 'day', '🌤️ afternoon · l\'après-midi', '🪁', "In the afternoon, I played with my kite and my friend Mia. It was fun!", "L'après-midi, j'ai joué avec mon cerf-volant et mon amie Mia. C'était amusant !"],
 ['s4', 'dusk', '🌆 evening · le soir', '🐟', "In the evening, I went home. I cooked fish for dinner, and then I watched a movie.", "Le soir, je suis rentrée à la maison. J'ai préparé du poisson pour le dîner, et ensuite j'ai regardé un film."],
 ['s5', 'night', '🌙 night · la nuit', '🛏️', "At nine o'clock, I went to bed. What a day! Elina, what did you do yesterday?", "À neuf heures, je suis allée me coucher. Quelle journée ! Elina, qu'est-ce que tu as fait hier ?"]]

Q = [
 ['q1', 'Where did Mimi go in the morning?', 'Où est-ce que Mimi est allée le matin ?', [
  ['🏫 She walked to school.', 'Elle a marché jusqu\'à l\'école.', 0, "Not quite. Look at picture 1: in the morning, Mimi walked to the park.", "Pas tout à fait. Regarde l'image 1 : le matin, Mimi a marché jusqu'au parc."],
  ['🏞️ She walked to the park.', 'Elle a marché jusqu\'au parc.', 1, 'Yes! "She walked to the park." Her kite was there, up in a tree.', "Oui ! « She walked to the park. » Son cerf-volant était là-bas, tout en haut d'un arbre."],
  ['🏪 She walked to the shop.', 'Elle a marché jusqu\'au magasin.', 0, "Not quite: the shop was last time! Yesterday morning, Mimi walked to the park.", "Pas tout à fait : le magasin, c'était la dernière fois ! Hier matin, Mimi a marché jusqu'au parc."]]],
 ['q2', 'What did Mimi climb?', 'Où est-ce que Mimi a grimpé ?', [
  ['🌳 She climbed the big tree.', 'Elle a grimpé dans le grand arbre.', 1, 'Yes! "She climbed the big tree." A cat can climb!', "Oui ! « She climbed the big tree. » Un chat sait grimper !"],
  ['⛰️ She climbed a hill.', 'Elle a grimpé en haut d\'une colline.', 0, "Not quite: there is no hill in the story. Mimi climbed the big tree to find her kite.", "Pas tout à fait : il n'y a pas de colline dans l'histoire. Mimi a grimpé dans le grand arbre pour retrouver son cerf-volant."],
  ['🏠 She climbed the house.', 'Elle a grimpé sur la maison.', 0, "Not quite: the kite was in a tree. Mimi climbed the big tree!", "Pas tout à fait : le cerf-volant était dans un arbre. Mimi a grimpé dans le grand arbre !"]]],
 ['q3', 'What did Mimi do in the evening?', 'Qu\'est-ce que Mimi a fait le soir ?', [
  ['🪁 She played with her kite.', 'Elle a joué avec son cerf-volant.', 0, "Not quite: Mimi played with her kite in the afternoon. In the evening, she cooked fish and watched a movie.", "Pas tout à fait : Mimi a joué avec son cerf-volant l'après-midi. Le soir, elle a préparé du poisson et regardé un film."],
  ['⚽ She played soccer.', 'Elle a joué au foot.', 0, "Not quite: there is no soccer in the story. In the evening, Mimi cooked fish and watched a movie.", "Pas tout à fait : il n'y a pas de foot dans l'histoire. Le soir, Mimi a préparé du poisson et regardé un film."],
  ['🐟 She cooked fish and watched a movie.', 'Elle a préparé du poisson et regardé un film.', 1, 'Yes! "She cooked fish, and then she watched a movie."', "Oui ! « She cooked fish, and then she watched a movie. »"]]],
 ['q4', 'What is the best part of Mimi\'s day? Why?', 'Quel est le meilleur moment de la journée de Mimi ? Pourquoi ?', [
  ['🌳 The big tree, because…', 'le grand arbre, parce que…', 1, 'Tell me why! "I like the big tree because Mimi climbed very high."', "Dis-moi pourquoi ! « J'aime le grand arbre parce que Mimi a grimpé très haut. »"],
  ['🪁 The kite, because…', 'le cerf-volant, parce que…', 1, 'Tell me why! "I like the kite because Mimi played with her friend."', "Dis-moi pourquoi ! « J'aime le cerf-volant parce que Mimi a joué avec son amie. »"],
  ['🐟 The dinner, because…', 'le dîner, parce que…', 1, 'Tell me why! "I like the dinner because Mimi cooked fish. Yum!"', "Dis-moi pourquoi ! « J'aime le dîner parce que Mimi a préparé du poisson. Miam ! »"],
  ['🎬 The movie, because…', 'le film, parce que…', 1, 'Tell me why! "I like the movie because I love movies."', "Dis-moi pourquoi ! « J'aime le film parce que j'adore les films. »"]]]]

def P(k): a = IT[k]; return dict(k='ch_' + k, e=a['e'], w=a['sh'], fr=a['shfr'], c=a['sh'])
def PC(k, e, w, fr): return dict(k='ch_' + k, e=e, w=w, fr=fr, c=w)
CHAIN = [
 dict(id='me', em='⏪', name='my yesterday', namefr='ma journée d\'hier', frame='Yesterday, I', fr='Hier', pool=[P(k) for k in ('soccer', 'walkpark', 'tree', 'pasta', 'room', 'movie', 'bed')]),
 dict(id='mimi', em='🐱', name='Mimi\'s yesterday', namefr='la journée d\'hier de Mimi', frame='Yesterday, Mimi', fr='Hier, Mimi', pool=[
  PC('m_walk', '🏞️', 'walked to the park', 'elle a marché jusqu\'au parc'), PC('m_climb', '🌳', 'climbed the big tree', 'elle a grimpé dans le grand arbre'), PC('m_kite', '🪁', 'played with her kite', 'elle a joué avec son cerf-volant'),
  PC('m_fish', '🐟', 'cooked fish', 'elle a préparé du poisson'), PC('m_movie', '🎬', 'watched a movie', 'elle a regardé un film'), PC('m_bed', '🛏️', 'went to bed', 'elle est allée se coucher')])]
CON = [['', '', ''], ['', '', ''], ['', '', ''], ['', '', ''], ['c_and', 'and', 'et']]

def FC(k, e, w, fr, s=None): return dict(k=k, e=e, w=w, fr=fr, s=s or w)
NB = dict(nextBtn='➡ Round 2: Mia\'s yesterday', back='⬅ Back to round 1: Mimi\'s yesterday')
FIX = [
 dict(cards=[FC('f_walk', '🏞️', 'walked to the park', 'j\'ai marché jusqu\'au parc', 'I walked to the park.'), FC('f_climb', '🌳', 'climbed the big tree', 'j\'ai grimpé dans le grand arbre', 'I climbed the big tree.'),
             FC('f_fish', '🐟', 'cooked fish', 'j\'ai préparé du poisson', 'I cooked fish.'), FC('f_bed', '🛏️', 'went to bed', 'je suis allée me coucher', 'I went to bed.'),
             FC('f_dino', '🦖', 'played with a dinosaur', 'j\'ai joué avec un dinosaure', 'I played with a dinosaur.')],
  intruder='f_dino', order=['f_walk', 'f_climb', 'f_fish', 'f_bed'], labels=[['First', 'd\'abord'], ['Then', 'ensuite'], ['Next', 'après'], ['Finally', 'enfin']],
  intro='Here is my yesterday, but my cards are mixed up! And one card is <b>not</b> true: I did not do it yesterday. Which one? Why?', introfr='Voici ma journée d\'hier, mais mes cartes sont mélangées ! Et une carte n\'est <b>pas</b> vraie : je n\'ai pas fait ça hier. Laquelle ? Pourquoi ?',
  why='I did not play with a dinosaur! The dinosaurs lived a very long time ago. Now put my day in order.', whyfr='Je n\'ai pas joué avec un dinosaure ! Les dinosaures vivaient il y a très longtemps. Maintenant, mets ma journée dans l\'ordre.',
  belongs='is in my story.', belongsfr='est dans mon histoire.',
  hint='Think about my story: the park in the morning, then the tree. Dinner comes in the evening, and bed is last!', hintfr='Pense à mon histoire : le parc le matin, puis l\'arbre. Le dîner, c\'est le soir, et le lit, c\'est en dernier !',
  done='Now tell the story of my day: "First, I walked to the park. Then I climbed the big tree. Next, I cooked fish. Finally, I went to bed."', donefr='Maintenant, raconte ma journée : « D\'abord, j\'ai marché jusqu\'au parc. Ensuite, j\'ai grimpé dans le grand arbre. Après, j\'ai préparé du poisson. Enfin, je suis allée me coucher. »', **NB),
 dict(cards=[FC('f_m', '☀️', 'morning · cleaned her room', 'le matin · a rangé sa chambre', 'Mia cleaned her room.'), FC('f_n', clock(12), 'noon · cooked pasta', 'à midi · a préparé des pâtes', 'Mia cooked pasta.'),
             FC('f_a', '🌤️', 'afternoon · played soccer', 'l\'après-midi · a joué au foot', 'Mia played soccer.'), FC('f_e', '🌆', 'evening · watched a movie', 'le soir · a regardé un film', 'Mia watched a movie.'),
             FC('f_tom', '🔮', 'tomorrow', 'demain')],
  intruder='f_tom', order=['f_m', 'f_n', 'f_a', 'f_e'], labels=[['In the morning', 'le matin'], ['At noon', 'à midi'], ['In the afternoon', 'l\'après-midi'], ['In the evening', 'le soir']],
  intro='Here is my friend Mia\'s yesterday. Put it in order, from the morning to the evening! But one card is <b>not</b> a part of yesterday. Which one? Why?', introfr='Voici la journée d\'hier de mon amie Mia. Mets-la dans l\'ordre, du matin au soir ! Mais une carte ne fait <b>pas</b> partie d\'hier. Laquelle ? Pourquoi ?',
  why='Tomorrow is not yesterday! Yesterday is the day before today. Tomorrow is the day after today. Now put Mia\'s day in order.', whyfr='Demain, ce n\'est pas hier ! Hier, c\'est le jour avant aujourd\'hui. Demain, c\'est le jour après aujourd\'hui. Maintenant, mets la journée de Mia dans l\'ordre.',
  belongs='is a part of yesterday.', belongsfr='fait partie d\'hier.',
  hint='Think about a day: the morning comes first. Noon is the middle of the day. Then the afternoon, and the evening is last!', hintfr='Pense à une journée : le matin vient en premier. Midi, c\'est le milieu de la journée. Puis l\'après-midi, et le soir en dernier !',
  done='Now tell it: "In the morning, Mia cleaned her room. At noon, she cooked pasta. In the afternoon, she played soccer. In the evening, she watched a movie."', donefr='Maintenant, raconte : « Le matin, Mia a rangé sa chambre. À midi, elle a préparé des pâtes. L\'après-midi, elle a joué au foot. Le soir, elle a regardé un film. »', **NB)]

TS = [
 ['📅', 'The day before Tuesday', 'La veille du mardi', '1️⃣', 'is Monday.', 'c\'est lundi.', True, 'Monday comes just before Tuesday.', 'Lundi vient juste avant mardi.'],
 ['🐍', 'A snake', 'Un serpent', '🏞️', 'walked to the park yesterday.', 'a marché jusqu\'au parc hier.', False, 'A snake can\'t walk: it has no legs!', 'Un serpent ne peut pas marcher : il n\'a pas de pattes !'],
 ['⏪', 'Yesterday', 'Hier', '📆', 'is the day before today.', 'c\'est le jour avant aujourd\'hui.', True, 'First comes yesterday, then today.', 'D\'abord vient hier, puis aujourd\'hui.'],
 ['⏩', 'Tomorrow', 'Demain', '📆', 'is the day before today.', 'c\'est le jour avant aujourd\'hui.', False, 'Tomorrow is the day after today. Yesterday is the day before today!', 'Demain, c\'est le jour après aujourd\'hui. C\'est hier, le jour avant aujourd\'hui !'],
 ['🐱', 'A cat', 'Un chat', '🌳', 'can climb a tree.', 'peut grimper aux arbres.', True, 'Cats are very good climbers.', 'Les chats grimpent très bien.'],
 ['🐄', 'A cow', 'Une vache', '🌳', 'climbed a tree yesterday.', 'a grimpé dans un arbre hier.', False, 'A cow can\'t climb a tree! It is too big and too heavy.', 'Une vache ne peut pas grimper aux arbres ! Elle est trop grande et trop lourde.'],
 ['🦕', 'The big dinosaurs', 'Les grands dinosaures', '🕰️', 'lived a very long time ago.', 'vivaient il y a très longtemps.', True, 'The big dinosaurs lived millions of years ago.', 'Les grands dinosaures vivaient il y a des millions d\'années.'],
 ['🦖', 'The big dinosaurs', 'Les grands dinosaures', '📺', 'watched cartoons on TV.', 'regardaient des dessins animés à la télé.', False, 'There was no TV then! The big dinosaurs lived millions of years ago.', 'Il n\'y avait pas de télé à cette époque ! Les grands dinosaures vivaient il y a des millions d\'années.'],
 ['👩‍🚀', 'Astronauts', 'Des astronautes', '🌙', 'walked on the Moon.', 'ont marché sur la Lune.', True, 'It is true! Astronauts walked on the Moon for the first time in 1969.', 'C\'est vrai ! Des astronautes ont marché sur la Lune pour la première fois en 1969.'],
 ['🐸', 'A frog', 'Une grenouille', '🥞', 'cooked pancakes yesterday.', 'a préparé des pancakes hier.', False, 'A frog can\'t cook! It can jump and swim.', 'Une grenouille ne sait pas cuisiner ! Elle sait sauter et nager.'],
 ['🦋', 'Every butterfly', 'Chaque papillon', '🐛', 'was a caterpillar first.', 'était d\'abord une chenille.', True, 'A caterpillar changes into a butterfly.', 'Une chenille se transforme en papillon.'],
 ['📅', 'The day before Saturday', 'La veille du samedi', '☀️', 'is Sunday.', 'c\'est dimanche.', False, 'The day before Saturday is Friday. Sunday comes after Saturday!', 'La veille du samedi, c\'est vendredi. Dimanche vient après samedi !']]

SND = dict(ed_walked='walked', ed_walk='walk', ed_watched='watched', ed_watch='watch', ed_played='played', ed_play='play', ed_cleaned='cleaned', ed_clean='clean')

WY = [
 ['wy1', 'Would you rather play soccer or play a board game?', 'Tu préfères jouer au foot ou jouer à un jeu de société ?', ['⚽', 'play soccer', 'jouer au foot'], ['🎲', 'play a board game', 'jouer à un jeu de société']],
 ['wy2', 'Would you rather cook pasta or cook pancakes?', 'Tu préfères préparer des pâtes ou préparer des pancakes ?', ['🍝', 'cook pasta', 'préparer des pâtes'], ['🥞', 'cook pancakes', 'préparer des pancakes']],
 ['wy3', 'Would you rather watch a movie or watch the ducks at the pond?', 'Tu préfères regarder un film ou regarder les canards à la mare ?', ['🎬', 'watch a movie', 'regarder un film'], ['🦆', 'watch the ducks', 'regarder les canards']],
 ['wy4', 'Would you rather climb a tree like Mimi or walk in the park?', 'Tu préfères grimper dans un arbre comme Mimi ou marcher dans le parc ?', ['🌳', 'climb a tree', 'grimper dans un arbre'], ['🏞️', 'walk in the park', 'marcher dans le parc']],
 ['wy5', 'Would you rather clean your room or clean the table?', 'Tu préfères ranger ta chambre ou nettoyer la table ?', ['🧹', 'clean my room', 'ranger ma chambre'], ['🧽', 'clean the table', 'nettoyer la table']],
 ['wy6', 'Would you rather go to bed early or go to bed late?', 'Tu préfères aller te coucher tôt ou aller te coucher tard ?', ['🌆', 'go to bed early', 'aller me coucher tôt'], ['🌙', 'go to bed late', 'aller me coucher tard']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
def ONE(k): a = IT[k]; return O(a['e'], a['sh'], a['shfr'], 'Yesterday, I %s.' % a['sh'], 'Hier, %s.' % a['shfr'])
INF = dict(walkpark='marcher', tree='grimper', pancakes='cuisiner', pasta='cuisiner', table='nettoyer', tag='jouer', soccer='jouer', game='jouer', cartoon='regarder', movie='regarder', room='ranger')
def TWO(k1, k2, tail='', tailfr=''):
    a, b = IT[k1], IT[k2]
    return O(a['e'] + b['e'], '%s + %s' % (a['sh'].split(' ')[0], b['sh'].split(' ')[0]) + (' …' if tail else ''), '%s + %s' % (INF[k1], INF[k2]), 'Yesterday, I %s, and then I %s.%s' % (a['sh'], b['sh'], tail), 'Hier, %s, et ensuite %s.%s' % (a['shfr'], b['shfr'], tailfr))
FUN = (' It was fun!', ' C\'était amusant !'); BED = (' Then I went to bed.', ' Ensuite, je suis allée me coucher.')
SB = [
 dict(em='⏪', lab='Yesterday, I…', fr='Hier, j\'ai…', opts=[ONE(k) for k in ('soccer', 'walkpark', 'pasta', 'room', 'movie')]),
 dict(em='➡️', lab='…, and then I…', fr='…, et ensuite j\'ai…', opts=[TWO('walkpark', 'tree'), TWO('pancakes', 'table'), TWO('tag', 'cartoon'), TWO('room', 'game')]),
 dict(em='🌟', lab='The big one: a little story', fr='La grande : une petite histoire', opts=[TWO('soccer', 'movie', *FUN), TWO('walkpark', 'tree', *FUN), TWO('pasta', 'table', *BED), TWO('room', 'game', *BED)]),
 dict(em='⭐', lab='My real yesterday', fr='Ma vraie journée d\'hier', opts=[
  O('🏫', 'school + friends', 'l\'école + mes amis', 'Yesterday, I went to school, and then I played with my friends. It was fun!', 'Hier, je suis allée à l\'école, et ensuite j\'ai joué avec mes amis. C\'était amusant !'),
  O('📺', 'school + cartoon', 'l\'école + un dessin animé', 'Yesterday, I went to school, and then I watched a cartoon. It was fun!', 'Hier, je suis allée à l\'école, et ensuite j\'ai regardé un dessin animé. C\'était amusant !'),
  O('🧸', 'toys + bed', 'mes jouets + au lit', 'Yesterday, I played with my toys, and then I went to bed.', 'Hier, j\'ai joué avec mes jouets, et ensuite je suis allée me coucher.'),
  O('🍽️', 'cooked + cleaned', 'cuisiner + nettoyer', 'Yesterday, I cooked dinner, and then I cleaned the table.', 'Hier, j\'ai préparé le dîner, et ensuite j\'ai nettoyé la table.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
def BS(e, s, fr): return dict(e=e, w=s, fr=fr, said=s)
def BA(k): a = IT[k]; return B(a['e'], a['sh'], a['shfr'])
BOOK = [
 dict(id='b1', lbl='⏪ Yesterday, I', say='Yesterday, I', lblfr='Hier, j\'ai…', opts=[BA(k) for k in ('soccer', 'movie', 'pasta', 'walkpark', 'tree', 'room')]),
 dict(id='b2', lbl='💛 How was it?', say='', lblfr='C\'était comment ?', opts=[BS('🎉', 'It was fun!', 'C\'était amusant !'), BS('😋', 'It was yummy!', 'C\'était délicieux !'), BS('💪', 'It was hard!', 'C\'était difficile !'), BS('🤩', 'It was great!', 'C\'était super !')]),
 dict(id='b3', lbl='➡️ And then I', say='And then I', lblfr='Et ensuite, j\'ai…', opts=[BA('cartoon'), BA('game'), B('🧸', 'played with my toys', 'j\'ai joué avec mes jouets'), B('🏠', 'went home', 'je suis rentrée à la maison'), BA('bed')])]

DATA = '\n'.join([
 "var CONFETTI=['⏪','⚽','🎬','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l30';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Tell Mimi about yesterday!';",
 '',
 '/* vocabulary: 16 things done yesterday. z = how -ed sounds (the three groups on the words slide); box = inside or outside (the sorting game) */',
 'var G=' + J(G) + ';',
 rows('A', A),
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 29 and 28 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lessons 29 and 28 twice each, then Lessons 27 and 26 */',
 rows('W', W),
 '',
 '/* story: it follows the end of Lesson 29 (the kite up in a tree) */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain: "Yesterday, I played soccer, watched a movie, and went to bed!" then the same about Mimi */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='actions',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: every card happens inside or outside; each card fits one box */',
 '''var SORT={zones:[{id:'in',cls:'m',em:'🏠',name:'Inside',fr:'à l\\'intérieur'},{id:'out',cls:'a',em:'🌳',name:'Outside',fr:'dehors'}],
 ok:function(it){return [it.box];},
 right:function(it,ok){return '✅ Yes! '+it.s+' That is '+it.part+'.<span class="fr">Oui ! '+it.sfr+' C\\'est '+it.partfr+'.</span>';},
 wrong:function(it,z){return '🤔 Hmm… '+it.hint+' Try again!<span class="fr">'+it.hintfr+' Essaie encore !</span>';},
 doneMsg:'Now tell me about YOUR yesterday: one thing inside and one thing outside!<span class="fr">Maintenant, raconte-moi TA journée d\\'hier : une chose à l\\'intérieur et une chose dehors !</span>'};''',
 '',
 '/* critical thinking: intruder + one order */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: -ed is not a syllable (walked, watched = T; played, cleaned = D) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("Yesterday, Mimi walked, cooked, cleaned, and played all day!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: box 3 is the stretch, two linked sentences; box 4 is her real yesterday */',
 rows('SB', SB),
 '',
 '/* My English Book: line 2 must fit line 1; line 3 is the next action */',
 rows('BOOK', BOOK),
])
