"""Second-review fixes for Bailey Lessons 34-36. Run once: python3 fix34_36.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 34 ----------------
f = F(34)
# 35 players at $13 was a Show What You Know item in Lesson 33, and 35 is more than the mini-golf course holds
# (25 players, Lesson 35 flyer). New story, new numbers; still a factor that ends in 5.
p = 'slides[5].items[2]'
f.setv(p + '.q', 'A birthday party brings <b>35 players</b> to mini-golf at <b>$13</b> a player. Round each factor. The cost is about ____ dollars.',
       "Dad's softball league orders <b>45 caps</b> at <b>$13</b> a cap. Round each factor. The cost is about ____ dollars.")
f.setv(p + '.answers', ['400', '400 dollars'], ['500', '500 dollars'])
f.setv(p + '.why', '35 rounds up to 40 (a 5 rounds up) and 13 rounds to 10. 40 × 10 = 400.', '45 rounds up to 50 (a 5 rounds up) and 13 rounds to 10. 50 × 10 = 500.')
f.setv(p + '.no', 'A 5 in the ones place rounds up. Round 35 and 13, then multiply.', 'A 5 in the ones place rounds up. Round 45 and 13, then multiply.')
f.setv(p + '.hint', '40 × 10', '50 × 10')
p = 'slides[5].items[3]'
f.setv(p + '.q', 'Now the exact cost: <b>35 × 13</b> = ____', 'Now the exact cost: <b>45 × 13</b> = ____')
f.setv(p + '.answers', ['455'], ['585'])
f.setv(p + '.why', '35 × 3 = 105 and 35 × 10 = 350. 105 + 350 = <b>455</b>.', '45 × 3 = 135 and 45 × 10 = 450. 135 + 450 = <b>585</b>.')
f.setv(p + '.no', 'First row: 35 × 3. Second row: zero placeholder, then 35 × 1.', 'First row: 45 × 3. Second row: zero placeholder, then 45 × 1.')
f.setv(p + '.hint', 'The second row is 350.', 'The second row is 450.')
assert 45 * 13 == 585 and 45 * 3 == 135 and 135 + 450 == 585
# 26 players is more than the course holds; same numbers, new story.
p = 'slides[10].sets[1][3]'
f.setv(p + '.q', 'A team of <b>26 players</b> goes to mini-golf at <b>$13</b> a player. Round each factor. The cost is about ____ dollars.',
       'A soccer team of <b>26 players</b> buys team socks at <b>$13</b> a pair. Round each factor. The cost is about ____ dollars.')
assert f.get(p + '.answers') == ['300', '300 dollars'] and f.get('slides[10].sets[1][4].answers')[0] == '338' and 26 * 13 == 338
# homeschooled: not a school picnic in Mom's note
f.rep('slides[10].sets[0][7].q', 'I need 22 packs for the school picnic.', 'I need 22 packs for the neighborhood picnic.')
assert 'mini-golf' not in f.get('slides[5].items[2].q')
f.save()

# ---------------- Lesson 36 ----------------
f = F(36)
# one rubric scale for all three Make it lessons (as in Lesson 33)
f.rep('teacher.notes', 'One-minute rubric for Page 2: The Saturday Outing (score each line 0, 1 or 2 and write the score on a sticky note inside the folder).<br>',
      'One-minute rubric for Page 2: The Saturday Outing (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log):<br>')
f.rep('teacher.notes', 'and she can answer “How do you know $186 is right?”<br>Bailey takes Show',
      'and she can answer “How do you know $186 is right?”<br>Tell her one strong thing and one thing to fix; if a line scores 0 or 1, fix it in the first minutes of Lesson 37.<br>Bailey takes Show')
f.rep('teach.slides[16].notes.do', 'and tell her one thing that was strong.', 'and tell her one thing that was strong and one thing to fix.')
# 33 players is more than the mini-golf course holds (25, Lesson 35 flyer)
p = 'slides[9].sets[2][6]'
f.setv(p + '.q', 'What if <b>33 players</b> came to mini-golf at <b>$13</b> a player? Round each factor. The cost is about ____ dollars.',
       'What if <b>23 players</b> came to mini-golf at <b>$13</b> a player? Round each factor. The cost is about ____ dollars.')
f.setv(p + '.answers', ['300', '300 dollars'], ['200', '200 dollars'])
f.setv(p + '.why', '33 rounds to 30 and 13 rounds to 10. 30 × 10 = 300.', '23 rounds to 20 and 13 rounds to 10. 20 × 10 = 200.')
f.setv(p + '.hint', '30 × 10', '20 × 10')
f.save()
