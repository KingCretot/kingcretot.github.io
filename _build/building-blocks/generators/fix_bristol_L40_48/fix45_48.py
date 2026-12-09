"""Second-review fixes for Bristol Lessons 45-48. Run once: python3 fix45_48.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 45 ----------------
f = F(45)
# WRONG KEY: the keyed answer (index 1) was "Do not feed the gators."; the feedback is written for "Stay back ..." at index 1
p = 'teach.slides[12].items[2]'
f.setv(p+'.choices', ['Stay back from the edge of the water.', 'Do not feed the gators.', 'Keep your dog on a leash.'],
       ['Do not feed the gators.', 'Stay back from the edge of the water.', 'Keep your dog on a leash.'])
assert f.get(p+'.a') == 1 and f.get(p+'.no')[1] is None
# "mostly about" answers are whole sentences, as the lesson teaches
f.setv('teach.slides[12].items[0].choices', ['Dogs and leashes', 'What gators eat', 'How to be safe near gators'],
       ['This sign tells about dogs and leashes.', 'This sign tells what gators eat.', 'This sign tells how to be safe near gators.'])
# quick check: a dog that "jumps in the lake" right after the alligator sign; and River hides on bath day in Lessons 40-43. Now Cam, pool, bath, rain.
p = 'teach.slides[13]'
f.rep(p+'.visual.text', 'River and Water</b><br>River loves water. She swims in the pool. She jumps in the lake. She runs in the rain.',
      'Cam and Water</b><br>Cam loves water. He swims in the pool. He likes his bath. He runs in the rain.')
f.setv(p+'.items[0].choices', ['River runs in the rain.', 'River loves water.', 'River is a girl dog.'], ['Cam runs in the rain.', 'Cam loves water.', 'Cam is a boy dog.'])
f.setv(p+'.items[0].why', '<b>River loves water.</b> The pool, the lake and the rain are the details.', '<b>Cam loves water.</b> The pool, the bath and the rain are the details.')
f.rep(p+'.items[1].q', '<b>She jumps in the lake.</b>', '<b>He likes his bath.</b>')
f.setv(p+'.items[1].why', 'It tells one place River gets wet. It is a <b>detail</b>.', 'It tells one way Cam gets wet. It is a <b>detail</b>.')
f.rep(p+'.notes.listen', 'River loves water; detail.', 'Cam loves water; detail.')
# Show What You Know set 2, question 7: the question before it states "The main idea of Bees is: Bees work hard." Use the garden text.
p = 'slides[10].sets[1][6]'
f.rep(p+'.q', '<b>Bees work hard.</b><br>In <b>Bees</b>,', '<b>Grandma grows food in her garden.</b><br>In <b>Grandma\'s Garden</b>,')
f.setv(p+'.visual.text', f.get('slides[10].sets[1][4].visual.text'), f.get('slides[10].sets[1][1].visual.text'))
assert f.get(p+'.answers')[0] == 'main idea'
# reading load: "feathers" in a text she reads alone
h = f.tree('slides[10].sets[2]', [(r'Its feathers keep it dry\.', 'Water rolls off its back.')])
assert sum(h.values()) == 4, h
# Lesson 44 asks her to bring the Field Guide today
f.rep('teach.slides[0].notes.do', 'Open the Class lesson;', 'She brings her Spring Field Guide today (Lesson 44 asked her to): take one minute at the start to look at the pages up close. Open the Class lesson;')
f.save()

# ---------------- Lesson 46 ----------------
f = F(46)
# WRONG KEY: index 2 was "A cat lives in our store."; the feedback is written for "Please pet her softly." at index 2
p = 'slides[8].items[2]'
f.setv(p+'.choices', ['Do not feed her.', 'Please pet her softly.', 'A cat lives in our store.'], ['A cat lives in our store.', 'Do not feed her.', 'Please pet her softly.'])
assert f.get(p+'.a') == 2 and f.get(p+'.no')[2] is None
f.setv('slides[8].items[0].choices', ['Where the cat naps', 'How to be kind to the shop cat', 'What dog food costs'],
       ['The sign tells where the cat naps.', 'The sign tells how to be kind to the shop cat.', 'The sign tells what dog food costs.'])
# WRONG KEY: index 2 was "It hunts deer and wild hogs."; the feedback is written for the "people work to keep them safe" sentence at index 2
p = 'teach.slides[12].items[1]'
f.setv(p+'.choices', ['It has tan fur.', 'Not many panthers are left, so people work to keep them safe.', 'It hunts deer and wild hogs.'],
       ['It hunts deer and wild hogs.', 'It has tan fur.', 'Not many panthers are left, so people work to keep them safe.'])
assert f.get(p+'.a') == 2 and f.get(p+'.no')[2] is None
f.setv('teach.slides[12].items[3].choices', ['A big wild cat called the Florida panther', 'Deer and wild hogs', 'Pet cats that live in a house'],
       ['The Florida panther is a big wild cat.', 'It hunts deer and wild hogs.', 'A panther is a pet cat that lives in a house.'])
f.rep('teach.slides[12].visual.text', 'From a nature magazine for kids', 'From a nature magazine')
# reading load in texts she reads alone
h = f.tree('slides[10].sets[1]', [(r'It has a long tongue like a straw\.', 'It has a mouth like a long straw.')])
assert sum(h.values()) == 3, h
h = f.tree('slides[7]', [(r'Its big tail helps it balance\.', 'Its big tail helps it not fall.')])
assert sum(h.values()) == 2, h
f.save()

# ---------------- Lesson 47 ----------------
f = F(47)
# WRONG KEY: index 2 was "You gave him fresh water."; the feedback is written for "He was a happy dog." at index 2
p = 'slides[8].items[2]'
f.setv(p+'.choices', ['You fed him each day.', 'He was a happy dog.', 'You gave him fresh water.'], ['You fed him each day.', 'You gave him fresh water.', 'He was a happy dog.'])
assert f.get(p+'.a') == 2 and f.get(p+'.no')[2] is None
f.save()

# ---------------- Lesson 48 ----------------
f = F(48)
# a dog swimming in a Florida lake, one week after the alligator sign in Lesson 45
f.setv('slides[4].items[1].choices', ['Can Cam swim in the lake?', 'can cam swim in the lake?', 'Can Cam swim in the lake'],
       ['Can Cam swim in the pool?', 'can cam swim in the pool?', 'Can Cam swim in the pool'])
f.rep('slides[12].sets[0][2].q', 'Dad and Cam went to the lake. He tossed a stick, and Cam swam to get it.', 'Dad and Cam went to the park. He tossed a stick, and Cam ran to get it.')
# Jake, the dog next door, is "small and tan" in Lesson 46
f.rep('practice.questions[0].q', 'The big brown dog next door.', 'The small tan dog next door.')
# "for" is a word on the sign; the spelling word is treat, not treats
f.rep('teach.slides[14].notes.listen', 'Spelling words on the sign: morning, leash, store, treats, for (in the last line it is inside shopping, so it does not count).',
      'Spelling words on the sign: morning, leash, store and for (in the last line). The word treats has the spelling word treat in it.')
# manatees: conservative wording
f.rep('teach.slides[13].visual.text', 'They eat sea grass all day.', 'They eat sea grass and other water plants.')
# heading and caption, said the way Lesson 46 teaches them
f.rep('teach.slides[13].notes.listen', 'A heading tells what a part is about; a caption tells about a picture.',
      'A heading is the title on top and gives a hint about the main idea; a caption is the words under a picture and tells about the picture.')
f.save()
