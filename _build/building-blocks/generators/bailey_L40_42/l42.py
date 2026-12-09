import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

V = [
 {"word": "purpose", "pos": "noun", "emoji": "🧭", "short": "the reason you are writing",
  "meaning": "The reason you are writing. The purpose of Page 4 is to inform.",
  "example": "The <b>purpose</b> of Bailey's page is to tell her readers what will happen on each day of the visit."},
 {"word": "informative", "pos": "adjective", "emoji": "💡", "short": "full of useful facts",
  "meaning": "Full of useful facts. After you read something informative, you know more.",
  "example": "The mini-golf flyer was <b>informative</b>: it gave the price, the number of holes and the time."},
 {"word": "organized", "pos": "adjective", "emoji": "🧩", "short": "put in a clear order that is easy to follow",
  "meaning": "Put in a clear order that is easy to follow.",
  "example": "Bailey's page is <b>organized</b> by day: Friday, then Saturday, then Sunday."},
 {"word": "final copy", "pos": "noun", "emoji": "📄", "short": "the neat, finished version of your writing",
  "meaning": "The neat, finished version of your writing, made from your draft.",
  "example": "Bailey fixed two sentences in her draft before she wrote the <b>final copy</b>."},
 {"word": "byline", "pos": "noun", "emoji": "✍️", "short": "the line that tells who wrote something",
  "meaning": "The line that tells who wrote something. It often starts with the word <i>by</i>.",
  "example": "The <b>byline</b> on the cover says <i>by Bailey</i>."},
 {"word": "illustrate", "pos": "verb", "emoji": "🖍️", "short": "to add a picture that helps explain",
  "meaning": "To add a picture that helps explain the words.",
  "example": "Bailey will <b>illustrate</b> her cover with a drawing of River and Cam."},
 {"word": "publish", "pos": "verb", "emoji": "📣", "short": "to finish your writing and share it with readers",
  "meaning": "To finish your writing and share it with readers.",
  "example": "On Thursday Bailey will <b>publish</b> her plan: she will present all four pages."},
]
VC = vocab_cards(V)
def vq(word, others, pos, q=None): return VQ(V, word, others, pos, q)
def two(a_title, a_text, b_title, b_text): return f"<b>{a_title}:</b> <i>{a_text}</i><br><b>{b_title}:</b> <i>{b_text}</i><br>"
def para(sents): return "<i>" + " ".join(f"({i}) {s}" for i, s in enumerate(sents, 1)) + "</i><br>"

G_S = ["Bailey, Mom says you are writing down the whole plan for our visit.",
       "Grandpa and I cannot wait to read it.",
       "Please tell us what we will do on each day, so we know what to pack.",
       "Because my eyes get tired, I like short, clear sentences.",
       "When we get there on Friday evening, will you read it out loud to us?",
       f"I will have the {COOKIE_BAGS} bags of cookies with me, and Grandpa will have his boxes of photos."]
GRAN42 = src("A new text from Grandma", G_S)
D_S = ["Bailey, I read Page 4 of your plan after dinner.",
       "Your opening sentence told me the topic right away.",
       "I counted facts from the menu, the museum ad and the mini-golf flyer.",
       "Because you used your own words, the page sounds like you.",
       f"Your numbers match Page 3: ${TOTAL} for the whole plan and ${LEFT} left.",
       "On Thursday, you will present all four pages and the cover."]
DAD42 = src("A message from Dad", D_S)
SUM3 = f"{FRIDAY} + {SATURDAY} + {PRINTS}"
ONE = MUSEUM + GOLF
EX = (f"\"Grandma and Grandpa are visiting from Friday evening to Sunday, and here is our plan. On Friday evening, we will welcome them with a dinner at our house for {GUESTS} guests. "
      "Rosa's Kitchen will bring each guest a plate of roasted chicken, rice, green beans and a roll. On Saturday morning, the six of us will explore three floors of hands-on science at the museum. "
      "After that, we will each get a club, a ball and a scorecard and play all 18 holes of mini-golf. Before they go home on Sunday, I will help cook brunch, and we will give them a photo album with "
      f"{PHOTOS} photos. The whole plan costs ${TOTAL}, so ${LEFT} of our ${BUDGET} budget is left. Now you know what to pack!\"")

teach = [
 {"type": "hello", "title": "Make It: My Plan for the Visit",
  "text": "You have a budget you can explain line by line. You have a draft with Friday, Saturday and Sunday. Today you turn the draft into <b>Page 4: My Plan for the Visit</b>, the page that tells a reader what happens on each day. Then you make the <b>cover</b>. After today, your plan is a finished book.",
  "visual": EM("📝🖍️📕"),
  "notes": {"do": "Set out on the table: plain paper (one sheet for Page 4, one for the cover, one for scratch work), a pencil and colored pencils, which you bring. She brings her project folder (My Planning Facts, Pages 1, 2 and 3 and the Draft sheet), her note cards and her 8 spelling cards; have a spare folder and paper in case she forgot them. Nothing is printed today. Open the Class lesson; today is in person, so she taps and types her own answers.",
            "say": "\"Today is a Make it day, and it is the last page. Most of the hour you are writing a real page that Grandma and Grandpa will read.\"",
            "ask": "\"How did last night's Show What You Know go?\" Then: \"Read me your Draft sheet. How many sources are in it?\" (Check her Lesson 41 score before class.)",
            "listen": "Friday, Saturday and Sunday sentences, with facts from the menu, the review, the museum ad and the mini-golf flyer. If the Draft sheet is missing, she says the sentences out loud now from her note cards; the slides give every fact again."}},
 {"type": "talk", "kick": "Book Talk", "title": "Inform me about your book",
  "text": "Think about your chapter book.",
  "prompts": ["Tell what happened in the part you read last night.",
              "Suppose you wrote one paragraph to <b>inform</b> a friend about your book. Say your opening sentence. Then say one fact you would put in it.",
              "Finish this sentence about your book: <i>Although …, …</i>"],
  "starters": ["Last night, …", "My book is about … One fact is …", "Although …, …"],
  "notes": {"do": "5 minutes. She holds the book. " + BOOKNOTE + " Write her <i>Although …, …</i> sentence on scratch paper exactly as she says it and keep it for Class slide 5.",
            "ask": "\"Is that a fact from the book or your opinion of it? How could I check?\"",
            "listen": "An opening sentence that names the topic, and a real fact from her own reading. Name it for her: \"That is the same job your Page 4 opening has today.\""}},
 {"type": "recall", "kick": "Warm-up", "title": "Remember?",
  "text": "These two numbers go on Page 4 today. Type the answer.",
  "items": [
   F(f"Friday is ${FRIDAY}, Saturday is ${SATURDAY}, and the prints are ${PRINTS}. <b>{SUM3}</b> = ____", D(TOTAL), f"{FRIDAY} + {SATURDAY} = {FRIDAY + SATURDAY}. {FRIDAY + SATURDAY} + {PRINTS} = <b>{TOTAL}</b>.", "Add two numbers first. Then add the third."),
   F(f"What is left of the budget? <b>{BUDGET} − {TOTAL}</b> = ____", D(LEFT), f"{BUDGET} − {TOTAL} = <b>{LEFT}</b>.", "900 − 600 is 300. Then take away 60 more."),
  ],
  "notes": {"do": "She types each answer herself, then checks both against her Page 3.",
            "ask": "\"Which of your pages is the source for these two numbers?\"",
            "listen": f"{TOTAL} and {LEFT}. Page 3 (The Whole Budget) is her own checked source."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Spelling check",
  "text": "Cards face down. Listen to the word, read the clue, and type the word. This is this week's spelling check.",
  "items": [
   SW("visitor", f"Each ____ to the science museum pays ${MUSEUM} for a ticket.", parts=False),
   SW("audience", "Grandma and Grandpa will be the ____ when Bailey reads her plan.", parts=False),
   SW("describe", "On Page 4, Bailey will ____ each day of the visit.", parts=False),
   SW("predict", "Can you ____ which page Grandma will like best?", parts=False),
   SW("vision", "Grandpa had his ____ checked before the long drive.", parts=False),
   SW("audible", "Speak up, so that every word is ____ at the back of the room.", parts=False),
   SW("inscription", "The ____ inside the album says <i>With love from all of us</i>.", parts=False),
   SW("dictate", "Grandpa likes to ____ his stories while Bailey writes them down.", parts=False),
  ],
  "notes": {"do": "This is the week's spelling check, typed by her. Say each word once, clearly, then let her read the clue and type. Do not help. Write down which words she gets on the first try: that is her score out of 8.",
            "say": "\"Eight words. Hear the root in your head, then spell one part at a time.\"",
            "listen": "First-try score out of 8 (write it in the Weekly Score Log). For any miss, after all eight she flips the card, says the parts and what the root means, and types it again."}},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Sentence builder: three openers for your page",
  "text": "Page 4 will have at least <b>three different sentence openers</b>. You have four kinds to choose from:<br><b>When:</b> <i>On Friday evening,</i> &nbsp; <b>Where:</b> <i>At the museum,</i> &nbsp; <b>A transition:</b> <i>After that,</i> &nbsp; <b>Because, when, if, although:</b> <i>Before they go home,</i>",
  "items": [
   M("Which set of sentences has <b>three different</b> openers?",
     ["We will eat. We will play. We will cook.", "On Friday, we eat. On Saturday, we play. On Sunday, we cook.", "On Friday evening, we will eat at home. At the museum, we will see a space show. Before they go home, we will cook brunch.", "Then we eat. Then we play. Then we cook."], 2,
     "A when phrase, a where phrase, and a <i>Before</i> part: three different openers.",
     ["All three start with <i>We will</i>.", "All three start with <i>On</i> and a day. That is one kind of opener, three times.", None, "All three start with <i>Then</i>."]),
   F("<i>We will cook brunch on Sunday morning.</i><br>Move the <b>when</b> phrase to the front. Type the first word of the new sentence: ____", ["On"],
     "<i><b>On</b> Sunday morning, we will cook brunch.</i> The when phrase is now the opener, with a comma after it.", "The when phrase is <i>on Sunday morning</i>. Which word does it start with?"),
  ],
  "notes": {"do": "After the two items she underlines the opener of every sentence on her Draft sheet and counts how many different ones she has. She also checks the comma in her <i>Although …, …</i> sentence from the Book Talk.",
            "ask": "\"Which two of your draft sentences start the same way? How could you change one?\"",
            "listen": "She finds at least one repeated opener and says a new one out loud. The change goes onto Page 4, not the draft."}},
 {"type": "vocab", "kick": "Word Power", "title": "Words for today",
  "text": "Tap each card to flip it. Read it out loud. Then use the word in your own sentence.", "words": VC,
  "notes": {"do": "She taps one card at a time, reads it and makes her own sentence. Keep it to 3 minutes; the words come back while she makes the page and the cover.",
            "say": "\"Your Draft sheet is the draft. Today's page is the <i>final copy</i>. The cover gets a <i>byline</i>, and you may <i>illustrate</i> it.\"",
            "ask": "\"What is the <i>purpose</i> of Page 4: to tell a story, to change someone's mind, or to inform?\" \"How is your page <i>organized</i>?\"",
            "listen": "To inform. By day: Friday, Saturday, Sunday. If she mixes up <i>informative</i> and <i>inform</i>: \"You inform. The page is informative.\""}},
 {"type": "learn", "kick": "Review", "title": "The recipe, one more time",
  "text": "Everything you learned this week goes into one page.",
  "visual": BT("opening → facts → closing", "two sources or more · your own words · varied openers"),
  "steps": [
   {"text": "<b>Opening sentence:</b> tells the topic of the whole page."},
   {"text": "<b>Facts, not opinions,</b> from more than one source. Source, note, sentence."},
   {"text": "<b>Your own words.</b> Every number and name is checked against its source."},
   {"text": "<b>Varied openers and transitions,</b> so the page is good to hear."},
   {"text": "<b>Closing sentence:</b> wraps it up. No new fact."},
  ],
  "tip": "Purpose: to inform. Organized by day: Friday, Saturday, Sunday.",
  "notes": {"do": "Short review, 2 minutes. She says each line before you show it, from the recipe she wrote on Thursday.",
            "ask": "\"Which line is the hardest for you? We will watch for that one today.\"",
            "listen": "All five parts. Whatever she names as hardest, come back to it at Class slide 14."}},
 {"type": "learn", "kick": "Real-world reading", "title": "A new text from Grandma",
  "text": "Grandma sent this text last night. Read it out loud. It tells you who your readers are and what they need.",
  "visual": P(GRAN42),
  "steps": [{"text": "What is the text <b>mostly</b> about? Say it in one sentence."},
            {"text": "Who is the <b>audience</b> for Page 4? What do they want to know?"}],
  "notes": {"do": "She reads all six sentences out loud once, then touches each sentence that tells her something about how to write the page (3 and 4).",
            "ask": "\"Why does Grandma want to know what happens on each day?\"",
            "listen": "Mostly about: Grandma and Grandpa want to read the plan for the visit. The audience is Grandma and Grandpa; they want to know what they will do each day so they know what to pack. Sentence 4 and sentence 5 each start with a <i>Because</i> or <i>When</i> part: have her find the commas."}},
 {"type": "tap", "kick": "Reading proof", "title": "Prove it with the sentence",
  "text": "Answer. Then find the sentence that proves it.",
  "items": passage_items([
   M("Which sentence <b>proves</b> that Page 4 should be organized by day?",
     [S("", G_S, 1).strip(), S("", G_S, 3).strip(), S("", G_S, 5).strip(), S("", G_S, 6).strip()], 1,
     "Sentence 3 asks what they will do on each day.",
     ["Sentence 1 says Bailey is writing the plan. It does not say how to organize it.", None, "Sentence 5 is about reading the page out loud.", "Sentence 6 is about what Grandma and Grandpa will have with them."]),
   SN("Type the number of the sentence that tells what kind of sentences Grandma likes: ____", 4,
      "Sentence <b>4</b>: short, clear sentences, because her eyes get tired.", "Look for the words <i>short</i> and <i>clear</i>."),
   M("Which sentence tells what Bailey will do with the page when Grandma and Grandpa arrive?",
     [S("", G_S, 2).strip(), S("", G_S, 4).strip(), S("", G_S, 6).strip(), S("", G_S, 5).strip()], 3,
     "Sentence 5: Grandma asks her to read it out loud on Friday evening.",
     ["Sentence 2 says they cannot wait to read it.", "Sentence 4 is about the kind of sentences Grandma likes.", "Sentence 6 is about the cookies and the photos.", None]),
  ], GRAN42),
  "notes": {"do": "She taps or types the answer, then reads the proving sentence out loud and puts her finger on it.",
            "ask": "\"So what three things does your page need to do for Grandma?\"",
            "listen": "Tell what happens on each day; use short, clear sentences; be ready to be read out loud. That is today's checklist. Grandma's text is also a source: Bailey may list it under <i>My sources</i>."}},
 {"type": "learn", "kick": "Make it · Step 1", "title": "Set up Page 4",
  "text": "Take a clean sheet of plain paper. Turn it the tall way. Use your pencil. Lay your Draft sheet, your note cards and Pages 1, 2 and 3 where you can see them.",
  "visual": BT("Page 4: My Plan for the Visit", "the final copy"),
  "steps": [
   {"text": "At the top, write the title: <b>Page 4: My Plan for the Visit</b>."},
   {"text": "Leave most of the page for <b>one paragraph</b>. Indent the first line."},
   {"text": "Near the bottom, save two lines for <b>My sources:</b>"},
   {"text": "Your paragraph will have <b>seven or eight sentences</b>: an opening, Friday, Saturday, Sunday, the budget, and a closing."},
  ],
  "tip": "The draft is for fixing. The final copy is for readers. Write neatly, and leave a finger space between words.",
  "notes": {"do": "Hands-on. She sets up the page herself; you only point. She may draw light pencil lines with the edge of her folder to keep the writing straight.",
            "ask": "\"Where will each of your draft sentences go? What is still missing from the draft?\" (An opening for the whole page, the budget sentence and a closing.)",
            "listen": "Title at the top, room for the paragraph, room for the sources. She knows that three sentences are new today."}},
 {"type": "tap", "kick": "Make it · Step 2", "title": "The opening sentence",
  "text": "Your opening sentence tells the reader the topic of the <b>whole page</b>: who is coming, when, and that this is the plan.",
  "items": [
   M("Which is the best <b>opening sentence</b> for Page 4?",
     [f"The Family Dinner plate costs ${PLATE}.", "Grandma and Grandpa are visiting from Friday evening to Sunday, and here is our plan for the weekend.", "I think the weekend will be fun.", "That is my plan for the visit."], 1,
     "It tells who, when and what the page is about. Everything after it fits under it.",
     ["That is one fact about Friday. It belongs in the middle.", None, "That is an opinion, and it does not tell the plan.", "That is a closing sentence."]),
   F("Check a fact for your opening. The visit runs from Friday evening to ____.", ["Sunday"],
     "Friday evening to <b>Sunday</b>. Grandma's first text said they will head home on Sunday after brunch.", "It is on your My Planning Facts sheet, line 1."),
  ],
  "notes": {"do": "After the two items she writes her own opening sentence on Page 4. It should be hers, not the one on the slide.",
            "ask": "\"Read it to me. Does it tell me who, when, and what the page is about?\"",
            "listen": "Example: \"My grandparents are coming from Friday evening to Sunday, and this page tells what we will do.\" If she copies the slide, have her change the opener."}},
 {"type": "tap", "kick": "Make it · Step 3", "title": "Friday and Saturday",
  "text": "Copy your best draft sentences onto Page 4, and make them better as you go. Check each number before you write it.",
  "items": [
   F(f"Friday fact check. {GUESTS} guests at ${PLATE} a plate: <b>{GUESTS} × {PLATE}</b> = ____", D(DINNER), mrows(GUESTS, PLATE) + " It matches Page 1.", "Two rows: 14 × 3, then 14 × 20.", visual=setup(GUESTS, PLATE)),
   M("Which sentence gives a Friday fact from the <b>menu</b>, in Bailey's own words, with every fact right?",
     ["Family Dinner plate: roasted chicken, rice, green beans and a roll, $23 a plate.", "Rosa's Kitchen will bring each guest a plate of roasted chicken, rice, green beans and a roll.", "Rosa's Kitchen will bring each guest a plate of steak, potatoes and corn.", "Rosa's Kitchen makes the tastiest dinners."], 1,
     "Her own words, and the food matches the Family Dinner plate on the menu.",
     ["That is the menu's line, word for word.", None, "That is the Grill plate. Her plan uses the Family Dinner plate.", "That is an opinion. It is not in the menu."]),
   F(f"Saturday fact check. One person pays ${MUSEUM} + ${GOLF} = ${ONE}. For the {FAMILY} of us: <b>{FAMILY} × {ONE}</b> = ____", D(SATURDAY), f"{FAMILY} × 30 = 180 and {FAMILY} × 1 = {FAMILY}. 180 + {FAMILY} = <b>{SATURDAY}</b>. It matches Page 2.", "6 × 30, then 6 × 1."),
  ],
  "notes": {"do": f"After the items she writes on Page 4: two Friday sentences (the welcome dinner at home for {GUESTS} guests from Rosa's Kitchen, with one fact from the menu and, if she likes, one from Mrs. Diaz's review) and two Saturday sentences (one fact from the museum ad, one from the mini-golf flyer, with a transition). She does not have to put a price in every sentence.",
            "ask": "\"Turn over the note card for that fact. Which source?\" \"Is this sentence better than the one on your draft? What did you change?\"",
            "listen": f"${DINNER}; the second choice; ${SATURDAY}. Her sentences are in her own words, the numbers match her note cards, and at least two different sources show up by the end of Saturday."}},
 {"type": "tap", "kick": "Make it · Step 4", "title": "Sunday and the budget",
  "text": f"Sunday has no price for the brunch: you help cook it. The gift is the photo album: <b>{PAGES} pages</b> with <b>{PER_PAGE} photos</b> on each page. Then one sentence tells the reader what the whole plan costs.",
  "items": [
   F(f"Sunday fact check. How many photos are in the album? <b>{PAGES} × {PER_PAGE}</b> = ____", N(PHOTOS, f"{PHOTOS} photos"), mrows(PAGES, PER_PAGE), "Two rows: 24 × 6, then 24 × 10.", visual=setup(PAGES, PER_PAGE)),
   F("Estimate to check it. Round each factor to the nearest ten: <b>20 × 20</b> = ____", N(400), f"20 × 20 = <b>400</b>. {PHOTOS} is close to 400, so it is reasonable.", "2 × 2 = 4. Then two zeros."),
   M("Which <b>budget sentence</b> is in Bailey's own words and has every number right?",
     [f"The whole plan costs ${LEFT}, so ${TOTAL} of our ${BUDGET} budget is left.", "The plan costs a lot of money.", f"The whole plan costs ${TOTAL}, so ${LEFT} of our ${BUDGET} budget is left.", f"The whole plan costs ${BUDGET}."], 2,
     f"Page 3 says the grand total is ${TOTAL} and ${LEFT} is left of ${BUDGET}.",
     [f"The two numbers are swapped. ${TOTAL} is the cost and ${LEFT} is what is left.", "<i>A lot</i> is not specific. The reader needs the numbers.", None, f"${BUDGET} is the budget, not the cost."]),
  ],
  "notes": {"do": "After the items she writes on Page 4: one Sunday sentence (the brunch she helps cook and the photo album) and her own budget sentence with $660, $240 and $900. She checks the three numbers against Page 3.",
            "ask": "\"Why is there no price for the brunch in your sentence?\" (Her plan has none; she helps cook it, and the money that is left can pay for the food.)",
            "listen": f"{PHOTOS}; 400; the third choice. Her Sunday sentence tells what happens. Her budget sentence has all three numbers right."}},
 {"type": "learn", "kick": "Make it · Step 5", "title": "Close it, credit it, check it",
  "text": "Four small jobs finish the page.",
  "visual": BT("closing · sources · openers · numbers", "four checks before you read it out loud"),
  "steps": [
   {"text": "<b>Closing sentence.</b> Wrap up the page for Grandma and Grandpa. No new fact."},
   {"text": "<b>My sources:</b> at the bottom, list every source you used. You need <b>at least two</b>: the Rosa's Kitchen menu, Mrs. Diaz's review, the science museum ad, the mini-golf flyer, Grandma's text, my Pages 1 to 3."},
   {"text": "<b>Openers.</b> Underline the first words of each sentence with a colored pencil. Do you see at least three different openers?"},
   {"text": f"<b>Numbers.</b> Touch each number and check it: {GUESTS} guests, {FAMILY} people, {PHOTOS} photos, ${TOTAL}, ${LEFT}, ${BUDGET}."},
  ],
  "tip": "A reader trusts every number on your page. Make sure each one is right.",
  "notes": {"do": "She does each job on her page: writes the closing, writes the list of sources, underlines the openers, and touches each number while she checks it against her pages and note cards. Fix spelling now: any of this week's words on the page (visitor, describe) must be right.",
            "ask": "\"Does your closing add a new fact? Read it again.\" \"Which fact came from which source? Show me two.\"",
            "listen": "Example closing: \"Now you know what to pack!\" or \"That is our plan for your visit.\" At least two sources are listed, and she can match a fact to each. At least three different openers are underlined."}},
 {"type": "learn", "kick": "Make it · Step 6", "title": "Make the cover",
  "text": "Every finished book has a cover. Take a new sheet of plain paper and turn it the tall way.",
  "visual": BT("Planning Grandma and Grandpa's Visit", "by Bailey"),
  "steps": [
   {"text": "<b>Title</b>, big, near the top: <b>Planning Grandma and Grandpa's Visit</b>."},
   {"text": "<b>Byline</b> under it: <b>by Bailey</b>."},
   {"text": f"<b>One line of facts:</b> Friday evening to Sunday · Budget: ${BUDGET}."},
   {"text": "<b>What is inside:</b> Page 1: The Welcome Dinner · Page 2: The Saturday Outing · Page 3: The Whole Budget · Page 4: My Plan for the Visit."},
   {"text": "<b>Illustrate it:</b> draw one picture that fits the weekend, like a cupcake, a rocket, a golf ball, the photo album, or River and Cam."},
  ],
  "tip": "Put the cover on top and the pages in order behind it: 1, 2, 3, 4.",
  "notes": {"do": "Hands-on. She writes the title, the byline, the line of facts and the list of pages in pencil first, then uses the colored pencils. Keep an eye on the clock: the words come first, and she can finish coloring the picture at home. Then she stacks the cover and Pages 1 to 4 in order in the project folder.",
            "ask": "\"What does a byline tell the reader?\" \"Why does the cover list the four pages?\"",
            "listen": "Who wrote it. So a reader knows what is inside and where to find it. The page titles match the titles on her real pages."}},
 {"type": "talk", "kick": "Make it · Present", "title": "Read your page out loud",
  "text": "Stand up. Hold Page 4. Grandma asked for a page that can be read out loud, so make your voice <b>audible</b>.",
  "prompts": ["Read Page 4 from the title to the last word of <i>My sources</i>.",
              "Pick one fact on your page. Tell which source it came from and how you know it is right.",
              "Answer Jonathan's question about your page."],
  "starters": ["Page 4: My Plan for the Visit. …", "This fact came from … I know it is right because …", "I wrote it that way because …"],
  "notes": {"do": "4 minutes. She reads the whole page out loud, tells the source of one fact, and answers one question from you: \"Which sentence did you change the most from your draft, and why?\" or \"Why did you list more than one source?\" or \"What would Grandma not know if she read only Page 3?\" Score the page with the one-minute rubric in the teacher notes while she presents. Then Page 4 goes into her project folder behind Page 3.",
            "say": "\"Grandma and Grandpa could pack their bags from this page. That is what writing to inform is for.\"",
            "listen": f"A clear opening, facts from at least two sources in her own words, every number right ({GUESTS} guests, {FAMILY} people, {PHOTOS} photos, ${TOTAL}, ${LEFT} left of ${BUDGET}), a closing, and a voice that carries. One full example is in the teacher notes."}},
 {"type": "tap", "kick": "Exit ticket", "title": "Show me before you go",
  "text": "No help this time. Use scratch paper.",
  "items": [
   F(two("Sign at the farm stand", "Strawberries: 16 in a basket.", "Note from Mom", "I picked up 13 baskets to make jam with Grandma.") + "Use both sources. How many strawberries did Mom pick up? ____", N(13 * 16, f"{13 * 16} strawberries"),
     "The sign gives the strawberries in a basket and the note gives the baskets. " + mrows(13, 16), "Two rows: 13 × 6, then 13 × 10."),
   M("Which sentence belongs in writing that <b>informs</b>?",
     ["Mini-golf is the best part of Saturday.", "Everyone should see the space show.", "At the mini-golf course, each player gets a club, a ball and a scorecard.", "The museum is too big."], 2,
     "It is a fact from the flyer, in the writer's own words.",
     ["<i>Best</i> is what someone thinks.", "<i>Should</i> tells what someone wants.", None, "<i>Too big</i> is what someone thinks."]),
   F("Type the missing word: the line on a cover that tells who wrote the book is the ____.", ["byline", "by line", "by-line"], "The <b>byline</b> tells who wrote it: <i>by Bailey</i>.", "It starts with the word <i>by</i>."),
  ],
  "notes": {"do": "She works alone and types the answers. Say nothing until she has done all three.",
            "listen": f"{13 * 16}; the third choice; byline. All three right means she is ready for tonight."}},
 {"type": "learn", "kick": "Wrap-up", "title": "Your plan before Thursday",
  "text": "<b>Four pages and a cover.</b> Your plan for Grandma and Grandpa's visit is finished. Next is <b>Lesson 43</b>, on Thursday, in person: you <b>present</b> your whole plan.",
  "steps": [
   {"text": "<b>Tonight:</b> the After-class lesson (ends with Show What You Know, you need 90) and 10 minutes of reading."},
   {"text": "<b>Tonight, from Monday's list:</b> page 2 of the Lesson 40 Packet."},
   {"text": "<b>Wednesday, from Monday's list:</b> the Lesson 41 Practice and the Lesson 41 Packet."},
   {"text": "<b>After Thursday:</b> the Lesson 42 Practice and Packet will be on your next list."},
  ],
  "tip": "Keep the cover and Pages 1, 2, 3 and 4 in your project folder. Bring the folder on Thursday.",
  "notes": {"do": "Open the course page and go through the Lesson 42 task list with her (and with Tia if she is there). Remind her that Monday's list is still open: page 2 of the Lesson 40 Packet tonight, and the Lesson 41 Practice and Packet on Wednesday. The cover and all four pages go home in her project folder.",
            "say": "\"Four weeks ago you had a list of prices. Now you have a budget, a plan in your own words and a cover with your name on it. I am proud of you.\"",
            "ask": "\"What is the recipe for writing that informs?\" (Opening, facts from more than one source in your own words, closing.)"}},
]

# ------------------------------------------------------------------ after-class
def notbelong(sents, k, why):
    return M(para(sents) + "Which sentence does <b>not</b> belong in writing that informs?", [f"sentence {i}" for i in range(1, 5)], k - 1, why,
             [None if i == k else f"Sentence {i} gives a fact that can be checked." for i in range(1, 5)])
def wrongfact(source, sents, k, why, hint):
    return SN(f"Source: <i>{source}</i><br>A writer wrote: " + para(sents) + "Type the number of the sentence with a <b>wrong fact</b>: ____", k, why, hint)
def opening(topic, good, detail, opinion, closing, pos):
    ch = [detail, opinion, closing]; ch.insert(pos, good)
    no = ["That is one fact. It belongs in the middle.", "That is an opinion, and it does not tell the topic.", "That is a closing sentence."]; no.insert(pos, None)
    return M(f"Bailey writes a paragraph to inform {topic}. Which is the best <b>opening sentence</b>?", ch, pos, "It tells the topic of the whole paragraph.", no)
def closingq(topic, good, newfact, newtopic, first, pos):
    ch = [newfact, newtopic, first]; ch.insert(pos, good)
    no = ["That adds a new fact. A closing wraps up.", "That starts a new topic.", "That starts the facts. It is not an ending."]; no.insert(pos, None)
    return M(f"Which is the best <b>closing sentence</b> for a paragraph about {topic}?", ch, pos, "It wraps up the paragraph and adds no new fact.", no)
def closenum(sents, k):
    return SN(para(sents) + "Type the number of the <b>closing sentence</b>: ____", k, f"Sentence <b>{k}</b> wraps up the paragraph and adds no new fact.", "Which sentence could only come last?")
def openers_q(about, good, bad1, bad2, bad3, pos, why, nos):
    ch = [bad1, bad2, bad3]; ch.insert(pos, good); no = list(nos); no.insert(pos, None)
    return M(f"Which set of sentences {about} <b>varies the openers</b>?", ch, pos, why, no)
def budget2(a_t, a_x, b_t, b_x, ask, n1, p1, n2, p2, have):
    cost = n1 * p1 + n2 * p2; assert cost < have
    return F(two(a_t, a_x, b_t, b_x) + ask + " ____", D(have - cost),
             f"{n1} × {p1} = {n1 * p1} and {n2} × {p2} = {n2 * p2}. {n1 * p1} + {n2 * p2} = {cost}. {have} − {cost} = <b>{have - cost}</b>.", "Find each cost, add them, then subtract from the money she has.")

set1 = [
 F(two("Label on a crate", "This crate holds 18 oranges.", "Text from Grandpa", "I am bringing 12 crates from the grove.") + "Use both sources. How many oranges is Grandpa bringing? ____", N(12 * 18, f"{12 * 18} oranges"),
   "The label gives the oranges in a crate and the text gives the crates. " + mrows(12, 18), "Two rows: 12 × 8, then 12 × 10."),
 budget2("Sign at the pet store", "A dog toy costs $7. A bag of treats costs $9.", "Note from Mom", "You have $50. Please get 3 toys and 2 bags of treats.", "Use both sources. How many dollars will be left?", 3, 7, 2, 9, 50),
 notbelong(["Cam is two years old.", "Cam weighs 60 pounds.", "Cam is the funniest dog in Florida.", "Cam sleeps by the back door."], 3, "<i>Funniest</i> is what someone thinks. It cannot be checked."),
 wrongfact("The bake sale opens at 9 and closes at noon. Every cookie costs $2.", ["The bake sale opens at 9.", "It closes at noon.", "Each cookie costs $3."], 3, "Sentence <b>3</b> is wrong: the source says $2.", "Check each number against the source."),
 opening("Mrs. Diaz about River's day", "River has a busy day from morning to night.", "River eats at seven.", "River is the sweetest dog.", "That is River's whole day.", 0),
 closingq("Bailey's Saturday chores", "With the dogs fed and my room clean, my Saturday chores are done.", "I also water the plants.", "On Sunday, we go to Grandma's.", "First, I make my bed.", 2),
 closenum(["Our yard has three kinds of trees.", "The tallest one is an oak.", "Two orange trees grow by the fence.", "Those are the trees in our yard."], 4),
 openers_q("about a morning with the dogs", "Before breakfast, I walk River. In the yard, Cam chases his ball. When they are tired, they nap.", "I walk River. I throw the ball. I watch them nap.", "River walks. River runs. River naps.", "Then River walks. Then Cam runs. Then they nap.", 1,
   "A when phrase, a where phrase and a <i>When</i> part.", ["All three start with <i>I</i>.", "All three start with <i>River</i>.", "All three start with <i>Then</i>."]),
 SW("inscription", "Type the spelling word: <i>Grandma read the ____ on the first page of the album.</i>", parts=False),
 vq("byline", ["purpose", "final copy", "illustrate"], 3),
]
set2 = [
 F(two("Label on a box", "This box holds 24 crayons.", "Text from Mom", "I ordered 14 boxes for the art table at the block party.") + "Use both sources. How many crayons did Mom order? ____", N(14 * 24, f"{14 * 24} crayons"),
   "The label gives the crayons in a box and the text gives the boxes. " + mrows(14, 24), "Two rows: 14 × 4, then 14 × 20."),
 budget2("Sign at the garden store", "A flower pot costs $6. A bag of soil costs $8.", "Note from Grandma", "You have $40. Please get 4 pots and 1 bag of soil.", "Use both sources. How many dollars will be left?", 4, 6, 1, 8, 40),
 notbelong(["Pizza night is the best night of the week.", "Dad makes pizza every Friday.", "He uses two kinds of cheese.", "The pizza bakes for 15 minutes."], 1, "<i>The best night</i> is what someone thinks. It cannot be checked."),
 wrongfact("The dog wash is on Saturday from 10 to 2. It costs $5 for each dog.", ["The dog wash is on Sunday.", "It starts at 10.", "Each dog costs $5."], 1, "Sentence <b>1</b> is wrong: the source says Saturday.", "Check each fact against the source."),
 opening("Grandpa about her room", "It has two windows.", "My room is the coziest room.", "My room has everything I need for reading and sleeping.", "Now you know my room.", 2),
 closingq("how Dad makes pancakes", "He also makes eggs.", "After breakfast, we walk the dogs.", "First, he mixes the batter.", "That is how Dad makes his Sunday pancakes.", 3),
 closenum(["So that is how we get ready for a trip.", "Our family gets ready for a trip in three steps.", "First, Mom makes a list.", "Then everyone packs one bag."], 1),
 openers_q("about a trip to the store", "At the store, Mom found the dog food. Because it was heavy, Dad carried it. After that, we drove home.", "Mom found the dog food. Mom paid. Mom drove home.", "We shopped. We paid. We left.", "The store was big. The store was busy. The store was loud.", 0,
   "A where phrase, a <i>Because</i> part and a transition.", ["All three start with <i>Mom</i>.", "All three start with <i>We</i>.", "All three start with <i>The store</i>."]),
 SW("visitor", "Type the spelling word: <i>A ____ rang the doorbell, and River barked.</i>", parts=False),
 vq("purpose", ["byline", "publish", "organized"], 0),
]
set3 = [
 F(two("Label on a pack", "This pack holds 15 stickers.", "Text from Grandma", "I am mailing you 16 packs for your album.") + "Use both sources. How many stickers is Grandma mailing? ____", N(16 * 15, f"{16 * 15} stickers"),
   "The label gives the stickers in a pack and the text gives the packs. " + mrows(16, 15), "Two rows: 16 × 5, then 16 × 10."),
 budget2("Sign at the craft store", "A photo frame costs $8. A roll of ribbon costs $3.", "Note from Dad", "You have $60. Please get 5 frames and 4 rolls of ribbon.", "Use both sources. How many dollars will be left?", 5, 8, 4, 3, 60),
 notbelong(["Our street has 12 houses.", "Everyone should plant a tree.", "Mrs. Diaz lives next door.", "The mail comes at noon."], 2, "<i>Should</i> tells what someone wants. It is an opinion."),
 wrongfact("The library lends up to 10 books at a time, and you may keep them for 3 weeks.", ["You may take 10 books at a time.", "You may keep them for 2 weeks.", "The books come from the library."], 2, "Sentence <b>2</b> is wrong: the source says 3 weeks.", "Check each number against the source."),
 opening("Mom about the mini-golf course", "A game has 18 holes.", "I like mini-golf more than anything.", "That is all about mini-golf.", "The mini-golf course gives a family everything it needs for a game.", 3),
 closingq("the science museum", "With three floors, a space show and a rocket to launch, the museum has plenty for one morning.", f"A ticket costs ${MUSEUM}.", "After the museum, we play mini-golf.", "First, the museum has three floors.", 0),
 closenum(["Mini-golf is easy to learn.", "Each player gets a club and a ball.", "Now you know how a game of mini-golf works.", "Players take turns at each of the 18 holes."], 3),
 openers_q("about bath time", "Bath time is first. Bath time is wet. Bath time is loud.", "I fill the tub. I wash River. I dry her.", "In the yard, I fill the tub. While River waits, I get the shampoo. When she is clean, I dry her.", "Then I fill. Then I wash. Then I dry.", 2,
   "A where phrase, a <i>While</i> part and a <i>When</i> part.", ["All three start with <i>Bath time</i>.", "All three start with <i>I</i>.", "All three start with <i>Then</i>."]),
 SW("audience", "Type the spelling word: <i>Bailey looked at her ____ and began to read.</i>", parts=False),
 vq("final copy", ["byline", "purpose", "illustrate"], 1),
]

slides = [
 {"type": "hello", "title": "On Your Own: My Plan for the Visit",
  "text": "In class you made Page 4 of your plan and the cover. Your plan is a finished book. Now practice on your own with other writing that informs. Have paper and a pencil. It takes about 25 minutes and ends with <b>Show What You Know</b>.",
  "visual": EM("📝📕")},
 {"type": "talk", "kick": "Say it out loud", "title": "Teach it to someone",
  "text": "Find someone at home. Take the cover and Page 4 out of your project folder. Say it out loud before you go on.",
  "prompts": ["Show them the cover. Then read Page 4 to them, from the title to <i>My sources</i>.",
              "Ask them: “What is one thing you know now that you did not know before?”",
              "Tell them which sources you used, and why you used more than one."],
  "starters": ["Page 4: My Plan for the Visit. …", "What did you learn from my page?", "My sources were … I used more than one because …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Remember the words", "text": "Tap each card. Say the meaning before you flip it. Then flip to check yourself.", "words": VC},
 {"type": "learn", "kick": "Remember", "title": "From sources to a finished page",
  "text": "You went all the way from a pile of sources to a page with your name on it.",
  "visual": BT("sources → notes → draft → final copy", "then a cover with a byline"),
  "steps": [
   {"text": "<b>Sources:</b> more than one. Facts, not opinions."},
   {"text": "<b>Notes:</b> key words and numbers, with the source on the back."},
   {"text": "<b>Draft:</b> an opening, the facts in your own words, a closing. Vary the openers."},
   {"text": "<b>Final copy:</b> neat, organized, every number checked, sources listed."},
  ],
  "tip": "The purpose decides everything. To inform, give facts the reader can trust."},
 {"type": "order", "kick": "Put in order", "title": "Build the paragraph",
  "text": "Bailey wrote a paragraph to inform Mrs. Diaz about the dog wash on her street. Put the sentences in order.",
  "steps": ["This Saturday, the families on our street are holding a dog wash.",
            "First, the sign on the corner says that it runs from 10 to 2.",
            "It also says that each wash costs $5.",
            "Next, a text from Mom told me that 12 dogs are signed up already.",
            f"With 12 dogs at $5 each, the dog wash will bring in ${12 * 5}.",
            "Now you know when to come and what to bring."],
  "why": "The opening tells the topic. Two facts come from the sign and one from Mom's text. Then both sources are put together: 12 × 5 = 60. The closing wraps it up.",
  "hint": "The opening tells the topic. <i>It also says</i> comes right after the sign is named. The $60 needs both facts first."},
 {"type": "tap", "kick": "Your turn", "title": "Two sources, one answer",
  "text": "Each fact comes from a different source. Put them together.",
  "items": [
   F(two("Grandma's text", f"There are {COOKIE_BAGS} bags, and each bag holds {COOKIES} cookies.", "Text from Mrs. Diaz", "Four of us are coming to the welcome dinner. We cannot wait!") + f"Every guest gets one bag. How many of Grandma's cookies go to Mrs. Diaz's group of 4? ____", N(4 * COOKIES, f"{4 * COOKIES} cookies"),
     f"Each guest gets one bag of {COOKIES}. 4 × {COOKIES} = <b>{4 * COOKIES}</b>.", "One bag for each person. Multiply the people by the cookies in a bag."),
   F(two("Grandma's text", f"Grandpa is bringing {PHOTO_BOXES} boxes of old family photos, with {PER_BOX} photos in each box.", "Bailey's Page 3", f"The album holds {PHOTOS} photos.") + f"Grandpa brings {PHOTO_BOXES} × {PER_BOX} = {PHOTO_BOXES * PER_BOX} photos. How many of them will <b>not</b> fit in the album? ____", N(PHOTO_BOXES * PER_BOX - PHOTOS, f"{PHOTO_BOXES * PER_BOX - PHOTOS} photos"),
     f"{PHOTO_BOXES * PER_BOX} − {PHOTOS} = <b>{PHOTO_BOXES * PER_BOX - PHOTOS}</b>. That is why Bailey picks her favorites to print.", "Subtract the photos the album holds from the photos Grandpa brings."),
   M("In that last problem, which fact came from <b>Bailey's own page</b>?",
     [f"Grandpa has {PHOTO_BOXES} boxes.", f"Each box has {PER_BOX} photos.", f"The album holds {PHOTOS} photos.", "The photos are old family photos."], 2,
     f"Page 3 has the album: {PAGES} × {PER_PAGE} = {PHOTOS}. The boxes come from Grandma's text.",
     ["That is from Grandma's text.", "That is from Grandma's text.", None, "That is from Grandma's text."]),
  ]},
 {"type": "tap", "kick": "Fix it", "title": "Check Nora's page",
  "text": "Bailey's friend Nora wrote a page to inform her aunt about Saturday. Her sources were the museum ad and the mini-golf flyer.<br>" + para(["On Saturday, we will go to the science museum.", f"A ticket costs ${MUSEUM} for each visitor.", "The museum is the most boring place ever.", "After that, we will play all 81 holes of mini-golf."]),
  "items": [
   M("Which sentence is an <b>opinion</b> that does not belong?", ["sentence 1", "sentence 2", "sentence 3", "sentence 4"], 2,
     "<i>Most boring</i> is what Nora thinks. It cannot be checked in a source.",
     ["Sentence 1 tells the plan.", f"Sentence 2 is a fact from the ad: ${MUSEUM}.", None, "Sentence 4 has a mistake in it, but it is not an opinion."]),
   F("Sentence 4 has a wrong number. The flyer says: <i>Play all 18 holes.</i> Fix it. We will play all ____ holes.", N(18), "The flyer says <b>18</b>. Nora switched the two digits.", "Read the flyer's words again."),
   F("Nora's page has no closing sentence. How many sources did she use? ____", ["2", "two", "2 sources", "two sources"], "She used <b>2</b>: the museum ad and the mini-golf flyer. That part she did well.", "Count the sources named above her page."),
  ]},
 {"type": "tap", "kick": "Word and Sentence Workshop", "title": "Fix the spelling, vary the opener",
  "text": "Each spelling word has a mistake. Say the parts. Type the word the right way.",
  "items": [
   SW("audible", fix="audable"),
   SW("vision", fix="vizion"),
   SW("dictate", fix="dicktate"),
   SW("describe", fix="describ"),
   M("Which sentence starts with a <b>where</b> opener?",
     ["At the photo counter, Bailey bought 8 packs of prints.", "Bailey bought 8 packs of prints.", "Because the album is big, Bailey bought 8 packs.", "After that, Bailey bought 8 packs of prints."], 0,
     "<i>At the photo counter,</i> tells where.",
     [None, "That one starts with the subject, <i>Bailey</i>.", "That one starts with a <i>Because</i> part. It tells why.", "<i>After that,</i> is a transition. It tells when."]),
  ]},
 {"type": "tap", "kick": "Reading proof", "title": "Read the message",
  "text": "Dad read your Page 4. Read his message. Answer, and find the sentence that proves it.",
  "items": passage_items([
   SN("Type the number of the sentence that tells how many <b>sources</b> Dad counted on the page: ____", 3,
      "Sentence <b>3</b> names three sources: the menu, the museum ad and the mini-golf flyer.", "Look for the sentence that names the menu."),
   M("Which sentence <b>proves</b> that Bailey did not copy her sources?",
     [S("", D_S, 2).strip(), S("", D_S, 4).strip(), S("", D_S, 5).strip(), S("", D_S, 6).strip()], 1,
     "Sentence 4: she used her own words, so the page sounds like her.",
     ["Sentence 2 is about the opening sentence.", None, "Sentence 5 is about the numbers.", "Sentence 6 is about Thursday."]),
   F(f"Use sentence 5. Add the two numbers: <b>{TOTAL} + {LEFT}</b> = ____", D(BUDGET), f"{TOTAL} + {LEFT} = <b>{BUDGET}</b>. What is spent plus what is left gives the budget back.", "600 + 200 is 800. Then add 60 and 40."),
   M("Which sentence tells what happens <b>next</b> with the plan?",
     [S("", D_S, 1).strip(), S("", D_S, 3).strip(), S("", D_S, 6).strip(), S("", D_S, 2).strip()], 2,
     "Sentence 6: on Thursday she will present all four pages and the cover.",
     ["Sentence 1 tells when Dad read the page.", "Sentence 3 is about the sources.", None, "Sentence 2 is about the opening sentence."]),
  ], DAD42)},
 {"type": "recall", "kick": "Remember?", "title": "Earlier lessons",
  "items": [
   F(f"Cupcakes come {BOX} to a box. For {GUESTS} guests, {GUESTS} ÷ {BOX} = 1 R 2. How many boxes must Bailey buy? ____", N(BOXES, "2 boxes", "two"),
     f"One box feeds {BOX} guests. Two guests still need a cupcake, so round up to <b>{BOXES}</b> boxes.", "Is 1 box enough for 14 guests?"),
   F(f"Check a product with division. {PAGES} × {PER_PAGE} = {PHOTOS}, so <b>{PHOTOS} ÷ {PER_PAGE}</b> = ____", N(PAGES), f"{PHOTOS} ÷ {PER_PAGE} = <b>{PAGES}</b>. The quotient is the other factor.", "How many 16s fit into 38? Then bring down the 4.", visual=LD(blank(PHOTOS, PER_PAGE))),
  ]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]
assert PHOTO_BOXES * PER_BOX - PHOTOS == 192

# ------------------------------------------------------------------ practice
practice = {"intro": "Three tries on each one, but only your first try counts. Have Page 4 from your project folder, paper and a pencil. Facts from more than one source, in your own words.",
 "questions": [
  F(two("Rosa's Kitchen menu", f"Grill plate: steak, potatoes and corn, ${GRILL} a plate.", "Text from Mrs. Diaz", "For my husband's birthday I want the Grill plate for 16 guests.") + "Use both sources. What will Mrs. Diaz pay for the plates? ____", D(16 * GRILL),
    "The menu gives the price and the text gives the guests. " + mrows(16, GRILL), "Two rows: 16 × 2, then 16 × 30."),
  F("Check that with an estimate. Round each factor to the nearest ten: <b>20 × 30</b> = ____", N(600), f"20 × 30 = <b>600</b>. The exact answer, {16 * GRILL}, is a little less, because 16 was rounded up.", "2 × 3 = 6. Then two zeros."),
  M("Mrs. Diaz orders two weeks ahead. Which menu sentence tells her something she gets for free?",
    [S("", MENU_S, 1).strip(), S("", MENU_S, 5).strip(), S("", MENU_S, 6).strip(), S("", MENU_S, 7).strip()], 2,
    "Sentence 6: forks and napkins are free when you order one week early. Two weeks ahead is early enough.",
    ["Sentence 1 tells the size of the parties.", "Sentence 5 is about paying for each plate.", None, "Sentence 7 gives the price of cupcakes. They are not free."], visual=P(MENU)),
  notbelong(["Grandma and Grandpa arrive on Friday evening.", "Fourteen guests are coming to dinner.", "Friday will be the best night of the year.", "Rosa's Kitchen brings the food."], 3, "<i>The best night of the year</i> is what someone thinks."),
  wrongfact("Play all 18 holes for $13 a player. Each player gets a club, a ball and a scorecard.", ["A game has 18 holes.", "It costs $13 for each player.", "Players bring their own clubs."], 3, "Sentence <b>3</b> is wrong: the flyer says each player gets a club.", "Check each fact against the source."),
  opening("her neighbors about the photo album", "The album has 24 pages.", "It is the nicest gift ever.", "Our gift for Grandma and Grandpa is a photo album full of family pictures.", "That is all about the album.", 2),
  closenum(["On Sunday, my family will cook brunch together.", "I will help in the kitchen.", "After we eat, we will give Grandma and Grandpa the album.", "That is how the visit will end."], 4),
  F(f"Bailey writes: <i>The album has {PAGES} pages with {PER_PAGE} photos on each, so it holds ____ photos.</i>", N(PHOTOS, f"{PHOTOS} photos"), mrows(PAGES, PER_PAGE), "Two rows: 24 × 6, then 24 × 10."),
  openers_q("about Sunday", "We cook. We eat. We give the album.", "On Sunday morning, we will cook brunch. After we eat, we will give them the album. Then they will drive home.", "Sunday is brunch. Sunday is the album. Sunday is goodbye.", "Then we cook. Then we eat. Then we wave.", 1,
    "A when phrase, an <i>After</i> part and a transition.", ["All three start with <i>We</i>.", "All three start with <i>Sunday</i>.", "All three start with <i>Then</i>."]),
  SW("audience", fix="audeince"),
  vq("organized", ["informative", "byline", "publish"], 0),
 ]}
assert 16 * GRILL == 512

m, mkey = match(V, [5, 2, 0, 6, 1, 3, 4])
packet = {"title": "My Plan for the Visit", "pages": [
 [{"title": "Part 1: Word Power", "directions": "Draw a line from each word to its meaning.", "items": [m]},
  {"title": "Part 2: Spelling", "directions": "Write the spelling word that fits.", "items": [
   {"type": "fill", "text": "2. <i>vis</i> (see): a ______________ came to our door. &nbsp;&nbsp; An owl has sharp ______________.", "lines": 0},
   {"type": "fill", "text": "3. <i>aud</i> (hear): the ______________ clapped. &nbsp;&nbsp; Her whisper was not ______________.", "lines": 0},
   {"type": "fill", "text": "4. ______________ the plate. &nbsp; Read the ______________. &nbsp; ______________ a list. &nbsp; ______________ the winner.", "lines": 0}]},
  {"title": "Part 3: Fact check", "directions": "Fill in the blanks from Bailey's plan.", "items": [
   {"type": "fill", "text": f"5. 14 × 23 = ______ &nbsp;&nbsp; 24 × 16 = ______ &nbsp;&nbsp; 6 × 18 = ______ &nbsp;&nbsp; 6 × 13 = ______", "lines": 0},
   {"type": "fill", "text": "6. The whole plan costs $660. The budget is $900. Left: $______ &nbsp;&nbsp; Check: 660 + ______ = 900", "lines": 0}]}],
 [{"title": "Part 4: Read and prove", "directions": "<b>Poster on the corner:</b> (1) Block party this Saturday from 4 to 8. (2) Bring a chair for each person in your family. &nbsp; <b>Text from Dad:</b> (3) I will grill 48 hot dogs, the best food there!", "items": [
   {"type": "problem", "text": "8. Copy one FACT from the poster and one FACT from Dad's text. Then copy the OPINION.", "lines": 2},
   {"type": "problem", "text": "7. How many hours long is the block party? Which sentence proves it?", "lines": 1}]},
  {"title": "Part 5: Write to inform", "directions": "Use your own words. Keep every number right.", "items": [
   {"type": "draw", "text": "9. Inform a neighbor about the block party: write an opening sentence and one fact sentence. Use both sources.", "height": 1.1},
   {"type": "draw", "text": "10. Buns come 8 to a bag. How many bags for 48 hot dogs? What if Dad grilled 50?", "height": 1.1},
   {"type": "write", "text": "11. Write a <b>closing sentence</b> for your paragraph about the block party.", "lines": 2}]}],
]}
# keep the item numbers in reading order on page 2
p4 = packet["pages"][1][0]["items"]; p4[0], p4[1] = p4[1], p4[0]
packet_key = [
 {"item": "1", "answer": mkey},
 {"item": "2", "answer": "visitor; vision"},
 {"item": "3", "answer": "audience; audible"},
 {"item": "4", "answer": "Describe; inscription; Dictate; Predict"},
 {"item": "5", "answer": f"{DINNER}; {PHOTOS}; {MUS}; {GLF}"},
 {"item": "6", "answer": f"${LEFT}; {LEFT}"},
 {"item": "7", "answer": "4 hours (from 4 to 8). Sentence 1: Block party this Saturday from 4 to 8."},
 {"item": "8", "answer": "Fact from the poster: the party is Saturday from 4 to 8, or bring a chair for each person. Fact from Dad's text: he will grill 48 hot dogs. Opinion: the hot dogs are the best food there."},
 {"item": "9", "answer": "Answers vary. Example: Our street is having a block party this Saturday from 4 to 8. Dad will grill 48 hot dogs for it. Check: the opening names the topic, one fact is from the poster and one is from the text, and the opinion is left out."},
 {"item": "10", "answer": f"48 ÷ 8 = {48 // 8}, so 6 bags with none left over. For 50: 50 ÷ 8 = {50 // 8} R {50 % 8}, so {50 // 8 + 1} bags (2 hot dogs still need a bag)."},
 {"item": "11", "answer": "Answers vary. Example: Now you know when to come and what to bring. Check: it wraps up and adds no new fact."},
]

KEY = (f"Page 4 key. Page 4 is one sheet of plain paper with: the title <i>Page 4: My Plan for the Visit</i>; one paragraph of seven or eight sentences in her own words (an opening that tells who is coming and when; Friday: the welcome dinner at home for {GUESTS} guests from Rosa's Kitchen with at least one fact from the menu, and a fact from Mrs. Diaz's review if she likes; Saturday: the science museum and then mini-golf for the {FAMILY} of them, with one fact from the museum ad and one from the mini-golf flyer; Sunday: the brunch she helps cook, with no price, and the photo album, {PAGES} pages × {PER_PAGE} photos = {PHOTOS} photos; one budget sentence: the whole plan costs ${TOTAL}, so ${LEFT} of the ${BUDGET} is left; a closing sentence); and at the bottom the line <i>My sources:</i> with at least two sources. "
       f"Every number must agree with her Pages 1 to 3: {GUESTS} guests at ${PLATE} a plate (${DINNER}), {BOXES} boxes of cupcakes (${CUPCAKES}), museum ${MUSEUM} a ticket (${MUS}), mini-golf ${GOLF} a player (${GLF}), Saturday ${SATURDAY}, {PACKS} packs of prints (${PRINTS}), grand total ${TOTAL}, ${LEFT} left. She does not need every one of these in the paragraph, but any she uses must be right. One full example: " + EX + " "
       f"The cover is a second sheet with: the title <i>Planning Grandma and Grandpa's Visit</i>; the byline <i>by Bailey</i>; one line of facts (Friday evening to Sunday · Budget: ${BUDGET}); the list of what is inside (Page 1: The Welcome Dinner · Page 2: The Saturday Outing · Page 3: The Whole Budget · Page 4: My Plan for the Visit); and one picture she draws. The cover is not scored; if time runs out she finishes coloring it at home.<br>")
RUBRIC = ("One-minute rubric for Page 4: My Plan for the Visit (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log):<br>"
          f"1. <b>The facts are right:</b> every number and name matches its source and her Pages 1 to 3 (the budget sentence has ${TOTAL}, ${LEFT} and ${BUDGET}), the facts come from at least two different sources, and <i>My sources</i> lists them. No opinions stand in for facts.<br>"
          "2. <b>The sentences are complete and her own:</b> a clear opening sentence and a closing sentence, each sentence with a capital letter and an end mark, her own words (nothing copied from a source), and at least three different sentence openers.<br>"
          "3. <b>She can explain it:</b> she reads the page out loud in a voice that carries, tells which source one fact came from and how she knows it is right, and answers your one question in her own words.<br>"
          "Tell her one strong thing and one thing to fix; if a line scores 0 or 1, she fixes that part on Thursday before she presents. ")
teacher = {
 "objective": f"Bailey uses the week's skill for real: on plain paper she makes Page 4 of her project, My Plan for the Visit. From her draft and note cards she writes one paragraph that informs Grandma and Grandpa about each day of the visit: a clear opening sentence, facts from more than one source (the Rosa's Kitchen menu, Mrs. Diaz's review, the science museum ad, the mini-golf flyer, Grandma's texts and her own Pages 1 to 3) in her own words, a budget sentence (${TOTAL} of the ${BUDGET}, ${LEFT} left), a closing sentence and a list of her sources, with at least three different sentence openers. She checks every number she writes (14 × 23 = {DINNER}, 6 × 31 = {SATURDAY}, 24 × 16 = {PHOTOS} with an estimate), makes the cover, and reads Page 4 out loud. In a real-world text (a new text from Grandma) she picks the sentence that proves her answer. Workshop: the week's spelling check (8 typed words from the roots vis, aud, scrib/script and dict) and three openers for the page.",
 "materials": [
  "The <b>Class lesson</b> on a laptop or tablet (teacher code 9110); she taps and types her own answers",
  "You bring: plain paper (one sheet for Page 4, one for the cover, two for scratch work and a fresh start if needed), a pencil with an eraser, and colored pencils",
  "Her project folder, which she brings (My Planning Facts, Page 1: The Welcome Dinner, Page 2: The Saturday Outing, Page 3: The Whole Budget, and her Draft sheet); bring a spare folder in case. Page 4 and the cover go into it today, and the folder comes to every in-person lesson",
  "Her note cards (the fact cards from Lesson 40 and the note cards from Lesson 41) and her 8 spelling cards (spelling cards face down during the check); if she forgot them, every fact she needs is on the slides",
  "Her chapter book",
  "Nothing has to be made ready on paper ahead of time for this lesson: every fact and price she needs is on the slides, on her own pages and on her My Planning Facts sheet",
  "The Lesson 42 Packet is NOT sent home today: the Lesson 42 Practice and Packet go on the Lesson 43 list (Thursday)",
 ],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello and materials", "do": "Class slide 1. Plain paper, pencil, colored pencils, her project folder, note cards and spelling cards on the table. Ask about last night's check; she reads her Draft sheet."},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. What happened last night; an opening sentence and one fact to inform a friend about her book; her own <i>Although …, …</i> sentence (write it down for slide 5)."},
  {"time": "0:07–0:09", "block": "Warm-up", "do": f"Class slide 3. Check her Lesson 41 score first. {SUM3} = {TOTAL}, and {BUDGET} − {TOTAL} = {LEFT}, checked against Page 3."},
  {"time": "0:09–0:16", "block": "Word and Sentence Workshop: spelling check", "do": "Class slides 4–5. The week's spelling check: she types all 8 words, cards face down; record her first-try score out of 8. Then three different openers; she underlines the openers on her draft."},
  {"time": "0:16–0:19", "block": "Word Power", "do": "Class slide 6. She reads each card and makes her own sentence; purpose, final copy, byline."},
  {"time": "0:19–0:21", "block": "Review: the recipe", "do": "Class slide 7. Opening, facts from more than one source, her own words, varied openers, closing."},
  {"time": "0:21–0:25", "block": "A new text from Grandma (reading proof)", "do": "Class slides 8–9. Main idea and audience first; then organized by day, short clear sentences, and reading it out loud, each proved with a sentence."},
  {"time": "0:25–0:27", "block": "Make it: set up Page 4 (hands-on)", "do": "Class slide 10. Title, room for one paragraph, two lines for <i>My sources</i>."},
  {"time": "0:27–0:40", "block": "Make it: opening, Friday, Saturday, Sunday, the budget (hands-on)", "do": f"Class slides 11–13. She answers, then writes: her opening; two Friday sentences (14 × 23 = {DINNER}); two Saturday sentences (6 × 31 = {SATURDAY}); a Sunday sentence (24 × 16 = {PHOTOS}); the budget sentence (${TOTAL}, ${LEFT} left of ${BUDGET})."},
  {"time": "0:40–0:44", "block": "Make it: close it, credit it, check it (hands-on)", "do": "Class slide 14. Closing sentence; <i>My sources</i> with at least two; openers underlined; every number touched and checked."},
  {"time": "0:44–0:51", "block": "Make it: the cover (hands-on)", "do": "Class slide 15. Title, byline, one line of facts, the list of the four pages, one picture. Words first; coloring can be finished at home."},
  {"time": "0:51–0:55", "block": "Make it: read your page out loud", "do": "Class slide 16. She reads Page 4 out loud, tells the source of one fact and answers one question. Score it with the one-minute rubric. Page 4 and the cover go into the folder."},
  {"time": "0:55–0:59", "block": "Exit ticket", "do": f"Class slide 17. Strawberries from two sources ({13 * 16}), the sentence that informs, and the byline. Alone; she types the answers."},
  {"time": "0:59–1:00", "block": "Wrap-up", "do": "Class slide 18. Course page: the Lesson 42 task list. Remind her of Monday's list. Lesson 43 is Thursday, in person: she presents the whole plan."},
 ],
 "watch": [
  "Copying the draft without making it better. Ask about one sentence at a time: \"Is the opener new? Is the fact specific?\"",
  "Copying a source sentence, or the example on a slide, word for word. She turns the note card face up, covers the screen, and says it her own way first.",
  "A wrong or swapped number ($240 as the cost and $660 left; $13 for the museum). She touches each number and finds it on Page 1, 2 or 3.",
  "Only one source in the whole paragraph. By the end of Saturday she should have used at least two; have her name them.",
  "An opinion standing in for a fact (the museum is awesome). Ask: \"Could Grandma check that? What fact could go there?\"",
  "Adding a made-up price for the brunch. The plan has no price for it; the sentence tells what happens.",
  "Every sentence starting with <i>We will</i> or with <i>On</i> and a day. She moves a where phrase or a <i>Before</i> part to the front of one.",
  "An opening that is only about Friday, or a closing that adds a new fact.",
  "Running out of room. Let her start a fresh sheet early, or continue on the back and write <i>over</i> at the bottom.",
  "Spending the cover time on coloring. The title, byline, line of facts and list of pages come first.",
  "Spelling slips in the check: <i>visiter</i>, <i>audiance</i>, <i>audable</i>, <i>discribe</i>, <i>inscripsion</i>, <i>dictait</i>. After all eight, she says the parts and types the word again.",
  "\"I can't do it\" when she sees the whole empty page. Cover everything but the first line: one sentence at a time, and praise each finished sentence.",
 ],
 "packet_key": packet_key,
 "notes": ("Bailey takes Show What You Know on her own tonight at the end of the After-class lesson. Check her Formspree score before Thursday. If she scores under 90, open Lesson 43 (Thursday, in person) with 8 minutes on whichever part slipped most (fact or opinion, a wrong fact against a source, or the opening and closing), using Nora's page from the After-class lesson; then she retakes Show What You Know (a brand-new question set).<br>"
           + KEY + RUBRIC +
           "The spelling check for the week is inside today's class lesson (Class slide 4, typed by her, no parent involved): record her first-try score out of 8 in the Weekly Score Log, and carry any missed word into the next spelling list. "
           "Tonight is light on purpose: only the After-class lesson and 10 minutes of reading. This list has no linked lesson: tonight she also has page 2 of the Lesson 40 Packet from Monday's list, and Wednesday has the Lesson 41 Practice and the Lesson 41 Packet from Monday's list. The Lesson 42 Practice and Packet are not on this list: they go on the Lesson 43 task list (Thursday), so the Lesson 43 list needs to carry both. "
           f"You brought the plain paper, the pencil and the colored pencils; nothing was printed for today. The new text from Grandma on Class slide 8 is written for this lesson and agrees with her earlier texts (she arrives Friday evening and has the {COOKIE_BAGS} bags of cookies; Grandpa has his boxes of photos). The cover and Pages 1 to 4 go home in her project folder, in order, and the folder comes back on Thursday for the Showcase. Her chapter book appears only in the Book Talk; every example is about Bailey, her family, the dogs and the visit. " + PROMO),
}

L = {"student": "bailey", "n": 42, "title": "Make It: My Plan for the Visit",
 "goal": "I can write a page that informs, with a clear opening, facts from more than one source in my own words, and a closing.",
 "card": {"desc": f"Make it day for week 4 of Planning Grandma and Grandpa's Visit, in person. Bailey uses writing to inform for real: on plain paper she makes <b>Page 4: My Plan for the Visit</b>, one paragraph that tells Grandma and Grandpa what happens on Friday, Saturday and Sunday. It has a clear <b>opening</b>, facts from <b>more than one source</b> in her own words, a budget sentence (${TOTAL} of the ${BUDGET}, ${LEFT} left), a <b>closing</b> and a list of her sources. She checks every number she writes, makes the <b>cover</b> with a <b>byline</b>, and reads the page out loud. A new text from Grandma tells her who her readers are. The week's <b>spelling check</b> (8 typed words) is inside the lesson. Seven new words, including <b>purpose</b> and <b>final copy</b>."},
 "win": "Four pages, a cover and your name on it. You planned a whole weekend and wrote it so anyone can follow it!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": [
  "Tuesday night: do the <a href=\"lesson-42.html\">After-class lesson</a>. It ends with <b>Show What You Know</b>. You need 90.",
  "Tuesday night: read your chapter book for 10 minutes. Then read Page 4 of your plan out loud to someone at home, or to River and Cam.",
  "Lesson 43 is <b>Thursday, in person</b>. Bring your project folder with the cover and Pages 1, 2, 3 and 4 in it. You will present your whole plan.",
 ],
 "also": []}
if __name__ == "__main__": save(L)
