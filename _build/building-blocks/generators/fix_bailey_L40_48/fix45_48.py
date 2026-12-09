"""One-shot asserted fixes for Bailey Lessons 45-48 (second review, Dec 2026). Run once: python3 fix45_48.py"""
from lib import F

# ---------------- Lesson 45 ----------------
f = F(45)
# vocabulary: "summary" is the same word family as "summarize" (Lesson 21) -> "retelling" (the idea the lesson sets against a summary)
for base in ('teach.slides[6].words[0]', 'slides[2].words[0]'):
    f.setv(base + '.word', 'summary', 'retelling')
    f.setv(base + '.emoji', '📝', '📜')
    f.setv(base + '.meaning', 'A short retelling of only the most important parts of something you read, in your own words.', 'Telling a whole story again, with every part and every detail. A summary is much shorter.')
    f.setv(base + '.example', 'Her <b>summary</b> of the whole chapter was only two sentences long.', "Bailey's <b>retelling</b> of the chapter took twelve sentences. Her summary took two.")
f.rep('teach.slides[6].notes.say', 'Summary, gist, concise and condense are about saying it short.', 'Gist, concise and condense are about saying it short. A retelling is the long way: it is what a summary is not.')
NEWNO = '<i>Retelling</i> means: telling a whole story again, with every detail.'
OLDNO = '<i>Summary</i> means: a short retelling of only the most important parts.'
for p, i in (('slides[10].sets[1][8]', 2), ('slides[10].sets[2][8]', 0), ('practice.questions[10]', 2)):
    f.setv('%s.choices[%d]' % (p, i), 'summary', 'retelling')
    f.setv('%s.no[%d]' % (p, i), OLDNO, NEWNO)
    assert f.get(p + '.a') != i
f.setv('packet.pages[0][0].items[0].left[0]', 'summary', 'retelling')
f.setv('packet.pages[0][0].items[0].right[2]', 'a short retelling of only the most important parts', 'telling a whole story again, with every detail')
f.rep('teacher.packet_key[0].answer', 'summary → a short retelling of only the most important parts', 'retelling → telling a whole story again, with every detail')
# The Silver Ball: the museum's show is the "space show" everywhere else, and Lesson 43 puts the mini-golf game at two o'clock
f.lit('', "come back during the two o'clock star show. (6) At two o'clock, only three people were waiting.", "come back during the eleven o'clock space show. (6) At eleven o'clock, only three people were waiting.", 5)
f.save()

# ---------------- Lesson 46 ----------------
f = F(46)
# her home county is not stated anywhere in the files: name the county, do not call it hers
f.rep('teach.slides[12].text', 'This river runs through your own county.', 'This river runs through DeSoto County.')
f.rep('card.desc', 'the Peace River in her own county', 'the Peace River in DeSoto County')
# FWC and USFWS: manatees graze "up to eight hours a day"
f.lit('practice', 'It feeds for six to eight hours, grazing on seagrass and other water plants.', 'It feeds for up to eight hours, grazing on seagrass and other water plants.', 5)
f.rep('practice.questions[2].why', 'it feeds for six to eight hours.', 'it feeds for up to eight hours.')
f.rep('practice.questions[3].choices[2]', 'A manatee eats water plants for six to eight hours a day.', 'A manatee eats water plants for up to eight hours a day.')
# The Crane Dance: the reason given is the one the International Crane Foundation gives
f.lit('practice', 'Scientists think dancing helps young cranes build strength and helps pairs stay together.', 'Scientists think dancing helps young cranes learn to get along with other cranes and helps pairs stay together.', 3)
f.setv('practice.questions[6].choices[1]', 'Dancing may help young cranes build strength.', 'Dancing may help young cranes learn to get along.')
# fruit stand sign: Valencias start in late winter
f.lit('slides[7]', 'Valencias ripen later, in the spring.', 'Valencias ripen later, mostly in the spring.', 6)
f.save()

# ---------------- Lesson 47 ----------------
f = F(47)
# NWS Tampa Bay: the rainy season runs from about mid or late May to mid-October (June to September are only the wettest months)
f.lit('teach', 'This pattern is strongest from about June through September, which Floridians call the rainy season.', "This pattern is strongest during Florida's rainy season, which lasts from about late May to the middle of October.", 5)
f.rep('teach.slides[11].items[3].choices[0]', 'short, heavy storms, mostly from June through September.', 'short, heavy storms, mostly in the rainy season from late May to mid-October.')
f.lit('slides[9].sets[0]', 'The rainy season lasts from about June through September, when storms arrive almost every afternoon.', 'The rainy season lasts from about late May to the middle of October, when storms arrive almost every afternoon.', 2)
f.rep('slides[9].sets[0][4].choices[0]', 'a rainy season from about June through September and a cooler', 'a rainy season from about late May to mid-October and a cooler')
f.save()

# ---------------- Lesson 48 ----------------
f = F(48)
# dogs: sweat glands are not ONLY in the paw pads (AKC): say what the cooling fact is
f.lit('', 'People sweat all over, but a dog has sweat glands only in its paw pads.', 'People sweat all over, but a dog sweats only a little, mostly through its paw pads.', 16)
f.setv('teach.slides[7].items[0].choices[0]', 'A dog has sweat glands only in its paw pads.', 'A dog sweats mostly through its paw pads.')
f.rep('teach.slides[7].items[3].q', "Which sentence tells where a dog's sweat glands are?", 'Which sentence tells where a dog sweats?')
f.rep('teach.slides[7].items[3].why', 'says a dog has sweat glands only in its paw pads.', 'says a dog sweats only a little, mostly through its paw pads.')
f.setv('teach.slides[7].items[3].no', 'Look for the words <i>sweat glands</i>.', 'Look for the words <i>paw pads</i>.')
f.setv('teach.slides[16].items[0].choices[0]', 'Dogs have sweat glands in their paw pads.', 'Dogs sweat a little through their paw pads.')
f.rep('teacher.notes', 'dogs have sweat glands mainly in their paw pads and cool themselves chiefly by panting', 'sweating does very little to cool a dog (the sweat glands that help are in the paw pads), and dogs cool themselves chiefly by panting')
# typo "boxs" (twice); and cupcakes have a fixed price in her project ($28 a box), so this $9 box holds muffins
p = 'slides[8].sets[0][6]'
f.rep(p + '.q', 'She needs <b>50 cupcakes</b>, which come', 'She needs <b>50 muffins</b>, which come')
f.rep(p + '.why', 'so 5 boxs.', 'so 5 boxes.')
f.rep(p + '.no', 'How many boxs first?', 'How many boxes first?')
# Grandpa lives a long drive away (Lesson 45), so his garden is not on Mrs. Diaz's street
p = 'slides[8].sets[2][0]'
f.rep(p + '.q', "He leaves beans on Mrs. Diaz's porch.", "He leaves beans on a neighbor's porch.")
f.setv(p + '.choices[3]', 'Mrs. Diaz has a porch.', 'A neighbor has a porch.')
# the inscription in the album reads "With love from all of us" (Lesson 42)
f.rep('teach.slides[2].items[6].q', '<i>With love from Bailey</i>', '<i>With love from all of us</i>')
f.save()
