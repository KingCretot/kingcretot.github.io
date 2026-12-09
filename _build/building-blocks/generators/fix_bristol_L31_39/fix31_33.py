"""Second-review fixes for Bristol Lessons 31-33. Run once: python3 fix31_33.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 31 ----------------
f = F(31)
# Mom's class note gave each dog 3 treats; Lesson 32 (treat bag) and Lesson 33 (Dr. Reyes) set the rule
# "no more than 2 treats a day for each dog". The note now shares 6 balls, so the math (6 ÷ 2 = 3) stays.
T = 'teach.slides[14]'
f.rep(T+'.visual.text', 'I left 6 treats on the shelf.', 'I left 6 balls on the shelf.')
f.setv(T+'.items[0].choices[2]', 'I left 6 treats on the shelf.', 'I left 6 balls on the shelf.')
f.setv(T+'.items[0].no[2]', 'That is about the treats, not the food.', 'That is about the balls, not the food.')
f.setv(T+'.items[1].q', 'The treats are a fair share. Which sentence <b>proves</b> it?', 'The balls are a fair share. Which sentence <b>proves</b> it?')
f.setv(T+'.items[1].choices[1]', 'I left 6 treats on the shelf.', 'I left 6 balls on the shelf.')
f.setv(T+'.items[1].no[0]', 'That tells the job. Which sentence shows the treats are equal?', 'That tells the job. Which sentence shows the balls are shared equally?')
f.setv(T+'.items[1].no[1]', 'That tells how many treats in all. Which sentence shows each dog gets the same?', 'That tells how many balls in all. Which sentence shows each dog gets the same?')
f.setv(T+'.items[2].q', 'Write the division sentence for the treats.<br><b>6 ÷ 2 = ____</b>', 'Write the division sentence for the balls.<br><b>6 ÷ 2 = ____</b>')
f.setv(T+'.items[2].why', '6 treats shared by 2 dogs is <b>3</b> each. 6 ÷ 2 = 3.', '6 balls shared by 2 dogs is <b>3</b> each. 6 ÷ 2 = 3.')
assert 'treat' not in str(f.get(T+'.items')) and 'treat' not in f.get(T+'.visual.text')
# packet item 8 was the same question as Show What You Know set 1, question 7
f.setv('packet.pages[1][0].items[2].text', '8. Bristol has 9 treats. River gets 4. Cam gets 4. How many are left over? ______',
       '8. Bristol has 5 treats. River gets 2. Cam gets 2. How many are left over? ______')
assert f.get('teacher.packet_key[7].answer') == '1'
f.setv('teacher.packet_key[12].answer', 'so', 'so (and also makes a correct sentence; so shows why)')
# a word she cannot sound out in a question she reads alone
f.setv('practice.questions[0].q', 'Bristol has <b>21</b> dog photos. She puts them on <b>3</b> pages. Each page gets the same. How many photos on each page? ____',
       'Bristol has <b>21</b> dog cards. She puts them on <b>3</b> pages. Each page gets the same. How many cards on each page? ____')
f.save()

# ---------------- Lesson 32 ----------------
f = F(32)
# Mrs. Lane's note gave her dog 5 treats a day, against the treat-bag rule taught in this same lesson (2 a day)
p = 'slides[10].sets[2][4]'
f.setv(p+'.visual.text', '<b>A note from Mrs. Lane</b><br>Bristol,<br>Thank you for feeding my dog Jake! I left 15 treats for him. He gets 5 a day. They will last 3 days.',
       '<b>A note from Mrs. Lane</b><br>Bristol,<br>Thank you for feeding my dog Jake! I left 6 treats for him. He gets 2 a day. They will last 3 days.')
f.setv(p+'.choices[0]', 'He gets 5 a day.', 'He gets 2 a day.')
f.setv(p+'.choices[1]', 'I left 15 treats for him.', 'I left 6 treats for him.')
f.setv(p+'.why', 'Mrs. Lane says: He gets <b>5 a day</b>.', 'Mrs. Lane says: He gets <b>2 a day</b>.')
assert f.get(p+'.a') == 0
# packet note: the last sentence broke the story (15 treats in 3 bags of 5, then one more treat)
f.rep('packet.pages[1][1].directions', 'One treat fell, and Cam ate it!', 'The bags are on the shelf.')
# class sort card had the same numbers and story as Show What You Know set 2, question 2
f.setv('teach.slides[9].items[4].text', '21 scoops. Cam eats 3 scoops a day.', '30 scoops. Cam eats 3 scoops a day.')
f.rep('teach.slides[9].notes.listen', '21 ÷ 3 = 7', '30 ÷ 3 = 10')
f.save()

# ---------------- Lesson 33 ----------------
f = F(33)
# one rubric scale for all three Make it lessons (Lessons 36 and 39 score each line 0, 1 or 2)
f.rep('teacher.notes', '(mark each line yes, almost or not yet, and write the marks in her Weekly Score Log)',
      '(score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log)')
f.rep('teacher.notes', 'Fix any almost or not yet at the start of Lesson 34.', 'Fix any line that scored 0 or 1 at the start of Lesson 34.')
# class quick check used the same numbers as Show What You Know set 1 (16, then 8 at 2 a day) and the packet
q = 'teach.slides[13].items[0]'
f.setv(q+'.q', 'Jade has <b>16</b> treats for her <b>2</b> cats. The cats share them equally. How many for each cat? ____',
       'Jade has <b>18</b> treats for her <b>2</b> cats. The cats share them equally. How many for each cat? ____')
f.setv(q+'.answers', ['8'], ['9'])
f.setv(q+'.why', '16 shared by 2 cats is <b>8</b> each. 16 ÷ 2 = 8.', '18 shared by 2 cats is <b>9</b> each. 18 ÷ 2 = 9.')
f.setv(q+'.no', 'Deal 16 into 2 bowls, one at a time.', 'Deal 18 into 2 bowls, one at a time.')
f.setv(q+'.hint', 'Count by 2s to 16. How many counts?', 'Count by 2s to 18. How many counts?')
q = 'teach.slides[13].items[1]'
f.setv(q+'.q', 'Each cat has <b>8</b> treats and gets <b>2</b> a day. How many <b>days</b> will they last? ____',
       'Each cat has <b>9</b> treats and gets <b>3</b> a day. How many <b>days</b> will they last? ____')
f.setv(q+'.answers', ['4'], ['3'])
f.setv(q+'.why', 'Count by 2s to 8: that is 4 counts. <b>8 ÷ 2 = 4</b> days.', 'Count by 3s to 9: that is 3 counts. <b>9 ÷ 3 = 3</b> days.')
f.setv(q+'.no', 'Each day is one group of 2. How many 2s are in 8?', 'Each day is one group of 3. How many 3s are in 9?')
f.setv(q+'.hint', 'Count by 2s: 2, 4, 6, 8.', 'Count by 3s: 3, 6, 9.')
f.setv('teach.slides[13].notes.listen', '8; 4 days.', '9; 3 days.')
f.save()
