# Elina, Lesson 32: A Trip to the Beach — I am going to... because...
# The future is one block: "I am going to" + action word (no -ed, no -ing after it). "I am not going to" appears as Mimi's joke (a cat does not swim).
# To keep "going to + action" apart from "going to + place", every sentence here has an action word after "going to" ("going to take a trip", "going to go home").
# Reasons after "because" are in the present (it is hot, it is windy, I love sand, I am a cat) or "it is going to be hot".
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))

C = dict(
FILE='Elina_Lesson32_ATripToTheBeach.html', N='32', title='A Trip to the Beach', topic='A Trip to the Beach',
s1_h='Mimi Goes to the Beach 🏖️', s1_hfr='Mimi va à la plage',
s1_bibi='Hi Elina! Big news: tomorrow, I am going to take a trip to the beach with my friend Mia! I want to tell everyone my plans. I can talk about today and about yesterday, but how do I talk about tomorrow in English? You are the expert! Can you help me?',
s1_bibifr='Salut Elina ! Grande nouvelle : demain, je vais faire une sortie à la plage avec mon amie Mia ! Je veux raconter mes projets à tout le monde. Je sais parler d\'aujourd\'hui et d\'hier, mais comment on parle de demain en anglais ? C\'est toi l\'experte ! Tu peux m\'aider ?',
s1_goal='say my plans and say why: "Tomorrow, I am going to swim because it is hot."',
s1_goalfr='dire mes projets et dire pourquoi : « Demain, je vais nager parce qu\'il fait chaud. »',
s1_pattern='"Tomorrow, <b>I am going to</b> swim <b>because</b> it is hot." For tomorrow, the action word does not change: "I am going to" + swim, build, eat, play. It works just like the French "je vais nager". After Lesson 30 (yesterday: -ed) and Lesson 31 (first, then, because), she now has three times: yesterday I play<b>ed</b>, today I play, tomorrow I <b>am going to</b> play. The <b>stretch</b> on the Big talk slide is three linked sentences: "First, I am going to build a sandcastle because I love sand. Then I am going to swim because it is hot. It is going to be fun!" The warm-up and the wheel bring back Lessons 30 and 31.',
s1_traps='"I going to swim" → I <b>am</b> going to swim; "I am going swim" → I am going <b>to</b> swim; "I am going to swimming" / "I am going to swimmed" → the plain word: <b>swim</b>; "Tomorrow, I go to swim" → I <b>am going to</b> swim; "because it makes hot" (il fait chaud) → because it <b>is</b> hot; "I am going to the beach" (a place) and "I am going to swim" (an action) start the same way: today every sentence has an action word after "going to"; she may hear "gonna" in songs: it is the fast way to say "going to". Americans often say <b>the ocean</b> for the sea; "sea" is also right. P needs a puff of air: <b>p</b>ack, <b>p</b>icnic (Sound spot).',
s1_fact='sand is made of tiny, tiny pieces of rock and seashells. The waves break them for a very, very long time!',
s1_correct='"Yes! I <i>am going to</i> swim!"',
w2='🎉 What did you do last weekend?', w2fr='Qu\'est-ce que tu as fait le week-end dernier ?',
w3='📺 What did you watch yesterday?', w3fr='Qu\'est-ce que tu as regardé hier ?',
w4='🏖️ Do you like the beach? Why?', w4fr='Est-ce que tu aimes la plage ? Pourquoi ?',
s2_ask='"And you? What did you do last weekend?" · "Do you like the beach?"',
s2_askfr='À toi : « Et toi ? Qu\'est-ce que tu as fait le week-end dernier ? » · « Est-ce que tu aimes la plage ? »',
s2_tutor='Push for full sentences ("Soccer." → "On Saturday, first I played soccer."). Questions 2 and 3 bring back the last two lessons: "On Saturday, first I…, then I… because…" (Lesson 31) and "Yesterday, I watched…" (Lesson 30). If she did My English Book page 31, start by asking her to tell you her weekend story. Question 4 opens today\'s topic. Point behind you for yesterday, down for today, and in front of you for <b>tomorrow</b>; keep the three gestures all lesson. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 29, 30, and 31!',
s3_leadfr='Six questions des leçons 29, 30 et 31 !',
s3_tutor='The wheel picks at random; spin again when a question comes back. 🎉 "On Saturday, first I …, then I …" (L31) · 🌧️ "She watched a movie because it was rainy." (L31) · 💡 "I went to the bakery because I was hungry." (L31) · ⏪ "Yesterday, I …, and then I …" (L30) · 🤫 today → yesterday: "I walked, I cooked, and I went." (L30) · 🍦 "How much is the ice cream? I would like the ice cream, please." (L29). ⭐ for each full sentence; a second ⭐ when she asks you a question back.',
s4_h='🐱 Mimi Packs for the Beach', s4_hfr='Mimi prépare son sac pour la plage',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the time tag: evening → evening → night → night → morning: Mimi makes her plans the day before the trip. Have her count the "going to" she hears. Thinking questions: after picture 2, "Why is Mimi going to pack sunscreen?" (Because it is going to be hot.) After picture 4, "Why is Mimi not going to swim?" (Because she is a cat! Most cats do not like water.) "I am <b>not</b> going to" is only for Mimi\'s joke; she does not need to produce it.',
s5_tutor='She says the full answer before you click, with "going to": "She is going to build a sandcastle." Questions with <b>Why</b> get an answer with <b>Because</b>. In question 3, the kite is true but it is not FIRST (Lesson 31), and it is Mia who is going to swim. Last question has no wrong answer: it\'s her plan with <b>because</b>.',
s6_kick='15 things to do at the beach',
s6_h='🏖️ What Are You Going to Do at the Beach?', s6_hfr='Qu\'est-ce que tu vas faire à la plage ?',
s6_lead='Tap a picture to hear the plan. For tomorrow, say <b>"I am going to"</b> and the action: <b>"I am going to swim."</b>',
s6_leadfr='Touche une image pour écouter le projet. Pour demain, dis « I am going to » puis l\'action : « I am going to swim. » (Je vais nager.)',
s6_tutor='Round 1: tap each card; she repeats the plan (⭐ each). Clap the block as one piece: "I-am-going-to" + the action. The action word never changes: no -ed, no -ing. Show three hands in a row: yesterday "I played", today "I play", tomorrow "I am going to play". Round 2: press <b>Hide the words</b>, point to a picture and ask "What are you going to do at the beach?"; she answers from memory. New words: the beach, the sea, the sand, the waves, a sandcastle, sunscreen, a picnic, a nap, to dig, to splash, to surf.',
s7_model='I am going to swim!',
s7_modelfr='I am going to swim ! » (Je vais nager !) Dis bien tout le bloc : « I am going to',
s7_tutor='Play 8–10 rounds. If she says the whole plan with "I am going to" before the picture hides, press <b>She said it!</b> (adds a star). Then the page shows and reads the sentence; she repeats it. If she says "I going to" or "I am going swim", say the block slowly with four fingers (I · am · going · to) and let her try again. Make it harder: she starts with "Tomorrow," and adds a reason.',
s8_h='🔗 The Beach Day Chain', s8_hfr='La chaîne de la journée à la plage',
s8_lead='What a big day at the beach! Choose one thing at a time. Each time, say the <b>whole chain again</b> from the start and add one more. We finish with <b>"and"</b>!',
s8_leadfr='Quelle grande journée à la plage ! Choisis une action à la fois. À chaque fois, redis <b>toute la chaîne</b> depuis le début et ajoute une action. On termine avec « and » (et) !',
STARTERS=[('At the beach, I am going to…', 'À la plage, je vais…'), ('… , … ,', 'une virgule entre chaque action'), ('and… !', 'et… !')],
s8_tutor='It\'s a memory game: she chooses the next action; you click what she says. The chain is one long plan: "At the beach, I am going to swim, build a sandcastle, and eat ice cream!" One "I am going to" carries the whole list. The commas appear on their own. When she\'s finished, press <b>Finish the chain</b>: <b>and</b> comes before the last action; she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Goal: 5 actions with no help. Then the thinking part: "What are you going to do FIRST? Why?" (first and because, Lesson 31). Then switch to <b>my beach bag</b>: the same game with "In my bag, I am going to pack…"; ask "Why are you going to pack sunscreen?" → "Because it is hot."',
s9_kick='In the sea or on the sand? · Sort the plans',
s9_h='🌊 In the Sea or on the Sand? 🏖️', s9_hfr='Dans la mer ou sur le sable ?',
s9_lead='Look at the card. Say your plan: <b>"I am going to swim."</b> Where are you going to do it: <b>in the sea</b> or <b>on the sand</b>? Then I put it where you say.',
s9_leadfr='Regarde la carte. Dis ton projet : « I am going to swim. » (Je vais nager.) Tu vas faire ça où : <b>dans la mer</b> (in the sea) ou <b>sur le sable</b> (on the sand) ? Puis je la place où tu dis.',
s9_tutor='This is her matching game, with a little thinking: each plan happens in the water or on the dry sand. No timer. She says the whole plan with "I am going to" first (⭐), then decides. If the box doesn\'t work, the page gives a funny clue (a book in the sea gets all wet); she tries again. Follow-up after a right answer: "Why?" → "I am going to eat ice cream because it is yummy." When all 15 are sorted, she tells you two real plans for her next trip to the beach.',
s10_next='➡ Round 2: the sandcastle plan',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> ("There is no snow at the beach!" / "Pasta is not for a sandcastle!"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is Mia\'s trip from first to last; round 2 is how to build a sandcastle (the seashells and the flag can come in either order: the page takes both). The page checks and explains. <b>Step 3:</b> she tells the plan with the words on the slots: first, then, after that, finally ("First, Mia is going to pack her bag. Then she is going to ride in the car…"). ⭐ for the reason and for each sentence. These four linking words are the ones she needs for next lesson\'s story.',
s11_fix='No! Sea water is salty!', s11_fixfr='Non ! L\'eau de mer est salée !',
s11_e1='🌊', s11_t1='Sea water', s11_t1fr='L\'eau de mer', s11_e2='🍬', s11_t2='is sweet like candy.', s11_t2fr='est sucrée comme un bonbon.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact: sea water is salty; most crabs walk sideways; sunscreen protects your skin from the sun; a dolphin breathes air (it is a mammal, not a fish); wet sand holds together, so it is the sand for sandcastles; tomorrow is the day after today. A crab has ten legs, counting its two claws. She <b>fixes silly ones in a full sentence</b> (⭐): "Sea water is salty!" / "Sunglasses protect your eyes." Then swap: she makes up a silly plan ("Tomorrow, I am going to eat the sand!") and you fix it.',
s12_kick='P with a puff',
s12_h='💨 The Puff Sound: P', s12_hfr='Le son qui souffle : P',
s12_tongue='In English, <b>P</b> comes with a little puff of air! Put your hand in front of your mouth and say <b>pack</b>, <b>peach</b>, <b>pear</b>: can you feel the air on your hand? For <b>B</b>, there is no puff: <b>back</b>, <b>beach</b>, <b>bear</b>.',
s12_tonguefr='En anglais, le <b>P</b> fait un petit souffle d\'air ! Mets ta main devant ta bouche et dis pack, peach, pear : tu sens l\'air sur ta main ? Pour <b>B</b>, pas de souffle : back, beach, bear.',
s12_lead='Listen. Which one did you hear: the word with <b>P</b> or the word with <b>B</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec P ou le mot avec B ? Puis dis les deux !',
PAIRS=[('p_pack', 'pack', 'p_back', 'back'), ('p_peach', 'peach', 'p_beach', 'beach'), ('p_pear', 'pear', 'p_bear', 'bear'), ('p_pea', 'pea', 'p_bee', 'bee')],
s12_tw='Pack a pink pail, a purple pillow, and a peach for the picnic! 🧺',
s12_twfr='Mets un seau rose, un oreiller violet et une pêche dans le sac pour le pique-nique !',
s12_tutor='The French P has no puff of air, so to an English ear a French "pack" can sound like "back". The purple word in each pair starts with P. Game: hold a sheet of paper (or her hand) in front of her mouth: the paper moves for "pack" and stays still for "back". Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: if there is no puff, "guess" the B word so she hears why it matters. Finish with the twister: slow, normal, fast. P words to listen for: pack, pink, pail, purple, pillow, peach, picnic. (A pail is a bucket; a pea is a small green vegetable.)',
s13_model='I think it\'s a sandcastle! I am going to build a sandcastle.', s13_e='🏰',
s13_tutor='Click squares one by one until she guesses with a full sentence and says the plan. Then press <b>She got it!</b> (points = squares still covering; stars added): the page shows and reads the sentence. Follow-up each round: "Why?" → she adds a reason ("…because I love sand." / "…because it is hot.").',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather swim in the sea because I love the waves!"). After each answer she asks you the same question. Then turn her choice into a plan: "So what are you going to do this summer?" → "I am going to … because …". ⭐ for each "because" sentence.',
s15_kick='Tell me your plans',
s15_h='🏖️ Tell Mimi Your Beach Plans!', s15_hfr='Raconte tes projets de plage à Mimi !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping! Card 3 is <b>the big one</b>, a plan in three sentences: <b>"First, I am going to build a sandcastle because I love sand. Then I am going to swim because it is hot. It is going to be fun!"</b>',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter ! La carte 3, c\'est <b>la grande</b>, un projet en trois phrases : « First, I am going to build a sandcastle because I love sand. Then I am going to swim because it is hot. It is going to be fun ! » (D\'abord, je vais construire un château de sable parce que j\'adore le sable. Ensuite, je vais nager parce qu\'il fait chaud. Ça va être amusant !)',
v3e='🏴‍☠️', v3='Pirate voice (arrr!)', v3fr='voix de pirate (arrr !)',
v4e='🌊', v4='Wave voice (quiet… then LOUD!)', v4fr='voix de vague (tout doucement… puis FORT !)',
s15_tutor='This is the goal of the lesson. Card 1: one plan for tomorrow. Card 2: a plan and its reason. <b>Card 3 is the stretch</b>: three linked sentences with first, then and because, all about the future. Card 4 is about HER real next trip: she picks the closest one, then changes the words to make it true (the place, the people, the reason). Then do it with nothing on the screen: "What are you going to do this summer?" and she speaks for three sentences. Do it 2–3 times in different voices. ⭐ per sentence.',
s16_h='✍️ My Beach Plan Page', s16_hfr='Ma page de projets à la plage',
s16_lead='Say your beach plan. I tap your choice and it goes in your book! Think: the reason and the thing in your bag must go with your plan!',
s16_leadfr='Dis ton projet pour la plage. Je touche ton choix et il va dans ton livre ! Réfléchis : la raison et l\'objet dans ton sac doivent aller avec ton projet !',
s16_tutor='She says each part; you tap the matching choice. Lines 1 and 2 make ONE sentence: "At the beach, I am going to swim / because it is hot." Line 2 must fit line 1: swim → it is hot; sandcastle → I love sand; kite → it is windy; ice cream → it is yummy (it is hot also works); nap → I am tired; seashells → they are pretty. Line 3 must fit too: swim → my swimsuit; sandcastle → my bucket and shovel; kite → my kite; seashells → my bucket and shovel; the sun hat, the sunscreen and the sunglasses fit every plan. That is the logic check. Then she reads the whole page aloud once (⭐ ×3). It saves in this browser, and next lesson\'s warm-up can start with it.',
s17_bibi='Thank you, Elina! Now I can talk about tomorrow: First, I am going to build a sandcastle because I love sand. Then I am going to fly my kite because it is windy! You can talk about yesterday, today, and tomorrow now. Bravo! And am I going to swim? No! I am going to take a nap on my towel because I am a cat. Meow! 😂 Next time, I am going to tell you a big story!',
s17_bibifr='Merci, Elina ! Maintenant, je sais parler de demain : d\'abord, je vais construire un château de sable parce que j\'adore le sable. Ensuite, je vais faire voler mon cerf-volant parce qu\'il y a du vent ! Maintenant, tu sais parler d\'hier, d\'aujourd\'hui et de demain. Bravo ! Et est-ce que je vais nager ? Non ! Je vais faire la sieste sur ma serviette parce que je suis un chat. Miaou ! 😂 La prochaine fois, je vais te raconter une grande histoire !',
c1='I can say my plans: "Tomorrow, I am going to swim."', c1fr='Je peux dire mes projets : « Tomorrow, I am going to swim. »',
c2='I can say why: "I am going to swim because it is hot."', c2fr='Je peux dire pourquoi : « I am going to swim because it is hot. »',
c3='I can tell my plans in order: "First, I am going to build a sandcastle because I love sand. Then I am going to swim because it is hot."', c3fr='Je peux raconter mes projets dans l\'ordre : « First, I am going to build a sandcastle because I love sand. Then I am going to swim because it is hot. »',
c4='I can say P with a puff of air: pack, peach, picnic.', c4fr='Je peux prononcer P avec un petit souffle d\'air : pack, peach, picnic.',
s17_hw='Mini homework (tell her mom in French): every evening this week, Elina says one plan for the next day in English: "Tomorrow, I am going to … because …". The family can ask "What are you going to do tomorrow?"',
)

# ---------------------------------------------------------------- data
PART = {'sea': ('in the sea', 'dans la mer'), 'sand': ('on the sand', 'sur le sable')}
RAW = [
 # key, emoji, English action (plain form), French infinitive, box (and group), clue EN, clue FR
 ('swim', '🏊‍♀️', 'swim', 'nager', 'sea', 'You need water to swim!', 'Il faut de l\'eau pour nager !'),
 ('waves', '🌊', 'jump in the waves', 'sauter dans les vagues', 'sea', 'Where are the waves? Look at the water!', 'Où sont les vagues ? Regarde l\'eau !'),
 ('splash', '💦', 'splash my friends', 'éclabousser mes amis', 'sea', 'You need water to splash your friends!', 'Il faut de l\'eau pour éclabousser ses amis !'),
 ('fish', '🐠', 'swim with the fish', 'nager avec les poissons', 'sea', 'Fish live in the water.', 'Les poissons vivent dans l\'eau.'),
 ('surf', '🏄‍♀️', 'surf', 'faire du surf', 'sea', 'You surf on the waves. Where are the waves?', 'On fait du surf sur les vagues. Où sont les vagues ?'),
 ('castle', '🏰', 'build a sandcastle', 'construire un château de sable', 'sand', 'You build a sandcastle with sand!', 'On construit un château de sable avec du sable !'),
 ('hole', '🕳️', 'dig a big hole', 'creuser un grand trou', 'sand', 'You can\'t dig a hole in water! You dig in the sand.', 'On ne peut pas creuser un trou dans l\'eau ! On creuse dans le sable.'),
 ('walk', '👣', 'walk on the sand', 'marcher sur le sable', 'sand', 'Listen to the plan again: walk on the…?', 'Écoute encore le projet : marcher sur le… ?'),
 ('soccer', '⚽', 'play soccer', 'jouer au foot', 'sand', 'You can\'t kick a ball in deep water! You play soccer on the sand.', 'On ne peut pas taper dans un ballon dans l\'eau profonde ! On joue au foot sur le sable.'),
 ('kite', '🪁', 'fly my kite', 'faire voler mon cerf-volant', 'sand', 'You stand on the sand to fly a kite. In the sea, the kite gets all wet!', 'On reste sur le sable pour faire voler un cerf-volant. Dans la mer, le cerf-volant est tout mouillé !'),
 ('icecream', '🍦', 'eat ice cream', 'manger une glace', 'sand', 'In the sea, your ice cream gets wet and salty. Yuck!', 'Dans la mer, ta glace devient mouillée et salée. Beurk !'),
 ('picnic', '🧺', 'have a picnic', 'pique-niquer', 'sand', 'A picnic in the sea gets all wet! You put it on a towel.', 'Un pique-nique dans la mer, c\'est tout mouillé ! On le pose sur une serviette.'),
 ('book', '📖', 'read a book', 'lire un livre', 'sand', 'A book in the sea gets all wet!', 'Un livre dans la mer, c\'est tout mouillé !'),
 ('nap', '⛱️', 'take a nap', 'faire la sieste', 'sand', 'You take a nap on your towel, under the beach umbrella.', 'On fait la sieste sur sa serviette, sous le parasol.'),
 ('sunscreen', '🧴', 'put on sunscreen', 'mettre de la crème solaire', 'sand', 'You put on sunscreen when you are dry, before you swim.', 'On met de la crème solaire quand on est sec, avant de nager.'),
]
A = []; IT = {}
for k, e, en, fr, z, hint, hintfr in RAW:
    a = dict(k='a_' + k, e=e, w=en, fr=fr, s='I am going to %s.' % en, sfr='Je vais %s.' % fr, z=z, part=PART[z][0], partfr=PART[z][1], hint=hint, hintfr=hintfr)
    A.append(a); IT[k] = a

G = [dict(z='sea', em='🌊', name='In the sea', fr='dans la mer'), dict(z='sand', em='🏖️', name='On the sand', fr='sur le sable')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['What did you do last weekend?', [["On Saturday, first I …", "Samedi, d'abord j'ai …"], ["Then I … because …", "Ensuite, j'ai … parce que …"], ["On Sunday, I stayed home because it was rainy.", "Dimanche, je suis restée à la maison parce qu'il pleuvait."]]],
 w3=['What did you watch yesterday?', [["Yesterday, I watched …", "Hier, j'ai regardé …"], ["Yesterday, I watched a cartoon.", "Hier, j'ai regardé un dessin animé."], ["Yesterday, I watched …, and then I went to bed.", "Hier, j'ai regardé …, et ensuite je suis allée me coucher."]]],
 w4=['Do you like the beach? Why?', [["Yes, I like the beach because…", "Oui, j'aime la plage parce que…"], ["I like the beach, but I don't like…", "J'aime la plage, mais je n'aime pas…"], ["I love the sea because…", "J'adore la mer parce que…"]]])

W = [
 ["🎉", "What did you do last weekend? Use first and then!", "Qu'est-ce que tu as fait le week-end dernier ? Utilise first et then !", "On Saturday, first I …, then I …", "Samedi, d'abord j'ai …, ensuite j'ai …"],
 ["🌧️", "On Sunday, it was rainy. What did Mimi watch? Why?", "Dimanche, il pleuvait. Qu'est-ce que Mimi a regardé ? Pourquoi ?", "She watched a movie because it was rainy.", "Elle a regardé un film parce qu'il pleuvait."],
 ["💡", "Why did you go to the bakery? Finish the sentence: I went to the bakery because", "Pourquoi es-tu allée à la boulangerie ? Termine la phrase : I went to the bakery because", "I went to the bakery because I was hungry.", "Je suis allée à la boulangerie parce que j'avais faim."],
 ["⏪", "What did you do yesterday? Tell me two things!", "Qu'est-ce que tu as fait hier ? Dis-moi deux choses !", "Yesterday, I …, and then I … It was fun!", "Hier, j'ai …, et ensuite j'ai … C'était amusant !"],
 ["🤫", "Say it for yesterday: I walk, I cook, I go.", "Dis-le pour hier : I walk, I cook, I go.", "Yesterday, I walked, I cooked, and I went.", "Hier, j'ai marché, j'ai cuisiné et je suis allée."],
 ["🍦", "You are at the beach shop! Ask the price of the ice cream, and then ask politely.", "Tu es au magasin de la plage ! Demande le prix de la glace, puis demande poliment.", "How much is the ice cream? I would like the ice cream, please.", "Combien coûte la glace ? Je voudrais la glace, s'il vous plaît."]]

EVE = '🌆 evening · le soir'; NIGHT = '🌙 night · la nuit'
S = [
 ['s1', 'dusk', EVE, '🎒', "Tomorrow, I am going to take a trip to the beach with my friend Mia! Tonight, I am packing my bag.", "Demain, je vais faire une sortie à la plage avec mon amie Mia ! Ce soir, je prépare mon sac."],
 ['s2', 'dusk', EVE, '👒', "I am going to pack my sun hat and my sunscreen because it is going to be hot.", "Je vais mettre mon chapeau de soleil et ma crème solaire dans mon sac parce qu'il va faire chaud."],
 ['s3', 'night', NIGHT, '🏰', "First, I am going to build a big sandcastle. Then I am going to fly my kite because it is windy at the beach.", "D'abord, je vais construire un grand château de sable. Ensuite, je vais faire voler mon cerf-volant parce qu'il y a du vent à la plage."],
 ['s4', 'night', NIGHT, '🏊‍♀️', "Mia is going to swim in the sea. But I am not going to swim because I am a cat! I am going to take a nap on the sand.", "Mia va nager dans la mer. Mais moi, je ne vais pas nager parce que je suis un chat ! Je vais faire la sieste sur le sable."],
 ['s5', 'day', '☀️ morning · le matin', '🚗', "Good morning! It is time to go. Elina, what are you going to do at the beach?", "Bonjour ! C'est l'heure de partir. Elina, qu'est-ce que tu vas faire à la plage ?"]]

Q = [
 ['q1', 'Where is Mimi going to go tomorrow?', 'Où est-ce que Mimi va aller demain ?', [
  ['🏞️ She is going to go to the park.', 'Elle va aller au parc.', 0, "Not quite. Look at picture 1: Mimi is going to take a trip to the beach!", "Pas tout à fait. Regarde l'image 1 : Mimi va faire une sortie à la plage !"],
  ['🏖️ She is going to go to the beach.', 'Elle va aller à la plage.', 1, 'Yes! "She is going to go to the beach" with her friend Mia.', "Oui ! « She is going to go to the beach » avec son amie Mia."],
  ['⛰️ She is going to go to the mountains.', 'Elle va aller à la montagne.', 0, "Not quite: there is no sand in the mountains! Mimi is going to go to the beach.", "Pas tout à fait : il n'y a pas de sable à la montagne ! Mimi va aller à la plage."]]],
 ['q2', 'Why is Mimi going to pack her sun hat?', 'Pourquoi Mimi va-t-elle mettre son chapeau de soleil dans son sac ?', [
  ['☀️ Because it is going to be hot.', 'Parce qu\'il va faire chaud.', 1, 'Yes! "She is going to pack her sun hat because it is going to be hot."', "Oui ! « She is going to pack her sun hat because it is going to be hot. »"],
  ['🌧️ Because it is going to be rainy.', 'Parce qu\'il va pleuvoir.', 0, "Not quite: a sun hat is for the sun! Mimi says: it is going to be hot.", "Pas tout à fait : un chapeau de soleil, c'est pour le soleil ! Mimi dit : il va faire chaud."],
  ['❄️ Because it is going to be cold.', 'Parce qu\'il va faire froid.', 0, "Not quite: when it is cold, you wear a warm hat. Mimi says: it is going to be hot.", "Pas tout à fait : quand il fait froid, on met un bonnet. Mimi dit : il va faire chaud."]]],
 ['q3', 'What is Mimi going to do first at the beach?', 'Qu\'est-ce que Mimi va faire en premier à la plage ?', [
  ['🪁 She is going to fly her kite.', 'Elle va faire voler son cerf-volant.', 0, "Not quite: that is after. FIRST, Mimi is going to build a sandcastle. THEN she is going to fly her kite.", "Pas tout à fait : ça, c'est après. D'ABORD, Mimi va construire un château de sable. ENSUITE, elle va faire voler son cerf-volant."],
  ['🏊‍♀️ She is going to swim.', 'Elle va nager.', 0, "Not quite: Mia is going to swim. Mimi is not going to swim: she is a cat!", "Pas tout à fait : c'est Mia qui va nager. Mimi ne va pas nager : c'est un chat !"],
  ['🏰 She is going to build a sandcastle.', 'Elle va construire un château de sable.', 1, 'Yes! "First, she is going to build a big sandcastle."', "Oui ! « First, she is going to build a big sandcastle. »"]]],
 ['q4', 'What are YOU going to do at the beach? Why?', "Qu'est-ce que TU vas faire à la plage ? Pourquoi ?", [
  ['🏊‍♀️ Swim, because…', 'nager, parce que…', 1, 'Tell me why! "I am going to swim because it is hot."', "Dis-moi pourquoi ! « Je vais nager parce qu'il fait chaud. »"],
  ['🏰 Build a sandcastle, because…', 'construire un château de sable, parce que…', 1, 'Tell me why! "I am going to build a sandcastle because I love sand."', "Dis-moi pourquoi ! « Je vais construire un château de sable parce que j'adore le sable. »"],
  ['🍦 Eat ice cream, because…', 'manger une glace, parce que…', 1, 'Tell me why! "I am going to eat ice cream because it is yummy."', "Dis-moi pourquoi ! « Je vais manger une glace parce que c'est délicieux. »"],
  ['⛱️ Take a nap, because…', 'faire la sieste, parce que…', 1, 'Tell me why! "I am going to take a nap because I am tired."', "Dis-moi pourquoi ! « Je vais faire la sieste parce que je suis fatiguée. »"]]]]

def P(k): a = IT[k]; return dict(k='ch_' + k, e=a['e'], w=a['w'], fr=a['fr'], c=a['w'])
def PC(k, e, w, fr): return dict(k='ch_' + k, e=e, w=w, fr=fr, c=w)
CHAIN = [
 dict(id='day', em='🏖️', name='my beach day', namefr='ma journée à la plage', frame='At the beach, I am going to', fr='À la plage, je vais', pool=[P('swim'), P('castle'), PC('shells', '🐚', 'find seashells', 'trouver des coquillages'), P('kite'), P('icecream'), P('book'), P('nap')]),
 dict(id='bag', em='🎒', name='my beach bag', namefr='mon sac de plage', frame='In my bag, I am going to pack', fr='Dans mon sac, je vais mettre', pool=[
  PC('b_swimsuit', '🩱', 'my swimsuit', 'mon maillot de bain'), PC('b_hat', '👒', 'my sun hat', 'mon chapeau de soleil'), PC('b_glasses', '🕶️', 'my sunglasses', 'mes lunettes de soleil'),
  PC('b_sunscreen', '🧴', 'my sunscreen', 'ma crème solaire'), PC('b_kite', '🪁', 'my kite', 'mon cerf-volant'), PC('b_book', '📖', 'a book', 'un livre'), PC('b_snack', '🍪', 'a snack', 'un goûter')])]
CON = [['', '', ''], ['', '', ''], ['', '', ''], ['', '', ''], ['c_and', 'and', 'et']]

def FC(k, e, w, fr, s=None): return dict(k=k, e=e, w=w, fr=fr, s=s or w)
NB = dict(nextBtn='➡ Round 2: the sandcastle plan', back='⬅ Back to round 1: Mia\'s trip')
LAB = [['First', 'd\'abord'], ['Then', 'ensuite'], ['After that', 'après ça'], ['Finally', 'enfin']]
FIX = [
 dict(cards=[FC('f_pack', '🎒', 'pack her bag', 'préparer son sac', 'Mia is going to pack her bag.'), FC('f_car', '🚗', 'ride in the car', 'rouler en voiture', 'Mia is going to ride in the car.'),
             FC('f_swim', '🏊‍♀️', 'swim in the sea', 'nager dans la mer', 'Mia is going to swim in the sea.'), FC('f_home', '🏠', 'go home', 'rentrer à la maison', 'Mia is going to go home.'),
             FC('f_snow', '⛄', 'build a snowman', 'faire un bonhomme de neige', 'Mia is going to build a snowman.')],
  intruder='f_snow', order=['f_pack', 'f_car', 'f_swim', 'f_home'], labels=LAB,
  intro='Here is my friend Mia\'s plan for the trip to the beach, but the cards are mixed up! And one card is <b>not</b> for the beach. Which one? Why?', introfr='Voici le projet de mon amie Mia pour la sortie à la plage, mais les cartes sont mélangées ! Et une carte n\'est <b>pas</b> pour la plage. Laquelle ? Pourquoi ?',
  why='Mia is not going to build a snowman! It is going to be hot at the beach: there is no snow. Now put her plan in order.', whyfr='Mia ne va pas faire un bonhomme de neige ! Il va faire chaud à la plage : il n\'y a pas de neige. Maintenant, mets son projet dans l\'ordre.',
  belongs='is in Mia\'s plan.', belongsfr='est dans le projet de Mia.',
  hint='Think: you pack your bag at home, before the trip. Then the car takes you to the beach. You swim at the beach, and you go home at the end!', hintfr='Réfléchis : on prépare son sac à la maison, avant de partir. Ensuite, la voiture t\'emmène à la plage. On nage à la plage, et on rentre à la maison à la fin !',
  done='Now tell it: "First, Mia is going to pack her bag. Then she is going to ride in the car. After that, she is going to swim in the sea. Finally, she is going to go home."', donefr='Maintenant, raconte : « D\'abord, Mia va préparer son sac. Ensuite, elle va rouler en voiture. Après ça, elle va nager dans la mer. Enfin, elle va rentrer à la maison. »', **NB),
 dict(cards=[FC('f2_fill', '⏳', 'fill my bucket with sand', 'remplir mon seau de sable', 'I am going to fill my bucket with sand.'), FC('f2_turn', '🔄', 'turn the bucket over', 'retourner le seau', 'I am going to turn the bucket over.'),
             FC('f2_shell', '🐚', 'add seashells', 'ajouter des coquillages', 'I am going to add seashells.'), FC('f2_flag', '🚩', 'put a flag on top', 'mettre un drapeau tout en haut', 'I am going to put a flag on top.'),
             FC('f2_pasta', '🍝', 'cook pasta', 'préparer des pâtes', 'I am going to cook pasta.')],
  intruder='f2_pasta', order=['f2_fill', 'f2_turn', 'f2_shell', 'f2_flag'], alts=[['f2_fill', 'f2_turn', 'f2_flag', 'f2_shell']], labels=LAB,
  intro='Tomorrow, I am going to build a big sandcastle! Here is my plan, but my cards are mixed up. And one card is <b>not</b> for a sandcastle. Which one? Why?', introfr='Demain, je vais construire un grand château de sable ! Voici mon projet, mais mes cartes sont mélangées. Et une carte n\'est <b>pas</b> pour un château de sable. Laquelle ? Pourquoi ?',
  why='I am not going to cook pasta to build a sandcastle! Pasta is for dinner. Now put my plan in order.', whyfr='Je ne vais pas préparer des pâtes pour construire un château de sable ! Les pâtes, c\'est pour le dîner. Maintenant, mets mon projet dans l\'ordre.',
  belongs='is in my sandcastle plan.', belongsfr='est dans mon projet de château de sable.',
  hint='Think: first you need sand in the bucket. Then you turn the bucket over to make the castle. The seashells and the flag go on the castle at the end!', hintfr='Réfléchis : d\'abord, il faut du sable dans le seau. Ensuite, on retourne le seau pour faire le château. Les coquillages et le drapeau vont sur le château à la fin !',
  done='What a castle! Now tell my plan: "First, I am going to fill my bucket with sand. Then I am going to turn the bucket over. After that, I am going to add seashells and a flag!"', donefr='Quel château ! Maintenant, raconte mon projet : « D\'abord, je vais remplir mon seau de sable. Ensuite, je vais retourner le seau. Après ça, je vais ajouter des coquillages et un drapeau ! »', **NB)]

TS = [
 ['🌊', 'Sea water', 'L\'eau de mer', '🧂', 'is salty.', 'est salée.', True, 'There is a lot of salt in the sea.', 'Il y a beaucoup de sel dans la mer.'],
 ['🌊', 'Sea water', 'L\'eau de mer', '🍬', 'is sweet like candy.', 'est sucrée comme un bonbon.', False, 'Sea water is salty!', 'L\'eau de mer est salée !'],
 ['🦀', 'A crab', 'Un crabe', '↔️', 'can walk sideways.', 'peut marcher de côté.', True, 'Most crabs walk sideways on the sand.', 'La plupart des crabes marchent de côté sur le sable.'],
 ['🦀', 'A crab', 'Un crabe', '🐾', 'has four legs.', 'a quatre pattes.', False, 'A crab has ten legs: eight for walking and two big claws!', 'Un crabe a dix pattes : huit pour marcher et deux grosses pinces !'],
 ['🧴', 'Sunscreen', 'La crème solaire', '☀️', 'protects your skin from the sun.', 'protège ta peau du soleil.', True, 'You put on sunscreen at the beach so the sun does not burn your skin.', 'On met de la crème solaire à la plage pour que le soleil ne brûle pas la peau.'],
 ['🕶️', 'Sunglasses', 'Les lunettes de soleil', '👂', 'protect your ears.', 'protègent tes oreilles.', False, 'Sunglasses protect your eyes from the sun!', 'Les lunettes de soleil protègent tes yeux du soleil !'],
 ['🐬', 'A dolphin', 'Un dauphin', '💨', 'breathes air.', 'respire de l\'air.', True, 'A dolphin swims up to the top of the water to breathe.', 'Un dauphin remonte à la surface de l\'eau pour respirer.'],
 ['🐬', 'A dolphin', 'Un dauphin', '🐟', 'is a fish.', 'est un poisson.', False, 'A dolphin is not a fish: it is a mammal, and it breathes air.', 'Un dauphin n\'est pas un poisson : c\'est un mammifère, et il respire de l\'air.'],
 ['🏰', 'For a sandcastle,', 'Pour un château de sable,', '💧', 'wet sand is the best.', 'le sable mouillé est le meilleur.', True, 'Wet sand sticks together. Dry sand falls down!', 'Le sable mouillé colle bien. Le sable sec s\'écroule !'],
 ['🐚', 'A seashell', 'Un coquillage', '🌳', 'grows on a tree.', 'pousse dans un arbre.', False, 'Seashells come from little sea animals. You find them on the beach!', 'Les coquillages viennent de petits animaux de la mer. On les trouve sur la plage !'],
 ['⏩', 'Tomorrow', 'Demain', '📆', 'is the day after today.', 'c\'est le jour après aujourd\'hui.', True, 'First comes today, then tomorrow.', 'D\'abord vient aujourd\'hui, ensuite demain.'],
 ['🏖️', 'At the beach in summer,', 'À la plage en été,', '⛄', 'you are going to build a snowman.', 'tu vas faire un bonhomme de neige.', False, 'In summer it is hot at the beach: there is no snow. You are going to build a sandcastle!', 'En été, il fait chaud à la plage : il n\'y a pas de neige. Tu vas construire un château de sable !']]

SND = dict(p_pack='pack', p_back='back', p_peach='peach', p_beach='beach', p_pear='pear', p_bear='bear', p_pea='pea', p_bee='bee')

WY = [
 ['wy1', 'Would you rather swim in the sea or swim in a pool?', 'Tu préfères nager dans la mer ou nager dans une piscine ?', ['🌊', 'swim in the sea', 'nager dans la mer'], ['🏊‍♀️', 'swim in a pool', 'nager dans une piscine']],
 ['wy2', 'Would you rather build a sandcastle or find seashells?', 'Tu préfères construire un château de sable ou trouver des coquillages ?', ['🏰', 'build a sandcastle', 'construire un château de sable'], ['🐚', 'find seashells', 'trouver des coquillages']],
 ['wy3', 'Would you rather eat ice cream or have a picnic at the beach?', 'Tu préfères manger une glace ou pique-niquer à la plage ?', ['🍦', 'eat ice cream', 'manger une glace'], ['🧺', 'have a picnic', 'pique-niquer']],
 ['wy4', 'Would you rather go to the beach or go to the mountains?', 'Tu préfères aller à la plage ou aller à la montagne ?', ['🏖️', 'go to the beach', 'aller à la plage'], ['⛰️', 'go to the mountains', 'aller à la montagne']],
 ['wy5', 'Would you rather see a dolphin or see a crab?', 'Tu préfères voir un dauphin ou voir un crabe ?', ['🐬', 'see a dolphin', 'voir un dauphin'], ['🦀', 'see a crab', 'voir un crabe']],
 ['wy6', 'Would you rather take a trip by car or by train?', 'Tu préfères partir en voyage en voiture ou en train ?', ['🚗', 'by car', 'en voiture'], ['🚆', 'by train', 'en train']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
def ONE(k): a = IT[k]; return O(a['e'], a['w'], a['fr'], 'Tomorrow, I am going to %s.' % a['w'], 'Demain, je vais %s.' % a['fr'])
WHY = dict(hot=('it is hot', 'il fait chaud'), sand=('I love sand', 'j\'adore le sable'), windy=('it is windy', 'il y a du vent'), yummy=('it is yummy', 'c\'est délicieux'), tired=('I am tired', 'je suis fatiguée'),
           strong=('the sun is strong', 'le soleil tape fort'), stories=('I love stories', 'j\'adore les histoires'), waves=('I love the waves', 'j\'adore les vagues'))
def pq(t): return ('parce qu\'' + t) if t[:2] in ('il', 'el') else ('parce que ' + t)
def BEC(k, r, w, wfr): a = IT[k]; return O(a['e'], w, wfr, 'I am going to %s because %s.' % (a['w'], WHY[r][0]), 'Je vais %s %s.' % (a['fr'], pq(WHY[r][1])))
def BIG(k1, r1, k2, r2, w, wfr):
    a, b = IT[k1], IT[k2]
    return O(a['e'] + b['e'], w, wfr, 'First, I am going to %s because %s. Then I am going to %s because %s. It is going to be fun!' % (a['w'], WHY[r1][0], b['w'], WHY[r2][0]),
             'D\'abord, je vais %s %s. Ensuite, je vais %s %s. Ça va être amusant !' % (a['fr'], pq(WHY[r1][1]), b['fr'], pq(WHY[r2][1])))
SB = [
 dict(em='⏩', lab='Tomorrow, I am going to…', fr='Demain, je vais…', opts=[ONE(k) for k in ('swim', 'castle', 'kite', 'icecream', 'waves')]),
 dict(em='💡', lab='…because…', fr='…parce que…', opts=[BEC('swim', 'hot', 'swim · hot', 'nager · chaud'), BEC('sunscreen', 'strong', 'sunscreen · sun', 'crème solaire · soleil'), BEC('kite', 'windy', 'kite · windy', 'cerf-volant · vent'),
  BEC('icecream', 'yummy', 'ice cream · yummy', 'glace · délicieux'), BEC('nap', 'tired', 'nap · tired', 'sieste · fatiguée')]),
 dict(em='🌟', lab='The big one: first, then, because', fr='La grande : first, then, because', opts=[
  BIG('castle', 'sand', 'swim', 'hot', 'sandcastle + swim', 'château + nager'), BIG('swim', 'hot', 'icecream', 'yummy', 'swim + ice cream', 'nager + glace'),
  BIG('kite', 'windy', 'nap', 'tired', 'kite + nap', 'cerf-volant + sieste'), BIG('waves', 'waves', 'book', 'stories', 'waves + book', 'vagues + livre')]),
 dict(em='⭐', lab='My next trip', fr='Mon prochain voyage', opts=[
  O('🏖️', 'the beach', 'la plage', 'I am going to go to the beach with my family because I love the sea.', 'Je vais aller à la plage avec ma famille parce que j\'adore la mer.'),
  O('⛰️', 'the mountains', 'la montagne', 'I am going to go to the mountains with my family because I love to walk.', 'Je vais aller à la montagne avec ma famille parce que j\'adore marcher.'),
  O('🏞️', 'the park', 'le parc', 'I am going to go to the park with my friends because I love to play.', 'Je vais aller au parc avec mes amis parce que j\'adore jouer.'),
  O('🏠', 'stay home', 'rester à la maison', 'I am going to stay home and play with my friends because it is fun.', 'Je vais rester à la maison et jouer avec mes amis parce que c\'est amusant.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
def BN(e, w, fr): return dict(e=e, w=w, fr=fr, said=w)   # no period: line 2 finishes the sentence
BOOK = [
 dict(id='b1', lbl='🏖️ At the beach, I am going to', say='At the beach, I am going to', lblfr='À la plage, je vais…', opts=[BN(IT[k]['e'], IT[k]['w'], IT[k]['fr']) for k in ('swim', 'castle', 'kite', 'icecream', 'nap')] + [BN('🐚', 'find seashells', 'trouver des coquillages')]),
 dict(id='b2', lbl='💡 because', say='because', lblfr='parce que…', opts=[B('☀️', 'it is hot', 'il fait chaud'), B('🏖️', 'I love sand', 'j\'adore le sable'), B('🌬️', 'it is windy', 'il y a du vent'), B('😋', 'it is yummy', 'c\'est délicieux'), B('😴', 'I am tired', 'je suis fatiguée'), B('✨', 'they are pretty', 'ils sont jolis')]),
 dict(id='b3', lbl='🎒 In my bag, I am going to pack', say='In my bag, I am going to pack', lblfr='Dans mon sac, je vais mettre…', opts=[B('🩱', 'my swimsuit', 'mon maillot de bain'), B('🏰', 'my bucket and shovel', 'mon seau et ma pelle'), B('🪁', 'my kite', 'mon cerf-volant'), B('👒', 'my sun hat', 'mon chapeau de soleil'), B('🧴', 'my sunscreen', 'ma crème solaire'), B('🕶️', 'my sunglasses', 'mes lunettes de soleil')])]

DATA = '\n'.join([
 "var CONFETTI=['🏖️','🌊','🏰','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l32';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Tell Mimi your beach plans!';",
 '',
 '/* vocabulary: 15 plans for the beach. z = in the sea or on the sand (the group on the words slide AND the box of the sorting game) */',
 'var G=' + J(G) + ';',
 rows('A', A),
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 31 and 30 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lesson 31 three times, Lesson 30 twice, Lesson 29 once */',
 rows('W', W),
 '',
 '/* story */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain: "At the beach, I am going to swim, build a sandcastle, and eat ice cream!" then the beach bag */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='things',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: every plan happens in the sea or on the sand; each card fits one box */',
 '''var SORT={zones:[{id:'sea',cls:'a',em:'🌊',name:'In the sea',fr:'dans la mer'},{id:'sand',cls:'m',em:'🏖️',name:'On the sand',fr:'sur le sable'}],
 ok:function(it){return [it.z];},
 right:function(it,ok){return '✅ Yes! '+it.s+' That is '+it.part+'.<span class="fr">Oui ! '+it.sfr+' C\\'est '+it.partfr+'.</span>';},
 wrong:function(it,z){return '🤔 Hmm… '+it.hint+' Try again!<span class="fr">'+it.hintfr+' Essaie encore !</span>';},
 doneMsg:'Now ask me about MY plans: "What are you going to do at the beach?"<span class="fr">Maintenant, pose-moi des questions sur MES projets : « What are you going to do at the beach ? » (Qu\\'est-ce que tu vas faire à la plage ?)</span>'};''',
 '',
 '/* critical thinking: intruder + one order (round 2 takes the seashells and the flag in either order) */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: P with a puff of air (pack, peach) against B (back, beach) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("Pack a pink pail, a purple pillow, and a peach for the picnic!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: box 3 is the stretch, three linked sentences about the future with first, then and because; box 4 is her real next trip */',
 rows('SB', SB),
 '',
 '/* My English Book: lines 1 and 2 make one sentence (the reason must fit the plan); line 3 is what she packs for it */',
 rows('BOOK', BOOK),
])
