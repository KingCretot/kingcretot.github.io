import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from L08_teach import *

KITCHEN = P("<span style=\"font-size:15px;color:#5b6578\">Another village poem</span><br><b>The Kitchen Fire</b><br>The kitchen fire is a sleepy cat<br>that purrs beside the cooking mat.<br>The soup pot bubbles, pops and sings,<br>and steam floats up on silver wings.<br><br>I'm so hungry I could eat the moon!<br>Mama laughs and hands me a spoon.")
SOCCER = P("<span style=\"font-size:15px;color:#5b6578\">Practice poem</span><br><b>Soccer in the Plaza</b><br>The ball is a comet, white and fast,<br>that streaks across the square.<br>My little brother runs like the wind,<br>with dust clouds in his hair.<br><br>The old church bell begins to scold<br>and calls us home to eat.<br>We played a hundred years today<br>on tired, happy feet.")
SHEAR = P("<span style=\"font-size:15px;color:#5b6578\">Practice poem</span><br><b>Shearing Day</b><br>The clippers buzz like angry bees<br>around the alpaca's side.<br>Her wool falls down in snowy heaps,<br>a soft and creamy tide.<br><br>She shakes her head and stamps her feet<br>and trots off with a sigh.<br>Now she is as light as air<br>beneath the wide blue sky.")
RAIN = P("<span style=\"font-size:15px;color:#5b6578\">Practice poem</span><br><b>Rain on the Terraces</b><br>The clouds are gray wool, thick and low,<br>that hides the mountain's face.<br>The rain comes tiptoeing down the steps<br>of every planting place.<br><br>The thirsty corn lifts up its leaves<br>and drinks until it's tall.<br>I'd stand out here a million days<br>to watch the bright drops fall.")
CONDOR = P("<span style=\"font-size:15px;color:#5b6578\">Practice poem</span><br><b>The Condor</b><br>The condor is a kite without a string<br>that floats above us, wing to wing.<br>It circles like a slow, dark clock<br>and lands as soft as snow on rock.")

slides = [
 {"type": "hello", "title": "Market Day in the Andes: On Your Own", "text": "In class you multiplied whole numbers, fractions and mixed numbers, and you read poems full of figurative language. Now you do it on your own. Keep paper and a pencil next to you. Work every problem on paper first.", "visual": EM("🦙🥔🧶📝")},
 {"type": "talk", "kick": "Say it", "title": "Explain it out loud", "text": "Say these to a grown-up, or say them out loud to yourself.",
  "prompts": ["Why is 5 × 3/4 less than 5?", "How do you multiply 2/3 × 5/6? What do you do after you multiply?", "What are the four steps for 5 × 2 1/3?", "How is a simile different from a metaphor?"],
  "starters": ["It is less than 5 because …", "I multiply the … and the … Then I …", "Change, … , … , …", "A simile uses … but a metaphor …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Review your words", "text": "Say the meaning out loud first. Then flip the card to check yourself.", "words": MATH_WORDS + READ_WORDS},
 {"type": "learn", "kick": "Remember", "title": "Change · Multiply · Simplify · Mixed number", "text": "<b>2/3 × 2 2/5</b>, one step at a time",
  "visual": BT("2/3 × 12/5 = 24/15 = 8/5 = 1 3/5", "Change · Multiply · Simplify · Mixed number"),
  "steps": [
   {"text": "<b>1. Change.</b> 2 2/5 = 2 × 5 + 2 = 12 fifths = <b>12/5</b>."},
   {"text": "<b>2. Multiply.</b> Top × top: 2 × 12 = 24. Bottom × bottom: 3 × 5 = 15. <b>24/15</b>."},
   {"text": "<b>3. Simplify.</b> The GCF of 24 and 15 is 3. 24 ÷ 3 = 8 and 15 ÷ 3 = 5. <b>8/5</b>."},
   {"text": "<b>4. Mixed number.</b> 8 ÷ 5 = 1 R3. <b>" + V(Fr(2, 3) * Fr(12, 5), "1 3/5") + "</b>."},
   {"text": "<b>A whole number times a fraction:</b> 8 × 3/10 = 24/10. Simplify: 12/5. Mixed number: <b>" + V(8 * Fr(3, 10), "2 2/5") + "</b>. The denominator stays until you simplify."},
  ],
  "tip": "No mixed number in the problem? Skip Change and start at Multiply."},
 {"type": "tap", "kick": "Try it", "title": "Whole number × fraction", "text": "Multiply · Simplify · Mixed number.",
  "items": [
   F("<b>4 × 2/9 = ____</b>", [V(4 * Fr(2, 9), "8/9")], "4 × 2 = 8, and the pieces are still ninths. <b>8/9</b>", NO_WF, "4 × 2 = 8. Keep the 9.", PH_F),
   F("<b>9 × 3/4 = ____</b> Type a mixed number.", mx(V(9 * Fr(3, 4), "6 3/4")), "9 × 3 = 27, so 27/4. 27 ÷ 4 = 6 R3. <b>6 3/4</b>", NO_WF, "9 × 3 = 27, so start with 27/4.", PH_M),
   M("<b>10 × 5/8 = ?</b> Choose the answer in simplest form.", ["6 2/8", "5 5/8", "50/80", V(10 * Fr(5, 8), "6 1/4")], 3, "10 × 5 = 50, so 50/8. Simplify with the GCF, 2: 25/4. 25 ÷ 4 = 6 R1. <b>6 1/4</b>",
     ["6 2/8 is the right amount, but 2/8 is not in simplest form. 2/8 = 1/4.", "That adds 5 to 5/8. Multiply 10 × 5 for the numerator.", "That multiplies the top AND the bottom by 10. 50/80 is just 5/8 again.", None]),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Fraction × fraction", "text": "Top × top, bottom × bottom. Then simplify.",
  "items": [
   F("<b>2/3 × 2/7 = ____</b>", [V(Fr(2, 3) * Fr(2, 7), "4/21")], "2 × 2 = 4 and 3 × 7 = 21. <b>4/21</b>", NO_FF, "3 × 7 = 21.", PH_F),
   F("<b>5/6 × 3/5 = ____</b> Type it in simplest form.", [V(Fr(5, 6) * Fr(3, 5), "1/2")], "5 × 3 = 15 and 6 × 5 = 30, so 15/30. The GCF of 15 and 30 is 15. <b>1/2</b>", NO_FF, "5 × 3 = 15 and 6 × 5 = 30.", PH_F),
   M("The blue columns show <b>2/5</b>. The red rows show <b>1/2</b>. What fraction of the whole rectangle is shaded BOTH ways (gold)?", ["2/10", "3/7", "2/7", "1/10"], 0, "2 of the 10 small parts are gold: <b>2/10</b>. The shortcut agrees: 1 × 2 = 2 and 2 × 5 = 10. (In simplest form, 2/10 = " + V(Fr(1, 2) * Fr(2, 5), "1/5") + ".)",
     [None, "That adds the tops and adds the bottoms. Count the gold parts out of all the small parts.", "The top is right, but the bottoms were added. There are 2 × 5 = 10 small parts.", "Count again: 2 parts are shaded both ways, not 1."],
     visual=area_svg(2, 1, 5, 2, "How much is gold?", "blue columns: 2/5", "red rows: 1/2")),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Multiply mixed numbers", "text": "Change · Multiply · Simplify · Mixed number.",
  "items": [
   F("<b>4 × 1 3/8 = ____</b> Type a mixed number in simplest form.", mx(V(4 * Fr(11, 8), "5 1/2")), "Change: 1 3/8 = 11/8. Multiply: 4 × 11/8 = 44/8. Simplify with the GCF, 4: 11/2. Mixed number: <b>5 1/2</b>.", NO_MX, "1 3/8 = 11/8.", PH_M),
   F("<b>2/5 × 3 3/4 = ____</b> Type a mixed number in simplest form.", mx(V(Fr(2, 5) * Fr(15, 4), "1 1/2")), "Change: 3 3/4 = 15/4. Multiply: 2/5 × 15/4 = 30/20. Simplify with the GCF, 10: 3/2. Mixed number: <b>1 1/2</b>.", NO_MX, "3 3/4 = 15/4.", PH_M),
   M("Three bags of corn sit on the market scale. Each bag weighs <b>3 1/2 kilograms</b>. What does the scale show?", ["9 1/2 kilograms", "6 1/2 kilograms", V(3 * Fr(7, 2), "10 1/2") + " kilograms", "10 kilograms"], 2, "Change: 3 1/2 = 7/2. Multiply: 3 × 7/2 = 21/2. 21 ÷ 2 = 10 R1. <b>10 1/2 kilograms</b>",
     ["That multiplies only the 3. The 1/2 gets multiplied by 3 too.", "That adds 3 + 3 1/2. Three bags means multiply.", None, "Close. 3 × 1/2 is 1 1/2, not 1. 9 + 1 1/2 = 10 1/2."]),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Two-step jobs", "text": "Underline what the question asks for.",
  "items": [
   F("Rosa has <b>5 kilograms</b> of yarn. Each blanket uses <b>3/4 kilogram</b>. She weaves <b>4 blankets</b>. How many kilograms of yarn are <b>left</b>?", un(V(5 - 4 * Fr(3, 4), "2"), ["kg"]), "Step 1: 4 × 3/4 = 12/4 = 3 kilograms used. Step 2: 5 − 3 = <b>2 kilograms</b> left.", "Two steps. Multiply to find the yarn she uses. Then subtract that from 5.", "4 × 3/4 = 12/4 = 3.", PH_N),
   F("<b>2/3</b> of a terrace is quinoa. The family harvests <b>3/4</b> of the quinoa part. What fraction of the WHOLE terrace is quinoa that is <b>not harvested</b> yet? Type it in simplest form.", [V(Fr(2, 3) - Fr(3, 4) * Fr(2, 3), "1/6")], "Step 1: harvested = 3/4 × 2/3 = 6/12 = 1/2 of the terrace. Step 2: 2/3 − 1/2 = 4/6 − 3/6 = <b>1/6</b> of the terrace.", "Two steps. Multiply to find the part that IS harvested. Then subtract that from 2/3.", "3/4 × 2/3 = 6/12 = 1/2.", PH_F),
   F("A cook buys <b>6 bags</b> of quinoa. Each bag weighs <b>1 1/4 kilograms</b>. She cooks <b>2/5</b> of all the quinoa she bought. How many kilograms does she cook?", un(V(Fr(2, 5) * 6 * Fr(5, 4), "3"), ["kg"]), "Step 1: 6 × 1 1/4 = 6 × 5/4 = 30/4 = 7 1/2 kilograms bought. Step 2: 2/5 × 7 1/2 = 2/5 × 15/2 = 30/10 = <b>3 kilograms</b>.", "Two steps. First find how much she buys (6 × 1 1/4). Then find 2/5 of that.", "6 × 5/4 = 30/4 = 15/2.", PH_N),
  ]},
 {"type": "tap", "kick": "Read", "title": "The Kitchen Fire", "text": "Read the poem out loud. Then answer.", "visual": KITCHEN,
  "items": [
   M("Read this line: <b>“The kitchen fire is a sleepy cat.”</b> Which tool does the poet use?", ["Simile", "Hyperbole", "Imagery only", "Metaphor"], 3, "The line says the fire IS a cat, with no like or as. That is a <b>metaphor</b>. It means the fire is low, warm and softly crackling.",
     ["A simile needs like or as. This line has neither.", "A low fire is not a huge exaggeration.", "It does help you picture the fire, but it also compares the fire to a cat. Name the comparison.", None]),
   F("Which word in the first stanza rhymes with <b>sings</b>? Type it.", ["wings"], "<b>sings</b> and <b>wings</b> end with the same sound. Every two lines in a row rhyme in this poem: cat/mat, sings/wings, moon/spoon.", "Look at the last word of the next line.", "It is the last word of line 4."),
   M("What does <b>“I'm so hungry I could eat the moon!”</b> really mean?", ["The speaker is very hungry.", "The speaker plans to eat the moon.", "The moon is made of soup.", "The speaker is not hungry at all."], 0, "It is <b>hyperbole</b>, a huge exaggeration. Nobody can eat the moon. The speaker is just very, very hungry.",
     [None, "That is the literal meaning. Hyperbole is not meant to be believed.", "Nothing in the poem says that. The line exaggerates how hungry the speaker is.", "The exaggeration shows MORE hunger, not less."]),
  ]},
 {"type": "tap", "kick": "Try it", "title": "What does it really mean?", "text": "Name it. Find the two things. Say it plainly.",
  "items": [
   M("After carrying water up the hill, Killa says, <b>“My legs are noodles.”</b> What does she really mean?", ["She ate noodles for lunch.", "Her legs feel weak and wobbly.", "Her legs are very long and thin.", "She wants to run up the hill again."], 1, "It is a metaphor. Cooked noodles are soft and floppy, so she means her legs feel <b>weak and wobbly</b> after the climb.",
     ["The line is about how her legs feel, not about food.", None, "She just carried water uphill. The comparison tells how tired her legs are.", "Noodle legs are tired legs. She is worn out."]),
   F("<b>“The moon followed us home and waited by the door.”</b> The moon acts like a person. Which tool is this? Type its name.", ["personification"], "The moon is given human actions (following and waiting). That is <b>personification</b>.", "Which tool gives a thing human actions?", "It starts with p-e-r-s."),
   M("Which sentence is a <b>simile</b>?", ["The drum was thunder in the plaza.", "The drum boomed like thunder in the plaza.", "The drum shouted at the dancers.", "The drum was the loudest thing in the universe!"], 1, "<b>“The drum boomed like thunder”</b> compares the drum to thunder with the word like.",
     ["It says the drum WAS thunder, with no like or as. That is a metaphor.", None, "A drum cannot shout. That is personification.", "That is a huge exaggeration: hyperbole."]),
  ]},
 {"type": "tap", "kick": "Word Power", "title": "Use your words", "text": "Type the word from memory.",
  "items": [
   F("A rectangle cut into rows and columns that shows a fraction times a fraction is an ________ model.", ["area", "area model"], "It is an <b>area</b> model.", "It is the same word you use for the space inside a rectangle.", "It starts with a-r."),
   F("0, 4 and 19 have no fraction part. Each one is a ________ number.", ["whole", "whole number"], "Each one is a <b>whole</b> number.", "It is not a part. It is the opposite of a part.", "It starts with w-h."),
   F("“I could sleep for a hundred years!” is a huge exaggeration. That tool is called ________.", ["hyperbole"], "It is <b>hyperbole</b>.", "It starts like the word hyper.", "It starts with h-y-p."),
   F("Words that help you see, hear, smell, taste or feel what is described are called ________.", ["imagery"], "They are <b>imagery</b>.", "Think of the word image, a picture.", "It starts with i-m-a."),
  ]},
 {"type": "recall", "kick": "Remember", "title": "Lessons 6 and 7", "text": "Keep these skills sharp.",
  "items": [
   F("Lesson 7: simplify in one step with the GCF. <b>36/84 = ____</b>", [V(Fr(36, 84), "3/7")], "The GCF of 36 and 84 is 12 (12 × 3 = 36 and 12 × 7 = 84). 36 ÷ 12 = 3 and 84 ÷ 12 = 7. <b>3/7</b>", "Find the greatest common factor of 36 and 84. Divide both by it.", "The GCF is 12.", PH_F),
   F("Lesson 7: change it to a mixed number. <b>47/6 = ____</b>", mx(V(Fr(47, 6), "7 5/6")), "47 ÷ 6 = 7 R5. <b>7 5/6</b>", "Divide the numerator by the denominator. The remainder goes over the same denominator.", "47 ÷ 6 = 7 R5.", PH_M),
   F("Lesson 6: the least common multiple (LCM) of <b>6 and 14</b> is ____.", ["42"], "Skip-count by the bigger number: 14, 28, <b>42</b>. 14 and 28 are not multiples of 6, but 42 is (6 × 7 = 42). The LCM is <b>42</b>.", "Skip-count by 14 and stop at the first number 6 also goes into.", "It is between 40 and 50.", PH_N),
  ]},
]
assert 42 % 6 == 0 and 42 % 14 == 0 and 14 % 6 and 28 % 6

def cset(m1, m2, m3, m4, m5, m6, r1, r2, r3, r4): return [m1, m2, m3, m4, m5, m6, r1, r2, r3, r4]
NO_YARN = "Two steps. Multiply to find the yarn she uses. Then subtract that from what she started with."
set1 = cset(
 F("<b>8 × 2/3 = ____</b> Type a mixed number.", mx(V(8 * Fr(2, 3), "5 1/3")), "8 × 2 = 16, so 16/3. 16 ÷ 3 = 5 R1. <b>5 1/3</b>", NO_WF, "8 × 2 = 16, so start with 16/3.", PH_M),
 F("<b>3/8 × 4/7 = ____</b> Type it in simplest form.", [V(Fr(3, 8) * Fr(4, 7), "3/14")], "3 × 4 = 12 and 8 × 7 = 56, so 12/56. The GCF of 12 and 56 is 4. <b>3/14</b>", NO_FF, "3 × 4 = 12 and 8 × 7 = 56.", PH_F),
 M("Which product is <b>less than 12</b>?", ["12 × 1 1/6", "12 × 5/6", "12 × 1", "12 × 3/2"], 1, "5/6 is less than 1, so 12 × 5/6 is only part of 12: <b>12 × 5/6 = " + V(12 * Fr(5, 6), "10") + "</b>.",
   ["1 1/6 is more than 1, so the product is more than 12 (it is 14).", None, "12 × 1 is exactly 12, not less.", "3/2 is more than 1, so the product is more than 12 (it is 18)."]),
 F("At the market, a woman buys <b>5 bags</b> of potatoes. Each bag weighs <b>2 1/4 kilograms</b>. How many kilograms of potatoes does she buy? Type a mixed number.", mx(V(5 * Fr(9, 4), "11 1/4"), ["kg", "kilograms"]), "Change: 2 1/4 = 9/4. Multiply: 5 × 9/4 = 45/4. 45 ÷ 4 = 11 R1. <b>11 1/4 kilograms</b>", NO_MX, "2 1/4 = 9/4.", PH_M),
 F("<b>2/3 × 4 1/2 = ____</b>", [V(Fr(2, 3) * Fr(9, 2), "3")], "Change: 4 1/2 = 9/2. Multiply: 2/3 × 9/2 = 18/6. Simplify: 18 ÷ 6 = <b>3</b>.", NO_MX, "4 1/2 = 9/2.", PH_N),
 F("Rosa has <b>3 kilograms</b> of yarn. Each scarf uses <b>3/10 kilogram</b>. She weaves <b>4 scarves</b>. How many kilograms of yarn are <b>left</b>? Type a mixed number in simplest form.", mx(V(3 - 4 * Fr(3, 10), "1 4/5"), ["kg", "kilograms"]), "Step 1: 4 × 3/10 = 12/10 = 1 2/10 = 1 1/5 kilograms used. Step 2: 3 − 1 1/5 = 2 5/5 − 1 1/5 = <b>1 4/5 kilograms</b> left.", NO_YARN, "4 × 3/10 = 12/10 = 1 1/5.", PH_M),
 M("Read this line: <b>“The old church bell begins to scold.”</b> Which tool does the poet use?", ["Simile", "Hyperbole", "Personification", "Metaphor"], 2, "A bell cannot scold. Scolding is something people do, so this is <b>personification</b>. It means the bell rings loudly to call the children home.",
   ["There is no like or as.", "A ringing bell is not a huge exaggeration.", None, "The line does not say the bell IS something else. It gives the bell a human action."], visual=SOCCER),
 M("What does <b>“We played a hundred years today”</b> really mean?", ["They played for a very long time.", "They are one hundred years old.", "They played for exactly one hundred days.", "They did not get to play at all."], 0, "It is hyperbole. Nobody can play for a hundred years in one day. It means they played for <b>a very long time</b>.",
   [None, "The line is about how long the game felt, not how old they are.", "That takes the number too seriously. Hyperbole is not exact.", "Tired, happy feet show they played a lot."], visual=SOCCER),
 M("Which lines rhyme in each stanza of “Soccer in the Plaza”?", ["The 1st and 2nd lines", "The 1st and 3rd lines", "None of the lines rhyme", "The 2nd and 4th lines"], 3, "square/hair and eat/feet: the <b>2nd and 4th lines</b> rhyme in each stanza. The rhyme scheme is ABCB.",
   ["fast and square do not end with the same sound.", "fast and wind do not rhyme, and scold and today do not rhyme.", "Listen to square and hair, and to eat and feet.", None], visual=SOCCER),
 F("“Soccer in the Plaza” has two groups of four lines. Each group of lines in a poem is called a ________.", ["stanza", "a stanza"], "Each group of lines is a <b>stanza</b>.", "It is like a paragraph in a story.", "It starts with s-t-a."),
)
set2 = cset(
 F("<b>7 × 2/5 = ____</b> Type a mixed number.", mx(V(7 * Fr(2, 5), "2 4/5")), "7 × 2 = 14, so 14/5. 14 ÷ 5 = 2 R4. <b>2 4/5</b>", NO_WF, "7 × 2 = 14, so start with 14/5.", PH_M),
 F("<b>4/9 × 3/10 = ____</b> Type it in simplest form.", [V(Fr(4, 9) * Fr(3, 10), "2/15")], "4 × 3 = 12 and 9 × 10 = 90, so 12/90. The GCF of 12 and 90 is 6. <b>2/15</b>", NO_FF, "4 × 3 = 12 and 9 × 10 = 90.", PH_F),
 M("Which statement about <b>3/5 × 7/8</b> is true?", ["It is greater than 7/8, because multiplying makes numbers bigger.", "It is equal to 7/8.", "It is less than 7/8, because it is only part of 7/8.", "It is greater than 1."], 2, "3/5 × 7/8 means 3/5 OF 7/8, which is only part of it. The product, " + V(Fr(3, 5) * Fr(7, 8), "21/40") + ", is <b>less than 7/8</b>.",
   ["Multiplying by a fraction less than 1 makes a number smaller.", "It would equal 7/8 only if you multiplied by 1.", None, "Both fractions are less than 1, so the product is less than 1 too."]),
 F("Killa's uncle sells <b>4 baskets</b> of corn. Each basket weighs <b>3 2/5 kilograms</b>. How many kilograms of corn does he sell? Type a mixed number.", mx(V(4 * Fr(17, 5), "13 3/5"), ["kg", "kilograms"]), "Change: 3 2/5 = 17/5. Multiply: 4 × 17/5 = 68/5. 68 ÷ 5 = 13 R3. <b>13 3/5 kilograms</b>", NO_MX, "3 2/5 = 17/5.", PH_M),
 F("<b>3/5 × 3 1/3 = ____</b>", [V(Fr(3, 5) * Fr(10, 3), "2")], "Change: 3 1/3 = 10/3. Multiply: 3/5 × 10/3 = 30/15. Simplify: 30 ÷ 15 = <b>2</b>.", NO_MX, "3 1/3 = 10/3.", PH_N),
 F("Rosa has <b>2 kilograms</b> of yarn. Each pair of mittens uses <b>3/8 kilogram</b>. She knits <b>3 pairs</b>. How many kilograms of yarn are <b>left</b>? Type it in simplest form.", [V(2 - 3 * Fr(3, 8), "7/8"), "7/8 kg", "7/8 kilogram", "7/8 kilograms"], "Step 1: 3 × 3/8 = 9/8 = 1 1/8 kilograms used. Step 2: 2 − 1 1/8 = 1 8/8 − 1 1/8 = <b>7/8 kilogram</b> left.", NO_YARN, "3 × 3/8 = 9/8 = 1 1/8.", PH_F),
 M("Read this line: <b>“The clippers buzz like angry bees.”</b> Which tool does the poet use?", ["Simile", "Metaphor", "Hyperbole", "Rhyme scheme"], 0, "It compares the sound of the clippers to bees with the word <b>like</b>. That is a <b>simile</b>.",
   [None, "A metaphor would say the clippers ARE bees. This line uses like.", "Buzzing clippers are not a huge exaggeration.", "A rhyme scheme is the pattern of rhymes at the ends of lines."], visual=SHEAR),
 M("What does <b>“Now she is as light as air”</b> really mean?", ["The alpaca can float in the sky.", "The alpaca feels much lighter without her heavy wool.", "The alpaca is the color of the sky.", "The alpaca is afraid of the clippers."], 1, "It is a simile. Her thick wool has just been cut off, so she <b>feels much lighter</b>.",
   ["That is the literal meaning. A simile does not mean exactly what it says.", None, "Light here is about weight, not color.", "The line comes after the shearing is over. It tells how she feels now."], visual=SHEAR),
 M("How many stanzas does “Shearing Day” have, and how many lines are in each one?", ["1 stanza with 8 lines", "4 stanzas with 2 lines in each", "2 stanzas with 4 lines in each", "8 stanzas with 1 line in each"], 2, "A blank space separates the two groups of lines. There are <b>2 stanzas with 4 lines in each</b>.",
   ["The blank space in the middle splits the poem into two groups.", "Count the lines before the blank space: there are 4.", None, "A stanza is a GROUP of lines, not one line."], visual=SHEAR),
 F("“Like angry bees” and “as light as air” both compare two things with like or as. Each one is a ________.", ["simile", "a simile"], "Each one is a <b>simile</b>.", "The clue is like or as.", "It starts with s-i-m."),
)
set3 = cset(
 F("<b>9 × 3/7 = ____</b> Type a mixed number.", mx(V(9 * Fr(3, 7), "3 6/7")), "9 × 3 = 27, so 27/7. 27 ÷ 7 = 3 R6. <b>3 6/7</b>", NO_WF, "9 × 3 = 27, so start with 27/7.", PH_M),
 F("<b>5/8 × 2/15 = ____</b> Type it in simplest form.", [V(Fr(5, 8) * Fr(2, 15), "1/12")], "5 × 2 = 10 and 8 × 15 = 120, so 10/120. The GCF of 10 and 120 is 10. <b>1/12</b>", NO_FF, "5 × 2 = 10 and 8 × 15 = 120.", PH_F),
 M("Which product is <b>greater than 9</b>?", ["9 × 1 1/3", "9 × 7/8", "9 × 2/3", "9 × 1"], 0, "1 1/3 is more than 1, so 9 × 1 1/3 is more than 9: <b>9 × 4/3 = " + V(9 * Fr(4, 3), "12") + "</b>.",
   [None, "7/8 is less than 1, so the product is less than 9.", "2/3 is less than 1, so the product is less than 9 (it is 6).", "9 × 1 is exactly 9, not greater."]),
 F("The family stacks <b>4 bags</b> of quinoa on the cart. Each bag weighs <b>2 5/6 kilograms</b>. How heavy is the load, in kilograms? Type a mixed number in simplest form.", mx(V(4 * Fr(17, 6), "11 1/3"), ["kg", "kilograms"]), "Change: 2 5/6 = 17/6. Multiply: 4 × 17/6 = 68/6. Simplify with the GCF, 2: 34/3. 34 ÷ 3 = 11 R1. <b>11 1/3 kilograms</b>", NO_MX, "2 5/6 = 17/6.", PH_M),
 F("<b>5/6 × 2 2/5 = ____</b>", [V(Fr(5, 6) * Fr(12, 5), "2")], "Change: 2 2/5 = 12/5. Multiply: 5/6 × 12/5 = 60/30. Simplify: 60 ÷ 30 = <b>2</b>.", NO_MX, "2 2/5 = 12/5.", PH_N),
 F("Rosa has <b>4 kilograms</b> of yarn. Each poncho uses <b>5/6 kilogram</b>. She weaves <b>3 ponchos</b>. How many kilograms of yarn are <b>left</b>? Type a mixed number in simplest form.", mx(V(4 - 3 * Fr(5, 6), "1 1/2"), ["kg", "kilograms"]), "Step 1: 3 × 5/6 = 15/6 = 5/2 = 2 1/2 kilograms used. Step 2: 4 − 2 1/2 = <b>1 1/2 kilograms</b> left.", NO_YARN, "3 × 5/6 = 15/6 = 2 1/2.", PH_M),
 M("Read this line: <b>“The clouds are gray wool, thick and low.”</b> Which tool does the poet use?", ["Simile", "Metaphor", "Personification", "Hyperbole"], 1, "The line says the clouds ARE gray wool, with no like or as. That is a <b>metaphor</b>. It means the clouds look thick, soft and gray.",
   ["A simile needs like or as. This line has neither.", None, "The clouds are not doing anything a person does in this line.", "Thick gray clouds are not a huge exaggeration."], visual=RAIN),
 M("What does <b>“The rain comes tiptoeing down the steps”</b> really mean?", ["A person named Rain walks down some stairs.", "The rain is loud and wild.", "The rain stops before it reaches the fields.", "A soft, light rain falls on the terraces."], 3, "It is personification. Tiptoeing is quiet and gentle, so it means <b>a soft, light rain falls</b> on the terraces, which look like steps.",
   ["That is the literal meaning. The rain is given a human action.", "Tiptoeing is quiet, not loud.", "The next lines say the corn drinks the rain.", None], visual=RAIN),
 M("Which pair of words rhymes in the SECOND stanza of “Rain on the Terraces”?", ["leaves and days", "leaves and tall", "tall and fall", "days and tall"], 2, "<b>tall</b> and <b>fall</b> end with the same sound. They are the last words of lines 2 and 4 of the stanza.",
   ["leaves and days do not end with the same sound.", "leaves and tall do not end with the same sound.", None, "days and tall do not end with the same sound."], visual=RAIN),
 F("“I'd stand out here a million days” is a huge exaggeration that is not meant to be exactly true. That tool is called ________.", ["hyperbole"], "It is <b>hyperbole</b>.", "It starts like the word hyper.", "It starts with h-y-p."),
)
V(12 * Fr(7, 6), "14"); V(12 * Fr(3, 2), "18"); V(9 * Fr(2, 3), "6")
slides.append({"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]})

practice = {"intro": "Three tries on each one. Only your first try counts. Work every problem on paper first, and check that every answer is in simplest form before you type it.",
 "questions": [
  F("Lesson 7 review. Simplify in one step with the GCF: <b>45/72 = ____</b>", [V(Fr(45, 72), "5/8")], "The GCF of 45 and 72 is 9. 45 ÷ 9 = 5 and 72 ÷ 9 = 8. <b>5/8</b>", "Find the greatest common factor of 45 and 72. Divide both by it.", "The GCF is 9.", PH_F),
  F("Lesson 7 review. Change it to a mixed number: <b>37/8 = ____</b>", mx(V(Fr(37, 8), "4 5/8")), "37 ÷ 8 = 4 R5. <b>4 5/8</b>", "Divide the numerator by the denominator. The remainder goes over the same denominator.", "37 ÷ 8 = 4 R5.", PH_M),
  F("Lesson 6 review. The least common multiple (LCM) of <b>8 and 10</b> is ____.", ["40"], "Skip-count by the bigger number: 10, 20, 30, <b>40</b>. 40 is the first one that 8 goes into (8 × 5 = 40). The LCM is <b>40</b>.", "Skip-count by 10 and stop at the first number 8 also goes into.", "It is between 35 and 45.", PH_N),
  F("<b>5 × 3/8 = ____</b> Type a mixed number.", mx(V(5 * Fr(3, 8), "1 7/8")), "5 × 3 = 15, so 15/8. 15 ÷ 8 = 1 R7. <b>1 7/8</b>", NO_WF, "5 × 3 = 15, so start with 15/8.", PH_M),
  F("<b>4/5 × 3/8 = ____</b> Type it in simplest form.", [V(Fr(4, 5) * Fr(3, 8), "3/10")], "4 × 3 = 12 and 5 × 8 = 40, so 12/40. The GCF of 12 and 40 is 4. <b>3/10</b>", NO_FF, "4 × 3 = 12 and 5 × 8 = 40.", PH_F),
  M("Sami says <b>6 × 5/6</b> must be more than 6, because multiplying makes numbers bigger. Which explanation is correct?", ["He is right. 6 × 5/6 = 30/36.", "He is wrong. 5/6 is less than 1, so 6 groups of 5/6 is less than 6. It is 30/6 = 5.", "He is right. 6 × 5/6 = 11/6.", "He is wrong. The answer is exactly 6."], 1, "5/6 is less than 1 whole, so 6 groups of it make less than 6. 6 × 5 = 30, and 30/6 = <b>" + V(6 * Fr(5, 6), "5") + "</b>.",
    ["30/36 multiplies the bottom too, and it is less than 1. Keep the denominator.", None, "That adds 6 + 5. Multiply the whole number by the numerator.", "It would be exactly 6 only if you multiplied by 1."]),
  F("<b>7 × 1 1/2 = ____</b> Type a mixed number.", mx(V(7 * Fr(3, 2), "10 1/2")), "Change: 1 1/2 = 3/2. Multiply: 7 × 3/2 = 21/2. 21 ÷ 2 = 10 R1. <b>10 1/2</b>", NO_MX, "1 1/2 = 3/2.", PH_M),
  F("<b>3/8 × 2 2/3 = ____</b>", [V(Fr(3, 8) * Fr(8, 3), "1")], "Change: 2 2/3 = 8/3. Multiply: 3/8 × 8/3 = 24/24. Simplify: 24 ÷ 24 = <b>1</b>.", NO_MX, "2 2/3 = 8/3.", PH_N),
  F("Rosa has <b>6 kilograms</b> of yarn. Each rug uses <b>1 1/4 kilograms</b>. She weaves <b>4 rugs</b>. How many kilograms of yarn are <b>left</b>?", un(V(6 - 4 * Fr(5, 4), "1"), ["kg"]), "Step 1: 4 × 1 1/4 = 4 × 5/4 = 20/4 = 5 kilograms used. Step 2: 6 − 5 = <b>1 kilogram</b> left.", "Two steps. Multiply to find the yarn she uses. Then subtract that from 6.", "4 × 5/4 = 20/4 = 5.", PH_N),
  M("Read this line: <b>“The condor is a kite without a string.”</b> Which tool does the poet use?", ["Personification", "Simile", "Hyperbole", "Metaphor"], 3, "The line says the condor IS a kite, with no like or as. That is a <b>metaphor</b>. It means the big bird glides high in the air without flapping.",
    ["The condor is not doing anything a person does in this line.", "A simile needs like or as. This line has neither.", "It is a comparison, not a huge exaggeration.", None], visual=CONDOR),
  F("Look at the last word of each line: string, wing, clock, rock. What is the rhyme scheme of “The Condor”? Type four letters.", ["AABB", "A A B B", "a-a-b-b"], "string = A, wing rhymes with string = A, clock = B, rock rhymes with clock = B. <b>AABB</b>", "Give string the letter A. Does wing rhyme with it? Then give the next new sound the letter B.", "Lines 1 and 2 rhyme. Lines 3 and 4 rhyme.", "Example: ABAB", visual=CONDOR),
  F("<b>“It circles like a slow, dark clock.”</b> Which tool is this? Type its name.", ["simile", "a simile"], "It compares the circling condor to the hands of a clock with the word <b>like</b>. That is a <b>simile</b>.", "Look for like or as.", "It starts with s-i-m.", visual=CONDOR),
 ]}

POEM = "<b>School Walk</b> &nbsp; (1) The morning frost is sugar on the ground. / (2) It crunches, crisp and bright. / (3) My breath puffs out like chimney smoke, / (4) a little cloud of white. // (5) The sleepy sun peeks over the hill / (6) and rubs its golden eyes. / (7) I've walked this path a zillion times / (8) beneath the waking skies."
packet = {"title": TITLE, "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.", "items": [
  {"type": "bank", "words": ["area model", "whole number", "simile", "metaphor", "personification", "stanza"]},
  {"type": "fill", "text": "1. In 6 × 2/3, the 6 is a ____________________.", "lines": 0},
  {"type": "fill", "text": "2. A rectangle cut into rows and columns to multiply two fractions is an ____________________.", "lines": 0},
  {"type": "fill", "text": "3. “The wind is as cold as ice” uses like or as, so it is a ____________________.", "lines": 0},
  {"type": "fill", "text": "4. “The tired old truck groaned up the hill” is ____________________.", "lines": 0},
  {"type": "fill", "text": "5. A group of lines in a poem is a ____________________.", "lines": 0}]},
 {"title": "Part 2: Multiply fractions", "directions": "Multiply · Simplify · Mixed number. Write every answer in simplest form.", "items": [
  {"type": "fill", "text": "6. 4 × 2/9 = ______&nbsp;&nbsp;&nbsp;&nbsp;7. 1/4 × 3/5 = ______&nbsp;&nbsp;&nbsp;&nbsp;8. 2/7 × 2/3 = ______", "lines": 0},
  boxes(["<b>9.</b> Multiply and simplify <b>5/6 × 3/10</b>.<br>Multiply: 5/6 × 3/10 = ______<br>GCF of the two numbers: ______<br>Simplest form: ______", "<b>10.</b> Multiply <b>8 × 5/12</b>.<br>Multiply: 8 × 5/12 = ______<br>Simplify: ______<br>Mixed number: ______"], "2.0"),
  {"type": "choice", "text": "11. Circle the TWO products that are less than 6.", "options": ["6 × 2/3", "6 × 1 1/4", "6 × 5/8", "6 × 1"]},
  {"type": "write", "text": "12. Tika says 2/5 × 3/5 = 6/5 because the denominator stays the same. Explain her mistake and write the correct product.", "lines": 3}]}],
 [{"title": "Part 3: Killa's market day", "directions": "Show your work in each box. Write mixed numbers and fractions in simplest form.", "items": [
  boxes(["<b>13.</b> 4 × 3 1/2<br><br><br>= ________", "<b>14.</b> 3/5 × 3 1/3<br><br><br>= ________", "<b>15.</b> Rosa has 2 kilograms of yarn. Each hat uses 3/10 kilogram. She knits 5 hats. How much yarn is left?<br><br>________ kilogram", "<b>16.</b> A cook buys 6 bags of potatoes. Each bag weighs 1 1/2 kilograms. She uses 2/3 of them. How many kilograms does she use?<br>________ kilograms"], "1.3")]},
 {"title": "Part 4: Read a poem", "directions": "Read the poem. A slash ( / ) shows where a line ends. Two slashes ( // ) show where a new stanza begins.<br>" + POEM, "items": [
  {"type": "fill", "text": "17. Line 1 is a ______________&nbsp;&nbsp;&nbsp;Line 3 is a ______________&nbsp;&nbsp;(simile or metaphor)", "lines": 0},
  {"type": "fill", "text": "18. In stanza 1, which two words rhyme? ____________ and ____________", "lines": 0},
  {"type": "choice", "text": "19. Lines 5 and 6 use …", "options": ["simile", "personification", "hyperbole"]},
  {"type": "write", "text": "20. Write your own 4-line stanza about a place you know well. Use one simile or metaphor. Make lines 2 and 4 rhyme.", "lines": 4}]}]]}
V(4 * Fr(2, 9), "8/9"); V(Fr(1, 4) * Fr(3, 5), "3/20"); V(Fr(2, 7) * Fr(2, 3), "4/21"); V(Fr(5, 6) * Fr(3, 10), "1/4"); V(8 * Fr(5, 12), "3 1/3")
V(6 * Fr(2, 3), "4"); V(6 * Fr(5, 4), "7 1/2"); V(6 * Fr(5, 8), "3 3/4"); V(Fr(2, 5) * Fr(3, 5), "6/25"); V(4 * Fr(7, 2), "14"); V(Fr(3, 5) * Fr(10, 3), "2")
V(2 - 5 * Fr(3, 10), "1/2"); V(6 * Fr(3, 2), "9"); V(Fr(2, 3) * 9, "6")

teacher = {
 "objective": "Math (35 min): after a warm-up on his Lesson 7 misses (equivalent fractions, simplifying with the GCF, improper fractions and mixed numbers), Ethan multiplies a whole number by a fraction as groups of a fraction (5 × 3/4 = 15/4 = 3 3/4) and explains why the denominator stays, multiplies a fraction by a fraction with an area model and the shortcut (2/3 × 5/6 = 10/18 = 5/9) and explains why a part of a part is smaller, simplifies every product with the GCF, multiplies with mixed numbers using the same four named steps (Change · Multiply · Simplify · Mixed number), and solves Pathways-style two-step market problems (how much yarn is LEFT; what fraction of the terrace is NOT picked). Reading (25 min): he names and explains simile, metaphor, personification, hyperbole and imagery with three steps (name it, find the two things, say it plainly), identifies line, stanza, rhyme, rhyme scheme, rhythm and free verse, reads a rhyming poem and a free-verse poem, and types the reading words from memory.",
 "materials": [
  "The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
  "5 paper strips, each about 1 inch wide, cut from one sheet of paper (at 9:38 he folds each into fourths and shades 3 parts)",
  "Grid paper, a blue colored pencil and a red colored pencil (the 6-by-3 area model for 2/3 × 5/6 at 9:43)",
  "Whiteboard and marker (5 × 3/4 at 9:30; the four step names Change, Multiply, Simplify, Mixed number at 9:49; Name it · Find the two things · Say it plainly at 10:08; his own simile at 10:23)",
  "Class slides 18, 19 and 20 printed on paper before class (Rain on the Roof, The Potato Harvest, Market Bus), and two highlighters or colored pencils (color 1 = rhyming words, color 2 = figurative language)",
  "10 index cards (Word Power; he writes the words in class and finishes the meanings on Friday)",
  "Pencil and paper",
 ],
 "plan": [
  {"time": "0:00–0:02", "block": "9:30 · MATH (35 min) · Hello + five pots of soup", "do": "Class slides 1–2. He predicts whether 5 × 3/4 is more or less than 5 cups and says why. Write 5 × 3/4 on the whiteboard."},
  {"time": "0:02–0:06", "block": "9:32 · Warm-up: his Lesson 7 misses first", "do": "Class slide 3. Any item from his Lesson 7 missed list first, then 5/6 = ?/42, simplify 27/63, 23/5 as a mixed number and 3 5/8 as an improper fraction."},
  {"time": "0:06–0:08", "block": "9:36 · Math words", "do": "Class slide 4. Whole number, area model, overlap. He writes each word on an index card."},
  {"time": "0:08–0:13", "block": "9:38 · Hands-on: whole number × fraction", "do": "Class slides 5–6. Five strips folded in fourths, 3 parts shaded on each: 15 fourths = 3 3/4. Multiply · Simplify · Mixed number. Then 3 × 2/7, 6 × 3/5 and 7 × 3/4."},
  {"time": "0:13–0:19", "block": "9:43 · Hands-on: fraction × fraction", "do": "Class slides 7–8. The 6-by-3 area model on grid paper: 2/3 × 5/6 = 10/18 = 5/9. Top × top, bottom × bottom, simplify. Then 1/3 × 4/5, 3/4 × 5/7 and the 1/4 by 2/3 picture."},
  {"time": "0:19–0:24", "block": "9:49 · Mixed numbers at the market", "do": "Class slides 9–10. 5 × 2 1/3 = 11 2/3 with the four step names; 3/4 × 3 1/3 = 2 1/2. Then the 6 honey jars, 3 × 2 3/5 and 1/2 × 3 1/3."},
  {"time": "0:24–0:29", "block": "9:54 · Two-step jobs", "do": "Class slides 11–12. Rosa's 6 hats (3/5 kilogram left) and the bean terrace (1/3 not picked). Then the 5 scarves, the cook's 4 bags and 2/3 of 9 kilograms."},
  {"time": "0:29–0:32", "block": "9:59 · Find the mistake", "do": "Class slide 13. Denominators not multiplied (3/7 × 2/7), only the whole part multiplied (3 × 4 1/5), and stopping early (12/36 → 6/18). He names the step that went wrong."},
  {"time": "0:32–0:35", "block": "10:02 · Math exit ticket", "do": "Class slide 14 on his own: 5/8 × 4/5 and 4 sacks of 2 2/3 kilograms. Note his first answers."},
  {"time": "0:35–0:38", "block": "10:05 · READING (25 min) · Reading words", "do": "Class slide 15. Simile, metaphor, personification, hyperbole, imagery, stanza, rhyme scheme. He spells personification and hyperbole out loud."},
  {"time": "0:38–0:42", "block": "10:08 · What the words say and mean", "do": "Class slide 16. Literal and figurative; the five tools with one example each; Name it · Find the two things · Say it plainly on the whiteboard."},
  {"time": "0:42–0:45", "block": "10:12 · Tool sort", "do": "Class slide 17. Eight sentences into simile, metaphor, personification or hyperbole. He says the clue before each tap."},
  {"time": "0:45–0:49", "block": "10:15 · How a poem is built", "do": "Class slide 18. Rain on the Roof: line, stanza, rhyme, rhyme scheme (ABCB), rhythm (he claps it), free verse."},
  {"time": "0:49–0:53", "block": "10:19 · Read: The Potato Harvest", "do": "Class slide 19. He reads aloud, highlights the rhymes and the figurative language, and answers: the simile, the rhyme scheme (ABAB), ropes of fire, and personification typed."},
  {"time": "0:53–0:56", "block": "10:23 · Read: Market Bus", "do": "Class slide 20. A free-verse poem: the coughing bus, free verse, and the simile typed. He writes his own simile on the whiteboard."},
  {"time": "0:56–0:58", "block": "10:26 · Words from memory", "do": "Class slide 21. Metaphor, personification, stanza typed with no peeking."},
  {"time": "0:58–1:00", "block": "10:28 · Wrap-up + task list", "do": "Class slide 22. He says the four steps for 5 × 2 1/3 and the simile/metaphor difference. Open the course page and read the task list together."},
 ],
 "watch": [
  "<b>Multiplying the denominator by the whole number:</b> 5 × 3/4 = 15/20. Go back to the strips: five groups of fourths are still fourths. Only the number of pieces changes.",
  "<b>Adding rules used for multiplying:</b> 3/7 × 2/7 = 6/7 (keeping the denominator) or 1/3 × 4/5 = 5/8 (adding tops and bottoms). He points to the area model: the bottom is ALL the small parts, rows × columns.",
  "<b>Stopping before simplest form:</b> 12/36 → 6/18, or 20/40 left as it is. He uses the GCF from Lesson 7 and then asks, “Do the new numbers share any factor except 1?” Pathways Week 13 Math asks for simplest form by name.",
  "<b>Mixed numbers:</b> he multiplies only the whole-number part (5 × 2 1/3 = 10 1/3). The Change step comes first every time, and breaking the number apart (5 × 2 and 5 × 1/3) is his check.",
  "<b>Typing answers:</b> a space between the whole number and the fraction (11 2/3). Pathways Week 13 Math accepts an improper fraction or a mixed number on some typed products (“either form”), but its simplify questions need simplest form. It gives only 2 tries, and only the first try earns points.",
  "<b>Two-step questions:</b> they ask for what is LEFT or NOT harvested. He underlines that word before he starts. Stopping after step 1 gives the amount used.",
  "<b>Pathways Week 13 Math also has</b> a Week 12 warm-up, a vocabulary round (numerator, denominator, product, simplest form, improper fraction, mixed number and GCF are words from earlier lessons; area model is new today) and a <b>Fix the Sentence</b> round: he retypes the sentence with the same words in the same order and fixes only capitals, punctuation or the one grammar mistake.",
  "<b>Simile or metaphor:</b> both compare. Like or as makes it a simile. The word “is” or “was” does not make a simile. <b>Personification or metaphor:</b> if a thing DOES something human (coughs, scolds, refuses), it is personification.",
  "<b>Pathways Week 13 Reading:</b> it has three poems about Killa's village (two that rhyme and one in free verse) and asks for the device in a line, what a figure of speech really means, the rhyme pattern, the number of stanzas and lines, and which label is wrong. He types stanza, hyperbole and metaphor from memory, writes his own simile (it must use like or as) and types one rhyming word to finish a couplet. The Writer's Notebook stanza earns XP only.",
 ],
 "packet_key": [
  {"item": "1", "answer": "whole number"}, {"item": "2", "answer": "area model"}, {"item": "3", "answer": "simile"}, {"item": "4", "answer": "personification"}, {"item": "5", "answer": "stanza (metaphor is the extra choice)"},
  {"item": "6", "answer": "8/9 (4 × 2 = 8; the denominator stays 9)"}, {"item": "7", "answer": "3/20 (1 × 3 = 3 and 4 × 5 = 20)"}, {"item": "8", "answer": "4/21 (2 × 2 = 4 and 7 × 3 = 21)"},
  {"item": "9", "answer": "Multiply: 15/60. GCF of 15 and 60: 15. Simplest form: 1/4."},
  {"item": "10", "answer": "Multiply: 40/12. Simplify (GCF 4): 10/3. Mixed number: 3 1/3."},
  {"item": "11", "answer": "6 × 2/3 (= 4) and 6 × 5/8 (= 3 3/4). 6 × 1 1/4 = 7 1/2 and 6 × 1 = 6 are not less than 6."},
  {"item": "12", "answer": "The denominator stays the same only when you add fractions (or multiply by a whole number). To multiply two fractions, multiply the denominators too: 5 × 5 = 25. 2/5 × 3/5 = 6/25."},
  {"item": "13", "answer": "14 (3 1/2 = 7/2; 4 × 7/2 = 28/2 = 14)"},
  {"item": "14", "answer": "2 (3 1/3 = 10/3; 3/5 × 10/3 = 30/15 = 2)"},
  {"item": "15", "answer": "1/2 kilogram (5 × 3/10 = 15/10 = 1 1/2 used; 2 − 1 1/2 = 1/2)"},
  {"item": "16", "answer": "6 kilograms (6 × 1 1/2 = 6 × 3/2 = 9 kilograms bought; 2/3 × 9 = 6)"},
  {"item": "17", "answer": "Line 1: metaphor (the frost IS sugar). Line 3: simile (like chimney smoke)."},
  {"item": "18", "answer": "bright and white (lines 2 and 4; the rhyme scheme is ABCB)"},
  {"item": "19", "answer": "personification (the sun is sleepy, peeks and rubs its eyes)"},
  {"item": "20", "answer": "Any 4-line stanza about a real place, with one simile (like or as) or metaphor, and lines 2 and 4 ending in words that rhyme. Example: “The gym is loud as a thunderstorm / when all the teams come in. / We tie our belts and bow our heads, / and then the drills begin.”"},
 ],
 "notes": "<b>For you only (do not share with Ethan):</b> this lesson leans on Lesson 7 in every problem: each product is simplified with the GCF, and mixed numbers are changed to improper fractions and back. That is why the class opens with his Lesson 7 misses. Before class, check his Lesson 7 Show What You Know score and his Pathways Week 12 scores: if Lesson 7 is under 85, give the warm-up two extra minutes and take them from the tool sort; if Pathways Week 12 Math or Reading is under 85, add a retake to the Monday line of his task list. Every multiplication uses the same named steps (Multiply · Simplify · Mixed number, with Change in front when there is a mixed number), most items are typed, and the 10 Word Power words go on index cards on Friday. All 10 words are new as Word Power cards (none were cards in Lessons 1 to 7). <b>Finish:</b> if both math exit-ticket problems are right on the first try, he is ready for Pathways Week 13 Math (Saturday on his task list, aim for 85). Pathways Week 13 Reading is on Thursday. Monday is his retake day for either Pathways lesson under 85. The class lesson, after-class lesson, Practice and Show What You Know use KCE poems (Rain on the Roof, The Potato Harvest, Market Bus, The Kitchen Fire, Soccer in the Plaza, Shearing Day, Rain on the Terraces, The Condor), not the Pathways poems, and new numbers. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge; print them from the Pathways pre/post page if you want him to do the pencil breaks on paper. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). If he scores under 85 on Show What You Know, open the Formspree missed list at the start of your next lesson together (Lesson 9 opens with a multiplying-fractions warm-up for this): a whole-number miss means two minutes with the strips; a fraction-times-fraction miss means one area model on grid paper; a product not in simplest form means factor lists and the GCF; a mixed-number miss means writing the four step names and filling them in; a missed device means sorting four sentences out loud; a missed word means index-card practice. The Optional Social Studies link is self-paced and never blocks his next lesson. This lesson moves two Florida B.E.S.T. promotion skills: multiply and divide fractions (MA.5.FR.2.2, 2.3, 2.4) and figurative language and poetry (ELA.5.R.1.4, ELA.5.R.3.1).",
}
tasks = [
 "Wednesday (after class): do the <a href=\"lesson-08.html\">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.",
 "Thursday: do <a href=\"" + PW + "week13/reading.html\" target=\"_blank\">Pathways Week 13 Reading</a>. Use what you learned in class: simile, metaphor, personification, hyperbole, stanzas and rhyme. Read every choice before you pick. Aim for 85. If it is locked, type 1111.",
 "Friday: do the <a href=\"practice-08.html\">Practice</a> set. Then print the <a href=\"packet-08.html\">Packet</a> and do <b>page 1</b>. On your index cards, write what these 10 words mean from memory: <b>whole number, area model, overlap, simile, metaphor, personification, hyperbole, imagery, stanza, rhyme scheme</b>. Check your cards on the Word Power slide.",
 "Saturday: do <a href=\"" + PW + "week13/math.html\" target=\"_blank\">Pathways Week 13 Math</a>. Work every problem on paper, type mixed numbers with a space (like 2 1/4), and check that every product is in simplest form before you press Check. Aim for 85. If it is locked, type 1111.",
 "Sunday: do <b>page 2</b> of the <a href=\"packet-08.html\">Packet</a>.",
 "Monday is your retake day: if Pathways Week 13 Math or Reading is under 85, retake it (you get new questions). If both are 85 or more, take Monday off.",
 "Tuesday: do the <a href=\"practice-08.html\">Practice</a> set again. You get a new set of questions.",
]
also = [
 {"label": "Pathways Week 13 Math: Market Day in the Andes", "url": PW + "week13/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Work each problem on paper, type mixed numbers with a space (like 2 1/4), and check that every product is in simplest form before you press Check. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
 {"label": "Pathways Week 13 Reading: Poems from the Clouds", "url": PW + "week13/reading.html", "how": "Do this on Thursday (it is on your task list). You practiced similes, metaphors, personification, hyperbole, stanzas and rhyme in class with different poems, so use what you learned. Read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
 {"label": "OPTIONAL · Social Studies Week 7: Slavery and Resistance in the Colonies", "url": PW + "week7/socialstudies.html", "how": OPT},
]
L = {"student": "ethan", "n": 8, "title": TITLE,
 "goal": "I can multiply a whole number, a fraction or a mixed number by a fraction and write the product in simplest form, and I can name and explain similes, metaphors, personification and hyperbole in a poem.",
 "card": {"desc": "You help Killa's family get ready for market day in the Andes of Peru: you find <b>groups of a fraction</b> (5 × 3/4 = 3 3/4), multiply a <b>fraction by a fraction</b> with an area model (2/3 × 5/6 = 5/9), and multiply <b>mixed numbers</b> with four steps: Change, Multiply, Simplify, Mixed number. You start with a warm-up on Lesson 7. Then you read poems about the village and learn <b>simile, metaphor, personification, hyperbole</b>, stanzas and rhyme (Pathways Week 13)."},
 "win": "Every product in simplest form and every poem picture explained. Killa's family is ready for market day!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher, "tasks": tasks, "also": also}
if __name__ == "__main__":
    save(L)
