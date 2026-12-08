import re
def patch(f, reps, regex=()):
    s = open(f).read()
    for a, b in reps:
        assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    for a, b in regex:
        s, n = re.subn(a, b, s, flags=re.S); assert n == 1, (f, n, a[:60])
    open(f, "w").write(s)

# ---------- common: plurals
patch("common.py", [
 ('DEF = ["definition", "a definition", "definition clue", "defanition", "definiton"]', 'DEF = ["definition", "definitions", "a definition", "definition clue", "defanition", "definiton"]'),
 ('SYN = ["synonym", "a synonym",', 'SYN = ["synonym", "synonyms", "a synonym",'),
 ('ANT = ["antonym", "an antonym",', 'ANT = ["antonym", "antonyms", "an antonym", "opposites",'),
])

# ---------- L22
KD = 'RP + "KCE_RP_U7L1_KeyDetails.html"'
patch("l22.py", [
 # 3: teach proof items
 ('''   M("Fragile things break easily. Which sentence from the note <b>proves</b> it?",
     [plain(NOTE_S[1]), plain(NOTE_S[3]), "Grandma and Grandpa are coming for supper at six.", plain(NOTE_S[2])], 3,
     "A glass bowl and a teacup both break easily. The examples prove the meaning.",
     ["This sentence is about how clean the kitchen should be.", "This sentence is about the dogs and the doorbell.", "This sentence tells who is coming. It does not use the word fragile.", None], visual=NOTE),''',
  '''   M("Which words in the note <b>prove</b> that fragile things break easily?",
     ["or perfectly clean", "so take Cam outside first", "which means turn it on early", "such as the glass bowl and Grandma's teacup"], 3,
     "A glass bowl and a teacup both break easily. The examples prove the meaning.",
     ["These words restate immaculate. They are about how clean the kitchen is.", "These words tell what to do with Cam.", "These words explain preheat.", None], visual=NOTE),'''),
 ('''   M("You think <i>frantic</i> means wild and upset. Which sentence proves it?",
     [plain(NOTE_S[3]), plain(NOTE_S[0]), "I misplaced my reusable bags again, so please look for them.", "Thank you for being so thoughtful!"], 0,
     "River stays calm, <b>but</b> Cam gets frantic. Frantic is the opposite of calm, and Mom wants Cam outside.",
     [None, "This sentence is about the oven.", "This sentence is about Mom's bags.", "This sentence thanks you. It does not tell about Cam."], visual=NOTE)],''',
  '''   M("You think <i>frantic</i> means wild and upset. Which words in the note <b>prove</b> it?",
     ["River stays calm with visitors, but", "such as the glass bowl", "so it is hot when I get home", "Thank you for being so thoughtful"], 0,
     "River stays calm, <b>but</b> Cam gets frantic. Frantic is the opposite of calm, and Mom wants Cam outside.",
     [None, "These words give an example of a fragile thing.", "These words are about the oven.", "These words thank you. They do not tell how Cam acts."], visual=NOTE)],'''),
 ('"do": "She reads the proof sentence out loud each time and puts a finger on the signal word."', '"do": "She reads the whole proof sentence out loud each time and puts a finger on the signal word."'),
 # after-class label
 ('''   M("<i>Obedient</i> means doing what you are told. Which sentence on the label proves it?",
     [plain(LABEL_S[0]), plain(LABEL_S[3]), plain(LABEL_S[2]), plain(LABEL_S[1])], 2,
     "Sitting, staying and coming when called are all examples of doing what you are told.",
     ["This sentence explains nutritious.", "This sentence is about fresh and stale treats.", None, "This sentence explains petite."], visual=LABEL),''',
  '''   M("Which words on the label <b>prove</b> that obedient means doing what you are told?",
     ["which means they are full of things", "but treats left in an open bag", "such as sitting, staying and coming when called", "or very small"], 2,
     "Sitting, staying and coming when called are all examples of doing what you are told.",
     ["These words explain nutritious.", "These words are about fresh and stale treats.", None, "These words restate petite."], visual=LABEL),'''),
 ('''   M("<i>Stale</i> means old and no longer fresh. Which sentence on the label proves it?",
     [plain(LABEL_S[3]), plain(LABEL_S[1]), plain(LABEL_S[0]), plain(LABEL_S[2])], 0,
     "Sealed treats stay fresh, <b>but</b> treats left open turn stale. Stale is the opposite of fresh.",
     [None, "This sentence explains petite.", "This sentence explains nutritious.", "This sentence is about rewards. It does not use the word stale."], visual=LABEL)]},''',
  '''   M("Which words on the label <b>prove</b> that stale means old and no longer fresh?",
     ["Sealed treats stay fresh, but", "or very small, so it is easy to chew", "which means they are full of things", "such as sitting, staying"], 0,
     "Sealed treats stay fresh, <b>but</b> treats left open turn stale. Stale is the opposite of fresh.",
     [None, "These words restate petite.", "These words explain nutritious.", "These words give examples of obedient actions."], visual=LABEL)]},'''),
 # check sets
 ('''   [plain(POOL_S[1]), plain(POOL_S[2]), plain(POOL_S[0]), plain(POOL_S[3])], 1,
   "The shallow end is safe, <b>but</b> the deep end can be hazardous. Hazardous is the opposite of safe.",
   ["This sentence is about rafts and tubes. It does not use the word hazardous.", None, "This sentence explains supervised, not hazardous.", "This sentence is a rule about walking. It does not use the word hazardous."], visual=POOL),''',
  '''   ["on busy days", "safe for beginners, but", "which means an adult is watching", "Please walk"], 1,
   "The shallow end is safe, <b>but</b> the deep end can be hazardous. Hazardous is the opposite of safe.",
   ["These words tell when rafts and tubes are not allowed.", None, "These words explain supervised.", "These words start a rule about the pool deck."], visual=POOL),'''),
 ('M("<i>Hazardous</i> means dangerous. Which sentence on the sign proves it?",', 'M("Which words on the sign <b>prove</b> that hazardous means dangerous?",'),
 ('''   [plain(CHILI_S[3]), plain(CHILI_S[1]), plain(CHILI_S[2]), plain(CHILI_S[0])], 2,
   "<i>Or cook gently</i> restates simmer in the same sentence.",
   ["This sentence is about how spicy the chili is.", "This sentence is about beans. It does not use the word simmer.", None, "This sentence explains dice, not simmer."], visual=CHILI),''',
  '''   ["Kids like mild chili, but", "such as black beans and kidney beans", "or cook gently, for one hour", "which means cut it into small cubes"], 2,
   "<i>Or cook gently</i> restates simmer, and one hour is a long, slow time.",
   ["These words are about how spicy the chili is.", "These words give examples of legumes.", None, "These words explain dice."], visual=CHILI),'''),
 ('M("<i>Simmer</i> means to cook gently. Which sentence on the card proves it?",', 'M("Which words on the card <b>prove</b> that simmer means to cook slowly on low heat?",'),
 ('''   [plain(GMA_S[3]), plain(GMA_S[1]), plain(GMA_S[0]), plain(GMA_S[2])], 0,
   "Last time the dogs were noisy, <b>but</b> Grandma hopes they are tranquil. Tranquil is the opposite of noisy.",
   [None, "This sentence explains transport, not tranquil.", "This sentence is about food. It does not use the word tranquil.", "This sentence explains prompt, not tranquil."], visual=GMA),''',
  '''   ["the dogs were noisy, but", "or carry, everything in his truck", "such as muffins and cinnamon rolls", "which means right on time"], 0,
   "Last time the dogs were noisy, <b>but</b> Grandma hopes they are tranquil. Tranquil is the opposite of noisy.",
   [None, "These words restate transport.", "These words give examples of pastries.", "These words explain prompt."], visual=GMA),'''),
 ('M("<i>Tranquil</i> means calm and quiet. Which sentence in the message proves it?",', 'M("Which words in the message <b>prove</b> that tranquil means calm and quiet?",'),
 # 9 materials + wrap notes
 ('''  "Packet (2 pages): print it to send home; page 1 on Sunday, page 2 next week (on Monday's task list)",''',
  '''  "Packet (2 pages): print it to send home; page 1 on Sunday, page 2 next week (on Monday's task list)",
  "Printed Lesson 21 Packet to hand her (it is on Saturday's line)",'''),
 ('Hand her the printed Lesson 22 Packet. Make sure', 'Hand her the printed Lesson 22 Packet and the printed Lesson 21 Packet (it is on Saturday\'s line). Make sure'),
 # 13
 ('(4) A dog takes care every single day.</i>', '(4) Taking care of a dog is an everyday job.</i>'),
 ('They all support sentence 4: a dog takes care every day.', 'They all support sentence 4: taking care of a dog is an everyday job.'),
 # 14
 ('NINJA = RP + "KCE_RP_U7L8_NonfictionNinja.html"', 'NINJA = ' + KD),
 ('<b>Reading Power: Nonfiction Ninja</b></a>. Read short nonfiction passages and look for context clues around the hard words. Aim for 90.', '<b>Reading Power: Key Details</b></a>. Find the details that prove each answer. Aim for 90.'),
 ('{"label": "Reading Power: Nonfiction Ninja", "url": NINJA,\n   "how": "Reading practice for this week. Do it on Sunday (it is on your task list). Read short nonfiction passages, find the main idea, and look for context clues around the hard words. Aim for 90 or more.',
  '{"label": "Reading Power: Key Details", "url": NINJA,\n   "how": "Reading practice for this week. Do it on Sunday (it is on your task list). Find the details that prove each answer. Aim for 90 or more.'),
 ('plus Reading Power: Nonfiction Ninja on Sunday.', 'plus Reading Power: Key Details on Sunday. Key Details moved here from Lesson 21, and Reading Power: Nonfiction Ninja is not assigned yet. Hand her the printed Lesson 21 Packet today.'),
])

# ---------- L23
patch("l23.py", [
 # 1, 2 postcard
 ('"Keep your dog on a short <b>lead</b> in the waiting room.",\n    "Some pets are <b>unsociable</b>.",', '"Please <b>check</b> in at the front desk when you arrive.",\n    "Some pets are <b>unfriendly</b>.",'),
 ('''   M("What does <b>lead</b> mean on the postcard?",
     ["to walk in front", "a heavy gray metal", "the main actor in a play", "a leash"], 3,
     "<i>Keep your dog on a short lead</i>: you keep a dog on a leash.",
     ["That is another meaning. Here it is a thing you keep a dog <i>on</i>.", "That is another meaning, and it is said a different way. A dog is kept on a leash.", "That is another meaning. Here it is a thing you keep a dog on.", None], visual=VET),
   M("<i>Unsociable</i> = un + social + able: not friendly with others. Which sentence proves it?",
     [plain(VET_S[1]), plain(VET_S[5]), plain(VET_S[3]), plain(VET_S[0])], 1,
     "They do not like to be near other animals. That is not being social.",
     ["This sentence is about being on time.", None, "This sentence tells what to do, but not what the word means.", "This sentence tells the day of the visit."], visual=VET)]},''',
  '''   M("What does <b>check</b> mean on the postcard?",
     ["a paper used to pay money", "a mark that shows something is right", "to tell someone you are here", "a pattern of squares"], 2,
     "<i>Check in at the front desk when you arrive</i>: you tell the desk that you are here.",
     ["That is another meaning. Here it is something you <i>do</i> at the front desk when you arrive.", "That is another meaning. Here it is something you do when you arrive.", None, "That is another meaning. Here it is something you do when you arrive."], visual=VET),
   M("<i>Unfriendly</i> = un + friend + ly: not friendly. Which sentence proves it?",
     [plain(VET_S[1]), plain(VET_S[5]), plain(VET_S[3]), plain(VET_S[0])], 1,
     "They do not like to be near other animals. That is not being friendly.",
     ["This sentence is about being on time.", None, "This sentence is about the front desk.", "This sentence tells the day of the visit."], visual=VET)]},'''),
 ('[plain(VET_S[0]), plain(VET_S[3]), plain(VET_S[2]), plain(VET_S[5])], 2,\n     "If you come late, the visit may be moved. So being punctual means not coming late.",\n     ["This sentence tells the day of the visit.", "This sentence is about the waiting room.",',
  '[plain(VET_S[0]), plain(VET_S[3]), plain(VET_S[2]), plain(VET_S[5])], 2,\n     "If you come late, the visit may be moved. So being punctual means not coming late.",\n     ["This sentence tells the day of the visit.", "This sentence is about the front desk.",'),
 # 4 suffix nudge
 ('PRE_NO = "Think of other words that start with the same part. What does the part add?"', 'PRE_NO = "Think of other words that start with the same part. What does the part add?"\nSUF_NO = "Think of other words that end with the same part. What does the part add?"'),
 ('"<b>-less</b> means without. Spotless means without a spot.", PRE_NO,', '"<b>-less</b> means without. Spotless means without a spot.", SUF_NO,'),
 ('"<b>-ful</b> means full of. Playful means full of play.", PRE_NO,', '"<b>-ful</b> means full of. Playful means full of play.", SUF_NO,'),
 # 6
 ('Type the spelling word: <i>I spilled the paint by accident. It was not ____.</i>', 'Type the spelling word: <i>Leaving the gate open twice in one day was pure ____.</i>'),
 # 11
 ('<i>A coat can be a jacket, ____ in Dad\'s message it is a layer of paint.</i>', '<i>A coat can be a jacket, ____ on a fence it is a layer of paint.</i>'),
 # 14
 ('{"text": "<b>Tuesday night:</b> the Lesson 23 Practice and page 2 of the Lesson 22 Packet."},\n   {"text": "<b>Wednesday:</b> the Lesson 23 Packet and the Reading Power lesson on context clues."}],',
  '{"text": "<b>Tuesday night:</b> only page 2 of the Lesson 22 Packet."},\n   {"text": "<b>Wednesday:</b> the Lesson 23 Practice, the Lesson 23 Packet and the Reading Power lesson on context clues."}],'),
 ('the rest on Tuesday night and Wednesday. Lesson 24 is Tuesday, in person, with the spelling check.', 'Tuesday night only page 2 of the Lesson 22 Packet; Wednesday the Lesson 23 Practice, the Lesson 23 Packet and Reading Power: Context Clues. Lesson 24 is Tuesday, in person, with the spelling check.'),
 ('The Lesson 23 Practice and page 2 of the Lesson 22 Packet are on Tuesday night; the Lesson 23 Packet and Reading Power: Context Clues are on Wednesday.', 'Tuesday night (after Lesson 24) has only page 2 of the Lesson 22 Packet; the Lesson 23 Practice, the Lesson 23 Packet (both pages) and Reading Power: Context Clues are on Wednesday.'),
 ('"Tuesday night: do the <a href=\\"practice-23.html\\">Lesson 23 Practice</a>. Then do page 2 of the <a href=\\"packet-22.html\\">Lesson 22 Packet</a>.",\n  "Wednesday: print the <a href=\\"packet-23.html\\">Lesson 23 Packet</a> and do both pages. <span data-ela></span>Then',
  '"Tuesday night: do page 2 of the <a href=\\"packet-22.html\\">Lesson 22 Packet</a>. That is all for tonight.",\n  "Wednesday: do the <a href=\\"practice-23.html\\">Lesson 23 Practice</a>. Print the <a href=\\"packet-23.html\\">Lesson 23 Packet</a> and do both pages. <span data-ela></span>Then'),
 # 10 placeholders
 ('save(L)\n', '''for _s in teach:
    for _q in _s.get("items", []):
        if isinstance(_q, dict) and _q.get("type") == "fill": _q["placeholder"] = "Say it. Jonathan types."
save(L)
'''),
])

# ---------- L24
patch("l24.py", [
 # 2 check -> handle
 ('''M("<i>Please <b>check</b> that the gate is locked before you let the dogs out.</i><br>What does <i>check</i> mean here?",
   ["a paper used to pay money", "a mark that shows something is right", "to look and make sure", "a pattern of squares"], 2,
   "<i>Please check that</i> is something you do: look and make sure.",
   ["That is another meaning. Here it comes after <i>please</i>, so it is an action.", "That is another meaning. Here it is an action about the gate.", None, "That is another meaning. Here it is an action about the gate."]),''',
  '''M("<i>The <b>handle</b> on the back door is loose, so pull it gently.</i><br>What does <i>handle</i> mean here?",
   ["to take care of a problem", "to touch with your hands", "the part you hold to open something", "a nickname"], 2,
   "It is <i>the handle on the back door</i>, a thing you pull: the part you hold to open the door.",
   ["That is another meaning. Here it is a thing <i>on the door</i>, not an action.", "That is another meaning. Here it is a thing on the door, not an action.", None, "That is another meaning. Here it is a part of the door."]),'''),
 # 3 set 2 parallel
 ('''M("What does <b>strenuous</b> mean on the sign?",
   ["short and easy", "closed to hikers", "needing a lot of effort", "full of animals"], 2,
   "The next sentence says it climbs steep hills for three miles and hikers need many rests.",
   ["Steep hills for three miles are not short or easy.", "Hikers are on it and need rests, so it is open.", None, "The animals are in a different sentence. Read the sentence right after <i>strenuous</i>."], visual=TRAIL),
 M("<i>Perilous</i> means dangerous. Which sentence on the sign proves it?",
   [plain(TRAIL_S[4]), plain(TRAIL_S[1]), plain(TRAIL_S[3]), plain(TRAIL_S[2])], 0,
   "Usually safe to cross, <b>but</b> after heavy rain it is perilous. Perilous is the opposite of safe.",
   [None, "This sentence explains strenuous.", "This sentence explains wildlife.", "This sentence explains designated."], visual=TRAIL),''',
  '''M("What does <b>perilous</b> mean on the sign?",
   ["easy to cross", "full of fish", "dangerous", "dried up"], 2,
   "The creek is usually safe to cross, <b>but</b> after heavy rain it is perilous. Perilous is the opposite of safe.",
   ["That is the same as safe. <i>But</i> tells you it is different after heavy rain.", "Nothing on the sign is about fish. Look at <i>safe to cross, but</i>.", None, "After heavy rain a creek has more water, not less."], visual=TRAIL),
 M("<i>Strenuous</i> means needing a lot of effort. Which sentence on the sign proves it?",
   [plain(TRAIL_S[1]), plain(TRAIL_S[0]), plain(TRAIL_S[3]), plain(TRAIL_S[2])], 0,
   "Steep hills for three miles and many rests: that takes a lot of effort.",
   [None, "This sentence uses the word. A word cannot prove itself.", "This sentence explains wildlife.", "This sentence explains designated."], visual=TRAIL),'''),
 # 5 row
 ('["a line of things side by side", "to move a boat with oars", "a loud fight", "to tie with a rope"], 1,', '["a line of things side by side", "to move a boat with oars", "a kind of rope", "to tie to a dock"], 1,'),
 ('"Nobody is fighting. Here it is something you do to a boat.", "The boat goes across the pond, so it is moving, not tied."', '"A row is not a rope. Here it is something you do to a boat.", "The boat goes across the pond, so it is moving, not tied up."'),
 # 7 sort
 ('{"text": "<b>batter = a wet mix</b><br>“Pour in the milk and eggs.”", "b": 0, "why": "Milk and eggs poured in make the mix wet.", "hint": "What goes into the batter?"}',
  '{"text": "<b>batter = a wet mix</b><br>“Stir until the batter is smooth, with no lumps.”", "b": 0, "why": "You can stir it, and it turns smooth. That shows a wet mix.", "hint": "What can you stir until it is smooth?"}'),
 # 12
 ('Three days ago a new word could stop you.', 'Three lessons ago a new word could stop you.'),
 # 13
 ('"The <b>adoption fee</b> is $40, which means the price you pay to take a pet home.",', '"The <b>adoption fee</b>, which means the price you pay to take a pet home, is $40.",'),
 # 14
 ('{"text": "<b>Wednesday:</b> the Reading Power lesson on multiple-meaning words. Your Lesson 23 Packet and the Reading Power lesson on context clues are for Wednesday, too."},\n   {"text": "<b>After Thursday:</b> the Lesson 24 Practice and Packet will be on your next list."}],',
  '{"text": "<b>Tonight, from Monday\'s list:</b> page 2 of the Lesson 22 Packet."},\n   {"text": "<b>Wednesday, from Monday\'s list:</b> the Lesson 23 Practice, the Lesson 23 Packet and the Reading Power lesson on context clues."},\n   {"text": "<b>After Thursday:</b> the Lesson 24 Practice and Packet and one more Reading Power lesson will be on your next list."}],'),
 ('Remind her that Tuesday night also has the Lesson 23 Practice and page 2 of the Lesson 22 Packet from Monday\'s list.', 'Remind her that Monday\'s list is still open: page 2 of the Lesson 22 Packet tonight, and the Lesson 23 Practice, the Lesson 23 Packet and Reading Power: Context Clues on Wednesday. Hand her the printed Lesson 23 Packet.'),
 ('tonight the After-class lesson and 10 minutes of reading; Wednesday the Reading Power lesson. Lesson 25 is Thursday, in person.', 'tonight the After-class lesson and 10 minutes of reading; Wednesday is for Monday\'s list (Lesson 23 Practice, Lesson 23 Packet, Reading Power: Context Clues). Lesson 25 is Thursday, in person.'),
 ('"The Lesson 24 Packet is NOT sent home today: the Lesson 24 Practice and Packet go on the Lesson 25 list (Thursday)",', '"The Lesson 24 Packet is NOT sent home today: the Lesson 24 Practice and Packet, and Reading Power: Multiple-Meaning Words, go on the Lesson 25 list (Thursday)",'),
 ('Wednesday has Reading Power: Multiple-Meaning Words from this list, plus the Lesson 23 Packet and Reading Power: Context Clues from Monday\'s list, so Wednesday is the full day this week. The Lesson 24 Practice and Packet are not on this list: they go on the Lesson 25 task list (Thursday), so the Lesson 25 list needs to carry them.',
  'This list has no linked lesson: tonight she also has page 2 of the Lesson 22 Packet from Monday\'s list, and Wednesday has the Lesson 23 Practice, the Lesson 23 Packet and Reading Power: Context Clues from Monday\'s list. The Lesson 24 Practice and Packet are not on this list: they go on the Lesson 25 task list (Thursday) together with Reading Power: Multiple-Meaning Words, so the Lesson 25 list needs to carry all three.'),
 ('  "<span data-ela></span>Wednesday: do the reading lesson <a href=\\"" + MM + "\\" target=\\"_blank\\"><b>Reading Power: Multiple-Meaning Words</b></a>. Pick the meaning that fits the sentence. Aim for 90. If it is locked, type 1111.",\n', ''),
], regex=[(r'"also": \[\n  \{"label": "Reading Power: Multiple-Meaning Words".*?\n \],', '"also": [],')])
