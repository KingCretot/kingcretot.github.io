from lib import *

VET = PV("<b>From the vet's office: Daily Walks</b><br>(1) Every dog needs a walk every day. (2) Walking keeps a dog's heart and muscles strong. (3) New smells and sights keep a dog's mind busy. (4) A dog that misses its walks can get restless and may chew on shoes. (5) A daily walk is enjoyable for the person holding the leash, too.")
BATH = PV("<b>Bath Day</b><br>(1) Fill the tub with a few inches of warm water. (2) Keep two towels close by. (3) Bath day for River and Cam goes better with a plan. (4) Wash River first, because Cam likes to watch.")
NOTE = PV("<b>A note on the fridge</b><br>Bailey,<br>(1) Grandma and Grandpa get here at noon on Saturday. (2) The guest room needs clean sheets. (3) River and Cam need baths before lunch. (4) Dad is mowing the yard, and I am baking a pie. (5) We all have a job to do before our guests come.<br>Love, Mom")
ENERGY = PV("<b>Two Busy Dogs</b><br>(1) River barks at the back door at 7:00 every morning. (2) Cam drops a tennis ball on Bailey's feet again and again. (3) River pulls on the leash all the way to the park. (4) Cam runs laps around the yard until dinner.")
LIST = PV("<b>Dad's shopping list</b><br>charcoal &nbsp;·&nbsp; hot dogs and buns &nbsp;·&nbsp; ketchup and mustard &nbsp;·&nbsp; paper plates &nbsp;·&nbsp; a watermelon &nbsp;·&nbsp; ice for the cooler")
GAME = PV("<b>Friday Night</b><br>(1) The box of cards is already on the table. (2) Dad is making popcorn. (3) Friday night is game night for Bailey's family. (4) Mom picks the first game, and Bailey keeps score.")
FEED = PV("<b>Feeding Time</b><br>(1) River and Cam eat on a schedule. (2) Breakfast is at 7:30 in the morning. (3) Dinner is at 5:30 in the evening. (4) Each dog gets one scoop of food at each meal.")
PACK = PV("<b>The Blue Backpack</b><br>(1) Bailey put her toothbrush in the front pocket. (2) She rolled up two shirts and a pair of shorts. (3) She squeezed her book in on top. (4) Bailey was packing for a night at Grandma's house.")
PARK = PV("<b>Sign at the gate: DOG PARK RULES</b><br>(1) These rules keep every dog and every person safe. (2) Keep your dog on a leash until you are inside the gate. (3) Pick up after your dog. (4) Bring water on hot days. (5) Dogs must have their shots before they visit.")
YARD = PV("<b>Saturday in the Yard</b><br>(1) Mom pulled weeds from the flower bed. (2) Dad cut the grass. (3) Bailey raked the leaves into a pile. (4) Grandpa trimmed the bushes by the porch.")
LUNCH = PV("<b>Pack a Good Lunch</b><br>(1) A good lunch has food from different food groups. (2) A sandwich on whole-grain bread gives you energy. (3) Carrot sticks or an apple add vitamins. (4) Cheese or yogurt helps build strong bones. (5) Water is the best drink to pack.")
STORM = PV("<b>After Lunch</b><br>(1) Dark clouds rolled in after lunch. (2) Dad carried the porch cushions inside. (3) River hid under the bed when the thunder started. (4) Rain pounded on the roof for an hour.")
RECYCLE = PV("<b>Recycling at Home</b><br>(1) Cans and bottles go in the blue bin. (2) Flatten cardboard boxes so more can fit. (3) Rinse out jars before you toss them in. (4) Recycling is easy when you sort as you go.")
CAMVET = PV("<b>At the Vet</b><br>(1) Cam shook when the car pulled into the parking lot. (2) Cam hid behind Mom's legs in the waiting room. (3) Cam would not step on the scale. (4) Cam's tail stayed tucked the whole time.")
LIBCARD = PV("<b>Your Library Card</b><br>(1) A library card lets you do much more than borrow books. (2) You can check out movies and music. (3) You can use the computers for free. (4) Many libraries also let you download e-books at home.")
BAKING = PV("<b>In Grandma's Kitchen</b><br>(1) Grandma measured two cups of flour. (2) She cracked two eggs into the bowl. (3) Bailey stirred in the chocolate chips. (4) The oven beeped when it was hot.")
HANDS = PV("<b>Wash Up</b><br>(1) Germs are too small to see. (2) Washing your hands is one of the best ways to stay healthy. (3) Soap and water wash germs off your skin. (4) Scrub for at least 20 seconds. (5) Always wash before you eat and after you play with pets.")
TRIP = PV("<b>In the Driveway</b><br>(1) Dad checked the air in the tires. (2) Mom filled the cooler with drinks and sandwiches. (3) Bailey picked three books for the back seat. (4) River's and Cam's leashes went in the trunk.")

WORDS = [
 {"word": "nonfiction", "pos": "noun", "emoji": "📰", "meaning": "Writing about real people, real things and real facts.", "example": "A note from Mom, a sign at the park and an article about dogs are all <b>nonfiction</b>."},
 {"word": "topic", "pos": "noun", "emoji": "🏷️", "meaning": "What a text is about, in a word or two. It is not a sentence.", "example": "The <b>topic</b> of the vet's handout is dog walks."},
 {"word": "main idea", "pos": "noun", "emoji": "⭐", "meaning": "What the whole text mostly says about the topic. It is a complete sentence.", "example": "The <b>main idea</b> of the handout is that every dog needs a walk every day."},
 {"word": "key detail", "pos": "noun", "emoji": "🔑", "meaning": "A fact or example in the text that tells more about the main idea.", "example": "One <b>key detail</b>: walking keeps a dog's heart and muscles strong."},
 {"word": "support", "pos": "verb", "emoji": "🪑", "meaning": "To hold something up, or to help show that it is true.", "example": "Details <b>support</b> the main idea the way legs support a table."},
 {"word": "stated", "pos": "adjective", "emoji": "📢", "meaning": "Said or written in clear words.", "example": "In Mom's note, the main idea is <b>stated</b> in the last sentence."},
 {"word": "implied", "pos": "adjective", "emoji": "🤔", "meaning": "Meant, but not said in words. You have to figure it out.", "example": "Dad's list never says the word cookout. The main idea is <b>implied</b>."},
]
def comma_mcq(first, joiner, second, pos, q="Which compound sentence is written correctly?"):
    good = (f"{first}, {joiner} {second}", None)
    bad = [(f"{first} {joiner} {second}", f"It needs a comma before <b>{joiner}</b>."),
           (f"{first} {joiner}, {second}", f"The comma goes before <b>{joiner}</b>, not after it."),
           (f"{first}, {second}", "A comma alone cannot join two sentences. It needs a joining word, too.")]
    bad.insert(pos, good)
    return M(q, bad, f"Two complete sentences are joined with a comma and then <b>{joiner}</b>: {first}, {joiner} {second}")

teach = [
 {"type": "hello", "title": "What Is It Mostly About?",
  "text": "For the next three lessons you read <b>real things</b>: notes, signs, lists and short articles. Today you learn to find the <b>topic</b>, the <b>main idea</b> and the <b>key details</b>.",
  "visual": {"kind": "emoji", "text": "📰🔎🐕"},
  "notes": {"do": "Set out on the table: the 6 index cards you made (one says <b>dog walks</b>; each of the other five has one sentence from the vet's handout on slide 8), the whiteboard with a simple table drawn on it, paper and a pencil, and her book. Open the Class lesson on your laptop; today she taps and types her own answers.",
            "say": "\"We are done with long division for now. This week you are a reader of real things: a note from your mom, a sign, a shopping list. One question all week: what is it mostly about?\"",
            "ask": "\"How did Tuesday night's Show What You Know go?\" (Check her Lesson 18 score before class.) Then: \"If your mom leaves a note on the fridge, how do you know what she most wants you to know?\""}},
 {"type": "talk", "kick": "Book Talk", "title": "What was it mostly about?", "text": "Think about <i>How to Train Your Dragon</i>.",
  "prompts": ["Tell what happened in the part you read since Tuesday.",
              "A friend asks, \"What is that chapter <b>mostly</b> about?\" Answer in one sentence.",
              "Give two things that happened in the chapter that show your sentence is right."],
  "starters": ["Since Tuesday, …", "The chapter is mostly about …", "I know because … and …"],
  "notes": {"do": "6 minutes. She holds the book and can read one line out loud.",
            "ask": "\"That was three things that happened. Now squeeze it into ONE sentence: what was it mostly about?\"",
            "listen": "One sentence that covers the whole chapter, not a retelling of every event. This is the same thinking as today's skill, so name it: \"You just told me a main idea and two details.\""}},
 {"type": "learn", "kick": "Word and Sentence Workshop", "title": "This week's spelling: word parts",
  "text": "Each word is a <b>base word</b> with a part added. A <b>prefix</b> goes on the front. A <b>suffix</b> goes on the end.",
  "steps": [
   {"text": "<b>un</b> + fair = <b>unfair</b> (not fair) &nbsp;·&nbsp; <b>re</b> + read = <b>reread</b> (read again)"},
   {"text": "<b>pre</b> + view = <b>preview</b> (look before) &nbsp;·&nbsp; <b>mis</b> + read = <b>misread</b> (read the wrong way)"},
   {"text": "peace + <b>ful</b> = <b>peaceful</b> (full of peace). The suffix -ful has only one L."},
   {"text": "rest + <b>less</b> = <b>restless</b> (not able to rest) &nbsp;·&nbsp; enjoy + <b>able</b> = <b>enjoyable</b> (you can enjoy it). Keep the y."},
   {"text": "move + <b>ment</b> = <b>movement</b>. Keep the e in move."}],
  "tip": "Spell the base word. Then add the part. Do not change the base word.",
  "notes": {"do": "She copies the 8 words on her paper as you reveal them. That paper is her spelling list for Lessons 19, 20 and 21; it goes home in her folder.",
            "say": "\"These 8 words are your spelling words until Tuesday. You will see every one of them in the things we read this week.\"",
            "ask": "\"Which part means <i>not</i>?\" (un-) \"Which means <i>again</i>?\" (re-) \"<i>Before</i>?\" (pre-) \"<i>Wrong</i>?\" (mis-) \"<i>Without</i>?\" (-less)",
            "listen": "She names the part and the base word. If she writes <i>peacefull</i> or <i>movment</i>, point to the tip: spell the base, then add the part."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Build it and spell it", "text": "Turn your spelling list over. Read the clue. Type the whole word.",
  "items": [
   SP("Not fair: ____ &nbsp;(prefix <b>un-</b>)", "unfair", "un + fair."),
   SP("To look at something <b>before</b> you read it: ____ &nbsp;(prefix <b>pre-</b>)", "preview", "pre + view. View is spelled v-i-e-w."),
   SP("Full of peace: ____ &nbsp;(suffix <b>-ful</b>)", "peaceful", "peace + ful. The suffix -ful has one L."),
   SP("Something you can enjoy is ____. &nbsp;(suffix <b>-able</b>)", "enjoyable", "enjoy + able. Keep the y.")],
  "notes": {"do": "Her list is face down. She says the word, then types it herself.",
            "say": "Praise the base word first: \"You spelled <i>view</i>. Now just add the front part.\"",
            "listen": "unfair, preview, peaceful, enjoyable. Note any word she misses; it comes back on Monday."}},
 {"type": "learn", "kick": "Word and Sentence Workshop", "title": "Two sentences, one joining word",
  "text": "A <b>compound sentence</b> is two complete sentences joined into one.",
  "steps": [
   {"text": "Start with two complete sentences: <b>River barked.</b> &nbsp; <b>Cam ran to the door.</b>"},
   {"text": "Put a <b>comma</b> after the first one. Then add a joining word: <b>and</b>, <b>but</b>, <b>so</b> or <b>or</b>.", "visual": {"kind": "bigtext", "text": "River barked, and Cam ran to the door.", "sub": "comma + joining word"}},
   {"text": "Check it: cover the joining word. Is there a complete sentence on each side? Then it is a compound sentence."}],
  "tip": "The comma goes <b>before</b> the joining word, never after it.",
  "notes": {"do": "Write the two short sentences on the whiteboard, then join them with a comma and <b>and</b> in a different color.",
            "ask": "\"Cover <i>and</i> with your finger. Read each side. Is each side a whole sentence?\"",
            "listen": "Yes on both sides. This month's sentence work is only this one move; today the joining word is <i>and</i>."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Join them",
  "items": [
   comma_mcq("Mom baked a pie", "and", "Dad mowed the yard.", 1),
   F("Join them into one compound sentence: <b>Bailey read her book.</b> &nbsp; <b>Cam slept on her feet.</b><br>Bailey read her book, ____ Cam slept on her feet.", ["and"], "Bailey read her book, <b>and</b> Cam slept on her feet. Both things happened, so <i>and</i> joins them.", "Use the joining word that adds one thing to another."),
   F("<b>The dogs need baths, and the guest room needs clean sheets.</b><br>Cover the word <b>and</b>. How many complete sentences are left?", ["2", "two"], "There are 2: <i>The dogs need baths.</i> and <i>The guest room needs clean sheets.</i>", "Read each side of <i>and</i> by itself.")],
  "notes": {"do": "She says the sentence with the comma pause before she taps or types.",
            "listen": "Comma before <i>and</i>. If she picks the sentence with no joining word, ask: \"What word is joining them?\""}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Tap each card to flip it. Read it out loud. Then use the word in your own sentence.", "words": WORDS,
  "notes": {"do": "She taps one card at a time, reads it and makes her own sentence. Write <b>topic → main idea → key details</b> on the whiteboard next to the table drawing.",
            "say": "\"Topic, main idea and key detail are the three you need all week. Stated and implied tell you WHERE the main idea is hiding.\"",
            "ask": "\"What is the topic of your favorite show, in two words?\" \"What holds up a table? What holds up a main idea?\"",
            "listen": "<i>Topic</i>: a word or two. <i>Main idea</i>: a whole sentence. If she gives a sentence for a topic, ask her to shrink it to two words."}},
 {"type": "learn", "kick": "Learn", "title": "Topic, main idea, key details", "text": "Read this handout from the vet's office.", "visual": VET,
  "steps": [
   {"text": "<b>Topic:</b> What is it about, in a word or two? <b>Dog walks.</b>"},
   {"text": "<b>Main idea:</b> What does the whole text mostly say about dog walks? <b>Every dog needs a walk every day.</b> It is stated in sentence 1."},
   {"text": "<b>Key details:</b> Sentences 2, 3, 4 and 5 tell why. They <b>support</b> the main idea."},
   {"text": "Picture a table. The main idea is the tabletop. The key details are the legs that hold it up."}],
  "tip": "Test it: does every other sentence tell more about this one? Then it is the main idea.",
  "notes": {"do": "Hands-on. She reads the handout out loud. Before you reveal a step, mix up the 6 index cards on the table. She builds the table: the main idea card on top, the four detail cards under it as legs, and the <b>dog walks</b> card off to the side as the label.",
            "ask": "\"Pull out one leg. Does the table still stand? Now take away the top. What are the legs holding up?\"",
            "listen": "Details can come and go, but without the main idea the details have nothing to hold up. If she puts sentence 4 on top, ask: \"Do the other cards all tell about chewing shoes?\""}},
 {"type": "tap", "kick": "Talk it through", "title": "Bath Day", "text": "Read the text. Type or tap the answer.", "visual": BATH,
  "items": [
   F("What is the <b>topic</b>? Type two words.", ["bath day", "dog baths", "dog bath", "bath time", "baths", "bathing dogs", "washing dogs", "washing the dogs", "a dog bath", "dog bath day", "bathtime"], "The topic is <b>bath day</b> (or dog baths). A topic is just a word or two.", "Not a sentence. What is the whole text about, in two words?", hint="Look at the title."),
   M("What is the <b>main idea</b>?", [("Dog baths", "That is the topic. A main idea is a whole sentence."), ("Keep two towels close by.", "That is one detail. The other sentences do not all tell about towels."), ("Bath day for River and Cam goes better with a plan.", None), ("All pets love water.", "The text does not say that.")], "Every other sentence is a part of the plan: the water, the towels, who goes first. So the main idea is that bath day goes better with a plan."),
   F("Which sentence <b>states</b> the main idea? Type its number.", N(3), "Sentence 3. This time the main idea is in the middle, not at the start.", "Which sentence do all the others tell more about?")],
  "notes": {"do": "She reads the text out loud, then answers. She types the topic herself.",
            "ask": "\"The main idea was sentence 1 last time. Where is it now?\"",
            "listen": "Sentence 3. The point: it is not always the first sentence."}},
 {"type": "sort", "kick": "Sort it", "title": "Topic, main idea or key detail?", "text": "Tap a card, then tap the box.",
  "buckets": ["🏷️ Topic", "⭐ Main idea", "🔑 Key detail"],
  "items": [
   {"text": "Library books", "b": 0, "why": "Two words, not a sentence: a topic.", "hint": "Is it a sentence?"},
   {"text": "Library books need good care.", "b": 1, "why": "It tells what the whole text says about library books.", "hint": "Could other sentences tell more about this one?"},
   {"text": "Keep library books away from food and drinks.", "b": 2, "why": "It is one way to take care of them: a key detail.", "hint": "Is this the big idea or one example of it?"},
   {"text": "Sea turtles", "b": 0, "why": "Two words, not a sentence: a topic.", "hint": "Is it a sentence?"},
   {"text": "Sea turtles face many dangers.", "b": 1, "why": "It is the big thing the text says about sea turtles.", "hint": "Could other sentences give examples of this?"},
   {"text": "A plastic bag in the water can look like food to a sea turtle.", "b": 2, "why": "It is one danger: a key detail that supports the main idea.", "hint": "Is this the big idea or one example of it?"}],
  "done": "Topic: a word or two. Main idea: the big sentence. Key detail: one fact or example that supports it.",
  "notes": {"do": "She reads each card out loud and says why before she taps the box.",
            "listen": "\"It is not a sentence, so it is a topic.\" \"It is one example, so it is a detail.\""}},
 {"type": "learn", "kick": "Learn", "title": "The main idea can come last", "text": "This is a real note. Mom left it on the fridge.", "visual": NOTE,
  "steps": [
   {"text": "<b>Topic:</b> getting ready for Grandma and Grandpa."},
   {"text": "Sentences 1 to 4 each tell one thing: when they come, the sheets, the baths, the mowing and the pie."},
   {"text": "Sentence 5 pulls them all together: <b>We all have a job to do before our guests come.</b> That is the main idea, and it comes last."}],
  "tip": "The main idea can be first, last or in the middle. Read the whole text before you decide.",
  "notes": {"do": "She reads the note out loud. Have her point to each job as she reads it.",
            "ask": "\"If you could keep only ONE sentence of this note, which one tells you the most?\"",
            "listen": "Sentence 5. If she says sentence 1, ask: \"Does the sentence about sheets tell more about noon on Saturday, or about having a job to do?\""}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with a sentence", "text": "Good readers point to the sentence that proves the answer.", "visual": NOTE,
  "items": [
   F("Which sentence <b>states</b> the main idea of Mom's note? Type its number.", N(5), "Sentence 5: We all have a job to do before our guests come.", "Which sentence covers all the jobs?"),
   F("The dogs have to be washed. Which sentence <b>proves</b> it? Type its number.", N(3), "Sentence 3: River and Cam need baths before lunch.", "Find the sentence about River and Cam."),
   M("Mom is making dessert. Which sentence <b>proves</b> it?", [("Grandma and Grandpa get here at noon on Saturday.", "That tells when the guests come, not what Mom is making."), ("The guest room needs clean sheets.", "That is about the bedroom."), ("We all have a job to do before our guests come.", "That is the main idea. It does not name the dessert."), ("Dad is mowing the yard, and I am baking a pie.", None)], "Mom wrote the note, so <i>I am baking a pie</i> proves it. That sentence is also a compound sentence joined with <b>and</b>.")],
  "notes": {"do": "She puts her finger on the sentence on the screen before she types the number.",
            "ask": "After the last one: \"Sentence 4 is a compound sentence. What is the joining word?\" (and)",
            "listen": "5, 3, and the pie sentence. Proof means pointing to the words, not remembering."}},
 {"type": "learn", "kick": "Learn", "title": "When no sentence says it", "text": "Sometimes the author does not state the main idea. Then it is <b>implied</b>.", "visual": ENERGY,
  "steps": [
   {"text": "Read all four sentences. No sentence tells about all the others."},
   {"text": "List what each one tells: barks early, drops the ball again and again, pulls the leash, runs laps."},
   {"text": "Ask: what do <b>all</b> of these show? <b>River and Cam have a lot of energy.</b>"},
   {"text": "No sentence said that. You added up the details and said the main idea yourself."}],
  "tip": "Add up the details. What do they ALL show?",
  "notes": {"do": "On the whiteboard table, write the four details on the legs and leave the top empty. She fills in the top.",
            "ask": "\"Is 'River barks every morning' the main idea? Why not?\" (It is only one leg.)",
            "listen": "Her own sentence about energy or being busy and active. Any true sentence that covers all four details is right."}},
 {"type": "tap", "kick": "Guided practice", "title": "Dad's list", "text": "A list is a real text, too. Every item is a detail.", "visual": LIST,
  "items": [
   M("What is the <b>implied</b> main idea of Dad's list?", [("Dad likes watermelon.", "That is about one thing on the list, not the whole list."), ("Dad is shopping for a cookout.", None), ("Dad is shopping.", "Too big. Shopping for what? Look at what all the things have in common."), ("Dad is making breakfast.", "Charcoal and hot dog buns are not for breakfast.")], "Charcoal, hot dogs, buns, paper plates, watermelon and ice all go with a cookout. The list never says the word, so the main idea is implied."),
   F("Which thing on the list is the best proof that Dad will cook <b>outside on the grill</b>? Type one word.", ["charcoal"], "<b>Charcoal</b> is used in a grill. That detail supports the main idea best.", "Which thing do you only need for a grill?")],
  "notes": {"do": "She reads the list out loud, then answers.",
            "ask": "\"What would you ADD to this list that still fits the main idea?\" (napkins, chips, lemonade) \"What would NOT fit?\" (toothpaste)",
            "listen": "Cookout or barbecue. Adding something that fits shows she has the main idea, not just one item."}},
 {"type": "order", "kick": "Put in order", "title": "How to find the main idea", "text": "Tap the steps in the order you use them.",
  "steps": ["Read the whole text.", "Name the topic in a word or two.", "Ask: what does the text mostly say about the topic?", "Look for one sentence that says it.", "No sentence says it? Add up the details and say it yourself.", "Check: do the details support your main idea?"],
  "why": "Read, topic, ask, look, add up, check.", "hint": "You cannot name the main idea before you read the whole text.",
  "notes": {"do": "She says the steps from memory first, then taps them.", "listen": "Reading the whole text comes first; checking the details comes last."}},
 {"type": "tap", "kick": "Fix the mistake", "title": "Too big or too small?",
  "items": [
   M("Zoe read the vet's handout. She says, \"The main idea is <b>dogs</b>.\" What is wrong?", [("Nothing. That is the main idea.", "One word cannot be a main idea. A main idea is a whole sentence."), ("That is only a small detail.", "Dogs is bigger than a detail. It is a topic."), ("That is a topic, and it is too big. The main idea is a sentence: every dog needs a walk every day.", None)], "<i>Dogs</i> is a topic, and a very big one. The main idea says what the text tells about the topic."),
   M("Maya read Mom's note. She says, \"The main idea is that <b>the guest room needs clean sheets</b>.\" How do you fix it?", [("Her answer is too small. It is one detail. The main idea is that everyone has a job to do before the guests come.", None), ("Her answer is too big. She should pick a smaller sentence.", "It is already small. It covers only one sentence of the note."), ("Her answer is fine, because that sentence is in the note.", "Being in the text is not enough. The main idea must cover the whole text.")], "Clean sheets is one job. The main idea covers all the jobs."),
   F("A friend's main idea covers only <b>one</b> sentence of the text. Is the answer too big or too small? Type <b>big</b> or <b>small</b>.", ["small", "too small"], "Too <b>small</b>. One sentence of the text is a detail.", "Does it cover the whole text, or one piece of it?")],
  "notes": {"ask": "\"What would you tell Zoe so she does not make that mistake again?\"",
            "listen": "\"A main idea is a sentence, and it has to cover the whole text.\""}},
 {"type": "tap", "kick": "Word work", "title": "Words in action",
  "items": [
   F("The main idea is not written in the text. You have to figure it out. It is ____. (Use a word from your word cards.)", ["implied"], "<i>Implied</i> means meant but not said in words.", "It starts with im-."),
   M("Which one is <b>nonfiction</b>?", [("A story about a cat that can talk", "That is made up. It is fiction."), ("The feeding guide on a bag of dog food", None), ("A fairy tale about a princess", "That is made up. It is fiction."), ("A comic about a superhero dog", "That is made up. It is fiction.")], "<i>Nonfiction</i> is about real things and real facts, like a feeding guide."),
   F("Legs ____ a table. Details ____ a main idea. (One word fits both blanks.)", ["support"], "<i>Support</i> means to hold up or to help show that something is true.", "It starts with sup-.")],
  "notes": {"ask": "\"Use <i>stated</i> in a sentence about Mom's note.\" \"Use <i>key detail</i> in a sentence about River or Cam.\"",
            "listen": "She uses each word correctly in her own sentence."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go", "text": "On your own. No help this time.", "visual": GAME,
  "items": [
   F("What is the <b>topic</b>? Type two words.", ["game night", "family game night", "friday game night", "game nights", "friday night", "a game night"], "The topic is <b>game night</b>.", "Not a sentence. What is it about, in two words?"),
   F("Which sentence <b>states</b> the main idea? Type its number.", N(3), "Sentence 3: Friday night is game night for Bailey's family. The cards, the popcorn and the scorekeeping all tell more about it.", "Which sentence do all the others tell more about?"),
   F("Someone is making a snack. Which sentence <b>proves</b> it? Type its number.", N(2), "Sentence 2: Dad is making popcorn.", "Find the sentence about food.")],
  "notes": {"do": "She works alone and types each answer. You stay quiet until she is done.",
            "listen": "Game night; 3; 2. All three right means she is ready for tonight. If she types 1 for the main idea, reteach \"first is not always it\" on Monday."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan until Monday", "text": "<b>Topic:</b> a word or two. <b>Main idea:</b> what the whole text mostly says. <b>Key details:</b> the legs that hold it up.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90)."},
   {"text": "<b>Friday:</b> the Lesson 19 Practice and page 1 of the Lesson 19 Packet."},
   {"text": "<b>Saturday and Sunday:</b> finish your Lesson 18 list."},
   {"text": "<b>Friday, Saturday and Sunday:</b> read 15 minutes each day."},
   {"text": "<b>Monday on Zoom:</b> Lesson 20, main ideas in a longer text."}],
  "tip": "Keep the Lesson 20 Packet in a safe place. You need it next to you on Monday.",
  "notes": {"do": "Open the course page and go through the Lesson 19 task list with her (and with Tia if she is there). Hand her three things: her spelling list, the printed Lesson 19 Packet, and the printed Lesson 20 Packet for Monday's Zoom. Tell her to have a pencil, one blank sheet of paper and a highlighter or crayon next to her on Monday.",
            "say": "\"The weekend already has your Lesson 18 work on it, so I kept this list short. Tonight one thing. Monday we meet on Zoom, and we read about Dr. Martin Luther King Jr.\"",
            "ask": "Exit question out loud: \"What is the difference between a topic and a main idea?\" (A topic is a word or two. A main idea is a sentence about the whole text.)"}},
]

def vq1(): return F("A main idea the author does <b>not</b> write in a sentence is ____. (Use a word from your word cards.)", ["implied"], "<i>Implied</i> means meant but not said in words.", "It starts with im-.")
set1 = [
 F("<b>Recycling at Home</b>: what is the <b>topic</b>? Type one word.", ["recycling", "recycle", "recycling at home"], "The topic is <b>recycling</b>.", "Not a sentence. What is the whole text about?", vis=RECYCLE),
 M("<b>Recycling at Home</b>: what is the <b>main idea</b>?", [("Rinse out jars before you toss them in.", "That is one detail. The other sentences are not all about jars."), ("Recycling", "That is the topic. A main idea is a whole sentence."), ("Recycling is easy when you sort as you go.", None), ("Everyone in the world should recycle.", "The text does not say that.")], "The bin, the boxes and the jars are all ways to sort as you go.", vis=RECYCLE),
 F("<b>Recycling at Home</b>: which sentence <b>states</b> the main idea? Type its number.", N(4), "Sentence 4. The main idea comes last here.", "Which sentence do all the others tell more about?", vis=RECYCLE),
 F("A dirty jar should be cleaned first. Which sentence in <b>Recycling at Home</b> proves it? Type its number.", N(3), "Sentence 3: Rinse out jars before you toss them in.", "Find the sentence about jars.", vis=RECYCLE),
 M("<b>At the Vet</b>: no sentence states the main idea. What is the <b>implied</b> main idea?", [("Cam was nervous at the vet.", None), ("Cam would not step on the scale.", "That is one detail."), ("Dogs go to the vet.", "Too big. The text is about how Cam acted on this visit."), ("Cam was sick.", "The text never says Cam was sick.")], "Shaking, hiding, staying off the scale and a tucked tail all show that Cam was nervous.", vis=CAMVET),
 F("Cam did not want to be weighed. Which sentence in <b>At the Vet</b> proves it? Type its number.", N(3), "Sentence 3: Cam would not step on the scale.", "Which sentence is about a scale?", vis=CAMVET),
 M("Which one is a <b>main idea</b>, not a topic and not a small detail?", [("Dog leashes", "That is a topic. It is not a sentence."), ("A leash should be about six feet long.", "That is one small detail about a leash."), ("Leashes come in many colors.", "That is a small detail."), ("A leash keeps a dog safe on a walk.", None)], "It is a whole sentence, and the other details could all tell more about it."),
 F("Grandma's shopping list says flour, sugar, eggs and candles. It never says <i>birthday cake</i>. The main idea of her list is ____. (Use a word from your word cards.)", ["implied"], "<i>Implied</i> means meant but not said in words.", "It starts with im-."),
 SC("Bailey did not understand the recipe, so she went back to ____ it.", "re-", "reread", "re + read"),
 comma_mcq("The rain stopped", "so", "Bailey took the dogs outside.", 1),
]
set2 = [
 F("<b>Your Library Card</b>: what is the <b>topic</b>? Type two words.", ["library card", "library cards", "a library card", "the library card", "your library card"], "The topic is a <b>library card</b>.", "Not a sentence. Look at the title.", vis=LIBCARD),
 M("<b>Your Library Card</b>: what is the <b>main idea</b>?", [("You can use the computers for free.", "That is one detail."), ("Libraries", "That is a topic, and a big one. A main idea is a whole sentence."), ("Books are better than movies.", "The text does not say that."), ("A library card lets you do much more than borrow books.", None)], "Movies, music, computers and e-books are all examples of <i>much more than books</i>.", vis=LIBCARD),
 F("<b>Your Library Card</b>: which sentence <b>states</b> the main idea? Type its number.", N(1), "Sentence 1. The other three give examples.", "Which sentence do all the others tell more about?", vis=LIBCARD),
 F("You can read a library book without leaving your house. Which sentence in <b>Your Library Card</b> proves it? Type its number.", N(4), "Sentence 4: Many libraries also let you download e-books at home.", "Find the sentence with the words <i>at home</i>.", vis=LIBCARD),
 M("<b>In Grandma's Kitchen</b>: no sentence states the main idea. What is the <b>implied</b> main idea?", [("Grandma cracked two eggs.", "That is one detail."), ("Grandma and Bailey were baking together.", None), ("Grandma has a kitchen.", "That does not tell what is happening in the text."), ("Bailey ate all the chocolate chips.", "The text does not say that.")], "Flour, eggs, chocolate chips and a hot oven all show that they were baking.", vis=BAKING),
 F("Bailey helped. Which sentence in <b>In Grandma's Kitchen</b> proves it? Type its number.", N(3), "Sentence 3: Bailey stirred in the chocolate chips.", "Which sentence names Bailey?", vis=BAKING),
 M("The main idea is <b>Dogs can be good helpers for people</b>. Which one is a <b>key detail</b> that supports it?", [("Dogs", "That is the topic."), ("Cats sleep most of the day.", "That is about cats. It does not support this main idea."), ("Guide dogs lead people who cannot see.", None), ("Dogs are helpful.", "That only says the main idea again. A key detail gives a fact or an example.")], "A guide dog is an example of a dog helping a person."),
 F("The first line of a sign says, <i>These rules keep everyone safe.</i> The main idea is written right there, so it is ____. (Use a word from your word cards.)", ["stated"], "<i>Stated</i> means said or written in clear words.", "It starts with st-."),
 SC("River paced back and forth all night during the storm. River was ____.", "-less", "restless", "rest + less"),
 comma_mcq("Mom baked a pie", "but", "it was not ready by noon.", 0, q="Which one is a correctly written compound sentence?"),
]
set3 = [
 F("<b>Wash Up</b>: what is the <b>topic</b>? Type two words.", ["hand washing", "washing hands", "handwashing", "washing your hands", "clean hands", "wash hands", "hand wash", "wash up", "washing up", "washing", "hand-washing", "washing my hands"], "The topic is <b>hand washing</b>.", "Not a sentence. What is the whole text about?", vis=HANDS),
 M("<b>Wash Up</b>: what is the <b>main idea</b>?", [("Scrub for at least 20 seconds.", "That is one detail about how to wash."), ("Washing your hands is one of the best ways to stay healthy.", None), ("Germs", "One word cannot be a main idea."), ("Soap smells good.", "The text does not say that.")], "The other sentences tell why and how to wash your hands.", vis=HANDS),
 F("<b>Wash Up</b>: which sentence <b>states</b> the main idea? Type its number.", N(2), "Sentence 2. Sentence 1 leads into it, and the rest support it.", "Which sentence do the others tell more about?", vis=HANDS),
 F("You should wash after you pet River and Cam. Which sentence in <b>Wash Up</b> proves it? Type its number.", N(5), "Sentence 5: Always wash before you eat and after you play with pets.", "Find the sentence about pets.", vis=HANDS),
 M("<b>In the Driveway</b>: no sentence states the main idea. What is the <b>implied</b> main idea?", [("Dad checked the tires.", "That is one detail."), ("Cars need air in the tires.", "That is not what the whole text is about."), ("The family was getting ready for a car trip.", None), ("The family was cleaning the garage.", "A cooler of sandwiches and books for the back seat are for a trip.")], "Tires, a cooler, books for the back seat and leashes in the trunk all show a family getting ready for a trip.", vis=TRIP),
 F("The dogs are coming along. Which sentence in <b>In the Driveway</b> proves it? Type its number.", N(4), "Sentence 4: River's and Cam's leashes went in the trunk.", "Which sentence names River and Cam?", vis=TRIP),
 M("Which one is only a <b>topic</b>?", [("Summer thunderstorms", None), ("Summer thunderstorms can be dangerous.", "That is a whole sentence. It could be a main idea."), ("Lightning can strike miles away from a storm.", "That is a detail."), ("Go inside when you hear thunder.", "That is a detail.")], "A topic is a word or two, not a sentence."),
 F("A recipe card, a bus schedule and a weather report all tell about real things. They are all ____. (Use a word from your word cards.)", ["nonfiction", "non-fiction", "non fiction"], "<i>Nonfiction</i> is writing about real things.", "It starts with non-."),
 SC("The label said SALT, but Dad thought it said SALSA. He ____ it.", "mis-", "misread", "mis + read"),
 comma_mcq("Dad mowed the yard", "so", "the grass looked neat.", 3, q="Which sentence uses the comma and the joining word the right way?"),
]

slides = [
 {"type": "hello", "title": "On Your Own: What Is It Mostly About?", "text": "In class you found the topic, the main idea and the key details in a handout, a note and a list. Now do it on your own. It takes about 25 minutes and ends with <b>Show What You Know</b>.", "visual": {"kind": "emoji", "text": "📰🔎"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone", "text": "Find someone at home. Teach them. Say it out loud before you go on.",
  "prompts": ["Explain the difference between a <b>topic</b> and a <b>main idea</b>. Use the note from Mom.", "Explain how details are like the legs of a table. Use the word <b>support</b>.", "Tell them what <b>implied</b> means. Use Dad's shopping list."],
  "starters": ["A topic is … but a main idea is …", "The details support the main idea because …", "Implied means … Dad's list never said …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": WORDS},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spell it", "text": "Put your spelling list face down. Read the clue. Type the whole word.",
  "items": [
   SP("To read something <b>again</b>: ____ &nbsp;(prefix <b>re-</b>)", "reread", "re + read."),
   SP("To read something the <b>wrong</b> way: ____ &nbsp;(prefix <b>mis-</b>)", "misread", "mis + read. Only one s."),
   SP("Not able to rest or stay still: ____ &nbsp;(suffix <b>-less</b>)", "restless", "rest + less. Two s's at the end."),
   SP("A group of people working together to change something is a ____. &nbsp;(move + suffix <b>-ment</b>)", "movement", "move + ment. Keep the e in move.")]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Join it", "text": "A compound sentence: sentence, comma, joining word, sentence.",
  "items": [
   comma_mcq("Cam found the ball", "and", "River chased it.", 2),
   F("Join them into one compound sentence: <b>Grandma brought banana bread.</b> &nbsp; <b>Grandpa brought tomatoes.</b><br>Grandma brought banana bread, ____ Grandpa brought tomatoes.", ["and"], "Grandma brought banana bread, <b>and</b> Grandpa brought tomatoes.", "Use the joining word that adds one thing to another.")]},
 {"type": "learn", "kick": "Remember", "title": "Topic, main idea, key details", "text": "Read the text. Then check each part.", "visual": FEED,
  "steps": [
   {"text": "<b>Topic:</b> feeding the dogs. A word or two, not a sentence."},
   {"text": "<b>Main idea:</b> River and Cam eat on a schedule. It is stated in sentence 1."},
   {"text": "<b>Key details:</b> 7:30 breakfast, 5:30 dinner, one scoop each. They support the main idea."}],
  "tip": "The main idea can be first, last or in the middle. Sometimes it is implied and you say it yourself."},
 {"type": "sort", "kick": "Sort it", "title": "Topic, main idea or key detail?", "text": "Tap a card, then tap the box.",
  "buckets": ["🏷️ Topic", "⭐ Main idea", "🔑 Key detail"],
  "items": [
   {"text": "Bike helmets", "b": 0, "why": "Two words, not a sentence: a topic.", "hint": "Is it a sentence?"},
   {"text": "A bike helmet protects your head in a fall.", "b": 1, "why": "It is the big thing a text would say about bike helmets.", "hint": "Could other sentences tell more about this one?"},
   {"text": "A helmet should sit level, just above your eyebrows.", "b": 2, "why": "It is one fact about wearing a helmet the right way.", "hint": "Is this the big idea or one fact about it?"},
   {"text": "Dog toys", "b": 0, "why": "Two words, not a sentence: a topic.", "hint": "Is it a sentence?"},
   {"text": "The right toy keeps a dog busy and happy.", "b": 1, "why": "Examples of toys could all support this sentence.", "hint": "Could other sentences give examples of this?"},
   {"text": "A rope toy is good for a game of tug.", "b": 2, "why": "It is one example of a good toy: a key detail.", "hint": "Is this the big idea or one example of it?"}],
  "done": "Topic: a word or two. Main idea: the big sentence. Key detail: one fact or example that supports it."},
 {"type": "tap", "kick": "Your turn", "title": "The Blue Backpack", "text": "Read the whole text before you answer.", "visual": PACK,
  "items": [
   M("What is the <b>topic</b>?", [("Bailey's toothbrush", "Too small. That is one thing in one sentence."), ("Packing for a night at Grandma's", None), ("Bailey was packing for a night at Grandma's house.", "That is a whole sentence. It is the main idea, not the topic."), ("Trips", "Too big. The text is about one small trip.")], "A topic is a few words that name what the whole text is about."),
   F("Which sentence <b>states</b> the main idea? Type its number.", N(4), "Sentence 4. The toothbrush, the clothes and the book are all things she packed.", "Which sentence do all the others tell more about?"),
   F("Bailey is bringing something to read. Which sentence <b>proves</b> it? Type its number.", N(3), "Sentence 3: She squeezed her book in on top.", "Find the sentence about a book.")]},
 {"type": "tap", "kick": "Reading proof", "title": "A sign at the dog park", "text": "This is a real sign. Point to the sentence that proves each answer.", "visual": PARK,
  "items": [
   F("Which sentence <b>states</b> the main idea of the sign? Type its number.", N(1), "Sentence 1: These rules keep every dog and every person safe. Each rule after it is a detail.", "Which sentence tells what all the rules are for?"),
   F("River may not run free in the parking lot. Which sentence <b>proves</b> it? Type its number.", N(2), "Sentence 2: Keep your dog on a leash until you are inside the gate. The parking lot is outside the gate.", "Find the rule about a leash."),
   M("Dad puts a water bottle and a bowl in the car. Which sentence <b>proves</b> he is following the rules?", [("Pick up after your dog.", "That rule is about cleaning up, not about water."), ("Dogs must have their shots before they visit.", "That rule is about the vet, not about water."), ("Bring water on hot days.", None), ("Keep your dog on a leash until you are inside the gate.", "That rule is about a leash, not about water.")], "<i>Bring water on hot days</i> is the rule Dad is following.")]},
 {"type": "tap", "kick": "Your turn", "title": "Saturday in the Yard", "text": "No sentence states the main idea this time.", "visual": YARD,
  "items": [
   M("What is the <b>implied</b> main idea?", [("Dad cut the grass.", "That is one detail."), ("Yards have grass and bushes.", "That is not what this text is mostly about."), ("Grandpa works harder than everyone else.", "The text does not say that."), ("The whole family worked in the yard.", None)], "Weeding, cutting, raking and trimming are all yard work, and four family members did it."),
   F("Bailey helped, too. Which sentence <b>proves</b> it? Type its number.", N(3), "Sentence 3: Bailey raked the leaves into a pile.", "Which sentence names Bailey?"),
   F("No sentence in the text says the main idea. Is the main idea <b>stated</b> or <b>implied</b>? Type one word.", ["implied"], "It is <b>implied</b>. You added up the details and said it yourself.", "Stated means written in the text. Is it written?")]},
 {"type": "tap", "kick": "Word work", "title": "Words in action",
  "items": [
   F("What a text is about, in a word or two, is its ____. (Use a word from your word cards.)", ["topic"], "The <i>topic</i> is a word or two, not a sentence.", "It starts with t-."),
   M("What does a <b>key detail</b> do?", [("It names the topic in one word.", "That is the topic."), ("It tells more about the main idea with a fact or an example.", None), ("It is always the first sentence.", "A detail can be anywhere in the text."), ("It says the main idea again in the same words.", "A detail adds a fact or example. It does not repeat the main idea.")], "A <i>key detail</i> is a fact or example that supports the main idea."),
   F("A note, a sign, a list and a real article are all ____. (Use a word from your word cards.)", ["nonfiction", "non-fiction", "non fiction"], "<i>Nonfiction</i> is writing about real things and real facts.", "It starts with non-.")]},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("Use long division: <b>395 ÷ 6</b> = ____ &nbsp; (use R for the remainder)", ["65 R 5", "65R5", "65 r 5", "65 remainder 5", "65 rem 5", "65 r5"], "395 ÷ 6 = 65 R 5. Check: 65 × 6 + 5 = 395.", "Go one step at a time. At the end, whatever is left after the last subtraction is the remainder.", hint="6 does not fit in 3, so start with 39: how many 6s fit in 39?", ph="like 12 R 3", vis={"kind": "longdiv", "text": "\n   ____\n6 ) 395"}),
   F("Mom has <b>44 jars</b> of jam. A box holds <b>6</b> jars. How many boxes does she need to hold all of them?", ["8", "eight", "8 boxes", "eight boxes"], "44 ÷ 6 = 7 R 2. 7 boxes are not enough: 2 jars would be left out. Round up: <b>8 boxes</b>.", "Divide first: 44 ÷ 6. Then read the question again: what does it ask for?", hint="Can the leftover jars be left out? If not, you need one more box.")]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]

practice = {"intro": "Three tries on each one, but only your first try counts. Read the whole text before you answer. Point to the sentence that proves it.",
 "questions": [
  F("<b>Pack a Good Lunch</b>: what is the <b>topic</b>? Type one word.", ["lunch", "lunches", "a good lunch", "packing lunch", "lunch box"], "The topic is <b>lunch</b>.", "Not a sentence. What is the whole text about?", vis=LUNCH),
  M("<b>Pack a Good Lunch</b>: what is the <b>main idea</b>?", [("A good lunch has food from different food groups.", None), ("Water is the best drink to pack.", "That is one detail."), ("Lunch", "That is the topic. A main idea is a whole sentence."), ("Kids should never eat cookies.", "The text does not say that.")], "The sandwich, the fruit, the cheese and the water are all examples of different food groups.", vis=LUNCH),
  F("<b>Pack a Good Lunch</b>: which sentence <b>states</b> the main idea? Type its number.", N(1), "Sentence 1. The other four give examples.", "Which sentence do all the others tell more about?", vis=LUNCH),
  F("Yogurt is good for your bones. Which sentence in <b>Pack a Good Lunch</b> proves it? Type its number.", N(4), "Sentence 4: Cheese or yogurt helps build strong bones.", "Find the sentence about bones.", vis=LUNCH),
  M("<b>After Lunch</b>: no sentence states the main idea. What is the <b>implied</b> main idea?", [("River hid under the bed.", "That is one detail."), ("Weather changes.", "Too big. The text is about one afternoon."), ("A thunderstorm came in the afternoon.", None), ("Dad likes the porch.", "The text does not say that.")], "Dark clouds, thunder and an hour of rain all show that a storm came.", vis=STORM),
  F("The storm scared one of the dogs. Which sentence in <b>After Lunch</b> proves it? Type its number.", N(3), "Sentence 3: River hid under the bed when the thunder started.", "Which sentence names a dog?", vis=STORM),
  F("<b>Thunderstorms</b> is one word, not a sentence. Is it a topic, a main idea or a detail? Type one word.", ["topic", "a topic"], "One word that names what a text is about is a <b>topic</b>.", "A main idea and a detail are both sentences."),
  F("Legs hold up a table. Key details ____ a main idea. (Use a word from your word cards.)", ["support"], "Details <i>support</i> the main idea: they hold it up and help show it is true.", "It starts with sup-."),
  F("A main idea that is written right in the text is ____. (Use a word from your word cards.)", ["stated"], "<i>Stated</i> means said or written in clear words.", "It starts with st-."),
  SP("Something you can enjoy is ____. &nbsp;(suffix <b>-able</b>)", "enjoyable", "enjoy + able. Keep the y."),
  comma_mcq("Grandpa trimmed the bushes", "and", "Bailey raked the leaves.", 2),
 ]}

packet = {"title": "What Is It Mostly About?", "pages": [
 [{"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [
    {"type": "match", "text": "1. Match each word to its meaning.",
     "left": ["nonfiction", "topic", "main idea", "key detail", "support", "stated", "implied"],
     "right": ["to hold up or help show it is true", "meant, but not said in words", "what a text is about, in a word or two", "said or written in clear words", "writing about real things and real facts", "a fact or example that tells more", "what the whole text mostly says"]}]},
  {"title": "Part 2: Word and Sentence Workshop", "directions": "Add the word part. Write the whole word.", "items": [
    {"type": "fill", "text": "2. un + fair = __________ &nbsp;&nbsp; re + read = __________ &nbsp;&nbsp; pre + view = __________", "lines": 0},
    {"type": "fill", "text": "3. mis + read = __________ &nbsp;&nbsp; peace + ful = __________ &nbsp;&nbsp; rest + less = __________", "lines": 0},
    {"type": "problem", "text": "4. Join the two sentences. Use a comma and the word <b>and</b>. &nbsp; Cam found the ball. River chased it.", "lines": 1}]},
  {"title": "Part 3: Topic, main idea or key detail?", "directions": "Circle one.", "items": [
    {"type": "choice", "text": "5. Library books need good care.", "options": ["Topic", "Main idea", "Key detail"]},
    {"type": "choice", "text": "6. Keep library books away from food and drinks.", "options": ["Topic", "Main idea", "Key detail"]}]}],
 [{"title": "Part 4: A note from Grandpa", "directions": "Read the note. Then answer.<br><br>Bailey, (1) My tomato plants need your help while I am away. (2) Water them every morning before it gets hot. (3) Pick any tomato that has turned red. (4) Pull the weeds you see around the pots. (5) I will be back on Friday. &nbsp; Grandpa", "items": [
    {"type": "fill", "text": "7. The topic is ______________________________.", "lines": 0},
    {"type": "fill", "text": "8. Sentence ____ states the main idea.", "lines": 0},
    {"type": "fill", "text": "9. Bailey should not wait until lunchtime to water. Sentence ____ proves it.", "lines": 0},
    {"type": "write", "text": "10. Write one key detail from the note in your own words.", "lines": 1}]},
  {"title": "Part 5: No sentence says it", "directions": "Read the text. The main idea is implied.<br><br>(1) Bailey sorted the clothes into darks and lights. (2) Mom poured in the soap. (3) Dad moved the wet clothes to the dryer. (4) Everyone folded a pile of clean towels.", "items": [
    {"type": "write", "text": "11. Write the implied main idea in one complete sentence.", "lines": 2},
    {"type": "fill", "text": "12. Two sentences that support your main idea: ____ and ____", "lines": 0}]},
  {"title": "Part 6: Your turn", "directions": "Write in complete sentences.", "items": [
    {"type": "write", "text": "13. Write a main idea about River and Cam. Then write one key detail that supports it.", "lines": 3}]}]]}

teacher = {
 "objective": "Bailey tells the topic (a word or two), the main idea (what the whole text mostly says about the topic, as a sentence) and the key details (the facts that support it) of a short nonfiction text. She finds a stated main idea at the start, in the middle or at the end, says an implied main idea in her own sentence by adding up the details, and points to the sentence that proves an answer. Workshop: the week's 8 spelling words with prefixes and suffixes, and joining two sentences with a comma and <i>and</i>.",
 "materials": [
  "The <b>Class lesson</b> open on your laptop or tablet (teacher code 9110); she taps and types her own answers",
  "6 index cards, made before class: one says <b>dog walks</b>; each of the other five has one sentence from the vet's handout on Class slide 8",
  "Whiteboard and marker: draw a table (tabletop = main idea, legs = key details) and keep it up all lesson",
  "Paper and a pencil for Bailey (she copies the 8 spelling words; that list goes home)",
  "Her book, <i>How to Train Your Dragon</i>, for the Book Talk",
  "Lesson 19 Packet (2 pages): print it to send home; page 1 on Friday, page 2 next week (it is on Monday's task list for Tuesday night)",
  "To send home for Lesson 20 (Monday, on Zoom): the printed <b>Lesson 20 Packet</b>. Page 1 has the Dr. King passage she marks up on camera. She gets the rest herself: a pencil, one blank sheet of paper and a highlighter or crayon"],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Cards, whiteboard table, paper and pencil on the table. Ask about Tuesday night's check (Lesson 18)."},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What happened since Tuesday; the chapter in ONE sentence; two events that show it."},
  {"time": "0:08–0:16", "block": "Word and Sentence Workshop", "do": "Class slides 3–6. She copies the 8 spelling words by word part; types unfair, preview, peaceful, enjoyable with the list face down; joins two sentences with a comma and <i>and</i>."},
  {"time": "0:16–0:21", "block": "Word Power", "do": "Class slide 7. She flips each card and makes her own sentence; topic → main idea → key details on the whiteboard."},
  {"time": "0:21–0:28", "block": "Build the table (hands-on)", "do": "Class slides 8–9. Vet's handout: she builds the table with the index cards (main idea on top, details as legs). Then Bath Day: topic, main idea, and the sentence that states it (sentence 3)."},
  {"time": "0:28–0:32", "block": "Sort it", "do": "Class slide 10. Topic, main idea or key detail: library books and sea turtles. She says why before each tap."},
  {"time": "0:32–0:38", "block": "Mom's note and reading proof", "do": "Class slides 11–12. The main idea comes last (sentence 5). She points to the sentence that proves each answer, then types its number."},
  {"time": "0:38–0:45", "block": "Implied main ideas", "do": "Class slides 13–14. Two Busy Dogs: add up the details on the whiteboard table. Dad's shopping list: a cookout; charcoal is the best proof."},
  {"time": "0:45–0:48", "block": "The steps", "do": "Class slide 15. Six steps in order, from memory first."},
  {"time": "0:48–0:51", "block": "Fix the mistake", "do": "Class slide 16. Zoe's answer is only a topic; Maya's answer is one detail; too big or too small."},
  {"time": "0:51–0:54", "block": "Word work", "do": "Class slide 17. Implied, nonfiction, support; stated and key detail in her own sentences."},
  {"time": "0:54–0:58", "block": "Exit ticket", "do": "Class slide 18. Friday Night, alone: topic, the sentence that states the main idea (3), the proof sentence (2)."},
  {"time": "0:58–1:00", "block": "Wrap-up", "do": "Class slide 19. Course page: the Lesson 19 task list. Hand her the spelling list, the Lesson 19 Packet and the Lesson 20 Packet for Monday. Lesson 20 is Monday, on Zoom."}],
 "watch": [
  "Giving the topic when asked for the main idea (\"dogs\"). Ask: \"That is what it is about. What does it SAY about dogs? Give me a whole sentence.\"",
  "Always choosing the first sentence. Ask: \"Do the other sentences all tell more about that one?\" Bath Day (sentence 3) and Mom's note (sentence 5) are there to break this habit.",
  "Picking one interesting detail as the main idea (the shoes, the pie). Use the table: \"Is that the top, or one leg?\"",
  "An implied main idea that is too big (\"Dad is shopping\") or not in the text (\"Dad likes watermelon\"). Ask: \"What do ALL the details show?\"",
  "Answering a proof question from memory. Have her put her finger on the sentence before she types its number.",
  "Spelling: <i>peacefull</i>, <i>movment</i>, <i>enjoiable</i>, <i>missread</i>. Say: \"Spell the base word, then add the part. Nothing changes in the base.\"",
  "A compound sentence with no comma, or with the comma after the joining word. Have her say the pause out loud: \"comma, and\"."],
 "packet_key": [
  {"item": "1", "answer": "nonfiction → writing about real things and real facts; topic → what a text is about, in a word or two; main idea → what the whole text mostly says; key detail → a fact or example that tells more; support → to hold up or help show it is true; stated → said or written in clear words; implied → meant, but not said in words"},
  {"item": "2", "answer": "unfair, reread, preview"},
  {"item": "3", "answer": "misread, peaceful, restless"},
  {"item": "4", "answer": "Cam found the ball, and River chased it. (comma before <i>and</i>)"},
  {"item": "5", "answer": "Main idea"},
  {"item": "6", "answer": "Key detail"},
  {"item": "7", "answer": "Grandpa's tomato plants (or: taking care of the tomatoes). A few words, not a sentence."},
  {"item": "8", "answer": "1"},
  {"item": "9", "answer": "2 (water them every morning before it gets hot)"},
  {"item": "10", "answer": "Answers vary; one of the jobs in her own words: water in the morning, pick the red tomatoes, or pull the weeds. (Sentence 5 is not a key detail.)"},
  {"item": "11", "answer": "Answers vary: The family did the laundry together. (A complete sentence that covers all four details.)"},
  {"item": "12", "answer": "Any two of 1, 2, 3, 4"},
  {"item": "13", "answer": "Answers vary; a main idea sentence about the dogs and one detail that truly supports it (for example: River and Cam love to play. Cam chases a ball every afternoon.)"}],
 "notes": "The class lesson ends at the wrap-up; Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Monday. If it is under 90, open Monday's class (Lesson 20, on Zoom) with 8 minutes on the part she missed (topic against main idea, a stated main idea that is not the first sentence, or an implied main idea), using Bath Day and Dad's list on your shared screen, then have her retake (she gets a brand-new question set). This task list is short on purpose and has no linked lessons: the Lesson 18 Practice, the Lesson 18 Packet and the linked lessons are already on her Lesson 18 list for Saturday and Sunday, after this lesson, so Friday carries only the Lesson 19 Practice and page 1 of the Lesson 19 Packet, and the weekend adds only reading. Page 2 of the Lesson 19 Packet is on Monday's task list (Lesson 20) for Tuesday night. The 8 spelling words (unfair, reread, preview, misread, peaceful, restless, enjoyable, movement) run through Lessons 19, 20 and 21, and the spelling check is inside Lesson 21. Send the printed Lesson 20 Packet home with her today: she marks up the Dr. King passage on page 1 during Monday's Zoom, so nobody at home has to print or prepare anything. " + SKILL}

L = {"student": "bailey", "n": 19, "title": "What Is It Mostly About?",
 "goal": "I can tell the topic, the main idea and the key details of a short nonfiction text, even when no sentence states the main idea.",
 "card": {"desc": "First lesson of the nonfiction unit. Bailey reads real texts from her own life (a vet's handout, a note from Mom, Dad's shopping list) and learns <b>topic</b>, <b>main idea</b> and <b>key details</b>, with the main idea stated or <b>implied</b>. New this month: a Word and Sentence Workshop with 8 spelling words and compound sentences. Seven new words."},
 "win": "You found the main idea every time, even when it was hiding!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Thursday night: do the <a href=\"lesson-19.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
  "Friday: do the <a href=\"practice-19.html\">Lesson 19 Practice</a>. Then do page 1 of the <a href=\"packet-19.html\">Lesson 19 Packet</a>. Save page 2 for next week.",
  "Saturday and Sunday: finish your <b>Lesson 18 list</b>.",
  "Friday, Saturday and Sunday: read your chapter book for 15 minutes each day. Then say what the chapter was <b>mostly</b> about in one sentence.",
  "Lesson 20 is <b>Monday, on Zoom</b>. Keep the Lesson 20 Packet, a pencil, a blank sheet of paper and a highlighter or crayon next to you."],
 "also": []}
if __name__ == "__main__": save(L)
