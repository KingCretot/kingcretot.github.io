import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from L10_teach import *
def fac(k): return [d for d in range(1, k + 1) if k % d == 0]
def tagp(title, body, tag="Practice paragraph"): return P("<span style=\"font-size:15px;color:#5b6578\">" + tag + "</span><br><b>" + title + "</b><br>" + body)

CONCRETE = tagp("Pouring Concrete", "(1) Concrete has to be poured at just the right time. (2) First, a truck mixes it on the way to the building site. (3) ______, workers must pour it before it starts to harden. (4) As a result, crews plan every pour to the minute.", "Week 12 paragraph")
HAT = tagp("The Hard Hat", "(1) A hard hat is the most important thing a builder wears. (2) First, it protects the head from falling tools. (3) It also has a brim that keeps rain out of the worker's eyes. (4) Hot dogs are my favorite lunch. (5) For these reasons, nobody steps onto the site without one.")
ROAD = tagp("The Night Shift", "(1) Some road crews in Houston work at night. (2) At night, the streets have far fewer cars. (3) ______ the crews can close a lane without causing a traffic jam. (4) Night work lets the city fix its roads while most drivers sleep.")
ROOF2 = tagp("Building a Roof", "(1) A roofing crew covers a house in careful layers. (2) First, the roofers nail down sheets of wood. (3) Next, they roll out a waterproof cover. (4) Finally, they nail on rows of shingles, starting at the bottom edge. (5) ______")
PELICAN = P("<span style=\"font-size:15px;color:#5b6578\">Week 14 source</span><br><b>Harbor Birds</b> by Lin Park<br>(1) Pelicans dive into the bay to scoop up fish. (2) They often rest on the dock posts between meals.")

slides = [
 {"type": "hello", "title": "Unit 3 Review: On Your Own", "text": "In class you reviewed all four weeks of Unit 3. Now you do it on your own. Keep paper, a pencil and your gallon map next to you. Work every math problem on paper first.", "visual": EM("🐄🏗️🦙🚢")},
 {"type": "talk", "kick": "Say it", "title": "Explain it out loud", "text": "Say these to a grown-up, or say them out loud to yourself.",
  "prompts": ["How do you know when a story problem needs the LCM? When does it need the GCF?", "How do you write 42/54 in simplest form in one step?", "What are the steps for 3 × 1 5/6?", "When do you multiply to convert a measurement? When do you divide?", "What is the difference between a quote, a paraphrase and plagiarism?"],
  "starters": ["LCM is for … GCF is for …", "I divide both numbers by …", "Change, … , … , …", "I multiply when the new unit is …", "A quote … A paraphrase … Plagiarism …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Review your words", "text": "Say the meaning out loud first. Then flip the card to check yourself.", "words": WORDS},
 {"type": "learn", "kick": "Remember", "title": "One rule for each week", "text": "Before you start, read the rule for each week out loud.",
  "visual": BT("Paper · Simplest form · Right unit", "every math problem"),
  "steps": [
   {"text": "<b>Week 11, factors and multiples:</b> together again → LCM (skip-count the bigger number). Greatest number of identical groups → GCF (list the factors)."},
   {"text": "<b>Week 12, fractions:</b> multiply or divide top and bottom by the same number. Simplify with the GCF. Improper → mixed: divide."},
   {"text": "<b>Week 13, multiplying fractions:</b> Change · Multiply · Simplify · Mixed number."},
   {"text": "<b>Week 14, measurement:</b> smaller unit, multiply. Bigger unit, divide. Unit · Convert · Solve · Check."},
   {"text": "<b>Reading:</b> marks for dialogue, jobs for paragraphs, tools for poems, credit for sources."},
  ],
  "tip": "Two-step problem? Underline what it asks for before you start."},
 {"type": "tap", "kick": "Try it", "title": "Week 11: factors and multiples", "text": "LCM or GCF? Decide first.",
  "items": [
   F("How many factors does <b>36</b> have? List the factor pairs on paper, then type the number of factors.", [V(len(fac(36)), "9")], "1 × 36, 2 × 18, 3 × 12, 4 × 9, 6 × 6. The factors are 1, 2, 3, 4, 6, 9, 12, 18, 36. That is <b>9</b> factors (6 is counted once).", "Write the factor pairs in order: 1 × 36, 2 × 18, and so on. Count each factor once.", "6 × 6 is a pair, but 6 counts only once.", PH_N),
   F("Nadia cleans the barn every <b>6 days</b> and the milk tank every <b>15 days</b>. She did both today. In how many days will she do both on the same day again?", un(V(math.lcm(6, 15), "30"), ["days"]), "Together again means LCM. Skip-count by 15: 15, <b>30</b>. 6 goes into 30 (6 × 5), so the answer is <b>30 days</b>.", NO_LCM, "Skip-count by 15: 15, 30.", PH_N),
   M("Which cow's ear tag number is <b>composite</b>?", ["73", "93", "79", "83"], 1, "9 + 3 = 12, so 3 divides 93: 3 × 31 = <b>93</b>. It has more than two factors, so it is composite. The others are prime.",
     ["73 is prime: 2, 3, 5 and 7 do not divide it.", None, "79 is prime: 2, 3, 5 and 7 do not divide it.", "83 is prime: 2, 3, 5 and 7 do not divide it."]),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Week 12: fractions", "text": "Paper first. Simplest form.",
  "items": [
   F("<b>5/9 = ____/63</b> Type the missing numerator.", [V(Fr(5, 9) * 63, "35"), "35/63"], "9 × 7 = 63, so multiply the numerator by 7 too: 5 × 7 = 35. <b>5/9 = 35/63</b>.", "What do you multiply 9 by to get 63? Multiply the numerator by that same number.", "9 × 7 = 63.", PH_N),
   F("Write it in simplest form: <b>54/72 = ____</b>", [V(Fr(54, 72), "3/4")], "The GCF of 54 and 72 is 18. 54 ÷ 18 = 3 and 72 ÷ 18 = 4. <b>3/4</b>", NO_SIMP, "The GCF of 54 and 72 is 18.", PH_F),
   F("Change it to an improper fraction: <b>6 5/8 = ____/8</b> Type the numerator.", [V(6 * 8 + 5, "53"), "53/8"], "6 wholes = 6 × 8 = 48 eighths. Add the 5 more: 48 + 5 = 53. <b>6 5/8 = 53/8</b>.", "Multiply the whole number by the denominator first (6 × 8), then add the numerator.", "6 × 8 = 48.", PH_N),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Week 13: multiplying fractions", "text": "Change · Multiply · Simplify · Mixed number.",
  "items": [
   F("<b>7 × 5/8 = ____</b> Type a mixed number.", mx(V(7 * Fr(5, 8), "4 3/8")), "Multiply: 7 × 5 = 35, so 35/8. Mixed number: 35 ÷ 8 = 4 R3. <b>4 3/8</b>", NO_WF, "7 × 5 = 35, so start with 35/8.", PH_M),
   F("<b>7/10 × 5/14 = ____</b> Type it in simplest form.", [V(Fr(7, 10) * Fr(5, 14), "1/4")], "7 × 5 = 35 and 10 × 14 = 140, so 35/140. The GCF of 35 and 140 is 35. <b>1/4</b>", NO_FF, "7 × 5 = 35 and 10 × 14 = 140.", PH_F),
   F("<b>4 × 2 5/8 = ____</b> Type a mixed number in simplest form.", mx(V(4 * Fr(21, 8), "10 1/2")), "Change: 2 5/8 = 21/8. Multiply: 4 × 21/8 = 84/8. Simplify with the GCF, 4: 21/2. Mixed number: <b>10 1/2</b>", NO_MX, "2 5/8 = 21/8.", PH_M),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Week 14: measurement", "text": "Smaller unit: multiply. Bigger unit: divide.",
  "items": [
   F("A light pole stands <b>19 feet</b> high. What is its height in <b>inches</b>?", un(V(19 * 12, "228"), ["in"]), "Feet to inches is big to small: multiply. 19 × 12 = <b>228 inches</b>.", NO_BS, "1 foot = 12 inches.", PH_N),
   F("A soup pot holds <b>44 quarts</b>. How many <b>gallons</b> is that?", un(V(44 // 4, "11"), ["gal"]), "Quarts to gallons is small to big: divide. 44 ÷ 4 = <b>11 gallons</b>.", NO_SB, "4 quarts = 1 gallon.", PH_N),
   M("Two planks are <b>5 ft 10 in</b> and <b>3 ft 6 in</b> long. How long are they end to end? Choose the answer that is fully regrouped.", ["8 ft 16 in", "9 ft 6 in", "9 ft 4 in", "8 ft 4 in"], 2, "Feet: 5 + 3 = 8. Inches: 10 + 6 = 16. 16 inches = 1 ft 4 in, so the total is <b>9 ft 4 in</b>.",
     ["That is the right amount, but 16 inches is more than a foot. Regroup 12 inches as 1 foot.", "Regroup 12 inches, not 10: 16 in = 1 ft 4 in.", None, "The extra foot from the inches got lost. 8 ft + 1 ft 4 in = 9 ft 4 in."]),
  ]},
 {"type": "tap", "kick": "Two skills at once", "title": "Two-step problems", "text": "Underline what the question asks for.",
  "items": [
   F("A basket holds <b>2 kilograms</b> of potatoes. <b>3/5</b> of them go into the soup. How many <b>grams</b> of potatoes go into the soup?", num(V(Fr(3, 5) * 2000, "1200") and 1200), "Step 1: 2 kilograms = 2,000 grams. Step 2: 3/5 × 2,000 = 6,000/5 = <b>1,200 grams</b>.", NO_TWO, "2 kilograms = 2,000 grams.", PH_N),
   F("A fence rail is <b>4 yards</b> long. Andre paints <b>5/6</b> of it. How many <b>feet</b> does he paint?", un(V(Fr(5, 6) * 4 * 3, "10"), ["ft"]), "Step 1: 4 yards = 12 feet. Step 2: 5/6 × 12 = 60/6 = <b>10 feet</b>.", NO_TWO, "4 yards = 12 feet.", PH_N),
  ]},
 {"type": "tap", "kick": "Find the mistake", "title": "Be the checker", "text": "Each one has a mistake. Find it.",
  "items": [
   M("Someone says the <b>LCM of 4 and 6 is 24</b>, because 4 × 6 = 24. What went wrong?", ["Nothing. You always multiply the two numbers.", "The LCM is 2, because 2 divides both.", "24 is a common multiple, but not the LEAST one. 12 is smaller, and 4 and 6 both go into it.", "The LCM is 10, because 4 + 6 = 10."], 2, "Skip-count by 6: 6, <b>12</b>. 4 goes into 12, so the least common multiple is <b>" + V(math.lcm(4, 6), "12") + "</b>. Multiplying the two numbers always gives A common multiple, but not always the least one.",
     ["Multiplying gives a common multiple, but there may be a smaller one. Check by skip-counting.", "2 is a common FACTOR. A multiple is at least as big as the number.", None, "Adding does not give a multiple of both numbers."]),
   M("Someone wrote <b>3/5 × 1/2 = 4/7</b>. What went wrong?", ["They added the tops and added the bottoms. Multiply instead: 3/10.", "Nothing. 4/7 is correct.", "They should keep the denominator: 3/5.", "They should find a common denominator first: 6/10 × 5/10."], 0, "Top × top and bottom × bottom: 3 × 1 = 3 and 5 × 2 = 10. The product is <b>" + V(Fr(3, 5) * Fr(1, 2), "3/10") + "</b>.",
     [None, "3 + 1 = 4 and 5 + 2 = 7. That is adding, and even adding fractions does not work that way.", "The denominators get multiplied too: 5 × 2 = 10.", "A common denominator is for adding and subtracting. To multiply, go straight across."]),
  ]},
 {"type": "tap", "kick": "Read", "title": "Weeks 11 and 12: dialogue and paragraphs", "text": "Check the marks. Then check the jobs.", "visual": CONCRETE,
  "items": [
   M("Week 11. Which sentence punctuates dialogue correctly?", ["Mom asked, “did you latch the gate?”", "Mom asked “Did you latch the gate?”", "Mom asked, “Did you latch the gate”?", "Mom asked, “Did you latch the gate?”"], 3, "A comma after the tag, a capital on the first spoken word, and the question mark <b>inside</b> the closing quotation mark.",
     ["The first spoken word needs a capital letter.", "The comma after the tag is missing.", "The question mark is part of what Mom said, so it goes inside the closing quotation mark.", None]),
   M("Week 12. Which transition best fits the blank in sentence 3 of “Pouring Concrete”?", ["However", "Next", "For example", "In conclusion"], 1, "First … <b>Next</b>: the sentences tell the steps in order.",
     ["Nothing here is a contrast or a surprise.", None, "Sentence 3 is the next step, not an example of mixing.", "The paragraph is not ending yet."]),
   F("Week 12. Which transition in sentence 4 shows an <b>effect</b>? Type it.", ["as a result"], "“<b>As a result</b>, crews plan every pour to the minute.” Careful planning is the effect of concrete hardening fast.", "Look at the first words of sentence 4.", "It is three words long."),
  ]},
 {"type": "tap", "kick": "Read", "title": "Weeks 13 and 14: poems and sources", "text": "Name the tool. Then check the credit.", "visual": PELICAN,
  "items": [
   F("Week 13. <b>“The thunder grumbled at the mountain all night.”</b> Thunder cannot grumble. Which tool is this? Type its name.", ["personification"], "The thunder is given a human action. That is <b>personification</b>.", "Which tool gives a thing human actions?", "It starts with p-e-r-s."),
   M("Week 14. Mateo wrote: <b>Lin Park explains that pelicans plunge into the water to catch fish.</b> What is this?", ["A quote: it names the author", "Plagiarism: it copies the source", "A paraphrase: his own words, no quotation marks, and the author is named", "A quote: it uses the word explains"], 2, "Mateo tells the idea of sentence 1 in new words and names the author. That is a <b>paraphrase</b>.",
     ["Naming the author does not make a quote. A quote has the exact words in quotation marks.", "His words are different from the source's words, and he gives credit.", None, "The word explains does not make a quote."]),
   F("Week 14. Words copied exactly from a source must go inside ________ marks, even when the source is named.", ["quotation", "quote", "quotation marks"], "Copied words need <b>quotation</b> marks.", "They are the same marks you put around dialogue.", "It starts with q-u-o."),
  ]},
 {"type": "tap", "kick": "Word Power", "title": "Use your words", "text": "Type the word from memory.",
  "items": [
   F("How heavy something is, measured in ounces, pounds or tons, is its ________.", ["weight"], "It is the thing's <b>weight</b>.", "A scale at the port shows it in pounds or tons.", "It starts with w-e-i."),
   F("In “Wait for me!” Killa called, the word <i>called</i> is the tag ________.", ["verb", "tag verb"], "It is the tag <b>verb</b>.", "It is the action word in the dialogue tag.", "It starts with v-e."),
   F("The beat you hear when a poem is read out loud is its ________.", ["rhythm"], "It is the poem's <b>rhythm</b>.", "You can clap it.", "It starts with r-h-y."),
   F("Similes, metaphors, personification and hyperbole are all kinds of ________ language.", ["figurative", "figurative language"], "They are <b>figurative</b> language.", "It is the opposite of literal.", "It starts with f-i-g."),
  ]},
]
assert fac(73) == [1, 73] and fac(79) == [1, 79] and fac(83) == [1, 83] and fac(93) == [1, 3, 31, 93] and math.gcd(54, 72) == 18

D1 = ["“The storm is coming” Dad said.", "“The storm is coming,” Dad said.", "“The storm is coming.” Dad said.", "The storm is coming, “Dad said.”"]
set1 = [
 F("Week 11. Nadia waters the garden every <b>9 days</b> and trims hooves every <b>15 days</b>. She did both jobs today. How many days from now will both jobs land on the same day again?", un(V(math.lcm(9, 15), "45"), ["days"]), "Together again means LCM. Skip-count by 15: 15, 30, <b>45</b>. 9 goes into 45 (9 × 5), so the answer is <b>45 days</b>.", NO_LCM, "Skip-count by 15: 15, 30, 45.", PH_N),
 F("Week 12. Write it in simplest form: <b>28/49 = ____</b>", [V(Fr(28, 49), "4/7")], "The GCF of 28 and 49 is 7. 28 ÷ 7 = 4 and 49 ÷ 7 = 7. <b>4/7</b>", NO_SIMP, "The GCF of 28 and 49 is 7.", PH_F),
 F("Week 13. <b>6 × 5/8 = ____</b> Type a mixed number in simplest form.", mx(V(6 * Fr(5, 8), "3 3/4")), "Multiply: 6 × 5 = 30, so 30/8. Simplify with the GCF, 2: 15/4. Mixed number: <b>3 3/4</b>", NO_WF, "6 × 5 = 30, so start with 30/8.", PH_M),
 F("Week 13. <b>5/12 × 3/10 = ____</b> Type it in simplest form.", [V(Fr(5, 12) * Fr(3, 10), "1/8")], "5 × 3 = 15 and 12 × 10 = 120, so 15/120. The GCF of 15 and 120 is 15. <b>1/8</b>", NO_FF, "5 × 3 = 15 and 12 × 10 = 120.", PH_F),
 F("Week 14. A spool holds <b>23 yards</b> of steel cable. How many <b>feet</b> of cable is that?", un(V(23 * 3, "69"), ["ft"]), "Yards to feet is big to small: multiply. 23 × 3 = <b>69 feet</b>.", NO_BS, "1 yard = 3 feet.", PH_N),
 F("Two skills. A banner is <b>7 yards</b> long. <b>2/3</b> of it is painted. How many <b>feet</b> are painted?", un(V(Fr(2, 3) * 7 * 3, "14"), ["ft"]), "Step 1: 7 yards = 21 feet. Step 2: 2/3 × 21 = 42/3 = <b>14 feet</b>.", NO_TWO, "7 yards = 21 feet.", PH_N),
 M("Week 11. Dad warns the family about a storm. Which sentence punctuates his words correctly?", D1, 1, "The spoken words are inside the quotation marks, and a <b>comma</b> inside the closing mark connects them to the tag.",
   ["A comma is missing before the closing quotation mark.", None, "A period ends the sentence too soon. Use a comma before the tag.", "The quotation marks are around the tag. They belong around the spoken words."]),
 M("Week 12. Which sentence is <b>off-topic</b>?", ["Sentence 2", "Sentence 3", "Sentence 4", "Sentence 5"], 2, "<b>Sentence 4</b> is about lunch, not about hard hats.",
   ["Sentence 2 is a detail about what a hard hat does.", "Sentence 3 adds one more detail about the hard hat.", None, "Sentence 5 is the concluding sentence."], visual=HAT),
 M("Week 13. Read this line from a poem: <b>“The fog is a gray cat curled around the barn.”</b> Which tool does the poet use?", ["Simile", "Hyperbole", "Rhyme scheme", "Metaphor"], 3, "The line says the fog IS a cat, with no like or as. That is a <b>metaphor</b>.",
   ["A simile needs like or as. This line has neither.", "Fog around a barn is not a huge exaggeration.", "A rhyme scheme is the pattern of rhymes at the ends of lines.", None]),
 F("Week 14. Kiara copies an author's exact words, puts quotation marks around them and names the author. She has written a ________.", ["quote", "a quote", "quotation", "a quotation"], "Exact words inside quotation marks, with the source named, make a <b>quote</b>.", "Did she use the author's exact words or her own words?", "It starts with q-u-o."),
]
set2 = [
 F("Week 11. For the farm stand, Nadia has <b>36 jars</b> of jam and <b>54 rolls</b>. Every gift box must get the same number of jars and the same number of rolls, and she must use everything. What is the <b>largest</b> number of gift boxes she can make?", un(V(math.gcd(36, 54), "18"), ["boxes"]), "The greatest number of identical groups means GCF. Factors of 36: 1, 2, 3, 4, 6, 9, 12, <b>18</b>, 36. 18 is a factor of 54 too (18 × 3). The GCF is <b>18 boxes</b>.", NO_GCF, "Factors of 36: 1, 2, 3, 4, 6, 9, 12, 18, 36.", PH_N),
 F("Week 12. Change it to a mixed number: <b>43/8 = ____</b>", mx(V(Fr(43, 8), "5 3/8")), "43 ÷ 8 = 5 R3. The remainder 3 goes over the same denominator. <b>5 3/8</b>", "Divide the numerator by the denominator. The remainder goes over the same denominator.", "43 ÷ 8 = 5 R3.", PH_M),
 F("Week 13. <b>8 × 7/12 = ____</b> Type a mixed number in simplest form.", mx(V(8 * Fr(7, 12), "4 2/3")), "Multiply: 8 × 7 = 56, so 56/12. Simplify with the GCF, 4: 14/3. Mixed number: <b>4 2/3</b>", NO_WF, "8 × 7 = 56, so start with 56/12.", PH_M),
 F("Week 13. <b>7/8 × 4/21 = ____</b> Type it in simplest form.", [V(Fr(7, 8) * Fr(4, 21), "1/6")], "7 × 4 = 28 and 8 × 21 = 168, so 28/168. The GCF of 28 and 168 is 28. <b>1/6</b>", NO_FF, "7 × 4 = 28 and 8 × 21 = 168.", PH_F),
 F("Week 14. A rain barrel holds <b>15 gallons</b>. How many <b>quarts</b> is that?", un(V(15 * 4, "60"), ["qt"]), "Gallons to quarts is big to small: multiply. 15 × 4 = <b>60 quarts</b>.", NO_BS, "1 gallon = 4 quarts.", PH_N),
 F("Two skills. Killa buys <b>6 kilograms</b> of corn. She grinds <b>3/4</b> of it into flour. How many <b>grams</b> does she grind?", num(V(Fr(3, 4) * 6000, "4500") and 4500), "Step 1: 6 kilograms = 6,000 grams. Step 2: 3/4 × 6,000 = 18,000/4 = <b>4,500 grams</b>.", NO_TWO, "6 kilograms = 6,000 grams.", PH_N),
 M("Week 11. Nadia asks about the barn door. Which sentence punctuates her words correctly?", ["Nadia asked, “is the barn door shut?”", "Nadia asked “Is the barn door shut?”", "Nadia asked, “Is the barn door shut”?", "Nadia asked, “Is the barn door shut?”"], 3, "A comma after the tag, a capital on the first spoken word, and the question mark <b>inside</b> the closing quotation mark.",
   ["The first spoken word needs a capital letter.", "The comma after the tag is missing.", "The question mark is part of what Nadia said, so it goes inside the closing quotation mark.", None]),
 M("Week 12. Which transition best fits the blank in sentence 3?", ["However,", "As a result,", "For example,", "First,"], 1, "Fewer cars is the cause. Closing a lane with no traffic jam is the effect: <b>As a result,</b>",
   ["Nothing here is a contrast. Sentence 3 follows from sentence 2.", None, "Closing a lane is not an example of fewer cars. It is what fewer cars makes possible.", "The sentences are not steps in order."], visual=ROAD),
 M("Week 13. After the long hike, Tomás says, <b>“My boots are made of lead.”</b> What does he really mean?", ["His feet feel very heavy and tired.", "His boots are made of metal.", "He bought new boots for the hike.", "He wants to hike ten more miles."], 0, "It is a metaphor. Lead is a very heavy metal, so he means <b>his feet feel heavy and tired</b>.",
   [None, "That is the literal meaning. A metaphor is not meant exactly.", "Nothing in the sentence is about buying boots.", "Heavy feet mean he is worn out."]),
 F("Week 14. A note tells an article's idea in brand-new words, has no quotation marks, and names the author. The note is a ________.", ["paraphrase", "a paraphrase"], "An idea told again in your own words is a <b>paraphrase</b>.", "It is the opposite of copying the exact words.", "It starts with p-a-r-a."),
]
set3 = [
 F("Week 11. One of these ear tag numbers is <b>prime</b>: 87, 89, 91, 93. Which one? Type it.", ["89"], "87 = 3 × 29, 91 = 7 × 13 and 93 = 3 × 31 are composite. <b>89</b> has only two factors, 1 and 89.", "Test each number with 2, 3, 5 and 7. For 3, add the digits.", "8 + 7 = 15 and 9 + 3 = 12, so 3 divides 87 and 93.", PH_N),
 F("Week 12. <b>7/9 = ____/72</b> Type the missing numerator.", [V(Fr(7, 9) * 72, "56"), "56/72"], "9 × 8 = 72, so multiply the numerator by 8 too: 7 × 8 = 56. <b>7/9 = 56/72</b>.", "What do you multiply 9 by to get 72? Multiply the numerator by that same number.", "9 × 8 = 72.", PH_N),
 F("Week 13. <b>10 × 4/15 = ____</b> Type a mixed number in simplest form.", mx(V(10 * Fr(4, 15), "2 2/3")), "Multiply: 10 × 4 = 40, so 40/15. Simplify with the GCF, 5: 8/3. Mixed number: <b>2 2/3</b>", NO_WF, "10 × 4 = 40, so start with 40/15.", PH_M),
 F("Week 13. <b>9/10 × 5/6 = ____</b> Type it in simplest form.", [V(Fr(9, 10) * Fr(5, 6), "3/4")], "9 × 5 = 45 and 10 × 6 = 60, so 45/60. The GCF of 45 and 60 is 15. <b>3/4</b>", NO_FF, "9 × 5 = 45 and 10 × 6 = 60.", PH_F),
 F("Week 14. The label on a sack of flour reads <b>24,000 grams</b>. How many <b>kilograms</b> is that?", un(V(24000 // 1000, "24"), ["kg"]), "Grams to kilograms is small to big: divide. 24,000 ÷ 1,000 = <b>24 kilograms</b>.", NO_SB, "1,000 grams = 1 kilogram.", PH_N),
 F("Two skills. Amara's crew has <b>56 window panes</b>. They put in <b>5/7</b> of them before lunch. How many panes are <b>left</b>?", un(V(56 - Fr(5, 7) * 56, "16"), ["panes"]), "Step 1: 5/7 × 56 = 280/7 = 40 panes put in. Step 2: 56 − 40 = <b>16 panes</b> left.", NO_TWO, "5/7 × 56 = 40.", PH_N),
 M("Week 11. Grandpa calls out a warning. Which sentence punctuates his words correctly?", ["“Watch out for the puddle!” Grandpa called.", "“Watch out for the puddle”! Grandpa called.", "“Watch out for the puddle!,” Grandpa called.", "Watch out for the puddle! “Grandpa called.”"], 0, "The exclamation point is part of what Grandpa said, so it goes <b>inside</b> the closing quotation mark, with no extra comma.",
   [None, "The exclamation point belongs inside the closing quotation mark.", "An exclamation point takes the place of the comma. Do not use both.", "The quotation marks are around the tag. They belong around the spoken words."]),
 M("Week 12. Which is the best <b>concluding sentence</b> for blank (5)?", ["First, the roofers nail down sheets of wood.", "Some roofs are red and some are gray.", "Layer by layer, the crew builds a roof that keeps the rain out.", "However, plumbers work inside the house."], 2, "It wraps up the main idea (a roof built in careful layers) in new words and adds no new topic.",
   ["That repeats a step. A concluding sentence wraps up the whole paragraph.", "Roof colors are a new topic, not a wrap-up.", None, "Plumbers are off-topic, and nothing here is a contrast."], visual=ROOF2),
 M("Week 13. Which line uses <b>hyperbole</b>?", ["The wind is a wolf at the door.", "The snow fell as softly as feathers.", "The stars winked at the sleepy town.", "I waited a thousand years for the bus."], 3, "Nobody waits a thousand years. It is a huge exaggeration that means the wait felt very long: <b>hyperbole</b>.",
   ["It says the wind IS a wolf. That is a metaphor.", "It compares with as. That is a simile.", "Stars cannot wink. That is personification.", None]),
 F("Week 14. Noor copies a sentence from an article into her report with no quotation marks and no credit. This is called ________.", ["plagiarism"], "Using someone's words without credit is <b>plagiarism</b>.", "It is the dishonest way to use a source.", "It starts with p-l-a-g."),
]
assert fac(89) == [1, 89] and fac(87) == [1, 3, 29, 87] and fac(91) == [1, 7, 13, 91]
slides.append({"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]})

practice = {"intro": "Three tries on each one. Only your first try counts. Each question is labeled with its week. Work every math problem on paper first.",
 "questions": [
  F("Week 11. How many factors does <b>40</b> have? List the factor pairs on paper, then type the number of factors.", [V(len(fac(40)), "8")], "1 × 40, 2 × 20, 4 × 10, 5 × 8. The factors are 1, 2, 4, 5, 8, 10, 20, 40. That is <b>8</b> factors.", "Write the factor pairs in order: 1 × 40, 2 × 20, and so on. Count every factor.", "There are 4 factor pairs.", PH_N),
  F("Week 11. The barn cat gets a checkup every <b>4 months</b> and the dog every <b>14 months</b>. Both had one this month. In how many months will both have a checkup in the same month again?", un(V(math.lcm(4, 14), "28"), ["months"]), "Together again means LCM. Skip-count by 14: 14, <b>28</b>. 4 goes into 28 (4 × 7), so the answer is <b>28 months</b>.", NO_LCM, "Skip-count by 14: 14, 28.", PH_N),
  F("Week 12. Write it in simplest form: <b>45/81 = ____</b>", [V(Fr(45, 81), "5/9")], "The GCF of 45 and 81 is 9. 45 ÷ 9 = 5 and 81 ÷ 9 = 9. <b>5/9</b>", NO_SIMP, "The GCF of 45 and 81 is 9.", PH_F),
  F("Week 12. Change it to an improper fraction: <b>7 4/9 = ____/9</b> Type the numerator.", [V(7 * 9 + 4, "67"), "67/9"], "7 wholes = 7 × 9 = 63 ninths. Add the 4 more: 63 + 4 = 67. <b>7 4/9 = 67/9</b>.", "Multiply the whole number by the denominator first (7 × 9), then add the numerator.", "7 × 9 = 63.", PH_N),
  F("Week 13. <b>14 × 3/8 = ____</b> Type a mixed number in simplest form.", mx(V(14 * Fr(3, 8), "5 1/4")), "Multiply: 14 × 3 = 42, so 42/8. Simplify with the GCF, 2: 21/4. Mixed number: <b>5 1/4</b>", NO_WF, "14 × 3 = 42, so start with 42/8.", PH_M),
  F("Week 13. <b>2/3 × 3 3/8 = ____</b> Type a mixed number in simplest form.", mx(V(Fr(2, 3) * Fr(27, 8), "2 1/4")), "Change: 3 3/8 = 27/8. Multiply: 2/3 × 27/8 = 54/24. Simplify with the GCF, 6: 9/4. Mixed number: <b>2 1/4</b>", NO_MX, "3 3/8 = 27/8.", PH_M),
  F("Week 14. A carpet runner is <b>7 yards</b> long. What is its length in <b>inches</b>?", un(V(7 * 36, "252"), ["in"]), "Two steps: 7 yards = 21 feet, and 21 × 12 = <b>252 inches</b>. (Or 7 × 36 = 252.)", "Yards to inches takes two steps: yards to feet (× 3), then feet to inches (× 12).", "7 yards = 21 feet.", PH_N),
  M("Week 14. A ferry leaves at <b>6:35 a.m.</b> and arrives at <b>9:05 a.m.</b> How long is the trip?", ["3 hours 30 minutes", "2 hours 30 minutes", "2 hours 70 minutes", "3 hours 10 minutes"], 1, "Count up: 6:35 → 7:00 is 25 minutes. 7:00 → 9:00 is 2 hours. 9:00 → 9:05 is 5 minutes. 25 + 5 = 30 minutes, so <b>2 hours 30 minutes</b>.",
    ["6:35 to 9:35 would be 3 hours. 9:05 comes before that.", None, "70 minutes is more than an hour, and the minutes here add to 30, not 70.", "6:35 to 9:35 would be 3 hours, so the trip is less than 3 hours."]),
  F("Two skills. A water tank holds <b>12 gallons</b>. The crew drinks <b>3/4</b> of it. How many <b>quarts</b> do they drink?", un(V(Fr(3, 4) * 12 * 4, "36"), ["qt"]), "Step 1: 12 gallons = 48 quarts. Step 2: 3/4 × 48 = 144/4 = <b>36 quarts</b>.", NO_TWO, "12 gallons = 48 quarts.", PH_N),
  F("Week 11. In <b>“Close the gate,” Nadia whispered</b>, which word is the tag verb? Type it.", ["whispered"], "The tag is “Nadia whispered.” The verb <b>whispered</b> tells how she said it.", "Find the tag (who said it). Then find the verb in it.", "It tells how Nadia spoke."),
  M("Week 14. Kiara wrote: <b>Pelicans dive into the bay to scoop up fish. (Source: “Harbor Birds” by Lin Park)</b> She named the source. Is her note okay?", ["Yes. The citation makes copying fine.", "No. Copied words need quotation marks, even when the source is named.", "Yes. It is only one sentence.", "No. She should leave out the title."], 1, "She copied sentence 1 exactly, so the words need <b>quotation marks</b>. With the marks, it would be an honest quote.",
    ["The source is named, but the words still look like her own.", None, "The length does not matter. Copied words need quotation marks.", "Naming the title and author is the right thing to do. The missing piece is the quotation marks."], visual=PELICAN),
  F("Week 13. <b>“The stars are diamonds on black cloth”</b> says one thing IS another, with no like or as. Which tool is this? Type its name.", ["metaphor", "a metaphor"], "It is a <b>metaphor</b>. It means the stars look small, bright and sparkling.", "A simile uses like or as. This line does not.", "It starts with m-e-t."),
 ]}

STORY = "<b>At the Fence.</b> “The gate is open again,” Nadia said. Grandpa laughed. “That goat is as sneaky as a fox,” he said. First, they checked the garden. Next, they looked behind the barn. Finally, they found the goat asleep in the hay."
packet = {"title": "Unit 3 Review: Getting Ready for the Checkpoint", "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.", "items": [
  {"type": "bank", "words": ["weight", "mass", "tag verb", "literal", "rhythm", "free verse"]},
  {"type": "fill", "text": "1. Grams and kilograms measure ____________________.", "lines": 0},
  {"type": "fill", "text": "2. In “Run!” Dad yelled, the word yelled is the ____________________.", "lines": 0},
  {"type": "fill", "text": "3. A poem with no rhyme pattern is ____________________.", "lines": 0},
  {"type": "fill", "text": "4. Words that mean exactly what they say are ____________________.", "lines": 0},
  {"type": "fill", "text": "5. The beat you hear when a poem is read aloud is its ____________________.", "lines": 0}]},
 {"title": "Part 2: One problem from each week", "directions": "Show your work in the box. Fractions in simplest form. Use grid paper if you need more room.", "items": [
  boxes(["<b>6. Week 11:</b> A milk tester visits every 12 days. A barn inspector visits every 20 days. Both visited today. They will both visit again in ________ days.", "<b>7. Week 12:</b> Simplify 40/64 with the GCF.<br>GCF: ______&nbsp;&nbsp; 40/64 = ________", "<b>8. Week 13:</b> 3 × 2 5/6 = ________", "<b>9. Week 14:</b> 4 ft 8 in + 2 ft 9 in<br>= ______ ft ______ in"], "1.85"),
  {"type": "fill", "text": "10. Facts:&nbsp;&nbsp; 1 yd = ____ ft&nbsp;&nbsp; 1 lb = ____ oz&nbsp;&nbsp; 1 gal = ____ qt&nbsp;&nbsp; 1 km = ______ m", "lines": 0}]}],
 [{"title": "Part 3: Two skills at once", "directions": "For 11 and 12: a rope is 6 yards long. Andre uses 2/3 of it. Work in the boxes.", "items": [
  {"type": "fill", "lines": 0, "text": "<div style=\"display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;font-weight:normal\">" + "".join("<div class=\"bx\" style=\"height:1.25in;padding:4px 8px;font-size:14px;color:#5b6578\">" + t + "</div>" for t in ["Work for 11 and 12", "Work for 13", "Work for 14"]) + "</div>"},
  {"type": "fill", "text": "11. The rope is ________ feet long.&nbsp;&nbsp;&nbsp;12. Andre uses ________ feet.", "lines": 0},
  {"type": "fill", "text": "13. A sack holds 5 kilograms of beans. Killa cooks 3/10 of the sack. How many grams is that? ________", "lines": 0},
  {"type": "write", "text": "14. Dan says 4 × 2/5 = 8/20. What is the correct product? Why?", "lines": 1}]},
 {"title": "Part 4: Reading", "directions": "Read the story. Then answer.", "items": [
  {"type": "write", "text": "<div class=\"bx\" style=\"padding:6px 10px;font-weight:normal;font-size:15px;line-height:1.45\">" + STORY + "</div>", "lines": 0},
  {"type": "choice", "text": "15. “That goat is as sneaky as a fox” is a …", "options": ["simile", "metaphor", "hyperbole"]},
  {"type": "write", "text": "16. Copy the sentence Grandpa says. Use every quotation mark and comma.", "lines": 1},
  {"type": "write", "text": "17. Write the three transitions that show the order of the search.", "lines": 1},
  {"type": "choice", "text": "18. Kiara writes: Nadia said, “The gate is open again.” Kiara has written a …", "options": ["quote", "paraphrase", "plagiarism"]}]}]]}
V(math.lcm(12, 20), "60"); V(Fr(40, 64), "5/8"); V(math.gcd(40, 64), "8"); V(3 * Fr(17, 6), "8 1/2"); V(6 * 3, "18"); V(Fr(2, 3) * 18, "12"); V(Fr(3, 10) * 5000, "1500"); V(4 * Fr(2, 5), "1 3/5")

teacher = {
 "objective": "A review lesson for Pathways Checkpoint 3 (Week 15): no new skill. After a warm-up on his Lesson 9 misses (measurement conversions), Ethan reviews the math of Weeks 11 to 14 (27 min): factor pairs, prime and composite numbers, and LCM versus GCF story problems (Week 11); equivalent fractions, simplest form with the GCF, and improper fractions and mixed numbers (Week 12); multiplying a whole number, a fraction and a mixed number by a fraction with the same named steps (Week 13); customary, metric and time conversions (Week 14); two-skill problems (a fraction of an amount with a conversion or a subtraction); and one find-the-mistake item from each week. Reading review (15 min): punctuating dialogue and the tag verb (Week 11), the jobs of the sentences and transitions in a paragraph (Week 12), figurative language and rhyme in a poem (Week 13), and quote, paraphrase or plagiarism (Week 14). He learns 7 words for review day (weight, mass, tag verb, literal, figurative language, rhythm, free verse) and leaves with a plan for the Pathways Unit 3 Checkpoint on Monday.",
 "materials": [
  "The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
  "Whiteboard and marker (the four week numbers at 9:36; factor lists for 42 and 54 at 9:46; marks · jobs · tools · credit at 10:08)",
  "His 1-yard paper strip and gallon map from Lesson 9 (he brings them), plus a 12-inch ruler and plain paper in case he needs to make them again",
  "Grid paper and a colored pencil (an area model, only if Week 13 is his shakiest week)",
  "7 index cards (Word Power words; he finishes them Friday)",
  "Class slides 16 and 18 printed on paper before class (Loose Calves; Night on the Mountain), and two highlighters or colored pencils (Nadia's words and Grandpa's words; the rhyming words in the poem)",
  "Pencil and paper",
 ],
 "plan": [
  {"time": "0:00–0:02", "block": "9:30 · Hello: four places, eight skills", "do": "Class slide 1. He names one thing he remembers from the farm, the apartment build, the village and the port."},
  {"time": "0:02–0:06", "block": "9:32 · Warm-up: his Lesson 9 misses first", "do": "Class slide 2. Any item from his Lesson 9 missed list first, then 13 feet in inches, 144 ounces in pounds, 8 liters in milliliters and 2 hours 50 minutes in minutes."},
  {"time": "0:06–0:08", "block": "9:36 · What the Checkpoint checks", "do": "Class slide 3. Four weeks, eight skills, plus two-skill questions. He names his strongest and shakiest week; circle the shakiest on the whiteboard."},
  {"time": "0:08–0:11", "block": "9:38 · Word Power", "do": "Class slide 4. Seven words. He writes one on the front of each index card."},
  {"time": "0:11–0:16", "block": "9:41 · MATH (27 min) · Week 11: factors and multiples", "do": "Class slides 5–6. Factor pairs of 48; 71 prime, 87 composite; LCM of 10 and 15; GCF of 24 and 40. Then the 12-day and 16-day trucks, 45 apples and 60 muffins, and the prime ear tag."},
  {"time": "0:16–0:21", "block": "9:46 · Week 12: fractions", "do": "Class slides 7–8. 4/7 = 20/35; 42/54 = 7/9 with the GCF; 31/6 = 5 1/6; 4 3/7 = 31/7. Then 32/56, 41/9 and the fraction equivalent to 5/8."},
  {"time": "0:21–0:26", "block": "9:51 · Week 13: multiplying fractions", "do": "Class slides 9–10. 6 × 4/9, 3/5 × 5/12 and 3 × 1 5/6 with the step names. Then 12 × 3/8, 5/6 × 4/15 and the product greater than 6."},
  {"time": "0:26–0:31", "block": "9:56 · Week 14: measurement", "do": "Class slides 11–12. The facts on his yard strip and gallon map; 8 yards, 20 quarts, 3 h 25 min. Then 17 yards, 13 tons, and 3 pounds or 50 ounces."},
  {"time": "0:31–0:35", "block": "10:01 · Two skills at once", "do": "Class slide 13. He leads: 5/8 of a box of 48 tiles (18 still in the box), 3/4 of an 8-yard hose in feet (18), 3/8 of 4 kilograms in grams (1,500). He tells his two steps before he computes."},
  {"time": "0:35–0:38", "block": "10:05 · Find the mistake", "do": "Class slide 14. GCF mixed up with LCM, the remainder over the wrong denominator, the denominator multiplied (4 × 2/7), and 100 minutes in an hour. He names the week and proves each one."},
  {"time": "0:38–0:40", "block": "10:08 · READING (15 min) · Four skills", "do": "Class slide 15. Marks · jobs · tools · credit on the whiteboard; the five transition jobs."},
  {"time": "0:40–0:43", "block": "10:10 · Week 11: Loose Calves", "do": "Class slide 16. He reads with two voices and highlights each speaker. The correct punctuation, the tag verb (shouted) and why paragraph 2 starts a new line."},
  {"time": "0:43–0:46", "block": "10:13 · Week 12: Safe on the Site", "do": "Class slide 17. The job of each sentence; the off-topic sentence (4); what Also does; topic typed."},
  {"time": "0:46–0:50", "block": "10:16 · Week 13: Night on the Mountain", "do": "Class slide 18. He reads aloud and claps the rhythm. Simile, metaphor typed, and what the yawning village means. Rhyme scheme AABB."},
  {"time": "0:50–0:53", "block": "10:20 · Week 14: quote, paraphrase or plagiarism", "do": "Class slide 19. Six notes about the crane cab sorted. The trap: source named, words copied, no quotation marks."},
  {"time": "0:53–0:56", "block": "10:23 · Words from memory", "do": "Class slide 20. Mass, free verse, literal typed with no peeking."},
  {"time": "0:56–1:00", "block": "10:26 · Wrap-up + task list", "do": "Class slide 21. The Checkpoint game plan. Open the course page and read the task list; the Checkpoint is Monday."},
 ],
 "watch": [
  "<b>LCM or GCF (Week 11):</b> “together again” or “same day” means LCM (skip-count the bigger number); “greatest number of identical groups” means GCF (list factors). A factor can never be bigger than the number. Multiplying the two numbers gives a common multiple, but not always the least one.",
  "<b>Prime or composite (Week 11):</b> he tests 2, 3, 5 and 7 (digits adding to a multiple of 3 is the fast test). The Checkpoint uses numbers like 51, 57 and 91 that look prime.",
  "<b>Simplest form and mixed numbers (Week 12):</b> one division by the GCF, then “do they share any factor except 1?” The remainder goes over the SAME denominator. The Checkpoint's typed simplify question needs simplest form.",
  "<b>Multiplying fractions (Week 13):</b> a whole number multiplies only the numerator (4 × 2/7 = 8/7, not 8/28); two fractions multiply straight across; products are simplified. Multiplying by a fraction less than 1 gives less.",
  "<b>Conversions (Week 14):</b> “smaller unit, more of them” before every one. 16 ounces (not 12), 60 minutes (not 100), 100 centimeters (not 1,000).",
  "<b>Two-skill questions:</b> the Checkpoint's Mixed section has two-step problems that end in a different unit or ask what is LEFT (tiles left, feet from yards, grams from kilograms). He underlines the last words of the question.",
  "<b>Dialogue (Week 11):</b> comma or end mark INSIDE the closing quotation mark; a capital on the first spoken word; no comma after a question mark or exclamation point. The Checkpoint also asks for the dialogue tag and the tag verb by name.",
  "<b>Reading: best versus true.</b> On the paragraph, poem and source questions several choices are partly right. He reads all four before choosing. A note that names its source but copies the words with no quotation marks is still plagiarism.",
  "<b>The Checkpoint also has</b> a Fix the Sentence round (he retypes the sentence with the same words in the same order and fixes only capitals, punctuation or the one grammar mistake), a Writer's Notebook that earns XP only, and a Boss Challenge with one math and one reading question. It gives 2 tries, and only the first try earns points.",
 ],
 "packet_key": [
  {"item": "1", "answer": "mass"}, {"item": "2", "answer": "tag verb"}, {"item": "3", "answer": "free verse"}, {"item": "4", "answer": "literal"}, {"item": "5", "answer": "rhythm (weight is the extra choice)"},
  {"item": "6", "answer": "60 days. LCM of 12 and 20: skip-count by 20: 20, 40, 60. 12 goes into 60 (12 × 5)."},
  {"item": "7", "answer": "GCF 8. 40/64 = 5/8."},
  {"item": "8", "answer": "8 1/2. Change: 2 5/6 = 17/6. Multiply: 3 × 17/6 = 51/6. Simplify: 17/2. Mixed number: 8 1/2."},
  {"item": "9", "answer": "7 ft 5 in (6 ft 17 in; 17 in = 1 ft 5 in)"},
  {"item": "10", "answer": "1 yd = 3 ft, 1 lb = 16 oz, 1 gal = 4 qt, 1 km = 1,000 m"},
  {"item": "11", "answer": "18 feet (6 × 3)"},
  {"item": "12", "answer": "12 feet (2/3 × 18 = 36/3 = 12)"},
  {"item": "13", "answer": "1,500 grams (5 kilograms = 5,000 grams; 3/10 × 5,000 = 15,000/10 = 1,500)"},
  {"item": "14", "answer": "8/5 = 1 3/5. Four groups of fifths are still fifths, so only the numerator is multiplied: 4 × 2 = 8. (8/20 is just 2/5 again.)"},
  {"item": "15", "answer": "simile (it compares the goat to a fox with as)"},
  {"item": "16", "answer": "“That goat is as sneaky as a fox,” he said. (quotation marks around the spoken words, comma inside the closing mark)"},
  {"item": "17", "answer": "First, Next, Finally"},
  {"item": "18", "answer": "quote (exact words inside quotation marks, with the speaker named)"},
 ],
 "notes": "<b>For you only (do not share with Ethan):</b> this is a review lesson: no new skill, and the pace is one worked reminder and three questions for each week. The class opens with his Lesson 9 misses, as every lesson does, so Week 14 gets the warm-up and its own block. Before class, check his Lesson 9 Show What You Know score and his Lesson 6, 7 and 8 scores: the lowest of the four is his shakiest week, whatever he says on slide 3, and it gets the extra minute (take it from the week with his best score). If you run short, the sort on slide 19 can be done out loud in one minute. All 7 Word Power words are new as cards (none were cards in Lessons 1 to 9); he has met the ideas, and the Checkpoint uses several of the names. The poems, paragraphs and sources here are KCE practice texts written for this lesson (Sam Okoro and Lin Park are invented authors), with new numbers throughout; nothing is taken from the Checkpoint. The Checkpoint goes on Monday of his task list, after the after-class lesson, Practice and both Packet pages. If he is clearly ready (Lesson 9 at 85 or more, and the two-skill problems and the find-the-mistake round right on the first try), you can let him start the Checkpoint at the end of class and keep Monday as his retake day. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes); it ends with Show What You Know (10 questions: 6 math and 4 reading, labeled by week, with one two-skill problem; 3 different sets for retakes; he needs 85). If he scores under 85, look at the Formspree missed list: the questions are labeled Week 11, Week 12, Week 13, Week 14 and Two skills, so review that lesson's after-class lesson with him (Lesson 6 for Week 11, Lesson 7 for Week 12, Lesson 8 for Week 13, Lesson 9 for Week 14) before he retakes. <b>The Checkpoint:</b> every section is tagged with its week, so a miss shows which week to review. If his total is under 85, his Tuesday task is to review the lowest week and retake it; look at his result at the start of Lesson 11. The Checkpoint also has a paper Pre-Lesson Warm-Up and Post-Lesson Challenge (the Pre/Post sheet); his task list tells him to print it first. The Optional Social Studies link is self-paced and never blocks his next lesson. This review revisits four Florida B.E.S.T. promotion skills: multiply and divide fractions (MA.5.FR.2.2, 2.3, 2.4), convert measurement units (MA.5.M.1.1), figurative language and poetry (ELA.5.R.1.4, ELA.5.R.3.1) and using and citing sources (ELA.5.C.4.1).",
}
CP = PW + "week15/checkpoint.html"
tasks = [
 "Wednesday (after class): do the <a href=\"lesson-10.html\">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.",
 "Thursday: do the <a href=\"practice-10.html\">Practice</a> set. Work every problem on paper, and check for simplest form and the right unit.",
 "Friday: print the <a href=\"packet-10.html\">Packet</a> and do <b>page 1</b>. Then, on your index cards, write these 7 words and what they mean from memory: <b>weight, mass, tag verb, literal, figurative language, rhythm, free verse</b>. Check your cards on the Word Power slide.",
 "Saturday: do <b>page 2</b> of the <a href=\"packet-10.html\">Packet</a>. Sunday: do the <a href=\"practice-10.html\">Practice</a> set again. You get a new set of questions. Try to get every one right on the first try.",
 "Monday: do the <a href=\"" + CP + "\" target=\"_blank\">Pathways Unit 3 Checkpoint</a>. Print the Pre/Post sheet and do page 1 before you start. Work every math problem on paper and check every typed answer. Aim for 85. If it is locked, type 1111.",
 "Tuesday: if your Checkpoint score is under 85, look at which week was lowest, redo that part of the <a href=\"lesson-10.html\">after-class lesson</a>, then retake the Checkpoint. If you got 85 or more, take Tuesday off. You earned it!",
]
also = [
 {"label": "Pathways Week 15: Unit 3 Checkpoint (Checkpoint 3)", "url": CP, "how": "Do this on Monday (it is on your task list), after the after-class lesson, the Practice set and both Packet pages. Print the Pre/Post sheet and do page 1 first. Work each problem on paper and check every typed answer. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
 {"label": "OPTIONAL · Social Studies Week 9: The Constitution and Three Branches", "url": PW + "week9/socialstudies.html", "how": OPT},
]
L = {"student": "ethan", "n": 10, "title": TITLE,
 "goal": "I can use every Unit 3 skill (factors and multiples, fractions, multiplying fractions, measurement conversions and four reading and writing skills) to get ready for the Unit 3 Checkpoint.",
 "card": {"desc": "You review all of Unit 3 (Pathways Weeks 11–14): factors, multiples, <b>LCM and GCF</b>; equivalent fractions, simplest form and mixed numbers; <b>multiplying fractions</b>; and <b>measurement conversions</b>, plus two-step problems that use two skills at once. In reading you review <b>dialogue</b>, paragraphs and transitions, <b>figurative language</b>, and quoting and paraphrasing. You start with a warm-up on Lesson 9. It gets you ready for the Pathways <b>Unit 3 Checkpoint</b> (Week 15)."},
 "win": "You reviewed all eight Unit 3 skills, from the dairy farm to the port. You're ready for the Checkpoint!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher, "tasks": tasks, "also": also}
if __name__ == "__main__":
    save(L)
