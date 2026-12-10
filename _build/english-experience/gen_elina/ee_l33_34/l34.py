# Elina, Lesson 34: All About Me Show — her own short presentation. LAST lesson of the course (completion certificate).
# Nothing about Elina herself is known to the page except her first name: no age, no family, no pet, no town is ever
# written for her. Every "show card" is a QUESTION from Mimi (read by the browser voice) and a sentence STARTER
# (shown on the card) that she finishes with her own true answer; elsewhere she taps choices. Mimi's own show
# (the story) is the model, and everything Mimi says about herself is already in earlier lessons
# (three years old: L25; house with a garden; teddy bear: L21; Dot the ladybug can fly: L17, L27; fish, milk, no water: L17).
import json
def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))

CERT = '''
  <div class="cert">
    <div class="ttl">Certificate · Certificat</div>
    <div class="nm">Elina</div>
    <div class="sub">English Explorer · 34 lessons of English!<span class="fr">Exploratrice de l'anglais · 34 leçons d'anglais !</span></div>
    <div class="sub">You have finished English lessons with KingCretot Experience.<span class="fr">Tu as terminé tes leçons d'anglais avec KingCretot Experience.</span></div>
    <div class="sub" style="margin-top:6px;font-size:14px;">KingCretot Experience · Jonathan &amp; Mimi 🐱</div>
  </div>
'''

C = dict(
FILE='Elina_Lesson34_AllAboutMeShow.html', N='34', title='All About Me Show', topic='All About Me Show', FINAL=True, CERT=CERT,
s1_h='The All About Me Show 🎤', s1_hfr='Le spectacle « Tout sur moi »',
s1_bibi="Hi Elina! Today is a very big day: it is the last lesson of our English course, and there is a show… the All About Me Show! The star of the show is you! Me, I want to do a little show too, but I am shy on stage. You are the expert! Can you help me?",
s1_bibifr="Salut Elina ! Aujourd'hui, c'est un très grand jour : c'est la dernière leçon de notre cours d'anglais, et il y a un spectacle… le spectacle « Tout sur moi » ! La star du spectacle, c'est toi ! Moi aussi, je veux faire un petit spectacle, mais je suis timide sur scène. C'est toi l'experte ! Tu peux m'aider ?",
s1_goal='do my own show, all about me: "Hello! My name is Elina. I like…, but I don\'t like… Yesterday, I… Tomorrow, I am going to… because…"',
s1_goalfr='faire mon propre spectacle, tout sur moi : « Bonjour ! Je m\'appelle Elina. J\'aime…, mais je n\'aime pas… Hier, j\'ai… Demain, je vais… parce que… »',
s1_pattern='nothing new today: this is <b>her</b> show, built from the whole year. Who she is ("My name is…", "I am … years old", Lesson 25), her world ("In my family, there is…", "My friend is… and…", "In my room, there is a… on the…", Lessons 21–22), what she likes and can do ("I like…, but I don\'t like…", "I can…, but I can\'t…", Lessons 17 and 27), and her story ("Yesterday, first I…, then I…", "Tomorrow, I am going to… because…", Lessons 30–33). <b>The page never says anything about her</b>: every card is a question from Mimi and a sentence starter, and she finishes it with her own true answer. If she needs a word, give it to her and let her say the whole sentence. The <b>stretch</b> on the Big talk slide is the show itself: a short talk that she leads, six to eight sentences, with no questions from you.',
s1_traps='"I have … years" (j\'ai … ans) → I <b>am</b> … years old; "My name it\'s…" → My name <b>is</b>…; "I like the dogs" (j\'aime les chiens) → I like dogs, with no "the"; "My friend, he have…" → he <b>has</b>…; "Yesterday, I play" → I play<b>ed</b>; "Tomorrow, I go to…" → Tomorrow, I <b>am going to</b>…; "I am going to the beach because is fun" → because <b>it</b> is fun; "In my family, we are four" → there are four people in my family.',
s1_fact='more than one billion people in the world speak English. Now Elina is one of them!',
s1_correct='"Yes! I <i>am</i> … years old."',
w2='🗺️ Can you tell me the story of Mimi\'s big adventure?', w2fr='Tu peux me raconter la grande aventure de Mimi ?',
w3='🏖️ What are you going to do this summer?', w3fr='Qu\'est-ce que tu vas faire cet été ?',
w4='⭐ What is your favorite English lesson?', w4fr='Quelle est ta leçon d\'anglais préférée ?',
s2_ask='"And you? What are you going to do this summer?" · "What is your favorite lesson?"',
s2_askfr='À toi : « Et toi ? Qu\'est-ce que tu vas faire cet été ? » · « Quelle est ta leçon préférée ? »',
s2_tutor='Push for full sentences ("The beach." → "I am going to go to the beach because I like swimming."). Questions 2 and 3 bring back the last two lessons: the four-step story with first, then, after that, finally (Lesson 33) and "I am going to… because…" (Lesson 32). If she did My English Book page 33, start by asking her to read you her own adventure. Question 4 looks back at the whole year: take your time, it is a nice moment. She must ask you at least one question back. ⭐ for each full sentence.',
s3_lead='Six questions from our last lessons!',
s3_leadfr='Six questions de nos dernières leçons !',
s3_tutor='🗺️ and 🧶 are Mimi\'s adventure (L33: "First, Mimi found a map." / "Finally, Mimi went home with her treasure.") · 🏖️ and 🌅 "I am going to… because…" (L32) · 🎉 "First, I…, then I…" (L30–31) · 🛍️ "I would like…, please. How much is it?" (L29). The wheel picks at random; spin again when a question comes back. ⭐ for each full sentence; a second ⭐ when she asks you the question back.',
s4_h='🐱 Mimi\'s All About Me Show', s4_hfr='Le spectacle de Mimi : « Tout sur moi »',
s4_tutor='Mimi goes first, to show how a show works. Play it once just listening, then tap each picture and have her repeat Mimi\'s sentences (⭐ each). After each picture, turn it to her with a question, and accept any true answer: picture 1, "And you? What is your name? How old are you?"; picture 2, "Where do you live? What is in your room?"; picture 3, "Who is your friend?"; picture 4, "What do you like? What don\'t you like?"; picture 5, "What are you going to do tomorrow?" Point out the three times in Mimi\'s show: now (I am, I live, I like), before (Yesterday, I played), later (Tomorrow, I am going to).',
s5_tutor='She says the full answer before you click ("She is three years old." / "She is going to nap all day."). Careful with question 3: Mimi doesn\'t like water, so she is not going to swim! Last question has no wrong answer: it is the plan for her own show.',
s6_kick='16 show cards',
s6_h='🎤 My Show Cards', s6_hfr='Mes cartes pour le spectacle',
s6_lead='Tap a picture: Mimi asks you a question. Answer with the words on the card, <b>all about YOU</b>: <b>"My name is Elina."</b>',
s6_leadfr='Touche une image : Mimi te pose une question. Réponds avec les mots de la carte, pour parler <b>de TOI</b> : « My name is Elina. » (Je m\'appelle Elina.)',
s6_tutor='Each card has the start of a sentence; the voice asks the question that goes with it. She answers with a full sentence about herself (⭐ each). Every answer is hers: there is no right or wrong, only true for her. If she doesn\'t have a pet, the card gives her the other way: "I don\'t have a pet, but I like…" If a word is missing (a job, a place, a food), give it to her in English and she says the whole sentence again. Round 2: press <b>Hide the words</b>, tap a picture, and she answers the question from memory. These 16 cards are her whole show: the next games use them, so take the time she needs here.',
s7_model='I am … years old!" (YOUR own sentence.) Then Mimi asks the question: "How old are you?',
s7_modelfr='I am … years old ! » (TA phrase à toi : j\'ai … ans !) Puis Mimi pose la question : « How old are you ?',
s7_tutor='Play 8–10 rounds. The picture is the clue: she says HER sentence for that card before the picture hides (the cake → "I am … years old!", the rocket → "One day, I am going to…"). Press <b>She said it!</b> (adds a star). Then the page shows and asks Mimi\'s question, and she answers once more, a little faster. Any true sentence that fits the picture is right.',
s8_h='🔗 The Yesterday and Tomorrow Chain', s8_hfr='La chaîne d\'hier et de demain',
s8_lead='What did YOU do yesterday? Tell me, and I tap it. Tap only what is <b>true for you</b>! Each time, say the <b>whole chain again</b> from the start and add one more. The little words come on their own: <b>first, then, after that… and finally!</b>',
s8_leadfr='Qu\'est-ce que TU as fait hier ? Dis-le-moi, et je touche la carte. On touche seulement ce qui est <b>vrai pour toi</b> ! À chaque fois, redis <b>toute la chaîne</b> depuis le début et ajoute une chose. Les petits mots arrivent tout seuls : first, then, after that… and finally (d\'abord, ensuite, après ça… et enfin) !',
STARTERS=[('first', 'd\'abord'), ('then', 'ensuite'), ('after that', 'après ça'), ('next', 'après'), ('and finally', 'et enfin')],
s8_tutor='It\'s a memory game about her real day: she tells you what she did yesterday, in order; you click what she says. Only true things: if something she did is not on a card, she says it anyway and you give her a ⭐ with the +1 button. When she\'s finished, press <b>Finish the chain</b>: <b>and finally</b> comes before the last thing; she says the whole chain from the start (stars: 3–4 = 1–2 ⭐, 5+ = 3 ⭐). Three true things is a fine chain. Then switch to <b>tomorrow</b>: the same game with "Tomorrow, first I am going to…, then I am going to…" These two chains are part 4 of her show.',
s9_kick='When? · Sort the show cards',
s9_h='⏰ Before, Now, or Later?', s9_hfr='Avant, maintenant ou plus tard ?',
s9_lead='Look at the card. Is it about <b>before</b>, <b>now</b>, or <b>later</b>? Tell me, and I put it in the box. Then Mimi asks the question: answer about YOU!',
s9_leadfr='Regarde la carte. Elle parle d\'<b>avant</b>, de <b>maintenant</b> ou de <b>plus tard</b> ? Dis-le-moi, et je la place dans la boîte. Puis Mimi pose la question : réponds en parlant de TOI !',
s9_tutor='This is her matching game, and it is real thinking: the words of each card tell her the time. "Yesterday", "last", "played" and "went" are about before; "tomorrow", "this summer", "one day" and "I am going to" are about later; all the others are about now. No timer. She says "before", "now" or "later" (or "It is about now."), you tap the box, the voice asks Mimi\'s question, and she answers about herself (⭐ each). If the box doesn\'t work, the page shows her the clue words; she tries again.',
s10_next='➡ Round 2: the timeline',
s10_tutor='<b>Step 1:</b> she names the intruder and says <b>why</b> ("I don\'t go to sleep on the stage!" / "Blueday is not a real day!"). Click it. <b>Step 2:</b> she puts the cards in order; click the cards in her order. Round 1 is how to do a show, from first to last; round 2 goes from before to later (yesterday, today, tomorrow, next week). The page checks and explains. <b>Step 3:</b> she tells it ("First, I walk onto the stage. Then I say hello and my name…") and, in round 2, she makes the three sentences true for her: "Yesterday, I … Today, I am … Tomorrow, I am going to …" ⭐ for the reason and for each sentence.',
s11_fix='No! A penguin can\'t fly, but it can swim!', s11_fixfr='Non ! Un manchot ne peut pas voler, mais il peut nager !',
s11_e1='🐧', s11_t1='A penguin', s11_t1fr='Un manchot', s11_e2='✈️', s11_t2='can fly.', s11_t2fr='peut voler.',
s11_tutor='A quiz on the whole year. She reads it aloud and decides. Every TRUE sentence is a real fact: a week has seven days, "merci" is "thank you" in English, Tuesday comes after Monday, twenty and thirty make fifty, a monkey can climb a tree, and Elina can speak English! She <b>fixes silly ones in a full sentence</b> (⭐): a year has twelve months, people pay with dollars in the USA, a cow says moo. Then swap: she makes up a silly sentence about herself ("I am a cat!") and you fix it.',
s12_kick='the M of I am',
s12_h='😋 The Yummy Sound: M', s12_hfr='Le son « miam » : M',
s12_tongue='At the end of <b>I am, name, home</b>, and <b>mom</b>, close your lips: "mmm", like when something is yummy! Your lips must touch. In the other words, your lips stay open and your tongue goes up behind your teeth: "nnn".',
s12_tonguefr='À la fin de I am, name, home et mom, ferme les lèvres : « mmm », comme quand c\'est délicieux ! Tes lèvres doivent se toucher. Dans les autres mots, tes lèvres restent ouvertes et ta langue monte derrière tes dents : « nnn ».',
s12_lead='Listen. Which one did you hear: the word with <b>M</b> or the word with <b>N</b>? Then say both!',
s12_leadfr='Écoute. Lequel tu as entendu : le mot avec M ou le mot avec N ? Puis dis les deux !',
PAIRS=[('m_am', 'am', 'm_an', 'an'), ('m_some', 'some', 'm_sun', 'sun'), ('m_team', 'team', 'm_teen', 'teen'), ('m_them', 'them', 'm_then', 'then')],
s12_tw='My name is Mimi, and I am at home with my mom! 🏡',
s12_twfr='Je m\'appelle Mimi, et je suis à la maison avec ma maman !',
s12_tutor='In French, a vowel with M or N after it often turns into one nose sound (as in "an" or "on"), so "I am" can come out with no M at all. In English, the M is a real sound: the lips close. It matters today because her show is full of it: I a<b>m</b>, my na<b>m</b>e, my mo<b>m</b>, at ho<b>m</b>e, fro<b>m</b>. The purple word in each pair ends with M. Press <b>Mystery word</b>: it plays one word; she says which one. Then she says one and <b>you</b> guess: watch her lips. Finish with the twister: slow, normal, fast. ("Them" and "then" bring back the TH of Lesson 5; "some" and "sun" have the same vowel.)',
s13_model='I think it\'s the birthday cake! I am … years old.', s13_e='🎂',
s13_tutor='Click squares one by one until she guesses the card and says HER sentence for it. Then press <b>She got it!</b> (points = squares still covering; stars added): the page asks Mimi\'s question, and she answers it again or adds one more sentence ("…and my birthday is in…"). Any true sentence that fits the picture is right.',
s14_tutor='This is critical thinking: there is no right answer, but there must be a <b>reason</b>. Model one first ("I\'d rather tell a story because I like adventures!"). After each answer she asks you the same question. The last question is a real one for her: what does she want to do with her English now? ⭐ for each "because" sentence.',
s15_kick='My show',
s15_h='🎤 The All About Me Show!', s15_hfr='Le spectacle « Tout sur moi » !',
s15_lead='This is YOUR show! Choose one card for each part: Mimi asks, and you answer with your own sentences. Then do the whole show with <b>no questions and no stopping</b>! Part 4 is <b>the big one</b>: two or three sentences in a row, with <b>first, then</b>, or <b>because</b>.',
s15_leadfr='C\'est TON spectacle ! Choisis une carte pour chaque partie : Mimi pose la question, et tu réponds avec tes phrases à toi. Puis fais tout le spectacle <b>sans questions et sans t\'arrêter</b> ! La partie 4, c\'est <b>la grande</b> : deux ou trois phrases à la suite, avec first, then (d\'abord, ensuite) ou because (parce que).',
v3e='🌟', v3='Star of the show voice (big and proud)', v3fr='voix de star du spectacle (forte et fière)',
v4e='📺', v4='TV host voice', v4fr='voix de présentatrice télé',
s15_tutor='This is the goal of the lesson, of Stage 3 and of the whole course: <b>a short talk that she leads</b>. The words on each box are sentence starters; the cards are the things she can choose to talk about. Round 1, the rehearsal: she picks one card in each part, the voice asks Mimi\'s question, and she answers with one or two full sentences. <b>Part 4 is the stretch</b>: two or three linked sentences ("Yesterday, first I played outside, then I watched a movie. It was fun! Tomorrow, I am going to read because I love stories."). Round 2, the show: scroll up so the page is hidden (or she stands up), you are the audience, and she does all four parts with no questions and no stopping: six to eight sentences. Clap! Then ask her two real questions, like a person in the audience, and let her ask you two. If she wants a third round, she picks a funny voice. Nothing here is a script: every sentence is hers. ⭐ per sentence.',
s16_h='✍️ My Last Page: All About Me', s16_hfr='Ma dernière page : tout sur moi',
s16_lead='This is the last page of your English Book! Say your three sentences. I tap your choice and it goes in your book!',
s16_leadfr='C\'est la dernière page de ton livre d\'anglais ! Dis tes trois phrases. Je touche ton choix et il va dans ton livre !',
s16_tutor='She says each sentence; you tap the matching choice. There is no logic trap on this page: all three lines are her own opinion, so every choice is right if it is true for her. Ask "Why?" after each one, and she adds <b>because</b> ("My favorite English lesson is the lesson at the zoo because I like penguins."). Then she reads the whole page aloud once (⭐ ×3). It saves in this browser with her other pages.',
s17_bibi='Elina, you did it! Thirty-four lessons of English! At the start, you said hello and your name. Now you can ask questions, tell a story, and do a whole show, all about you. I am so proud of you! Thank you for helping me every time: you are my expert, and you are my friend. Keep speaking English: with your family, with your toys, and with every cat you meet. Goodbye, Elina, and bravo! Meow! 💛',
s17_bibifr='Elina, tu as réussi ! Trente-quatre leçons d\'anglais ! Au début, tu disais bonjour et ton prénom. Maintenant, tu sais poser des questions, raconter une histoire et faire tout un spectacle pour parler de toi. Je suis tellement fière de toi ! Merci de m\'avoir aidée à chaque fois : tu es mon experte, et tu es mon amie. Continue à parler anglais : avec ta famille, avec tes jouets et avec tous les chats que tu rencontres. Au revoir, Elina, et bravo ! Miaou ! 💛',
c1='I can say who I am and talk about my family, my friends, and my room.', c1fr='Je peux dire qui je suis et parler de ma famille, de mes amis et de ma chambre.',
c2='I can say what I like and what I can do: "I like…, but I don\'t like…"', c2fr='Je peux dire ce que j\'aime et ce que je sais faire : « I like…, but I don\'t like… »',
c3='I can say what I did and what I am going to do, with first, then, and because.', c3fr='Je peux dire ce que j\'ai fait et ce que je vais faire, avec first, then et because.',
c4='I can do a whole show in English, all about me!', c4fr='Je peux faire tout un spectacle en anglais pour parler de moi !',
s17_hw='This is the last lesson of the course: read her certificate out loud with her, then press the medal button together. To tell her mom in French: Elina has finished her 34 English lessons. She can give her "All About Me" show to the family (four parts: who I am, my world, what I like and what I can do, what I did and what I am going to do), and her English Book pages stay saved in this browser. Keeping English alive at home can be very small: one question a day in English ("What did you do today?" "What are you going to do tomorrow?").',
)

# ---------------------------------------------------------------- data
RAW = [
 # key, emoji, starter on the card, French of the starter, Mimi's question (spoken), French of the question, group, time
 ('name', '📛', 'My name is…', 'Je m\'appelle…', 'What is your name?', 'Comment tu t\'appelles ?', 'me', 'now'),
 ('age', '🎂', 'I am … years old.', 'J\'ai … ans.', 'How old are you?', 'Tu as quel âge ?', 'me', 'now'),
 ('live', '🏠', 'I live in…', 'J\'habite à…', 'Where do you live?', 'Où est-ce que tu habites ?', 'me', 'now'),
 ('wear', '👕', 'Today, I am wearing a… and a…', 'Aujourd\'hui, je porte un(e)… et un(e)…', 'What are you wearing today?', 'Qu\'est-ce que tu portes aujourd\'hui ?', 'me', 'now'),
 ('family', '💞', 'In my family, there is…', 'Dans ma famille, il y a…', 'Who is in your family?', 'Qui est dans ta famille ?', 'world', 'now'),
 ('friend', '🧒', 'My friend is… and…', 'Mon ami(e) est… et…', 'Who is your friend? Tell me about your friend!', 'Qui est ton ami ou ton amie ? Parle-moi de ton ami ou de ton amie !', 'world', 'now'),
 ('pet', '🐾', 'I have a… · I don\'t have a pet, but I like…', 'J\'ai un(e)… · Je n\'ai pas d\'animal, mais j\'aime…', 'Do you have a pet?', 'Tu as un animal de compagnie ?', 'world', 'now'),
 ('room', '🛏️', 'In my room, there is a… on the…', 'Dans ma chambre, il y a un(e)… sur…', 'What is in your room?', 'Qu\'est-ce qu\'il y a dans ta chambre ?', 'world', 'now'),
 ('like', '😍', 'I like…, but I don\'t like…', 'J\'aime…, mais je n\'aime pas…', 'What do you like? What don\'t you like?', 'Qu\'est-ce que tu aimes ? Qu\'est-ce que tu n\'aimes pas ?', 'like', 'now'),
 ('can', '💪', 'I can…, but I can\'t…', 'Je sais…, mais je ne sais pas…', 'What can you do? What can\'t you do?', 'Qu\'est-ce que tu sais faire ? Qu\'est-ce que tu ne sais pas faire ?', 'like', 'now'),
 ('yest', '📺', 'Yesterday, I played…', 'Hier, j\'ai joué…', 'What did you do yesterday?', 'Qu\'est-ce que tu as fait hier ?', 'past', 'past'),
 ('wkend', '🎉', 'Last weekend, first I…, then I…', 'Le week-end dernier, d\'abord j\'ai…, ensuite j\'ai…', 'What did you do last weekend?', 'Qu\'est-ce que tu as fait le week-end dernier ?', 'past', 'past'),
 ('went', '🚗', 'Last week, I went to…', 'La semaine dernière, je suis allée…', 'Where did you go last week?', 'Où est-ce que tu es allée la semaine dernière ?', 'past', 'past'),
 ('tom', '🌅', 'Tomorrow, I am going to…', 'Demain, je vais…', 'What are you going to do tomorrow?', 'Qu\'est-ce que tu vas faire demain ?', 'future', 'future'),
 ('summer', '🏖️', 'This summer, I am going to… because…', 'Cet été, je vais… parce que…', 'What are you going to do this summer?', 'Qu\'est-ce que tu vas faire cet été ?', 'future', 'future'),
 ('oneday', '🚀', 'One day, I am going to…', 'Un jour, je vais…', 'What are you going to do one day, when you grow up?', 'Qu\'est-ce que tu vas faire un jour, quand tu seras grande ?', 'future', 'future'),
]
A = [dict(k='a_' + k, e=e, w=w, fr=fr, s=s, sfr=sfr, z=z, t=t) for k, e, w, fr, s, sfr, z, t in RAW]

G = [dict(z='me', em='🙋', name='Who I am', fr='qui je suis'),
     dict(z='world', em='💛', name='My family, my friends, my pets, and my room', fr='ma famille, mes amis, mes animaux et ma chambre'),
     dict(z='like', em='😍', name='What I like and what I can do', fr='ce que j\'aime et ce que je sais faire'),
     dict(z='past', em='⏪', name='What I did', fr='ce que j\'ai fait'),
     dict(z='future', em='⏩', name='What I am going to do', fr='ce que je vais faire')]

WST = dict(
 w1=['How are you today?', [["I'm great, thanks!", "Ça va super, merci !"], ["I'm happy because…", "Je suis contente parce que…"], ["I'm excited because…", "Je suis tout excitée parce que…"]]],
 w2=['Can you tell me the story of Mimi\'s big adventure?', [["First, Mimi found a map.", "D'abord, Mimi a trouvé une carte."], ["Then she walked to the park. After that, she climbed a tall tree.", "Ensuite, elle a marché jusqu'au parc. Après ça, elle a grimpé dans un grand arbre."], ["Finally, she went home.", "Enfin, elle est rentrée à la maison."]]],
 w3=['What are you going to do this summer?', [["This summer, I am going to…", "Cet été, je vais…"], ["I am going to… because…", "Je vais… parce que…"], ["First, I am going to…, then I am going to…", "D'abord, je vais…, ensuite je vais…"]]],
 w4=['What is your favorite English lesson?', [["My favorite lesson is the lesson about…", "Ma leçon préférée, c'est la leçon sur…"], ["I like the lesson about… because…", "J'aime la leçon sur… parce que…"], ["I like Mimi's stories because…", "J'aime les histoires de Mimi parce que…"]]])

W = [
 ["🗺️", "In Mimi's big adventure, what did Mimi find first?", "Dans la grande aventure de Mimi, qu'est-ce que Mimi a trouvé d'abord ?", "First, Mimi found …", "D'abord, Mimi a trouvé …"],
 ["🧶", "How does Mimi's adventure end?", "Comment se termine l'aventure de Mimi ?", "Finally, Mimi went … with her …", "Enfin, Mimi est rentrée … avec son …"],
 ["🏖️", "You are at the beach! What are you going to do?", "Tu es à la plage ! Qu'est-ce que tu vas faire ?", "I am going to … because …", "Je vais … parce que …"],
 ["🌅", "What are you going to do tomorrow? Why?", "Qu'est-ce que tu vas faire demain ? Pourquoi ?", "Tomorrow, I am going to … because …", "Demain, je vais … parce que …"],
 ["🎉", "What did you do last weekend? First? And then?", "Qu'est-ce que tu as fait le week-end dernier ? D'abord ? Et ensuite ?", "First, I …, then I … because it was sunny.", "D'abord, j'ai …, ensuite j'ai … parce qu'il faisait beau."],
 ["🛍️", "You are at the toy shop! What would you like?", "Tu es au magasin de jouets ! Qu'est-ce que tu voudrais ?", "I would like …, please. How much is it?", "Je voudrais …, s'il vous plaît. Ça coûte combien ?"]]

EVE = '🌆 evening · le soir'
S = [
 ['s1', 'dusk', EVE, '🎤', "Hello, everybody! Welcome to my show! My name is Mimi. I am three years old, and I am a cat.", "Bonjour, tout le monde ! Bienvenue à mon spectacle ! Je m'appelle Mimi. J'ai trois ans, et je suis un chat."],
 ['s2', 'dusk', EVE, '🏡', "I live in a house with a garden. In my room, there is a teddy bear on my bed.", "J'habite dans une maison avec un jardin. Dans ma chambre, il y a un ours en peluche sur mon lit."],
 ['s3', 'dusk', EVE, '🐞', "My friend Dot is a ladybug. She is kind and funny, and she can fly!", "Mon amie Dot est une coccinelle. Elle est gentille et drôle, et elle sait voler !"],
 ['s4', 'dusk', EVE, '🐟', "I like fish and milk, but I don't like water. Yesterday, I played with my ball of yarn.", "J'aime le poisson et le lait, mais je n'aime pas l'eau. Hier, j'ai joué avec ma pelote de laine."],
 ['s5', 'night', '🌙 night · la nuit', '😴', "Tomorrow, I am going to nap all day because a show is a lot of work! Thank you! Now it is your turn, Elina.", "Demain, je vais faire la sieste toute la journée parce qu'un spectacle, c'est beaucoup de travail ! Merci ! Maintenant, c'est ton tour, Elina."]]

Q = [
 ['q1', 'How old is Mimi?', 'Mimi a quel âge ?', [
  ['3️⃣ She is three years old.', 'Elle a trois ans.', 1, 'Yes! "She is three years old." Mimi says: "I am three years old."', "Oui ! « She is three years old. » Mimi dit : « I am three years old. »"],
  ['🔟 She is ten years old.', 'Elle a dix ans.', 0, 'Not quite: listen again. Mimi says: "I am three years old."', "Pas tout à fait : écoute encore. Mimi dit : « I am three years old. »"],
  ['👵 She is fifty years old.', 'Elle a cinquante ans.', 0, 'Hmm, fifty is very old for a cat! Mimi says: "I am three years old."', "Hmm, cinquante ans, c'est très vieux pour un chat ! Mimi dit : « I am three years old. »"]]],
 ['q2', 'Who is Dot?', 'Qui est Dot ?', [
  ['🐟 She is Mimi\'s fish.', 'C\'est le poisson de Mimi.', 0, 'Not quite: Mimi likes fish… for dinner! Dot is Mimi\'s friend. She is a ladybug.', "Pas tout à fait : Mimi aime le poisson… pour le dîner ! Dot est l'amie de Mimi. C'est une coccinelle."],
  ['🐞 She is Mimi\'s friend. She is a ladybug.', 'C\'est l\'amie de Mimi. C\'est une coccinelle.', 1, 'Yes! Dot is a ladybug. She is kind and funny, and she can fly.', "Oui ! Dot est une coccinelle. Elle est gentille et drôle, et elle sait voler."],
  ['🧸 She is Mimi\'s teddy bear.', 'C\'est l\'ours en peluche de Mimi.', 0, 'Not quite: the teddy bear is on Mimi\'s bed. Dot is Mimi\'s friend. She is a ladybug.', "Pas tout à fait : l'ours en peluche est sur le lit de Mimi. Dot est l'amie de Mimi. C'est une coccinelle."]]],
 ['q3', 'What is Mimi going to do tomorrow?', 'Qu\'est-ce que Mimi va faire demain ?', [
  ['🏊 She is going to swim.', 'Elle va nager.', 0, 'Hmm, think: Mimi doesn\'t like water! She is going to nap all day.', "Hmm, réfléchis : Mimi n'aime pas l'eau ! Elle va faire la sieste toute la journée."],
  ['🧶 She is going to play with her yarn.', 'Elle va jouer avec sa pelote de laine.', 0, 'Not quite: that was yesterday. "Yesterday, I played with my ball of yarn." Tomorrow, she is going to nap all day.', "Pas tout à fait : ça, c'était hier. « Yesterday, I played with my ball of yarn. » Demain, elle va faire la sieste toute la journée."],
  ['😴 She is going to nap all day.', 'Elle va faire la sieste toute la journée.', 1, 'Yes! "She is going to nap all day because a show is a lot of work."', "Oui ! « She is going to nap all day because a show is a lot of work. »"]]],
 ['q4', 'It is YOUR show now! What do you want to talk about first?', "Maintenant, c'est TON spectacle ! De quoi tu veux parler en premier ?", [
  ['💞 My family because…', 'ma famille parce que…', 1, 'Great idea! Tell me why, then start: "In my family, there is…"', "Bonne idée ! Dis-moi pourquoi, puis commence : « In my family, there is… »"],
  ['🧒 My friends because…', 'mes amis parce que…', 1, 'Great idea! Tell me why, then start: "My friend is… and…"', "Bonne idée ! Dis-moi pourquoi, puis commence : « My friend is… and… »"],
  ['😍 What I like because…', 'ce que j\'aime parce que…', 1, 'Great idea! Tell me why, then start: "I like…, but I don\'t like…"', "Bonne idée ! Dis-moi pourquoi, puis commence : « I like…, but I don't like… »"],
  ['🚀 What I am going to do because…', 'ce que je vais faire parce que…', 1, 'Great idea! Tell me why, then start: "I am going to…"', "Bonne idée ! Dis-moi pourquoi, puis commence : « I am going to… »"]]]]

def P(k, e, w, fr, c): return dict(k='ch_' + k, e=e, w=w, fr=fr, c=c)
CHAIN = [
 dict(id='yest', em='⏪', name='yesterday', namefr='hier', frame='Yesterday,', fr='Hier,', pool=[
  P('y_school', '🏫', 'went to school', 'je suis allée à l\'école', 'I went to school'),
  P('y_out', '🌳', 'played outside', 'j\'ai joué dehors', 'I played outside'),
  P('y_game', '🎲', 'played a game', 'j\'ai joué à un jeu', 'I played a game'),
  P('y_tv', '📺', 'watched TV', 'j\'ai regardé la télé', 'I watched TV'),
  P('y_cook', '🍳', 'cooked with my family', 'j\'ai cuisiné avec ma famille', 'I cooked with my family'),
  P('y_help', '🧹', 'helped at home', 'j\'ai aidé à la maison', 'I helped at home'),
  P('y_walk', '🐾', 'walked outside', 'j\'ai marché dehors', 'I walked outside'),
  P('y_park', '🏞️', 'went to the park', 'je suis allée au parc', 'I went to the park')]),
 dict(id='tom', em='⏩', name='tomorrow', namefr='demain', frame='Tomorrow,', fr='Demain,', pool=[
  P('t_school', '🏫', 'go to school', 'aller à l\'école', 'I am going to go to school'),
  P('t_out', '🌳', 'play outside', 'jouer dehors', 'I am going to play outside'),
  P('t_read', '📖', 'read a book', 'lire un livre', 'I am going to read a book'),
  P('t_draw', '🎨', 'draw a picture', 'faire un dessin', 'I am going to draw a picture'),
  P('t_tv', '📺', 'watch TV', 'regarder la télé', 'I am going to watch TV'),
  P('t_help', '🧹', 'help at home', 'aider à la maison', 'I am going to help at home'),
  P('t_english', '🗣️', 'speak English', 'parler anglais', 'I am going to speak English')])]
CON = [['c_first', 'first', 'd\'abord'], ['c_then', 'then', 'ensuite'], ['c_after', 'after that', 'après ça'], ['c_next', 'next', 'après'], ['c_finally', 'and finally', 'et enfin']]

def FC(k, e, w, fr, s=None): return dict(k=k, e=e, w=w, fr=fr, s=s or w)
NB = dict(nextBtn='➡ Round 2: the timeline', back='⬅ Back to round 1: the show')
FIX = [
 dict(cards=[FC('f_stage', '🚶', 'walk onto the stage', 'monter sur scène'), FC('f_hello', '👋', 'say hello and my name', 'dire bonjour et mon prénom'), FC('f_tell', '🎤', 'tell everyone about me', 'parler de moi à tout le monde'), FC('f_bow', '🙇', 'say thank you and bow', 'dire merci et saluer'), FC('f_sleep', '😴', 'go to sleep on the stage', 'm\'endormir sur scène')],
  intruder='f_sleep', order=['f_stage', 'f_hello', 'f_tell', 'f_bow'], labels=[['First', 'd\'abord'], ['Then', 'ensuite'], ['After that', 'après ça'], ['Finally', 'enfin']],
  intro='How do I do a show? My cards are mixed up, and one card is <b>not</b> for a show. Which one? Why?', introfr='Comment on fait un spectacle ? Mes cartes sont mélangées, et une carte n\'est <b>pas</b> pour un spectacle. Laquelle ? Pourquoi ?',
  why='I don\'t go to sleep on the stage! I sleep in my bed, after the show.', whyfr='Je ne m\'endors pas sur scène ! Je dors dans mon lit, après le spectacle.',
  belongs='is something I do in a show.', belongsfr='est une chose que je fais dans un spectacle.',
  hint='Think: you walk onto the stage first. You say hello before you talk about you. And "thank you" comes at the very end!', hintfr='Réfléchis : on monte d\'abord sur scène. On dit bonjour avant de parler de soi. Et « thank you » (merci), c\'est tout à la fin !',
  done='You are ready for the stage! Now tell it: "First, I walk onto the stage. Then I say hello and my name. After that, I tell everyone about me. Finally, I say thank you and bow."', donefr='Tu es prête pour la scène ! Maintenant, raconte : « D\'abord, je monte sur scène. Ensuite, je dis bonjour et mon prénom. Après ça, je parle de moi à tout le monde. Enfin, je dis merci et je salue. »', **NB),
 dict(cards=[FC('f_yest', '⏪', 'Yesterday, I played.', 'Hier, j\'ai joué.'), FC('f_today', '▶️', 'Today, I am playing.', 'Aujourd\'hui, je joue.'), FC('f_tom', '⏩', 'Tomorrow, I am going to play.', 'Demain, je vais jouer.'), FC('f_week', '📅', 'Next week, I am going to play.', 'La semaine prochaine, je vais jouer.'), FC('f_blue', '🔵', 'On Blueday, I play.', 'Le « bleudi », je joue.')],
  intruder='f_blue', order=['f_yest', 'f_today', 'f_tom', 'f_week'], labels=[['Before', 'avant'], ['Now', 'maintenant'], ['Soon', 'bientôt'], ['Later', 'plus tard']],
  intro='Here is my timeline, from before to later. Put it in order! But one card has a day that is <b>not</b> real. Which one? Why?', introfr='Voici ma ligne du temps, d\'avant à plus tard. Mets-la dans l\'ordre ! Mais une carte a un jour qui n\'existe <b>pas</b>. Laquelle ? Pourquoi ?',
  why='Blueday is not a real day! Blue is a color. Now put the timeline in order.', whyfr='« Blueday », ce n\'est pas un vrai jour ! « Blue » (bleu), c\'est une couleur. Maintenant, mets la ligne du temps dans l\'ordre.',
  belongs='has a real time word.', belongsfr='a un vrai mot pour dire quand.',
  hint='Think about time: yesterday is before today. Tomorrow is one day after today. And next week is later!', hintfr='Pense au temps : hier, c\'est avant aujourd\'hui. Demain, c\'est un jour après aujourd\'hui. Et la semaine prochaine, c\'est plus tard !',
  done='Now make it true for YOU: "Yesterday, I … Today, I am … Tomorrow, I am going to …"', donefr='Maintenant, dis-le pour TOI, avec des choses vraies : « Yesterday, I … Today, I am … Tomorrow, I am going to … »', **NB)]

TS = [
 ['📅', 'A week', 'Une semaine', '7️⃣', 'has seven days.', 'a sept jours.', True, 'Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday: seven days!', 'Lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche : sept jours !'],
 ['🗓️', 'A year', 'Une année', '🔟', 'has ten months.', 'a dix mois.', False, 'A year has twelve months.', 'Une année a douze mois.'],
 ['🐧', 'A penguin', 'Un manchot', '✈️', 'can fly.', 'peut voler.', False, 'A penguin can\'t fly, but it can swim very fast!', 'Un manchot ne peut pas voler, mais il peut nager très vite !'],
 ['🐒', 'A monkey', 'Un singe', '🌳', 'can climb a tree.', 'peut grimper aux arbres.', True, 'Monkeys are great climbers.', 'Les singes sont de très bons grimpeurs.'],
 ['🇫🇷', 'The French word "merci"', 'Le mot français « merci »', '🇺🇸', 'is "thank you" in English.', 'se dit « thank you » en anglais.', True, '"Merci" is "thank you". Thank you, Elina!', '« Merci » se dit « thank you ». Thank you, Elina !'],
 ['🇺🇸', 'In the USA,', 'Aux États-Unis,', '💶', 'people pay with euros.', 'on paie avec des euros.', False, 'In the USA, people pay with dollars. In France, people pay with euros.', 'Aux États-Unis, on paie avec des dollars. En France, on paie avec des euros.'],
 ['📅', 'After Monday', 'Après lundi', '2️⃣', 'comes Tuesday.', 'vient mardi.', True, 'Monday, then Tuesday!', 'Lundi, puis mardi !'],
 ['🐄', 'A cow', 'Une vache', '🐱', 'says meow.', 'fait « miaou ».', False, 'A cow says moo. A cat says meow!', 'Une vache fait « meuh ». C\'est le chat qui fait « miaou » !'],
 ['🔢', 'Twenty and thirty', 'Vingt et trente', '5️⃣', 'make fifty.', 'font cinquante.', True, 'Twenty and thirty make fifty. You can count to fifty!', 'Vingt et trente font cinquante. Tu sais compter jusqu\'à cinquante !'],
 ['🐞', 'A ladybug', 'Une coccinelle', '🐘', 'is bigger than an elephant.', 'est plus grande qu\'un éléphant.', False, 'A ladybug is very small. An elephant is very big!', 'Une coccinelle est toute petite. Un éléphant est très grand !'],
 ['🌟', 'Elina', 'Elina', '🗣️', 'can speak English.', 'sait parler anglais.', True, 'Yes, you can! You can do a whole show in English.', 'Oui, c\'est vrai ! Tu sais faire tout un spectacle en anglais.'],
 ['🌟', 'Elina', 'Elina', '🐱', 'is a cat.', 'est un chat.', False, 'Elina is a girl. Mimi is the cat!', 'Elina est une fille. C\'est Mimi, le chat !']]

SND = dict(m_am='am', m_an='an', m_some='some', m_sun='sun', m_team='team', m_teen='teen', m_them='them', m_then='then')

WY = [
 ['wy1', 'Would you rather be the star of the show or watch the show?', 'Tu préfères être la star du spectacle ou regarder le spectacle ?', ['🌟', 'be the star', 'être la star'], ['👀', 'watch the show', 'regarder le spectacle']],
 ['wy2', 'In your show, would you rather sing a song or tell a story?', 'Dans ton spectacle, tu préfères chanter une chanson ou raconter une histoire ?', ['🎵', 'sing a song', 'chanter une chanson'], ['📖', 'tell a story', 'raconter une histoire']],
 ['wy3', 'Would you rather talk about your family or about your friends?', 'Tu préfères parler de ta famille ou de tes amis ?', ['💞', 'about my family', 'de ma famille'], ['🧒', 'about my friends', 'de mes amis']],
 ['wy4', 'Would you rather talk about yesterday or about tomorrow?', 'Tu préfères parler d\'hier ou de demain ?', ['⏪', 'about yesterday', 'd\'hier'], ['⏩', 'about tomorrow', 'de demain']],
 ['wy5', 'Would you rather do your show for Mimi or for your family?', 'Tu préfères faire ton spectacle pour Mimi ou pour ta famille ?', ['🐱', 'for Mimi', 'pour Mimi'], ['🏠', 'for my family', 'pour ma famille']],
 ['wy6', 'Would you rather read a book in English or watch a cartoon in English?', 'Tu préfères lire un livre en anglais ou regarder un dessin animé en anglais ?', ['📚', 'read a book', 'lire un livre'], ['📺', 'watch a cartoon', 'regarder un dessin animé']]]

def O(e, w, wfr, s, sfr): return dict(e=e, w=w, wfr=wfr, s=s, sfr=sfr)
# box label = a short title + her sentence starters on a second, lighter line (labels are HTML and are not read by the voice)
def LAB(t, starters): return t + '<br><span style="font-weight:600;font-size:13px;line-height:1.5;display:inline-block;">' + '<br>'.join(starters) + '</span>'
SB = [
 dict(em='👋', lab=LAB('Part 1 · Hello!', ['My name is…', 'I am … years old.', 'I live in…']), fr='Bonjour ! Je m\'appelle… J\'ai … ans. J\'habite à…', opts=[
  O('🎂', 'my name + my age', 'mon prénom + mon âge', 'Hello! What is your name? How old are you?', 'Bonjour ! Comment tu t\'appelles ? Tu as quel âge ?'),
  O('🏠', 'my name + where I live', 'mon prénom + où j\'habite', 'Hello! What is your name? Where do you live?', 'Bonjour ! Comment tu t\'appelles ? Où est-ce que tu habites ?'),
  O('👕', 'my name + what I am wearing', 'mon prénom + ce que je porte', 'Hello! What is your name? What are you wearing today?', 'Bonjour ! Comment tu t\'appelles ? Qu\'est-ce que tu portes aujourd\'hui ?')]),
 dict(em='💛', lab=LAB('Part 2 · My world', ['In my family, there is…', 'My friend is… and…', 'I have a…', 'In my room, there is…']), fr='Mon monde : Dans ma famille, il y a… Mon ami(e) est… et… J\'ai un(e)… Dans ma chambre, il y a…', opts=[
  O('💞', 'my family', 'ma famille', 'Who is in your family?', 'Qui est dans ta famille ?'),
  O('🧒', 'my friend', 'mon ami(e)', 'Who is your friend? Tell me about your friend!', 'Qui est ton ami ou ton amie ? Parle-moi de ton ami ou de ton amie !'),
  O('🐾', 'pets', 'les animaux', 'Do you have a pet? What animals do you like?', 'Tu as un animal de compagnie ? Quels animaux tu aimes ?'),
  O('🛏️', 'my room', 'ma chambre', 'What is in your room? Where is it?', 'Qu\'est-ce qu\'il y a dans ta chambre ? Où est-ce que c\'est ?')]),
 dict(em='😍', lab=LAB('Part 3 · What I like', ['I like…, but I don\'t like…', 'I can…, but I can\'t…']), fr='Ce que j\'aime : J\'aime…, mais je n\'aime pas… Je sais…, mais je ne sais pas…', opts=[
  O('🍕', 'food', 'ce que je mange', 'What food do you like? What food don\'t you like?', 'Qu\'est-ce que tu aimes manger ? Qu\'est-ce que tu n\'aimes pas manger ?'),
  O('🐶', 'animals', 'les animaux', 'What animals do you like? What animals don\'t you like?', 'Quels animaux tu aimes ? Quels animaux tu n\'aimes pas ?'),
  O('⚽', 'games', 'les jeux', 'What games do you like? What games don\'t you like?', 'Quels jeux tu aimes ? Quels jeux tu n\'aimes pas ?'),
  O('💪', 'I can', 'je sais', 'What can you do? What can\'t you do?', 'Qu\'est-ce que tu sais faire ? Qu\'est-ce que tu ne sais pas faire ?')]),
 dict(em='🌟', lab=LAB('Part 4 · The big one', ['Yesterday, first I…, then I…', 'It was fun!', 'Tomorrow, I am going to… because…']), fr='La grande partie : Hier, d\'abord j\'ai…, ensuite j\'ai… C\'était amusant ! Demain, je vais… parce que…', opts=[
  O('⏪', 'yesterday', 'hier', 'What did you do yesterday? What did you do first? And then?', 'Qu\'est-ce que tu as fait hier ? Qu\'est-ce que tu as fait d\'abord ? Et ensuite ?'),
  O('🎉', 'last weekend', 'le week-end dernier', 'What did you do last weekend? What did you do first? And then?', 'Qu\'est-ce que tu as fait le week-end dernier ? Qu\'est-ce que tu as fait d\'abord ? Et ensuite ?'),
  O('⏩', 'tomorrow', 'demain', 'What are you going to do tomorrow? Why?', 'Qu\'est-ce que tu vas faire demain ? Pourquoi ?'),
  O('🏖️', 'this summer', 'cet été', 'What are you going to do this summer? Why?', 'Qu\'est-ce que tu vas faire cet été ? Pourquoi ?')])]

def B(e, w, fr): return dict(e=e, w=w, fr=fr, said=w + '.')
BOOK = [
 dict(id='b1', lbl='⭐ My favorite English lesson is', say='My favorite English lesson is', lblfr='Ma leçon d\'anglais préférée, c\'est…', opts=[
  B('🐾', 'the lesson about pets', 'la leçon sur les animaux de compagnie'), B('🎭', 'the lesson about costumes', 'la leçon sur les déguisements'), B('🥚', 'the egg hunt', 'la chasse aux œufs'),
  B('🐧', 'the lesson at the zoo', 'la leçon au zoo'), B('🛍️', 'the lesson at the shop', 'la leçon au magasin'), B('🏖️', 'the lesson about the beach', 'la leçon sur la plage'),
  B('🗺️', 'Mimi\'s big adventure', 'la grande aventure de Mimi'), B('🎤', 'my show', 'mon spectacle')]),
 dict(id='b2', lbl='💪 In English, I can', say='In English, I can', lblfr='En anglais, je sais…', opts=[
  B('❓', 'ask questions', 'poser des questions'), B('📖', 'tell a story', 'raconter une histoire'), B('🔢', 'count to fifty', 'compter jusqu\'à cinquante'),
  B('🙋', 'talk about myself', 'parler de moi'), B('🎤', 'do a whole show', 'faire tout un spectacle')]),
 dict(id='b3', lbl='🚀 This summer, I am going to', say='This summer, I am going to', lblfr='Cet été, je vais…', opts=[
  B('🗣️', 'speak English with my family', 'parler anglais avec ma famille'), B('🎵', 'sing songs in English', 'chanter des chansons en anglais'), B('📚', 'read a book in English', 'lire un livre en anglais'),
  B('📺', 'watch a cartoon in English', 'regarder un dessin animé en anglais'), B('🧸', 'teach English to my toys', 'apprendre l\'anglais à mes jouets')])]

DATA = '\n'.join([
 "var CONFETTI=['🎤','🌟','🎉','⭐','🐱','✨'];",
 "var BOOK_KEY='elina_book_l34';",
 "var PRAISE='Congratulations, Elina! You finished the whole course! You are an English explorer!';",
 "var VOICE_TOAST='Do your show for Mimi!';",
 '',
 '/* the 16 show cards. w = the sentence starter she finishes about herself; s = Mimi\'s question (read by the voice);',
 '   t = the time of the sentence (the sorting game): past, now or future. Nothing about Elina herself is stored here. */',
 'var G=' + J(G) + ';',
 rows('A', A),
 '',
 '/* warm-up: questions 2 and 3 bring back Lessons 33 and 32 */',
 'var WST=' + J(WST) + ';',
 '',
 '/* wheel: Lessons 33 and 32 twice each, then Lessons 30-31 and 29 */',
 rows('W', W),
 '',
 '/* story: Mimi\'s own show, the model (everything she says about herself comes from earlier lessons) */',
 rows('S', S),
 rows('Q', Q),
 '',
 '/* sentence chain: her real yesterday, then her tomorrow (she taps only what is true for her) */',
 rows('CHAIN', CHAIN),
 "var CHAIN_UNIT='things',CHAIN_END='!';",
 'var CON=' + J(CON) + ';',
 '',
 '/* sorting: the time of each card (before, now, later) */',
 '''var TM={past:{en:'before',fr:'avant',clue:'"Yesterday", "last", "played", and "went" are about before.',cluefr:'« Yesterday », « last », « played » et « went » parlent d\\'avant.'},now:{en:'now',fr:'maintenant',clue:'There is no "yesterday" and no "going to" here: it is about now.',cluefr:'Ici, il n\\'y a pas de « yesterday » et pas de « going to » : ça parle de maintenant.'},future:{en:'later',fr:'plus tard',clue:'"Tomorrow", "this summer", "one day", and "I am going to" are about later.',cluefr:'« Tomorrow », « this summer », « one day » et « I am going to » parlent de plus tard.'}};
var SORT={zones:[{id:'past',cls:'a',em:'⏪',name:'Before: yesterday, last week',fr:'avant : hier, la semaine dernière'},{id:'now',cls:'m',em:'▶️',name:'Now: today, every day',fr:'maintenant : aujourd\\'hui, tous les jours'},{id:'future',cls:'e',em:'⏩',name:'Later: tomorrow, this summer, one day',fr:'plus tard : demain, cet été, un jour'}],
 ok:function(it){return [it.t];},
 right:function(it,ok){var t=TM[it.t];return '✅ Yes! "'+it.w+'" is about '+t.en+'. Now answer Mimi: '+it.s+'<span class="fr">Oui ! Ça parle de : '+t.fr+'. Maintenant, réponds à Mimi : '+it.sfr+'</span>';},
 wrong:function(it,z){var t=TM[it.t];return '🤔 Hmm… Look at the words: "'+it.w+'" '+t.clue+' Try again!<span class="fr">Regarde bien les mots. '+t.cluefr+' Essaie encore !</span>';},
 doneMsg:'Now tell me three things about YOU: one about before, one about now, and one about later!<span class="fr">Maintenant, dis-moi trois choses sur TOI : une sur avant, une sur maintenant et une sur plus tard !</span>'};''',
 '',
 '/* critical thinking: intruder + one order (round 1 = how to do a show, round 2 = the timeline) */',
 rows('FIX', FIX),
 '',
 '/* true or silly: a quiz on the whole year; every TRUE sentence is a real fact */',
 rows('TS', TS),
 '',
 '/* sound spot: final M (am) against final N (an) */',
 'var SND=' + J(SND) + ';',
 'var TWISTER=' + J("My name is Mimi, and I am at home with my mom!") + ';',
 '',
 '/* would you rather */',
 rows('WY', WY),
 '',
 '/* big talk = THE SHOW. Each box label holds her sentence starters; each choice is a thing she can talk about,',
 '   and the voice asks Mimi\'s question for it. Part 4 is the stretch: two or three linked sentences. */',
 rows('SB', SB),
 '',
 '/* My English Book, last page: three opinions she taps */',
 rows('BOOK', BOOK),
])
