"""Second-review fixes for Bailey Lessons 37-39. Run once: python3 fix37_39.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F
OLD = '1 box is not enough: 2 cupcakes still need a box.'
NEW = '1 box is not enough: 2 guests still need a cupcake.'

# ---------------- Lesson 37 ----------------
f = F(37)
f.lit(OLD, NEW, 2)
f.save()

# ---------------- Lesson 38 ----------------
f = F(38)
f.lit(OLD, NEW, 1)
# 8 people ($248) and 9 people ($279) on the outing were Show What You Know items in Lesson 36; new numbers
p = 'slides[5].items[0]'
f.setv(p + '.q', 'What if <b>8 people</b> went on the Saturday outing? One person costs $18 + $13 = $31. What would Saturday cost? ____',
       'What if <b>11 people</b> went on the Saturday outing? One person costs $18 + $13 = $31. What would Saturday cost? ____')
f.setv(p + '.answers', ['248', '248 dollars'], ['341', '341 dollars'])
f.setv(p + '.why', '8 × 31 = <b>248</b>.', '11 × 31 = <b>341</b>.')
f.setv(p + '.no', '8 × 30 and 8 × 1.', '11 × 30 and 11 × 1.')
p = 'slides[5].items[1]'
f.setv(p + '.q', 'The real Saturday costs $186. How many dollars more is the outing for 8 people? ____',
       'The real Saturday costs $186. How many dollars more is the outing for 11 people? ____')
f.setv(p + '.answers', ['62', '62 dollars'], ['155', '155 dollars'])
f.setv(p + '.why', '248 − 186 = <b>62</b>. That is 2 more people at $31 each.', '341 − 186 = <b>155</b>. That is 5 more people at $31 each.')
assert 11 * 31 == 341 and 341 - 186 == 155 and 5 * 31 == 155
p = 'slides[10].sets[1][0]'
f.setv(p + '.q', 'What if <b>9 people</b> went on the Saturday outing? The museum is <b>$18 a ticket</b> and mini-golf is <b>$13 a player</b>. What would Saturday cost? ____',
       'What if <b>15 people</b> went on the Saturday outing? The museum is <b>$18 a ticket</b> and mini-golf is <b>$13 a player</b>. What would Saturday cost? ____')
f.setv(p + '.answers', ['279', '279 dollars'], ['465', '465 dollars'])
f.setv(p + '.why', '9 × 18 = 162. 9 × 13 = 117. 162 + 117 = <b>279</b>.', '15 × 18 = 270. 15 × 13 = 195. 270 + 195 = <b>465</b>.')
assert 15 * 18 == 270 and 15 * 13 == 195 and 270 + 195 == 465
f.save()

# ---------------- Lesson 39 ----------------
f = F(39)
f.lit(OLD, NEW, 1)
f.rep('teach.slides[16].items[0].why', '8 packs are not enough: 1 hot dogs still need a pack.', '8 packs are not enough: 1 hot dog still needs a pack.')
# homeschooled: a fair booth, not a school fair booth
f.rep('slides[9].sets[2][3].q', "her booth at the school fair", "her booth at the county fair")
# one rubric scale and layout for all three Make it lessons (as in Lessons 33 and 36)
f.rep('teacher.notes',
      'One-minute rubric for Page 3 (score each line 0, 1 or 2, for 6 points; 5 or 6 is ready for the Showcase): (1) The math is right: all five costs, the grand total ($660) and what is left ($240) match the key, and both round-ups (2 boxes, 8 packs) are shown with their division. (2) The sentences are complete: two sentences at the bottom, each with a capital letter and an end mark, one starting with an introductory phrase and a comma. (3) She can explain it: she reads the page out loud, explains one line and how she knows it is right, and answers your one question in her own words. ',
      '<br>One-minute rubric for Page 3: The Whole Budget (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log):<br>1. <b>The math is right:</b> all five costs, the grand total ($660) and what is left ($240) match the key, and both round-ups (2 boxes, 8 packs) are shown with their division.<br>2. <b>The sentences are complete:</b> two sentences at the bottom, each with a capital letter and an end mark, one starting with an introductory phrase and a comma.<br>3. <b>She can explain it:</b> she reads the page out loud, explains one line and how she knows it is right, and answers your one question in her own words.<br>Tell her one strong thing and one thing to fix; if a line scores 0 or 1, fix it in the first minutes of Lesson 40.<br>')
f.rep('teach.slides[15].notes.do', 'Score the page with the one-minute rubric in the teacher notes while she presents. Then Page 3',
      'Score the page with the one-minute rubric in the teacher notes while she presents, and tell her one strong thing and one thing to fix. Then Page 3')
f.save()
