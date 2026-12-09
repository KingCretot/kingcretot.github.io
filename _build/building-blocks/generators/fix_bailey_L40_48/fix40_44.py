"""One-shot asserted fixes for Bailey Lessons 40-44 (second review, Dec 2026). Run once: python3 fix40_44.py"""
from lib import F

# ---------------- Lesson 40 ----------------
f = F(40)
# check set 3 item 6 used the same source sentence as packet item 10 (and Lesson 41 class): new source
p = 'slides[10].sets[2][5]'
q = f.get(p)
assert q['a'] == 3 and q['choices'][1] == 'Each player gets a club, a ball and a scorecard.'
f.setv(p + '.q', q['q'], 'Source: <i>The dog park gate is locked at sunset every day.</i><br>Which sentence <b>rewords</b> it and keeps the fact right?')
f.put(p + '.choices', ['The dog park gate is locked at noon every day.', 'The dog park gate is locked at sunset every day.', 'The dog park is the nicest park in town.', 'Every day at sunset, the dog park gate gets locked.'])
f.put(p + '.why', 'New words, same fact: every day, at sunset, the gate is locked.')
f.setv(p + '.no[0]', 'The fact changed: the source says one ball and a scorecard.', 'The fact changed: the source says sunset, not noon.')
f.save()

# ---------------- Lesson 41 ----------------
f = F(41)
# WRONG KEY: check set 2 item 4 (picnic note). Choices were out of step with a / no.
f.mc('slides[10].sets[1][3]',
     ["The picnic is at the lake on Sunday at 2 o'clock.", 'Picnics are the best part of summer.', 'On Sunday at noon, we will have a picnic at the lake.', 'The picnic is at the park on Sunday.'], 3,
     ['The picnic is at the park on Sunday.', "The picnic is at the lake on Sunday at 2 o'clock.", 'Picnics are the best part of summer.', 'On Sunday at noon, we will have a picnic at the lake.'], 3)
# Mrs. Diaz's book club already ordered 18 plates (Lessons 33 and 40); 12 "of us" would not agree
f.rep('practice.questions[0].q', 'My book club wants to go too. There are 12 of us.', 'My walking group wants to go too. There are 12 of us.')
f.rep('practice.questions[0].q', 'What would the book club pay for tickets?', 'What would the walking group pay for tickets?')
f.save()

# ---------------- Lesson 42 ----------------
f = F(42)
S = 'slides[10].sets'
# WRONG KEYS (choices out of step with a / no): five items
f.mc(S + '[1][4]', ['My room is the coziest room.', 'My room has everything I need for reading and sleeping.', 'It has two windows.', 'Now you know my room.'], 2,
     ['It has two windows.', 'My room is the coziest room.', 'My room has everything I need for reading and sleeping.', 'Now you know my room.'], 2)
f.mc(S + '[1][5]', ['After breakfast, we walk the dogs.', 'First, he mixes the batter.', 'That is how Dad makes his Sunday pancakes.', 'He also makes eggs.'], 3,
     ['He also makes eggs.', 'After breakfast, we walk the dogs.', 'First, he mixes the batter.', 'That is how Dad makes his Sunday pancakes.'], 3)
f.mc(S + '[2][4]', ['I like mini-golf more than anything.', 'That is all about mini-golf.', 'The mini-golf course gives a family everything it needs for a game.', 'A game has 18 holes.'], 3,
     ['A game has 18 holes.', 'I like mini-golf more than anything.', 'That is all about mini-golf.', 'The mini-golf course gives a family everything it needs for a game.'], 3)
f.mc(S + '[2][7]', ['I fill the tub. I wash River. I dry her.', 'In the yard, I fill the tub. While River waits, I get the shampoo. When she is clean, I dry her.', 'Bath time is first. Bath time is wet. Bath time is loud.', 'Then I fill. Then I wash. Then I dry.'], 2,
     ['Bath time is first. Bath time is wet. Bath time is loud.', 'I fill the tub. I wash River. I dry her.', 'In the yard, I fill the tub. While River waits, I get the shampoo. When she is clean, I dry her.', 'Then I fill. Then I wash. Then I dry.'], 2)
f.mc('practice.questions[5]', ['It is the nicest gift ever.', 'Our gift for Grandma and Grandpa is a photo album full of family pictures.', 'The album has 24 pages.', 'That is all about the album.'], 2,
     ['The album has 24 pages.', 'It is the nicest gift ever.', 'Our gift for Grandma and Grandpa is a photo album full of family pictures.', 'That is all about the album.'], 2)
f.mc('practice.questions[8]', ['On Sunday morning, we will cook brunch. After we eat, we will give them the album. Then they will drive home.', 'We cook. We eat. We give the album.', 'Sunday is brunch. Sunday is the album. Sunday is goodbye.', 'Then we cook. Then we eat. Then we wave.'], 1,
     ['We cook. We eat. We give the album.', 'On Sunday morning, we will cook brunch. After we eat, we will give them the album. Then they will drive home.', 'Sunday is brunch. Sunday is the album. Sunday is goodbye.', 'Then we cook. Then we eat. Then we wave.'], 1)
# feedback said 512 is "a little less" than 600
f.rep('practice.questions[1].why', 'The exact answer, 512, is a little less, because 16 was rounded up.', 'The exact answer, 512, is less than 600, because 16 was rounded up to 20. It is the right size, so it is reasonable.')
# vocabulary: "informative" is the same word family as "inform" (Lesson 40) -> "contents" (the list on her cover)
for base in ('teach.slides[5].words[1]', 'slides[2].words[1]'):
    f.setv(base + '.word', 'informative', 'contents')
    f.setv(base + '.pos', 'adjective', 'noun')
    f.setv(base + '.emoji', '💡', '📑')
    f.setv(base + '.meaning', 'Full of useful facts. After you read something informative, you know more.', 'The list of what is inside a book, in order.')
    f.setv(base + '.example', 'The mini-golf flyer was <b>informative</b>: it gave the price, the number of holes and the time.', 'The <b>contents</b> on the cover tell a reader that Page 3 is The Whole Budget.')
f.rep('teach.slides[5].notes.listen', 'If she mixes up <i>informative</i> and <i>inform</i>: "You inform. The page is informative."', 'If she asks what the <i>contents</i> are: "The list on your cover of what is inside: Pages 1 to 4."')
f.rep('teach.slides[14].steps[3].text', '<b>What is inside:</b>', '<b>What is inside (the contents):</b>')
f.setv('practice.questions[10].choices[1]', 'informative', 'contents')
f.setv('practice.questions[10].no[1]', '<i>Informative</i> means: full of useful facts.', '<i>Contents</i> means: the list of what is inside a book.')
f.setv('packet.pages[0][0].items[0].left[1]', 'informative', 'contents')
f.setv('packet.pages[0][0].items[0].right[4]', 'full of useful facts', 'the list of what is inside a book')
f.rep('teacher.packet_key[0].answer', 'informative → full of useful facts', 'contents → the list of what is inside a book')
f.save()

# ---------------- Lesson 43 ----------------
f = F(43)
# no sister is implied in her lesson: the project is "your Spring Field Guide"
f.rep('teach.slides[14].text', "Your project is called <b>The Simon Sisters' Spring Field Guide</b>, and your job is <b>Editor</b>.", 'Your project is <b>your Spring Field Guide</b>, and your job is <b>Editor</b>.')
f.rep('teacher.notes', '<b>The spring break project</b> is named in full once, on Class slide 15. It runs', '<b>The spring break project</b> is called "your Spring Field Guide" in her lesson (Class slide 15). It runs')
# her parts, as on the project page: a grown-up holds Cam; Cam\'s scoops
f.rep('teach.slides[14].steps[1].text', 'Measure Cam from nose to tail.', 'Measure Cam from nose to tail while a grown-up holds him, and figure out his scoops of food for a day, a week and 4 weeks.')
f.rep('teacher.notes', 'she measures Cam from nose to tail and writes his page;', 'she measures Cam from nose to tail in inches (a grown-up holds him) and writes it in feet and inches, figures his scoops for a day, a week and 4 weeks (Cam eats 3 scoops a day: 21 a week, 84 in 4 weeks), and writes a paragraph about him;')
f.rep('teacher.notes', 'she writes a short summary of an interview with Mom or Dad;', 'she asks Mom or Dad interview questions 3 and 4 and writes a summary of the interview in 3 or 4 sentences;')
f.rep('teacher.notes', 'she writes a short report from a graph;', 'she writes a Data Report of 3 or 4 sentences from the graph;')
# check set 2 item 1 repeated 26 x 14, whose product is printed in check set 1 item 3
p = 'slides[9].sets[1][0]'
f.rep(p + '.q', 'Dad stacks <b>26 boxes</b> of tiles with <b>14 tiles</b> in each box. How many tiles? <b>26 × 14</b> = ____', 'Dad stacks <b>28 boxes</b> of tiles with <b>14 tiles</b> in each box. How many tiles? <b>28 × 14</b> = ____')
f.setv(p + '.answers', ['364'], ['392'])
f.setv(p + '.why', '26 × 4 = 104 and 26 × 10 = 260. 104 + 260 = <b>364</b>.', '28 × 4 = 112 and 28 × 10 = 280. 112 + 280 = <b>392</b>.')
f.setv(p + '.no', 'Two rows: 26 × 4, then 26 × 10.', 'Two rows: 28 × 4, then 28 × 10.')
f.save()

# ---------------- Lesson 44 ----------------
f = F(44)
# the Weather Log on the project page has 8 days (Sat Mar 13 to Sat Mar 20)
f.lit('', 'Seven days of temperatures are the <b>data</b> for Bailey\'s weather page.', 'Eight days of temperatures are the <b>data</b> for Bailey\'s weather page.', 2)
f.save()
