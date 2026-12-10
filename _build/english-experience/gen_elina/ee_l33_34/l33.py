# Elina, Lesson 33: Mimi's Big Adventure — retell a story in order (first, then, after that, finally). Stage 3.
# The story has four places, one for each connector: the garden (first), the park (then), the forest (after that), home (finally).
# Past forms used: regular -ed verbs (walked, kicked, climbed, played, watched, looked, opened, waved, talked,
# cooked, napped, finished; jumped in the second chain and the book) + went and found (ready-made since Lesson 26). No other irregular past form is asked of her.
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))

STORY4 = 'First, Mimi found a map. Then she walked to the park. After that, she climbed a tall tree. Finally, she went home.'
STORY4FR = "D'abord, Mimi a trouvé une carte. Ensuite, elle a marché jusqu'au parc. Après ça, elle a grimpé dans un grand arbre. Enfin, elle est rentrée à la maison."

C = dict(
FILE='Elina_Lesson33_MimisBigAdventure.html', N='33', title="Mimi's Big Adventure", topic="Mimi's Big Adventure",
s1_h="Mimi's Big Adventure 🗺️", s1_hfr='La grande aventure de Mimi',
s1_bibi="Hi Elina! Yesterday, I went on a big adventure, and I found a treasure! I want to tell my story to all my friends, but my story is all mixed up. What comes first? What comes next? You are the expert! Can you help me?",
s1_bibifr="Salut Elina ! Hier, je suis partie pour une grande aventure, et j'ai trouvé un trésor ! Je veux raconter mon histoire à tous mes amis, mais mon histoire est toute mélangée. Qu'est-ce qui vient en premier ? Et ensuite ? C'est toi l'experte ! Tu peux m'aider ?",
s1_goal='tell a story in order: "%s"' % STORY4,
s1_goalfr='raconter une histoire dans l\'ordre : « %s »' % STORY4FR,
s1_pattern='a story in four steps, each with its little word: "<b>First,</b> Mimi found a map. <b>Then</b> she walked to the park. <b>After that,</b> she climbed a tall tree. <b>Finally,</b> she went home." Mimi tells it with "I"; Elina retells it with "Mimi" and "she" (Lesson 22). The past forms are the ones from Lessons 30–31 (walked, played, watched, went) plus more regular -ed verbs and "found" (Lesson 26). The four places make the order easy to remember: the garden, the park, the forest, home. The <b>stretch</b> on the Big talk slide is the whole story: four linked sentences with no stopping, then again with the screen hidden.',
s1_traps='"First, Mimi <i>walk</i> to the park" → walk<b>ed</b> (the -ed of Lesson 30; "walked", "jumped" and "looked" are ONE beat, with a little T at the end: "wokt", not "walk-ed"); "she goed" → she <b>went</b>; "she finded" → she <b>found</b>; "After, she climbed…" (Après, …) → <b>After that,</b> she climbed…; "At the end" / "Finish" → <b>Finally</b>; "Mimi <i>is</i> climbed" (elle est…) → Mimi climbed; "she" for Mimi, never "he" or "it"; the B of "climbed" is silent; the L of "walked" and "talked" is silent.',
s1_fact='cats are great climbers: their claws are curved like little hooks, so going UP a tree is easy. Coming down is harder!',
s1_correct='"Yes! Then she <i>walked</i> to the park."',
w2='🏖️ What are you going to do this weekend?', w2fr='Qu\'est-ce que tu vas faire ce week-end ?',
w3='🎉 What did you do last weekend?', w3fr='Qu\'est-ce que tu as fait le week-end dernier ?',
w4='📖 Do you like adventure stories?', w4fr='Tu aimes les histoires d\'aventure ?',
s2_ask='"And you? What are you going to do this weekend?" · "Do you like adventure stories?"',
s2_askfr='À toi : « Et toi ? Qu\'est-ce que tu vas faire ce week-end ? » · « Tu aimes les histoires d\'aventure ? »',
s2_tutor='Push for full sentences ("Play." → "I am going to play because it is fun."). Questions 2 and 3 bring back the last two lessons: "I am going to… because…" (Lesson 32) and "First, I…, then I… because…" (Lesson 31). If she did My English Book page 32, start by asking her to read it to you. Question 4 opens today\'s topic: an adventure is a big trip where you find new things. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 29 to 32!',
s3_leadfr='Six questions des leçons 29 à 32 !',
s3_tutor='🏖️ and 🌅 "I am going to… because…" (L32) · 🎉 "First, I…, then I…" and 💛 "My weekend was great because…" (L31) · 📺 "Yesterday, I played…, and then I watched… It was fun!" (L30) · 🛍️ "I would like…, please. How much is it?" (L29). The wheel picks at random; spin again when a question comes back. Help her with a past form if she needs one (say it, she repeats the whole sentence). ⭐ for each full sentence; a second ⭐ when she asks you the question back.',
s4_h='🐱 Mimi and the Treasure Map', s4_hfr='Mimi et la carte au trésor',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the time tag: morning → morning → afternoon → evening → night. Show her the four little words at the start of the pictures: <b>First</b> (picture 1), <b>Then</b> (picture 2), <b>After that</b> (picture 3), <b>Finally</b> (picture 5). Thinking questions: after picture 2, "Is the treasure at the park? Where is Mimi going to look now?" (a guess with "I think…" is perfect). After picture 4, "What is the treasure? Is it a good treasure for a cat? Why?" Mimi says "I"; when Elina retells it, she says "Mimi" or "she". Picture 5 brings back "because I was tired" from Lesson 31.',
s5_tutor='She says the full answer before you click ("She found a map." / "It is under a tree in the forest."). Question 1 brings back "What did … find? … found…" (Lesson 26), question 2 "Where is…? It is under…" (Lessons 21 and 24). Question 3 is about the ORDER: "finally" is the end of the story. Last question has no wrong answer: it\'s her opinion with <b>because</b>.',
s6_kick='16 story cards',
s6_h='🗺️ Mimi\'s Adventure, Step by Step', s6_hfr='L\'aventure de Mimi, étape par étape',
s6_lead='Here is the <b>whole</b> adventure: four places, four cards in each place. Tap a picture to hear what Mimi did. Then say it: <b>"Mimi walked to the park."</b>',
s6_leadfr='Voici <b>toute</b> l\'aventure : quatre endroits, quatre cartes par endroit. Touche une image pour écouter ce que Mimi a fait. Puis dis-le : « Mimi walked to the park. » (Mimi a marché jusqu\'au parc.)',
s6_tutor='Round 1: tap each card; she repeats the sentence (⭐ each). Go place by place and say the little word with her: "<b>First</b>, in the garden… <b>Then</b>, at the park… <b>After that</b>, in the forest… <b>Finally</b>, at home…" Listen for the -ed: "walked", "kicked", "looked", "watched", "talked", "cooked" and "napped" end with a T sound; "opened", "waved", "played" and "climbed" end with a D sound; never "walk-ed". Round 2: press <b>Hide the words</b>, point to a picture and ask "What did Mimi do?"; she answers from memory. New words: a map, the treasure, a gate, yarn (a ball of yarn), a sofa, to wave goodbye, to nap. Every card belongs to one place: the map, the gate and Dot are in the garden; the ducks, the kites and the ball are at the park; the tall tree, the owl, the mushroom and the treasure are in the forest; the fish dinner, the sofa and the bed are at home. Ask "Where is Mimi?" for each group so the four places stick: the next games need them.',
s7_model='Mimi walked to the park!',
s7_modelfr='Mimi walked to the park !',
s7_tutor='Play 8–10 rounds. If she says the sentence before the picture hides ("Mimi climbed a tall tree!"), press <b>She said it!</b> (adds a star). Then the page shows and says it. Make it harder: she adds where it was in the story ("That was in the forest. That was after that!"), or she starts the sentence with the right little word: "After that, Mimi climbed a tall tree."',
s8_h='🔗 The Story Chain', s8_hfr='La chaîne de l\'histoire',
s8_lead='Tell Mimi\'s story from the start! Think: <b>what did Mimi do next?</b> Tell me, and I tap it. Each time, say the <b>whole story again</b> from the start and add one more part. The little words come on their own: <b>first, then, after that… and finally!</b>',
s8_leadfr='Raconte l\'histoire de Mimi depuis le début ! Réfléchis : <b>qu\'est-ce que Mimi a fait ensuite ?</b> Dis-le-moi, et je touche la carte. À chaque fois, redis <b>toute l\'histoire</b> depuis le début et ajoute une partie. Les petits mots arrivent tout seuls : first, then, after that… and finally (d\'abord, ensuite, après ça… et enfin) !',
STARTERS=[('first', 'd\'abord'), ('then', 'ensuite'), ('after that', 'après ça'), ('next', 'après'), ('and finally', 'et enfin')],
s8_tutor='This is the retelling, and a memory game: the six cards are the story, but <b>not in order</b> on the screen. She tells you what Mimi did next; you click what she says (the page does not check the order: if she jumps ahead, ask "Hmm, where is Mimi? Is she at the park yet?" and use <b>Undo</b>). The story order is: found a map → walked to the park → played with the ducks → climbed a tall tree → found the treasure → went home. With four parts the little words are exactly today\'s four: first, then, after that… and finally. When she\'s finished, press <b>Finish the chain</b>: <b>and finally</b> comes before the last part; she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Then switch to <b>my own adventure</b>: now SHE is the hero, with "I", and any order she likes is right: "On my big adventure, first I walked to the beach, then I jumped in the waves, and finally I went home!"',
s9_kick='When? · Sort the story',
s9_h='🗂️ First, Then, After That, or Finally?', s9_hfr='D\'abord, ensuite, après ça ou enfin ?',
s9_lead='Look at the card. Where is Mimi: in the garden, at the park, in the forest, or at home? So <b>when</b> is it in the story? Say the sentence with the right little word: <b>"Then Mimi walked to the park."</b> Then I put it where you say.',
s9_leadfr='Regarde la carte. Où est Mimi : dans le jardin, au parc, dans la forêt ou à la maison ? Alors, c\'est <b>quand</b> dans l\'histoire ? Dis la phrase avec le bon petit mot : « Then Mimi walked to the park. » (Ensuite, Mimi a marché jusqu\'au parc.) Puis je la place où tu dis.',
s9_tutor='This is her matching game: each card goes with one part of the story, and the four places are the clue (the garden = first, the park = then, the forest = after that, home = finally). No timer. She says the sentence with its little word (⭐ each), then you tap the box she chooses. If the box doesn\'t work, the page tells her where Mimi is and gives the order of the four places again; she tries again. If she has forgotten a card, go back to the story cards together: looking is allowed. When all 16 are placed, she picks one box and tells that part of the story in one breath: "Then Mimi walked to the park, played with the ducks, kicked a ball, and watched the kites."',
s10_next='➡ Round 2: Mimi\'s evening',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> ("Mimi didn\'t go to the Moon! That is not in the story." / "There is no elephant in Mimi\'s house!"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is the big adventure, from first to last; round 2 is a NEW little story she has never heard (Mimi\'s evening at home), so she must think, not remember. The page checks and explains. <b>Step 3:</b> she tells it with the four little words ("First, Mimi walked into the kitchen. Then she cooked a fish. After that, she finished her dinner. Finally, she went to bed."). ⭐ for the reason and for each sentence.',
s11_fix='No! A cat can\'t fly, but it can climb a tree!', s11_fixfr='Non ! Un chat ne peut pas voler, mais il peut grimper aux arbres !',
s11_e1='🐱', s11_t1='A cat', s11_t1fr='Un chat', s11_e2='✈️', s11_t2='can fly.', s11_t2fr='peut voler.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact (a cat has sharp claws, ducks can swim, people knit sweaters with yarn, a treasure map shows where the treasure is, "first" comes at the start of a story) or is really in Mimi\'s story (Mimi found a map in the garden). Most owls sleep in the day and wake up at night, so "An owl sleeps all night" is silly. She <b>fixes silly ones in a full sentence</b> (⭐). Then swap: she makes up a silly sentence about Mimi\'s adventure ("Mimi found the treasure in the fridge!") and you fix it.',
s12_kick='AW as in walk',
s12_h='😮 The Open-Mouth Sound: AW', s12_hfr='Le son de la grande bouche : AW',
s12_tongue='In <b>walk, tall, ball</b>, and <b>saw</b>, open your mouth big, like at the doctor: "aw"! Your lips don\'t move. Careful: you can\'t hear the L in <b>walk</b>. In the other words, your lips make a little circle at the end: "oh", like in <b>go</b>.',
s12_tonguefr='Dans walk, tall, ball et saw, ouvre grand la bouche, comme chez le docteur : « aw » ! Tes lèvres ne bougent pas. Attention : on n\'entend pas le L de « walk ». Dans les autres mots, tes lèvres font un petit rond à la fin : « oh », comme dans « go » (aller).',
s12_lead='Listen. Which one did you hear: the word with <b>AW</b> or the word with <b>OH</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec AW ou le mot avec OH ? Puis dis les deux !',
PAIRS=[('aw_saw', 'saw', 'aw_so', 'so'), ('aw_ball', 'ball', 'aw_bowl', 'bowl'), ('aw_walk', 'walk', 'aw_woke', 'woke'), ('aw_hall', 'hall', 'aw_hole', 'hole')],
s12_tw='Mimi saw a small ball on a tall wall! 🧱',
s12_twfr='Mimi a vu une petite balle sur un grand mur !',
s12_tutor='French has no "aw" that stays open and still, so "walk" often comes out like "woke" and "saw" like "so". The long O comes back from Lesson 23 (go, hope); today it is the other word of each pair. The purple word in each pair has AW. Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: if her "walk" sounds like "woke", "guess" the wrong one so she hears why it matters. Finish with the twister: slow, normal, fast. AW words to listen for: saw, small, ball, tall, wall. Today\'s story is full of them: w<b>al</b>ked, t<b>al</b>ked, t<b>al</b>l tree. ("Saw" is the past of "see": she can just learn it as a word. A hall is a long room with doors; "woke" is the past of "wake".)',
s13_model='I think it\'s the tall tree! After that, Mimi climbed a tall tree.', s13_e='🌲',
s13_tutor='Click squares one by one until she guesses with a full sentence. Then press <b>She got it!</b> (points = squares still covering; stars added): the page says what Mimi did. Follow-up each round: "When was it: first, then, after that, or finally?" and "What did Mimi do next?" so she goes one step further in the story.',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather go to the forest because I like tall trees!"). After each answer she asks you the same question. A treasure map or a treasure? With the map, the adventure is still to come: let her think about it. ⭐ for each "because" sentence.',
s15_kick='Tell the story',
s15_h='🎤 Tell Mimi\'s Story to Her Friends!', s15_hfr='Raconte l\'histoire de Mimi à ses amis !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping: that is <b>the whole story</b>, with <b>first, then, after that</b>, and <b>finally</b>! Card 4 is <b>the big one</b>: the end of the story AND your favorite part, with <b>because</b>.',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter : c\'est <b>toute l\'histoire</b>, avec first, then, after that et finally (d\'abord, ensuite, après ça et enfin) ! La carte 4, c\'est <b>la grande phrase</b> : la fin de l\'histoire ET ton moment préféré, avec « because » (parce que).',
v3e='👵', v3='Storyteller voice (slow and soft)', v3fr='voix de conteuse (lente et douce)',
v4e='🤩', v4='Excited voice (What an adventure!)', v4fr='voix tout excitée (quelle aventure !)',
s15_tutor='This is the goal of the lesson. Every choice is true in the story, so any four make a right retelling: she chooses how much she says. <b>The stretch of Stage 3</b> is all four cards in a row, with no stopping: a story of four linked sentences, and five with card 4 ("Finally, Mimi went home. My favorite part is the park because I like ducks."). Round 1 with the cards on the screen. Round 2: scroll up so the cards are hidden and she tells it again from memory, in a funny voice; the four places are her map (garden, park, forest, home). Round 3, if she is ready: she changes one thing and makes it HER story ("First, Mimi found a map in the kitchen!"). ⭐ per sentence.',
s16_h='✍️ My Own Adventure', s16_hfr='Ma propre aventure',
s16_lead='Now YOU go on an adventure! Say your three sentences. I tap your choice and it goes in your book! Think: the three parts must go together!',
s16_leadfr='Maintenant, c\'est TOI qui pars à l\'aventure ! Dis tes trois phrases. Je touche ton choix et il va dans ton livre ! Réfléchis : les trois parties doivent aller ensemble !',
s16_tutor='She says each sentence; you tap the matching choice. It is a made-up adventure, so line 1 is free. Lines 2 and 3 must fit the place: the beach → jumped in the waves → a pretty shell; the forest → climbed a tall tree → a red mushroom; the zoo → watched the monkeys → a baby giraffe; the mountains → walked in the snow → a snowman. That is the logic check ("A snowman at the beach? Hmm!"). Then she reads the whole page aloud once (⭐ ×3) and adds one sentence of her own with <b>because</b> ("I like my adventure because…"). It saves in this browser, and next lesson\'s warm-up can start with these three sentences.',
s17_bibi='Thank you, Elina! Now all my friends know my story: first, I found a map. Then I walked to the park. After that, I climbed a tall tree. Finally, I went home with my treasure! You can tell a whole story in English now. Bravo! But I have a little problem: I played with my yarn, and now I am in the middle of a big knot. Help! Next time, the star of the story is… you! 😂',
s17_bibifr='Merci, Elina ! Maintenant, tous mes amis connaissent mon histoire : d\'abord, j\'ai trouvé une carte. Ensuite, j\'ai marché jusqu\'au parc. Après ça, j\'ai grimpé dans un grand arbre. Enfin, je suis rentrée à la maison avec mon trésor ! Maintenant, tu sais raconter toute une histoire en anglais. Bravo ! Mais j\'ai un petit problème : j\'ai joué avec ma pelote de laine, et maintenant je suis au milieu d\'un gros nœud. Au secours ! La prochaine fois, la star de l\'histoire, c\'est… toi ! 😂',
c1='I can say what Mimi did: "Mimi walked to the park."', c1fr='Je peux dire ce que Mimi a fait : « Mimi walked to the park. »',
c2='I can put a story in order with first, then, after that, and finally.', c2fr='Je peux mettre une histoire dans l\'ordre avec first, then, after that et finally.',
c3='I can tell the whole story: "%s"' % STORY4, c3fr='Je peux raconter toute l\'histoire : « %s »' % STORY4,
c4='I can say AW in walk, tall, and saw.', c4fr='Je peux prononcer AW dans walk, tall et saw.',
s17_hw='Mini homework (tell her mom in French): Elina tells Mimi\'s adventure to the family in four sentences (First… Then… After that… Finally…), then makes up her own little adventure the same way. To get ready for next time: she can think about what she would like to say about herself (her family, her friends, a pet or an animal she likes, her room, what she likes to do). Next lesson is her own "All About Me" show.',
)

# ---------------------------------------------------------------- data
ZN = dict(
 first=dict(c='First,', cfr='D\'abord,', at='in the garden', atfr='dans le jardin', w='first', wfr='d\'abord'),
 then=dict(c='Then', cfr='Ensuite,', at='at the park', atfr='au parc', w='then', wfr='ensuite'),
 after=dict(c='After that,', cfr='Après ça,', at='in the forest', atfr='dans la forêt', w='after that', wfr='après ça'),
 fin=dict(c='Finally,', cfr='Enfin,', at='at home', atfr='à la maison', w='finally', wfr='enfin'))
RAW = [
 # key, emoji, what Mimi did (after "Mimi "), French (after "Mimi "), part of the story
 ('map', '🗺️', 'found a map', 'a trouvé une carte', 'first'),
 ('garden', '🏡', 'walked in her garden', 'a marché dans son jardin', 'first'),
 ('gate', '🚪', 'opened the garden gate', 'a ouvert le portail du jardin', 'first'),
 ('dot', '🐞', 'waved goodbye to Dot', 'a fait au revoir à Dot', 'first'),
 ('park', '🐾', 'walked to the park', 'a marché jusqu\'au parc', 'then'),
 ('ducks', '🦆', 'played with the ducks', 'a joué avec les canards', 'then'),
 ('ball', '⚽', 'kicked a ball in the park', 'a tapé dans un ballon au parc', 'then'),
 ('kites', '🪁', 'watched the kites', 'a regardé les cerfs-volants', 'then'),
 ('tree', '🌲', 'climbed a tall tree', 'a grimpé dans un grand arbre', 'after'),
 ('owl', '🦉', 'talked to the owl', 'a parlé à la chouette', 'after'),
 ('mushroom', '🍄', 'looked at a mushroom', 'a regardé un champignon', 'after'),
 ('treasure', '🎁', 'found the treasure', 'a trouvé le trésor', 'after'),
 ('home', '🏠', 'went home', 'est rentrée à la maison', 'fin'),
 ('fish', '🐟', 'cooked a fish', 'a fait cuire un poisson', 'fin'),
 ('yarn', '🧶', 'played with her yarn on the sofa', 'a joué avec sa pelote de laine sur le canapé', 'fin'),
 ('nap', '😴', 'napped on her bed', 'a fait la sieste sur son lit', 'fin'),
]
A = []; IT = {}
for k, e, w, fr, z in RAW:
    a = dict(k='a_' + k, e=e, w=w, fr=fr, s='Mimi %s.' % w, sfr='Mimi %s.' % fr, z=z)
    A.append(a); IT[k] = a

G = [dict(z='first', em='🏡', name='First, in the garden', fr='d\'abord, dans le jardin'),
     dict(z='then', em='🌳', name='Then, at the park', fr='ensuite, au parc'),
     dict(z='after', em='🌲', name='After that, in the forest', fr='après ça, dans la forêt'),
     dict(z='fin', em='🏠', name='Finally, at home', fr='enfin, à la maison')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['What are you going to do this weekend?', [["I am going to…", "Je vais…"], ["I am going to… because…", "Je vais… parce que…"], ["First, I am going to…, then I am going to…", "D'abord, je vais…, ensuite je vais…"]]],
 w3=['What did you do last weekend?', [["I played…", "J'ai joué…"], ["First, I…, then I…", "D'abord, j'ai…, ensuite j'ai…"], ["I went to… because…", "Je suis allée… parce que…"]]],
 w4=['Do you like adventure stories?', [["Yes, I do. I like stories about…", "Oui. J'aime les histoires de…"], ["No, I don't. I like funny stories.", "Non. J'aime les histoires drôles."], ["My favorite story is… because…", "Mon histoire préférée, c'est… parce que…"]]])

W = [
 ["🏖️", "You are at the beach! What are you going to do?", "Tu es à la plage ! Qu'est-ce que tu vas faire ?", "I am going to … because …", "Je vais … parce que …"],
 ["🌅", "What are you going to do tomorrow? Why?", "Qu'est-ce que tu vas faire demain ? Pourquoi ?", "Tomorrow, I am going to … because …", "Demain, je vais … parce que …"],
 ["🎉", "Tell me about your weekend! What did you do first? And then?", "Raconte-moi ton week-end ! Qu'est-ce que tu as fait d'abord ? Et ensuite ?", "First, I …, then I …", "D'abord, j'ai …, ensuite j'ai …"],
 ["💛", "How was your weekend? Why?", "C'était comment, ton week-end ? Pourquoi ?", "My weekend was great because …", "Mon week-end était super parce que …"],
 ["📺", "What did you do yesterday?", "Qu'est-ce que tu as fait hier ?", "Yesterday, I played …, and then I watched … It was fun!", "Hier, j'ai joué …, et ensuite j'ai regardé … C'était amusant !"],
 ["🛍️", "You are at the toy shop! What would you like?", "Tu es au magasin de jouets ! Qu'est-ce que tu voudrais ?", "I would like …, please. How much is it?", "Je voudrais …, s'il vous plaît. Ça coûte combien ?"]]

MORN = '☀️ morning · le matin'
S = [
 ['s1', 'day', MORN, '🗺️', "Yesterday, I went on a big adventure! First, I found a treasure map in my garden.", "Hier, je suis partie pour une grande aventure ! D'abord, j'ai trouvé une carte au trésor dans mon jardin."],
 ['s2', 'day', MORN, '🦆', "Then I walked to the park. I played with the ducks. I looked and looked, but no treasure!", "Ensuite, j'ai marché jusqu'au parc. J'ai joué avec les canards. J'ai cherché, cherché, mais pas de trésor !"],
 ['s3', 'day', '🌤️ afternoon · l\'après-midi', '🌲', "After that, I went to the forest. I climbed a tall tree, and I looked at my map.", "Après ça, je suis allée dans la forêt. J'ai grimpé dans un grand arbre, et j'ai regardé ma carte."],
 ['s4', 'dusk', '🌆 evening · le soir', '🧶', "Look! I found the treasure under the tree. It is a big ball of yarn! I love yarn.", "Regarde ! J'ai trouvé le trésor sous l'arbre. C'est une grosse pelote de laine ! J'adore la laine."],
 ['s5', 'night', '🌙 night · la nuit', '🏠', "Finally, I went home with my treasure, and I napped on my bed because I was tired. Elina, can you tell my story?", "Enfin, je suis rentrée à la maison avec mon trésor, et j'ai fait la sieste sur mon lit parce que j'étais fatiguée. Elina, tu peux raconter mon histoire ?"]]

Q = [
 ['q1', 'What did Mimi find in her garden?', 'Qu\'est-ce que Mimi a trouvé dans son jardin ?', [
  ['🧶 She found a ball of yarn.', 'Elle a trouvé une pelote de laine.', 0, 'Not quite: the ball of yarn is the treasure, in the forest. In her garden, Mimi found a map!', "Pas tout à fait : la pelote de laine, c'est le trésor, dans la forêt. Dans son jardin, Mimi a trouvé une carte !"],
  ['🗺️ She found a map.', 'Elle a trouvé une carte.', 1, 'Yes! "First, Mimi found a map." It is a treasure map!', "Oui ! « First, Mimi found a map. » C'est une carte au trésor !"],
  ['🥚 She found ten eggs.', 'Elle a trouvé dix œufs.', 0, 'Not quite: that is the egg hunt! In this story, Mimi found a map.', "Pas tout à fait : ça, c'est la chasse aux œufs ! Dans cette histoire, Mimi a trouvé une carte."]]],
 ['q2', 'Where is the treasure?', 'Où est le trésor ?', [
  ['🦆 It is in the pond at the park.', 'Il est dans la mare du parc.', 0, 'Not quite: Mimi looked and looked at the park, but no treasure! It is under a tree in the forest.', "Pas tout à fait : Mimi a cherché, cherché au parc, mais pas de trésor ! Il est sous un arbre dans la forêt."],
  ['🛏️ It is under Mimi\'s bed.', 'Il est sous le lit de Mimi.', 0, 'Not quite: Mimi napped on her bed at the end. The treasure is under a tree in the forest.', "Pas tout à fait : Mimi a fait la sieste sur son lit à la fin. Le trésor est sous un arbre dans la forêt."],
  ['🌲 It is under a tree in the forest.', 'Il est sous un arbre dans la forêt.', 1, 'Yes! "It is under a tree in the forest." Mimi climbed the tree and looked at her map.', "Oui ! « It is under a tree in the forest. » Mimi a grimpé dans l'arbre et elle a regardé sa carte."]]],
 ['q3', 'How does the story end?', 'Comment se termine l\'histoire ?', [
  ['🏠 Finally, Mimi went home.', 'Enfin, Mimi est rentrée à la maison.', 1, 'Yes! "Finally, Mimi went home." Finally is for the end of the story.', "Oui ! « Finally, Mimi went home. » « Finally » (enfin), c'est pour la fin de l'histoire."],
  ['🗺️ Finally, Mimi found a map.', 'Enfin, Mimi a trouvé une carte.', 0, 'Hmm, think: the map is the start of the story. "First, Mimi found a map." Finally, Mimi went home.', "Hmm, réfléchis : la carte, c'est le début de l'histoire. « First, Mimi found a map. » À la fin, Mimi est rentrée à la maison."],
  ['🐾 Finally, Mimi walked to the park.', 'Enfin, Mimi a marché jusqu\'au parc.', 0, 'Hmm, think: the park comes after the garden. "Then she walked to the park." Finally, Mimi went home.', "Hmm, réfléchis : le parc vient après le jardin. « Then she walked to the park. » À la fin, Mimi est rentrée à la maison."]]],
 ['q4', 'What is YOUR favorite part of Mimi\'s adventure? Why?', "Quel est TON moment préféré de l'aventure de Mimi ? Pourquoi ?", [
  ['🦆 The park because…', 'le parc parce que…', 1, 'Tell me why! "My favorite part is the park because I like ducks."', "Dis-moi pourquoi ! « Mon moment préféré, c'est le parc parce que j'aime les canards. »"],
  ['🌲 The tall tree because…', 'le grand arbre parce que…', 1, 'Tell me why! "My favorite part is the tall tree because I like climbing."', "Dis-moi pourquoi ! « Mon moment préféré, c'est le grand arbre parce que j'aime grimper. »"],
  ['🧶 The treasure because…', 'le trésor parce que…', 1, 'Tell me why! "My favorite part is the treasure because it is a surprise."', "Dis-moi pourquoi ! « Mon moment préféré, c'est le trésor parce que c'est une surprise. »"],
  ['😴 The end because…', 'la fin parce que…', 1, 'Tell me why! "My favorite part is the end because Mimi napped on her bed."', "Dis-moi pourquoi ! « Mon moment préféré, c'est la fin parce que Mimi a fait la sieste sur son lit. »"]]]]

def P(k): a = IT[k]; return dict(k='ch_' + k, e=a['e'], w=a['w'], fr=a['fr'], c='she ' + a['w'])
def PI(k, e, w, fr): return dict(k='ch_' + k, e=e, w=w, fr=fr, c='I ' + w)
CHAIN = [
 # shown out of story order on purpose: she has to think about what comes next
 dict(id='story', em='🗺️', name='Mimi\'s story', namefr='l\'histoire de Mimi', frame='Yesterday, Mimi went on a big adventure:', fr='Hier, Mimi est partie pour une grande aventure :',
      pool=[P(k) for k in ('tree', 'home', 'map', 'ducks', 'treasure', 'park')]),
 dict(id='mine', em='🌟', name='my own adventure', namefr='ma propre aventure', frame='On my big adventure,', fr='Pendant ma grande aventure,',
      pool=[PI('beach', '🏖️', 'walked to the beach', 'j\'ai marché jusqu\'à la plage'), PI('waves', '🌊', 'jumped in the waves', 'j\'ai sauté dans les vagues'),
            PI('mountain', '⛰️', 'climbed a mountain', 'j\'ai grimpé sur une montagne'), PI('dolphin', '🐬', 'played with a dolphin', 'j\'ai joué avec un dauphin'),
            PI('stars', '🌟', 'watched the stars', 'j\'ai regardé les étoiles'), PI('gold', '👑', 'found a treasure', 'j\'ai trouvé un trésor'),
            PI('back', '🏠', 'went home', 'je suis rentrée à la maison')])]
CON = [['c_first', 'first', 'd\'abord'], ['c_then', 'then', 'ensuite'], ['c_after', 'after that', 'après ça'], ['c_next', 'next', 'après'], ['c_finally', 'and finally', 'et enfin']]

def FC(k, e, w, fr): return dict(k=k, e=e, w=w, fr=fr, s='Mimi %s.' % w)
def FA(k): a = IT[k]; return dict(k='f_' + k, e=a['e'], w=a['w'], fr=a['fr'], s=a['s'])
LAB = [['First', 'd\'abord'], ['Then', 'ensuite'], ['After that', 'après ça'], ['Finally', 'enfin']]
NB = dict(nextBtn='➡ Round 2: Mimi\'s evening', back='⬅ Back to round 1: the big adventure')
FIX = [
 dict(cards=[FA('map'), FA('park'), FA('tree'), FA('home'), FC('f_moon', '🚀', 'went to the Moon', 'est allée sur la Lune')],
  intruder='f_moon', order=['f_map', 'f_park', 'f_tree', 'f_home'], labels=LAB,
  intro='Help! My story cards are all mixed up, and one card is <b>not</b> in my story. Which one? Why?', introfr='Au secours ! Les cartes de mon histoire sont toutes mélangées, et une carte n\'est <b>pas</b> dans mon histoire. Laquelle ? Pourquoi ?',
  why='I didn\'t go to the Moon! That is not in my story. Now put my story in order.', whyfr='Je ne suis pas allée sur la Lune ! Ce n\'est pas dans mon histoire. Maintenant, mets mon histoire dans l\'ordre.',
  belongs='is in my story.', belongsfr='est dans mon histoire.',
  hint='Think about the four places: the garden, the park, the forest, and home. The map is in the garden, and the tall tree is in the forest!', hintfr='Pense aux quatre endroits : le jardin, le parc, la forêt et la maison. La carte est dans le jardin, et le grand arbre est dans la forêt !',
  done='What a story! Now tell it: "%s"' % STORY4, donefr='Quelle histoire ! Maintenant, raconte : « %s »' % STORY4FR, **NB),
 dict(cards=[FC('f_kitchen', '🚶', 'walked into the kitchen', 'est entrée dans la cuisine'), FC('f_cook', '🍳', 'cooked a fish', 'a fait cuire un poisson'), FC('f_dinner', '🍽️', 'finished her dinner', 'a fini son dîner'), FC('f_bed', '🛏️', 'went to bed', 'est allée se coucher'), FC('f_ele', '🐘', 'danced with an elephant', 'a dansé avec un éléphant')],
  intruder='f_ele', order=['f_kitchen', 'f_cook', 'f_dinner', 'f_bed'], labels=LAB,
  intro='Here is a new little story: my evening at home. Put it in order! But one card is silly: it is <b>not</b> a true story. Which one? Why?', introfr='Voici une nouvelle petite histoire : ma soirée à la maison. Mets-la dans l\'ordre ! Mais une carte est rigolote : ce n\'est <b>pas</b> une histoire vraie. Laquelle ? Pourquoi ?',
  why='There is no elephant in Mimi\'s house! Now put her evening in order.', whyfr='Il n\'y a pas d\'éléphant dans la maison de Mimi ! Maintenant, mets sa soirée dans l\'ordre.',
  belongs='is in Mimi\'s evening.', belongsfr='est dans la soirée de Mimi.',
  hint='Think: Mimi walks into the kitchen first. She cooks the fish before she eats her dinner. And bed is at the very end!', hintfr='Réfléchis : Mimi entre d\'abord dans la cuisine. Elle fait cuire le poisson avant de manger son dîner. Et le lit, c\'est tout à la fin !',
  done='Now tell it: "First, Mimi walked into the kitchen. Then she cooked a fish. After that, she finished her dinner. Finally, she went to bed."', donefr='Maintenant, raconte : « D\'abord, Mimi est entrée dans la cuisine. Ensuite, elle a fait cuire un poisson. Après ça, elle a fini son dîner. Enfin, elle est allée se coucher. »', **NB)]

TS = [
 ['🐱', 'A cat', 'Un chat', '🐾', 'has sharp claws.', 'a des griffes pointues.', True, 'Cats climb with their claws: they are like little hooks.', 'Les chats grimpent avec leurs griffes : elles sont comme de petits crochets.'],
 ['🐱', 'A cat', 'Un chat', '✈️', 'can fly.', 'peut voler.', False, 'A cat can\'t fly, but it can climb and jump!', 'Un chat ne peut pas voler, mais il peut grimper et sauter !'],
 ['🗺️', 'A treasure map', 'Une carte au trésor', '❌', 'shows where the treasure is.', 'montre où est le trésor.', True, 'On a treasure map, an X often shows where the treasure is.', 'Sur une carte au trésor, une croix montre souvent où est le trésor.'],
 ['🦉', 'An owl', 'Une chouette', '🌙', 'sleeps all night.', 'dort toute la nuit.', False, 'Most owls sleep in the day and wake up at night!', 'La plupart des chouettes dorment le jour et se réveillent la nuit !'],
 ['🦆', 'Ducks', 'Les canards', '🏊', 'can swim.', 'savent nager.', True, 'Ducks swim on ponds and lakes.', 'Les canards nagent sur les mares et les lacs.'],
 ['🐿️', 'A squirrel', 'Un écureuil', '🌊', 'lives in the sea.', 'vit dans la mer.', False, 'A squirrel doesn\'t live in the sea. Many squirrels live in trees!', 'Un écureuil ne vit pas dans la mer. Beaucoup d\'écureuils vivent dans les arbres !'],
 ['🧶', 'With yarn,', 'Avec de la laine,', '🧥', 'people knit sweaters.', 'on tricote des pulls.', True, 'People knit sweaters, scarves, and hats with yarn.', 'On tricote des pulls, des écharpes et des bonnets avec de la laine.'],
 ['🧶', 'With yarn,', 'Avec de la laine,', '🍕', 'people make pizza.', 'on fait des pizzas.', False, 'You can\'t eat yarn! People knit sweaters with yarn.', 'La laine, ça ne se mange pas ! Avec de la laine, on tricote des pulls.'],
 ['1️⃣', 'The word "first"', 'Le mot « first »', '📖', 'comes at the start of a story.', 'vient au début d\'une histoire.', True, '"First" is for the start: "First, Mimi found a map."', '« First » (d\'abord), c\'est pour le début : « First, Mimi found a map. »'],
 ['🏁', 'The word "finally"', 'Le mot « finally »', '📖', 'comes at the start of a story.', 'vient au début d\'une histoire.', False, '"Finally" is for the end: "Finally, Mimi went home."', '« Finally » (enfin), c\'est pour la fin : « Finally, Mimi went home. »'],
 ['🗺️', 'In the story, Mimi found a map', 'Dans l\'histoire, Mimi a trouvé une carte', '🏡', 'in her garden.', 'dans son jardin.', True, 'First, Mimi found a map in her garden.', 'D\'abord, Mimi a trouvé une carte dans son jardin.'],
 ['🎁', 'In the story, Mimi found the treasure', 'Dans l\'histoire, Mimi a trouvé le trésor', '🦁', 'at the zoo.', 'au zoo.', False, 'Mimi found the treasure under a tree in the forest.', 'Mimi a trouvé le trésor sous un arbre, dans la forêt.']]

SND = dict(aw_saw='saw', aw_so='so', aw_ball='ball', aw_bowl='bowl', aw_walk='walk', aw_woke='woke', aw_hall='hall', aw_hole='hole')

WY = [
 ['wy1', 'Would you rather go on an adventure in the forest or at the beach?', 'Tu préfères partir à l\'aventure dans la forêt ou à la plage ?', ['🌲', 'in the forest', 'dans la forêt'], ['🏖️', 'at the beach', 'à la plage']],
 ['wy2', 'Would you rather find a treasure map or a treasure?', 'Tu préfères trouver une carte au trésor ou un trésor ?', ['🗺️', 'a treasure map', 'une carte au trésor'], ['🎁', 'a treasure', 'un trésor']],
 ['wy3', 'Would you rather climb a tall tree or kick a ball in the park?', 'Tu préfères grimper dans un grand arbre ou taper dans un ballon au parc ?', ['🌲', 'climb a tall tree', 'grimper dans un grand arbre'], ['⚽', 'kick a ball in the park', 'taper dans un ballon au parc']],
 ['wy4', 'Would you rather go on an adventure in the morning or at night?', 'Tu préfères partir à l\'aventure le matin ou la nuit ?', ['☀️', 'in the morning', 'le matin'], ['🌙', 'at night', 'la nuit']],
 ['wy5', 'Would you rather tell a story or listen to a story?', 'Tu préfères raconter une histoire ou écouter une histoire ?', ['🗣️', 'tell a story', 'raconter une histoire'], ['👂', 'listen to a story', 'écouter une histoire']],
 ['wy6', 'Would you rather go on an adventure with Mimi or with Dot the ladybug?', 'Tu préfères partir à l\'aventure avec Mimi ou avec Dot la coccinelle ?', ['🐱', 'with Mimi', 'avec Mimi'], ['🐞', 'with Dot', 'avec Dot']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
END = 'Finally, Mimi went home. My favorite part is %s because %s.'
ENDFR = 'Enfin, Mimi est rentrée à la maison. Mon moment préféré, c\'est %s parce que %s.'
SB = [
 dict(em='🏡', lab='First, …', fr='D\'abord, …', opts=[
  O('🗺️', 'map', 'la carte', 'First, Mimi found a map in the garden.', 'D\'abord, Mimi a trouvé une carte dans le jardin.'),
  O('🏡', 'map + garden', 'carte + jardin', 'First, Mimi found a map and walked in her garden.', 'D\'abord, Mimi a trouvé une carte et elle a marché dans son jardin.'),
  O('🐞', 'map + Dot', 'carte + Dot', 'First, Mimi found a map and waved goodbye to Dot.', 'D\'abord, Mimi a trouvé une carte et elle a fait au revoir à Dot.')]),
 dict(em='🌳', lab='Then …', fr='Ensuite, …', opts=[
  O('🐾', 'park', 'le parc', 'Then she walked to the park.', 'Ensuite, elle a marché jusqu\'au parc.'),
  O('🦆', 'park + ducks', 'parc + canards', 'Then she walked to the park and played with the ducks.', 'Ensuite, elle a marché jusqu\'au parc et elle a joué avec les canards.'),
  O('🪁', 'park + kites', 'parc + cerfs-volants', 'Then she walked to the park and watched the kites.', 'Ensuite, elle a marché jusqu\'au parc et elle a regardé les cerfs-volants.'),
  O('⚽', 'park + ball', 'parc + ballon', 'Then she walked to the park and kicked a ball.', 'Ensuite, elle a marché jusqu\'au parc et elle a tapé dans un ballon.')]),
 dict(em='🌲', lab='After that, …', fr='Après ça, …', opts=[
  O('🌲', 'tall tree', 'le grand arbre', 'After that, she climbed a tall tree in the forest.', 'Après ça, elle a grimpé dans un grand arbre dans la forêt.'),
  O('🦉', 'tree + owl', 'arbre + chouette', 'After that, she climbed a tall tree and talked to the owl.', 'Après ça, elle a grimpé dans un grand arbre et elle a parlé à la chouette.'),
  O('🍄', 'tree + mushroom', 'arbre + champignon', 'After that, she climbed a tall tree and looked at a mushroom.', 'Après ça, elle a grimpé dans un grand arbre et elle a regardé un champignon.'),
  O('🧶', 'tree + treasure', 'arbre + trésor', 'After that, she climbed a tall tree and found the treasure: a big ball of yarn.', 'Après ça, elle a grimpé dans un grand arbre et elle a trouvé le trésor : une grosse pelote de laine.')]),
 dict(em='🌟', lab='The big one: Finally, … + my favorite part', fr='La grande phrase : Enfin, … + mon moment préféré', opts=[
  O('🦆', 'the park', 'le parc', END % ('the park', 'I like ducks'), ENDFR % ('le parc', 'j\'aime les canards')),
  O('🌲', 'the tall tree', 'le grand arbre', END % ('the tall tree', 'I like climbing'), ENDFR % ('le grand arbre', 'j\'aime grimper')),
  O('🎁', 'the treasure', 'le trésor', END % ('the treasure', 'it is a surprise'), ENDFR % ('le trésor', 'c\'est une surprise')),
  O('😴', 'the end', 'la fin', END % ('the end', 'Mimi napped on her bed'), ENDFR % ('la fin', 'Mimi a fait la sieste sur son lit')),
  O('💤', 'home + because', 'maison + parce que', 'Finally, Mimi went home and napped on her bed because she was tired.', 'Enfin, Mimi est rentrée à la maison et elle a fait la sieste sur son lit parce qu\'elle était fatiguée.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
BOOK = [
 dict(id='b1', lbl='🗺️ On my adventure, first I went to', say='On my adventure, first I went to', lblfr='Pendant mon aventure, d\'abord, je suis allée…', opts=[B('🏖️', 'the beach', 'à la plage'), B('🌲', 'the forest', 'dans la forêt'), B('🦁', 'the zoo', 'au zoo'), B('⛰️', 'the mountains', 'à la montagne')]),
 dict(id='b2', lbl='👉 Then I', say='Then I', lblfr='Ensuite, j\'ai…', opts=[B('🌊', 'jumped in the waves', 'sauté dans les vagues'), B('🌳', 'climbed a tall tree', 'grimpé dans un grand arbre'), B('🐒', 'watched the monkeys', 'regardé les singes'), B('❄️', 'walked in the snow', 'marché dans la neige')]),
 dict(id='b3', lbl='🎁 Finally, I found', say='Finally, I found', lblfr='Enfin, j\'ai trouvé…', opts=[B('🐚', 'a pretty shell', 'un joli coquillage'), B('🍄', 'a red mushroom', 'un champignon rouge'), B('🦒', 'a baby giraffe', 'un bébé girafe'), B('⛄', 'a snowman', 'un bonhomme de neige')])]

DATA = '\n'.join([
 "var CONFETTI=['🗺️','🧶','🌲','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l33';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Tell Mimi\\'s story!';",
 '',
 '/* vocabulary: the 16 story cards. z = the part of the story (and the place): first = the garden, then = the park, after = the forest, fin = home */',
 'var G=' + J(G) + ';',
 rows('A', A),
 'var ZN=' + J(ZN) + ';',
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 32 and 31 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lessons 32 and 31 twice each, then Lessons 30 and 29 */',
 rows('W', W),
 '',
 '/* story: one connector for each place (First = garden, Then = park, After that = forest, Finally = home) */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain = the retelling. With 4 parts the connectors are first, then, after that, and finally. */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='parts',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: each card belongs to one part of the story (its place) */',
 '''var SORT={zones:[{id:'first',cls:'m',em:'🏡',name:'First · in the garden',fr:'d\\'abord · dans le jardin'},{id:'then',cls:'a',em:'🌳',name:'Then · at the park',fr:'ensuite · au parc'},{id:'after',cls:'e',em:'🌲',name:'After that · in the forest',fr:'après ça · dans la forêt'},{id:'fin',cls:'n',em:'🏠',name:'Finally · at home',fr:'enfin · à la maison'}],
 ok:function(it){return [it.z];},
 right:function(it,ok){var z=ZN[it.z];return '✅ Yes! '+z.c+' '+it.s+'<span class="fr">Oui ! '+z.cfr+' '+it.sfr+'</span>';},
 wrong:function(it,zone){var z=ZN[it.z];return '🤔 Hmm… '+it.s+' Where is Mimi? She is '+z.at+'. The story goes: the garden, the park, the forest, and home. Try again!<span class="fr">'+it.sfr+' Où est Mimi ? Elle est '+z.atfr+'. L\\'histoire va comme ça : le jardin, le parc, la forêt et la maison. Essaie encore !</span>';},
 doneMsg:'Now choose one box and tell me that part of the story in one breath!<span class="fr">Maintenant, choisis une boîte et raconte-moi cette partie de l\\'histoire d\\'un seul coup !</span>'};''',
 '',
 '/* critical thinking: intruder + one order (round 1 = the adventure, round 2 = a new little story) */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact or is really in the story */',
 rows('TS', TS),
 '',
 '/* sound spot: AW (walk) against long O (woke) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("Mimi saw a small ball on a tall wall!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: the four cards in a row are the retelling (the stretch of Stage 3); card 4 adds her favorite part with because */',
 rows('SB', SB),
 '',
 '/* My English Book: her own made-up adventure; lines 2 and 3 must fit the place of line 1 */',
 rows('BOOK', BOOK),
])
