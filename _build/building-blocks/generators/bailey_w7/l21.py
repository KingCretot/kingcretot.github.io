from lib import *
GATOR = PV("<b>Sign at the pond: ALLIGATOR SAFETY</b><br>(1) Alligators live in this pond. (2) Never feed an alligator. (3) Stay far back from the edge of the water. (4) Keep dogs on a leash and away from the water. (5) Swim only in marked swimming areas, and only during the day.")
CHIP = PV("<b>From the animal shelter's newsletter: Microchips Bring Lost Pets Home</b><br>(1) A microchip can help a lost pet get back home. (2) The chip is about the size of a grain of rice. (3) A vet places it under the pet's skin. (4) Each chip has its own ID number. (5) A shelter can scan the number and call the owner. (6) The chip only works if the owner's phone number is kept up to date.")
DADNOTE = PV("<b>A note from Dad</b><br>Bailey,<br>(1) The dogs' water bowl was dry this morning. (2) River and Cam need fresh water all day long. (3) Please fill the bowl before breakfast. (4) Check it again after your lesson. (5) Add ice cubes on hot afternoons.<br>Thanks, Dad")
HELMET = PV("<b>On the tag of a new bike helmet</b><br>(1) A helmet only protects you if it fits. (2) It should sit level, just above your eyebrows. (3) The straps should make a V under each ear. (4) The buckle should be snug under your chin.")
FOODBAG = PV("<b>On the dog food bag: FEEDING GUIDE</b><br>(1) Feed your dog the right amount for its weight. (2) A small dog needs about one cup a day. (3) A large dog may need three cups or more. (4) Split the food into two meals. (5) Always keep fresh water nearby.")
MOMTEXT = PV("<b>A text from Mom</b><br>(1) Running late at the store! (2) The line is long, and I still need dog food. (3) Please let River and Cam out in the yard. (4) Start your reading while you wait. (5) I will be home by 5:00.")
BANANA = PV("<b>On Grandma's recipe card: A Banana Bread Tip</b><br>(1) Ripe bananas make the best banana bread. (2) Brown spots on the peel mean the banana is sweet. (3) Soft bananas mash easily with a fork. (4) Green bananas taste starchy and are hard to mash. (5) Grandma has used this card for thirty years.")
POOL = PV("<b>Sign at the pool</b><br>(1) No one swims alone. (2) Walk on the pool deck. (3) Check how deep the water is before you jump in. (4) Get out of the pool when you hear thunder.")
TRASH = PV("<b>A note from Mom</b><br>(1) Thursday is trash day, and the cans must be out by 7:00 in the morning. (2) Roll the green can to the end of the driveway. (3) Put the recycling bin next to it. (4) The truck is loud enough to wake River. (5) Bring both back in after lunch.")
PLAY = PV("<b>Sign at the playground</b><br>(1) Children under 5 need a grown-up close by. (2) No bikes or scooters on the wood chips. (3) Take turns on the slide. (4) Tell a grown-up if something is broken.")
SUNFLOWER = PV("<b>On the seed packet: Sunflowers</b><br>(1) Plant each seed one inch deep. (2) Pick a spot that gets sun all day. (3) Some sunflowers grow taller than a grown-up. (4) Keep the soil wet until the seeds sprout. (5) Sunflowers are easy to grow if you give them what they need.")
VETTEXT = PV("<b>A text from Dad</b><br>(1) We got to the vet early. (2) River got two shots and did not make a sound. (3) Cam got weighed and got a treat. (4) The vet says both dogs are healthy.")
CHALLENGE = PV("<b>Library flyer: Winter Reading Challenge</b><br>(1) Kids can earn a free book in the library's winter reading challenge. (2) The challenge chart has a snowman on it. (3) Sign up at the front desk. (4) Read for 20 minutes every day and mark your chart. (5) Turn in a full chart to pick your book.")
CASSEROLE = PV("<b>A note from Grandma, taped to a dish</b><br>(1) Keep this in the fridge until dinner. (2) Heat the oven to 350 degrees. (3) Bake it for 30 minutes with the foil on. (4) Let it cool for 5 minutes before you serve it.")

WORDS = [
 {"word": "evidence", "pos": "noun", "emoji": "🔎", "meaning": "Facts or details from the text that prove an answer.", "example": "The two sentences you point to are your <b>evidence</b>."},
 {"word": "summarize", "pos": "verb", "emoji": "🗜️", "meaning": "To tell the most important ideas in just a few words.", "example": "To <b>summarize</b> the sign, say its main idea in one sentence."},
 {"word": "restate", "pos": "verb", "emoji": "🔁", "meaning": "To say an idea again in your own words.", "example": "Do not copy sentence 1. <b>Restate</b> it your own way."},
 {"word": "compound sentence", "pos": "noun", "emoji": "🔗", "meaning": "Two complete sentences joined with a comma and a joining word: and, but, so, or.", "example": "This is a <b>compound sentence</b>: River barked, and Cam ran to the door."},
 {"word": "essential", "pos": "adjective", "emoji": "❗", "meaning": "Needed. You cannot do without it.", "example": "An up-to-date phone number is <b>essential</b> for a microchip to work."},
 {"word": "routine", "pos": "noun", "emoji": "🔄", "meaning": "The things you do in the same order every day or every week.", "example": "Filling the water bowl is part of Bailey's morning <b>routine</b>."},
 {"word": "benefit", "pos": "noun", "emoji": "🎁", "meaning": "A good thing that comes from something.", "example": "One <b>benefit</b> of a microchip is that a lost pet can be returned."},
]
def CK(sentence, word, parts):
    return F(sentence, [word], f"<b>{word}</b> = {parts}.", "Listen to the word again. Spell the base word first. Then add the word part.", hint=f"The parts are {parts}.", ph="Type the whole word")
def comp_mcq(q, good, bads, pos, why):
    c = list(bads); c.insert(pos, (good, None)); return M(q, c, why)
NOT2 = "Cover the joining word. There is not a complete sentence on each side."

teach = [
 {"type": "hello", "title": "Prove It: State It and Prove It",
  "text": "This is <b>Prove-it day</b>. You read two real-world texts. You <b>state</b> each main idea in your own compound sentence, and you <b>prove</b> it with two details. First comes your spelling check.",
  "visual": {"kind": "emoji", "text": "🏆🔎✍️"},
  "notes": {"do": "Set out on the table: paper and a pencil, two sticky notes labeled <b>State it</b> and <b>Prove it</b>, a highlighter, the whiteboard, and her book. Take her spelling list and put it away. Open the Class lesson on your laptop; today she taps and types her own answers.",
            "say": "\"On Thursday you found main ideas. Yesterday you found them paragraph by paragraph. Today you say the main idea in your own words and prove you are right, like a detective with evidence.\"",
            "ask": "\"How did last night's Show What You Know go?\" (Check her Lesson 20 score before class.) \"What was the roof sentence for the Dr. King text?\""}},
 {"type": "talk", "kick": "Book Talk", "title": "State it and prove it", "text": "Think about <i>How to Train Your Dragon</i>.",
  "prompts": ["Tell what happened in the part you read since yesterday.", "<b>State</b> the main idea of that part in one sentence. Try to use <b>and</b>, <b>but</b> or <b>so</b>.", "<b>Prove</b> it: give two things that happened as your evidence."],
  "starters": ["Since yesterday, …", "This part is mostly about …, and / but / so …", "My evidence is … and …"],
  "notes": {"do": "6 minutes. She holds the book and can read one line as evidence.",
            "ask": "\"That is your main idea. Now prove it to me with two things from the book.\"",
            "listen": "One sentence that covers the part she read, then two real events. This is today's routine in her book before she does it with real-world texts."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spelling check", "text": "This is your spelling check for the week. Listen to the word. Read the sentence. Type the whole word.",
  "items": [
   CK("Only one dog got a treat. That was ____.", "unfair", "un + fair"),
   CK("I did not understand the page, so I will ____ it.", "reread", "re + read"),
   CK("Before I read, I ____ the title and the pictures.", "preview", "pre + view"),
   CK("The sign said STOP, but I thought it said SHOP. I ____ it.", "misread", "mis + read"),
   CK("The yard was quiet and calm. It was ____.", "peaceful", "peace + ful"),
   CK("Cam could not sit still on the long car ride. Cam was ____.", "restless", "rest + less"),
   CK("The picnic was fun. It was an ____ day.", "enjoyable", "enjoy + able"),
   CK("Dr. King led a peaceful ____ to change unfair laws.", "movement", "move + ment")],
  "notes": {"do": "This is the week's spelling check; nobody at home gives a test. Say each word out loud once, then read the sentence on the screen. She types the word herself. Count only her <b>first try</b> on each word and write her score out of 8 in your notes (the screen allows more tries so she can fix a miss).",
            "say": "Say the words in this order: unfair, reread, preview, misread, peaceful, restless, enjoyable, movement.",
            "listen": "8 of 8 or 7 of 8 is solid. Any word she misses on the first try goes on a sticky note in her folder; it comes back in tonight's After-class lesson."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Fix the sentence",
  "items": [
   M("This sentence has a mistake: <b>Cam was muddy so, Bailey got the hose.</b> Which one fixes it?", [("Cam was muddy so Bailey got the hose.", "It still needs a comma before <b>so</b>."), ("Cam was muddy, Bailey got the hose.", "A comma alone cannot join two sentences. Keep the joining word."), ("Cam was muddy, so Bailey got the hose.", None), ("Cam, was muddy so Bailey got the hose.", "The comma goes between the two sentences, right before <b>so</b>.")], "The comma goes before the joining word: Cam was muddy<b>, so</b> Bailey got the hose."),
   F("Mom called the dogs, ____ only River came.<br>(Type the joining word that shows <b>a surprise</b>: and, but, so, or.)", ["but"], "<b>but</b> shows a surprise or a difference: Mom called the dogs, but only River came.", "She called both dogs. Only one came. Which word shows a surprise?"),
   comp_mcq("Which one is a <b>compound sentence</b>?", "River ran to the fence, and Cam barked at the gate.", [("River and Cam ran to the fence.", "This is one sentence about two dogs. Cover <b>and</b>: <i>River</i> is not a sentence by itself."), ("River ran to the fence and barked.", "Cover <b>and</b>: <i>barked</i> is not a complete sentence by itself."), ("When River ran to the fence.", "This is not even one complete sentence.")], 1, "Cover <b>and</b>. <i>River ran to the fence.</i> <i>Cam barked at the gate.</i> Both sides are complete sentences.")],
  "notes": {"do": "She covers the joining word with her finger and reads each side out loud.",
            "ask": "\"Is there a whole sentence on each side?\"",
            "listen": "A compound sentence needs a complete sentence on BOTH sides. This is new today: <i>and</i> does not always make a compound sentence."}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today", "text": "Read each card out loud. Then use it in your own sentence.", "words": WORDS,
  "notes": {"do": "She taps each card, reads it and makes her own sentence. Write <b>State it → Prove it</b> on the whiteboard.",
            "say": "\"Evidence, summarize and restate are the Prove-it words. Essential, routine and benefit are in today's texts.\"",
            "ask": "\"What is essential for a walk with River and Cam?\" \"What is your morning routine?\" \"What is one benefit of reading every day?\"",
            "listen": "<i>Restate</i>: her own words, not copied. <i>Evidence</i>: it comes from the text."}},
 {"type": "learn", "kick": "Learn", "title": "State it. Prove it.", "text": "Read this sign at the pond.", "visual": GATOR,
  "steps": [
   {"text": "<b>Topic:</b> alligator safety."},
   {"text": "No sentence states the main idea. Every line after the first is a way to stay safe. The main idea is implied."},
   {"text": "<b>State it</b> in your own compound sentence: <b>Alligators live in this pond, so visitors must follow the rules to stay safe.</b>"},
   {"text": "<b>Prove it</b> with two details: sentence 3 (stay far back) and sentence 4 (keep dogs on a leash and away from the water). That is your <b>evidence</b>."}],
  "tip": "State it, then prove it. A main idea with no evidence is only a guess.",
  "notes": {"do": "Put the two sticky notes in front of her. She touches <b>State it</b> while she says the main idea and <b>Prove it</b> while she points to two sentences on the screen.",
            "ask": "Before the third step: \"Say it your own way first. Then we will look at mine.\" After: \"Why did I use <i>so</i> and not <i>but</i>?\" (The rules are there because of the alligators.)",
            "listen": "Her own compound sentence that covers the whole sign, then two rules as evidence. Sentence 1 alone is not the main idea; it is the reason for the rules."}},
 {"type": "tap", "kick": "Guided practice", "title": "The sign at the pond", "visual": GATOR,
  "items": [
   M("Which sentence <b>restates</b> the main idea of the sign best?", [("Never feed an alligator.", "That is one rule, copied from the sign. It does not cover the whole sign."), ("Alligators are reptiles.", "The sign does not say that, and it is not what the sign is mostly about."), ("The pond has alligators, so people and pets must stay back and follow the rules.", None), ("Ponds are fun places to swim.", "The sign is a warning. It does not say that.")], "It covers the whole sign in new words, and it is a compound sentence joined with <b>so</b>."),
   F("Bailey keeps River and Cam close to her and away from the water. Which sentence is her <b>evidence</b> that this is a rule? Type its number.", N(4), "Sentence 4: Keep dogs on a leash and away from the water.", "Find the sentence about dogs."),
   F("A visitor wants to throw bread to an alligator. Which sentence <b>proves</b> that is not allowed? Type its number.", N(2), "Sentence 2: Never feed an alligator.", "Find the sentence about feeding.")],
  "notes": {"do": "She puts her finger on the sentence before she types its number.",
            "listen": "The <i>so</i> sentence; 4; 2."}},
 {"type": "sort", "kick": "Sort it", "title": "Does it prove it?", "text": "The main idea: <b>River and Cam need a walk every day.</b><br>Tap a card, then tap the box.",
  "buckets": ["✅ Proves it<br><small>good evidence</small>", "❌ Does not prove it<br><small>true, but not evidence</small>"],
  "items": [
   {"text": "A walk burns off energy, so the dogs sleep well at night.", "b": 0, "why": "It gives a reason the dogs need the walk.", "hint": "Does it tell WHY they need a walk?"},
   {"text": "The leash hangs on a hook by the door.", "b": 1, "why": "It is about walks, but it does not show the dogs need one.", "hint": "Does it tell WHY they need a walk?"},
   {"text": "Dogs that miss their walks may chew on shoes.", "b": 0, "why": "It shows what goes wrong without a walk.", "hint": "Does it show what happens with no walk?"},
   {"text": "The park is three blocks away.", "b": 1, "why": "It tells where they walk, not why they need to.", "hint": "Does it tell WHY they need a walk?"},
   {"text": "Walking keeps a dog's heart and muscles strong.", "b": 0, "why": "It gives a reason the dogs need the walk.", "hint": "Does it tell WHY they need a walk?"},
   {"text": "Cam's collar is blue.", "b": 1, "why": "A true detail, but it proves nothing about needing a walk.", "hint": "Could you take this away and still prove the main idea?"}],
  "done": "Evidence must do more than fit the topic. It must help show the main idea is true.",
  "notes": {"do": "She reads each card out loud and says why before she taps the box.",
            "ask": "\"The leash is about walks. Why is it not evidence?\"",
            "listen": "\"It is on the topic, but it does not prove the dogs NEED a walk.\" This is yesterday's key-or-minor sort turned into proof."}},
 {"type": "tap", "kick": "Fix the mistake", "title": "A friend's answer", "visual": GATOR,
  "items": [
   M("Zoe wrote: <b>The main idea is alligators.</b> What should she fix?", [("Nothing. That is a good main idea.", "One word is a topic, not a main idea."), ("It is only a topic. She needs a whole sentence that tells what the sign says about alligators.", None), ("It is too long. She should make it shorter.", "It is one word. The problem is that it is not a sentence.")], "A main idea is a complete sentence about the whole text."),
   M("Maya wrote: <b>The pond has alligators, so stay safe. My proof: the sign is green.</b> What should she fix?", [("Her main idea. It is wrong.", "Her main idea is fine. Look at her proof."), ("Nothing. Any detail can be proof.", "Proof must come from the text and support the main idea."), ("Her proof. The color of the sign is not in the text and proves nothing. She needs two rules from the sign.", None)], "Evidence comes from the words of the text and helps show the main idea is true."),
   F("Which sentence on the sign is <b>not a rule</b>? It tells why the rules are needed. Type its number.", N(1), "Sentence 1: Alligators live in this pond. It is the reason for every rule that follows.", "Which sentence does not tell you to do something?")],
  "notes": {"ask": "\"Give Maya two better pieces of evidence.\"",
            "listen": "Any two of sentences 2, 3, 4, 5."}},
 {"type": "tap", "kick": "Your turn", "title": "Microchips", "text": "Read the article. On your paper, write the main idea in your own compound sentence. Under it, write the numbers of two sentences that prove it. Then answer.", "visual": CHIP,
  "items": [
   M("Which sentence <b>restates</b> the main idea best?", [("A microchip is the size of a grain of rice.", "That is a minor detail about the chip."), ("A microchip has an ID number, so a shelter can find a lost pet's owner.", None), ("All pets get lost.", "The article does not say that."), ("Vets help animals.", "Too big. The article is about microchips.")], "It tells how a microchip helps a lost pet get home, in new words."),
   F("A shelter worker can reach the owner of a lost pet. Which sentence is the best <b>evidence</b>? Type its number.", N(5), "Sentence 5: A shelter can scan the number and call the owner.", "Find the sentence about a shelter."),
   F("The chip does not help if the owner moves and never updates the phone number. Which sentence <b>proves</b> it? Type its number.", N(6), "Sentence 6: The chip only works if the owner's phone number is kept up to date.", "Find the sentence about a phone number."),
   F("Which sentence is <b>minor</b>: interesting, but not needed to prove the main idea? Type its number.", N(2) + N(3), "Sentence 2 (the size) and sentence 3 (where it goes) are interesting, but they do not show how a pet gets home.", "Which sentence could you take out and still prove the main idea?")],
  "notes": {"do": "Hands-on writing. She writes her own compound sentence and her two evidence numbers on paper BEFORE she touches the screen. Read her sentence with her: is it a compound sentence, is the comma there, does it cover the article?",
            "say": "Praise the parts: \"That covers the whole article. That comma is in the right place. That is real evidence.\"",
            "listen": "A sentence like: <i>A microchip has a number, so a shelter can call the owner.</i> Evidence: 4 and 5 are strongest; 6 also works. If she chooses 2, ask: \"Does the size help the pet get home?\""}},
 {"type": "talk", "kick": "Write your own", "title": "Now you are the author", "text": "Write on your paper. Then read it out loud.",
  "prompts": ["Write 4 sentences about River and Cam, or about something at your house: one main idea and three details that prove it.", "Hide the main idea: put it first, last or in the middle. Do not label it.", "Read it out loud. Can Jonathan find your main idea and name two details that prove it?"],
  "starters": ["My topic is …", "My main idea sentence is …", "One detail that proves it is …"],
  "notes": {"do": "5 minutes. She writes; you stay quiet. Then you play the reader: name her main idea and two details that prove it.",
            "ask": "\"Did I find the sentence you meant? Which of your details is the strongest evidence?\"",
            "listen": "Three details that truly support her main idea. If one detail is only on the topic, ask: \"Does it prove your main idea, or is it just interesting?\""}},
 {"type": "order", "kick": "Put in order", "title": "The Prove-it steps", "text": "Tap the steps in the order you use them.",
  "steps": ["Read the whole text.", "Name the topic.", "Ask: what does the text mostly say about the topic?", "State the main idea in your own sentence.", "Find two details that prove it.", "Check: does each detail support the main idea?"],
  "why": "Read, topic, ask, state it, prove it, check.", "hint": "You state the main idea before you look for the evidence.",
  "notes": {"do": "She says the steps from memory first, then taps them.", "listen": "State it comes before prove it; the check comes last."}},
 {"type": "tap", "kick": "Word work", "title": "Words in action",
  "items": [
   F("The details from the text that prove your answer are your ____. (Use a word from your word cards.)", ["evidence"], "<i>Evidence</i> is the facts or details that prove an answer.", "It starts with ev-."),
   M("Which is <b>essential</b> for a walk with River and Cam?", [("a leash", None), ("a new toy", "Nice, but you can walk without it."), ("a bandana", "Cute, but you can walk without it."), ("a camera", "Fun, but you can walk without it.")], "<i>Essential</i> means you cannot do without it. A leash is needed for a safe walk."),
   F("To say an idea again in your own words is to ____ it. (Use a word from your word cards.)", ["restate"], "<i>Restate</i> means to say it again in your own words.", "It starts with re-.")],
  "notes": {"ask": "\"Use <i>benefit</i> in a sentence about microchips.\" \"Use <i>routine</i> in a sentence about River or Cam.\"",
            "listen": "She uses each word correctly in her own sentence."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go", "text": "On your own. No help this time.", "visual": DADNOTE,
  "items": [
   F("Which sentence <b>states</b> the main idea of Dad's note? Type its number.", N(2), "Sentence 2: River and Cam need fresh water all day long. Sentence 1 tells what went wrong; sentences 3, 4 and 5 tell what to do about it.", "Which sentence do the jobs in sentences 3, 4 and 5 support?"),
   M("Which sentence <b>restates</b> the main idea best?", [("Add ice cubes on hot afternoons.", "That is one detail, copied from the note."), ("Dad is upset.", "The note does not say that."), ("Dogs drink water.", "Too big. The note is about what Bailey should do."), ("The dogs need water all day, so Bailey should fill the bowl and keep checking it.", None)], "It covers the whole note in new words, and it is a compound sentence joined with <b>so</b>."),
   F("The bowl was empty today. Which sentence <b>proves</b> it? Type its number.", N(1), "Sentence 1: The dogs' water bowl was dry this morning.", "Find the word <i>dry</i>.")],
  "notes": {"do": "She works alone and types each answer. Note any miss for Thursday.",
            "listen": "2; the <i>so</i> sentence; 1. If she types 1 for the main idea, remind her on Thursday: the first sentence is not always it."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan before Thursday", "text": "You can <b>state</b> a main idea in your own compound sentence and <b>prove</b> it with evidence. Next is <b>Lesson 22</b>, on Thursday, in person.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and 10 minutes of reading."},
   {"text": "<b>Wednesday:</b> nothing new from today. Finish your Lesson 20 list: the Practice, the Packet and the Reading Power lesson."},
   {"text": "<b>Later:</b> the Lesson 21 Practice and Packet will be on your Lesson 22 list."}],
  "tip": "When you read anything this week, ask: what is it mostly about, and what proves it?",
  "notes": {"do": "Open the course page and go through the Lesson 21 task list with her (and with Tia if she is there). Tell her the spelling check score. Lesson 22 is Thursday, in person.",
            "say": "\"Three lessons ago you learned the word topic. Today you wrote your own text with a hidden main idea. That is a big jump.\"",
            "ask": "\"What are the two parts of today's routine?\" (State it. Prove it.)"}},
]

set1 = [
 F("<b>A note from Mom</b> (trash day): which sentence <b>states</b> the main idea? Type its number.", N(1), "Sentence 1. Every other sentence tells more about trash day.", "Which sentence do the others tell more about?", vis=TRASH),
 M("Which sentence <b>restates</b> the main idea of Mom's trash day note best?", [("The truck is loud.", "That is a minor detail."), ("Roll the green can to the end of the driveway.", "That is one detail, copied from the note."), ("Trash day is Thursday, so the can and the bin must go out early.", None), ("Trash is smelly.", "The note does not say that.")], "It covers the whole note in new words, and it is a compound sentence joined with <b>so</b>.", vis=TRASH),
 F("The job is not finished when the truck leaves. Which sentence in Mom's trash day note <b>proves</b> it? Type its number.", N(5), "Sentence 5: Bring both back in after lunch.", "Find the sentence about after lunch.", vis=TRASH),
 F("Which sentence in Mom's trash day note is <b>minor</b>: interesting, but not needed to prove the main idea? Type its number.", N(4), "Sentence 4: the loud truck is interesting, but it is not part of the job.", "Which sentence could you take out and still know what to do?", vis=TRASH),
 M("<b>Sign at the playground</b>: no sentence in the text states the main idea. Which of these says the implied main idea best?", [("The rules keep everyone safe at the playground.", None), ("Take turns on the slide.", "That is one rule."), ("Playgrounds have slides.", "That is not what the sign is mostly about."), ("Bikes are dangerous.", "The sign does not say that.")], "Each line is a rule that keeps children safe.", vis=PLAY),
 F("Wheels are not allowed in the play area. Which sentence on the <b>playground sign</b> proves it? Type its number.", N(2), "Sentence 2: No bikes or scooters on the wood chips.", "Find the sentence about bikes.", vis=PLAY),
 F("Bailey pointed to two sentences in the note to show that her answer was right. Those two sentences are her ____. (Use a word from your word cards.)", ["evidence"], "<i>Evidence</i> is the facts or details that prove an answer.", "It starts with ev-."),
 SC("Before the movie started, Bailey watched a short ____ of it.", "pre-", "preview", "pre + view"),
 SC("Everyone laughed and had fun at game night. It was an ____ evening.", "-able", "enjoyable", "enjoy + able"),
 comp_mcq("Which one is a <b>compound sentence</b>?", "The truck was loud, and River woke up.", [("The loud truck woke River and Cam.", NOT2), ("River woke up and barked.", NOT2), ("When the truck came down the street.", "This is not a complete sentence.")], 1, "Cover <b>and</b>: <i>The truck was loud.</i> <i>River woke up.</i> Both sides are complete sentences."),
]
set2 = [
 F("<b>Sunflowers</b> (seed packet): which sentence <b>states</b> the main idea? Type its number.", N(5), "Sentence 5. It comes last. The other sentences tell what sunflowers need.", "Which sentence do the others tell more about?", vis=SUNFLOWER),
 M("Which sentence <b>restates</b> the main idea of the seed packet best?", [("Sunflowers are easy to grow, but they need sun, water and the right depth.", None), ("Some sunflowers are very tall.", "That is a minor detail."), ("Plant each seed one inch deep.", "That is one detail, copied from the packet."), ("Flowers are pretty.", "The packet does not say that.")], "It covers the whole text in new words, and it is a compound sentence joined with <b>but</b>.", vis=SUNFLOWER),
 F("A shady corner is a bad place to plant sunflowers. Which sentence on the <b>seed packet</b> proves it? Type its number.", N(2), "Sentence 2: Pick a spot that gets sun all day.", "Find the sentence about sun.", vis=SUNFLOWER),
 F("Which sentence on the seed packet is <b>minor</b>: interesting, but not needed to prove the main idea? Type its number.", N(3), "Sentence 3: how tall they grow is interesting, but it does not tell what they need.", "Which sentence does not tell you how to grow them?", vis=SUNFLOWER),
 M("<b>A text from Dad</b>: no sentence in the text states the main idea. Which of these says the implied main idea best?", [("River got two shots.", "That is one detail."), ("Dad is always early.", "The text does not say that."), ("Cam does not like the vet.", "The text does not say that."), ("The dogs' visit to the vet went well.", None)], "A brave dog, a treat and two healthy dogs all show a good visit.", vis=VETTEXT),
 F("River was brave. Which sentence in <b>Dad's text</b> proves it? Type its number.", N(2), "Sentence 2: River got two shots and did not make a sound.", "Find the sentence about shots.", vis=VETTEXT),
 F("Mom asks what the long flyer says. Bailey tells her only the most important ideas, in two short sentences. Bailey chose to ____ the flyer. (Use a word from your word cards.)", ["summarize"], "<i>Summarize</i> means to tell the most important ideas in a few words.", "It starts with sum-."),
 SC("Cam got two treats, and River got none. That was ____.", "un-", "unfair", "un + fair"),
 SC("Grandpa saw a small ____ in the grass. It was a lizard running by.", "-ment", "movement", "move + ment"),
 comp_mcq("Which one has <b>two complete sentences</b> joined with a comma and a joining word?", "River got two shots, but Cam only got weighed.", [("River and Cam went to the vet.", NOT2), ("River got two shots and a treat.", NOT2), ("After the dogs got home from the vet.", "This is not a complete sentence.")], 2, "Cover <b>but</b>: <i>River got two shots.</i> <i>Cam only got weighed.</i> Both sides are complete sentences."),
]
set3 = [
 F("<b>Winter Reading Challenge</b> (library flyer): which sentence <b>states</b> the main idea? Type its number.", N(1), "Sentence 1. The other sentences tell how the challenge works.", "Which sentence do the others tell more about?", vis=CHALLENGE),
 M("Which sentence <b>restates</b> the main idea of the library flyer best?", [("The challenge chart has a snowman on it.", "That is a minor detail."), ("Sign up at the front desk.", "That is one detail, copied from the flyer."), ("Libraries are quiet.", "The flyer does not say that."), ("Kids read every day and fill a chart, and then they earn a free book.", None)], "It covers the whole flyer in new words, and it is a compound sentence joined with <b>and</b>.", vis=CHALLENGE),
 F("You have to do something every single day. Which sentence on the <b>library flyer</b> proves it? Type its number.", N(4), "Sentence 4: Read for 20 minutes every day and mark your chart.", "Find the words <i>every day</i>.", vis=CHALLENGE),
 F("Which sentence on the library flyer is <b>minor</b>: interesting, but not needed to prove the main idea? Type its number.", N(2), "Sentence 2: the snowman is fun, but it does not tell how to earn the book.", "Which sentence does not tell you what to do?", vis=CHALLENGE),
 M("<b>A note from Grandma</b>: no sentence in the text states the main idea. Which of these says the implied main idea best?", [("Heat the oven to 350 degrees.", "That is one step."), ("Grandma's note tells how to heat up the dinner she made.", None), ("Grandma is a good cook.", "The note does not say that."), ("Ovens are hot.", "That is not what the note is mostly about.")], "Every line is a step for getting the dish ready for dinner.", vis=CASSEROLE),
 F("The dish should not be eaten straight out of the oven. Which sentence in <b>Grandma's note</b> proves it? Type its number.", N(4), "Sentence 4: Let it cool for 5 minutes before you serve it.", "Find the sentence about cooling.", vis=CASSEROLE),
 F("The note says, <i>River and Cam need fresh water all day long.</i> Bailey says, <i>The dogs must always have water.</i> She did not copy the note. She chose to ____ it. (Use a word from your word cards.)", ["restate"], "<i>Restate</i> means to say it again in your own words.", "It starts with re-."),
 SC("The dogs were asleep, and the house was quiet. It was a ____ afternoon.", "-ful", "peaceful", "peace + ful"),
 SC("Bailey could not sit still while she waited for Grandma. She felt ____.", "-less", "restless", "rest + less"),
 comp_mcq("Only one of these is a <b>compound sentence</b>. Which one?", "The oven beeped, so Bailey put the dish in.", [("Bailey and Dad set the table.", NOT2), ("Bailey opened the oven and looked inside.", NOT2), ("Because the oven was hot.", "This is not a complete sentence.")], 0, "Cover <b>so</b>: <i>The oven beeped.</i> <i>Bailey put the dish in.</i> Both sides are complete sentences."),
]

slides = [
 {"type": "hello", "title": "On Your Own: State It and Prove It", "text": "In class you stated main ideas in your own words and proved them with evidence. Now prove it on your own. It takes about 25 minutes and ends with <b>Show What You Know</b>.", "visual": {"kind": "emoji", "text": "🏆🔎"}},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone", "text": "Find someone at home. Teach them. Say it out loud before you go on.",
  "prompts": ["Tell them about the alligator sign. <b>State</b> its main idea in one compound sentence.", "<b>Prove</b> it: tell them two rules from the sign. Use the word <b>evidence</b>.", "Read them the 4 sentences you wrote in class. Can they find your main idea?"],
  "starters": ["The sign is mostly about …, so …", "My evidence is … and …", "Can you find my main idea? …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": WORDS},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "All eight words", "text": "One more round on all eight spelling words. Read the clue. Type the whole word.",
  "items": [
   SP("Not fair: ____ &nbsp;(prefix <b>un-</b>)", "unfair", "un + fair."),
   SP("To read something <b>again</b>: ____ &nbsp;(prefix <b>re-</b>)", "reread", "re + read."),
   SP("To look at something <b>before</b> you read it: ____ &nbsp;(prefix <b>pre-</b>)", "preview", "pre + view. View is spelled v-i-e-w."),
   SP("To read something the <b>wrong</b> way: ____ &nbsp;(prefix <b>mis-</b>)", "misread", "mis + read. Only one s."),
   SP("Full of peace: ____ &nbsp;(suffix <b>-ful</b>)", "peaceful", "peace + ful. The suffix -ful has one L."),
   SP("Not able to rest or stay still: ____ &nbsp;(suffix <b>-less</b>)", "restless", "rest + less. Two s's at the end."),
   SP("Something you can enjoy is ____. &nbsp;(suffix <b>-able</b>)", "enjoyable", "enjoy + able. Keep the y."),
   SP("A group of people working together to change something is a ____. &nbsp;(move + suffix <b>-ment</b>)", "movement", "move + ment. Keep the e in move.")]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Fix the sentence",
  "items": [
   M("This sentence has a mistake: <b>The bowl was empty but, Bailey filled it.</b> Which one fixes it?", [("The bowl was empty, but Bailey filled it.", None), ("The bowl was empty but Bailey filled it.", "It still needs a comma before <b>but</b>."), ("The bowl was empty, Bailey filled it.", "A comma alone cannot join two sentences. Keep the joining word."), ("The bowl, was empty but Bailey filled it.", "The comma goes between the two sentences, right before <b>but</b>.")], "The comma goes before the joining word: The bowl was empty<b>, but</b> Bailey filled it."),
   comp_mcq("Which one is a <b>compound sentence</b>?", "Dad grilled the hot dogs, and Mom cut the watermelon.", [("Dad and Mom made lunch.", NOT2), ("Dad grilled hot dogs and corn.", NOT2), ("While Dad grilled the hot dogs.", "This is not a complete sentence.")], 3, "Cover <b>and</b>: <i>Dad grilled the hot dogs.</i> <i>Mom cut the watermelon.</i> Both sides are complete sentences."),
   F("It was hot outside, ____ Bailey put ice in the dogs' water bowl.<br>(Type the joining word that shows <b>what happened because of the first part</b>: and, but, so, or.)", ["so"], "<b>so</b> shows a result: It was hot outside, so Bailey put ice in the dogs' water bowl.", "The ice is there because of the heat. Which word shows a result?")]},
 {"type": "learn", "kick": "Remember", "title": "State it. Prove it.", "text": "Read the tag. Then follow the two steps.", "visual": HELMET,
  "steps": [
   {"text": "<b>State it</b> in your own compound sentence: A helmet has to fit the right way, or it cannot protect you."},
   {"text": "<b>Prove it</b> with two details: sentence 2 (level, just above your eyebrows) and sentence 4 (the buckle snug under your chin)."}],
  "tip": "Your evidence must come from the text, and it must help show the main idea is true."},
 {"type": "sort", "kick": "Sort it", "title": "Does it prove it?", "text": "The main idea: <b>Reading every day makes you a stronger reader.</b><br>Tap a card, then tap the box.",
  "buckets": ["✅ Proves it<br><small>good evidence</small>", "❌ Does not prove it<br><small>true, but not evidence</small>"],
  "items": [
   {"text": "You meet new words in every book.", "b": 0, "why": "New words make you a stronger reader.", "hint": "Does it tell HOW reading makes you stronger?"},
   {"text": "Some books have shiny covers.", "b": 1, "why": "It is about books, but it proves nothing about getting stronger.", "hint": "Does it tell HOW reading makes you stronger?"},
   {"text": "The more you read, the faster and smoother you read.", "b": 0, "why": "It shows one way daily reading makes you stronger.", "hint": "Does it tell HOW reading makes you stronger?"},
   {"text": "The library closes at 6:00.", "b": 1, "why": "True, but it is not evidence for this main idea.", "hint": "Could you take it away and still prove the main idea?"},
   {"text": "Each book teaches you facts you can use to understand the next one.", "b": 0, "why": "It shows one way daily reading makes you stronger.", "hint": "Does it tell HOW reading makes you stronger?"},
   {"text": "Bailey's bookmark has a dog on it.", "b": 1, "why": "A fun detail, but it proves nothing.", "hint": "Could you take it away and still prove the main idea?"}],
  "done": "Evidence must do more than fit the topic. It must help show the main idea is true."},
 {"type": "tap", "kick": "Your turn", "title": "On the dog food bag", "text": "Read the feeding guide. State it. Prove it.", "visual": FOODBAG,
  "items": [
   F("Which sentence <b>states</b> the main idea? Type its number.", N(1), "Sentence 1: Feed your dog the right amount for its weight.", "Which sentence do the others tell more about?"),
   M("Which sentence <b>restates</b> the main idea best?", [("Always keep fresh water nearby.", "That is one detail, copied from the bag."), ("Dogs love to eat.", "The bag does not say that."), ("A dog's weight tells how much food it needs, so small dogs get less and large dogs get more.", None), ("A large dog may need three cups.", "That is one detail.")], "It covers the feeding guide in new words, and it is a compound sentence joined with <b>so</b>."),
   F("A big dog eats more than a small dog. Which sentence helps prove it? Type the number of <b>one</b> sentence.", N(2) + N(3), "Sentence 2 (a small dog: about one cup) and sentence 3 (a large dog: three cups or more) prove it together.", "Find a sentence that gives an amount of food.")]},
 {"type": "tap", "kick": "Reading proof", "title": "A text from Mom", "text": "This is a real text message. Point to the sentence that proves each answer.", "visual": MOMTEXT,
  "items": [
   M("No sentence in the text states the main idea. Which of these says the implied main idea best?", [("Mom needs dog food.", "That is one detail."), ("Stores have long lines.", "That is not what the message is mostly about."), ("Mom will be home late, so Bailey has two jobs to do while she waits.", None), ("Mom is having a bad day.", "The message does not say that.")], "The message tells why Mom is late and what Bailey should do until 5:00."),
   F("Mom still has shopping to do. Which sentence <b>proves</b> it? Type its number.", N(2), "Sentence 2: The line is long, and I still need dog food.", "Find the sentence about dog food."),
   F("Sentence 2 is a <b>compound sentence</b>. What is its joining word?", ["and"], "The line is long<b>, and</b> I still need dog food.", "Look right after the comma.")]},
 {"type": "tap", "kick": "Word work", "title": "Words in action",
  "items": [
   F("The things you do in the same order every morning are your morning ____. (Use a word from your word cards.)", ["routine"], "A <i>routine</i> is what you do in the same order every day.", "It starts with rou-."),
   M("Which one is a <b>benefit</b> of walking the dogs every day?", [("The dogs stay healthy and calm.", None), ("The leash is red.", "That is a detail, not a good thing that comes from walking."), ("It might rain.", "That is not a good thing that comes from walking."), ("The park is far away.", "That is not a good thing that comes from walking.")], "A <i>benefit</i> is a good thing that comes from something."),
   F("When you tell only the most important ideas in a few words, you ____. (Use a word from your word cards.)", ["summarize"], "<i>Summarize</i> means to tell the most important ideas in a few words.", "It starts with sum-.")]},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F("Use long division: <b>608 ÷ 7</b> = ____ &nbsp; (use R for the remainder)", ["86 R 6", "86R6", "86 r 6", "86 remainder 6", "86 rem 6", "86 r6"], "608 ÷ 7 = 86 R 6. Check: 86 × 7 + 6 = 608.", "Go one step at a time. At the end, whatever is left after the last subtraction is the remainder.", hint="7 does not fit in 6, so start with 60: how many 7s fit in 60?", ph="like 12 R 3", vis={"kind": "longdiv", "text": "\n   ____\n7 ) 608"}),
   F("Grandma shares <b>50 cookies</b> equally among <b>6</b> plates and keeps the rest for Grandpa. How many cookies does Grandpa get?", ["2", "two", "2 cookies", "two cookies"], "50 ÷ 6 = 8 R 2. The question asks what is left over, so the answer is the remainder: <b>2 cookies</b>.", "Divide first: 50 ÷ 6. Then read the question again: what does it ask for?", hint="Grandpa gets what is LEFT. Which part of the answer is that?")]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]

practice = {"intro": "Three tries on each one, but only your first try counts. State the main idea in your head first. Then point to the sentence that proves it.",
 "questions": [
  F("<b>A Banana Bread Tip</b>: which sentence <b>states</b> the main idea? Type its number.", N(1), "Sentence 1: Ripe bananas make the best banana bread.", "Which sentence do the others tell more about?", vis=BANANA),
  M("Which sentence <b>restates</b> the main idea of the banana bread tip best?", [("Green bananas are hard to mash.", "That is one detail."), ("Ripe bananas are sweet and soft, so they make the best banana bread.", None), ("Grandma has an old recipe card.", "That is a minor detail."), ("Bananas are fruit.", "Too big, and it is not what the card is mostly about.")], "It covers the tip in new words, and it is a compound sentence joined with <b>so</b>.", vis=BANANA),
  F("A banana with brown spots is a good choice. Which sentence on the <b>recipe card</b> proves it? Type its number.", N(2), "Sentence 2: Brown spots on the peel mean the banana is sweet.", "Find the sentence about brown spots.", vis=BANANA),
  F("Which sentence on the recipe card is <b>minor</b>: interesting, but not needed to prove the main idea? Type its number.", N(5), "Sentence 5: how old the card is does not tell why ripe bananas are best.", "Which sentence is not about bananas?", vis=BANANA),
  M("<b>Sign at the pool</b>: no sentence in the text states the main idea. Which of these says the implied main idea best?", [("Walk on the pool deck.", "That is one rule."), ("Pools are deep.", "That is not what the sign is mostly about."), ("Thunder is loud.", "The sign does not say that."), ("The pool rules keep swimmers safe.", None)], "Each line is a rule that keeps swimmers safe.", vis=POOL),
  F("Running is not allowed. Which sentence on the <b>pool sign</b> proves it? Type its number.", N(2), "Sentence 2: Walk on the pool deck.", "Find the sentence that tells how to move.", vis=POOL),
  F("A storm is coming. Which sentence on the <b>pool sign</b> tells swimmers what to do? Type its number.", N(4), "Sentence 4: Get out of the pool when you hear thunder.", "Find the sentence about thunder.", vis=POOL),
  F("Something you cannot do without is ____. (Use a word from your word cards.)", ["essential"], "<i>Essential</i> means needed.", "It starts with ess-."),
  F("A good thing that comes from something is a ____. (Use a word from your word cards.)", ["benefit"], "A <i>benefit</i> is a good thing that comes from something.", "It starts with ben-."),
  SP("To read something the <b>wrong</b> way: ____ &nbsp;(prefix <b>mis-</b>)", "misread", "mis + read. Only one s."),
  comp_mcq("Which one is a <b>compound sentence</b>?", "Grandma mashed the bananas, and Bailey stirred the batter.", [("Grandma and Bailey made banana bread.", NOT2), ("Grandma mashed and stirred the bananas.", NOT2), ("After the bread came out of the oven.", "This is not a complete sentence.")], 2, "Cover <b>and</b>: <i>Grandma mashed the bananas.</i> <i>Bailey stirred the batter.</i> Both sides are complete sentences."),
 ]}

packet = {"title": "Prove It: State It and Prove It", "pages": [
 [{"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [
    {"type": "match", "text": "1. Match each word to its meaning.",
     "left": ["evidence", "summarize", "restate", "compound sentence", "essential", "routine", "benefit"],
     "right": ["to say it again in your own words", "needed; you cannot do without it", "details that prove an answer", "a good thing that comes from something", "to tell the main ideas in a few words", "what you do in the same order every day", "two sentences joined into one"]}]},
  {"title": "Part 2: Word and Sentence Workshop", "directions": "Write the spelling word that fits. Then fix the sentence.", "items": [
    {"type": "fill", "text": "2. not fair: __________ &nbsp;&nbsp; read again: __________ &nbsp;&nbsp; full of peace: __________", "lines": 0},
    {"type": "fill", "text": "3. cannot sit still: __________ &nbsp;&nbsp; fun to do: __________ &nbsp;&nbsp; look before: __________", "lines": 0},
    {"type": "problem", "text": "4. Fix it and write it again: &nbsp; Cam was muddy so, Bailey got the hose.", "lines": 1}]},
  {"title": "Part 3: Does it prove it?", "directions": "The main idea: A microchip can help a lost pet get back home. Circle one.", "items": [
    {"type": "choice", "text": "5. A shelter can scan the number and call the owner.", "options": ["Proves it", "Does not prove it"]},
    {"type": "choice", "text": "6. The chip is about the size of a grain of rice.", "options": ["Proves it", "Does not prove it"]}]}],
 [{"title": "Part 4: A note from Grandma", "directions": "Read the note. State it. Prove it.<br><br>Bailey, (1) Thank you for helping in the garden on Saturday. (2) You pulled every weed in the pepper bed. (3) You carried the heavy watering can by yourself. (4) You even found my lost glove! (5) Grandpa and I could not have finished without you. &nbsp; Love, Grandma", "items": [
    {"type": "write", "text": "7. State the main idea in your own compound sentence. Use <b>and</b>, <b>but</b> or <b>so</b>.", "lines": 2},
    {"type": "fill", "text": "8. Two sentences that prove it: ____ and ____", "lines": 0}]},
  {"title": "Part 5: A sign at the library", "directions": "No sentence states the main idea.<br><br>(1) Use a quiet voice. (2) Put books on the cart when you are done. (3) Keep food and drinks in the lobby. (4) Ask at the desk if you need help.", "items": [
    {"type": "write", "text": "9. State the main idea in your own sentence.", "lines": 2},
    {"type": "fill", "text": "10. Two details that prove it: ____ and ____", "lines": 0}]},
  {"title": "Part 6: You are the author", "directions": "Write in complete sentences.", "items": [
    {"type": "write", "text": "11. Write 4 sentences about your family: one main idea and three details that prove it. Underline the main idea.", "lines": 4}]}]]}

teacher = {
 "objective": "Bailey proves the unit (in person; she taps and types her own answers): she reads two short real-world texts (a safety sign and a newsletter article), states each main idea in her own compound sentence, and proves it with two details from the text, leaving out details that are only interesting. She also writes her own four-sentence text with a main idea and three supporting details. Workshop: the week's spelling check on all 8 words, and telling a true compound sentence from a sentence that only has <i>and</i> in it.",
 "materials": [
  "The <b>Class lesson</b> on a laptop or tablet (teacher code 9110); she taps and types her own answers",
  "Whiteboard and marker: <b>State it → Prove it</b>",
  "Paper and a pencil for Bailey (she writes her compound sentences and her own four-sentence text)",
  "Two sticky notes labeled <b>State it</b> and <b>Prove it</b>, and a highlighter",
  "Your notes page for the spelling check: her first-try score out of 8 and any missed words",
  "Her book, <i>How to Train Your Dragon</i>, for the Book Talk",
  "Lesson 21 Packet (2 pages): do not send it home today. The Lesson 21 Practice and Packet, and Reading Power: Key Details, are on the Lesson 22 task list; print the packet for Thursday"],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Paper, sticky notes and whiteboard on the table; put her spelling list away. Ask about Monday night's check and the roof sentence for the Dr. King text."},
  {"time": "0:02–0:08", "block": "Book Talk", "do": "Class slide 2. What happened since yesterday; she states the main idea of that part in one sentence and proves it with two events."},
  {"time": "0:08–0:18", "block": "Word and Sentence Workshop: spelling check", "do": "Class slides 3–4. You say each of the 8 words once; she types it; record her first-try score out of 8. Then fix a comma, choose <i>but</i>, and pick the true compound sentence."},
  {"time": "0:18–0:23", "block": "Word Power", "do": "Class slide 5. She reads each card and makes her own sentence; State it → Prove it on the whiteboard."},
  {"time": "0:23–0:31", "block": "State it. Prove it. (model)", "do": "Class slides 6–7. The alligator sign: she says her own main idea first, then compares; two rules as evidence; she touches each sticky note as she does that step."},
  {"time": "0:31–0:35", "block": "Does it prove it?", "do": "Class slide 8. She sorts six details for <i>River and Cam need a walk every day</i> and says why before each tap."},
  {"time": "0:35–0:39", "block": "Fix a friend's answer", "do": "Class slide 9. Zoe gave only a topic; Maya's proof is not from the text; sentence 1 is the reason, not a rule."},
  {"time": "0:39–0:47", "block": "Her turn: Microchips (hands-on writing)", "do": "Class slide 10. On paper first: her own compound sentence and two evidence numbers. Then the four questions on the screen."},
  {"time": "0:47–0:52", "block": "Write your own", "do": "Class slide 11. She writes 4 sentences with a hidden main idea; you find it and name two details that prove it."},
  {"time": "0:52–0:54", "block": "The Prove-it steps", "do": "Class slide 12. Six steps in order, from memory first."},
  {"time": "0:54–0:56", "block": "Word work", "do": "Class slide 13. Evidence, essential, restate; benefit and routine in her own sentences."},
  {"time": "0:56–0:59", "block": "Exit ticket", "do": "Class slide 14. Dad's note, alone: main idea sentence (2), best restatement, proof sentence (1). Note any miss for Thursday."},
  {"time": "0:59–1:00", "block": "Wrap-up", "do": "Class slide 15. Course page: the Lesson 21 task list. Tell her the spelling score. Lesson 22 is Thursday, in person."}],
 "watch": [
  "Copying a sentence from the text as her main idea. Say: \"That is the author's sentence. Restate it: say it your way.\"",
  "A main idea sentence that is not compound, or has no comma. Have her cover the joining word and read each side.",
  "Calling any sentence with <i>and</i> a compound sentence (\"River and Cam ran\"). Ask: \"Is there a whole sentence on each side of <i>and</i>?\"",
  "Evidence that is on the topic but does not prove the main idea (the size of the chip, the color of a collar). Ask: \"Does it help show the main idea is true?\"",
  "Evidence from her own head instead of the text. Ask: \"Put your finger on the words.\"",
  "Taking sentence 1 as the main idea every time (the alligator sign, Dad's note). Ask: \"Do the other sentences all tell more about that one?\"",
  "Spelling check: count only the first try. Do not coach during the check; go over misses right after it."],
 "packet_key": [
  {"item": "1", "answer": "evidence → details that prove an answer; summarize → to tell the main ideas in a few words; restate → to say it again in your own words; compound sentence → two sentences joined into one; essential → needed; you cannot do without it; routine → what you do in the same order every day; benefit → a good thing that comes from something"},
  {"item": "2", "answer": "unfair, reread, peaceful"},
  {"item": "3", "answer": "restless, enjoyable, preview"},
  {"item": "4", "answer": "Cam was muddy, so Bailey got the hose. (comma before <i>so</i>)"},
  {"item": "5", "answer": "Proves it"},
  {"item": "6", "answer": "Does not prove it (interesting, but minor)"},
  {"item": "7", "answer": "Answers vary; her own compound sentence that covers the note. Example: Bailey worked hard in the garden, so Grandma wrote to thank her."},
  {"item": "8", "answer": "Any two of 2, 3, 4 and 5 (2 and 3 are the strongest)."},
  {"item": "9", "answer": "Answers vary. Example: These rules keep the library a good place for everyone."},
  {"item": "10", "answer": "Any two of 1, 2, 3, 4"},
  {"item": "11", "answer": "Answers vary; four complete sentences, the main idea underlined, and three details that truly support it."}],
 "notes": "Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Thursday. If she scores under 90, open Lesson 22 (Thursday, in person) with 8 minutes on whichever part slipped most: finding the stated main idea, choosing the best restatement, or picking evidence that truly proves it (use Dad's note and the two sticky notes); then she retakes Show What You Know (a brand-new question set). The week's spelling check is inside today's class lesson (Class slide 3): you say the words, she types them, and you record her first-try score out of 8; no one at home gives a test. Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. This list adds nothing to Wednesday; Wednesday holds only her Lesson 20 list (the Lesson 20 Practice, the Lesson 20 Packet and Reading Power: Main Idea & Details). Reading Power: Key Details is not on this list; it is on the Lesson 22 task list. The Lesson 21 Practice and the Lesson 21 Packet are not on this list either: they go on the Lesson 22 task list, so print the Lesson 21 Packet to hand her on Thursday. " + SKILL}

L = {"student": "bailey", "n": 21, "title": "Prove It: State It and Prove It",
 "goal": "I can state the main idea of a real-world text in my own compound sentence and prove it with two details.",
 "card": {"desc": "Prove-it day for main idea and details, in person. Bailey reads a <b>safety sign</b> and a <b>newsletter article</b>, states each main idea in her own compound sentence, proves it with two details, and writes her own short text with a hidden main idea. The week's <b>spelling check</b> on all 8 words is inside the class lesson. Seven new words, including <b>evidence</b> and <b>restate</b>."},
 "win": "You stated it, and you proved it with real evidence!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Tuesday night: do the <a href=\"lesson-21.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
  "Tuesday night: read your chapter book for 10 minutes. Then state what that part was mostly about in one compound sentence.",
  "Lesson 22 is <b>Thursday, in person</b>. Bring the 4 sentences you wrote in class."],
 "also": []}
if __name__ == "__main__": save(L)
