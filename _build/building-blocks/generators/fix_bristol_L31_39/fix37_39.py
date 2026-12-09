"""Second-review fixes for Bristol Lessons 37-39. Run once: python3 fix37_39.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 37 ----------------
f = F(37)
# the lesson teaches "No comma before because", but the class sign had one
f.rep('teach.slides[14].visual.text', 'bark at the shop cat, because she gets scared.', 'bark at the shop cat because she gets scared.')
f.setv('teach.slides[14].items[1].choices[2]', 'Do not let your dog bark at the shop cat, because she gets scared.', 'Do not let your dog bark at the shop cat because she gets scared.')
# shampoo does not appear anywhere in Lessons 31-36, so the note was wrong
f.rep('teacher.notes', 'shampoo and leash are project words she has seen since Lesson 31.',
      'leash was a spelling word last week, and shampoo is new this week: read it with her on the price card today so she knows it tonight.')
f.save()

# ---------------- Lesson 38 ----------------
f = F(38)
# same comma-before-because slip in the card she reads alone; "checkup" spelled as in Lesson 36
f.rep('slides[9].visual.text', 'Walk them two times each day, because dogs need to move.', 'Walk them two times each day because dogs need to move.')
f.setv('slides[9].items[1].choices[0]', 'Walk them two times each day, because dogs need to move.', 'Walk them two times each day because dogs need to move.')
f.rep('slides[9].visual.text', 'had a check-up today.', 'had a checkup today.')
f.setv('slides[9].items[0].choices[1]', 'River and Cam had a check-up today.', 'River and Cam had a checkup today.')
# scored practice item needed 22 ÷ 2 = 11 (past 10 × 10); now 24 − 12 = 12, 12 ÷ 2 = 6
for i in (3, 4):
    f.rep('practice.questions[%d].q' % i, 'Bristol gives <b>2</b> treats to a friend\'s dog.', 'Bristol gives <b>12</b> treats to a friend\'s dog.')
p = 'practice.questions[3]'
f.setv(p+'.answers', ['22'], ['12'])
f.setv(p+'.why', 'Step 1: 24 − 2 = 22. Write it down. You need it for Step 2.', 'Step 1: 24 − 12 = 12. Write it down. You need it for Step 2.')
f.setv(p+'.hint', 'Step 1 is 24 − 2.', 'Step 1 is 24 − 12.')
p = 'practice.questions[4]'
f.setv(p+'.answers', ['11'], ['6'])
f.setv(p+'.why', 'Step 1: 24 − 2 = 22. Step 2: 22 ÷ 2 = 11. The answer is <b>11</b>.', 'Step 1: 24 − 12 = 12. Step 2: 12 ÷ 2 = 6. The answer is <b>6</b>.')
f.setv(p+'.no', 'This one takes two steps. First take away the 2 treats. Then share the rest with 2 dogs.', 'This one takes two steps. First take away the 12 treats. Then share the rest with 2 dogs.')
f.setv(p+'.hint', 'Step 1: 24 − 2 = 22. Now do Step 2.', 'Step 1: 24 − 12 = 12. Now do Step 2.')
# after-class sort card was the same story and numbers as Show What You Know set 1, question 5
f.rep('slides[7].items[2].text', 'Bristol gives 6 to the pup next door.', 'Bristol gives 2 to the pup next door.')
f.setv('slides[7].items[2].why', 'First find how many are left after 6 go away: subtract.', 'First find how many are left after 2 go away: subtract.')
f.save()

# ---------------- Lesson 39 ----------------
f = F(39)
# the guide fact is 2 walks a day; the library page said "a walk each day"
f.rep('slides[9].visual.text', 'A dog needs a walk each day because it has to move.', 'A dog needs walks each day because it has to move.')
f.setv('slides[9].items[0].q', 'Why does a dog need a walk each day? Which sentence <b>proves</b> it?', 'Why does a dog need walks each day? Which sentence <b>proves</b> it?')
f.setv('slides[9].items[0].choices[2]', 'A dog needs a walk each day because it has to move.', 'A dog needs walks each day because it has to move.')
f.setv('slides[9].items[2].choices[2]', 'A dog needs a walk each day because it has to move.', 'A dog needs walks each day because it has to move.')
f.save()
