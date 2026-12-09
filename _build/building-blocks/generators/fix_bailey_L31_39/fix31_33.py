"""Second-review fixes for Bailey Lessons 31-33. Run once: python3 fix31_33.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F
BOOK = 'Her chapter book. In December she was reading <i>How to Train Your Dragon, Book 2: How to Be a Pirate</i> by Cressida Cowell; ask what she is reading now.'

# ---------------- Lesson 31 ----------------
f = F(31)
# The menu is on the screen, not on paper: no parent prints anything for the project.
f.lit('(Mom printed it for your project folder)', '(from the Rosa\'s Kitchen website)', 6)
# The book title stays in the Book Talk teacher note only (as in Lessons 34-39).
f.setv('teacher.materials[5]', BOOK, 'Her chapter book')
assert str(f.d).count('How to Train Your Dragon') == 1
f.save()

# ---------------- Lesson 32 ----------------
f = F(32)
f.setv('teacher.materials[4]', BOOK, 'Her chapter book')
assert str(f.d).count('How to Train Your Dragon') == 1
# Grandpa brings 576 old photos, but the fixed facts still charge for prints (8 packs, $96):
# the album is filled with prints of the photos she picks, and Grandpa keeps his old photos.
f.lit('you can pick your favorites for the album', 'you can pick your favorites to print for the album', 8)
f.rep('teacher.notes', "Grandma's cookies and Grandpa's photo boxes are gifts, so they add no cost to the budget.",
      "Grandma's cookies and Grandpa's photo boxes are gifts, so they add no cost to the budget. The album still needs the prints from her planning facts ($12 for a pack of 50): she prints the photos she picks, and Grandpa keeps his old photos.")
# Packet: one of Grandpa's boxes holds 48 photos (Class slide 14), so 648 camping photos cannot be "in the box".
f.setv('packet.pages[1][0].directions',
       "<b>A note in Grandpa's photo box:</b> (1) Grandma and I went camping every summer for 27 years. (2) Because film cost a lot, we took only 24 photos each summer. (3) When you open the box, look for the bear!",
       "<b>A note from Grandpa:</b> (1) Grandma and I went camping every summer for 27 years. (2) Because film cost a lot, we took only 24 photos each summer. (3) When you look through my boxes, look for the bear!")
f.setv('packet.pages[1][0].items[0].text', '7. How many camping photos are in the box? Show your two rows.',
       '7. How many camping photos did Grandma and Grandpa take in all? Show your two rows.')
assert f.get('teacher.packet_key[6].answer').startswith('648 photos. 27 × 24') and 27 * 24 == 648
assert f.get('teacher.packet_key[7].answer') == 'Because film cost a lot, we took only 24 photos each summer.'
# She is homeschooled: a fair, not a school fair, in a note from Mom.
f.rep('practice.questions[8].q', 'The school fair sold 32 trays', 'The county fair sold 32 trays')
assert f.get('practice.questions[8].a') == 0 and 32 * 45 == 1440
f.save()

# ---------------- Lesson 33 ----------------
f = F(33)
f.setv('teacher.materials[5]', BOOK, 'Her chapter book')
assert str(f.d).count('How to Train Your Dragon') == 1
f.lit('(Mom found it online and printed it for your folder)', '(Mom found it online)', 6)
# The mini-golf flyer (Lesson 35) gives room for 25 players at most; keep every mini-golf group at 25 or fewer.
p = 'slides[9].sets[1][6]'
f.setv(p + '.q', 'What if <b>35 players</b> went to mini-golf? At <b>$13 a player</b>, how many dollars would that cost? ____',
       'What if <b>22 players</b> went to mini-golf? At <b>$13 a player</b>, how many dollars would that cost? ____')
f.setv(p + '.answers', ['455', '455 dollars'], ['286', '286 dollars'])
f.setv(p + '.why', 'Ones row: 5 × 13 = 65. Tens row: 30 × 13 = 390. Add: 65 + 390 = <b>455</b>.',
       'Ones row: 2 × 13 = 26. Tens row: 20 × 13 = 260. Add: 26 + 260 = <b>286</b>.')
f.setv(p + '.no', '$13 for each of 35 players: 13 × 35 in two rows.', '$13 for each of 22 players: 13 × 22 in two rows.')
assert 13 * 22 == 286 and 2 * 13 == 26 and 20 * 13 == 260
f.save()
