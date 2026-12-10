# Elina, Lesson 29: At the Shop — How much is...? I would like... (last lesson of Stage 2)
# Prices: whole dollars from 2 to 10. On cards the price is written "$4"; in every spoken sentence it is in words ("four dollars");
# in French lines it is "4 dollars" / "quatre dollars".
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))
def cap(s): return s[0].upper() + s[1:]
def clock(h): return chr(0x1F550 + h - 1)
NUM = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}
NUMFR = {2: 'deux', 3: 'trois', 4: 'quatre', 5: 'cinq', 6: 'six', 7: 'sept', 8: 'huit', 9: 'neuf', 10: 'dix'}

C = dict(
FILE='Elina_Lesson29_AtTheShop.html', N='29', title='At the Shop', topic='At the Shop',
s1_h='Mimi Goes Shopping 🛍️', s1_hfr='Mimi fait les magasins',
s1_bibi='Hi Elina! Today, I am at the toy shop, and I have five dollars in my pocket! I want to ask the price and buy a toy, but I don\'t know how to say it in English. You are the expert! Can you help me?',
s1_bibifr='Salut Elina ! Aujourd\'hui, je suis au magasin de jouets, et j\'ai cinq dollars dans ma poche ! Je veux demander le prix et acheter un jouet, mais je ne sais pas le dire en anglais. C\'est toi l\'experte ! Tu peux m\'aider ?',
s1_goal='ask the price and ask politely: "How much is the kite? I would like the kite, please."',
s1_goalfr='demander le prix et demander poliment : « Combien coûte le cerf-volant ? Je voudrais le cerf-volant, s\'il vous plaît. »',
s1_pattern='"<b>How much is</b> the kite?" → "<b>It is</b> four <b>dollars</b>." Then "<b>I would like</b> the kite, <b>please</b>." (more polite than "I want" from Lesson 18). Prices are whole dollars from 2 to 10: written $4 on the cards, said "four dollars". This lesson closes Stage 2 ("I can ask and answer"): the wheel brings back Lessons 23–28, and the <b>stretch</b> on the Big talk slide is a question AND a full-sentence answer in one go: "How much is the kite? It is four dollars, <b>and I would like it</b>, please."',
s1_traps='"How much costs the kite?" / "How much it is?" (Combien coûte… / C\'est combien ?) → How much <b>is</b> the kite?; "It makes four dollars" (ça fait) → It <b>is</b> four dollars; "four dollar" → four dollar<b>s</b> (say the -s, Lesson 14); "I would like <i>to</i> the kite" → no "to" before a thing; "would" has a silent L: it sounds like "wood"; "How many is it?" → how <b>much</b> for a price, how <b>many</b> for counting (Lesson 26); "It is too much expensive" → it is <b>too expensive</b>. Americans often say <b>store</b> for a shop: a toy store.',
s1_fact='American money is green! The one-dollar bill has a picture of George Washington, the first president of the USA.',
s1_correct='"Yes! How much <i>is</i> the kite?"',
w2='⏰ When do you go to school?', w2fr='Quand est-ce que tu vas à l\'école ?',
w3='🦒 Can a giraffe climb a tree?', w3fr='Est-ce qu\'une girafe peut grimper aux arbres ?',
w4='🛍️ What is your favorite shop?', w4fr='Quel est ton magasin préféré ?',
s2_ask='"And you? When do you eat lunch?" · "What is your favorite shop?"',
s2_askfr='À toi : « Et toi ? Quand est-ce que tu déjeunes ? » · « Quel est ton magasin préféré ? »',
s2_tutor='Push for full sentences ("At eight." → "At eight o\'clock, I go to school."). Questions 2 and 3 bring back the last two lessons: "When do you…? At … o\'clock, I…" (Lesson 28) and "Can it…? No, it can\'t, but it can…" (Lesson 27). If she did My English Book page 28, start by asking her to tell you about her favorite time at school. Question 4 opens today\'s topic. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 23 to 28!',
s3_leadfr='Six questions des leçons 23 à 28 !',
s3_tutor='This is the Stage 2 review; try to get all six (the wheel picks at random, so spin again when a question comes back). ⏰ "When do you…? At … o\'clock, I…" (L28) · 🕛 "It is twelve o\'clock. What are you doing? I am eating lunch." (L28 and L23 together) · 🐧 "Can it…? No, it can\'t, but it can…" (L27) · 🦜 she asks YOU a "Can a…?" question and you answer (L27) · 🔎 "How many … did you find? I found…" (L26) · ⚽ "What is it? It is a… Where is it? It is in / behind…" (L25 and L24 together). ⭐ for each full sentence; a second ⭐ when she asks you a question back.',
s4_h='🐱 Mimi and the Five Dollars', s4_hfr='Mimi et les cinq dollars',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the time tag: afternoon → afternoon → afternoon → afternoon → evening. Thinking questions: after picture 2, "Mimi has five dollars. The robot is nine dollars. Can she buy it?" After picture 5, "Five dollars, and the kite is four dollars. How many dollars does Mimi have now?" (one). Picture 1 brings back "At four o\'clock" (Lesson 28).',
s5_tutor='She says the full answer before you click ("It is nine dollars." / "No, she can\'t."). In question 3, "I want the kite!" is not what Mimi says: in a shop we say <b>I would like</b>. Last question has no wrong answer: it\'s her opinion with <b>because</b>, and all four things cost five dollars or less.',
s6_kick='16 things in the shop',
s6_h='🏪 In the Shop Window', s6_hfr='Dans la vitrine du magasin',
s6_lead='Tap a picture to hear the price. Ask: <b>"How much is the kite?"</b> Then answer: <b>"It is four dollars."</b>',
s6_leadfr='Touche une image pour écouter le prix. Demande : « How much is the kite ? » (Combien coûte le cerf-volant ?) Puis réponds : « It is four dollars. » (Il coûte quatre dollars.)',
s6_tutor='Round 1: she asks "How much is the …?" for each card, you tap it, the page says the price and she repeats it: "The kite is four dollars." / "It is four dollars." (⭐ each). Show her the sign: <b>$4</b> is read "four dollars"; the $ comes first when we write, but we say it last. Round 2: press <b>Hide the words</b>, point to a picture and ask "How much is it?"; she answers from memory (a guess is fine: then check). New words: balloon, ice cream, backpack, watch, price, dollars. Listen for the -s of dollars.',
s7_model='I would like the kite, please!" Then the page says the price: "The kite is four dollars.',
s7_modelfr='I would like the kite, please ! » (Je voudrais le cerf-volant, s\'il vous plaît !) Puis la page donne le prix : « The kite is four dollars.',
s7_tutor='Play 8–10 rounds. She is the customer: if she says "I would like the ___, please!" before the picture hides, press <b>She said it!</b> (adds a star). Then the page, like a shopkeeper, gives the price, and she repeats it. Make it harder: she says the price herself before the page shows it.',
s8_h='🔗 The Shopping List Chain', s8_hfr='La chaîne de la liste de courses',
s8_lead='You are at the shop with a long shopping list! Choose one thing at a time. Each time, say the <b>whole list again</b> from the start and add one more. We finish with <b>"and"</b>… and <b>"please"</b>!',
s8_leadfr='Tu es au magasin avec une longue liste de courses ! Choisis une chose à la fois. À chaque fois, redis <b>toute la liste</b> depuis le début et ajoute une chose. On termine avec « and »… et « please » !',
STARTERS=[('I would like…', 'Je voudrais…'), ('… , … ,', 'une virgule entre chaque chose'), ('and… , please!', 'et… , s\'il vous plaît !')],
s8_tutor='It\'s a memory game: she chooses the next thing; you click what she says. The chain is one long, polite sentence: "I would like the kite, the ball, and the yo-yo, please!" The commas appear on their own. When she\'s finished, press <b>Finish the chain</b>: <b>and</b> comes before the last thing and <b>please</b> closes the sentence; she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Goal: 5 things with no help. Then the thinking part: point to two things in her chain and ask "How much is the kite? How much is the ball? How much is it all together?" (4 + 5: "It is nine dollars."). Then switch to <b>my birthday list</b>: the same game with "For my birthday, I would like…".',
s9_kick='Can I buy it? · Sort the prices',
s9_h='💵 I Have Five Dollars!', s9_hfr='J\'ai cinq dollars !',
s9_lead='You have <b>five dollars</b>. Look at the card. Ask: <b>"How much is the kite?"</b> Answer: <b>"It is four dollars."</b> Can you buy it? Say <b>"Yes, I can."</b> or <b>"No, I can\'t."</b> Then I put it where you say.',
s9_leadfr='Tu as <b>cinq dollars</b>. Regarde la carte. Demande : « How much is the kite ? » Réponds : « It is four dollars. » Est-ce que tu peux l\'acheter ? Dis « Yes, I can. » (oui) ou « No, I can\'t. » (non). Puis je la place où tu dis.',
s9_tutor='This is her matching game, with a little math: each price is either five dollars or less (she can buy it) or more than five dollars (too expensive). No timer. She asks the price, answers it, then decides (⭐ for each sentence); "Yes, I can." / "No, I can\'t." come from Lesson 27. If the box doesn\'t work, the page compares the two numbers; she tries again. The ball and the puzzle are exactly five dollars: just enough! After a "yes" card she says: "I would like the …, please."',
s10_next='➡ Round 2: the prices',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> ("I don\'t take a bath in a shop!" / "I can\'t buy the moon!"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is a visit to the shop, from first to last; round 2 goes from the cheapest thing to the most expensive (she reads the prices). The page checks and explains. <b>Step 3:</b> she tells it ("First, I say hello. Then I ask the price…" / "The balloon is two dollars… The robot is nine dollars: it is the most expensive!"). ⭐ for the reason and for each sentence.',
s11_fix='No! A bakery sells bread!', s11_fixfr='Non ! Une boulangerie vend du pain !',
s11_e1='🥖', s11_t1='A bakery', s11_t1fr='Une boulangerie', s11_e2='👟', s11_t2='sells shoes.', s11_t2fr='vend des chaussures.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact: the money of the USA is the dollar, the money of France is the euro, one dollar is one hundred cents, a bakery sells bread, a bookstore sells books, and a piggy bank is for saving money. Careful with "bookstore": it is <i>une librairie</i>; the English word "library" is <i>une bibliothèque</i>. She <b>fixes silly ones in a full sentence</b> (⭐). Then swap: she makes up a silly sentence about a shop and you fix it.',
s12_kick='OR as in store',
s12_h='🏪 The Store Sound: OR', s12_hfr='Le son du magasin : OR',
s12_tongue='A <b>store</b> is a shop: in America, people say "toy store"! In <b>store, four, more</b>, make your lips round like an O, then pull your tongue back for the American R: "or"! In the other words, open your mouth wide first: "ar", like in <b>car</b>.',
s12_tonguefr='« Store », c\'est un magasin, comme « shop » : en Amérique, on dit « toy store » ! Dans store, four, more, arrondis les lèvres comme pour un O, puis recule la langue pour le R américain : « or » ! Dans les autres mots, ouvre d\'abord grand la bouche : « ar », comme dans « car » (voiture).',
s12_lead='Listen. Which one did you hear: the word with <b>OR</b> or the word with <b>AR</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec OR ou le mot avec AR ? Puis dis les deux !',
PAIRS=[('or_store', 'store', 'or_star', 'star'), ('or_four', 'four', 'or_far', 'far'), ('or_born', 'born', 'or_barn', 'barn'), ('or_port', 'port', 'or_part', 'part')],
s12_tw='Four more stores sell forty short forks! 🍴',
s12_twfr='Quatre autres magasins vendent quarante petites fourchettes !',
s12_tutor='The American R after a vowel is the hard part: the tongue pulls back and does not touch anything (Lesson 8). AR comes back from Lesson 25 (park, cart); today it is the other word of each pair. The purple word in each pair has OR. Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: if her "four" sounds like "far", "guess" the wrong one so she hears why it matters. Finish with the twister: slow, normal, fast. OR words to listen for: four, more, stores, forty, short, forks. "Store" is the American word for a shop. (A barn is a farm building; a port is where boats stop.)',
s13_model='I think it\'s the kite! How much is the kite?', s13_e='🪁',
s13_tutor='Click squares one by one until she guesses with a full sentence and asks the price. Then press <b>She got it!</b> (points = squares still covering; stars added): the page gives the price. Follow-up each round: "You have five dollars. Can you buy it?" → "Yes, I can. I would like the kite, please." / "No, I can\'t. It is too expensive."',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather buy three balloons because I can give two to my friends!"). The question about ten dollars today or one dollar every day is a real thinking one: count the days with her. After each answer she asks you the same question. "Would you rather" and "I would like" both use <b>would</b>. ⭐ for each "because" sentence.',
s15_kick='At the shop',
s15_h='🛍️ Play Store with Mimi!', s15_hfr='Joue à la marchande avec Mimi !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping! Card 3 is <b>the big one</b>: you ask AND you answer: <b>"How much is the kite? It is four dollars, and I would like it, please."</b>',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter ! La carte 3, c\'est <b>la grande phrase</b> : tu poses la question ET tu réponds : « How much is the kite ? It is four dollars, and I would like it, please. » (Combien coûte le cerf-volant ? Il coûte quatre dollars, et je le voudrais, s\'il vous plaît.)',
v3e='🧓', v3='Old shopkeeper voice', v3fr='voix de vieux marchand',
v4e='⚡', v4='Customer in a hurry (fast!)', v4fr='cliente très pressée (vite !)',
s15_tutor='This is the goal of the lesson and the close of Stage 2. Card 1: the price question and its answer. Card 2: the polite request. <b>Card 3 is the stretch of Stage 2</b>: a question AND a full-sentence answer in one go, joined with <b>and</b> or <b>but</b> ("How much is the robot? It is nine dollars, but it is too expensive for me."). Then play shop for real with nothing on the screen. Round 1: she is the customer and you are the shopkeeper. Round 2: she plays BOTH people with two voices, question and answer, about a thing in her room: "How much is the teddy bear? It is six dollars, and I would like it, please." Do it 2–3 times in different voices. ⭐ per sentence.',
s16_h='✍️ My Shopping Page', s16_hfr='Ma page de shopping',
s16_lead='You have five dollars! Say your three sentences. I tap your choice and it goes in your book! Think: the price and the reason must go with your thing!',
s16_leadfr='Tu as cinq dollars ! Dis tes trois phrases. Je touche ton choix et il va dans ton livre ! Réfléchis : le prix et la raison doivent aller avec ta chose !',
s16_tutor='She says each sentence; you tap the matching choice. Line 1 is what she would like (all six cost five dollars or less). Line 2 must be the right price from Mimi\'s shop: balloon $2, yo-yo $3, ice cream $3, kite $4, ball $5, puzzle $5 (if she forgot, she asks you: "How much is the kite?"). Line 3 must fit the thing: kite → I can fly it in the park; ball → I can play soccer; ice cream → it is yummy; "I can play with it" and "it is fun" fit the toys. That is the logic check. Then she reads the whole page aloud once (⭐ ×3). It saves in this browser, and next lesson\'s warm-up can start with these three sentences.',
s17_bibi='Thank you, Elina! Now I can go shopping in English: How much is the kite? It is four dollars, and I would like it, please! You can ask questions and answer with long sentences now. Bravo! But I have a little problem: my new kite is up in a tree. Can a cat climb a tree? Yes, it can! Next time, I have a story for you! 😂',
s17_bibifr='Merci, Elina ! Maintenant, je sais faire les magasins en anglais : combien coûte le cerf-volant ? Il coûte quatre dollars, et je le voudrais, s\'il vous plaît ! Maintenant, tu sais poser des questions et répondre avec de longues phrases. Bravo ! Mais j\'ai un petit problème : mon nouveau cerf-volant est tout en haut d\'un arbre. Est-ce qu\'un chat peut grimper aux arbres ? Oui, il peut ! La prochaine fois, j\'ai une histoire pour toi ! 😂',
c1='I can ask and say the price: "How much is the kite? It is four dollars."', c1fr='Je peux demander et dire le prix : « How much is the kite ? It is four dollars. »',
c2='I can ask politely: "I would like the kite, please."', c2fr='Je peux demander poliment : « I would like the kite, please. »',
c3='I can ask AND answer in one go: "How much is the kite? It is four dollars, and I would like it, please."', c3fr='Je peux poser la question ET répondre d\'un seul coup : « How much is the kite ? It is four dollars, and I would like it, please. »',
c4='I can say OR in store, four, and more.', c4fr='Je peux prononcer OR dans store, four et more.',
s17_hw='Mini homework (tell her mom in French): Elina plays shop at home in English. The family puts a price from 2 to 10 on five toys, and Elina is the customer, then the shopkeeper: "How much is the …?" "It is … dollars." "I would like the …, please."',
)

# ---------------------------------------------------------------- data
RAW = [
 # key, emoji, English, French, price in dollars, group
 ('balloon', '🎈', 'the balloon', 'le ballon de baudruche', 2, 'toy'),
 ('yoyo', '🪀', 'the yo-yo', 'le yo-yo', 3, 'toy'),
 ('kite', '🪁', 'the kite', 'le cerf-volant', 4, 'toy'),
 ('ball', '⚽', 'the ball', 'le ballon de foot', 5, 'toy'),
 ('puzzle', '🧩', 'the puzzle', 'le puzzle', 5, 'toy'),
 ('teddy', '🧸', 'the teddy bear', 'l\'ours en peluche', 6, 'toy'),
 ('train', '🚂', 'the toy train', 'le petit train', 7, 'toy'),
 ('robot', '🤖', 'the robot', 'le robot', 9, 'toy'),
 ('scooter', '🛴', 'the scooter', 'la trottinette', 10, 'toy'),
 ('pencil', '✏️', 'the pencil', 'le crayon à papier', 2, 'more'),
 ('icecream', '🍦', 'the ice cream', 'la glace', 3, 'more'),
 ('book', '📕', 'the book', 'le livre', 4, 'more'),
 ('cap', '🧢', 'the cap', 'la casquette', 6, 'more'),
 ('backpack', '🎒', 'the backpack', 'le sac à dos', 8, 'more'),
 ('crown', '👑', 'the crown', 'la couronne', 8, 'more'),
 ('watch', '⌚', 'the watch', 'la montre', 9, 'more'),
]
A = []; IT = {}
for k, e, name, namefr, p, z in RAW:
    a = dict(k='a_' + k, e=e, w='%s · $%d' % (name, p), fr='%s · %d dollars' % (namefr, p), s='%s is %s dollars.' % (cap(name), NUM[p]), sfr='%s coûte %s dollars.' % (cap(namefr), NUMFR[p]), z=z,
             name=name, namefr=namefr, p=p, pw=NUM[p], pfr=NUMFR[p])
    A.append(a); IT[k] = a

G = [dict(z='toy', em='🧸', name='Toys', fr='les jouets'), dict(z='more', em='🛍️', name='More things in the shop', fr='d\'autres choses dans le magasin')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['When do you go to school?', [["At … o'clock, I go to school.", "À … heures, je vais à l'école."], ["At eight o'clock, I go to school.", "À huit heures, je vais à l'école."], ["At … o'clock, I go to school, and then I…", "À … heures, je vais à l'école, et ensuite je…"]]],
 w3=['Can a giraffe climb a tree?', [["No, it can't.", "Non, elle ne peut pas."], ["No, it can't, but it can run fast.", "Non, elle ne peut pas, mais elle peut courir vite."], ["Can a monkey climb a tree? Yes, it can!", "Est-ce qu'un singe peut grimper aux arbres ? Oui, il peut !"]]],
 w4=['What is your favorite shop?', [["My favorite shop is the … shop.", "Mon magasin préféré, c'est le magasin de …"], ["I like the toy shop because…", "J'aime le magasin de jouets parce que…"], ["I like the bakery because…", "J'aime la boulangerie parce que…"]]])

W = [
 ["⏰", "When do you wake up? When do you go to bed?", "Quand est-ce que tu te réveilles ? Quand est-ce que tu vas te coucher ?", "At … o'clock, I wake up. At … o'clock, I go to bed.", "À … heures, je me réveille. À … heures, je vais me coucher."],
 [clock(12), "It is twelve o'clock at school. What are you doing?", "Il est midi à l'école. Qu'est-ce que tu fais ?", "I am eating lunch.", "Je déjeune."],
 ["🐧", "Can a penguin fly? What can it do?", "Est-ce qu'un manchot peut voler ? Qu'est-ce qu'il peut faire ?", "No, it can't, but it can swim.", "Non, il ne peut pas, mais il peut nager."],
 ["🦜", "You are the teacher! Ask me a zoo question with \"Can\".", "C'est toi la maîtresse ! Pose-moi une question sur le zoo avec « Can ».", "Can a parrot fly?", "Est-ce qu'un perroquet peut voler ?"],
 ["🔎", "Look on your desk! How many pencils did you find?", "Regarde sur ton bureau ! Tu as trouvé combien de crayons ?", "I found … pencils.", "J'ai trouvé … crayons."],
 ["⚽", "It is round. You can kick it. What is it? Where is it?", "C'est rond. On peut taper dedans avec le pied. Qu'est-ce que c'est ? Où est-il ?", "It is a ball. It is in … / It is behind …", "C'est un ballon de foot. Il est dans … / Il est derrière …"]]

AFT = '🌤️ afternoon · l\'après-midi'
S = [
 ['s1', 'day', AFT, '🏪', "At four o'clock, I go to the toy shop. I have five dollars in my pocket!", "À quatre heures, je vais au magasin de jouets. J'ai cinq dollars dans ma poche !"],
 ['s2', 'day', AFT, '🤖', "I ask: How much is the robot? It is nine dollars. Oh no! It is too expensive for me.", "Je demande : combien coûte le robot ? Il coûte neuf dollars. Oh non ! C'est trop cher pour moi."],
 ['s3', 'day', AFT, '🪁', "I ask: How much is the kite? It is four dollars. Yes! I can buy it.", "Je demande : combien coûte le cerf-volant ? Il coûte quatre dollars. Oui ! Je peux l'acheter."],
 ['s4', 'day', AFT, '💵', "I say: I would like the kite, please. The shopkeeper says: Here you are!", "Je dis : je voudrais le cerf-volant, s'il vous plaît. Le vendeur dit : voilà !"],
 ['s5', 'dusk', '🌆 evening · le soir', '🏠', "In the evening, I go home with my kite and one dollar. Elina, what would you like at the shop?", "Le soir, je rentre à la maison avec mon cerf-volant et un dollar. Elina, qu'est-ce que tu voudrais au magasin ?"]]

Q = [
 ['q1', 'How much is the robot?', 'Combien coûte le robot ?', [
  ['🪁 It is four dollars.', 'Il coûte quatre dollars.', 0, "Not quite: the kite is four dollars. The robot is nine dollars!", "Pas tout à fait : c'est le cerf-volant qui coûte quatre dollars. Le robot coûte neuf dollars !"],
  ['🤖 It is nine dollars.', 'Il coûte neuf dollars.', 1, 'Yes! "It is nine dollars." That is too expensive for Mimi.', "Oui ! « Il coûte neuf dollars. » C'est trop cher pour Mimi."],
  ['💵 It is five dollars.', 'Il coûte cinq dollars.', 0, "Not quite: Mimi HAS five dollars. The robot is nine dollars!", "Pas tout à fait : Mimi A cinq dollars. Le robot coûte neuf dollars !"]]],
 ['q2', 'Can Mimi buy the robot?', 'Est-ce que Mimi peut acheter le robot ?', [
  ['✅ Yes, she can.', 'Oui, elle peut.', 0, "Hmm, think: the robot is nine dollars, and Mimi has five dollars. Nine is more than five. She can't buy it!", "Hmm, réfléchis : le robot coûte neuf dollars, et Mimi a cinq dollars. Neuf, c'est plus que cinq. Elle ne peut pas l'acheter !"],
  ["❌ No, she can't.", 'Non, elle ne peut pas.', 1, 'Yes! "No, she can\'t." The robot is too expensive: Mimi has five dollars.', "Oui ! « No, she can't. » Le robot est trop cher : Mimi a cinq dollars."]]],
 ['q3', 'What does Mimi say to the shopkeeper?', 'Qu\'est-ce que Mimi dit au vendeur ?', [
  ['🤖 I would like the robot, please.', 'Je voudrais le robot, s\'il vous plaît.', 0, 'Not quite: the robot is too expensive. Mimi says: "I would like the kite, please."', "Pas tout à fait : le robot est trop cher. Mimi dit : « I would like the kite, please. »"],
  ['😾 I want the kite!', 'Je veux le cerf-volant !', 0, 'Hmm, "I want" is not very polite in a shop. Mimi says: "I would like the kite, please."', "Hmm, « I want » (je veux), ce n'est pas très poli dans un magasin. Mimi dit : « I would like the kite, please. »"],
  ['🪁 I would like the kite, please.', 'Je voudrais le cerf-volant, s\'il vous plaît.', 1, 'Yes! "I would like the kite, please." So polite!', "Oui ! « I would like the kite, please. » Très poli !"]]],
 ['q4', 'YOU have five dollars. What would you like? Why?', "TOI, tu as cinq dollars. Qu'est-ce que tu voudrais ? Pourquoi ?", [
  ['🪁 The kite, because…', 'le cerf-volant, parce que…', 1, 'Tell me why! "I would like the kite because I can fly it in the park."', "Dis-moi pourquoi ! « Je voudrais le cerf-volant parce que je peux le faire voler au parc. »"],
  ['🪀 The yo-yo, because…', 'le yo-yo, parce que…', 1, 'Tell me why! "I would like the yo-yo because it is fun."', "Dis-moi pourquoi ! « Je voudrais le yo-yo parce que c'est amusant. »"],
  ['🎈 The balloon, because…', 'le ballon de baudruche, parce que…', 1, 'Tell me why! "I would like the balloon because it is two dollars."', "Dis-moi pourquoi ! « Je voudrais le ballon de baudruche parce qu'il coûte deux dollars. »"],
  ['⚽ The ball, because…', 'le ballon de foot, parce que…', 1, 'Tell me why! "I would like the ball because I can play soccer."', "Dis-moi pourquoi ! « Je voudrais le ballon de foot parce que je peux jouer au foot. »"]]]]

def P(k): a = IT[k]; return dict(k='ch_' + k, e=a['e'], w=a['w'], fr=a['fr'], c=a['name'])
CHAIN = [
 dict(id='toys', em='🧸', name='toys', namefr='les jouets', frame='I would like', fr='Je voudrais', pool=[P(k) for k in ('balloon', 'yoyo', 'kite', 'ball', 'puzzle', 'teddy', 'robot')]),
 dict(id='birthday', em='🎂', name='my birthday list', namefr='ma liste d\'anniversaire', frame='For my birthday, I would like', fr='Pour mon anniversaire, je voudrais', pool=[P(k) for k in ('pencil', 'book', 'backpack', 'watch', 'cap', 'scooter')])]
CON = [['', '', ''], ['', '', ''], ['', '', ''], ['', '', ''], ['c_and', 'and', 'et']]

def FC(k, e, w, fr, s=None): return dict(k=k, e=e, w=w, fr=fr, s=s or w)
def FP(k): a = IT[k]; return FC('f_' + k, a['e'], a['w'], a['fr'], a['s'])
NB = dict(nextBtn='➡ Round 2: the prices', back='⬅ Back to round 1: at the shop')
FIX = [
 dict(cards=[FC('f_hello', '👋', 'say hello', 'dire bonjour'), FC('f_ask', '❓', 'ask the price', 'demander le prix'), FC('f_pay', '💵', 'pay', 'payer'), FC('f_bye', '🛍️', 'say thank you and goodbye', 'dire merci et au revoir'), FC('f_bath', '🛁', 'take a bath', 'prendre un bain')],
  intruder='f_bath', order=['f_hello', 'f_ask', 'f_pay', 'f_bye'], labels=[['First', 'd\'abord'], ['Then', 'ensuite'], ['Next', 'après'], ['Finally', 'enfin']],
  intro='What do I do at the shop? My cards are mixed up, and one card is <b>not</b> for the shop. Which one? Why?', introfr='Qu\'est-ce que je fais au magasin ? Mes cartes sont mélangées, et une carte n\'est <b>pas</b> pour le magasin. Laquelle ? Pourquoi ?',
  why='I don\'t take a bath in a shop! I take a bath at home.', whyfr='Je ne prends pas mon bain dans un magasin ! Je prends mon bain à la maison.',
  belongs='is something I do at the shop.', belongsfr='est une chose que je fais au magasin.',
  hint='Think: what do you say first when you go into a shop? And you ask "How much is it?" before you pay!', hintfr='Réfléchis : qu\'est-ce qu\'on dit en premier quand on entre dans un magasin ? Et on demande « How much is it ? » (c\'est combien ?) avant de payer !',
  done='Great shopping! Now tell it: "First, I say hello. Then I ask the price. Next, I pay. Finally, I say thank you and goodbye."', donefr='Bravo pour les courses ! Maintenant, raconte : « D\'abord, je dis bonjour. Ensuite, je demande le prix. Après, je paie. Enfin, je dis merci et au revoir. »', **NB),
 dict(cards=[FP('balloon'), FP('kite'), FP('teddy'), FP('robot'), FC('f_moon', '🌙', 'the moon', 'la lune')],
  intruder='f_moon', order=['f_balloon', 'f_kite', 'f_teddy', 'f_robot'], labels=[['Cheapest', 'le moins cher'], ['Cheap', 'pas cher'], ['Expensive', 'cher'], ['Most expensive', 'le plus cher']],
  intro='Here are the things in the shop window. Put them in order, from the cheapest to the most expensive! But one card is <b>not</b> in the shop: you can\'t buy it. Which one? Why?', introfr='Voici les choses dans la vitrine du magasin. Mets-les dans l\'ordre, du moins cher au plus cher ! Mais une carte n\'est <b>pas</b> dans le magasin : on ne peut pas l\'acheter. Laquelle ? Pourquoi ?',
  why='You can\'t buy the moon! It is in the sky, not in a shop. Now put the prices in order.', whyfr='On ne peut pas acheter la lune ! Elle est dans le ciel, pas dans un magasin. Maintenant, mets les prix dans l\'ordre.',
  belongs='is in the shop.', belongsfr='est dans le magasin.',
  hint='Look at the prices and count: two, four, six, nine. The smallest number is the cheapest!', hintfr='Regarde les prix et compte : deux, quatre, six, neuf. Le plus petit nombre, c\'est le moins cher !',
  done='Now tell it: "The balloon is two dollars. The kite is four dollars. The teddy bear is six dollars. The robot is nine dollars: it is the most expensive!"', donefr='Maintenant, raconte : « Le ballon de baudruche coûte deux dollars. Le cerf-volant coûte quatre dollars. L\'ours en peluche coûte six dollars. Le robot coûte neuf dollars : c\'est le plus cher ! »', **NB)]

TS = [
 ['🇺🇸', 'In the USA,', 'Aux États-Unis,', '💵', 'people pay with dollars.', 'on paie avec des dollars.', True, 'The money of the USA is the dollar.', 'La monnaie des États-Unis, c\'est le dollar.'],
 ['🥖', 'A bakery', 'Une boulangerie', '👟', 'sells shoes.', 'vend des chaussures.', False, 'A bakery sells bread. A shoe store sells shoes!', 'Une boulangerie vend du pain. C\'est le magasin de chaussures qui vend des chaussures !'],
 ['🇫🇷', 'In France,', 'En France,', '💶', 'people pay with euros.', 'on paie avec des euros.', True, 'The money of France is the euro.', 'La monnaie de la France, c\'est l\'euro.'],
 ['🇫🇷', 'In France,', 'En France,', '🥕', 'people pay with carrots.', 'on paie avec des carottes.', False, 'In France, people pay with euros!', 'En France, on paie avec des euros !'],
 ['🥖', 'A bakery', 'Une boulangerie', '🍞', 'sells bread.', 'vend du pain.', True, 'You can buy bread and cakes at a bakery.', 'On peut acheter du pain et des gâteaux dans une boulangerie.'],
 ['🧸', 'In a toy shop,', 'Dans un magasin de jouets,', '🐘', 'you can buy a real elephant.', 'on peut acheter un vrai éléphant.', False, 'A toy shop sells toys. You can\'t buy a real elephant there!', 'Un magasin de jouets vend des jouets. On ne peut pas y acheter un vrai éléphant !'],
 ['💵', 'One dollar', 'Un dollar', '💯', 'is one hundred cents.', 'vaut cent cents.', True, 'There are one hundred cents in one dollar.', 'Il y a cent cents dans un dollar.'],
 ['💵', 'Two dollars', 'Deux dollars', '🔟', 'is more than ten dollars.', 'c\'est plus que dix dollars.', False, 'Two is less than ten. Ten dollars is more!', 'Deux, c\'est moins que dix. Dix dollars, c\'est plus !'],
 ['📚', 'A bookstore', 'Une librairie', '📕', 'sells books.', 'vend des livres.', True, 'You can buy books at a bookstore.', 'On peut acheter des livres dans une librairie.'],
 ['📚', 'A bookstore', 'Une librairie', '🍕', 'sells pizza.', 'vend des pizzas.', False, 'A bookstore sells books. A pizzeria sells pizza!', 'Une librairie vend des livres. C\'est la pizzeria qui vend des pizzas !'],
 ['🐷', 'A piggy bank', 'Une tirelire', '💰', 'is for saving money.', 'sert à garder son argent.', True, 'You put your coins in a piggy bank to save them.', 'On met ses pièces dans une tirelire pour les garder.'],
 ['🛒', 'At the supermarket,', 'Au supermarché,', '🌙', 'you can buy the moon.', 'on peut acheter la lune.', False, 'You can\'t buy the moon! At the supermarket, you can buy food.', 'On ne peut pas acheter la lune ! Au supermarché, on peut acheter à manger.'],
 ['💵', 'Ten dollars', 'Dix dollars', '5️⃣', 'is more than five dollars.', 'c\'est plus que cinq dollars.', True, 'Ten is more than five.', 'Dix, c\'est plus que cinq.']]

SND = dict(or_store='store', or_star='star', or_four='four', or_far='far', or_born='born', or_barn='barn', or_port='port', or_part='part')

WY = [
 ['wy1', 'Would you rather buy one robot or three balloons?', 'Tu préfères acheter un robot ou trois ballons de baudruche ?', ['🤖', 'one robot', 'un robot'], ['🎈', 'three balloons', 'trois ballons de baudruche']],
 ['wy2', 'Would you rather go to a toy shop or a bakery?', 'Tu préfères aller dans un magasin de jouets ou dans une boulangerie ?', ['🧸', 'a toy shop', 'un magasin de jouets'], ['🥖', 'a bakery', 'une boulangerie']],
 ['wy3', 'Would you rather be the shopkeeper or the customer?', 'Tu préfères être la vendeuse ou la cliente ?', ['🧑‍💼', 'the shopkeeper', 'la vendeuse'], ['🛍️', 'the customer', 'la cliente']],
 ['wy4', 'Would you rather have ten dollars today or one dollar every day?', 'Tu préfères avoir dix dollars aujourd\'hui ou un dollar tous les jours ?', ['💵', 'ten dollars today', 'dix dollars aujourd\'hui'], ['📅', 'one dollar every day', 'un dollar tous les jours']],
 ['wy5', 'Would you rather buy a present for a friend or a present for yourself?', 'Tu préfères acheter un cadeau pour un ami ou un cadeau pour toi ?', ['🎁', 'a present for a friend', 'un cadeau pour un ami'], ['😊', 'a present for myself', 'un cadeau pour moi']],
 ['wy6', 'Would you rather go shopping with Mimi or with your family?', 'Tu préfères faire les magasins avec Mimi ou avec ta famille ?', ['🐱', 'with Mimi', 'avec Mimi'], ['👨‍👩‍👧', 'with my family', 'avec ma famille']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
def short(k): return IT[k]['name'][4:]
def HM(k):
    a = IT[k]; return O(a['e'], '%s · $%d' % (short(k), a['p']), '%d dollars' % a['p'], 'How much is %s? It is %s dollars.' % (a['name'], a['pw']), 'Combien coûte %s ? Il coûte %s dollars.' % (a['namefr'], a['pfr']))
def BIG(k):
    a = IT[k]; return O(a['e'], '%s · $%d' % (short(k), a['p']), '%d dollars' % a['p'], 'How much is %s? It is %s dollars, and I would like it, please.' % (a['name'], a['pw']), 'Combien coûte %s ? Il coûte %s dollars, et je le voudrais, s\'il vous plaît.' % (a['namefr'], a['pfr']))
SB = [
 dict(em='💵', lab='How much is…? It is…', fr='Combien coûte… ? Il coûte…', opts=[HM(k) for k in ('balloon', 'yoyo', 'kite', 'ball', 'teddy')]),
 dict(em='🙏', lab='I would like…, please.', fr='Je voudrais…, s\'il vous plaît.', opts=[
  O('🪁', 'kite', 'le cerf-volant', 'I would like the kite, please.', 'Je voudrais le cerf-volant, s\'il vous plaît.'),
  O('🎈', 'balloon', 'le ballon de baudruche', 'I would like the balloon, please.', 'Je voudrais le ballon de baudruche, s\'il vous plaît.'),
  O('⚽', 'ball + yo-yo', 'ballon de foot + yo-yo', 'I would like the ball and the yo-yo, please.', 'Je voudrais le ballon de foot et le yo-yo, s\'il vous plaît.'),
  O('📕', 'book + pencil', 'livre + crayon', 'I would like the book and the pencil, please.', 'Je voudrais le livre et le crayon, s\'il vous plaît.')]),
 dict(em='🌟', lab='The big one: ask AND answer', fr='La grande phrase : la question ET la réponse', opts=[BIG('kite'), BIG('ball'), BIG('yoyo'),
  O('🤖', 'robot · $9 · but…', '9 dollars · mais…', 'How much is the robot? It is nine dollars, but it is too expensive for me.', 'Combien coûte le robot ? Il coûte neuf dollars, mais c\'est trop cher pour moi.')]),
 dict(em='⭐', lab='I would like… because…', fr='Je voudrais… parce que…', opts=[
  O('🪁', 'kite', 'le cerf-volant', 'I would like the kite because I can fly it in the park.', 'Je voudrais le cerf-volant parce que je peux le faire voler au parc.'),
  O('⚽', 'ball', 'le ballon de foot', 'I would like the ball because I can play soccer.', 'Je voudrais le ballon de foot parce que je peux jouer au foot.'),
  O('🧩', 'puzzle', 'le puzzle', 'I would like the puzzle because it is fun.', 'Je voudrais le puzzle parce que c\'est amusant.'),
  O('🍦', 'ice cream', 'la glace', 'I would like the ice cream because it is yummy.', 'Je voudrais la glace parce que c\'est délicieux.'),
  O('📕', 'book', 'le livre', 'I would like the book because I love stories.', 'Je voudrais le livre parce que j\'adore les histoires.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
def BS(e, s, fr): return dict(e=e, w=s, fr=fr, said=s)
BOOK = [
 dict(id='b1', lbl='🛍️ At the shop, I would like', say='At the shop, I would like', lblfr='Au magasin, je voudrais…', opts=[B('🪁', 'the kite', 'le cerf-volant'), B('⚽', 'the ball', 'le ballon de foot'), B('🪀', 'the yo-yo', 'le yo-yo'), B('🎈', 'the balloon', 'le ballon de baudruche'), B('🧩', 'the puzzle', 'le puzzle'), B('🍦', 'the ice cream', 'la glace')]),
 dict(id='b2', lbl='💵 How much is it?', say='', lblfr='Combien ça coûte ?', opts=[BS('2️⃣', 'It is two dollars.', 'Ça coûte deux dollars.'), BS('3️⃣', 'It is three dollars.', 'Ça coûte trois dollars.'), BS('4️⃣', 'It is four dollars.', 'Ça coûte quatre dollars.'), BS('5️⃣', 'It is five dollars.', 'Ça coûte cinq dollars.')]),
 dict(id='b3', lbl='💛 I would like it because', say='I would like it because', lblfr='Je le voudrais parce que…', opts=[B('🌳', 'I can fly it in the park', 'je peux le faire voler au parc'), B('🥅', 'I can play soccer', 'je peux jouer au foot'), B('🎲', 'I can play with it', 'je peux jouer avec'), B('😋', 'it is yummy', 'c\'est délicieux'), B('🎉', 'it is fun', 'c\'est amusant')])]

DATA = '\n'.join([
 "var CONFETTI=['🛍️','💵','🪁','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l29';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Play store with Mimi!';",
 '',
 '/* vocabulary: 16 things in the shop, each with one price in whole dollars (2 to 10). p = the price (the sorting game) */',
 'var G=' + J(G) + ';',
 rows('A', A),
 'function cap(s){return s.charAt(0).toUpperCase()+s.slice(1);}',
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 28 and 27 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: the Stage 2 review, Lessons 23-28 (Lessons 27 and 28 come up twice) */',
 rows('W', W),
 '',
 '/* story */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain: "I would like the kite, the ball, and the yo-yo, please!" then the birthday list */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='things',CHAIN_END=', please!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: she has five dollars. Five dollars or less = she can buy it; more than five = too expensive. */',
 '''var SORT={zones:[{id:'yes',cls:'m',em:'✅',name:'Yes, I can buy it! ($5 or less)',fr:'Oui, je peux l\\'acheter ! (5 dollars ou moins)'},{id:'no',cls:'e',em:'❌',name:'No, it is too expensive! (more than $5)',fr:'Non, c\\'est trop cher ! (plus de 5 dollars)'}],
 ok:function(it){return [it.p<=5?'yes':'no'];},
 right:function(it,ok){return it.p<=5?'✅ Yes! '+cap(it.name)+' is '+it.pw+' dollars, and you have five dollars. You can buy it! Say: "I would like '+it.name+', please."<span class="fr">Oui ! '+cap(it.namefr)+' coûte '+it.pfr+' dollars, et tu as cinq dollars. Tu peux l\\'acheter ! Dis : « I would like '+it.name+', please. »</span>':'✅ Right! '+cap(it.name)+' is '+it.pw+' dollars. It is too expensive: you have five dollars.<span class="fr">C\\'est ça ! '+cap(it.namefr)+' coûte '+it.pfr+' dollars. C\\'est trop cher : tu as cinq dollars.</span>';},
 wrong:function(it,z){var en='🤔 Hmm… '+cap(it.name)+' is '+it.pw+' dollars, and you have five dollars. ',fr=cap(it.namefr)+' coûte '+it.pfr+' dollars, et tu as cinq dollars. ';
  if(it.p===5){en+='That is just enough!';fr+='C\\'est juste assez !';}else if(it.p<5){en+=cap(it.pw)+' is less than five.';fr+=cap(it.pfr)+', c\\'est moins que cinq.';}else{en+=cap(it.pw)+' is more than five.';fr+=cap(it.pfr)+', c\\'est plus que cinq.';}
  return en+' Try again!<span class="fr">'+fr+' Essaie encore !</span>';},
 doneMsg:'Now you are the shopkeeper! I ask: "How much is the kite?" You answer!<span class="fr">Maintenant, c\\'est toi la vendeuse ! Je demande : « How much is the kite ? » Tu réponds !</span>'};''',
 '',
 '/* critical thinking: intruder + one order */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: OR (store) against AR (star) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("Four more stores sell forty short forks!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: box 3 is the stretch of Stage 2, a question AND a full-sentence answer in one go */',
 rows('SB', SB),
 '',
 '/* My English Book: line 1 (the thing) decides the price in line 2 and the reason in line 3 */',
 rows('BOOK', BOOK),
])
