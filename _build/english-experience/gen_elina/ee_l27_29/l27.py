# Elina, Lesson 27: At the Zoo — Can it...? Yes, it can. / No, it can't.
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))
def cap(s): return s[0].upper() + s[1:]

C = dict(
FILE='Elina_Lesson27_AtTheZoo.html', N='27', title='At the Zoo', topic='At the Zoo',
s1_h='Mimi at the Zoo 🦓', s1_hfr='Mimi au zoo',
s1_bibi='Hi Elina! Today, I am at the zoo with my friend Dot. There are so many animals! I want to ask: Can it swim? Can it fly? But I don\'t know how to ask and answer in English. You are the expert! Can you help me?',
s1_bibifr='Salut Elina ! Aujourd\'hui, je suis au zoo avec mon amie Dot. Il y a tellement d\'animaux ! Je veux demander : est-ce qu\'il peut nager ? Est-ce qu\'il peut voler ? Mais je ne sais pas poser la question et répondre en anglais. C\'est toi l\'experte ! Tu peux m\'aider ?',
s1_goal='ask what an animal can do, and answer: "Can a penguin swim? Yes, it can."',
s1_goalfr='demander ce qu\'un animal peut faire, et répondre : « Est-ce qu\'un manchot peut nager ? Oui, il peut. »',
s1_pattern='"<b>Can</b> a penguin swim?" → "<b>Yes, it can.</b>" / "<b>No, it can\'t.</b>" To ask, <b>can</b> moves to the front. After can: no "to", no -s. This is Stage 2 ("I can ask and answer"): she asks the question AND gives the answer as a sentence. The <b>stretch sentence</b> on the Big talk slide makes the answer longer with <b>but</b>: "Can a penguin fly? No, it can\'t, <b>but it can</b> swim." The warm-up and the wheel bring back Lessons 25 and 26.',
s1_traps='"A penguin can swim?" with the voice going up (French word order) → <b>Can</b> a penguin swim?; "Do a penguin can swim?" → no "do" with can; "It cans swim" / "It can to swim" → <b>it can swim</b>; "Yes, he can" / "Yes, she can" for an animal (il / elle) → <b>it</b>; "can" and "can\'t" sound close: she must make the T heard (Sound spot); "a owl, a eagle, a otter" → <b>an</b> owl, <b>an</b> eagle, <b>an</b> otter. French note: the black-and-white bird is a <i>manchot</i>; children often say "pingouin". In English it is simply a <b>penguin</b>.',
s1_fact='a penguin is a bird, but it can\'t fly. Its wings work like flippers, so it "flies" under the water!',
s1_correct='"Yes! <i>Can</i> a zebra fly?"',
w2='🎂 How old are you?', w2fr='Tu as quel âge ?',
w3='🔎 Find the books near you! How many books did you find?', w3fr='Trouve les livres près de toi ! Tu as trouvé combien de livres ?',
w4='🦓 What animals can you see at the zoo?', w4fr='Quels animaux est-ce qu\'on peut voir au zoo ?',
s2_ask='"And you? How old are you?" · "How many books did you find?"',
s2_askfr='À toi : « Et toi ? Tu as quel âge ? » · « Tu as trouvé combien de livres ? »',
s2_tutor='Push for full sentences ("Seven." → "I am seven years old."). Questions 2 and 3 bring back the last two lessons: "How old are you? I am…" (Lesson 25) and "How many … did you find? I found…" (Lesson 26); she really finds and counts the books near her. If she did My English Book page 26, start by asking her to tell you her three sentences. Question 4 opens today\'s topic: note the animals she already knows. She must ask you at least one question back (answer "How old are you?" with a joke if you like: "I am one hundred!"). ⭐ for each full sentence.',
s3_lead='Six questions from Lessons 23 to 26. Listen to the question, then answer with a full sentence!',
s3_leadfr='Six questions des leçons 23 à 26. Écoute la question, puis réponds avec une phrase complète !',
s3_tutor='⚽ and 🧸 are riddles: "What is it? It is a…" (L25) · 🔎 and 🪑 "How many … did you find? I found…" (L26; she really looks and counts) · 🎒 "Where is…? It is in / behind…" (L24) · 🏃 "What are you doing? I am …ing." (L23; she stands up and moves). The wheel picks at random, so spin again when a question comes back. ⭐ for each full sentence; a second ⭐ when she asks YOU the same question.',
s4_h='🐱 Mimi\'s Day at the Zoo', s4_hfr='La journée de Mimi au zoo',
s4_tutor='Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). Point to the time tag: morning → morning → afternoon → afternoon → evening. In pictures 2, 3 and 4, stop after the question ("Can it fly?") and let her answer before the page does. Picture 5: Dot is a ladybug, so she can fly; Mimi is a cat, so she can\'t.',
s5_tutor='She says the full answer before you click ("It can swim very fast." / "Yes, it can."). Listen for <b>it</b> (not he / she) and for the T of <b>can\'t</b>. Last question has no wrong answer: it\'s her opinion with <b>because</b>.',
s6_kick='16 zoo animals',
s6_h='🖼️ What Can It Do?', s6_hfr='Qu\'est-ce qu\'il peut faire ?',
s6_lead='Tap a picture to hear it. Say the sentence: <b>"A penguin can swim."</b> Then ask me a question: <b>"Can a penguin fly?"</b>',
s6_leadfr='Touche une image pour l\'écouter. Dis la phrase : « A penguin can swim. » (Un manchot peut nager.) Puis pose-moi une question : « Can a penguin fly ? » (Est-ce qu\'un manchot peut voler ?)',
s6_tutor='Round 1: tap each card, she repeats the sentence (⭐ each) and mimes the action (swim, climb, run, jump, fly). After each card she asks you ONE question with another action ("Can a zebra fly?") and you answer "Yes, it can." or "No, it can\'t." Round 2: press <b>Hide the words</b>, point to a picture, she says it from the picture only. New animal words to listen for: otter 🦦, koala, panda, kangaroo, eagle 🦅, flamingo 🦩, swan 🦢. Watch <b>an</b> otter, <b>an</b> eagle, <b>an</b> owl.',
s7_model='A penguin can swim!', s7_modelfr='A penguin can swim !',
s7_tutor='Play 8–10 rounds. If she says "A ___ can ___." before the picture hides, press <b>She said it!</b> (adds a star). Make it harder: after the answer shows, she asks you a question about the same animal ("Can a kangaroo fly?").',
s8_h='🔗 The Zoo Star Chain', s8_hfr='La chaîne des stars du zoo',
s8_lead='The monkey is a zoo star: it can do so many things! Choose one thing at a time. Each time, say the <b>whole chain again</b> from the start and add one more. We finish with <b>"and"</b>!',
s8_leadfr='Le singe est une star du zoo : il peut faire plein de choses ! Choisis une chose à la fois. À chaque fois, redis <b>toute la chaîne</b> depuis le début et ajoute une chose. On termine avec « and » !',
STARTERS=[('A monkey can…', 'Un singe peut…'), ('… , … ,', 'une virgule entre chaque chose'), ('and…', 'et…')],
s8_tutor='It\'s a memory game: she chooses the next thing; you click what she says. The chain is one long sentence: "A monkey can climb a tree, jump, run, and eat a banana!" (after <b>can</b>: no "to", no -s). The commas appear on their own. When she\'s finished, press <b>Finish the chain</b>: <b>and</b> comes before the last action, and she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Goal: 5 things with no help. Then she is the teacher: she asks you three questions from her chain ("Can a monkey jump?") and you answer; give one wrong answer on purpose ("No, it can\'t.") so she corrects you. Then switch to <b>the penguin</b>: the same game.',
s9_kick='Can it fly? · Sort the animals',
s9_h='🗂️ Can It Fly?', s9_hfr='Est-ce qu\'il peut voler ?',
s9_lead='Look at the card. Ask the question: <b>"Can a zebra fly?"</b> Then answer with a sentence: <b>"Yes, it can."</b> or <b>"No, it can\'t."</b> Then I put it where you say. Think: some birds can\'t fly!',
s9_leadfr='Regarde la carte. Pose la question : « Can a zebra fly ? » (Est-ce qu\'un zèbre peut voler ?) Puis réponds avec une phrase : « Yes, it can. » ou « No, it can\'t. » Puis je la place où tu dis. Réfléchis : certains oiseaux ne peuvent pas voler !',
s9_tutor='This is her matching game: each animal goes in ONE box. No timer. She asks the question AND answers it before you click (⭐ for each). If the box doesn\'t work, the page explains why; she tries again. Six animals can fly (parrot, flamingo, eagle, owl, butterfly, swan); the penguin is the trap: it is a bird, but it can\'t fly. Zoo flamingos often stay on the ground, but flamingos are strong flyers. After each "No, it can\'t", ask "What can it do?" so she uses the long answer: "No, it can\'t, but it can run fast."',
s10_next='➡ Round 2: the zoo parade',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> with can\'t ("I can\'t swim with the crocodiles!" / "A fish can\'t walk!"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is a visit to the zoo, from first to last; round 2 goes from the shortest animal to the tallest. The page checks and explains. <b>Step 3:</b> she tells it ("First, I buy a ticket…" / "The penguin is the shortest… The elephant is tall, but the giraffe is the tallest!"). ⭐ for the reason and for each sentence.',
s11_fix='No! A zebra can\'t climb a tree!', s11_fixfr='Non ! Un zèbre ne peut pas grimper aux arbres !',
s11_e1='🐧', s11_t1='A penguin', s11_t1fr='Un manchot', s11_e2='☁️', s11_t2='can fly.', s11_t2fr='peut voler.',
s11_tutor='She reads it aloud and decides. Every TRUE sentence is a real fact: tigers and elephants are good swimmers, a big kangaroo can jump about eight meters, a giraffe can run about as fast as a car in town, a flamingo can stand (and sleep) on one leg, and an owl sees very well at night. She <b>fixes silly ones in a full sentence</b> with can\'t (⭐), then adds what the animal CAN do. Then swap: she makes up a silly "can" sentence about an animal and you fix it.',
s12_kick='the T in can\'t',
s12_h='🐜 Don\'t Forget the T: Can or Can\'t?', s12_hfr='N\'oublie pas le T : « can » ou « can\'t » ?',
s12_tongue='<b>Can</b> and <b>can\'t</b> sound almost the same! In <b>can\'t</b>, there is a little <b>T</b> at the end: tap your tongue behind your top teeth and stop. "Yes, it can." "No, it can\'t."',
s12_tonguefr='« Can » (peut) et « can\'t » (ne peut pas) se ressemblent beaucoup ! Dans « can\'t », il y a un petit T à la fin : tape ta langue derrière tes dents du haut et arrête-toi. « Yes, it can. » « No, it can\'t. »',
s12_lead='Listen. Which one did you hear: the word <b>with the T</b> or the word with no T? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec le T ou le mot sans T ? Puis dis les deux !',
PAIRS=[('ft_cant', 'can\'t', 'ft_can', 'can'), ('ft_ant', 'ant', 'ft_an', 'an'), ('ft_tent', 'tent', 'ft_ten', 'ten'), ('ft_went', 'went', 'ft_when', 'when')],
s12_tw='An ant can\'t paint a tent, but it can count to ten! 🐜⛺',
s12_twfr='Une fourmi ne peut pas peindre une tente, mais elle peut compter jusqu\'à dix !',
s12_tutor='In fast English the T of "can\'t" is very short, and French ears often miss it, so "can" and "can\'t" get mixed up. The purple word in each pair ends with T. Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: if her "can\'t" sounds like "can", "guess" the wrong one so she hears why it matters. Finish with the twister: slow, normal, fast. T words to listen for: ant, can\'t, paint, tent, count.',
s13_model='I think it\'s a penguin! A penguin can swim!', s13_e='🐧',
s13_tutor='Click squares one by one until she guesses with a full sentence. Then press <b>She got it!</b> (points = squares still covering; stars added). Follow-up each round: she asks you one question about the animal ("Can a penguin climb a tree?") and you answer; then you ask her one.',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>, and today the reason can use can: "I\'d rather be a parrot because a parrot can fly!" Model one first. After each answer she asks you the same question. ⭐ for each "because" sentence.',
s15_kick='Ask and answer',
s15_h='🎤 Be Mimi\'s Zoo Guide!', s15_hfr='Sois la guide de Mimi au zoo !',
s15_lead='Choose one for each card. I tap it. Then say all four with no stopping: you ask the question AND you answer! Card 3 is the <b>long answer</b>: <b>"Can a penguin fly? No, it can\'t, but it can swim."</b>',
s15_leadfr='Choisis une réponse pour chaque carte. Je la touche. Puis dis les quatre sans t\'arrêter : tu poses la question ET tu réponds ! La carte 3, c\'est la <b>longue réponse</b> : « Can a penguin fly ? No, it can\'t, but it can swim. » (Est-ce qu\'un manchot peut voler ? Non, il ne peut pas, mais il peut nager.)',
v3e='🐘', v3='Big elephant voice', v3fr='grosse voix d\'éléphant',
v4e='🐧', v4='Tiny penguin voice', v4fr='petite voix de manchot',
s15_tutor='This is the goal of the lesson: a question and a full-sentence answer, both from her. Cards 1 and 2 are the short answers ("Yes, it can." / "No, it can\'t."). <b>Card 3 is today\'s stretch sentence</b>: the answer grows with <b>but it can</b> ("Can a zebra climb a tree? No, it can\'t, but it can run fast."). Then do it for real with nothing on the screen: she asks you a "Can a…?" question about any animal, you answer; you ask her one, and she gives the long answer. Do it 2–3 times in different voices. ⭐ per sentence.',
s16_h='✍️ My Favorite Zoo Animal', s16_hfr='Mon animal préféré du zoo',
s16_lead='Say your three sentences. I tap your choice and it goes in your book! Think: the three sentences must be <b>true</b> for your animal!',
s16_leadfr='Dis tes trois phrases. Je touche ton choix et il va dans ton livre ! Réfléchis : les trois phrases doivent être <b>vraies</b> pour ton animal !',
s16_tutor='She says each sentence; you tap the matching choice. Line 1 (the animal) decides lines 2 and 3: they must be true for that animal. That is the logic check. Safe pairs: penguin → can swim / can\'t fly or can\'t climb a tree; monkey → can climb a tree / can\'t fly; parrot → can fly / can\'t ride a bike or can\'t read a book (a parrot CAN fly, and it can climb with its beak and feet); kangaroo → can jump very far / can\'t fly; giraffe → can run fast / can\'t fly or can\'t climb a tree. Then she reads the whole page aloud once (⭐ ×3). It saves in this browser, and next lesson\'s warm-up can start with these three sentences.',
s17_bibi='Thank you, Elina! Now I can ask and answer at the zoo: Can a penguin fly? No, it can\'t, but it can swim! And me? Can I fly? No, I can\'t. But I can purr, and I can nap all day. Can a penguin do that? Next time, come to school with me! 😂',
s17_bibifr='Merci, Elina ! Maintenant, je sais poser des questions et répondre au zoo : est-ce qu\'un manchot peut voler ? Non, il ne peut pas, mais il peut nager ! Et moi ? Est-ce que je peux voler ? Non, je ne peux pas. Mais je peux ronronner, et je peux faire la sieste toute la journée. Est-ce qu\'un manchot peut faire ça ? La prochaine fois, viens à l\'école avec moi ! 😂',
c1='I can ask what an animal can do: "Can a monkey climb a tree?"', c1fr='Je peux demander ce qu\'un animal peut faire : « Can a monkey climb a tree ? »',
c2='I can answer with a sentence: "Yes, it can." / "No, it can\'t."', c2fr='Je peux répondre avec une phrase : « Yes, it can. » / « No, it can\'t. »',
c3='I can say the long answer: "No, it can\'t, but it can swim."', c3fr='Je peux dire la longue réponse : « No, it can\'t, but it can swim. »',
c4='I can say the T in can\'t: can, can\'t.', c4fr='Je peux prononcer le T de « can\'t » : can, can\'t.',
s17_hw='Mini homework (tell her mom in French): Elina plays "zoo quiz" with the family in English. She asks three questions ("Can a penguin fly?") and the family answers "Yes, it can." or "No, it can\'t." Then the family asks her one, and she gives the long answer: "No, it can\'t, but it can swim."',
)

# ---------------------------------------------------------------- data
# vocabulary: 16 zoo animals; each has one thing it is known for (all true), and each one can fly or can't
VERB = {'swim': ('swim', 'nager'), 'climb': ('climb a tree', 'grimper aux arbres'), 'run': ('run fast', 'courir vite'), 'jump': ('jump very far', 'sauter très loin'), 'fly': ('fly', 'voler')}
RAW = [
 # key, emoji, English (with article), French (with article), il/elle, verb, group, special "why" (EN, FR) for a wrong box
 ('penguin', '🐧', 'a penguin', 'un manchot', 'il', 'swim', 'swim', ('A penguin is a bird, but it can\'t fly. Its wings are for swimming!', 'Le manchot est un oiseau, mais il ne peut pas voler. Ses ailes lui servent à nager !')),
 ('crocodile', '🐊', 'a crocodile', 'un crocodile', 'il', 'swim', 'swim', None),
 ('otter', '🦦', 'an otter', 'une loutre', 'elle', 'swim', 'swim', None),
 ('monkey', '🐒', 'a monkey', 'un singe', 'il', 'climb', 'climb', None),
 ('koala', '🐨', 'a koala', 'un koala', 'il', 'climb', 'climb', None),
 ('panda', '🐼', 'a panda', 'un panda', 'il', 'climb', 'climb', None),
 ('giraffe', '🦒', 'a giraffe', 'une girafe', 'elle', 'run', 'run', None),
 ('zebra', '🦓', 'a zebra', 'un zèbre', 'il', 'run', 'run', None),
 ('tiger', '🐅', 'a tiger', 'un tigre', 'il', 'run', 'run', None),
 ('kangaroo', '🦘', 'a kangaroo', 'un kangourou', 'il', 'jump', 'run', None),
 ('parrot', '🦜', 'a parrot', 'un perroquet', 'il', 'fly', 'fly', ('A parrot is a bird with strong wings. It can fly from tree to tree!', 'Un perroquet est un oiseau aux ailes solides. Il peut voler d\'arbre en arbre !')),
 ('flamingo', '🦩', 'a flamingo', 'un flamant rose', 'il', 'fly', 'fly', ('A flamingo is a big pink bird. It can fly very far!', 'Un flamant rose est un grand oiseau rose. Il peut voler très loin !')),
 ('eagle', '🦅', 'an eagle', 'un aigle', 'il', 'fly', 'fly', ('An eagle can fly very high in the sky!', 'Un aigle peut voler très haut dans le ciel !')),
 ('owl', '🦉', 'an owl', 'une chouette', 'elle', 'fly', 'fly', ('An owl can fly at night, with almost no noise!', 'Une chouette peut voler la nuit, presque sans bruit !')),
 ('butterfly', '🦋', 'a butterfly', 'un papillon', 'il', 'fly', 'fly', ('A butterfly has four wings. It can fly from flower to flower!', 'Un papillon a quatre ailes. Il peut voler de fleur en fleur !')),
 ('swan', '🦢', 'a swan', 'un cygne', 'il', 'fly', 'fly', ('A swan can swim, and it can fly, too. It has big white wings!', 'Un cygne peut nager, et il peut voler aussi. Il a de grandes ailes blanches !')),
]
A = []
for k, e, w, fr, pro, v, z, why in RAW:
    ven, vfr = VERB[v]
    if why is None:
        why = ('%s has no wings. It can\'t fly, but it can %s!' % (cap(w), ven), '%s n\'a pas d\'ailes. %s ne peut pas voler, mais %s peut %s !' % (cap(fr), cap(pro), pro, vfr))
    A.append(dict(k='a_' + k, e=e, w=w, fr=fr, s='%s can %s.' % (cap(w), ven), sfr='%s peut %s.' % (cap(fr), vfr), z=z, fly=(v == 'fly'), v=ven, vfr=vfr, pro=pro, why=why[0], whyfr=why[1]))

G = [dict(z='swim', em='🌊', name='It can swim', fr='il peut nager'), dict(z='climb', em='🌳', name='It can climb a tree', fr='il peut grimper aux arbres'),
     dict(z='run', em='🏃', name='It can run fast or jump very far', fr='il peut courir vite ou sauter très loin'), dict(z='fly', em='☁️', name='It can fly', fr='il peut voler')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm a little tired because…", "Je suis un peu fatiguée parce que…"]]],
 w2=['How old are you?', [["I am … years old.", "J'ai … ans."], ["I am …, and my friend is …", "J'ai … ans, et mon ami a … ans."], ["And you? How old are you?", "Et toi ? Tu as quel âge ?"]]],
 w3=['Find the books near you! How many books did you find?', [["I found … books.", "J'ai trouvé … livres."], ["I found one book.", "J'ai trouvé un livre."], ["I found … books and … pencils.", "J'ai trouvé … livres et … crayons."]]],
 w4=['What animals can you see at the zoo?', [["At the zoo, I can see a … and a …", "Au zoo, je peux voir un(e) … et un(e) …"], ["I can see a lion and a monkey.", "Je peux voir un lion et un singe."], ["I like …, but I don't like …", "J'aime les …, mais je n'aime pas les …"]]])

W = [
 ["⚽", "It is round. You can kick it. What is it?", "C'est rond. On peut taper dedans avec le pied. Qu'est-ce que c'est ?", "It is a ball.", "C'est un ballon de foot."],
 ["🧸", "It is soft and brown. It is on your bed. What is it?", "C'est doux et marron. C'est sur ton lit. Qu'est-ce que c'est ?", "It is a teddy bear.", "C'est un ours en peluche."],
 ["🔎", "Find the pencils near you! How many pencils did you find?", "Trouve les crayons près de toi ! Tu as trouvé combien de crayons ?", "I found … pencils.", "J'ai trouvé … crayons."],
 ["🪑", "Look for chairs in your room! How many chairs did you find?", "Cherche les chaises dans ta chambre ! Tu as trouvé combien de chaises ?", "I found … chairs.", "J'ai trouvé … chaises."],
 ["🎒", "Where is your school bag right now?", "Où est ton cartable en ce moment ?", "It is in … / It is behind …", "Il est dans … / Il est derrière …"],
 ["🏃", "Stand up and move! What are you doing?", "Lève-toi et bouge ! Qu'est-ce que tu fais ?", "I am jumping. / I am dancing.", "Je saute. / Je danse."]]

S = [
 ['s1', 'day', '☀️ morning · le matin', '🎟️', "This morning, I go to the zoo with my friend Dot. I have so many questions!", "Ce matin, je vais au zoo avec mon amie Dot. J'ai tellement de questions !"],
 ['s2', 'day', '☀️ morning · le matin', '🐧', "Look, a penguin! Can it fly? No, it can't. But it can swim very fast!", "Regarde, un manchot ! Est-ce qu'il peut voler ? Non, il ne peut pas. Mais il peut nager très vite !"],
 ['s3', 'day', '🌤️ afternoon · l\'après-midi', '🐒', "Look, a monkey! Can it climb a tree? Yes, it can. It can jump, too!", "Regarde, un singe ! Est-ce qu'il peut grimper aux arbres ? Oui, il peut. Il peut sauter aussi !"],
 ['s4', 'day', '🌤️ afternoon · l\'après-midi', '🦜', "Look, a parrot! Can it fly? Yes, it can. And it can say hello!", "Regarde, un perroquet ! Est-ce qu'il peut voler ? Oui, il peut. Et il peut dire bonjour !"],
 ['s5', 'dusk', '🌆 evening · le soir', '🐞', "In the evening, the zoo closes. Dot can fly home, but I can't fly. I walk! Elina, what can the other animals do?", "Le soir, le zoo ferme. Dot peut rentrer en volant, mais moi, je ne peux pas voler. Je marche ! Elina, qu'est-ce que les autres animaux peuvent faire ?"]]

Q = [
 ['q1', 'What can the penguin do?', "Qu'est-ce que le manchot peut faire ?", [
  ['☁️ It can fly.', 'Il peut voler.', 0, "Not quite: a penguin is a bird, but it can't fly. It can swim very fast!", "Pas tout à fait : le manchot est un oiseau, mais il ne peut pas voler. Il peut nager très vite !"],
  ['🌊 It can swim very fast.', 'Il peut nager très vite.', 1, 'Yes! "It can swim very fast." But it can\'t fly!', "Oui ! « Il peut nager très vite. » Mais il ne peut pas voler !"],
  ['🌳 It can climb a tree.', 'Il peut grimper aux arbres.', 0, "Not quite: the monkey can climb a tree. The penguin can swim very fast!", "Pas tout à fait : c'est le singe qui peut grimper aux arbres. Le manchot peut nager très vite !"]]],
 ['q2', 'Can the monkey climb a tree?', "Est-ce que le singe peut grimper aux arbres ?", [
  ["❌ No, it can't.", 'Non, il ne peut pas.', 0, 'Hmm, look again at picture 3: the monkey can climb a tree. Say: "Yes, it can."', "Hmm, regarde encore l'image 3 : le singe peut grimper aux arbres. Dis : « Yes, it can. »"],
  ['✅ Yes, it can.', 'Oui, il peut.', 1, 'Yes! "Yes, it can." And it can jump, too!', "Oui ! « Yes, it can. » Et il peut sauter aussi !"]]],
 ['q3', 'In the evening, who can fly home?', "Le soir, qui peut rentrer en volant ?", [
  ['🐱 Mimi', 'Mimi', 0, "Not quite: Mimi is a cat. She can't fly! She walks home. Dot can fly.", "Pas tout à fait : Mimi est un chat. Elle ne peut pas voler ! Elle rentre à pied. C'est Dot qui peut voler."],
  ['🐧 The penguin', 'le manchot', 0, "Not quite: a penguin can't fly. Dot the ladybug can fly home!", "Pas tout à fait : un manchot ne peut pas voler. C'est Dot la coccinelle qui peut rentrer en volant !"],
  ['🐞 Dot', 'Dot', 1, "Yes! Dot is a ladybug. She can fly home!", "Oui ! Dot est une coccinelle. Elle peut rentrer en volant !"]]],
 ['q4', 'Which animal do YOU want to see at the zoo? Why?', "Et TOI, quel animal est-ce que tu veux voir au zoo ? Pourquoi ?", [
  ['🐧 The penguin, because…', 'le manchot, parce que…', 1, 'Tell me why! "I want to see the penguin because it can swim very fast."', "Dis-moi pourquoi ! « Je veux voir le manchot parce qu'il peut nager très vite. »"],
  ['🐒 The monkey, because…', 'le singe, parce que…', 1, 'Tell me why! "I want to see the monkey because it can climb and jump."', "Dis-moi pourquoi ! « Je veux voir le singe parce qu'il peut grimper et sauter. »"],
  ['🦜 The parrot, because…', 'le perroquet, parce que…', 1, 'Tell me why! "I want to see the parrot because it can say hello."', "Dis-moi pourquoi ! « Je veux voir le perroquet parce qu'il peut dire bonjour. »"]]]]

def P(k, e, w, fr): return dict(k=k, e=e, w=w, fr=fr, c=w)
CHAIN = [
 dict(id='monkey', em='🐒', name='the monkey', namefr='le singe', frame='A monkey can', fr='Un singe peut', pool=[
  P('cm_climb', '🌳', 'climb a tree', 'grimper aux arbres'), P('cm_jump', '🤸', 'jump', 'sauter'), P('cm_run', '🏃', 'run', 'courir'),
  P('cm_banana', '🍌', 'eat a banana', 'manger une banane'), P('cm_play', '🎈', 'play with its friends', 'jouer avec ses amis'), P('cm_sleep', '😴', 'sleep in a tree', 'dormir dans un arbre')]),
 dict(id='penguin', em='🐧', name='the penguin', namefr='le manchot', frame='A penguin can', fr='Un manchot peut', pool=[
  P('cp_swim', '🌊', 'swim very fast', 'nager très vite'), P('cp_fish', '🐟', 'catch fish', 'attraper des poissons'), P('cp_walk', '🧊', 'walk on the ice', 'marcher sur la glace'),
  P('cp_slide', '🛷', 'slide on its tummy', 'glisser sur le ventre'), P('cp_jump', '💦', 'jump out of the water', 'sauter hors de l\'eau')])]
CON = [['', '', ''], ['', '', ''], ['', '', ''], ['', '', ''], ['c_and', 'and', 'et']]

def FC(k, e, w, fr): return dict(k=k, e=e, w=w, fr=fr, s=w)
NB = dict(nextBtn='➡ Round 2: the zoo parade', back='⬅ Back to round 1: my day at the zoo')
FIX = [
 dict(cards=[FC('f_ticket', '🎟️', 'buy a ticket', 'acheter un billet'), FC('f_in', '🚪', 'go into the zoo', 'entrer dans le zoo'), FC('f_see', '🐧', 'see the animals', 'voir les animaux'), FC('f_home', '🏠', 'go home', 'rentrer à la maison'), FC('f_croc', '🐊', 'swim with the crocodiles', 'nager avec les crocodiles')],
  intruder='f_croc', order=['f_ticket', 'f_in', 'f_see', 'f_home'], labels=[['First', 'd\'abord'], ['Then', 'ensuite'], ['Next', 'après'], ['Finally', 'enfin']],
  intro='What can I do at the zoo? My cards are mixed up, and there is one thing I <b>can\'t</b> do at the zoo. Which one? Why?', introfr='Qu\'est-ce que je peux faire au zoo ? Mes cartes sont mélangées, et il y a une chose que je ne peux <b>pas</b> faire au zoo. Laquelle ? Pourquoi ?',
  why='I can\'t swim with the crocodiles! It is too dangerous.', whyfr='Je ne peux pas nager avec les crocodiles ! C\'est trop dangereux.',
  belongs='is something I can do at the zoo.', belongsfr='est une chose que je peux faire au zoo.',
  hint='Think: you buy a ticket first, and then you can go in. And what do you do at the very end of the day?', hintfr='Réfléchis : on achète d\'abord un billet, et ensuite on peut entrer. Et qu\'est-ce qu\'on fait tout à la fin de la journée ?',
  done='What a great day! Now tell it: "First, I buy a ticket. Then I go into the zoo. Next, I see the animals. Finally, I go home."', donefr='Quelle belle journée ! Maintenant, raconte : « D\'abord, j\'achète un billet. Ensuite, j\'entre dans le zoo. Après, je vois les animaux. Enfin, je rentre à la maison. »', **NB),
 dict(cards=[FC('f_penguin', '🐧', 'a penguin', 'un manchot'), FC('f_zebra', '🦓', 'a zebra', 'un zèbre'), FC('f_elephant', '🐘', 'an elephant', 'un éléphant'), FC('f_giraffe', '🦒', 'a giraffe', 'une girafe'), FC('f_fish', '🐟', 'a fish', 'un poisson')],
  intruder='f_fish', order=['f_penguin', 'f_zebra', 'f_elephant', 'f_giraffe'], labels=[['Shortest', 'le plus petit'], ['Short', 'petit'], ['Tall', 'grand'], ['Tallest', 'le plus grand']],
  intro='The animals walk in a zoo parade, from the shortest to the tallest! But one animal <b>can\'t</b> walk at all. Which one? Why?', introfr='Les animaux marchent dans le défilé du zoo, du plus petit au plus grand ! Mais un animal ne peut <b>pas</b> marcher du tout. Lequel ? Pourquoi ?',
  why='A fish can\'t walk! It has no legs. It can swim.', whyfr='Un poisson ne peut pas marcher ! Il n\'a pas de pattes. Il peut nager.',
  belongs='can walk.', belongsfr='peut marcher.',
  hint='Think: a penguin is short, like a small child. A zebra is like a small horse. An elephant is very tall, but one animal has a very, very long neck!', hintfr='Réfléchis : un manchot est petit, comme un petit enfant. Un zèbre est comme un petit cheval. Un éléphant est très grand, mais un animal a un très, très long cou !',
  done='What a parade! Now tell it: "The penguin is the shortest. Then comes the zebra. The elephant is tall, but the giraffe is the tallest!"', donefr='Quel défilé ! Maintenant, raconte : « Le manchot est le plus petit. Ensuite vient le zèbre. L\'éléphant est grand, mais la girafe est la plus grande ! »', **NB)]

TS = [
 ['🐧', 'A penguin', 'Un manchot', '🌊', 'can swim under the water.', 'peut nager sous l\'eau.', True, 'A penguin can\'t fly, but it is a great swimmer.', 'Un manchot ne peut pas voler, mais c\'est un très bon nageur.'],
 ['🦓', 'A zebra', 'Un zèbre', '🌳', 'can climb a tree.', 'peut grimper aux arbres.', False, 'A zebra can\'t climb a tree. It can run fast!', 'Un zèbre ne peut pas grimper aux arbres. Il peut courir vite !'],
 ['🐅', 'A tiger', 'Un tigre', '🌊', 'can swim.', 'peut nager.', True, 'Tigers like water. They are very good swimmers.', 'Les tigres aiment l\'eau. Ce sont de très bons nageurs.'],
 ['🐧', 'A penguin', 'Un manchot', '☁️', 'can fly.', 'peut voler.', False, 'A penguin is a bird, but it can\'t fly. It can swim!', 'Le manchot est un oiseau, mais il ne peut pas voler. Il peut nager !'],
 ['🦘', 'A kangaroo', 'Un kangourou', '↗️', 'can jump very far.', 'peut sauter très loin.', True, 'A big kangaroo can jump about eight meters in one jump!', 'Un grand kangourou peut sauter environ huit mètres en un seul bond !'],
 ['🐊', 'A crocodile', 'Un crocodile', '☁️', 'can fly.', 'peut voler.', False, 'A crocodile has no wings. It can\'t fly, but it can swim!', 'Un crocodile n\'a pas d\'ailes. Il ne peut pas voler, mais il peut nager !'],
 ['🦒', 'A giraffe', 'Une girafe', '🏃', 'can run fast.', 'peut courir vite.', True, 'A giraffe has very long legs. It can run about as fast as a car in town.', 'Une girafe a de très longues pattes. Elle peut courir à peu près aussi vite qu\'une voiture en ville.'],
 ['🦒', 'A giraffe', 'Une girafe', '🚲', 'can ride a bike.', 'peut faire du vélo.', False, 'A giraffe can\'t ride a bike! It can walk and run.', 'Une girafe ne peut pas faire de vélo ! Elle peut marcher et courir.'],
 ['🐘', 'An elephant', 'Un éléphant', '🌊', 'can swim.', 'peut nager.', True, 'Elephants are good swimmers. The trunk can stay out of the water to breathe!', 'Les éléphants sont de bons nageurs. La trompe peut rester hors de l\'eau pour respirer !'],
 ['🐼', 'A panda', 'Un panda', '🪁', 'can fly a kite.', 'peut faire voler un cerf-volant.', False, 'A panda can\'t fly a kite! It can climb a tree.', 'Un panda ne peut pas faire voler un cerf-volant ! Il peut grimper aux arbres.'],
 ['🦩', 'A flamingo', 'Un flamant rose', '🦵', 'can stand on one leg.', 'peut se tenir sur une patte.', True, 'A flamingo can even sleep on one leg!', 'Un flamant rose peut même dormir sur une patte !'],
 ['🐒', 'A monkey', 'Un singe', '🇫🇷', 'can speak French.', 'peut parler français.', False, 'A monkey can\'t speak French! It can climb and jump.', 'Un singe ne peut pas parler français ! Il peut grimper et sauter.'],
 ['🦉', 'An owl', 'Une chouette', '🌙', 'can see at night.', 'peut voir la nuit.', True, 'An owl has big eyes. It can see very well at night.', 'Une chouette a de grands yeux. Elle peut très bien voir la nuit.']]

SND = dict(ft_cant="can't", ft_can='can', ft_ant='ant', ft_an='an', ft_tent='tent', ft_ten='ten', ft_went='went', ft_when='when')

WY = [
 ['wy1', 'Would you rather be a penguin or a parrot?', 'Tu préfères être un manchot ou un perroquet ?', ['🐧', 'a penguin', 'un manchot'], ['🦜', 'a parrot', 'un perroquet']],
 ['wy2', 'Would you rather swim like an otter or fly like an eagle?', 'Tu préfères nager comme une loutre ou voler comme un aigle ?', ['🦦', 'swim like an otter', 'nager comme une loutre'], ['🦅', 'fly like an eagle', 'voler comme un aigle']],
 ['wy3', 'Would you rather have a long neck like a giraffe or big ears like an elephant?', 'Tu préfères avoir un long cou comme une girafe ou de grandes oreilles comme un éléphant ?', ['🦒', 'a long neck like a giraffe', 'un long cou comme une girafe'], ['🐘', 'big ears like an elephant', 'de grandes oreilles comme un éléphant']],
 ['wy4', 'Would you rather jump like a kangaroo or climb like a monkey?', 'Tu préfères sauter comme un kangourou ou grimper comme un singe ?', ['🦘', 'jump like a kangaroo', 'sauter comme un kangourou'], ['🐒', 'climb like a monkey', 'grimper comme un singe']],
 ['wy5', 'Would you rather give fish to the penguins or wash an elephant?', 'Tu préfères donner du poisson aux manchots ou laver un éléphant ?', ['🐟', 'give fish to the penguins', 'donner du poisson aux manchots'], ['🧽', 'wash an elephant', 'laver un éléphant']],
 ['wy6', 'Would you rather go to the zoo with Mimi or with your family?', 'Tu préfères aller au zoo avec Mimi ou avec ta famille ?', ['🐱', 'with Mimi', 'avec Mimi'], ['👨‍👩‍👧', 'with my family', 'avec ma famille']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
SB = [
 dict(em='✅', lab='Can it…? Yes, it can.', fr='Est-ce qu\'il peut… ? Oui, il peut.', opts=[
  O('🐒', 'monkey · climb', 'singe · grimper', 'Can a monkey climb a tree? Yes, it can.', 'Est-ce qu\'un singe peut grimper aux arbres ? Oui, il peut.'),
  O('🦜', 'parrot · fly', 'perroquet · voler', 'Can a parrot fly? Yes, it can.', 'Est-ce qu\'un perroquet peut voler ? Oui, il peut.'),
  O('🦦', 'otter · swim', 'loutre · nager', 'Can an otter swim? Yes, it can.', 'Est-ce qu\'une loutre peut nager ? Oui, elle peut.'),
  O('🦘', 'kangaroo · jump', 'kangourou · sauter', 'Can a kangaroo jump very far? Yes, it can.', 'Est-ce qu\'un kangourou peut sauter très loin ? Oui, il peut.'),
  O('🐅', 'tiger · run', 'tigre · courir', 'Can a tiger run fast? Yes, it can.', 'Est-ce qu\'un tigre peut courir vite ? Oui, il peut.')]),
 dict(em='❌', lab='Can it…? No, it can\'t.', fr='Est-ce qu\'il peut… ? Non, il ne peut pas.', opts=[
  O('🦓', 'zebra · fly', 'zèbre · voler', 'Can a zebra fly? No, it can\'t.', 'Est-ce qu\'un zèbre peut voler ? Non, il ne peut pas.'),
  O('🦒', 'giraffe · climb', 'girafe · grimper', 'Can a giraffe climb a tree? No, it can\'t.', 'Est-ce qu\'une girafe peut grimper aux arbres ? Non, elle ne peut pas.'),
  O('🐧', 'penguin · fly', 'manchot · voler', 'Can a penguin fly? No, it can\'t.', 'Est-ce qu\'un manchot peut voler ? Non, il ne peut pas.'),
  O('🐘', 'elephant · jump', 'éléphant · sauter', 'Can an elephant jump? No, it can\'t.', 'Est-ce qu\'un éléphant peut sauter ? Non, il ne peut pas.')]),
 dict(em='🌟', lab='The long answer: No, it can\'t, but it can…', fr='La longue réponse : Non, il ne peut pas, mais il peut…', opts=[
  O('🐧', 'penguin: fly? swim!', 'manchot : voler ? nager !', 'Can a penguin fly? No, it can\'t, but it can swim.', 'Est-ce qu\'un manchot peut voler ? Non, il ne peut pas, mais il peut nager.'),
  O('🦓', 'zebra: climb? run!', 'zèbre : grimper ? courir !', 'Can a zebra climb a tree? No, it can\'t, but it can run fast.', 'Est-ce qu\'un zèbre peut grimper aux arbres ? Non, il ne peut pas, mais il peut courir vite.'),
  O('🦘', 'kangaroo: fly? jump!', 'kangourou : voler ? sauter !', 'Can a kangaroo fly? No, it can\'t, but it can jump very far.', 'Est-ce qu\'un kangourou peut voler ? Non, il ne peut pas, mais il peut sauter très loin.'),
  O('🐘', 'elephant: jump? swim!', 'éléphant : sauter ? nager !', 'Can an elephant jump? No, it can\'t, but it can swim.', 'Est-ce qu\'un éléphant peut sauter ? Non, il ne peut pas, mais il peut nager.')]),
 dict(em='⭐', lab='My favorite zoo animal is…', fr='Mon animal préféré du zoo, c\'est…', opts=[
  O('🐧', 'the penguin', 'le manchot', 'My favorite zoo animal is the penguin because it can swim.', 'Mon animal préféré du zoo, c\'est le manchot parce qu\'il peut nager.'),
  O('🐒', 'the monkey', 'le singe', 'My favorite zoo animal is the monkey because it can climb a tree.', 'Mon animal préféré du zoo, c\'est le singe parce qu\'il peut grimper aux arbres.'),
  O('🦜', 'the parrot', 'le perroquet', 'My favorite zoo animal is the parrot because it can fly.', 'Mon animal préféré du zoo, c\'est le perroquet parce qu\'il peut voler.'),
  O('🦘', 'the kangaroo', 'le kangourou', 'My favorite zoo animal is the kangaroo because it can jump very far.', 'Mon animal préféré du zoo, c\'est le kangourou parce qu\'il peut sauter très loin.'),
  O('🦒', 'the giraffe', 'la girafe', 'My favorite zoo animal is the giraffe because it can run fast.', 'Mon animal préféré du zoo, c\'est la girafe parce qu\'elle peut courir vite.'),
  O('🐼', 'the panda', 'le panda', 'My favorite zoo animal is the panda because it can climb a tree.', 'Mon animal préféré du zoo, c\'est le panda parce qu\'il peut grimper aux arbres.')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
def BS(e, s, fr): return dict(e=e, w=s, fr=fr, said=s)
BOOK = [
 dict(id='b1', lbl='⭐ My favorite zoo animal is', say='My favorite zoo animal is', lblfr='Mon animal préféré du zoo, c\'est…', opts=[B('🐧', 'the penguin', 'le manchot'), B('🐒', 'the monkey', 'le singe'), B('🦜', 'the parrot', 'le perroquet'), B('🦘', 'the kangaroo', 'le kangourou'), B('🦒', 'the giraffe', 'la girafe')]),
 dict(id='b2', lbl='✅ What can it do?', say='', lblfr='Qu\'est-ce qu\'il peut faire ?', opts=[BS('🌊', 'It can swim.', 'Il peut nager.'), BS('🌳', 'It can climb a tree.', 'Il peut grimper aux arbres.'), BS('☁️', 'It can fly.', 'Il peut voler.'), BS('↗️', 'It can jump very far.', 'Il peut sauter très loin.'), BS('🏃', 'It can run fast.', 'Il peut courir vite.')]),
 dict(id='b3', lbl='❌ What can\'t it do?', say='', lblfr='Qu\'est-ce qu\'il ne peut pas faire ?', opts=[BS('☁️', 'It can\'t fly.', 'Il ne peut pas voler.'), BS('🌳', 'It can\'t climb a tree.', 'Il ne peut pas grimper aux arbres.'), BS('🚲', 'It can\'t ride a bike.', 'Il ne peut pas faire de vélo.'), BS('📕', 'It can\'t read a book.', 'Il ne peut pas lire un livre.')])]

DATA = '\n'.join([
 "var CONFETTI=['🐧','🦒','🦜','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l27';",
 "var PRAISE='Champion of the day! Great job, Elina!';",
 "var VOICE_TOAST='Ask and answer like a zoo guide!';",
 '',
 '/* vocabulary: 16 zoo animals. s = one true thing the animal can do; fly = can it fly (the sorting game) */',
 'var G=' + J(G) + ';',
 rows('A', A),
 'function cap(s){return s.charAt(0).toUpperCase()+s.slice(1);}',
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 25 and 26 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lessons 23-26 (two questions each from Lessons 25 and 26) */',
 rows('W', W),
 '',
 '/* story */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain: "A monkey can climb a tree, jump, run, and eat a banana!" then the penguin */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='things',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: can it fly? Each animal has one true answer. */',
 '''var SORT={zones:[{id:'yes',cls:'a',em:'✅',name:'Yes, it can fly!',fr:'Oui, il peut voler !'},{id:'no',cls:'e',em:'❌',name:'No, it can\\'t fly!',fr:'Non, il ne peut pas voler !'}],
 ok:function(it){return [it.fly?'yes':'no'];},
 right:function(it,ok){return it.fly?'✅ Yes, it can! '+cap(it.w)+' can fly.<span class="fr">Oui ! '+cap(it.fr)+' peut voler.</span>':'✅ Right! '+cap(it.w)+' can\\'t fly, but it can '+it.v+'.<span class="fr">C\\'est ça ! '+cap(it.fr)+' ne peut pas voler, mais '+it.pro+' peut '+it.vfr+'.</span>';},
 wrong:function(it,z){return '🤔 Hmm… '+it.why+' Try again!<span class="fr">'+it.whyfr+' Essaie encore !</span>';},
 doneMsg:'Now you are the teacher! Ask me three questions: "Can a … …?"<span class="fr">Maintenant, c\\'est toi la maîtresse ! Pose-moi trois questions : « Can a … … ? »</span>'};''',
 '',
 '/* critical thinking: intruder + one order */',
 rows('FIX', FIX),
 '',
 '/* true or silly: every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: the final T (can\'t) against no T (can) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("An ant can't paint a tent, but it can count to ten!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk: every choice is a question AND its answer; box 3 is the stretch (No, it can\'t, but it can…) */',
 rows('SB', SB),
 '',
 '/* My English Book: line 1 (the animal) decides which lines 2 and 3 are true */',
 rows('BOOK', BOOK),
])
