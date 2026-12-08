from lib import *
ZPH = "Say it. Jonathan types."
def ZF(*a, **k):
    k.setdefault("ph", ZPH); return F(*a, **k)
def ZSP(clue, word, tip):
    d = SP(clue, word, tip); d["placeholder"] = ZPH; return d
def para(title, *ps):
    return PV(f"<b>{title}</b><br>" + "<br><br>".join(ps))
P1 = "(1) When Martin Luther King Jr. was a boy, unfair laws kept Black people and white people apart in many Southern states. (2) He was born in Atlanta, Georgia, in 1929. (3) Black children and white children had to go to separate schools. (4) Black families were kept out of many restaurants, parks and pools."
P2 = "(5) Dr. King grew up to be a minister, and he led a peaceful movement to change those laws. (6) In Montgomery, Alabama, he helped lead thousands of people who stopped riding the city buses for more than a year to protest unfair rules. (7) In 1963, he spoke to about 250,000 people in Washington, D.C., about his dream of a fair country. (8) He taught that protests must stay peaceful, even when others were cruel. (9) He won the Nobel Peace Prize in 1964."
P3 = "(10) Americans still honor Dr. King and his work today. (11) He was killed in 1968, when he was 39 years old. (12) Laws passed in 1964 and 1965 still protect people's civil rights. (13) The third Monday of January is a national holiday in his name. (14) Many people spend the day helping in their communities."
K1 = para("Remembering Dr. King · paragraph 1", P1)
K2 = para("Remembering Dr. King · paragraph 2", P2)
K3 = para("Remembering Dr. King · paragraph 3", P3)
KALL = para("Remembering Dr. King", P1, P2, P3)
GARDEN = para("Grandpa's Garden", "(1) Grandpa's garden takes work every day. (2) He pulls weeds before breakfast. (3) He waters each row by hand. (4) He checks the leaves for bugs.", "(5) Tomatoes go into Grandma's sauce. (6) Peppers get chopped for omelets. (7) Extra green beans go home with Bailey. (8) All that work fills the family's kitchens with fresh food.")
BATH2 = para("Bath Day", "(1) Bath day starts with getting ready. (2) Bailey sets out two towels. (3) Mom fills the tub with warm water.", "(4) Then the hard part begins: washing two wiggly dogs. (5) River tries to jump out of the tub. (6) Cam shakes water all over the walls.")
GAME2 = para("Friday Game Night", "(1) Friday game night takes teamwork to set up. (2) Dad makes a big bowl of popcorn. (3) Mom clears the kitchen table. (4) Bailey picks the first game.", "(5) Then the games get loud and silly. (6) Dad sings when he is winning. (7) Mom laughs so hard that she drops her cards. (8) River and Cam bark every time someone cheers.")
GMSG = PV("<b>A message from Grandma</b><br>(1) I can't wait for Saturday! (2) Grandpa is bringing tomatoes from the garden. (3) I am bringing my banana bread. (4) We will be there by noon, so don't eat lunch without us!")
KIT = para("The Storm Kit", "(1) A storm kit has the things a family needs if the power goes out. (2) Flashlights and extra batteries help everyone see at night. (3) Bottled water and canned food last a long time. (4) A small radio brings news about the storm.", "(5) Pets need supplies in the kit, too. (6) Pack food and water for each animal for several days. (7) Add a leash and a copy of each pet's shot records. (8) A favorite toy can help a nervous dog stay calm.")
DOGS2 = para("River and Cam", "(1) River is the watchdog of the house. (2) River barks when a car pulls into the driveway. (3) River sits by the front window for hours. (4) River even growls at the mail truck.", "(5) Cam is the family clown. (6) Cam chases tennis balls into the bushes. (7) Cam steals socks from the laundry basket. (8) Cam naps upside down on the couch.")
PANCAKE = para("Pancake Saturday", "(1) Dad's pancakes start with a careful plan. (2) He sets out the flour, eggs and milk the night before. (3) He heats the pan until a drop of water dances on it. (4) He pours each pancake the same size.", "(5) Mom adds blueberries. (6) Bailey stacks three and pours on syrup. (7) Grandpa likes his plain with a little butter. (8) Everyone in the family has a favorite way to eat them.")
MARKET = para("The Farmers Market", "(1) One table is piled with strawberries. (2) A farmer sells eggs from her own hens. (3) Jars of honey shine in the sun. (4) The Saturday farmers market is full of fresh food.", "(5) The market is also a place to see friends. (6) Bailey's friend Maya helps at her aunt's flower stand. (7) Grandma stops to talk with every neighbor. (8) Even River and Cam get pats from people walking by.")
ROOF = "Dr. King led a peaceful movement to change unfair laws, and Americans still honor him today."

WORDS = [
 {"word": "paragraph", "pos": "noun", "emoji": "📄", "meaning": "A group of sentences about one idea. A new paragraph starts on a new line.", "example": "The text about Dr. King has three <b>paragraphs</b>."},
 {"word": "relevant", "pos": "adjective", "emoji": "🔗", "meaning": "Connected to the main idea. It matters for what you are talking about.", "example": "A <b>relevant</b> detail helps explain the main idea."},
 {"word": "minor", "pos": "adjective", "emoji": "🔹", "meaning": "Small and less important.", "example": "The city where Dr. King was born is a <b>minor</b> detail in this text."},
 {"word": "civil rights", "pos": "noun", "emoji": "⚖️", "meaning": "The rights every person has to be treated fairly and equally under the law.", "example": "Dr. King worked for <b>civil rights</b> for all Americans."},
 {"word": "equality", "pos": "noun", "emoji": "🤝", "meaning": "When everyone has the same rights and is treated the same way.", "example": "Dr. King wanted <b>equality</b> for people of every skin color."},
 {"word": "protest", "pos": "verb", "emoji": "🪧", "meaning": "To show in public that you think something is wrong.", "example": "People walked instead of riding the bus to <b>protest</b> unfair rules."},
 {"word": "honor", "pos": "verb", "emoji": "🕊️", "meaning": "To show great respect for someone.", "example": "We <b>honor</b> Dr. King with a holiday every January."},
]
def joinq(first, second, word, kind, z=False):
    f = ZF if z else F
    lead = "Say" if z else "Type"
    means = {"and": "adds one more thing", "but": "shows a difference or a surprise", "so": "shows what happened because of the first part", "or": "shows a choice"}[word]
    return f(f"{first}, ____ {second}<br>({lead} the joining word that shows <b>{kind}</b>: and, but, so, or.)", [word], f"<b>{word}</b> {means}: {first}, {word} {second}", f"Think about how the two parts fit together. Which word shows {kind}?")
def comma_mcq(first, joiner, second, pos, q="Which compound sentence is written correctly?"):
    good = (f"{first}, {joiner} {second}", None)
    bad = [(f"{first} {joiner} {second}", f"It needs a comma before <b>{joiner}</b>."), (f"{first} {joiner}, {second}", f"The comma goes before <b>{joiner}</b>, not after it."), (f"{first}, {second}", "A comma alone cannot join two sentences. It needs a joining word, too.")]
    bad.insert(pos, good)
    return M(q, bad, f"Two complete sentences are joined with a comma and then <b>{joiner}</b>.")

teach = [
 {"type": "hello", "title": "Main Ideas, Paragraph by Paragraph",
  "text": "<b>Happy Martin Luther King Jr. Day!</b> Today the whole country remembers Dr. King. You will read about him and find the main idea of <b>each paragraph</b> and of the <b>whole text</b>.",
  "visual": {"kind": "emoji", "text": "🕊️📄🏠"},
  "notes": {"do": "Share your screen. Check that she has next to her: the printed Lesson 20 Packet you sent home on Thursday (page 1 has the Dr. King text), a pencil, one blank sheet of paper, a highlighter or crayon, her spelling list and her book. Keep your whiteboard in view of your camera. If the packet is missing, she reads the text from your shared screen and does everything out loud.",
            "say": "\"Happy Martin Luther King Jr. Day, Bailey. Today is a holiday that honors a real person, so today's reading is about him. On Thursday every text was one short paragraph. Today the text has three.\"",
            "ask": "\"How did Thursday night's Show What You Know go?\" (Check her Lesson 19 score and weekend work before class.) Warm-up out loud: \"What is the difference between a topic and a main idea?\" \"Is the main idea always the first sentence?\" Then: \"What do you already know about Dr. King?\""}},
 {"type": "talk", "kick": "Book Talk", "title": "A part and the whole", "text": "Think about <i>How to Train Your Dragon</i>.",
  "prompts": ["Tell what happened in the part you read since Thursday.", "Pick one page you liked. What is that one page <b>mostly</b> about?", "Now the whole chapter: what is it mostly about? Is that a bigger answer than the one for your page?"],
  "starters": ["Since Thursday, …", "This page is mostly about …", "The whole chapter is mostly about …"],
  "notes": {"do": "6 minutes. She holds the book up to the camera and reads one line from her page.",
            "ask": "\"Which answer is bigger: the page or the chapter? Why?\"",
            "listen": "The chapter answer covers more than the page answer. Name it: \"A part has its own main idea, and the whole has a bigger one. That is today's lesson.\""}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it out loud", "text": "Turn your spelling list face down. Listen to the clue. Spell the whole word out loud, one letter at a time. Jonathan types what you say.",
  "items": [
   ZSP("Not fair: ____ &nbsp;(prefix <b>un-</b>)", "unfair", "un + fair."),
   ZSP("Full of peace: ____ &nbsp;(suffix <b>-ful</b>)", "peaceful", "peace + ful. The suffix -ful has one L."),
   ZSP("A group of people working together to change something is a ____. &nbsp;(move + suffix <b>-ment</b>)", "movement", "move + ment. Keep the e in move."),
   ZSP("Not able to rest or stay still: ____ &nbsp;(suffix <b>-less</b>)", "restless", "rest + less. Two s's at the end."),
   M("Only one of these spelling words is spelled right. Which one?", [("peacefull", "The suffix -ful has only one L: peaceful."), ("enjoyible", "The suffix is -able: enjoyable."), ("misread", None), ("movment", "Keep the e in move: movement.")], "<b>misread</b> = mis + read. The others each have a mistake in the word part.")],
  "notes": {"do": "Read each clue out loud. She spells letter by letter; you type exactly what she says, mistakes too, so she sees the result. She holds her list face down.",
            "say": "\"Three of these words are in the text we are about to read: unfair, peaceful and movement. Watch for them.\"",
            "listen": "unfair, peaceful, movement, restless; then misread is the one spelled right. Note any miss for tomorrow's spelling check."}},
 {"type": "learn", "kick": "Word and Sentence Workshop", "title": "Pick the right joining word", "text": "The joining word shows how the two sentences fit together.",
  "steps": [
   {"text": "<b>and</b> adds one more thing: Mom washed the car<b>, and</b> Dad dried it."},
   {"text": "<b>but</b> shows a difference or a surprise: Cam loves the bath<b>, but</b> River hides from it."},
   {"text": "<b>so</b> shows what happened because of the first part: It started to rain<b>, so</b> Dad carried the cushions inside."},
   {"text": "<b>or</b> shows a choice: We can walk to the park<b>, or</b> we can play in the yard."}],
  "tip": "The comma still goes before the joining word.",
  "notes": {"do": "Write <b>and · but · so · or</b> on your whiteboard and keep it on camera.",
            "ask": "After each step: \"Make your own sentence about River or Cam with that joining word.\"",
            "listen": "Two complete sentences and a joining word that fits the meaning. On Thursday she used only <i>and</i>; today she chooses."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Which joining word?", "text": "Read the sentence out loud with the word that fits. Jonathan types it.",
  "items": [
   joinq("River heard the doorbell", "River barked.", "so", "what happened because of the first part", z=True),
   joinq("Bailey wanted to keep reading", "it was time for dinner.", "but", "a difference or a surprise", z=True),
   joinq("Grandma can bring a pie", "she can bring banana bread.", "or", "a choice", z=True)],
  "notes": {"do": "She reads the whole sentence out loud with her word, saying \"comma\" at the pause. You type the word.",
            "listen": "so, but, or. If she says <i>and</i> for everything, ask: \"Does it just add, or does it show a reason, a surprise or a choice?\""}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Jonathan flips each card. Read it out loud. Then use it in your own sentence.", "words": WORDS,
  "notes": {"do": "Flip one card at a time on your screen. She reads each card and makes her own sentence.",
            "say": "\"Paragraph, relevant and minor are reading words. Civil rights, equality, protest and honor are the words you need to understand Dr. King.\"",
            "ask": "\"What is something that would be unfair at a game? What would equality look like?\" \"Who is someone you honor?\"",
            "listen": "<i>Relevant</i>: it connects. <i>Minor</i>: small, less important. <i>Protest</i> here means showing in public that something is wrong; Dr. King's protests were peaceful."}},
 {"type": "learn", "kick": "Learn", "title": "Rooms and a roof", "text": "Longer texts are split into <b>paragraphs</b>. Each paragraph has its own main idea. The whole text has one big main idea, too.",
  "steps": [
   {"text": "Think of a house. Each paragraph is a <b>room</b>. Each room has its own main idea."},
   {"text": "The main idea of the whole text is the <b>roof</b>. It covers every room."},
   {"text": "Today's text has three paragraphs. You will find three room ideas. Then you will build the roof."}],
  "tip": "A roof that covers only one room is too small.",
  "notes": {"do": "Hands-on at home: on her blank paper she draws a house with three rooms side by side and a big roof on top, and holds it up to the camera. Draw the same house on your whiteboard.",
            "ask": "\"On Thursday the table had a top and legs. Today each room is like one small table. What is the roof?\"",
            "listen": "The roof is the main idea of the whole text. It has to cover all the rooms."}},
 {"type": "tap", "kick": "Read and find", "title": "Paragraph 1: when he was a boy", "text": "Read paragraph 1 out loud. Say your answers. Jonathan taps and types.", "visual": K1,
  "items": [
   M("What is the main idea of <b>paragraph 1</b>?", [("Dr. King was born in Atlanta in 1929.", "That is one detail. The other sentences do not tell more about Atlanta."), ("When Dr. King was a boy, unfair laws kept Black people and white people apart.", None), ("Schools are important.", "The paragraph does not say that."), ("Dr. King won a famous prize.", "That is in paragraph 2, and it is a detail.")], "Sentence 1 states it. The schools, restaurants, parks and pools are examples of how the laws kept people apart."),
   ZF("Children were kept apart at school. Which sentence <b>proves</b> it? Say its number.", N(3), "Sentence 3: Black children and white children had to go to separate schools.", "Find the sentence about schools.")],
  "notes": {"do": "She reads the paragraph out loud from her packet. After the first question she underlines sentence 1 with her highlighter and writes a few words in room 1 of her house (\"unfair laws kept people apart\"), then holds it up.",
            "say": "Say it plainly: \"These laws were real, and they were wrong. They treated people unfairly because of the color of their skin. Dr. King grew up living under them.\"",
            "ask": "\"How would you feel if a law said you could not go to the park near your house?\"",
            "listen": "Main idea = sentence 1; proof = sentence 3. Give her room to react to the history before you move on."}},
 {"type": "tap", "kick": "Read and find", "title": "Paragraph 2: what he did", "text": "Read paragraph 2 out loud. Say your answers. Jonathan taps and types.", "visual": K2,
  "items": [
   M("What is the main idea of <b>paragraph 2</b>?", [("Dr. King gave a speech in Washington, D.C.", "That is one detail about how he led the movement."), ("Dr. King won a prize in 1964.", "That is one detail."), ("City buses were important in Alabama.", "That is not what the paragraph is mostly about."), ("Dr. King led a peaceful movement to change unfair laws.", None)], "Sentence 5 states it. The buses, the speech, the teaching and the prize all tell more about his peaceful movement."),
   ZF("Dr. King did not want anyone to fight back with violence. Which sentence <b>proves</b> it? Say its number.", N(8), "Sentence 8: He taught that protests must stay peaceful, even when others were cruel.", "Find the sentence about what he taught."),
   ZF("Sentence 5 is a <b>compound sentence</b>. What is its joining word?", ["and"], "Dr. King grew up to be a minister<b>, and</b> he led a peaceful movement to change those laws.", "Look right after the comma in sentence 5.")],
  "notes": {"do": "She reads the paragraph out loud, underlines sentence 5 and writes in room 2 (\"led a peaceful movement\").",
            "ask": "\"Find two of your spelling words in this paragraph.\" (peaceful, movement; unfair is here too.) \"What does it mean that people stopped riding the buses to protest?\"",
            "listen": "Main idea = sentence 5; proof = sentence 8; joining word <i>and</i>. If she picks the speech as the main idea, ask: \"Do the bus sentence and the prize sentence tell more about the speech?\""}},
 {"type": "tap", "kick": "Read and find", "title": "Paragraph 3: why we remember", "text": "Read paragraph 3 out loud. Say your answers. Jonathan types.", "visual": K3,
  "items": [
   ZF("Which sentence <b>states</b> the main idea of paragraph 3? Say its number.", N(10), "Sentence 10: Americans still honor Dr. King and his work today. The laws, the holiday and the helping all tell how.", "Which sentence do the others tell more about?"),
   ZF("Today is the third Monday of January. Which sentence <b>proves</b> that today is a holiday? Say its number.", N(13), "Sentence 13: The third Monday of January is a national holiday in his name.", "Find the sentence about a Monday.")],
  "notes": {"do": "She reads the paragraph out loud, underlines sentence 10 and writes in room 3 (\"Americans still honor him\").",
            "say": "If she asks about sentence 11, answer honestly and simply: \"Yes. A man who hated what Dr. King stood for shot him. People were heartbroken. His work went on, and that is why we still honor him.\"",
            "listen": "Main idea = sentence 10; proof = sentence 13."}},
 {"type": "learn", "kick": "Learn", "title": "Now build the roof", "text": "Put the three room ideas together. What does the <b>whole text</b> mostly say?",
  "steps": [
   {"text": "<b>Room 1:</b> Unfair laws kept Black people and white people apart."},
   {"text": "<b>Room 2:</b> Dr. King led a peaceful movement to change those laws."},
   {"text": "<b>Room 3:</b> Americans still honor Dr. King today."},
   {"text": "<b>The roof:</b> one sentence that covers all three rooms.", "visual": {"kind": "bigtext", "text": ROOF, "sub": "the main idea of the whole text"}}],
  "tip": "The roof is a compound sentence: two big ideas joined with a comma and <b>and</b>.",
  "notes": {"do": "Before you reveal the last step, she says her own roof sentence and writes it on the roof of her house. Then compare it with the one on the screen.",
            "ask": "\"Does your roof cover room 1? Room 2? Room 3?\"",
            "listen": "Her own words are fine if they cover the unfair laws, his peaceful work and how he is honored. No sentence in the text says all of it, so this main idea is implied."}},
 {"type": "tap", "kick": "Guided practice", "title": "Which roof fits?", "text": "Say your answer. Jonathan taps.",
  "items": [
   M("Which sentence is the best main idea for the <b>whole text</b>?", [("Unfair laws kept people apart.", "That roof covers only paragraph 1."), ("Dr. King was a minister who was born in Atlanta.", "Those are two small details, not the main idea."), (ROOF, None), ("Many famous Americans have holidays.", "Too big. The text is about one person.")], "It covers all three paragraphs: the unfair laws, his peaceful movement, and how he is honored today."),
   M("Lena says the main idea of the whole text is: <b>The third Monday of January is a holiday.</b> What should you tell her?", [("That is right, because it is in the text.", "Being in the text is not enough. A main idea must cover the whole text."), ("That is too small. It is one detail in paragraph 3.", None), ("That is too big. Pick a smaller sentence.", "It is already small. It covers one sentence."), ("That is the topic.", "A topic is a word or two. This is a sentence, but it is only a detail.")], "The holiday is one detail that supports the main idea of paragraph 3.")],
  "notes": {"ask": "\"What would you tell Lena to do next time?\" (Check every paragraph. The roof has to cover them all.)",
            "listen": "She explains too small with the house: it covers part of one room."}},
 {"type": "learn", "kick": "Learn", "title": "Key detail or just interesting?", "text": "Details do not all matter the same. A <b>key detail</b> is <b>relevant</b>: it helps explain the main idea. A <b>minor</b> detail is true and interesting, but the main idea stands without it.",
  "steps": [
   {"text": "The test: cover the detail. Is the main idea harder to understand without it?"},
   {"text": "<b>He helped lead thousands of people who stopped riding the buses.</b> Key. It shows HOW he led a peaceful movement."},
   {"text": "<b>He was born in Atlanta, Georgia, in 1929.</b> True and interesting, but minor. The main idea stands without it."}],
  "tip": "Ask: does this detail help explain the main idea, or is it just a fact about the topic?",
  "notes": {"do": "On her packet she puts a small star next to sentence 6 and a small circle next to sentence 2.",
            "ask": "\"Is a minor detail wrong? Is it boring?\" (No. It is true and can be interesting. It just is not holding up the main idea.)",
            "listen": "Minor does not mean false or boring. It means the main idea does not need it."}},
 {"type": "sort", "kick": "Sort it", "title": "Does it matter to the main idea?", "text": "The main idea: <b>" + ROOF + "</b><br>Read each detail out loud. Say the box. Jonathan taps.",
  "buckets": ["🔑 Key detail<br><small>helps explain the main idea</small>", "✨ Just interesting<br><small>true, but minor</small>"],
  "items": [
   {"text": "He taught that protests must stay peaceful.", "b": 0, "why": "It explains what kind of movement he led: a peaceful one.", "hint": "Does it tell more about the peaceful movement?"},
   {"text": "His father was a minister, too.", "b": 1, "why": "True and interesting, but the main idea stands without it.", "hint": "Cover it. Is the main idea harder to understand?"},
   {"text": "The third Monday of January is a national holiday in his name.", "b": 0, "why": "It shows one way Americans still honor him.", "hint": "Does it tell how people honor him today?"},
   {"text": "He started college when he was only 15 years old.", "b": 1, "why": "An amazing fact, but it is not about the movement or about honoring him.", "hint": "Is it about changing unfair laws or honoring him?"},
   {"text": "He helped lead thousands of people who stopped riding the buses to protest unfair rules.", "b": 0, "why": "It shows how he led people to change unfair rules without violence.", "hint": "Does it tell more about the peaceful movement?"},
   {"text": "He was born in Atlanta, Georgia.", "b": 1, "why": "True, but minor for this main idea.", "hint": "Cover it. Is the main idea harder to understand?"}],
  "done": "A key detail helps explain the main idea. A minor detail is true, but the main idea stands without it.",
  "notes": {"do": "She reads each detail out loud, says the box and says why; you tap it.",
            "say": "\"Two of these facts are not in your text: his father was a minister, and he started college at 15. Both are true.\"",
            "listen": "Her reason matters more than the box: \"It tells how he led the movement\" or \"It is true, but the main idea does not need it.\""}},
 {"type": "tap", "kick": "Reading proof", "title": "Point to the proof", "text": "Look at the whole text. Find the sentence that proves each answer. Say its number. Jonathan types.", "visual": KALL,
  "items": [
   ZF("Dr. King's peaceful work was honored around the world while he was alive. Which sentence <b>proves</b> it? Say its number.", N(9), "Sentence 9: He won the Nobel Peace Prize in 1964.", "Look in paragraph 2 for an award."),
   ZF("A very large crowd came to hear Dr. King speak. Which sentence <b>proves</b> it? Say its number.", N(7), "Sentence 7: In 1963, he spoke to about 250,000 people in Washington, D.C.", "Look for a big number of people."),
   M("Which sentence best <b>proves</b> that Americans still honor Dr. King today?", [("He was born in Atlanta, Georgia, in 1929.", "That tells where and when he was born."), ("Black children and white children had to go to separate schools.", "That tells about the unfair laws long ago."), ("The third Monday of January is a national holiday in his name.", None), ("He grew up to be a minister.", "That tells about his job, not about today.")], "A national holiday in his name is a way the whole country honors him every year.")],
  "notes": {"do": "She finds each sentence on her packet, puts her finger on it and holds the page up to the camera before she says the number.",
            "listen": "9, 7, and the holiday sentence (13). Proof means pointing to the words."}},
 {"type": "tap", "kick": "Word work", "title": "Words in action", "text": "Say your answer. Jonathan types or taps.",
  "items": [
   ZF("A detail that connects to the main idea and helps explain it is ____. (Use a word from your word cards.)", ["relevant"], "<i>Relevant</i> means connected to the main idea.", "It starts with rel-."),
   M("To <b>protest</b> something means to…", [("show in public that you think it is wrong", None), ("pretend it is not happening", "A protest is the opposite of ignoring something."), ("agree with it", "People protest things they think are wrong."), ("forget about it", "A protest makes people pay attention.")], "<i>Protest</i> means to show in public that you think something is wrong. Dr. King's protests were peaceful."),
   ZF("The rights every person has to be treated fairly under the law are called ____ rights. (Use a word from your word cards.)", ["civil", "civil rights"], "<i>Civil rights</i> are the rights every person has to be treated fairly and equally under the law.", "It starts with civ-.")],
  "notes": {"ask": "\"Use <i>honor</i> in a sentence about today.\" \"Use <i>minor</i> in a sentence about a detail in the text.\"",
            "listen": "She uses each word correctly in her own sentence."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go", "text": "On your own. No help this time. Say each answer. Jonathan types or taps.", "visual": GARDEN,
  "items": [
   ZF("Which sentence <b>states</b> the main idea of <b>paragraph 2</b>? Say its number.", N(8), "Sentence 8: All that work fills the family's kitchens with fresh food. It comes last in the paragraph.", "Which sentence do sentences 5, 6 and 7 tell more about?"),
   M("Which is the best main idea for the <b>whole text</b>?", [("Grandpa pulls weeds before breakfast.", "That is one detail in paragraph 1."), ("Grandpa's garden takes work every day.", "That covers only paragraph 1."), ("Gardens are nice.", "Too big, and the text does not say that."), ("Grandpa's garden takes work every day, but it gives the family fresh food.", None)], "It covers both paragraphs: the daily work and the fresh food. It is a compound sentence joined with <b>but</b>."),
   ZF("Bailey's family gets some of the food. Which sentence <b>proves</b> it? Say its number.", N(7), "Sentence 7: Extra green beans go home with Bailey.", "Find the sentence with Bailey's name.")],
  "notes": {"do": "She reads the text to herself from your screen and answers alone; you only type and tap.",
            "listen": "8; the compound sentence with <i>but</i>; 7. If she picks the paragraph 1 sentence for the whole text, reteach \"a roof must cover every room\" tomorrow."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan before Tuesday", "text": "Each paragraph has its own main idea. The main idea of the whole text covers them all. Next is <b>Lesson 21</b>, on Tuesday, in person.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and 10 minutes of reading."},
   {"text": "<b>Tuesday night:</b> page 2 of the Lesson 19 Packet."},
   {"text": "<b>Wednesday:</b> the Lesson 20 Practice, the Lesson 20 Packet and the Reading Power lesson."}],
  "tip": "Keep your house drawing and your spelling list. Bring both on Tuesday. Your spelling check is on Tuesday.",
  "notes": {"do": "Share the course page and go through the Lesson 20 task list with her (and with Tia if she is there). Lesson 21 is Tuesday, in person.",
            "say": "\"Tonight is short on purpose: the After-class lesson and 10 minutes of reading. Tomorrow I see you in person, and you get your spelling check on the 8 words.\"",
            "ask": "\"In one sentence: why do we remember Dr. King today?\""}},
]

set1 = [
 M("<b>River and Cam</b>: what is the main idea of <b>paragraph 1</b>?", [("River growls at the mail truck.", "That is one detail."), ("River is the watchdog of the house.", None), ("River and Cam are very different dogs.", "That covers the whole text, not just paragraph 1."), ("Cam is the family clown.", "That is the main idea of paragraph 2.")], "Barking at cars, sitting at the window and growling at the truck all show River is a watchdog.", vis=DOGS2),
 F("<b>River and Cam</b>: which sentence states the main idea of <b>paragraph 2</b>? Type its number.", N(5), "Sentence 5: Cam is the family clown.", "Which sentence do sentences 6, 7 and 8 tell more about?", vis=DOGS2),
 M("<b>River and Cam</b>: which is the best main idea for the <b>whole text</b>?", [("River barks at cars.", "That is one detail."), ("Cam is the family clown.", "That covers only paragraph 2."), ("Dogs make good pets.", "Too big. The text is about these two dogs."), ("River guards the house, but Cam makes everyone laugh.", None)], "It covers both paragraphs, and <b>but</b> shows how the two dogs are different.", vis=DOGS2),
 F("River <b>barks</b> at cars in the driveway. Which sentence in <b>River and Cam</b> proves it? Type its number.", N(2), "Sentence 2: River barks when a car pulls into the driveway.", "Find the sentence with the word <i>barks</i>.", vis=DOGS2),
 F("Cam takes things that are not toys. Which sentence in <b>River and Cam</b> proves it? Type its number.", N(7), "Sentence 7: Cam steals socks from the laundry basket.", "Find the sentence about socks.", vis=DOGS2),
 M("The main idea of paragraph 1 is that <b>River is a watchdog</b>. Which new sentence would be <b>just interesting</b>, not a key detail?", [("River barks when someone knocks.", "That shows River acting like a watchdog. It is a key detail."), ("River's ears go up at every sound.", "That shows River listening and watching. It is a key detail."), ("River has a white spot on one paw.", None), ("River watches the yard from the porch.", "That shows River acting like a watchdog. It is a key detail.")], "A white spot is a fun fact, but it does not help explain that River is a watchdog."),
 F("The main idea is that River is a watchdog. <i>River barks at strangers</i> is connected to that idea and matters to it. That makes it a ____ detail. (Use a word from today's word cards. It starts with r.)", ["relevant"], "<i>Relevant</i> means connected to the main idea.", "It starts with rel-."),
 SC("The ref gave only one team a turn. That was ____.", "un-", "unfair", "un + fair"),
 joinq("Cam wanted to play", "River wanted to nap.", "but", "a difference"),
 M("To <b>honor</b> someone means to…", [("show great respect for that person", None), ("forget about that person", "That is the opposite."), ("argue with that person", "Honor is about respect."), ("look just like that person", "Honor is about respect, not looks.")], "<i>Honor</i> means to show great respect."),
]
set2 = [
 M("<b>Pancake Saturday</b>: what is the main idea of <b>paragraph 1</b>?", [("Dad heats the pan.", "That is one detail."), ("Everyone has a favorite way to eat pancakes.", "That is the main idea of paragraph 2."), ("Dad's pancakes start with a careful plan.", None), ("Pancakes are the best breakfast.", "The text does not say that.")], "Setting things out, heating the pan and pouring the same size are all parts of his careful plan.", vis=PANCAKE),
 F("<b>Pancake Saturday</b>: which sentence states the main idea of <b>paragraph 2</b>? Type its number.", N(8), "Sentence 8. It comes last: everyone in the family has a favorite way to eat them.", "Which sentence do sentences 5, 6 and 7 tell more about?", vis=PANCAKE),
 M("<b>Pancake Saturday</b>: which is the best main idea for the <b>whole text</b>?", [("Dad makes pancakes with care, and everyone enjoys them in a different way.", None), ("Mom adds blueberries.", "That is one detail."), ("Dad's pancakes start with a careful plan.", "That covers only paragraph 1."), ("Breakfast is important.", "Too big. The text is about one family's pancakes.")], "It covers both paragraphs: how Dad makes them and how the family eats them.", vis=PANCAKE),
 F("Dad gets ready ahead of time. Which sentence in <b>Pancake Saturday</b> proves it? Type its number.", N(2), "Sentence 2: He sets out the flour, eggs and milk the night before.", "Find the words <i>the night before</i>.", vis=PANCAKE),
 F("Someone eats pancakes with no fruit and no syrup. Which sentence in <b>Pancake Saturday</b> proves it? Type its number.", N(7), "Sentence 7: Grandpa likes his plain with a little butter.", "Find the word <i>plain</i>.", vis=PANCAKE),
 M("The main idea of paragraph 1 is that <b>Dad's pancakes start with a careful plan</b>. Which new sentence would be <b>just interesting</b>, not a key detail?", [("He measures the milk twice.", "That shows care. It is a key detail."), ("He waits until the pan is hot.", "That is part of his plan. It is a key detail."), ("He wipes the pan between batches.", "That shows care. It is a key detail."), ("People have eaten pancakes for thousands of years.", None)], "It is a fun fact about pancakes, but it does not help explain Dad's careful plan."),
 F("The text is about how Dad plans his pancakes. The color of his apron is a small detail that does not matter much. It is a ____ detail. (Use a word from today's word cards. It starts with m.)", ["minor"], "<i>Minor</i> means small and less important.", "It starts with mi-."),
 SC("No one was shouting, and the lake was still. The morning was ____.", "-ful", "peaceful", "peace + ful"),
 joinq("The pan was hot", "Dad poured the batter.", "so", "what happened because of the first part"),
 M("Which one is a peaceful <b>protest</b>?", [("Shouting at a friend during a game", "That is an argument. It is not a public protest, and it is not peaceful."), ("Marching with signs to show that a rule is unfair", None), ("Following a rule you like", "A protest shows that you think something is wrong."), ("Breaking a window because you are angry", "That is not peaceful.")], "A peaceful <i>protest</i> shows in public that something is wrong, without hurting anyone."),
]
set3 = [
 M("<b>The Farmers Market</b>: what is the main idea of <b>paragraph 1</b>?", [("The Saturday farmers market is full of fresh food.", None), ("A farmer sells eggs from her own hens.", "That is one detail."), ("The market is also a place to see friends.", "That is the main idea of paragraph 2."), ("Honey comes from bees.", "The paragraph does not say that.")], "Strawberries, eggs and honey are all examples of fresh food. Sentence 4 states it.", vis=MARKET),
 F("<b>The Farmers Market</b>: which sentence states the main idea of <b>paragraph 2</b>? Type its number.", N(5), "Sentence 5: The market is also a place to see friends.", "Which sentence do sentences 6, 7 and 8 tell more about?", vis=MARKET),
 M("<b>The Farmers Market</b>: which is the best main idea for the <b>whole text</b>?", [("Maya helps at a flower stand.", "That is one detail."), ("The farmers market is full of fresh food.", "That covers only paragraph 1."), ("The farmers market has fresh food, and it is a good place to see friends.", None), ("Stores sell food.", "Too big, and the text is not about stores.")], "It covers both paragraphs: the food and the friends.", vis=MARKET),
 F("You can buy something sweet in a jar. Which sentence in <b>The Farmers Market</b> proves it? Type its number.", N(3), "Sentence 3: Jars of honey shine in the sun.", "Find the sentence about jars.", vis=MARKET),
 F("The dogs come along to the market. Which sentence in <b>The Farmers Market</b> proves it? Type its number.", N(8), "Sentence 8: Even River and Cam get pats from people walking by.", "Find the sentence that names the dogs.", vis=MARKET),
 M("The main idea of paragraph 1 is that <b>the market is full of fresh food</b>. Which new sentence would be <b>just interesting</b>, not a key detail?", [("A baker sells warm bread.", "That is another fresh food. It is a key detail."), ("The parking lot was paved last year.", None), ("Fresh corn is stacked in a wagon.", "That is another fresh food. It is a key detail."), ("One stand has tomatoes picked that morning.", "That is another fresh food. It is a key detail.")], "The parking lot has nothing to do with fresh food."),
 F("<b>The Farmers Market</b> has two blocks of sentences with a space between them. Each block is one ____. (Use a word from your word cards.)", ["paragraph"], "A <i>paragraph</i> is a group of sentences about one idea.", "It starts with par-.", vis=MARKET),
 SC("Many people worked together for years to change the law. Their work was called a ____.", "-ment", "movement", "move + ment"),
 joinq("We can buy strawberries", "we can buy peaches.", "or", "a choice"),
 M("<b>Equality</b> means that…", [("one group gets more than the others", "That is the opposite of equality."), ("everyone has to look the same", "Equality is about rights and fair treatment, not looks."), ("only grown-ups have rights", "Equality means everyone."), ("everyone has the same rights and is treated the same way", None)], "<i>Equality</i> means everyone has the same rights and is treated the same way."),
]

slides = [
 {"type": "hello", "title": "On Your Own: Main Ideas, Paragraph by Paragraph", "text": "In class you found the main idea of each paragraph about Dr. King, and then the main idea of the whole text. Now do it on your own. It takes about 25 minutes and ends with <b>Show What You Know</b>.", "visual": {"kind": "emoji", "text": "📄🏠"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone", "text": "Find someone at home. Teach them. Say it out loud before you go on.",
  "prompts": ["Show them your house drawing. Explain the three rooms and the roof.", "Tell them who Dr. King was and why today is a holiday. Use the words <b>equality</b> and <b>honor</b>.", "Explain the difference between a key detail and a <b>minor</b> detail. Give one of each from the Dr. King text."],
  "starters": ["Each room is … and the roof is …", "Dr. King worked for … We honor him because …", "A key detail is … A minor detail is …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": WORDS},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it", "text": "Put your spelling list face down. Read the clue. Type the whole word.",
  "items": [
   SP("To look at something <b>before</b> you read it: ____ &nbsp;(prefix <b>pre-</b>)", "preview", "pre + view. View is spelled v-i-e-w."),
   SP("Something you can enjoy is ____. &nbsp;(suffix <b>-able</b>)", "enjoyable", "enjoy + able. Keep the y."),
   SP("To read something <b>again</b>: ____ &nbsp;(prefix <b>re-</b>)", "reread", "re + read."),
   SP("To read something the <b>wrong</b> way: ____ &nbsp;(prefix <b>mis-</b>)", "misread", "mis + read. Only one s.")]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Which joining word?", "text": "and adds · but shows a difference · so shows a result · or shows a choice",
  "items": [
   joinq("Dad forgot the charcoal", "he drove back to the store.", "so", "what happened because of the first part"),
   joinq("River likes long walks", "Cam would rather nap.", "but", "a difference"),
   joinq("Bailey can set the table", "she can feed the dogs.", "or", "a choice")]},
 {"type": "learn", "kick": "Remember", "title": "Rooms and a roof", "text": "Each paragraph has its own main idea. The whole text has a bigger one.", "visual": BATH2,
  "steps": [
   {"text": "<b>Paragraph 1:</b> Bath day starts with getting ready. (sentence 1)"},
   {"text": "<b>Paragraph 2:</b> The hard part is washing two wiggly dogs. (sentence 4)"},
   {"text": "<b>The whole text:</b> Bath day takes getting ready, and washing the dogs is hard work."}],
  "tip": "A main idea for the whole text must cover every paragraph."},
 {"type": "sort", "kick": "Sort it", "title": "Does it matter to the main idea?", "text": "The main idea: <b>Sea turtles face many dangers from people.</b><br>Tap a card, then tap the box.",
  "buckets": ["🔑 Key detail<br><small>helps explain the main idea</small>", "✨ Just interesting<br><small>true, but minor</small>"],
  "items": [
   {"text": "Bright lights near the beach can lead baby turtles the wrong way.", "b": 0, "why": "People's lights are a danger to turtles.", "hint": "Is it a danger that comes from people?"},
   {"text": "A resting sea turtle can stay underwater for hours.", "b": 1, "why": "Amazing, but it is not a danger.", "hint": "Is it a danger that comes from people?"},
   {"text": "A plastic bag in the water can look like food to a sea turtle.", "b": 0, "why": "People's trash is a danger to turtles.", "hint": "Is it a danger that comes from people?"},
   {"text": "Sea turtles lived on Earth at the time of the dinosaurs.", "b": 1, "why": "True and interesting, but it is not about danger.", "hint": "Cover it. Does the main idea still stand?"},
   {"text": "Fishing nets can trap sea turtles.", "b": 0, "why": "Nets are a danger that comes from people.", "hint": "Is it a danger that comes from people?"},
   {"text": "Some sea turtles swim thousands of miles.", "b": 1, "why": "A fun fact, but the main idea stands without it.", "hint": "Cover it. Does the main idea still stand?"}],
  "done": "A key detail helps explain the main idea. A minor detail is true, but the main idea stands without it."},
 {"type": "tap", "kick": "Your turn", "title": "Friday Game Night", "text": "Read both paragraphs before you answer.", "visual": GAME2,
  "items": [
   M("What is the main idea of <b>paragraph 1</b>?", [("Dad makes a big bowl of popcorn.", "That is one detail."), ("The games get loud and silly.", "That is the main idea of paragraph 2."), ("Game night takes teamwork to set up.", None), ("Popcorn is a good snack.", "The paragraph does not say that.")], "The popcorn, the table and the first game are each one person's part of setting up."),
   F("Which sentence states the main idea of <b>paragraph 2</b>? Type its number.", N(5), "Sentence 5: Then the games get loud and silly.", "Which sentence do sentences 6, 7 and 8 tell more about?"),
   M("Which is the best main idea for the <b>whole text</b>?", [("Game night takes teamwork to set up, and then it gets loud and silly.", None), ("Dad sings when he is winning.", "That is one detail in paragraph 2."), ("Game night takes teamwork to set up.", "That covers only paragraph 1."), ("Games are fun.", "Too big. The text is about one family's game night.")], "It covers both paragraphs with one compound sentence.")]},
 {"type": "tap", "kick": "Reading proof", "title": "A message from Grandma", "text": "This is a real message. Point to the sentence that proves each answer.", "visual": GMSG,
  "items": [
   M("What is this message <b>mostly</b> about?", [("Grandpa grows tomatoes.", "That is one detail."), ("Grandma and Grandpa are coming on Saturday, and they are bringing food.", None), ("Grandma likes banana bread.", "That is one detail."), ("Saturday is a day of the week.", "That does not tell what the message says.")], "Every sentence is about the Saturday visit and what they will bring."),
   F("The family should wait to eat. Which sentence <b>proves</b> it? Type its number.", N(4), "Sentence 4: We will be there by noon, so don't eat lunch without us!", "Find the sentence about lunch."),
   F("Something is coming from a garden. Which sentence <b>proves</b> it? Type its number.", N(2), "Sentence 2: Grandpa is bringing tomatoes from the garden.", "Find the word <i>garden</i>.")]},
 {"type": "tap", "kick": "Word work", "title": "Words in action",
  "items": [
   F("When everyone has the same rights and is treated the same way, that is ____. (Use a word from your word cards.)", ["equality"], "<i>Equality</i> means everyone has the same rights and is treated the same way.", "It starts with eq-."),
   M("Which detail is <b>relevant</b> to the main idea <i>River is a good watchdog</i>?", [("River likes peanut butter.", "That does not connect to being a watchdog."), ("River's bed is blue.", "That does not connect to being a watchdog."), ("River barks when a stranger comes to the door.", None), ("River was a small puppy.", "That does not connect to being a watchdog.")], "<i>Relevant</i> means connected. Barking at a stranger connects to being a watchdog."),
   F("We ____ Dr. King with a holiday every January. (Use a word from your word cards.)", ["honor"], "<i>Honor</i> means to show great respect.", "It starts with h-.")]},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("Use long division: <b>517 ÷ 4</b> = ____ &nbsp; (use R for the remainder)", ["129 R 1", "129R1", "129 r 1", "129 remainder 1", "129 rem 1", "129 r1"], "517 ÷ 4 = 129 R 1. Check: 129 × 4 + 1 = 517.", "Go one step at a time. At the end, whatever is left after the last subtraction is the remainder.", hint="Start: how many 4s fit in 5?", ph="like 12 R 3", vis={"kind": "longdiv", "text": "\n   ____\n4 ) 517"}),
   F("Dad has <b>75 dog treats</b>. He puts <b>8</b> treats in each bag. How many bags can he fill all the way?", ["9", "nine", "9 bags", "nine bags"], "75 ÷ 8 = 9 R 3. Only 9 bags are full; the 3 left over cannot fill another one. Drop the remainder: <b>9 bags</b>.", "Divide first: 75 ÷ 8. Then read the question again: what does it ask for?", hint="Can the leftover treats fill a whole bag? If not, do not count it.")]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]

practice = {"intro": "Three tries on each one, but only your first try counts. Read both paragraphs before you answer. Point to the sentence that proves it.",
 "questions": [
  M("<b>The Storm Kit</b>: what is the main idea of <b>paragraph 1</b>?", [("A small radio brings news about the storm.", "That is one detail."), ("A storm kit has the things a family needs if the power goes out.", None), ("Pets need supplies, too.", "That is the main idea of paragraph 2."), ("Storms are scary.", "The paragraph does not say that.")], "Flashlights, water, food and a radio are all things a family needs with no power.", vis=KIT),
  F("<b>The Storm Kit</b>: which sentence states the main idea of <b>paragraph 2</b>? Type its number.", N(5), "Sentence 5: Pets need supplies in the kit, too.", "Which sentence do sentences 6, 7 and 8 tell more about?", vis=KIT),
  M("<b>The Storm Kit</b>: which is the best main idea for the <b>whole text</b>?", [("Flashlights help everyone see at night.", "That is one detail."), ("Pets need supplies in the kit, too.", "That covers only paragraph 2."), ("A storm kit holds what the family needs, and it holds what the pets need, too.", None), ("Florida has many storms.", "The text does not say that.")], "It covers both paragraphs: the family's supplies and the pets' supplies.", vis=KIT),
  F("The family can hear the weather report with no power. Which sentence in <b>The Storm Kit</b> proves it? Type its number.", N(4), "Sentence 4: A small radio brings news about the storm.", "Find the sentence about news.", vis=KIT),
  F("The kit has papers from the vet. Which sentence in <b>The Storm Kit</b> proves it? Type its number.", N(7), "Sentence 7: Add a leash and a copy of each pet's shot records.", "Shot records come from the vet.", vis=KIT),
  M("The main idea of paragraph 1 is that <b>a storm kit has what a family needs if the power goes out</b>. Which new sentence would be <b>just interesting</b>, not a key detail?", [("Some flashlights are shaped like animals.", None), ("A phone charger that works without a plug keeps phones on.", "That is something a family needs with no power. It is a key detail."), ("A first aid kit is ready for small cuts.", "That is something a family needs. It is a key detail."), ("Extra batteries keep the radio working.", "That is something a family needs with no power. It is a key detail.")], "The shape of a flashlight does not help explain what the family needs."),
  F("The rights every person has to be treated fairly under the law are called ____ rights. (Use a word from your word cards.)", ["civil", "civil rights"], "<i>Civil rights</i> are the rights every person has to be treated fairly and equally under the law.", "It starts with civ-."),
  F("<b>The Storm Kit</b> has two groups of sentences. Each group is one ____. (Use a word from your word cards.)", ["paragraph"], "A <i>paragraph</i> is a group of sentences about one idea.", "It starts with par-."),
  SP("Not able to rest or stay still: ____ &nbsp;(suffix <b>-less</b>)", "restless", "rest + less. Two s's at the end."),
  joinq("The power went out", "Dad turned on the flashlight.", "so", "what happened because of the first part"),
  SP("To look at something <b>before</b> you read it: ____ &nbsp;(prefix <b>pre-</b>)", "preview", "pre + view. View is spelled v-i-e-w."),
 ]}

packet = {"title": "Main Ideas, Paragraph by Paragraph", "pages": [
 [{"title": "Part 1: Remembering Dr. King", "directions": "Read the text again. You marked it up in class.<br><br>" + P1 + "<br><br>" + P2 + "<br><br>" + P3, "items": [
    {"type": "fill", "text": "1. Main idea sentences: &nbsp; paragraph 1: sentence ____ &nbsp;&nbsp; paragraph 2: sentence ____ &nbsp;&nbsp; paragraph 3: sentence ____", "lines": 0},
    {"type": "write", "text": "2. Write the main idea of the <b>whole text</b> in one compound sentence. Use a comma and <b>and</b>.", "lines": 2},
    {"type": "fill", "text": "3. Two sentences that prove the movement was peaceful: ____ and ____", "lines": 0},
    {"type": "choice", "text": "4. Circle the <b>minor</b> detail.", "options": ["He was born in Atlanta.", "He led a peaceful movement.", "Unfair laws kept people apart."]},
    {"type": "write", "text": "5. Why is the detail you circled minor?", "lines": 1}]}],
 [{"title": "Part 2: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [
    {"type": "match", "text": "6. Match each word to its meaning.",
     "left": ["paragraph", "relevant", "minor", "civil rights", "equality", "protest", "honor"],
     "right": ["to show great respect for someone", "small and less important", "the right to be treated fairly under the law", "a group of sentences about one idea", "to show in public that something is wrong", "connected to the main idea", "the same rights for everyone"]}]},
  {"title": "Part 3: Word and Sentence Workshop", "directions": "Fix the spelling. Then pick the joining word.", "items": [
    {"type": "fill", "text": "7. unfare → __________ &nbsp;&nbsp; peacefull → __________ &nbsp;&nbsp; movment → __________", "lines": 0},
    {"type": "fill", "text": "8. Write and, but, so or or: &nbsp; It started to rain, ____ Dad carried the cushions inside.", "lines": 0},
    {"type": "problem", "text": "9. Join with a comma and <b>but</b>: &nbsp; Bailey wanted to keep reading. It was time for dinner.", "lines": 1},
    {"type": "problem", "text": "10. Join with a comma and <b>so</b>: &nbsp; River heard the doorbell. River barked.", "lines": 1}]},
  {"title": "Part 4: Write", "directions": "Write in complete sentences.", "items": [
    {"type": "write", "text": "11. Write three sentences about someone you <b>honor</b>. Underline your main idea.", "lines": 3}]}]]}

teacher = {
 "objective": "Bailey finds the main idea of each paragraph in a three-paragraph nonfiction text and then states the main idea of the whole text in one sentence that covers every paragraph. She tells a key (relevant) detail from a minor, just-interesting one, and points to the sentence that proves an answer. The text is a short, accurate passage about Dr. Martin Luther King Jr. for the holiday. Workshop: she spells this week's words out loud and chooses the joining word (and, but, so, or) that fits. It is on Zoom: she says her answers and holds her paper up; you tap and type.",
 "materials": [
  "Zoom: share your screen with the <b>Class lesson</b> (teacher code 9110)",
  "Whiteboard and marker (Jonathan), visible on camera: a house with three rooms and a roof, and <b>and · but · so · or</b>",
  "At Bailey's home: the printed <b>Lesson 20 Packet</b> you sent home at Lesson 19 (page 1 has the Dr. King text she marks up)",
  "At Bailey's home, things she gets herself: a pencil, one blank sheet of paper (for her house drawing) and a highlighter or crayon",
  "At Bailey's home: her spelling list from Lesson 19, face down during the Workshop",
  "Her book, <i>How to Train Your Dragon</i>, for the Book Talk",
  "Packet (2 pages): already at her home; it is on Wednesday's line of the task list"],
 "plan": [
  {"time": "0:00–0:03", "block": "Hello and the holiday", "do": "Class slide 1. Share your screen. Wish her a happy Martin Luther King Jr. Day. Check her packet, paper, pencil and highlighter. Ask about Thursday night's check; warm-up out loud: topic against main idea; is the main idea always first?"},
  {"time": "0:03–0:09", "block": "Book Talk", "do": "Class slide 2. What happened since Thursday; what one page is mostly about; what the whole chapter is mostly about."},
  {"time": "0:09–0:17", "block": "Word and Sentence Workshop", "do": "Class slides 3–5. She spells unfair, peaceful, movement and restless out loud (you type what she says) and finds the one word spelled right. Then and, but, so, or: she says the joining word that fits."},
  {"time": "0:17–0:22", "block": "Word Power", "do": "Class slide 6. You flip each card; she reads it and makes her own sentence."},
  {"time": "0:22–0:25", "block": "Rooms and a roof (hands-on)", "do": "Class slide 7. She draws a house with three rooms and a roof on her blank paper and holds it up."},
  {"time": "0:25–0:37", "block": "Dr. King, paragraph by paragraph", "do": "Class slides 8–10. She reads each paragraph out loud from her packet, says the main idea and the proof sentence, underlines sentences 1, 5 and 10, and writes a few words in each room."},
  {"time": "0:37–0:42", "block": "The whole text", "do": "Class slides 11–12. She says and writes her own roof sentence, then compares; which roof fits; Lena's answer is too small."},
  {"time": "0:42–0:49", "block": "Key detail or just interesting?", "do": "Class slides 13–14. The cover-it test; she sorts six details out loud and gives her reason; you tap."},
  {"time": "0:49–0:53", "block": "Reading proof", "do": "Class slide 15. She puts her finger on the proof sentence on her packet, holds it up and says the number (9, 7, then the holiday sentence)."},
  {"time": "0:53–0:55", "block": "Word work", "do": "Class slide 16. Relevant, protest, civil rights; honor and minor in her own sentences."},
  {"time": "0:55–0:58", "block": "Exit ticket", "do": "Class slide 17. Grandpa's Garden on her own (she says, you type): paragraph 2 main idea (8), the whole-text main idea, the proof sentence (7)."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 18. Course page: tonight the After-class lesson and 10 minutes of reading; Tuesday night page 2 of the Lesson 19 Packet; the Lesson 20 Practice, Packet and Reading Power lesson on Wednesday. Lesson 21 is Tuesday, in person, with the spelling check."}],
 "watch": [
  "Giving one paragraph's main idea for the whole text. Ask: \"Does your roof cover room 1? Room 2? Room 3?\"",
  "Choosing the most exciting fact (the speech, the prize, 250,000 people) as the main idea. Ask: \"Do the other sentences tell more about that one?\"",
  "Calling a minor detail wrong or boring. Minor means the main idea stands without it; it can still be true and interesting.",
  "Sorting by how interesting a fact is instead of by whether it helps explain the main idea. Have her use the cover-it test out loud.",
  "The history: answer her questions honestly and simply. The laws were real and wrong; Dr. King's protests were peaceful; he was killed in 1968. Do not add details she did not ask for, and do not quote his speeches beyond what is on the slides.",
  "Using <i>and</i> for every compound sentence. Ask: \"Does it add, show a difference, show a result, or show a choice?\"",
  "On Zoom she cannot tap or type. If she reaches for the screen, remind her: \"Say it, and I will type exactly what you say.\""],
 "packet_key": [
  {"item": "1", "answer": "Paragraph 1: sentence 1; paragraph 2: sentence 5; paragraph 3: sentence 10"},
  {"item": "2", "answer": "Answers vary; it must cover all three paragraphs and use a comma and <i>and</i>. Example: " + ROOF},
  {"item": "3", "answer": "Any two of 5, 6 and 8"},
  {"item": "4", "answer": "He was born in Atlanta."},
  {"item": "5", "answer": "Answers vary: it is true, but the main idea stands without it; it does not tell about the movement or about honoring him."},
  {"item": "6", "answer": "paragraph → a group of sentences about one idea; relevant → connected to the main idea; minor → small and less important; civil rights → the right to be treated fairly under the law; equality → the same rights for everyone; protest → to show in public that something is wrong; honor → to show great respect for someone"},
  {"item": "7", "answer": "unfair, peaceful, movement"},
  {"item": "8", "answer": "so"},
  {"item": "9", "answer": "Bailey wanted to keep reading, but it was time for dinner. (comma before <i>but</i>)"},
  {"item": "10", "answer": "River heard the doorbell, so River barked. (comma before <i>so</i>)"},
  {"item": "11", "answer": "Answers vary; three complete sentences about a person she respects, with the main idea sentence underlined and two details that support it."}],
 "notes": "Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Tuesday. If she scores under 90, see whether the misses are paragraph main ideas, the whole-text main idea, or key against minor details, and open Lesson 21 (Tuesday, in person) with 8 minutes on that part using Grandpa's Garden and her house drawing; then she retakes Show What You Know (a brand-new question set). Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. Tuesday night has only page 2 of the Lesson 19 Packet (plus the Lesson 21 After-class lesson). The Lesson 20 Practice, the Lesson 20 Packet (already at her home) and Reading Power: Main Idea & Details are on Wednesday. Every fact in the Dr. King passage is accurate and there are no quotations in it; keep any extra history to what she asks about. Her spelling check on all 8 words is inside tomorrow's class lesson. " + SKILL}

L = {"student": "bailey", "n": 20, "title": "Main Ideas, Paragraph by Paragraph",
 "goal": "I can find the main idea of each paragraph and of the whole text, and tell a key detail from one that is just interesting.",
 "card": {"desc": "Martin Luther King Jr. Day, on Zoom. Bailey reads a short, true text about <b>Dr. King</b>, finds the main idea of <b>each paragraph</b>, builds the main idea of the <b>whole text</b>, and sorts key details from ones that are just interesting. Workshop: spelling out loud and choosing and, but, so or or. Seven new words, including <b>equality</b> and <b>honor</b>."},
 "win": "You found every room's main idea and built a roof that covers them all!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Monday night: do the <a href=\"lesson-20.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
  "Monday night: read your chapter book for 10 minutes. Then say what that part was mostly about.",
  "Tuesday night: do page 2 of the <a href=\"packet-19.html\">Lesson 19 Packet</a>.",
  "Wednesday: do the <a href=\"practice-20.html\">Lesson 20 Practice</a>. Then do both pages of the <a href=\"packet-20.html\">Lesson 20 Packet</a>. <span data-ela></span>Then do the reading lesson <a href=\"" + RP_MAIN + "\" target=\"_blank\"><b>Reading Power: Main Idea &amp; Details</b></a>. Find the main idea and the details that support it. Aim for 90. If it is locked, type 1111.",
  "Lesson 21 is <b>Tuesday, in person</b>. Bring your spelling list and your house drawing."],
 "also": [{"label": "Reading Power: Main Idea & Details", "url": RP_MAIN, "how": "Reading practice for this week. Do it on Wednesday (it is on your task list). Find the main idea of each text and the details that support it. Aim for 90 or more. If it is locked, type 1111.", "ela": True}]}
if __name__ == "__main__": save(L)
