"""Second-review fixes for Bristol Lessons 34-36. Run once: python3 fix34_36.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 34 ----------------
f = F(34)
# the treat bag is "Good Dog Treats" in Lessons 32 and 38; one name everywhere
f.rep('teach.slides[14].visual.text', 'Paws and Tails Dog Treats<br>', 'Good Dog Treats<br>')
f.save()

# ---------------- Lesson 35 ----------------
f = F(35)
# Reading Foundations: Vowel Team Sentences is already assigned on the Lesson 32 list; remove the second assignment
assert f.get('also[0].url').endswith('KCE_RF_U6L7_TeamSentences.html') and len(f.get('also')) == 1
f.put('also', [])
t = f.get('tasks'); assert len(t) == 6 and 'KCE_RF_U6L7_TeamSentences.html' in t[4]
f.put('tasks', t[:4] + t[5:])
f.rep('teacher.notes', 'this Packet and Reading Foundations: Vowel Team Sentences are on Wednesday.',
      'this Packet is on Wednesday. No linked reading lesson is on this list: Reading Foundations: Vowel Team Sentences was assigned with Lesson 32, and ee / ea was on Sunday\'s list.')
assert 'TeamSentences' not in str(f.d) and 'Vowel Team Sentences are' not in str(f.d)
# a word she cannot sound out in a problem she reads alone
f.rep('slides[4].items[3].q', 'She puts <b>5</b> on each bracelet. How many bracelets can she make?', 'She puts <b>5</b> on each string. How many strings can she make?')
# this recall item was word for word the Lesson 32 recall item; new numbers
p = 'slides[9].items[1]'
f.setv(p+'.choices', ['3,508 &gt; 3,580', '3,508 &lt; 3,580', '3,508 = 3,580'], ['4,716 &gt; 4,761', '4,716 &lt; 4,761', '4,716 = 4,761'])
f.setv(p+'.why', 'The thousands and hundreds match. Tens: 0 is less than 8. So 3,508 is less than 3,580.',
       'The thousands and hundreds match. Tens: 1 is less than 6. So 4,716 is less than 4,761.')
f.setv(p+'.no[0]', 'Look at the tens: 0 is less than 8.', 'Look at the tens: 1 is less than 6.')
assert f.get(p+'.a') == 1 and 4716 < 4761
# Lesson 37 teaches "no comma before because"; keep the sentence starters she sees in step with that
f.setv('teach.slides[7].starters[0]', 'You are right, because …', 'You are right because …')
f.setv('teach.slides[7].starters[1]', 'No! It is …, because …', 'No! It is … because …')
f.save()

# ---------------- Lesson 36 ----------------
f = F(36)
f.rep('teacher.notes', 'Wednesday is the Lesson 35 Packet and Reading Foundations: Vowel Team Sentences, already on Monday\'s list.',
      'Wednesday is the Lesson 35 Packet, already on Monday\'s list.')
f.setv('slides[2].starters[2]', '… eats more, because …', '… eats more because …')
# long or hard words in things she reads alone
f.rep('slides[9].items[0].q', 'Mom puts <b>15</b> strawberries on', 'Mom puts <b>15</b> plums on')
p = 'slides[10].sets[2][6]'
f.setv(p+'.choices', ['Kate has a soft, clean towel.', 'Kate has a soft clean, towel.', 'Kate has a towel soft, clean.'],
       ['Kate has a soft, clean rug.', 'Kate has a soft clean, rug.', 'Kate has a rug soft, clean.'])
f.setv(p+'.why', '<b>Kate has a soft, clean towel.</b> The two describing words come before <b>towel</b>, with a comma between them.',
       '<b>Kate has a soft, clean rug.</b> The two describing words come before <b>rug</b>, with a comma between them.')
f.save()
