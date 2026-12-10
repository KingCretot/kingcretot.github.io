# Elina, Lesson 31: My Weekend — First..., then..., because...
# Recycles the past of Lesson 30 (walked, watched, cooked, played, cleaned, climbed, went) and adds three -ed words: stayed, danced, helped.
# Reasons after "because" are ready-made blocks: "it was sunny", "it was rainy", "I was hungry", "I was tired".
# "Last weekend" is used for the weekend that is over (American English; no "at the weekend").
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))
def cap(s): return s[0].upper() + s[1:]

C = dict(
FILE='Elina_Lesson31_MyWeekend.html', N='31', title='My Weekend', topic='My Weekend',
s1_h='Mimi\'s Mixed-Up Weekend 🎉', s1_hfr='Le week-end tout mélangé de Mimi',
s1_bibi='Hi Elina! My weekend was great: soccer, the bakery, a movie, and a little dance! But when I tell it, everything is mixed up. What was first? What was next? And why? I need three little words: first, then, and because. You are the expert! Can you help me?',
s1_bibifr='Salut Elina ! Mon week-end était super : du foot, la boulangerie, un film et une petite danse ! Mais quand je le raconte, tout est mélangé. Qu\'est-ce que j\'ai fait en premier ? Et après ? Et pourquoi ? J\'ai besoin de trois petits mots : first (d\'abord), then (ensuite) et because (parce que). C\'est toi l\'experte ! Tu peux m\'aider ?',
s1_goal='tell about my weekend in order and say why: "On Saturday, first I cleaned my room, and then I played soccer because it was sunny."',
s1_goalfr='raconter mon week-end dans l\'ordre et dire pourquoi : « Samedi, d\'abord j\'ai rangé ma chambre, et ensuite j\'ai joué au foot parce qu\'il faisait beau. »',
s1_pattern='"<b>On Saturday, first</b> I cleaned my room, and <b>then</b> I played soccer <b>because</b> it was sunny." Three linking words: <b>first</b> and <b>then</b> put two actions in order; <b>because</b> gives the reason. The -ed words come from Lesson 30 (played, watched, cooked, walked, cleaned, climbed, and went), plus three new ones: <b>stayed</b>, <b>danced</b>, <b>helped</b>. The reasons are four ready-made blocks: because <b>it was sunny</b>, <b>it was rainy</b>, <b>I was hungry</b>, <b>I was tired</b>. The <b>stretch</b> on the Big talk slide is three linked sentences: "On Sunday, first I cooked pancakes because I was hungry. Then I walked to the park because it was sunny. It was fun!" The warm-up and the wheel bring back Lessons 30 and 29.',
s1_traps='"<i>The</i> Saturday, I played" / "Saturday I played" (le samedi) → <b>On</b> Saturday, I played; "because it <i>made</i> sunny" (il faisait beau) → because it <b>was</b> sunny; "because I <i>had</i> hungry" (j\'avais faim) → because I <b>was</b> hungry; "I stayed <i>at the house</i>" → I stayed <b>home</b>; "I went <i>at</i> the bakery" → I went <b>to</b> the bakery; "first I have played" → first I <b>played</b> (no "have"); "danced" and "helped" end with a little T, "stayed" with a little D, one beat each (Lesson 30); "the last weekend" → <b>last weekend</b>; W is not V: <b>w</b>eekend, <b>w</b>ent, <b>w</b>atched (Sound spot).',
s1_fact='the word "weekend" is English, and French borrowed it more than a hundred years ago: le week-end! In English it is one word with no dash: weekend.',
s1_correct='"Yes! <i>On</i> Saturday, first I played soccer!"',
w2='⏪ What did you do yesterday?', w2fr='Qu\'est-ce que tu as fait hier ?',
w3='🥖 You are at the bakery. What would you like?', w3fr='Tu es à la boulangerie. Qu\'est-ce que tu voudrais ?',
w4='🎉 Do you like the weekend? Why?', w4fr='Est-ce que tu aimes le week-end ? Pourquoi ?',
s2_ask='"And you? What did you do yesterday?" · "Do you like the weekend?"',
s2_askfr='À toi : « Et toi ? Qu\'est-ce que tu as fait hier ? » · « Est-ce que tu aimes le week-end ? »',
s2_tutor='Push for full sentences ("School." → "Yesterday, I went to school."). Questions 2 and 3 bring back the last two lessons: "Yesterday, I played…, and then I…" (Lesson 30) and "I would like…, please." / "How much is…?" (Lesson 29). If she did My English Book page 30, start by asking her to tell you her three sentences about yesterday. Listen for the -ed endings: one beat, no "play-ED". Question 4 opens today\'s topic and brings back <b>because</b>. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 28, 29, and 30!',
s3_leadfr='Six questions des leçons 28, 29 et 30 !',
s3_tutor='The wheel picks at random; spin again when a question comes back. ⏪ "Yesterday, I …, and then I …" (L30) · 🌳 Mimi\'s yesterday: "She climbed the big tree. She cooked fish." (L30) · 🤫 today → yesterday: "I walked, I played, and I went." (L30) · 💵 "No, I can\'t. It is too expensive." (L29: nine is more than five) · 🛍️ "How much is the …? I would like the …, please." (L29) · ⏰ "On Saturday, at … o\'clock, I wake up." (L28, and "On Saturday" is needed today). ⭐ for each full sentence; a second ⭐ when she asks you a question back.',
s4_h='🐱 Mimi\'s Sunny and Rainy Weekend', s4_hfr='Le week-end de Mimi, sous le soleil et sous la pluie',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the tag on each picture: Saturday morning → Saturday afternoon → Sunday morning → Sunday afternoon → Sunday evening. Have her raise one hand for each <b>first</b> and <b>then</b>, and both hands for <b>because</b>. Thinking questions: after picture 2, "Why did Mimi go to the bakery?" (Because she was hungry.) After picture 4, "Can Mimi play soccer on Sunday? Why not?" (It was rainy.) Picture 4 has "after that": it is a new friend of "then", for next time.',
s5_tutor='She says the full answer before you click. Questions 2 and 3 start with <b>Why</b>: the answer starts with <b>Because</b> ("Because she was hungry."). In question 1, the bakery is true but it is not FIRST: that is the point of first and then. Last question has no wrong answer: it\'s her opinion with <b>because</b>.',
s6_kick='15 things for the weekend',
s6_h='🎉 What Did You Do Last Weekend?', s6_hfr='Qu\'est-ce que tu as fait le week-end dernier ?',
s6_lead='Tap a picture to hear the sentence. Then say it with the day: <b>"On Saturday, I played soccer."</b> or <b>"On Sunday, I stayed home."</b>',
s6_leadfr='Touche une image pour écouter la phrase. Puis dis-la avec le jour : « On Saturday, I played soccer. » (Samedi, j\'ai joué au foot.) ou « On Sunday, I stayed home. » (Dimanche, je suis restée à la maison.)',
s6_tutor='Round 1: tap each card; she repeats "Last weekend, I …" and then says it again with a day: "On Saturday, I …" (⭐ each). Twelve of the cards come from Lesson 30; the new ones are <b>stayed home</b>, <b>danced in my room</b> and <b>went to the bakery</b>. The cards are in three groups, and each group is a reason: it was sunny, it was rainy, I was hungry. Ask "Why?" for two or three cards so she hears the reason before the sorting game. Round 2: press <b>Hide the words</b>, point to a picture and ask "What did you do last weekend?"; she answers from memory. Listen for -ed: stayed (D), danced (T).',
s7_model='Last weekend, I played soccer!',
s7_modelfr='Last weekend, I played soccer ! » (Le week-end dernier, j\'ai joué au foot !) N\'oublie pas le -ed : « play<b>ed</b>',
s7_tutor='Play 8–10 rounds. If she says the sentence with "Last weekend" and the -ed word before the picture hides, press <b>She said it!</b> (adds a star). Then the page shows and reads the sentence; she repeats it. Make it harder: she adds a reason each time ("…because it was sunny.").',
s8_h='🔗 The Weekend Chain', s8_hfr='La chaîne du week-end',
s8_lead='Tell me about your Saturday in order! Choose one action at a time. Each time, say the <b>whole chain again</b> from the start and add one more: <b>first</b>, <b>then</b>, <b>next</b>, <b>after that</b>… and <b>finally</b>!',
s8_leadfr='Raconte ton samedi dans l\'ordre ! Choisis une action à la fois. À chaque fois, redis <b>toute la chaîne</b> depuis le début et ajoute une action : first (d\'abord), then (ensuite), next (après), after that (après ça)… et finally (enfin) !',
STARTERS=[('first', 'd\'abord'), ('then', 'ensuite'), ('next', 'après'), ('after that', 'après ça'), ('and finally', 'et enfin')],
s8_tutor='It\'s a memory game: she chooses the next action; you click what she says. The linking words appear on their own: "On Saturday, <b>first</b> I played soccer, <b>then</b> I cooked pancakes, <b>next</b> I cleaned my room, <b>and finally</b> I went to bed!" When she\'s finished, press <b>Finish the chain</b>: "and finally" comes before the last action; she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Goal: 5 actions with no help. Then the thinking part: point to one action in her chain and ask "Why?": she answers with because ("I cooked pancakes because I was hungry."). Then switch to <b>Sunday</b>: the same game for a rainy Sunday.',
s9_kick='Why? · Match the reason',
s9_h='💡 Why? Because…', s9_hfr='Pourquoi ? Parce que…',
s9_lead='Look at the card. <b>Why</b> did you do it? Find the reason and say the whole sentence: <b>"I played soccer because it was sunny."</b> Then I put it where you say.',
s9_leadfr='Regarde la carte. <b>Pourquoi</b> est-ce que tu as fait ça ? Trouve la raison et dis toute la phrase : « I played soccer because it was sunny. » (J\'ai joué au foot parce qu\'il faisait beau.) Puis je la place où tu dis.',
s9_tutor='This is her matching game: each action goes with its best reason. Outside things go with "because it was sunny"; inside games and screens go with "because it was rainy"; food goes with "because I was hungry". The four food cards also take a second fair box (cooking on a rainy day, the bakery on a sunny day): the page accepts it and shows the best reason. No timer. She says the whole sentence with <b>because</b> first (⭐), then you tap the box. If the box doesn\'t work, the page gives a clue; she tries again. If she gives a clever reason of her own ("I went to the bakery because it was sunny"), praise the sentence, then ask which box is the BEST reason. When all 15 are sorted, she asks you "Why?" about your weekend.',
s10_next='➡ Round 2: Mimi\'s weekend',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> ("There is no school on Saturday!" / "There was no snow!"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is Mia\'s Saturday from first to last (breakfast first; you walk to the park before you play there); round 2 is Mimi\'s weekend from the story. The page checks and explains. <b>Step 3:</b> she tells it with the linking words on the slots ("On Saturday, first Mia cooked pancakes. Then she cleaned the table…"). ⭐ for the reason and for each sentence.',
s11_fix='No! First you go to bed, then you sleep!', s11_fixfr='Non ! D\'abord on va se coucher, ensuite on dort !',
s11_e1='😴', s11_t1='First you sleep,', s11_t1fr='D\'abord on dort,', s11_e2='🛏️', s11_t2='then you go to bed.', s11_t2fr='ensuite on va se coucher.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact: Saturday and Sunday are the weekend; Sunday is the day after Saturday; a weekend has two days; first you cook pancakes, then you eat them; in soccer you kick the ball with your foot; an umbrella keeps you dry in the rain. She <b>fixes silly ones in a full sentence</b> (⭐): "First you go to bed, then you sleep!" / "A soccer team has eleven players." Then swap: she makes up a silly "first…, then…" sentence and you fix it.',
s12_kick='W as in weekend',
s12_h='🎉 The Weekend Sound: W', s12_hfr='Le son du week-end : W',
s12_tongue='<b>W</b>eekend, <b>w</b>ent, <b>w</b>atched, <b>w</b>alked, and <b>w</b>as all start with <b>W</b>. Make your lips small and round, like for a kiss, then open them: "wuh"! Your teeth do not touch your lip. For <b>V</b>, your top teeth touch your bottom lip: "vvv".',
s12_tonguefr='Weekend, went, watched, walked et was commencent tous par <b>W</b>. Fais une petite bouche toute ronde, comme pour un bisou, puis ouvre-la : « ou-eu » ! Tes dents ne touchent pas ta lèvre. Pour <b>V</b>, les dents du haut touchent la lèvre du bas : « vvv ».',
s12_lead='Listen. Which one did you hear: the word with <b>W</b> or the word with <b>V</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec W ou le mot avec V ? Puis dis les deux !',
PAIRS=[('w_west', 'west', 'w_vest', 'vest'), ('w_wet', 'wet', 'w_vet', 'vet'), ('w_went', 'went', 'w_vent', 'vent'), ('w_whale', 'whale', 'w_veil', 'veil')],
s12_tw='We went for a wet walk in the woods on the weekend! 🌧️',
s12_twfr='Nous avons fait une promenade toute mouillée dans les bois ce week-end !',
s12_tutor='In French, W is often said like V (wagon), so "went" can come out as "vent". The purple word in each pair starts with W: round lips, no teeth. Have her say "oo" and slide into the word: "oo-ent" → "went". Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: if her "wet" sounds like "vet", "guess" the wrong one so she hears why it matters. Finish with the twister: slow, normal, fast. W words to listen for: we, went, wet, walk, woods, weekend. (West is where the sun goes down; a vest has no sleeves; a vet is an animal doctor; a vent lets air in; a veil covers the head.)',
s13_model='I think it\'s soccer! Last weekend, I played soccer.', s13_e='⚽',
s13_tutor='Click squares one by one until she guesses with a full sentence in the past. Then press <b>She got it!</b> (points = squares still covering; stars added): the page shows and reads the sentence. Follow-up each round: "Why?" → she adds the reason with <b>because</b> ("…because it was sunny.").',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather go to the park because I love to play outside!"). The question about a three-day weekend or no homework is a real thinking one: let her take her time. After each answer she asks you the same question. ⭐ for each "because" sentence.',
s15_kick='Tell me about your weekend',
s15_h='🎉 Tell Mimi About Your Weekend!', s15_hfr='Raconte ton week-end à Mimi !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping! Card 3 is <b>the big one</b>, a little story with first, then, and because: <b>"On Sunday, first I cooked pancakes because I was hungry. Then I walked to the park because it was sunny. It was fun!"</b>',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter ! La carte 3, c\'est <b>la grande</b>, une petite histoire avec first, then et because : « On Sunday, first I cooked pancakes because I was hungry. Then I walked to the park because it was sunny. It was fun ! » (Dimanche, d\'abord j\'ai préparé des pancakes parce que j\'avais faim. Ensuite, j\'ai marché jusqu\'au parc parce qu\'il faisait beau. C\'était amusant !)',
v3e='🤖', v3='Robot voice', v3fr='voix de robot',
v4e='🎉', v4='Party voice (happy and loud!)', v4fr='voix de fête (joyeuse et forte !)',
s15_tutor='This is the goal of the lesson. Card 1: what she did first on Saturday. Card 2: what came next, with a reason. <b>Card 3 is the stretch</b>: three linked sentences with first, then and because. Card 4 is about HER real weekend: she picks the closest one, then changes the words to make it true. Then do it with nothing on the screen: "Tell me about your weekend!" and she speaks for three sentences; hold up one finger for <b>first</b>, two for <b>then</b>, and make a "why?" face for <b>because</b>. Do it 2–3 times in different voices. ⭐ per sentence.',
s16_h='✍️ My Weekend Page', s16_hfr='Ma page du week-end',
s16_lead='Say your weekend story. I tap your choice and it goes in your book! Think: the reason on line 2 must go with line 1!',
s16_leadfr='Raconte ton histoire du week-end. Je touche ton choix et il va dans ton livre ! Réfléchis : la raison de la ligne 2 doit aller avec la ligne 1 !',
s16_tutor='She says each part; you tap the matching choice. Lines 1 and 2 make ONE sentence: "Last weekend, first I played soccer / because it was sunny." Line 2 must fit line 1: soccer and the park go with "it was sunny"; "stayed home" and the movie go with "it was rainy"; the pancakes and the bakery go with "I was hungry". Line 3 is what came next; it must be a different action. That is the logic check. Then she reads the whole page aloud once (⭐ ×3). It saves in this browser, and next lesson\'s warm-up can start with it.',
s17_bibi='Thank you, Elina! Now I can tell about my weekend in order: On Saturday, first I played soccer because it was sunny. Then I went to the bakery because I was hungry. You can tell a story with first, then, and because now. Bravo! And do you know why I love Sunday? Because I can nap all day! Meow! 😂 Next time, pack your bag: we are going on a trip!',
s17_bibifr='Merci, Elina ! Maintenant, je sais raconter mon week-end dans l\'ordre : samedi, d\'abord j\'ai joué au foot parce qu\'il faisait beau. Ensuite, je suis allée à la boulangerie parce que j\'avais faim. Maintenant, tu sais raconter une histoire avec first, then et because. Bravo ! Et tu sais pourquoi j\'adore le dimanche ? Parce que je peux faire la sieste toute la journée ! Miaou ! 😂 La prochaine fois, prépare ton sac : on part en voyage !',
c1='I can tell about my weekend in order: "On Saturday, first I played soccer. Then I watched a movie."', c1fr='Je peux raconter mon week-end dans l\'ordre : « On Saturday, first I played soccer. Then I watched a movie. »',
c2='I can say why: "I stayed home because it was rainy."', c2fr='Je peux dire pourquoi : « I stayed home because it was rainy. »',
c3='I can tell a little story with first, then, and because: "On Sunday, first I cooked pancakes because I was hungry. Then I walked to the park because it was sunny."', c3fr='Je peux raconter une petite histoire avec first, then et because : « On Sunday, first I cooked pancakes because I was hungry. Then I walked to the park because it was sunny. »',
c4='I can say W in weekend, went, and watched.', c4fr='Je peux prononcer W dans weekend, went et watched.',
s17_hw='Mini homework (tell her mom in French): on Sunday evening, Elina tells about her weekend in English in three sentences: "On Saturday, first I… Then I… because…". The family can ask her "Why?" in English, and she answers with "Because…".',
)

# ---------------------------------------------------------------- data
BC = {'sun': ('because it was sunny', 'parce qu\'il faisait beau'), 'rain': ('because it was rainy', 'parce qu\'il pleuvait'), 'hungry': ('because I was hungry', 'parce que j\'avais faim')}
RAW = [
 # key, emoji, English (past), French (passé composé, "je"), reason (group and sorting box), clue EN, clue FR
 ('soccer', '⚽', 'played soccer', 'j\'ai joué au foot', 'sun', 'You play soccer outside. When is it nice to play outside?', 'On joue au foot dehors. Quand est-ce que c\'est agréable de jouer dehors ?'),
 ('tag', '🏃‍♀️', 'played tag', 'j\'ai joué à chat', 'sun', 'You run outside when you play tag. When is it nice to run outside?', 'On court dehors quand on joue à chat. Quand est-ce que c\'est agréable de courir dehors ?'),
 ('walkpark', '🏞️', 'walked to the park', 'j\'ai marché jusqu\'au parc', 'sun', 'The park is outside. When is it nice to walk outside?', 'Le parc est dehors. Quand est-ce que c\'est agréable de marcher dehors ?'),
 ('tree', '🌳', 'climbed a tree', 'j\'ai grimpé dans un arbre', 'sun', 'Trees are outside, and a wet tree is slippery! When is a tree dry?', 'Les arbres sont dehors, et un arbre mouillé, ça glisse ! Quand est-ce qu\'un arbre est sec ?'),
 ('beach', '🏖️', 'went to the beach', 'je suis allée à la plage', 'sun', 'The beach is outside. When is it nice to go to the beach?', 'La plage est dehors. Quand est-ce que c\'est agréable d\'aller à la plage ?'),
 ('ducks', '🦆', 'watched the ducks', 'j\'ai regardé les canards', 'sun', 'The ducks are outside, at the pond. When is it nice to be outside?', 'Les canards sont dehors, à la mare. Quand est-ce que c\'est agréable d\'être dehors ?'),
 ('home', '🏠', 'stayed home', 'je suis restée à la maison', 'rain', 'You stay home when the weather is bad. And food is not the reason: you can eat at home or at the bakery!', 'On reste à la maison quand il fait mauvais. Et la faim n\'est pas la raison : on peut manger à la maison ou à la boulangerie !'),
 ('movie', '🎬', 'watched a movie', 'j\'ai regardé un film', 'rain', 'A movie is a good idea when you can\'t play outside. When is that?', 'Un film, c\'est une bonne idée quand on ne peut pas jouer dehors. C\'est quand ?'),
 ('cartoon', '📺', 'watched a cartoon', 'j\'ai regardé un dessin animé', 'rain', 'You watch a cartoon inside, when you can\'t play outside. When is that?', 'On regarde un dessin animé à l\'intérieur, quand on ne peut pas jouer dehors. C\'est quand ?'),
 ('game', '🎲', 'played a board game', 'j\'ai joué à un jeu de société', 'rain', 'A board game is an inside game. When do you play inside?', 'Un jeu de société, c\'est un jeu d\'intérieur. Quand est-ce qu\'on joue à l\'intérieur ?'),
 ('dance', '💃', 'danced in my room', 'j\'ai dansé dans ma chambre', 'rain', 'Your room is inside. When do you play inside all day?', 'Ta chambre est à l\'intérieur. Quand est-ce qu\'on joue à l\'intérieur toute la journée ?'),
 ('pasta', '🍝', 'cooked pasta for lunch', 'j\'ai préparé des pâtes pour le déjeuner', 'hungry', 'Pasta is food! When do you want food?', 'Les pâtes, ça se mange ! Quand est-ce qu\'on veut manger ?'),
 ('pancakes', '🥞', 'cooked pancakes for breakfast', 'j\'ai préparé des pancakes pour le petit déjeuner', 'hungry', 'Pancakes are food! When do you want food?', 'Les pancakes, ça se mange ! Quand est-ce qu\'on veut manger ?'),
 ('eggs', '🍳', 'cooked eggs', 'j\'ai préparé des œufs', 'hungry', 'Eggs are food! When do you want food?', 'Les œufs, ça se mange ! Quand est-ce qu\'on veut manger ?'),
 ('bakery', '🥖', 'went to the bakery for a snack', 'je suis allée à la boulangerie pour un goûter', 'hungry', 'A bakery sells bread and cakes. When do you want bread and cakes?', 'Une boulangerie vend du pain et des gâteaux. Quand est-ce qu\'on veut du pain et des gâteaux ?'),
]
# the sort cards say more (for lunch, for breakfast, for a snack); the chain, Big talk and book keep the short form
SHORT = {'pasta': ('cooked pasta', 'j\'ai préparé des pâtes'), 'pancakes': ('cooked pancakes', 'j\'ai préparé des pancakes'), 'bakery': ('went to the bakery', 'je suis allée à la boulangerie')}
# the four food cards also take a second fair box; the best reason (hungry) is named in the feedback
OK2 = {'pasta': 'rain', 'pancakes': 'rain', 'eggs': 'rain', 'bakery': 'sun'}
A = []; IT = {}
for k, e, en, fr, z, hint, hintfr in RAW:
    a = dict(k='a_' + k, e=e, w=en, fr=fr, s='Last weekend, I %s.' % en, sfr='Le week-end dernier, %s.' % fr, z=z,
             full='I %s %s.' % (en, BC[z][0]), fullfr='%s %s.' % (cap(fr), BC[z][1]), hint=hint, hintfr=hintfr)
    a['sh'], a['shfr'] = SHORT.get(k, (en, fr))
    if k in OK2: a['ok'] = [z, OK2[k]]
    A.append(a); IT[k] = a

G = [dict(z='sun', em='☀️', name='When it was sunny…', fr='quand il faisait beau…'), dict(z='rain', em='🌧️', name='When it was rainy…', fr='quand il pleuvait…'),
     dict(z='hungry', em='😋', name='When I was hungry…', fr='quand j\'avais faim…')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['What did you do yesterday?', [["Yesterday, I …", "Hier, j'ai …"], ["Yesterday, I went to school, and then I …", "Hier, je suis allée à l'école, et ensuite j'ai …"], ["Yesterday, I played …, and then I watched … It was fun!", "Hier, j'ai joué …, et ensuite j'ai regardé … C'était amusant !"]]],
 w3=['You are at the bakery. What would you like?', [["I would like a croissant, please.", "Je voudrais un croissant, s'il vous plaît."], ["I would like … and …, please.", "Je voudrais … et …, s'il vous plaît."], ["How much is the …? It is … dollars.", "Combien coûte … ? Ça coûte … dollars."]]],
 w4=['Do you like the weekend? Why?', [["Yes, I like the weekend because…", "Oui, j'aime le week-end parce que…"], ["I like Saturday because…", "J'aime le samedi parce que…"], ["My favorite day is … because…", "Mon jour préféré, c'est … parce que…"]]])

W = [
 ["⏪", "What did you do yesterday? Tell me two things!", "Qu'est-ce que tu as fait hier ? Dis-moi deux choses !", "Yesterday, I …, and then I …", "Hier, j'ai …, et ensuite j'ai …"],
 ["🌳", "Do you remember Mimi's yesterday? What did she climb? What did she cook?", "Tu te souviens de la journée d'hier de Mimi ? Où est-ce qu'elle a grimpé ? Qu'est-ce qu'elle a préparé ?", "She climbed the big tree. She cooked fish.", "Elle a grimpé dans le grand arbre. Elle a préparé du poisson."],
 ["🤫", "Say it for yesterday: I walk, I play, I go.", "Dis-le pour hier : I walk, I play, I go.", "Yesterday, I walked, I played, and I went.", "Hier, j'ai marché, j'ai joué et je suis allée."],
 ["💵", "You have five dollars. The robot is nine dollars. Can you buy it?", "Tu as cinq dollars. Le robot coûte neuf dollars. Tu peux l'acheter ?", "No, I can't. It is too expensive.", "Non, je ne peux pas. C'est trop cher."],
 ["🛍️", "You are the customer at the toy shop! Ask the price, and then ask politely.", "C'est toi la cliente au magasin de jouets ! Demande le prix, puis demande poliment.", "How much is the …? I would like the …, please.", "Combien coûte … ? Je voudrais …, s'il vous plaît."],
 ["⏰", "When do you wake up on Saturday?", "Quand est-ce que tu te réveilles le samedi ?", "On Saturday, at … o'clock, I wake up.", "Le samedi, à … heures, je me réveille."]]

S = [
 ['s1', 'day', '☀️ Saturday morning · samedi matin', '⚽', "On Saturday, it was sunny. First, I played soccer in the park with my friend Mia.", "Samedi, il faisait beau. D'abord, j'ai joué au foot au parc avec mon amie Mia."],
 ['s2', 'day', '🌤️ Saturday afternoon · samedi après-midi', '🥖', "Then I went to the bakery because I was hungry. Yum, a big cookie!", "Ensuite, je suis allée à la boulangerie parce que j'avais faim. Miam, un gros cookie !"],
 ['s3', 'day', '🌧️ Sunday morning · dimanche matin', '🏠', "On Sunday, it was rainy. First, I stayed home, and I cleaned my room.", "Dimanche, il pleuvait. D'abord, je suis restée à la maison, et j'ai rangé ma chambre."],
 ['s4', 'day', '🌧️ Sunday afternoon · dimanche après-midi', '🎬', "Then I watched a movie because it was rainy. After that, I danced in my room!", "Ensuite, j'ai regardé un film parce qu'il pleuvait. Après ça, j'ai dansé dans ma chambre !"],
 ['s5', 'dusk', '🌆 Sunday evening · dimanche soir', '🛏️', "Finally, I went to bed early because I was tired. Elina, what did you do last weekend?", "Enfin, je suis allée me coucher tôt parce que j'étais fatiguée. Elina, qu'est-ce que tu as fait le week-end dernier ?"]]

Q = [
 ['q1', 'What did Mimi do first on Saturday?', 'Qu\'est-ce que Mimi a fait en premier samedi ?', [
  ['🥖 She went to the bakery.', 'Elle est allée à la boulangerie.', 0, "Not quite: that was after. FIRST, Mimi played soccer. THEN she went to the bakery.", "Pas tout à fait : ça, c'était après. D'ABORD, Mimi a joué au foot. ENSUITE, elle est allée à la boulangerie."],
  ['⚽ She played soccer.', 'Elle a joué au foot.', 1, 'Yes! "First, she played soccer." Then she went to the bakery.', "Oui ! « First, she played soccer. » Ensuite, elle est allée à la boulangerie."],
  ['🎬 She watched a movie.', 'Elle a regardé un film.', 0, "Not quite: the movie was on Sunday. On Saturday, first Mimi played soccer.", "Pas tout à fait : le film, c'était dimanche. Samedi, d'abord Mimi a joué au foot."]]],
 ['q2', 'Why did Mimi go to the bakery?', 'Pourquoi Mimi est-elle allée à la boulangerie ?', [
  ['😋 Because she was hungry.', 'Parce qu\'elle avait faim.', 1, 'Yes! "She went to the bakery because she was hungry."', "Oui ! « She went to the bakery because she was hungry. »"],
  ['🌧️ Because it was rainy.', 'Parce qu\'il pleuvait.', 0, "Not quite: it was sunny on Saturday. Mimi went to the bakery because she was hungry.", "Pas tout à fait : samedi, il faisait beau. Mimi est allée à la boulangerie parce qu'elle avait faim."],
  ['😴 Because she was tired.', 'Parce qu\'elle était fatiguée.', 0, "Not quite: Mimi was tired on Sunday evening. She went to the bakery because she was hungry.", "Pas tout à fait : Mimi était fatiguée dimanche soir. Elle est allée à la boulangerie parce qu'elle avait faim."]]],
 ['q3', 'Why did Mimi watch a movie on Sunday?', 'Pourquoi Mimi a-t-elle regardé un film dimanche ?', [
  ['☀️ Because it was sunny.', 'Parce qu\'il faisait beau.', 0, "Not quite: it was sunny on Saturday. On Sunday, it was rainy!", "Pas tout à fait : il faisait beau samedi. Dimanche, il pleuvait !"],
  ['😋 Because she was hungry.', 'Parce qu\'elle avait faim.', 0, "Hmm, you can't eat a movie! Mimi watched a movie because it was rainy.", "Hmm, un film, ça ne se mange pas ! Mimi a regardé un film parce qu'il pleuvait."],
  ['🌧️ Because it was rainy.', 'Parce qu\'il pleuvait.', 1, 'Yes! "She watched a movie because it was rainy."', "Oui ! « She watched a movie because it was rainy. »"]]],
 ['q4', 'Which day do YOU like best: Mimi\'s Saturday or Mimi\'s Sunday? Why?', 'Quel jour est-ce que TU préfères : le samedi de Mimi ou le dimanche de Mimi ? Pourquoi ?', [
  ['☀️ Saturday, because…', 'samedi, parce que…', 1, 'Tell me why! "I like Saturday because Mimi played soccer."', "Dis-moi pourquoi ! « Je préfère samedi parce que Mimi a joué au foot. »"],
  ['🌧️ Sunday, because…', 'dimanche, parce que…', 1, 'Tell me why! "I like Sunday because Mimi danced in her room."', "Dis-moi pourquoi ! « Je préfère dimanche parce que Mimi a dansé dans sa chambre. »"],
  ['🤩 Both days, because…', 'les deux jours, parce que…', 1, 'Tell me why! "I like both days because the weekend is fun."', "Dis-moi pourquoi ! « J'aime les deux jours parce que le week-end, c'est amusant. »"]]]]

def PC(k, e, w, fr): return dict(k='ch_' + k, e=e, w=w, fr=fr, c='I ' + w)
def PA(pre, k): a = IT[k]; return PC(pre + k, a['e'], a['sh'], a['shfr'])
CHAIN = [
 dict(id='sat', em='☀️', name='Saturday', namefr='samedi', frame='On Saturday,', fr='Samedi', pool=[PA('sat_', 'soccer'), PA('sat_', 'walkpark'), PA('sat_', 'pancakes'), PC('sat_room', '🧹', 'cleaned my room', 'j\'ai rangé ma chambre'),
  PC('sat_help', '🤝', 'helped at home', 'j\'ai aidé à la maison'), PA('sat_', 'movie'), PC('sat_bed', '🛏️', 'went to bed', 'je suis allée me coucher')]),
 dict(id='sun', em='🌧️', name='a rainy Sunday', namefr='un dimanche de pluie', frame='On Sunday,', fr='Dimanche', pool=[PA('sun_', 'home'), PA('sun_', 'dance'), PA('sun_', 'game'), PA('sun_', 'pasta'), PA('sun_', 'cartoon'),
  PC('sun_help', '🤝', 'helped at home', 'j\'ai aidé à la maison'), PC('sun_bed', '🛏️', 'went to bed early', 'je suis allée me coucher tôt')])]
CON = [['c_first', 'first', 'd\'abord'], ['c_then', 'then', 'ensuite'], ['c_next', 'next', 'après'], ['c_after', 'after that', 'après ça'], ['c_finally', 'and finally', 'et enfin']]

def FC(k, e, w, fr, s=None): return dict(k=k, e=e, w=w, fr=fr, s=s or w)
NB = dict(nextBtn='➡ Round 2: Mimi\'s weekend', back='⬅ Back to round 1: Mia\'s Saturday')
FIX = [
 dict(cards=[FC('f_pan', '🥞', 'cooked pancakes for breakfast', 'a préparé des pancakes pour le petit déjeuner', 'Mia cooked pancakes for breakfast.'), FC('f_table', '🧽', 'cleaned the table', 'a nettoyé la table', 'Mia cleaned the table.'),
             FC('f_walk', '🏞️', 'walked to the park', 'a marché jusqu\'au parc', 'Mia walked to the park.'), FC('f_soccer', '⚽', 'played soccer in the park', 'a joué au foot au parc', 'Mia played soccer in the park.'),
             FC('f_school', '🏫', 'went to school', 'est allée à l\'école', 'Mia went to school.')],
  intruder='f_school', order=['f_pan', 'f_table', 'f_walk', 'f_soccer'], labels=[['First', 'd\'abord'], ['Then', 'ensuite'], ['After that', 'après ça'], ['Finally', 'enfin']],
  intro='Here is my friend Mia\'s Saturday, but the cards are mixed up! And one card is <b>not</b> for a Saturday. Which one? Why?', introfr='Voici le samedi de mon amie Mia, mais les cartes sont mélangées ! Et une carte n\'est <b>pas</b> pour un samedi. Laquelle ? Pourquoi ?',
  why='There is no school on Saturday! Saturday is the weekend. Now put Mia\'s Saturday in order.', whyfr='Il n\'y a pas école le samedi ! Le samedi, c\'est le week-end. Maintenant, mets le samedi de Mia dans l\'ordre.',
  belongs='is something Mia did on Saturday.', belongsfr=': Mia a fait ça samedi.',
  hint='Think: pancakes are for breakfast, so Mia cooked first. You clean the table after breakfast. And you walk to the park before you play soccer there!', hintfr='Réfléchis : les pancakes, c\'est pour le petit déjeuner, donc Mia a cuisiné en premier. On nettoie la table après le petit déjeuner. Et on marche jusqu\'au parc avant d\'y jouer au foot !',
  done='Now tell it: "On Saturday, first Mia cooked pancakes for breakfast. Then she cleaned the table. After that, she walked to the park. Finally, she played soccer in the park."', donefr='Maintenant, raconte : « Samedi, d\'abord Mia a préparé des pancakes pour le petit déjeuner. Ensuite, elle a nettoyé la table. Après ça, elle a marché jusqu\'au parc. Enfin, elle a joué au foot au parc. »', **NB),
 dict(cards=[FC('f2_soccer', '⚽', 'played soccer', 'j\'ai joué au foot', 'I played soccer.'), FC('f2_bakery', '🥖', 'went to the bakery', 'je suis allée à la boulangerie', 'I went to the bakery.'),
             FC('f2_movie', '🎬', 'watched a movie', 'j\'ai regardé un film', 'I watched a movie.'), FC('f2_bed', '🛏️', 'went to bed early', 'je suis allée me coucher tôt', 'I went to bed early.'),
             FC('f2_snow', '⛄', 'played in the snow', 'j\'ai joué dans la neige', 'I played in the snow.')],
  intruder='f2_snow', order=['f2_soccer', 'f2_bakery', 'f2_movie', 'f2_bed'], labels=[['Saturday: first', 'samedi : d\'abord'], ['Saturday: then', 'samedi : ensuite'], ['Sunday: then', 'dimanche : ensuite'], ['Sunday: finally', 'dimanche : enfin']],
  intro='Now my weekend! Do you remember my story? Put my cards in order. But one card is <b>not</b> in my weekend. Which one? Why?', introfr='Maintenant, mon week-end ! Tu te souviens de mon histoire ? Mets mes cartes dans l\'ordre. Mais une carte n\'est <b>pas</b> dans mon week-end. Laquelle ? Pourquoi ?',
  why='There was no snow! It was sunny on Saturday, and it was rainy on Sunday. Now put my weekend in order.', whyfr='Il n\'y avait pas de neige ! Il faisait beau samedi, et il pleuvait dimanche. Maintenant, mets mon week-end dans l\'ordre.',
  belongs='is in my weekend story.', belongsfr='est dans l\'histoire de mon week-end.',
  hint='Think about my story. Saturday was sunny: soccer first, then the bakery. Sunday was rainy: a movie, and bed at the end!', hintfr='Pense à mon histoire. Samedi, il faisait beau : d\'abord le foot, ensuite la boulangerie. Dimanche, il pleuvait : un film, et le lit à la fin !',
  done='Now tell about my weekend: "On Saturday, first I played soccer. Then I went to the bakery. On Sunday, I watched a movie because it was rainy. Finally, I went to bed early."', donefr='Maintenant, raconte mon week-end : « Samedi, d\'abord j\'ai joué au foot. Ensuite, je suis allée à la boulangerie. Dimanche, j\'ai regardé un film parce qu\'il pleuvait. Enfin, je suis allée me coucher tôt. »', **NB)]

TS = [
 ['📅', 'Saturday and Sunday', 'Samedi et dimanche,', '🎉', 'are the weekend.', 'c\'est le week-end.', True, 'The weekend is Saturday and Sunday.', 'Le week-end, c\'est samedi et dimanche.'],
 ['😴', 'First you sleep,', 'D\'abord on dort,', '🛏️', 'then you go to bed.', 'ensuite on va se coucher.', False, 'First you go to bed, then you sleep!', 'D\'abord on va se coucher, ensuite on dort !'],
 ['📅', 'The day after Saturday', 'Le lendemain du samedi', '☀️', 'is Sunday.', 'c\'est dimanche.', True, 'First comes Saturday, then Sunday.', 'D\'abord vient samedi, ensuite dimanche.'],
 ['📅', 'The day after Sunday', 'Le lendemain du dimanche', '🎒', 'is Friday.', 'c\'est vendredi.', False, 'The day after Sunday is Monday. Friday comes before Saturday!', 'Le lendemain du dimanche, c\'est lundi. Vendredi vient avant samedi !'],
 ['🥞', 'First you cook pancakes,', 'D\'abord on prépare les pancakes,', '😋', 'then you eat them.', 'ensuite on les mange.', True, 'You cook first, and then you eat. Yum!', 'On cuisine d\'abord, et ensuite on mange. Miam !'],
 ['🗓️', 'A weekend', 'Un week-end', '🔟', 'has ten days.', 'dure dix jours.', False, 'A weekend has two days: Saturday and Sunday.', 'Un week-end dure deux jours : samedi et dimanche.'],
 ['🗓️', 'A weekend', 'Un week-end', '2️⃣', 'has two days.', 'dure deux jours.', True, 'Saturday and Sunday: two days!', 'Samedi et dimanche : deux jours !'],
 ['⚽', 'A soccer team', 'Une équipe de foot', '1️⃣', 'has one player.', 'a un seul joueur.', False, 'A soccer team has eleven players on the field.', 'Une équipe de foot a onze joueurs sur le terrain.'],
 ['⚽', 'In soccer,', 'Au foot,', '🦶', 'you kick the ball with your foot.', 'on tape dans le ballon avec le pied.', True, 'That is why the game is also called football.', 'C\'est pour ça qu\'on appelle aussi ce jeu le football.'],
 ['🥖', 'A bakery', 'Une boulangerie', '🎬', 'shows movies.', 'passe des films.', False, 'A bakery sells bread. A movie theater shows movies!', 'Une boulangerie vend du pain. C\'est le cinéma qui passe des films !'],
 ['🌧️', 'When it is rainy,', 'Quand il pleut,', '☂️', 'an umbrella keeps you dry.', 'un parapluie te garde au sec.', True, 'You open an umbrella in the rain.', 'On ouvre un parapluie sous la pluie.'],
 ['📅', 'Monday', 'Lundi', '🎉', 'is a part of the weekend.', 'fait partie du week-end.', False, 'Monday is a school day. The weekend is Saturday and Sunday!', 'Lundi, c\'est un jour d\'école. Le week-end, c\'est samedi et dimanche !']]

SND = dict(w_west='west', w_vest='vest', w_wet='wet', w_vet='vet', w_went='went', w_vent='vent', w_whale='whale', w_veil='veil')

WY = [
 ['wy1', 'On Saturday, would you rather stay home or go to the park?', 'Samedi, tu préfères rester à la maison ou aller au parc ?', ['🏠', 'stay home', 'rester à la maison'], ['🏞️', 'go to the park', 'aller au parc']],
 ['wy2', 'Would you rather have a sunny weekend at the park or a rainy weekend with movies?', 'Tu préfères un week-end ensoleillé au parc ou un week-end de pluie avec des films ?', ['☀️', 'a sunny weekend at the park', 'un week-end ensoleillé au parc'], ['🌧️', 'a rainy weekend with movies', 'un week-end de pluie avec des films']],
 ['wy3', 'On Sunday morning, would you rather cook pancakes or go to the bakery?', 'Dimanche matin, tu préfères préparer des pancakes ou aller à la boulangerie ?', ['🥞', 'cook pancakes', 'préparer des pancakes'], ['🥖', 'go to the bakery', 'aller à la boulangerie']],
 ['wy4', 'Would you rather dance in your room or play a board game?', 'Tu préfères danser dans ta chambre ou jouer à un jeu de société ?', ['💃', 'dance in my room', 'danser dans ma chambre'], ['🎲', 'play a board game', 'jouer à un jeu de société']],
 ['wy5', 'Would you rather have a three-day weekend or no homework all week?', 'Tu préfères avoir trois jours de week-end ou pas de devoirs de toute la semaine ?', ['🎉', 'a three-day weekend', 'trois jours de week-end'], ['📚', 'no homework all week', 'pas de devoirs de toute la semaine']],
 ['wy6', 'Would you rather spend the weekend with Mimi or with your friends?', 'Tu préfères passer le week-end avec Mimi ou avec tes amis ?', ['🐱', 'with Mimi', 'avec Mimi'], ['🧒', 'with my friends', 'avec mes amis']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
def FIRST(k, wfr): a = IT[k]; return O(a['e'], a['sh'], wfr, 'On Saturday, first I %s.' % a['sh'], 'Samedi, d\'abord %s.' % a['shfr'])
def THEN(k, r, w, wfr): a = IT[k]; return O(a['e'], w, wfr, 'Then I %s %s.' % (a['sh'], BCX[r][0]), 'Ensuite, %s %s.' % (a['shfr'], BCX[r][1]))
BCX = dict(BC, tired=('because I was tired', 'parce que j\'étais fatiguée'))
def BIG(k1, r1, k2, r2, w, wfr):
    a, b = IT[k1], IT[k2]
    return O(a['e'] + b['e'], w, wfr, 'On Sunday, first I %s %s. Then I %s %s. It was fun!' % (a['sh'], BC[r1][0], b['sh'], BC[r2][0]),
             'Dimanche, d\'abord %s %s. Ensuite, %s %s. C\'était amusant !' % (a['shfr'], BC[r1][1], b['shfr'], BC[r2][1]))
SB = [
 dict(em='1️⃣', lab='On Saturday, first I…', fr='Samedi, d\'abord j\'ai…', opts=[FIRST('soccer', 'jouer au foot'), FIRST('pancakes', 'préparer des pancakes'), FIRST('walkpark', 'marcher jusqu\'au parc'), FIRST('home', 'rester à la maison'),
  O('🧹', 'cleaned my room', 'ranger ma chambre', 'On Saturday, first I cleaned my room.', 'Samedi, d\'abord j\'ai rangé ma chambre.')]),
 dict(em='2️⃣', lab='Then I… because…', fr='Ensuite, j\'ai… parce que…', opts=[THEN('bakery', 'hungry', 'bakery · hungry', 'la boulangerie · faim'), THEN('movie', 'rain', 'movie · rainy', 'un film · la pluie'), THEN('tag', 'sun', 'tag · sunny', 'jouer à chat · le soleil'),
  O('🛏️', 'bed · tired', 'au lit · fatiguée', 'Then I went to bed early because I was tired.', 'Ensuite, je suis allée me coucher tôt parce que j\'étais fatiguée.')]),
 dict(em='🌟', lab='The big one: first, then, because', fr='La grande : first, then, because', opts=[
  BIG('pancakes', 'hungry', 'walkpark', 'sun', 'pancakes + park', 'pancakes + parc'), BIG('home', 'rain', 'pasta', 'hungry', 'home + pasta', 'maison + pâtes'),
  BIG('soccer', 'sun', 'bakery', 'hungry', 'soccer + bakery', 'foot + boulangerie'), BIG('game', 'rain', 'eggs', 'hungry', 'game + eggs', 'jeu + œufs')]),
 dict(em='⭐', lab='My weekend was… because…', fr='Mon week-end était… parce que…', opts=[
  O('👫', 'friends', 'mes amis', 'My weekend was great because I played with my friends.', 'Mon week-end était super parce que j\'ai joué avec mes amis.'),
  O('🎬', 'movie', 'un film', 'My weekend was fun because I watched a movie.', 'Mon week-end était amusant parce que j\'ai regardé un film.'),
  O('🏠', 'home', 'à la maison', 'My weekend was quiet because I stayed home.', 'Mon week-end était calme parce que je suis restée à la maison.'),
  O('🏞️', 'the park', 'le parc', 'My weekend was great because I went to the park.', 'Mon week-end était super parce que je suis allée au parc.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
def BN(k): a = IT[k]; return dict(e=a['e'], w=a['sh'], fr=a['shfr'], said=a['sh'])   # no period: line 2 finishes the sentence
def BA(k): a = IT[k]; return B(a['e'], a['sh'], a['shfr'])
BOOK = [
 dict(id='b1', lbl='1️⃣ Last weekend, first I', say='Last weekend, first I', lblfr='Le week-end dernier, d\'abord j\'ai…', opts=[BN(k) for k in ('soccer', 'walkpark', 'home', 'movie', 'pancakes', 'bakery')]),
 dict(id='b2', lbl='💡 because', say='because', lblfr='parce que…', opts=[B('☀️', 'it was sunny', 'il faisait beau'), B('🌧️', 'it was rainy', 'il pleuvait'), B('😋', 'I was hungry', 'j\'avais faim')]),
 dict(id='b3', lbl='2️⃣ Then I', say='Then I', lblfr='Ensuite, j\'ai…', opts=[BA('cartoon'), BA('game'), BA('dance'), B('🤝', 'helped at home', 'j\'ai aidé à la maison'), B('🛏️', 'went to bed', 'je suis allée me coucher')])]

DATA = '\n'.join([
 "var CONFETTI=['🎉','⚽','🥖','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l31';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Tell Mimi about your weekend!';",
 '',
 '/* vocabulary: 15 things done last weekend. z = the reason that goes with the card (the group on the words slide AND the box of the sorting game) */',
 'var G=' + J(G) + ';',
 rows('A', A),
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 30 and 29 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lesson 30 three times, Lesson 29 twice, Lesson 28 once */',
 rows('W', W),
 '',
 '/* story */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain with the five linking words: "On Saturday, first I played soccer, then I cooked pancakes, and finally I went to bed!" */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='actions',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting = match each action with its reason; the four food cards also take a second fair box (ok), and the feedback names the best reason */',
 '''var SORT={zones:[{id:'sun',cls:'m',em:'☀️',name:'…because it was sunny.',fr:'…parce qu\\'il faisait beau.'},{id:'rain',cls:'a',em:'🌧️',name:'…because it was rainy.',fr:'…parce qu\\'il pleuvait.'},{id:'hungry',cls:'e',em:'😋',name:'…because I was hungry.',fr:'…parce que j\\'avais faim.'}],
 ok:function(it){return it.ok||[it.z];},
 right:function(it,ok){return ok.length>1?'✅ Good thinking! The best reason is: "'+it.full+'"<span class="fr">Bien réfléchi ! La meilleure raison, c\\'est : « '+it.fullfr+' »</span>':'✅ Great sentence! "'+it.full+'"<span class="fr">Bravo ! « '+it.fullfr+' »</span>';},
 wrong:function(it,z){return '🤔 Hmm… '+it.hint+' Try again!<span class="fr">'+it.hintfr+' Essaie encore !</span>';},
 doneMsg:'Now ask me about MY weekend: "Why did you stay home?"<span class="fr">Maintenant, pose-moi des questions sur MON week-end : « Why did you stay home ? » (Pourquoi es-tu resté à la maison ?)</span>'};''',
 '',
 '/* critical thinking: intruder + one order */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: W (weekend, went) against V */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("We went for a wet walk in the woods on the weekend!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: box 3 is the stretch, three linked sentences with first, then and because; box 4 is her real weekend */',
 rows('SB', SB),
 '',
 '/* My English Book: lines 1 and 2 make one sentence (the reason must fit the action); line 3 is the next action */',
 rows('BOOK', BOOK),
])
