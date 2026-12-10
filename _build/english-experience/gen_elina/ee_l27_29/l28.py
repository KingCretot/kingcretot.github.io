# Elina, Lesson 28: My School Day — When do you...? At eight o'clock, I...
# Telling time stays at o'clock: no earlier lesson (5-22) taught "o'clock" or "half past" (checked by grep), so half past is not used.
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))
def clock(h): return chr(0x1F550 + h - 1)   # 🕐 one o'clock ... 🕛 twelve o'clock
NUM = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}
NUMFR = {1: 'une heure', 2: 'deux heures', 3: 'trois heures', 4: 'quatre heures', 5: 'cinq heures', 6: 'six heures', 7: 'sept heures', 8: 'huit heures', 9: 'neuf heures', 10: 'dix heures', 11: 'onze heures', 12: 'midi'}

C = dict(
FILE='Elina_Lesson28_MySchoolDay.html', N='28', title='My School Day', topic='My School Day',
s1_h='Mimi Goes to School 🎒', s1_hfr='Mimi va à l\'école',
s1_bibi='Hi Elina! Today, I go to school with my friend Mia. It is a school for children, not Cat School! But I am mixed up: when do I go to school? When do I eat lunch? I can\'t say the time in English! You are the expert! Can you help me?',
s1_bibifr='Salut Elina ! Aujourd\'hui, je vais à l\'école avec mon amie Mia. C\'est une école pour les enfants, pas l\'école des chats ! Mais je suis perdue : quand est-ce que je vais à l\'école ? Quand est-ce que je déjeune ? Je ne sais pas dire l\'heure en anglais ! C\'est toi l\'experte ! Tu peux m\'aider ?',
s1_goal='ask and answer about my school day: "When do you eat lunch? At twelve o\'clock, I eat lunch."',
s1_goalfr='poser des questions sur ma journée d\'école et répondre : « Quand est-ce que tu déjeunes ? À midi, je déjeune. »',
s1_pattern='"<b>When do you</b> eat lunch?" → "<b>At</b> twelve <b>o\'clock</b>, I eat lunch." Today the clock shows full hours only (o\'clock); if her real time is 8:30, she picks the closest hour. This is Stage 2 ("I can ask and answer"): she asks the question AND gives the answer as a sentence. The <b>stretch sentence</b> on the Big talk slide adds a second action with <b>and then</b>: "At twelve o\'clock, I eat lunch, <b>and then</b> I play with my friends." The warm-up and the wheel bring back Lessons 26 and 27.',
s1_traps='"At eight hours" (à huit heures) → at eight <b>o\'clock</b>; "thirteen o\'clock, fifteen o\'clock" (13 h, 15 h) → the English clock stops at twelve: <b>one o\'clock, three o\'clock</b>; "When you go to school?" → When <b>do</b> you go to school?; "I go at school" → I go <b>to</b> school; "I take my lunch" (prendre) → I <b>eat</b> lunch; "I make my homework" (faire) → I <b>do</b> my homework; "at midi" → at twelve o\'clock, or at <b>noon</b>; the H in <b>have</b>, <b>home</b> and <b>homework</b> (Lesson 10). "O\'clock" is said like one word, with the stress on CLOCK; "question" starts with "kw" (Sound spot).',
s1_fact='in the USA, many children go to school on a big yellow school bus!',
s1_correct='"Yes! At eight <i>o\'clock</i>, I go to school!"',
w2='🐧 Can a penguin fly?', w2fr='Est-ce qu\'un manchot peut voler ?',
w3='🔎 Look on your desk! How many pencils did you find?', w3fr='Regarde sur ton bureau ! Tu as trouvé combien de crayons ?',
w4='🎒 Do you like school? Why?', w4fr='Est-ce que tu aimes l\'école ? Pourquoi ?',
s2_ask='"Can a … …?" (choose an animal and ask me!) · "And you? Do you like school?"',
s2_askfr='À toi : « Can a … … ? » (choisis un animal et pose-moi la question !) · « Et toi ? Tu aimes l\'école ? »',
s2_tutor='Push for full sentences ("No." → "No, it can\'t, but it can swim."). Questions 2 and 3 bring back the last two lessons: "Can it…? Yes, it can. / No, it can\'t." (Lesson 27) and "How many … did you find? I found…" (Lesson 26); she really counts her pencils. If she did My English Book page 27, start by asking her to tell you about her favorite zoo animal. Question 4 opens today\'s topic. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 24 to 27. Listen to the question, then answer with a full sentence!',
s3_leadfr='Six questions des leçons 24 à 27. Écoute la question, puis réponds avec une phrase complète !',
s3_tutor='🐧 and 🐒 "Can it…? No, it can\'t, but it can…" (L27; on 🐒 she asks YOU a question and you answer) · 🔎 and 🖍️ "How many … did you find? I found…" (L26; she really looks and counts) · 🎂 "How old are you? I am…" (L25) · 🎒 "Where is…? It is in / next to…" (L24). The wheel picks at random, so spin again when a question comes back. ⭐ for each full sentence.',
s4_h='🐱 Mimi\'s Day at School', s4_hfr='La journée de Mimi à l\'école',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the time tag: morning → morning → noon → afternoon → evening. After each picture ask "When?": "When does Mimi read a story?" → "At nine o\'clock." Picture 5 has nine o\'clock again (story time in picture 2): ask "Nine o\'clock in the morning or in the evening?" Picture 3 brings back "I found" (Lesson 26).',
s5_tutor='She says the full answer before you click ("At eight o\'clock, she goes to school." is great, but "At eight o\'clock." is fine here: the times are the point). Question 3 is the thinking one: nine o\'clock comes twice in a day. Last question has no wrong answer: it\'s her opinion with <b>because</b>.',
s6_kick='15 times in a school day',
s6_h='🕰️ Mimi\'s School Day', s6_hfr='La journée d\'école de Mimi',
s6_lead='Tap a picture to hear it. Read the time: <b>8:00</b> is <b>"eight o\'clock"</b>. Then say the sentence: <b>"At eight o\'clock, I go to school."</b>',
s6_leadfr='Touche une image pour l\'écouter. Lis l\'heure : 8:00 se dit « eight o\'clock » (huit heures). Puis dis la phrase : « At eight o\'clock, I go to school. » (À huit heures, je vais à l\'école.)',
s6_tutor='Round 1: tap each card, she repeats the sentence (⭐ each). Show her that 1:00 is 13 h for her, but in English it is just "one o\'clock": after twelve, the clock starts again. Seven, eight and nine o\'clock come twice (morning and evening). Round 2: press <b>Hide the words</b>, point to a picture and ask "When do you eat lunch?"; she answers from memory, and it is fine if she gives her own real time. New words: o\'clock, recess, math, paint a picture, noon.',
s7_model='When do you eat lunch?" Then the page answers: "At twelve o\'clock, I eat lunch.',
s7_modelfr='When do you eat lunch ? » (Quand est-ce que tu déjeunes ?) Puis la page répond : « At twelve o\'clock, I eat lunch.',
s7_tutor='Play 8–10 rounds. Today she asks the question: if she says "When do you ___?" before the picture hides, press <b>She said it!</b> (adds a star). Then the page answers with Mimi\'s time, and she repeats the answer. Make it harder: she gives the answer herself before the page shows it.',
s8_h='🔗 The School Day Chain', s8_hfr='La chaîne de la journée d\'école',
s8_lead='Tell Mimi\'s morning in ONE long sentence! Choose what comes <b>next on the clock</b>. Each time, say the <b>whole chain again</b> from the start and add one more. We finish with <b>"and"</b>!',
s8_leadfr='Raconte la matinée de Mimi en UNE seule longue phrase ! Choisis ce qui vient <b>ensuite sur l\'horloge</b>. À chaque fois, redis <b>toute la chaîne</b> depuis le début et ajoute une chose. On termine avec « and » !',
STARTERS=[('On a school day, I…', 'Les jours d\'école, je…'), ('… at seven o\'clock,', '… à sept heures,'), ('and…', 'et…')],
s8_tutor='It\'s a memory game and a clock game: she chooses the next thing <b>in time order</b> (7:00, then 8:00, then 9:00…); you click what she says. If she jumps ahead, ask "What comes before ten o\'clock?" The chain is one long sentence: "On a school day, I wake up at seven o\'clock, go to school at eight o\'clock, and read a story at nine o\'clock!" Show her that the time can go first or last: "At seven o\'clock, I wake up." = "I wake up at seven o\'clock." When she\'s finished, press <b>Finish the chain</b>: <b>and</b> comes before the last action, and she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Goal: 5 things with no help. Then she asks you three questions: "When do you wake up?" Then switch to <b>after lunch</b>: the same game.',
s9_kick='When? · Sort the day',
s9_h='🗂️ Morning, Noon, Afternoon, or Evening?', s9_hfr='Le matin, à midi, l\'après-midi ou le soir ?',
s9_lead='Look at the card. I ask: <b>"When do you eat dinner?"</b> You answer: <b>"At seven o\'clock, I eat dinner."</b> Then tell me the part of the day, and I put it where you say. Think: seven o\'clock comes two times in a day!',
s9_leadfr='Regarde la carte. Je demande : « When do you eat dinner ? » (Quand est-ce que tu dînes ?) Tu réponds : « At seven o\'clock, I eat dinner. » Puis dis-moi le moment de la journée, et je la place où tu dis. Réfléchis : sept heures, ça arrive deux fois par jour !',
s9_tutor='This is her matching game: each card goes in ONE box, and the boxes show their hours. No timer. You ask "When do you…?", she answers with the full sentence (⭐), then says "in the morning", "at noon", "in the afternoon" or "in the evening". The thinking part: 7:00, 8:00 and 9:00 come twice, so she must look at the picture (wake up or eat dinner?). If the box doesn\'t work, the page explains why; she tries again. Half-way through, swap: she asks you "When do you…?" for the card on the screen.',
s10_next='➡ Round 2: after school',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b>. Round 1: "thirteen o\'clock" is not English: after twelve o\'clock comes one o\'clock (in French she says 13 h, so this is the trap of the day). Round 2: recess is at school, not at home. Click it. <b>Step 2:</b> she puts the cards in time order; click the cards in her order. In round 1, three o\'clock comes AFTER twelve o\'clock: it is three in the afternoon. The page checks and explains. <b>Step 3:</b> she tells it with full sentences ("At seven o\'clock, I wake up. At nine o\'clock, I read a story…"). ⭐ for the reason and for each sentence.',
s11_fix='No! A week has seven days!', s11_fixfr='Non ! Une semaine a sept jours !',
s11_e1='📅', s11_t1='A week', s11_t1fr='Une semaine', s11_e2='🔟', s11_t2='has ten days.', s11_t2fr='a dix jours.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact: noon is twelve o\'clock, a day has twenty-four hours, an hour has sixty minutes, a round clock has the numbers one to twelve, a week has seven days, many children in the USA ride a yellow school bus, and many children in France have no school on Wednesday afternoon. She <b>fixes silly ones in a full sentence</b> (⭐). Then swap: she makes up a silly sentence about time or school and you fix it.',
s12_kick='QU as in question',
s12_h='👑 The Queen Sound: QU', s12_hfr='Le son de la reine : QU',
s12_tongue='In English, <b>QU</b> says "kw": make a K, then push your lips forward like a little kiss for the W. <b>Qu</b>estion, <b>qu</b>iet, <b>qu</b>ick! It is not the French "k" of <i>question</i>.',
s12_tonguefr='En anglais, QU se dit « kw » : fais un K, puis avance les lèvres comme pour un petit bisou : c\'est le W. Question, quiet, quick ! Ce n\'est pas le « k » du mot français « question ».',
s12_lead='Listen. Which one did you hear: the word with <b>QU</b> ("kw") or the word with just <b>K</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec QU (« kw ») ou le mot avec seulement K ? Puis dis les deux !',
PAIRS=[('qu_quick', 'quick', 'qu_kick', 'kick'), ('qu_queen', 'queen', 'qu_keen', 'keen'), ('qu_quit', 'quit', 'qu_kit', 'kit'), ('qu_quite', 'quite', 'qu_kite', 'kite')],
s12_tw='The quiet queen asks a quick question! 👑',
s12_twfr='La reine silencieuse pose une question rapide !',
s12_tutor='French readers see "qu" and say "k": "question" becomes "kestion" and "quiet" becomes "kiet". In English there is always a W after the K. It matters at school: "Quiet, please!", "a quick question", "a quiz". The purple word in each pair has QU. Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: if her "quick" sounds like "kick", "guess" the wrong one so she hears why it matters. Finish with the twister: slow, normal, fast. QU words to listen for: quiet, queen, quick, question. (Keen means very interested; to quit means to stop.)',
s13_model='I think it\'s lunch! When do you eat lunch?', s13_e='🥪',
s13_tutor='Click squares one by one until she guesses with a full sentence and asks the question "When do you…?" Then press <b>She got it!</b> (points = squares still covering; stars added): the page gives Mimi\'s answer. Follow-up each round: "And you? When do YOU eat lunch?" → her own real time, to the closest hour.',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather go to school at ten o\'clock because I can sleep!"). After each answer she asks you the same question. ⭐ for each "because" sentence.',
s15_kick='My school day',
s15_h='🎤 Tell Mimi About Your Day!', s15_hfr='Raconte ta journée à Mimi !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping: you ask the question AND you answer! Card 3 is the <b>long answer</b>: <b>"When do you eat lunch? At twelve o\'clock, I eat lunch, and then I play with my friends."</b>',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter : tu poses la question ET tu réponds ! La carte 3, c\'est la <b>longue réponse</b> : « When do you eat lunch ? At twelve o\'clock, I eat lunch, and then I play with my friends. » (Quand est-ce que tu déjeunes ? À midi, je déjeune, et ensuite je joue avec mes amis.)',
v3e='⏰', v3='Loud alarm clock voice', v3fr='voix de réveil très forte',
v4e='👩‍🏫', v4='Teacher voice', v4fr='voix de maîtresse',
s15_tutor='This is the goal of the lesson: a question and a full-sentence answer, both from her. Cards 1 and 2 are the short answers ("At eight o\'clock, I go to school."). <b>Card 3 is today\'s stretch sentence</b>: the answer grows with <b>and then</b> ("At four o\'clock, I go home, and then I have a snack."). Then do it for real with nothing on the screen: she asks you "When do you…?", you answer; you ask her, and she answers with her own real time (closest hour) and adds "and then I…". Do it 2–3 times in different voices. ⭐ per sentence.',
s16_h='✍️ My Favorite Time at School', s16_hfr='Mon moment préféré à l\'école',
s16_lead='Say your three sentences. I tap your choice and it goes in your book! Think: sentence 3 must go with sentence 1!',
s16_leadfr='Dis tes trois phrases. Je touche ton choix et il va dans ton livre ! Réfléchis : la phrase 3 doit aller avec la phrase 1 !',
s16_tutor='She says each sentence; you tap the matching choice. Line 1 is her favorite part of the school day. Line 2 is when it happens at HER school, to the closest hour (ask her: "When do you have recess?"). Line 3 must match line 1: story time → read a story; recess → play with my friends; lunch → eat with my friends; art → paint a picture; music → sing a song. That is the logic check. Then she reads the whole page aloud once (⭐ ×3). It saves in this browser, and next lesson\'s warm-up can start with these three sentences.',
s17_bibi='Thank you, Elina! Now I can ask and answer about my day: When do I eat lunch? At twelve o\'clock, I eat lunch! But I have a little problem at school: at one o\'clock, I always nap… on my desk! Shh, don\'t tell the teacher! Next time, come to the shop with me! 😂',
s17_bibifr='Merci, Elina ! Maintenant, je sais poser des questions sur ma journée et répondre : quand est-ce que je déjeune ? À midi, je déjeune ! Mais j\'ai un petit problème à l\'école : à une heure, je fais toujours la sieste… sur mon bureau ! Chut, ne le dis pas à la maîtresse ! La prochaine fois, viens au magasin avec moi ! 😂',
c1='I can ask about the day: "When do you eat lunch?"', c1fr='Je peux poser une question sur la journée : « When do you eat lunch ? »',
c2='I can say when: "At eight o\'clock, I go to school."', c2fr='Je peux dire quand : « At eight o\'clock, I go to school. »',
c3='I can say the long answer: "At twelve o\'clock, I eat lunch, and then I play."', c3fr='Je peux dire la longue réponse : « At twelve o\'clock, I eat lunch, and then I play. »',
c4='I can say QU: question, quick, quiet.', c4fr='Je peux prononcer QU : question, quick, quiet.',
s17_hw='Mini homework (tell her mom in French): Elina asks two people at home "When do you wake up?" and "When do you go to bed?", and she tells them her own times: "At … o\'clock, I wake up. At … o\'clock, I go to bed."',
)

# ---------------------------------------------------------------- data
ZN = {'morning': ('in the morning', 'le matin'), 'noon': ('at noon', 'à midi'), 'afternoon': ('in the afternoon', 'l\'après-midi'), 'evening': ('in the evening', 'le soir')}
RAW = [
 # key, emoji, hour on the 12-hour clock, hour on the French 24-hour clock, English action, French label, French "je" form, part of the day, hint EN, hint FR
 ('wake', '🌅', 7, 7, 'wake up', 'se réveiller', 'je me réveille', 'morning', 'You wake up at the start of the day.', 'On se réveille au début de la journée.'),
 ('school', '🎒', 8, 8, 'go to school', 'aller à l\'école', 'je vais à l\'école', 'morning', 'You go to school at the start of the day, before lunch.', 'On va à l\'école au début de la journée, avant le déjeuner.'),
 ('read', '📖', 9, 9, 'read a story', 'lire une histoire', 'je lis une histoire', 'morning', 'In Mimi\'s day, story time is at school, before recess and lunch.', 'Dans la journée de Mimi, on lit l\'histoire à l\'école, avant la récréation et le déjeuner.'),
 ('recess', '🤸', 10, 10, 'have recess', 'aller en récréation', 'je vais en récréation', 'morning', 'Ten o\'clock comes before lunch. Recess is at school!', 'Dix heures, c\'est avant le déjeuner. La récréation, c\'est à l\'école !'),
 ('math', '➕', 11, 11, 'do math', 'faire des maths', 'je fais des maths', 'morning', 'Eleven o\'clock comes just before lunch.', 'Onze heures, c\'est juste avant le déjeuner.'),
 ('lunch', '🥪', 12, 12, 'eat lunch', 'déjeuner', 'je déjeune', 'noon', 'Twelve o\'clock is noon, the middle of the day. It is lunch time!', 'Douze heures, c\'est midi, le milieu de la journée. C\'est l\'heure du déjeuner !'),
 ('sing', '🎵', 1, 13, 'sing a song', 'chanter une chanson', 'je chante une chanson', 'afternoon', 'One o\'clock comes just after lunch.', 'Une heure (13 h), c\'est juste après le déjeuner.'),
 ('paint', '🎨', 2, 14, 'paint a picture', 'faire de la peinture', 'je fais de la peinture', 'afternoon', 'Two o\'clock comes after lunch. Mimi is still at school.', 'Deux heures (14 h), c\'est après le déjeuner. Mimi est encore à l\'école.'),
 ('soccer', '⚽', 3, 15, 'play soccer', 'jouer au foot', 'je joue au foot', 'afternoon', 'Three o\'clock comes after lunch, before Mimi goes home.', 'Trois heures (15 h), c\'est après le déjeuner, avant que Mimi rentre à la maison.'),
 ('home', '🏠', 4, 16, 'go home', 'rentrer à la maison', 'je rentre à la maison', 'afternoon', 'You go home after school. Look at the boxes: four o\'clock is still the afternoon.', 'On rentre à la maison après l\'école. Regarde les boîtes : quatre heures (16 h), c\'est encore l\'après-midi.'),
 ('snack', '🍪', 5, 17, 'have a snack', 'prendre le goûter', 'je prends mon goûter', 'afternoon', 'Snack time comes after school, before homework and dinner. Five o\'clock is still the afternoon.', 'Le goûter, c\'est après l\'école, avant les devoirs et le dîner. Cinq heures (17 h), c\'est encore l\'après-midi.'),
 ('homework', '✏️', 6, 18, 'do my homework', 'faire mes devoirs', 'je fais mes devoirs', 'evening', 'Look at the boxes: the evening starts at six o\'clock.', 'Regarde les boîtes : le soir commence à six heures (18 h).'),
 ('dinner', '🍲', 7, 19, 'eat dinner', 'dîner', 'je dîne', 'evening', 'You eat dinner at the end of the day.', 'On dîne à la fin de la journée.'),
 ('bath', '🛁', 8, 20, 'take a bath', 'prendre un bain', 'je prends un bain', 'evening', 'You take a bath at the end of the day, just before bed.', 'On prend son bain à la fin de la journée, juste avant d\'aller se coucher.'),
 ('bed', '🛏️', 9, 21, 'go to bed', 'aller se coucher', 'je vais me coucher', 'evening', 'You go to bed at the end of the day. Good night!', 'On va se coucher à la fin de la journée. Bonne nuit !'),
]
def frtime(h, h24): return 'À midi' if h24 == 12 else ('À %s' % NUMFR[h] if h24 < 12 else 'À %s (%d h)' % (NUMFR[h], h24))
A = []; BYK = {}
for k, e, h, h24, act, frlab, frje, z, hint, hintfr in RAW:
    a = dict(k='a_' + k, e=e, w='%d:00 · %s' % (h, act), fr='%d h · %s' % (h24, frlab), s='At %s o\'clock, I %s.' % (NUM[h], act), sfr='%s, %s.' % (frtime(h, h24), frje), z=z,
             part=ZN[z][0], partfr=ZN[z][1], hint=hint, hintfr=hintfr)
    A.append(a); BYK[k] = (h, h24, act, frlab, e)

G = [dict(z='morning', em='☀️', name='In the morning', fr='le matin'), dict(z='noon', em=clock(12), name='At noon', fr='à midi'),
     dict(z='afternoon', em='🌤️', name='In the afternoon', fr='l\'après-midi'), dict(z='evening', em='🌆', name='In the evening', fr='le soir')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['Can a penguin fly?', [["No, it can't.", "Non, il ne peut pas."], ["No, it can't, but it can swim.", "Non, il ne peut pas, mais il peut nager."], ["Can a parrot fly? Yes, it can!", "Est-ce qu'un perroquet peut voler ? Oui, il peut !"]]],
 w3=['Look on your desk! How many pencils did you find?', [["I found … pencils.", "J'ai trouvé … crayons."], ["I found one pencil.", "J'ai trouvé un crayon."], ["I found … pencils and … books.", "J'ai trouvé … crayons et … livres."]]],
 w4=['Do you like school? Why?', [["Yes, I like school because…", "Oui, j'aime l'école parce que…"], ["I like …, but I don't like …", "J'aime …, mais je n'aime pas …"], ["My favorite day is … because…", "Mon jour préféré, c'est … parce que…"]]])

W = [
 ["🐧", "Can a penguin fly? What can it do?", "Est-ce qu'un manchot peut voler ? Qu'est-ce qu'il peut faire ?", "No, it can't, but it can swim.", "Non, il ne peut pas, mais il peut nager."],
 ["🐒", "You are the teacher! Ask me a zoo question with \"Can\".", "C'est toi la maîtresse ! Pose-moi une question sur le zoo avec « Can ».", "Can a monkey climb a tree?", "Est-ce qu'un singe peut grimper aux arbres ?"],
 ["🔎", "Find the books near you! How many books did you find?", "Trouve les livres près de toi ! Tu as trouvé combien de livres ?", "I found … books.", "J'ai trouvé … livres."],
 ["🖍️", "Look on your desk! How many crayons did you find?", "Regarde sur ton bureau ! Tu as trouvé combien de crayons de couleur ?", "I found … crayons.", "J'ai trouvé … crayons de couleur."],
 ["🎂", "How old are you?", "Tu as quel âge ?", "I am … years old.", "J'ai … ans."],
 ["🎒", "Where is your school bag right now?", "Où est ton cartable en ce moment ?", "It is in … / It is next to …", "Il est dans … / Il est à côté de …"]]

S = [
 ['s1', 'day', '☀️ morning · le matin', '🎒', "At eight o'clock, I go to school with my friend Mia. It is my first day at her school!", "À huit heures, je vais à l'école avec mon amie Mia. C'est mon premier jour dans son école !"],
 ['s2', 'day', '☀️ morning · le matin', '📖', "At nine o'clock, I read a story. At ten o'clock, I have recess, and I play tag!", "À neuf heures, je lis une histoire. À dix heures, je vais en récréation, et je joue à chat !"],
 ['s3', 'day', clock(12) + ' noon · midi', '🥪', "At twelve o'clock, I eat lunch. Look, I found fish on my plate. Yum!", "À midi, je déjeune. Regarde, j'ai trouvé du poisson dans mon assiette. Miam !"],
 ['s4', 'day', '🌤️ afternoon · l\'après-midi', '🎨', "At two o'clock, I paint a picture. At four o'clock, I go home.", "À deux heures, je fais de la peinture. À quatre heures, je rentre à la maison."],
 ['s5', 'dusk', '🌆 evening · le soir', '🛏️', "In the evening, I am tired. At nine o'clock, I go to bed. Elina, when do you go to school?", "Le soir, je suis fatiguée. À neuf heures, je vais me coucher. Elina, quand est-ce que tu vas à l'école ?"]]

Q = [
 ['q1', 'When does Mimi go to school?', "Quand est-ce que Mimi va à l'école ?", [
  [clock(7) + " At seven o'clock", 'à sept heures', 0, "Not quite. Look at picture 1: at eight o'clock, Mimi goes to school.", "Pas tout à fait. Regarde l'image 1 : à huit heures, Mimi va à l'école."],
  [clock(8) + " At eight o'clock", 'à huit heures', 1, 'Yes! "At eight o\'clock, I go to school."', "Oui ! « À huit heures, je vais à l'école. »"],
  [clock(10) + " At ten o'clock", 'à dix heures', 0, "Not quite: at ten o'clock, Mimi has recess. At eight o'clock, she goes to school.", "Pas tout à fait : à dix heures, Mimi va en récréation. À huit heures, elle va à l'école."]]],
 ['q2', "What does Mimi do at twelve o'clock?", "Qu'est-ce que Mimi fait à midi ?", [
  ['📖 She reads a story.', 'Elle lit une histoire.', 0, "Not quite: Mimi reads a story at nine o'clock. At twelve o'clock, she eats lunch!", "Pas tout à fait : Mimi lit une histoire à neuf heures. À midi, elle déjeune !"],
  ['🎨 She paints a picture.', 'Elle fait de la peinture.', 0, "Not quite: Mimi paints a picture at two o'clock. At twelve o'clock, she eats lunch!", "Pas tout à fait : Mimi fait de la peinture à deux heures. À midi, elle déjeune !"],
  ['🥪 She eats lunch.', 'Elle déjeune.', 1, 'Yes! "At twelve o\'clock, I eat lunch." Twelve o\'clock is noon.', "Oui ! « À midi, je déjeune. » Douze heures, c'est midi."]]],
 ['q3', "What does Mimi do at nine o'clock in the evening?", "Qu'est-ce que Mimi fait à neuf heures du soir ?", [
  ['🛏️ She goes to bed.', 'Elle va se coucher.', 1, "Yes! At nine o'clock in the evening, Mimi goes to bed. Good night, Mimi!", "Oui ! À neuf heures du soir, Mimi va se coucher. Bonne nuit, Mimi !"],
  ['📖 She reads a story.', 'Elle lit une histoire.', 0, "Hmm, that is nine o'clock in the morning! At nine o'clock in the evening, Mimi goes to bed.", "Hmm, ça, c'est à neuf heures du matin ! À neuf heures du soir, Mimi va se coucher."],
  ['🏠 She goes home.', 'Elle rentre à la maison.', 0, "Not quite: Mimi goes home at four o'clock. At nine o'clock in the evening, she goes to bed.", "Pas tout à fait : Mimi rentre à la maison à quatre heures. À neuf heures du soir, elle va se coucher."]]],
 ['q4', 'What is YOUR favorite time of the school day? Why?', "Quel est TON moment préféré de la journée d'école ? Pourquoi ?", [
  ['📖 Story time, because…', "l'heure de l'histoire, parce que…", 1, 'Tell me why! "My favorite time is story time because I love books."', "Dis-moi pourquoi ! « Mon moment préféré, c'est l'heure de l'histoire parce que j'adore les livres. »"],
  ['🤸 Recess, because…', 'la récréation, parce que…', 1, 'Tell me why! "My favorite time is recess because I play with my friends."', "Dis-moi pourquoi ! « Mon moment préféré, c'est la récréation parce que je joue avec mes amis. »"],
  ['🥪 Lunch, because…', 'le déjeuner, parce que…', 1, 'Tell me why! "My favorite time is lunch because I am hungry."', "Dis-moi pourquoi ! « Mon moment préféré, c'est le déjeuner parce que j'ai faim. »"],
  ['🎨 Art, because…', 'la peinture, parce que…', 1, 'Tell me why! "My favorite time is art because I can paint."', "Dis-moi pourquoi ! « Mon moment préféré, c'est la peinture parce que je peux peindre. »"]]]]

def P(k):
    h, h24, act, frlab, e = BYK[k]
    return dict(k='ch_' + k, e=e, w='%d:00 · %s' % (h, act), fr='%d h · %s' % (h24, frlab), c='%s at %s o\'clock' % (act, NUM[h]))
CHAIN = [
 dict(id='morning', em='☀️', name='the morning', namefr='le matin', frame='On a school day, I', fr='Les jours d\'école, je', pool=[P(k) for k in ('wake', 'school', 'read', 'recess', 'math', 'lunch')]),
 dict(id='after', em='🌤️', name='after lunch', namefr='après le déjeuner', frame='After lunch, I', fr='Après le déjeuner, je', pool=[P(k) for k in ('sing', 'paint', 'soccer', 'home', 'snack', 'homework')])]
CON = [['', '', ''], ['', '', ''], ['', '', ''], ['', '', ''], ['c_and', 'and', 'et']]

def FC(k, e, w, fr, s=None): return dict(k=k, e=e, w=w, fr=fr, s=s or w)
NB = dict(nextBtn='➡ Round 2: after school', back='⬅ Back to round 1: the clocks')
LAB = [['First', 'd\'abord'], ['Then', 'ensuite'], ['Next', 'après'], ['Finally', 'enfin']]
FIX = [
 dict(cards=[FC('f_7', clock(7), 'seven o\'clock · wake up', '7 h · se réveiller', 'At seven o\'clock, I wake up.'), FC('f_9', clock(9), 'nine o\'clock · read a story', '9 h · lire une histoire', 'At nine o\'clock, I read a story.'),
             FC('f_12', clock(12), 'twelve o\'clock · eat lunch', '12 h · déjeuner', 'At twelve o\'clock, I eat lunch.'), FC('f_3', clock(3), 'three o\'clock · play soccer', '15 h · jouer au foot', 'At three o\'clock, I play soccer.'),
             FC('f_13', '🤪', 'thirteen o\'clock', 'treize heures')],
  intruder='f_13', order=['f_7', 'f_9', 'f_12', 'f_3'], labels=LAB,
  intro='Here are the clocks of my school day, from the morning to the afternoon, but they are mixed up! And one time is <b>not</b> a real time in English. Which one? Why?', introfr='Voici les horloges de ma journée d\'école, du matin à l\'après-midi, mais elles sont mélangées ! Et une heure n\'existe <b>pas</b> en anglais. Laquelle ? Pourquoi ?',
  why='In English, there is no "thirteen o\'clock"! The clock goes from one to twelve. After twelve o\'clock comes one o\'clock.', whyfr='En anglais, « thirteen o\'clock » n\'existe pas ! L\'horloge va de un à douze. Après « twelve o\'clock » (midi) vient « one o\'clock » (13 h).',
  belongs='is a real time on the clock.', belongsfr='est une vraie heure sur l\'horloge.',
  hint='Think: I wake up first. Lunch is at twelve o\'clock. And after twelve o\'clock, the clock starts again: one, two, three! Three o\'clock is in the afternoon.', hintfr='Réfléchis : je me réveille en premier. Le déjeuner est à midi. Et après midi, l\'horloge recommence : une heure, deux heures, trois heures ! « Three o\'clock », c\'est l\'après-midi (15 h).',
  done='Now tell it: "At seven o\'clock, I wake up. At nine o\'clock, I read a story. At twelve o\'clock, I eat lunch. At three o\'clock, I play soccer."', donefr='Maintenant, raconte : « À sept heures, je me réveille. À neuf heures, je lis une histoire. À midi, je déjeune. À trois heures, je joue au foot. »', **NB),
 dict(cards=[FC('f_snack', '🍪', '5:00 · have a snack', '17 h · prendre le goûter', 'At five o\'clock, I have a snack.'), FC('f_hw', '✏️', '6:00 · do my homework', '18 h · faire mes devoirs', 'At six o\'clock, I do my homework.'),
             FC('f_dinner', '🍲', '7:00 · eat dinner', '19 h · dîner', 'At seven o\'clock, I eat dinner.'), FC('f_bed', '🛏️', '9:00 · go to bed', '21 h · aller se coucher', 'At nine o\'clock, I go to bed.'),
             FC('f_recess', '🤸', '10:00 · have recess', '10 h · aller en récréation', 'At ten o\'clock, I have recess.')],
  intruder='f_recess', order=['f_snack', 'f_hw', 'f_dinner', 'f_bed'], labels=LAB,
  intro='School is over, and I am at home! What do I do? My cards are mixed up, and one card is <b>not</b> at home. Which one? Why?', introfr='L\'école est finie, et je suis à la maison ! Qu\'est-ce que je fais ? Mes cartes sont mélangées, et une carte montre une chose qu\'on ne fait <b>pas</b> à la maison. Laquelle ? Pourquoi ?',
  why='Recess is at school, in the morning! After school, I am at home. Now put my evening in order.', whyfr='La récréation, c\'est à l\'école, le matin ! Après l\'école, je suis à la maison. Maintenant, mets ma soirée dans l\'ordre.',
  belongs='is something I do at home, after school.', belongsfr='est une chose que je fais à la maison, après l\'école.',
  hint='Look at the times on the cards and count: five, six, seven… Which number comes first?', hintfr='Regarde les heures sur les cartes et compte : cinq, six, sept… Quel nombre vient en premier ?',
  done='Good night, Mimi! Now tell it: "At five o\'clock, I have a snack. At six o\'clock, I do my homework. At seven o\'clock, I eat dinner. At nine o\'clock, I go to bed."', donefr='Bonne nuit, Mimi ! Maintenant, raconte : « À cinq heures, je prends mon goûter. À six heures, je fais mes devoirs. À sept heures, je dîne. À neuf heures, je vais me coucher. »', **NB)]

TS = [
 [clock(12), 'Noon', 'Midi', '☀️', 'is at twelve o\'clock.', 'est à douze heures.', True, 'Noon is twelve o\'clock, in the middle of the day.', 'Midi, c\'est douze heures, au milieu de la journée.'],
 ['📅', 'A week', 'Une semaine', '🔟', 'has ten days.', 'a dix jours.', False, 'A week has seven days!', 'Une semaine a sept jours !'],
 ['🌍', 'A day', 'Une journée', '⏳', 'has twenty-four hours.', 'a vingt-quatre heures.', True, 'A day has twenty-four hours: the little hand goes around the clock two times.', 'Une journée a vingt-quatre heures : la petite aiguille fait deux fois le tour de l\'horloge.'],
 ['🌙', 'At midnight,', 'À minuit,', '🥪', 'children eat lunch at school.', 'les enfants déjeunent à l\'école.', False, 'At midnight, children sleep! Lunch is at noon.', 'À minuit, les enfants dorment ! Le déjeuner, c\'est à midi.'],
 ['⏱️', 'An hour', 'Une heure', '⏳', 'has sixty minutes.', 'a soixante minutes.', True, 'There are sixty minutes in one hour.', 'Il y a soixante minutes dans une heure.'],
 ['⏱️', 'An hour', 'Une heure', '💯', 'has one hundred minutes.', 'a cent minutes.', False, 'An hour has sixty minutes!', 'Une heure a soixante minutes !'],
 ['🕰️', 'A round clock', 'Une horloge ronde', '🔢', 'has the numbers one to twelve.', 'a les nombres de un à douze.', True, 'Look at a round clock: the numbers go from one to twelve.', 'Regarde une horloge ronde : les nombres vont de un à douze.'],
 ['☀️', 'The sun', 'Le soleil', '🌆', 'comes up in the evening.', 'se lève le soir.', False, 'The sun comes up in the morning!', 'Le soleil se lève le matin !'],
 ['📅', 'A week', 'Une semaine', '7️⃣', 'has seven days.', 'a sept jours.', True, 'Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday: seven days!', 'Lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche : sept jours !'],
 ['🎒', 'Children', 'Les enfants', '🌙', 'go to school at night.', 'vont à l\'école la nuit.', False, 'Children go to school in the morning. At night, they sleep!', 'Les enfants vont à l\'école le matin. La nuit, ils dorment !'],
 ['🇺🇸', 'In the USA, many children', 'Aux États-Unis, beaucoup d\'enfants', '🚌', 'go to school on a yellow bus.', 'vont à l\'école dans un bus jaune.', True, 'The yellow school bus is famous in the USA.', 'Le bus scolaire jaune est célèbre aux États-Unis.'],
 ['🕰️', 'A round clock', 'Une horloge ronde', '🔢', 'has the numbers one to twenty.', 'a les nombres de un à vingt.', False, 'A round clock has the numbers one to twelve!', 'Une horloge ronde a les nombres de un à douze !'],
 ['🇫🇷', 'In France, many children', 'En France, beaucoup d\'enfants', '🏡', 'have no school on Wednesday afternoon.', 'n\'ont pas école le mercredi après-midi.', True, 'In many French schools, there is no class on Wednesday afternoon.', 'Dans beaucoup d\'écoles françaises, il n\'y a pas classe le mercredi après-midi.']]

SND = dict(qu_quick='quick', qu_kick='kick', qu_queen='queen', qu_keen='keen', qu_quit='quit', qu_kit='kit', qu_quite='quite', qu_kite='kite')

WY = [
 ['wy1', "Would you rather go to school at eight o'clock or at ten o'clock?", "Tu préfères aller à l'école à huit heures ou à dix heures ?", [clock(8), "at eight o'clock", 'à huit heures'], [clock(10), "at ten o'clock", 'à dix heures']],
 ['wy2', 'Would you rather read a story or paint a picture at school?', "Tu préfères lire une histoire ou faire de la peinture à l'école ?", ['📖', 'read a story', 'lire une histoire'], ['🎨', 'paint a picture', 'faire de la peinture']],
 ['wy3', 'Would you rather have a long recess or a long lunch?', 'Tu préfères avoir une longue récréation ou un long déjeuner ?', ['🤸', 'a long recess', 'une longue récréation'], ['🥪', 'a long lunch', 'un long déjeuner']],
 ['wy4', 'Would you rather do math or sing a song?', 'Tu préfères faire des maths ou chanter une chanson ?', ['➕', 'do math', 'faire des maths'], ['🎵', 'sing a song', 'chanter une chanson']],
 ['wy5', "Would you rather do your homework at five o'clock or at seven o'clock?", 'Tu préfères faire tes devoirs à cinq heures ou à sept heures ?', [clock(5), "at five o'clock", 'à cinq heures (17 h)'], [clock(7), "at seven o'clock", 'à sept heures (19 h)']],
 ['wy6', "Would you rather go to bed at seven o'clock or at midnight like a cat?", 'Tu préfères aller te coucher à sept heures ou à minuit comme un chat ?', ['🛏️', "at seven o'clock", 'à sept heures (19 h)'], ['🐱', 'at midnight like a cat', 'à minuit comme un chat']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
def QA(e, h, act, tu, je):   # a question and its answer
    fr = 'À midi' if h == 12 else 'À ' + NUMFR[h]
    return O(e, '%d:00 · %s' % (h, act), '%s · %s' % (('midi' if h == 12 else NUMFR[h]), je), 'When do you %s? At %s o\'clock, I %s.' % (act.replace('my ', 'your '), NUM[h], act), 'Quand est-ce que %s ? %s, %s.' % (tu, fr, je))
SB = [
 dict(em='☀️', lab='In the morning: When do you…?', fr='Le matin : Quand est-ce que tu… ?', opts=[
  QA('🌅', 7, 'wake up', 'tu te réveilles', 'je me réveille'), QA('🎒', 8, 'go to school', 'tu vas à l\'école', 'je vais à l\'école'),
  QA('📖', 9, 'read a story', 'tu lis une histoire', 'je lis une histoire'), QA('🤸', 10, 'have recess', 'tu vas en récréation', 'je vais en récréation')]),
 dict(em='🌤️', lab='At noon and after: When do you…?', fr='À midi et après : Quand est-ce que tu… ?', opts=[
  QA('🥪', 12, 'eat lunch', 'tu déjeunes', 'je déjeune'), QA('🎨', 2, 'paint a picture', 'tu fais de la peinture', 'je fais de la peinture'),
  QA('🏠', 4, 'go home', 'tu rentres à la maison', 'je rentre à la maison'), QA('✏️', 6, 'do my homework', 'tu fais tes devoirs', 'je fais mes devoirs')]),
 dict(em='🌟', lab='The long answer: …, and then I…', fr='La longue réponse : …, et ensuite je…', opts=[
  O('🥪', 'lunch, then play', 'déjeuner, puis jouer', 'When do you eat lunch? At twelve o\'clock, I eat lunch, and then I play with my friends.', 'Quand est-ce que tu déjeunes ? À midi, je déjeune, et ensuite je joue avec mes amis.'),
  O('🏠', 'home, then snack', 'rentrer, puis goûter', 'When do you go home? At four o\'clock, I go home, and then I have a snack.', 'Quand est-ce que tu rentres à la maison ? À quatre heures, je rentre à la maison, et ensuite je prends mon goûter.'),
  O('✏️', 'homework, then dinner', 'devoirs, puis dîner', 'When do you do your homework? At six o\'clock, I do my homework, and then I eat dinner.', 'Quand est-ce que tu fais tes devoirs ? À six heures, je fais mes devoirs, et ensuite je dîne.'),
  O('🛁', 'bath, then bed', 'bain, puis dodo', 'When do you take a bath? At eight o\'clock, I take a bath, and then I go to bed.', 'Quand est-ce que tu prends ton bain ? À huit heures, je prends mon bain, et ensuite je vais me coucher.')]),
 dict(em='⭐', lab='My favorite time of the day is…', fr='Mon moment préféré de la journée, c\'est…', opts=[
  O('🤸', 'recess', 'la récréation', 'My favorite time of the day is recess because I play with my friends.', 'Mon moment préféré de la journée, c\'est la récréation parce que je joue avec mes amis.'),
  O('🥪', 'lunch', 'le déjeuner', 'My favorite time of the day is lunch because I am hungry.', 'Mon moment préféré de la journée, c\'est le déjeuner parce que j\'ai faim.'),
  O('📖', 'story time', 'l\'heure de l\'histoire', 'My favorite time of the day is story time because I love books.', 'Mon moment préféré de la journée, c\'est l\'heure de l\'histoire parce que j\'adore les livres.'),
  O('🎨', 'art', 'la peinture', 'My favorite time of the day is art because I can paint.', 'Mon moment préféré de la journée, c\'est la peinture parce que je peux peindre.'),
  O('🌆', 'the evening', 'le soir', 'My favorite time of the day is the evening because I am with my family.', 'Mon moment préféré de la journée, c\'est le soir parce que je suis avec ma famille.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
BOOK = [
 dict(id='b1', lbl='⭐ My favorite time at school is', say='My favorite time at school is', lblfr='Mon moment préféré à l\'école, c\'est…', opts=[B('📖', 'story time', 'l\'heure de l\'histoire'), B('🤸', 'recess', 'la récréation'), B('🥪', 'lunch', 'le déjeuner'), B('🎨', 'art', 'la peinture'), B('🎵', 'music', 'la musique')]),
 dict(id='b2', lbl=clock(10) + ' It is at', say='It is at', lblfr='C\'est à…', opts=[B(clock(h), NUM[h] + ' o\'clock', ('midi' if h == 12 else NUMFR[h] if h > 8 else '%s (%d h)' % (NUMFR[h], h + 12))) for h in (9, 10, 11, 12, 1, 2, 3)]),
 dict(id='b3', lbl='💬 At that time, I', say='At that time, I', lblfr='À ce moment-là, je…', opts=[B('📖', 'read a story', 'lis une histoire'), B('⚽', 'play with my friends', 'joue avec mes amis'), B('🍽️', 'eat with my friends', 'mange avec mes amis'), B('🎨', 'paint a picture', 'fais de la peinture'), B('🎵', 'sing a song', 'chante une chanson')])]

DATA = '\n'.join([
 "var CONFETTI=['🎒','" + clock(8) + "','📖','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l28';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Ask and answer about your school day!';",
 '',
 '/* vocabulary: 15 times in Mimi\'s school day, full hours only (o\'clock). z = the part of the day (the sorting game) */',
 'var G=' + J(G) + ';',
 rows('A', A),
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 27 and 26 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lessons 24-27 (two questions each from Lessons 26 and 27) */',
 rows('W', W),
 '',
 '/* story */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain, in time order: "On a school day, I wake up at seven o\'clock, go to school at eight o\'clock, and read a story at nine o\'clock!" */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='things',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: each time belongs to one part of the day (the boxes show their hours) */',
 '''var SORT={zones:[{id:'morning',cls:'m',em:'☀️',name:'In the morning (7:00 to 11:00)',fr:'le matin (de 7 h à 11 h)'},{id:'noon',cls:'a',em:'NOON',name:'At noon (12:00)',fr:'à midi (12 h)'},{id:'afternoon',cls:'e',em:'🌤️',name:'In the afternoon (1:00 to 5:00)',fr:'l\\'après-midi (de 13 h à 17 h)'},{id:'evening',cls:'n',em:'🌆',name:'In the evening (6:00 to 9:00)',fr:'le soir (de 18 h à 21 h)'}],
 ok:function(it){return it.ok||[it.z];},
 right:function(it,ok){return '✅ Yes! '+it.s+' That is '+it.part+'.<span class="fr">Oui ! '+it.sfr+' C\\'est '+it.partfr+'.</span>';},
 wrong:function(it,z){return '🤔 Hmm… '+it.hint+' Try again!<span class="fr">'+it.hintfr+' Essaie encore !</span>';},
 doneMsg:'Now ask me about MY day: "When do you eat lunch?"<span class="fr">Maintenant, pose-moi des questions sur MA journée : « When do you eat lunch ? »</span>'};'''.replace('NOON', clock(12)),
 '',
 '/* critical thinking: intruder + one order */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: QU ("kw", quick) against K (kick) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("The quiet queen asks a quick question!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: every choice is a question AND its answer; box 3 is the stretch (…, and then I…) */',
 rows('SB', SB),
 '',
 '/* My English Book: line 3 must match line 1; line 2 is her own real time, to the closest hour */',
 rows('BOOK', BOOK),
])
