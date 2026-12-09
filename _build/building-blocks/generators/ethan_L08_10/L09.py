import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from L09_teach import *

def src(title, by, body, tag="Practice source"):
    return P("<span style=\"font-size:15px;color:#5b6578\">" + tag + "</span><br><b>" + title + "</b><br>by " + by + "<br>" + body)
BUOY = src("Channel Markers", "the Bay Boating Club", "(1) Red and green floating markers called buoys show boat captains where the deep water is. (2) Ships stay between the markers so they do not get stuck in shallow water. (3) Many buoys have lights on top so sailors can find them at night.", "Another source")
FORK = src("The Mighty Forklift", "Jordan Ellis · Dock Life Magazine", "(1) A forklift is a small truck with two metal arms called forks. (2) The forks slide under a wooden platform called a pallet and lift it off the ground. (3) With a forklift, one driver can move a load that is far too heavy to carry by hand.")
DREDGE = src("Digging Under Water", "the Coastal Science Club", "(1) Sand and mud slowly pile up on the bottom of a harbor. (2) A machine called a dredge scoops the sand and mud out of the way. (3) Dredging keeps the channel deep enough for large ships.")
MOOR = src("Tying Up a Ship", "Rosa Calloway · Bay Explorer Magazine", "(1) Thick ropes called mooring lines hold a ship to the dock. (2) Workers loop the lines over strong metal posts called bollards. (3) The lines keep the ship from drifting away with the wind and the tide.")
BOX = src("Boxes That Fit Everywhere", "the Harbor Kids Learning Team", "(1) Shipping containers are built in standard sizes, so they stack neatly like blocks. (2) The same container can ride on a ship, a train and a truck. (3) Workers do not have to unpack it each time it changes vehicles.")

slides = [
 {"type": "hello", "title": "Cargo Day at PortMiami: On Your Own", "text": "In class you converted lengths, weights, capacities and times, and you learned the honest ways to use a source. Now you do it on your own. Keep paper, a pencil and your gallon map next to you. Work every problem on paper first.", "visual": EM("🚢🏗️📏📝")},
 {"type": "talk", "kick": "Say it", "title": "Explain it out loud", "text": "Say these to a grown-up, or say them out loud to yourself.",
  "prompts": ["When do you multiply to convert? When do you divide?", "Why is 3 yards longer than 100 inches?", "What are the four steps of the plan for a multi-step problem?", "How is a quote different from a paraphrase? What do they both need?"],
  "starters": ["I multiply when … and I divide when …", "3 yards = … inches, so …", "Unit, … , … , …", "A quote uses … but a paraphrase … They both …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Review your words", "text": "Say the meaning out loud first. Then flip the card to check yourself.", "words": MATH_WORDS + READ_WORDS},
 {"type": "learn", "kick": "Remember", "title": "The facts and the plan", "text": "Read each fact out loud. Then follow the plan.",
  "visual": BT("Unit · Convert · Solve · Check", "smaller unit: multiply · bigger unit: divide"),
  "steps": [
   {"text": "<b>Length:</b> 1 foot = 12 inches. 1 yard = 3 feet = 36 inches. <b>Weight:</b> 1 pound = 16 ounces. 1 ton = 2,000 pounds."},
   {"text": "<b>Capacity:</b> 1 gallon = 4 quarts. 1 quart = 2 pints. 1 pint = 2 cups. <b>Time:</b> 1 hour = 60 minutes."},
   {"text": "<b>Metric:</b> 1 meter = 100 centimeters. 1 kilometer = 1,000 meters. 1 kilogram = 1,000 grams. 1 liter = 1,000 milliliters."},
   {"text": "<b>The plan:</b> a cooler holds 5 gallons. Andre fills 1-pint bottles from it. How many bottles? <b>Unit:</b> bottles (pints). <b>Convert:</b> 5 gallons = 20 quarts = 40 pints. <b>Solve:</b> <b>" + V(5 * 4 * 2, "40") + " bottles</b>. <b>Check:</b> pints are smaller than gallons, so a bigger number makes sense."},
   {"text": "<b>Regroup:</b> 2 h 50 min + 1 h 25 min = 3 h 75 min. 75 minutes = 1 hour 15 minutes, so the total is <b>4 h 15 min</b>."},
  ],
  "tip": "Regroup at 60 for minutes and at 12 for inches."},
 {"type": "tap", "kick": "Try it", "title": "Inches, feet and yards", "text": "Smaller unit: multiply. Bigger unit: divide.",
  "items": [
   F("The flagpole at Gate 2 stands <b>14 feet</b> high. How high is that in <b>inches</b>?", un(V(14 * 12, "168"), ["in"]), "Feet to inches is big to small: multiply. 14 × 12 = <b>168 inches</b>.", NO_BS, "1 foot = 12 inches.", PH_N),
   F("A safety net stretches <b>45 feet</b> along the dock. How many <b>yards</b> does it stretch?", un(V(45 // 3, "15"), ["yd"]), "Feet to yards is small to big: divide. 45 ÷ 3 = <b>15 yards</b>.", NO_SB, "3 feet = 1 yard.", PH_N),
   M("One chain is <b>4 yards</b> long. Another chain is <b>13 feet</b> long. Which chain is longer, and why?", ["The 13-foot chain, because 4 yards = 12 feet and 13 is greater than 12", "The 4-yard chain, because yards are bigger than feet", "The 4-yard chain, because 4 yards = 16 feet", "They are equal, because 4 × 3 = 13"], 0, "Convert so the units match: 4 yards = 4 × 3 = <b>" + V(4 * 3, "12") + " feet</b>. 13 feet is longer than 12 feet.",
     [None, "A yard is a bigger unit, but you have to convert before you compare the amounts.", "1 yard is 3 feet, not 4. 4 × 3 = 12.", "4 × 3 = 12, not 13."]),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Weight and capacity", "text": "Use your gallon map.",
  "items": [
   F("The scale reads <b>15 pounds</b> for a crate of avocados. What is that weight in <b>ounces</b>?", un(V(15 * 16, "240"), ["oz"]), "Pounds to ounces is big to small: multiply. 15 × 16 = <b>240 ounces</b>.", NO_BS, "1 pound = 16 ounces.", PH_N),
   F("A bucket of paint weighs <b>160 ounces</b>. How many <b>pounds</b> is that?", un(V(160 // 16, "10"), ["lb"]), "Ounces to pounds is small to big: divide. 160 ÷ 16 = <b>10 pounds</b>.", NO_SB, "16 ounces = 1 pound.", PH_N),
   M("A fuel can for the forklift holds <b>9 gallons</b>. How many <b>quarts</b> does it hold?", ["18 quarts", "13 quarts", V(9 * 4, "36") + " quarts", "72 quarts"], 2, "Gallons to quarts is big to small: multiply. 9 × 4 = <b>36 quarts</b>.",
     ["That uses 2. There are 4 quarts in a gallon.", "That adds 9 + 4. Multiply 9 × 4.", None, "That is the number of pints (9 × 8). The question asks for quarts."]),
   F("How many <b>cups</b> are in <b>4 gallons</b>?", un(V(4 * 16, "64"), ["c"]), "4 gallons = 16 quarts. 16 quarts = 32 pints. 32 pints = <b>64 cups</b>. (Or 4 × 16 = 64.)", "Go one step at a time on your gallon map: gallons to quarts, quarts to pints, pints to cups.", "1 gallon = 16 cups.", PH_N),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Metric conversions", "text": "Which fact: 100 or 1,000?",
  "items": [
   F("Ms. Raman's chart lists a conveyor belt at <b>25 meters</b>. What is its length in <b>centimeters</b>?", num(V(25 * 100, "2500") and 2500), "Meters to centimeters is big to small: multiply. 25 × 100 = <b>2,500 centimeters</b>.", NO_BS, "1 meter = 100 centimeters.", PH_N),
   F("A drum holds <b>13,000 milliliters</b> of oil. How many <b>liters</b> is that?", un(V(13000 // 1000, "13"), ["L"]), "Milliliters to liters is small to big: divide. 13,000 ÷ 1,000 = <b>13 liters</b>.", NO_SB, "1,000 milliliters = 1 liter.", PH_N),
   M("A cargo label lists a crate of pineapples at <b>16 kilograms</b>. How many <b>grams</b> is that?", ["160 grams", "1,600 grams", "160,000 grams", n(16 * 1000) + " grams"], 3, "Kilograms to grams is big to small: multiply. Kilo- means 1,000: 16 × 1,000 = <b>16,000 grams</b>.",
     ["That uses 10. 1 kilogram = 1,000 grams.", "That uses 100. Kilo- means 1,000.", "That uses 10,000. 1 kilogram = 1,000 grams.", None]),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Time, mixed units and multi-step jobs", "text": "Unit · Convert · Solve · Check.",
  "items": [
   F("How many minutes are in <b>5 hours 15 minutes</b>?", un(V(5 * 60 + 15, "315"), ["min"]), "5 hours = 5 × 60 = 300 minutes. Add the extra 15: <b>315 minutes</b>.", "Change the hours to minutes (× 60). Then add the extra minutes.", "5 × 60 = 300.", PH_N),
   M("Two boards are <b>4 ft 9 in</b> and <b>6 ft 8 in</b> long. How long are they end to end? Choose the answer that is fully regrouped.", ["10 ft 5 in", "11 ft 7 in", "11 ft 5 in", "10 ft 17 in"], 2, "Feet: 4 + 6 = 10. Inches: 9 + 8 = 17. 17 inches = 1 ft 5 in, so the total is <b>11 ft 5 in</b>.",
     ["The extra foot from the inches got lost. 10 ft + 1 ft 5 in = 11 ft 5 in.", "Regroup 12 inches, not 10: 17 in = 1 ft 5 in.", None, "That is the right amount, but 17 inches is more than a foot. Regroup 12 inches as 1 foot."]),
   F("An inspector spends <b>4 minutes</b> on each of <b>30 trucks</b> at the gate. How many <b>hours</b> does she spend in all?", un(V(30 * 4 // 60, "2"), ["hr"]), "Solve: 30 × 4 = 120 minutes. Convert: 120 ÷ 60 = <b>2 hours</b>.", NO_MS, "30 × 4 = 120 minutes.", PH_N),
   F("A delivery truck is loaded with <b>4 tons</b> of avocados in <b>25-pound</b> boxes. How many boxes does it carry?", [V(4 * 2000 // 25, "320"), "320 boxes"], "Unit: boxes. Convert: 4 tons = 8,000 pounds. Solve: 8,000 ÷ 25 = <b>320 boxes</b>. Check: 320 × 25 = 8,000. ✅", NO_MS, "4 tons = 8,000 pounds.", PH_N),
  ]},
 {"type": "tap", "kick": "Read", "title": "Channel Markers", "text": "Read the source. Then answer.", "visual": BUOY,
  "items": [
   M("Mateo wrote: <b>The Bay Boating Club says, “Many buoys have lights on top so sailors can find them at night.”</b> What is this?", ["A paraphrase: it uses Mateo's own words", "Plagiarism: it copies the source", "A quote: exact words inside quotation marks, with the source named", "A citation: it only names the source"], 2, "The words match sentence 3 exactly, they are inside quotation marks, and the source is named. That is a <b>quote</b>.",
     ["These are the source's exact words, not Mateo's.", "Copying is honest when the words are in quotation marks and the source is named.", None, "A citation names the title and author. This sentence also gives the exact words."]),
   M("Which is the BEST paraphrase of sentence 2?", ["Ships stay between the markers so they do not get stuck.", "According to the Bay Boating Club, a ship keeps to the water between the buoys, where it is deep enough to float safely.", "The Bay Boating Club says ships should sail outside the markers.", "The Bay Boating Club says buoys are red and green."], 1, "It keeps the meaning (stay between the buoys to stay in deep water), uses new words and a new pattern, and names the source.",
     ["That copies the source's words in a row and names no source.", None, "That changes the meaning. Ships stay BETWEEN the markers.", "That is a different fact, from sentence 1."]),
   F("Kiara copied sentence 1 word for word. She used no quotation marks and named no source. What is the word for this?", ["plagiarism"], "Using someone's words without credit is <b>plagiarism</b>.", "It is the dishonest way to use a source.", "It starts with p-l-a-g."),
  ]},
 {"type": "tap", "kick": "Try it", "title": "Research detective", "text": "Read every choice.", "visual": BUOY,
  "items": [
   M("Which note cites the source the right way?", ["Source: a boating paper", "Source: the internet", "Source: I learned it in class", "Source: “Channel Markers” by the Bay Boating Club"], 3, "A citation gives the <b>title</b> and the <b>author or organization</b>.",
     ["It does not give the title or who wrote it.", "The internet is not a title or an author.", "A reader could never find that source.", None]),
   M("Kiara's research question is <b>“How do ships find the channel in the dark?”</b> Which sentence is MOST relevant?", ["Sentence 3: many buoys have lights on top.", "Sentence 1: buoys are red and green.", "Sentence 2: ships stay between the markers.", "The title: Channel Markers."], 0, "Her question is about the DARK. <b>Sentence 3</b> tells that buoys have lights so sailors can find them at night.",
     [None, "Colors are hard to see in the dark. Look for the fact about night.", "That tells where ships sail, not how they find the way at night.", "The title names the topic. It does not answer the question."]),
   M("Noor wrote: <b>Ships stay between the markers so they do not get stuck in shallow water. (Source: “Channel Markers” by the Bay Boating Club)</b> She named the source. Is her note okay?", ["Yes. Once the source is named, any words may be copied.", "No. Copied words need quotation marks, even when the source is named.", "No. A report may not contain any of an author's words.", "Yes. It is only one sentence."], 1, "She copied the exact words, so they need <b>quotation marks</b>. With the marks, her note would be an honest quote.",
     ["The source is named, but the words still look like her own. Exact words need quotation marks.", None, "You may use exact words: put them in quotation marks and name the source.", "The length does not matter. Copied words need quotation marks."]),
  ]},
 {"type": "tap", "kick": "Word Power", "title": "Use your words", "text": "Type the word from memory.",
  "items": [
   F("How much a container can hold is called its ________.", ["capacity"], "It is the container's <b>capacity</b>.", "A cooler has a ________ of 5 gallons.", "It starts with c-a-p."),
   F("The time that passes from the start of a job to the end is the ________ time.", ["elapsed", "elapsed time"], "It is the <b>elapsed</b> time.", "From 7:45 to 11:10 it is 3 hours 25 minutes.", "It starts with e-l-a."),
   F("Meters, kilograms and liters are all units in the ________ system.", ["metric", "metric system"], "They belong to the <b>metric</b> system.", "It is the system built on 10, 100 and 1,000.", "It starts with m-e-t."),
   F("A fact that helps answer your research question is ________.", ["relevant"], "It is <b>relevant</b>.", "It means connected to your topic.", "It starts with r-e-l."),
  ]},
 {"type": "recall", "kick": "Remember", "title": "Lessons 7 and 8", "text": "Keep these skills sharp.",
  "items": [
   F("Lesson 8: <b>5/9 × 3/10 = ____</b> Type it in simplest form.", [V(Fr(5, 9) * Fr(3, 10), "1/6")], "5 × 3 = 15 and 9 × 10 = 90, so 15/90. The GCF of 15 and 90 is 15. <b>1/6</b>", "Multiply the numerators. Multiply the denominators. Then divide both by the GCF.", "5 × 3 = 15 and 9 × 10 = 90.", PH_F),
   F("Lesson 8: <b>4 × 2 3/8 = ____</b> Type a mixed number in simplest form.", mx(V(4 * Fr(19, 8), "9 1/2")), "Change: 2 3/8 = 19/8. Multiply: 4 × 19/8 = 76/8. Simplify with the GCF, 4: 19/2. Mixed number: <b>9 1/2</b>", "Change · Multiply · Simplify · Mixed number.", "2 3/8 = 19/8.", PH_M),
   F("Lesson 7: change <b>38/6</b> to a mixed number in simplest form.<br><b>38/6 = ____</b>", mx(V(Fr(38, 6), "6 1/3")), "38 ÷ 6 = 6 R2, so 6 2/6. Simplify the fraction part: 2/6 = 1/3. <b>6 1/3</b>", "Divide the numerator by the denominator. Then simplify the fraction part.", "38 ÷ 6 = 6 R2.", PH_M),
  ]},
]

QP = ["A quote: it names the author", "A paraphrase: her own words, no quotation marks, and the source is named", "Plagiarism: it copies the article word for word", "A quote: it uses the word explains"]
set1 = [
 F("A gangway is <b>16 feet</b> long. How many <b>inches</b> long is it?", un(V(16 * 12, "192"), ["in"]), "Feet to inches is big to small: multiply. 16 × 12 = <b>192 inches</b>.", NO_BS, "1 foot = 12 inches.", PH_N),
 F("Mr. Alvarez weighs a sack of plantains: <b>11 pounds</b>. How many <b>ounces</b> is that?", un(V(11 * 16, "176"), ["oz"]), "Pounds to ounces is big to small: multiply. 11 × 16 = <b>176 ounces</b>.", NO_BS, "1 pound = 16 ounces.", PH_N),
 F("A water tank holds <b>18,000 milliliters</b>. How many <b>liters</b> is that?", un(V(18000 // 1000, "18"), ["L"]), "Milliliters to liters is small to big: divide. 18,000 ÷ 1,000 = <b>18 liters</b>.", NO_SB, "1,000 milliliters = 1 liter.", PH_N),
 M("A pipe that is <b>5 ft 7 in</b> long is bolted to a pipe that is <b>2 ft 9 in</b> long. What is the total length? Choose the answer that is fully regrouped.", ["7 ft 16 in", "8 ft 6 in", "8 ft 4 in", "7 ft 4 in"], 2, "Feet: 5 + 2 = 7. Inches: 7 + 9 = 16. 16 inches = 1 ft 4 in, so the total is <b>8 ft 4 in</b>.",
   ["That is the right amount, but 16 inches is more than a foot. Regroup 12 inches as 1 foot.", "Regroup 12 inches, not 10: 16 in = 1 ft 4 in.", None, "The extra foot from the inches got lost. 7 ft + 1 ft 4 in = 8 ft 4 in."]),
 F("How many minutes are in <b>2 hours 35 minutes</b>?", un(V(2 * 60 + 35, "155"), ["min"]), "2 hours = 2 × 60 = 120 minutes. Add the extra 35: <b>155 minutes</b>.", "Change the hours to minutes (× 60). Then add the extra minutes.", "2 × 60 = 120.", PH_N),
 F("A flatbed truck hauls <b>2 tons</b> of pineapples in <b>50-pound</b> boxes. How many boxes is that?", [V(2 * 2000 // 50, "80"), "80 boxes"], "Unit: boxes. Convert: 2 tons = 4,000 pounds. Solve: 4,000 ÷ 50 = <b>80 boxes</b>. Check: 80 × 50 = 4,000. ✅", NO_MS, "2 tons = 4,000 pounds.", PH_N),
 M("Kiara wrote: <b>Jordan Ellis explains that a forklift's two metal arms go beneath a pallet and raise it up.</b> What is this?", QP, 1, "Kiara tells the idea of sentence 2 in new words, with no quotation marks, and she names the author. That is a <b>paraphrase</b>.",
   ["Naming the author does not make a quote. A quote has the exact words inside quotation marks.", None, "Her words are different from the article's words, and she gives credit.", "The word explains does not make a quote. Look for quotation marks around exact words."], visual=FORK),
 M("Which sentence quotes sentence 1 correctly?", ["Jordan Ellis writes “A forklift is a small truck with two metal arms called forks.”", "Jordan Ellis writes, “a forklift is a small truck with two metal arms called forks”.", "Jordan Ellis writes, A forklift is a small truck with two metal arms called forks.", "Jordan Ellis writes, “A forklift is a small truck with two metal arms called forks.”"], 3, "A comma after the tag, quotation marks around the exact words, a capital on the first quoted word, and the period inside the closing quotation mark.",
   ["The comma after the tag is missing.", "The first quoted word needs a capital, and the period belongs inside the closing quotation mark.", "The quotation marks are missing.", None], visual=FORK),
 M("Mateo's research question is <b>“Why are forklifts useful on a dock?”</b> Which fact is MOST relevant?", ["With a forklift, one driver can move a load that is far too heavy to carry by hand.", "The two metal arms are called forks.", "A pallet is a wooden platform.", "The article is from Dock Life Magazine."], 0, "His question asks WHY forklifts are useful. The fact that <b>one driver can move a very heavy load</b> answers it.",
   [None, "That names a part. It does not tell why forklifts are useful.", "That tells what a pallet is, not why forklifts are useful.", "That is part of the citation, not an answer to the question."], visual=FORK),
 F("Kiara copies a sentence from a website into her report as if she wrote it herself. The word for this is ________.", ["plagiarism"], "Using someone else's words without credit is <b>plagiarism</b>.", "It is the dishonest way to use a source.", "It starts with p-l-a-g."),
]
set2 = [
 F("Andre measures <b>51 feet</b> of anchor chain. How many <b>yards</b> of chain is that?", un(V(51 // 3, "17"), ["yd"]), "Feet to yards is small to big: divide. 51 ÷ 3 = <b>17 yards</b>.", NO_SB, "3 feet = 1 yard.", PH_N),
 F("The break room tank is filled with <b>7 gallons</b> of lemonade. How many <b>quarts</b> of lemonade is that?", un(V(7 * 4, "28"), ["qt"]), "Gallons to quarts is big to small: multiply. 7 × 4 = <b>28 quarts</b>.", NO_BS, "1 gallon = 4 quarts.", PH_N),
 F("The ship channel is <b>14 kilometers</b> long. How many <b>meters</b> long is it?", num(V(14 * 1000, "14000") and 14000), "Kilometers to meters is big to small: multiply. 14 × 1,000 = <b>14,000 meters</b>.", NO_BS, "1 kilometer = 1,000 meters.", PH_N),
 M("A ship starts unloading at <b>7:40 a.m.</b> and is empty at <b>10:15 a.m.</b> What is the elapsed time?", ["2 hours 35 minutes", "3 hours 35 minutes", "2 hours 25 minutes", "3 hours 25 minutes"], 0, "Count up: 7:40 → 8:00 is 20 minutes. 8:00 → 10:00 is 2 hours. 10:00 → 10:15 is 15 minutes. 20 + 15 = 35 minutes, so <b>2 hours 35 minutes</b>.",
   [None, "7:40 to 10:40 would be 3 hours. 10:15 comes before that.", "Count the minutes again: 20 minutes to get to 8:00, plus 15 more after 10:00.", "7:40 to 10:40 would be 3 hours, so the answer is less than 3 hours."]),
 F("How many minutes are in <b>4 hours 20 minutes</b>?", un(V(4 * 60 + 20, "260"), ["min"]), "4 hours = 4 × 60 = 240 minutes. Add the extra 20: <b>260 minutes</b>.", "Change the hours to minutes (× 60). Then add the extra minutes.", "4 × 60 = 240.", PH_N),
 F("Aunt Guerline's crane lifts one container every <b>4 minutes</b>. How many containers does it lift in <b>3 hours</b>?", [V(3 * 60 // 4, "45"), "45 containers"], "Unit: containers. Convert: 3 hours = 180 minutes. Solve: 180 ÷ 4 = <b>45 containers</b>. Check: 45 × 4 = 180. ✅", NO_MS, "3 hours = 180 minutes.", PH_N),
 M("Mateo wrote this in his report: <b>Sand and mud slowly pile up on the bottom of a harbor.</b> He used no quotation marks and named no source. What is this?", ["A quote: the words match the source", "A paraphrase: it is about the same idea", "Plagiarism: copied words with no quotation marks and no credit", "A citation: it tells where the fact came from"], 2, "The words are copied exactly from sentence 1, with no quotation marks and no source. That is <b>plagiarism</b>.",
   ["A quote needs quotation marks and the name of the source.", "A paraphrase uses your own words. These are the source's exact words.", None, "A citation names the title and author. This note names nothing."], visual=DREDGE),
 M("Which is the BEST paraphrase of sentence 3 of “Digging Under Water”?", ["Dredging keeps the channel deep enough for ships.", "The Coastal Science Club explains that clearing out sand and mud lets big ships keep using the channel.", "The Coastal Science Club says dredging makes the harbor wider for small boats.", "The Coastal Science Club says sand piles up in a harbor."], 1, "It keeps the meaning (dredging keeps the channel usable for big ships), uses new words and a new pattern, and names the source.",
   ["That copies the source's words in a row and names no source.", None, "That changes the meaning. The source says DEEP enough for LARGE ships.", "That is a different fact, from sentence 1."], visual=DREDGE),
 M("Which note cites this source the right way?", ["Source: a science website", "Source: some club wrote it", "Source: I read it at school", "Source: “Digging Under Water” by the Coastal Science Club"], 3, "A citation gives the <b>title</b> and the <b>author or organization</b>.",
   ["It does not give the title or who wrote it.", "A citation needs the real title and the real name of the organization.", "A reader could never find that source.", None], visual=DREDGE),
 F("An author's exact words, copied inside quotation marks, are called a ________.", ["quote", "a quote", "quotation", "a quotation"], "They are a <b>quote</b> (also called a quotation).", "It has quotation marks around it.", "It starts with q-u-o."),
]
set3 = [
 F("A cargo door opening measures <b>132 inches</b> from top to bottom. How many <b>feet</b> is that?", un(V(132 // 12, "11"), ["ft"]), "Inches to feet is small to big: divide. 132 ÷ 12 = <b>11 feet</b>.", NO_SB, "12 inches = 1 foot.", PH_N),
 F("A toolbox weighs <b>128 ounces</b>. How many <b>pounds</b> is that?", un(V(128 // 16, "8"), ["lb"]), "Ounces to pounds is small to big: divide. 128 ÷ 16 = <b>8 pounds</b>.", NO_SB, "16 ounces = 1 pound.", PH_N),
 F("The label on a crate of bananas reads <b>19 kilograms</b>. How many <b>grams</b> is that?", num(V(19 * 1000, "19000") and 19000), "Kilograms to grams is big to small: multiply. 19 × 1,000 = <b>19,000 grams</b>.", NO_BS, "1 kilogram = 1,000 grams.", PH_N),
 M("Two boards are <b>3 ft 8 in</b> and <b>5 ft 11 in</b> long. How long are they end to end? Choose the answer that is fully regrouped.", ["9 ft 9 in", "9 ft 7 in", "8 ft 19 in", "8 ft 7 in"], 1, "Feet: 3 + 5 = 8. Inches: 8 + 11 = 19. 19 inches = 1 ft 7 in, so the total is <b>9 ft 7 in</b>.",
   ["Regroup 12 inches, not 10: 19 in = 1 ft 7 in.", None, "That is the right amount, but 19 inches is more than a foot. Regroup 12 inches as 1 foot.", "The extra foot from the inches got lost. 8 ft + 1 ft 7 in = 9 ft 7 in."]),
 F("How many minutes are in <b>3 hours 55 minutes</b>?", un(V(3 * 60 + 55, "235"), ["min"]), "3 hours = 3 × 60 = 180 minutes. Add the extra 55: <b>235 minutes</b>.", "Change the hours to minutes (× 60). Then add the extra minutes.", "3 × 60 = 180.", PH_N),
 F("A <b>6-yard</b> length of chain is cut into sections <b>24 inches</b> long. How many sections are there?", [V(6 * 36 // 24, "9"), "9 sections"], "Unit: sections. Convert: 6 yards = 6 × 36 = 216 inches. Solve: 216 ÷ 24 = <b>9 sections</b>. Check: 9 × 24 = 216. ✅", NO_MS, "6 yards = 216 inches.", PH_N),
 M("Kiara wrote: <b>Rosa Calloway writes, “Thick ropes called mooring lines hold a ship to the dock.”</b> What is this?", ["A paraphrase: it uses Kiara's own words", "Plagiarism: it copies the article", "A citation: it only names the source", "A quote: exact words inside quotation marks, with the author named"], 3, "The words match sentence 1 exactly, they are inside quotation marks, and the author is named. That is a <b>quote</b>.",
   ["These are the article's exact words, not Kiara's.", "Copying is honest when the words are in quotation marks and the source is named.", "A citation names the title and author. This sentence also gives the exact words.", None], visual=MOOR),
 M("Which is the BEST paraphrase of sentence 3 of “Tying Up a Ship”?", ["Rosa Calloway explains that mooring lines stop wind and moving water from carrying a ship off.", "The lines keep the ship from drifting away.", "Rosa Calloway says the wind and the tide push ships toward the dock.", "Rosa Calloway says bollards are metal posts."], 0, "It keeps the meaning (the lines stop the ship from floating away), uses new words and a new pattern, and names the author.",
   [None, "That copies the source's words in a row and names no source.", "That changes the meaning. The lines keep the ship from drifting AWAY.", "That is a different fact, from sentence 2."], visual=MOOR),
 M("Noor wrote: <b>Workers loop the lines over strong metal posts called bollards. (Source: “Tying Up a Ship” by Rosa Calloway)</b> She named the source. Is her note okay?", ["Yes. The citation makes copying fine.", "Yes. One sentence is short enough to copy.", "No. Copied words need quotation marks, even when the source is named.", "No. She should leave out the author's name."], 2, "She copied sentence 2 exactly, so the words need <b>quotation marks</b>. With the marks, it would be an honest quote.",
   ["The source is named, but the words still look like her own. Exact words need quotation marks.", "The length does not matter. Copied words need quotation marks.", None, "Naming the author is the right thing to do. The missing piece is the quotation marks."], visual=MOOR),
 F("Mateo reads a fact, closes the book, and writes the idea in his own words with the source named. He has written a ________.", ["paraphrase", "a paraphrase"], "An idea told again in your own words is a <b>paraphrase</b>.", "It is the opposite of copying the exact words.", "It starts with p-a-r-a."),
]
slides.append({"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]})

practice = {"intro": "Three tries on each one. Only your first try counts. Work every problem on paper first. Before you type, ask: should my number be bigger or smaller than the one I started with?",
 "questions": [
  F("Lesson 8 review. <b>6 × 5/9 = ____</b> Type a mixed number in simplest form.", mx(V(6 * Fr(5, 9), "3 1/3")), "Multiply: 6 × 5 = 30, so 30/9. Simplify with the GCF, 3: 10/3. Mixed number: <b>3 1/3</b>", "Multiply the whole number by the numerator. Keep the denominator. Then simplify and change to a mixed number.", "6 × 5 = 30, so start with 30/9.", PH_M),
  F("Lesson 8 review. <b>3/4 × 1 3/5 = ____</b> Type a mixed number in simplest form.", mx(V(Fr(3, 4) * Fr(8, 5), "1 1/5")), "Change: 1 3/5 = 8/5. Multiply: 3/4 × 8/5 = 24/20. Simplify with the GCF, 4: 6/5. Mixed number: <b>1 1/5</b>", "Change · Multiply · Simplify · Mixed number.", "1 3/5 = 8/5.", PH_M),
  F("Lesson 7 review. Simplify in one step with the GCF: <b>48/64 = ____</b>", [V(Fr(48, 64), "3/4")], "The GCF of 48 and 64 is 16. 48 ÷ 16 = 3 and 64 ÷ 16 = 4. <b>3/4</b>", "Find the greatest common factor of 48 and 64. Divide both by it.", "The GCF is 16.", PH_F),
  F("A truck trailer is <b>18 feet</b> long. How many <b>inches</b> long is it?", un(V(18 * 12, "216"), ["in"]), "Feet to inches is big to small: multiply. 18 × 12 = <b>216 inches</b>.", NO_BS, "1 foot = 12 inches.", PH_N),
  F("A week of drinking water for the crew comes to <b>64 quarts</b>. How many <b>gallons</b> should be ordered?", un(V(64 // 4, "16"), ["gal"]), "Quarts to gallons is small to big: divide. 64 ÷ 4 = <b>16 gallons</b>.", NO_SB, "4 quarts = 1 gallon.", PH_N),
  M("Omar says <b>3 pounds = 36 ounces</b>, because 3 × 12 = 36. What went wrong?", ["He should divide: 3 ÷ 16.", "He used 12, the number of inches in a foot. 1 pound = 16 ounces, so 3 pounds = 48 ounces.", "Nothing. 3 pounds = 36 ounces.", "He should use 2,000, so 3 pounds = 6,000 ounces."], 1, "12 is the fact for inches and feet. For weight, 1 pound = 16 ounces: 3 × 16 = <b>" + V(3 * 16, "48") + " ounces</b>.",
    ["Ounces are smaller than pounds, so you need more of them. Multiply.", None, "Check the fact: a pound has 16 ounces, not 12.", "2,000 is the number of pounds in a ton."]),
  F("A pier is <b>23 meters</b> long. How many <b>centimeters</b> long is it?", num(V(23 * 100, "2300") and 2300), "Meters to centimeters is big to small: multiply. 23 × 100 = <b>2,300 centimeters</b>.", NO_BS, "1 meter = 100 centimeters.", PH_N),
  F("How many minutes are in <b>6 hours 5 minutes</b>?", un(V(6 * 60 + 5, "365"), ["min"]), "6 hours = 6 × 60 = 360 minutes. Add the extra 5: <b>365 minutes</b>.", "Change the hours to minutes (× 60). Then add the extra minutes.", "6 × 60 = 360.", PH_N),
  F("A tugboat captain steers for <b>3 hours 45 minutes</b>, rests for <b>30 minutes</b>, and then steers for <b>2 hours 15 minutes</b>. How many <b>minutes</b> pass from start to finish?", un(V(3 * 60 + 45 + 30 + 2 * 60 + 15, "390"), ["min"]), "Convert: 3 h 45 min = 225 minutes and 2 h 15 min = 135 minutes. Solve: 225 + 30 + 135 = <b>390 minutes</b>.", NO_MS, "3 h 45 min = 225 minutes.", PH_N),
  M("Kiara wrote: <b>According to the Harbor Kids Learning Team, one container can travel by sea, by rail and by road.</b> What is this?", ["A quote: it names the organization", "Plagiarism: it copies the source word for word", "A paraphrase: new words, no quotation marks, and the source is named", "A quote: it begins with According to"], 2, "Kiara tells the idea of sentence 2 in new words, with no quotation marks, and she names the source. That is a <b>paraphrase</b>.",
    ["Naming the source does not make a quote. A quote has the exact words inside quotation marks.", "Her words are different from the source's words, and she gives credit.", None, "According to is a tag. A quote also needs the exact words inside quotation marks."], visual=BOX),
  F("Mateo copies sentence 3 word for word, puts quotation marks around it and names the source. Is that a <b>quote</b> or a <b>paraphrase</b>? Type the word.", ["quote", "a quote", "quotation", "a quotation"], "Exact words inside quotation marks, with the source named, make a <b>quote</b>.", "Did he use the source's exact words or his own words?", "Exact words inside quotation marks.", visual=BOX),
  F("<b>“Boxes That Fit Everywhere” by the Harbor Kids Learning Team</b> names a title and an organization. A note like this is called a ________.", ["citation", "a citation"], "A note that names the source is a <b>citation</b>.", "It comes from the word cite.", "It starts with c-i-t."),
 ]}

LIGHT = "<b>Lights for Sailors</b> by Theo Marsh · Bay Explorer Magazine &nbsp; (1) A lighthouse is a tall tower with a bright light on top. (2) Its light warns ships away from rocks and shallow water. (3) Each lighthouse flashes in its own pattern, so sailors can tell which one they are seeing."
packet = {"title": TITLE, "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.", "items": [
  {"type": "bank", "words": ["customary units", "metric system", "capacity", "elapsed time", "paraphrase", "plagiarism"]},
  {"type": "fill", "text": "1. Meters, grams and liters belong to the ____________________.", "lines": 0},
  {"type": "fill", "text": "2. How much a cooler can hold is its ____________________.", "lines": 0},
  {"type": "fill", "text": "3. From 8:00 to 10:30, the ____________________ is 2 hours 30 minutes.", "lines": 0},
  {"type": "fill", "text": "4. Copying a sentence with no quotation marks and no source is ____________________.", "lines": 0},
  {"type": "fill", "text": "5. Telling an author's idea again in your own words is a ____________________.", "lines": 0}]},
 {"title": "Part 2: Convert it", "directions": "Smaller unit: multiply. Bigger unit: divide. Write the fact you used.", "items": [
  {"type": "fill", "text": "6. 9 ft = ______ in&nbsp;&nbsp;&nbsp;&nbsp;7. 80 oz = ______ lb&nbsp;&nbsp;&nbsp;&nbsp;8. 6 km = ______ m", "lines": 0},
  boxes(["<b>9.</b> Finish the conversion table.<br>Yards: &nbsp; 1 &nbsp;&nbsp; 2 &nbsp;&nbsp; 6 &nbsp;&nbsp; 9<br>Feet: &nbsp;&nbsp; 3 &nbsp; ____ &nbsp; ____ &nbsp; ____<br>Rule: yards × ______ = feet", "<b>10.</b> Use your gallon map.<br>5 gallons = ______ quarts<br>5 gallons = ______ pints<br>5 gallons = ______ cups"], "2.0"),
  {"type": "choice", "text": "11. Circle the TWO lengths that are equal to 2 yards.", "options": ["6 feet", "24 inches", "72 inches", "20 feet"]},
  {"type": "write", "text": "12. Jo says 5 meters = 5,000 centimeters. Explain her mistake and write the correct number of centimeters.", "lines": 3}]}],
 [{"title": "Part 3: Andre's day on the dock", "directions": "Show your work in each box. Use the plan: Unit · Convert · Solve · Check.", "items": [
  boxes(["<b>13.</b> 2 hours 45 minutes = how many minutes?<br><br><br>________ minutes", "<b>14.</b> 6 ft 9 in + 2 ft 8 in (regroup)<br><br><br>______ ft ______ in", "<b>15.</b> A tugboat leaves at 6:25 a.m. and comes back at 9:40 a.m. How long is it gone?<br><br>______ hours ______ minutes", "<b>16.</b> A truck carries 5 tons of limes in boxes that weigh 40 pounds each. How many boxes?<br><br>________ boxes"], "1.3")]},
 {"title": "Part 4: Use a source", "directions": "Read the source. Then answer.<br>" + LIGHT, "items": [
  {"type": "fill", "text": "17. Kiara wrote: Theo Marsh writes, “Its light warns ships away from rocks and shallow water.” This is a ______________ (quote or paraphrase).", "lines": 0},
  {"type": "fill", "text": "18. Mateo copied sentence 1 with no quotation marks and no source. This is ______________.", "lines": 0},
  {"type": "choice", "text": "19. Which sentence is relevant to the question “How do sailors tell lighthouses apart?”", "options": ["Sentence 1", "Sentence 2", "Sentence 3"]},
  {"type": "write", "text": "20. Paraphrase sentence 2 in your own words. Start with: Theo Marsh explains that … Then write sentence 3 as a quote. Start with: Theo Marsh writes,", "lines": 4}]}]]}
V(9 * 12, "108"); V(80 // 16, "5"); V(6 * 1000, "6000"); V(5 * 4, "20"); V(5 * 8, "40"); V(5 * 16, "80"); V(2 * 3, "6"); V(2 * 36, "72"); V(2 * 60 + 45, "165"); V(5 * 2000 // 40, "250")

teacher = {
 "objective": "Math (35 min): after a warm-up on his Lesson 8 misses (multiplying a whole number, a fraction or a mixed number by a fraction), Ethan converts customary lengths (inches, feet, yards), weights (ounces, pounds, tons) and capacities (cups, pints, quarts, gallons) and metric units (centimeters, meters, kilometers, grams, kilograms, milliliters, liters), deciding each time whether to multiply (to a smaller unit) or divide (to a bigger unit); reads the rule from a conversion table; changes hours and minutes to minutes, finds elapsed time by counting up, adds mixed units and regroups at 12 or 60; and solves Pathways-style multi-step problems with the same four named steps (Unit · Convert · Solve · Check). Reading (25 min): he tells a quote from a paraphrase from plagiarism, punctuates a quote with a tag (using the Lesson 6 dialogue rules), paraphrases a sentence with four steps (Read · Cover · Write · Check), chooses the fact that is relevant to a research question, cites a source by title and author or organization, and types the reading words from memory.",
 "materials": [
  "The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
  "A 12-inch ruler that shows both inches and centimeters",
  "A paper strip exactly 1 yard (36 inches) long: tape strips of paper end to end and cut to length before class (he marks the 3 feet on it at 9:38 and takes it home)",
  "Plain paper (the gallon map at 9:43: 1 G, 4 Q, 8 P, 16 C; the count-up number line for 7:45 to 11:10 at 9:52)",
  "Whiteboard and marker (Unit · Convert · Solve · Check at 9:52; his paraphrase at 10:19)",
  "10 index cards, 3 by 5 inches, plus 1 more (the 10 are for Word Power; he measures the extra card in centimeters and inches at 9:48 and uses it to cover the source sentence at 10:19)",
  "Class slides 16 and 17 printed on paper before class (One sentence, three ways; Source A and Source B), and one highlighter (at 10:08 he highlights the words each version shares with the source; at 10:12 he circles each author)",
  "Pencil and paper",
 ],
 "plan": [
  {"time": "0:00–0:02", "block": "9:30 · MATH (35 min) · Hello + two ropes", "do": "Class slides 1–2. 3 yards or 100 inches: he explains why the units must match before he can compare. Lay out the 1-yard strip."},
  {"time": "0:02–0:06", "block": "9:32 · Warm-up: his Lesson 8 misses first", "do": "Class slide 3. Any item from his Lesson 8 missed list first, then 7 × 3/5, 3/4 × 2/7, 3 × 2 1/6 and 5/8 of a 16-foot rope."},
  {"time": "0:06–0:08", "block": "9:36 · Math words", "do": "Class slide 4. Customary units, metric system, conversion table, capacity, elapsed time. He writes each word on an index card."},
  {"time": "0:08–0:13", "block": "9:38 · Hands-on: inches, feet and yards", "do": "Class slides 5–6. The ruler along the yard strip: 3 feet, 36 inches. 7 feet = 84 inches, 21 feet = 7 yards, 3 yards = 108 inches, and the yards-to-feet table. Then 15 feet, 36 feet and 14 yards."},
  {"time": "0:13–0:18", "block": "9:43 · Hands-on: weight and capacity", "do": "Class slides 7–8. 16 ounces, 2,000 pounds; he draws the gallon map. 9 pounds, 8 tons, 80 ounces, cups in 3 gallons, 28 quarts. Then 12 pounds, 7 tons and 36 quarts."},
  {"time": "0:18–0:22", "block": "9:48 · Metric units", "do": "Class slides 9–10. Kilo-, centi-, milli-; he measures an index card in centimeters and inches. Then 14 meters, 11,000 grams and 9 liters."},
  {"time": "0:22–0:29", "block": "9:52 · Time, mixed units and the plan", "do": "Class slides 11–12. 4 h 35 min = 275 min; 7:45 to 11:10 by counting up; 6 ft 8 in + 3 ft 9 in; Unit · Convert · Solve · Check on the whiteboard with the 3-ton mango truck. Then 3 h 40 min, the two ropes, 8:35 to 11:20 and the crane in 2 hours."},
  {"time": "0:29–0:32", "block": "9:59 · Find the mistake", "do": "Class slide 13. The wrong fact (4 m = 4,000 cm), the wrong operation (72 in = 864 ft) and no regrouping (4 h 80 min). He names each mistake."},
  {"time": "0:32–0:35", "block": "10:02 · Math exit ticket", "do": "Class slide 14 on his own: 6 yards in inches and the 4-yard rope cut into 16-inch pieces. Note his first answers."},
  {"time": "0:35–0:38", "block": "10:05 · READING (25 min) · Reading words", "do": "Class slide 15. Quote, paraphrase, plagiarism, citation, relevant. He spells paraphrase and plagiarism out loud."},
  {"time": "0:38–0:42", "block": "10:08 · One sentence, three ways", "do": "Class slide 16. Quote, paraphrase and plagiarism from one tugboat sentence. He highlights the words each one shares with the source. The quote rules match Lesson 6 dialogue."},
  {"time": "0:42–0:46", "block": "10:12 · Read: two sources", "do": "Class slide 17. He reads the fact sheet and the article aloud, picks the relevant fact, types the author's last name, and finds the idea in both sources."},
  {"time": "0:46–0:49", "block": "10:16 · Research sort", "do": "Class slide 18. Seven notes into quote, paraphrase or plagiarism. He checks each against the sources first."},
  {"time": "0:49–0:53", "block": "10:19 · Hands-on: paraphrase like a pro", "do": "Class slide 19. Read · Cover · Write · Check. He covers the football-fields sentence with an index card and writes his own paraphrase on the whiteboard, with the source named."},
  {"time": "0:53–0:56", "block": "10:23 · Research detective", "do": "Class slide 20. The best paraphrase, the correctly punctuated quote and the relevant fact for Mateo's question."},
  {"time": "0:56–0:58", "block": "10:26 · Words from memory", "do": "Class slide 21. Paraphrase, plagiarism, citation typed with no peeking."},
  {"time": "0:58–1:00", "block": "10:28 · Wrap-up + task list", "do": "Class slide 22. He says the four steps of the plan and the two honest ways to use a source. Open the course page and read the task list together. He takes the yard strip and the gallon map home."},
 ],
 "watch": [
  "<b>Multiplying when he should divide (or the reverse):</b> 72 inches = 864 feet. Before every conversion he says “smaller unit, more of them” or “bigger unit, fewer of them.” The yard strip settles it: 36 small inches, only 3 feet.",
  "<b>The wrong fact:</b> 12 for ounces (it is 16), 100 for kilo- (it is 1,000), 1,000 for centi- (it is 100). The gallon map and the prefix clues are his references. Pathways Week 14 Math puts the facts on its teaching slides but not on its question slides.",
  "<b>Skipping a step:</b> yards to inches is two steps (× 3, then × 12) or one step with 36. Gallons to cups is three steps on the gallon map, or × 16.",
  "<b>Time:</b> an hour has 60 minutes, not 100. He changes hours to minutes with × 60 and finds elapsed time by counting up in hops, not by subtracting the clock times.",
  "<b>Regrouping mixed units:</b> 9 ft 17 in is not finished; 12 inches make a foot (10 ft 5 in). 4 h 80 min is not finished; 60 minutes make an hour.",
  "<b>Multi-step problems:</b> he names the unit the answer needs before he computes, and converts so both amounts match (2 hours to 120 minutes, 3 tons to 6,000 pounds, 4 yards to 144 inches).",
  "<b>Pathways Week 14 Math also has</b> a Week 13 warm-up on multiplying fractions, a vocabulary round where he types convert, metric and customary, questions on weight versus mass, clock problems that ask for a finish time, a Match-Up round and a <b>Fix the Sentence</b> round: he retypes the sentence with the same words in the same order and fixes only capitals, punctuation or the one grammar mistake. It gives only 2 tries, and only the first try earns points.",
  "<b>Quote or paraphrase:</b> a name or the word says does not make a quote. Quotation marks around the exact words do. <b>The big trap:</b> copied words with the source named but no quotation marks are still plagiarism.",
  "<b>Too-close paraphrases:</b> changing one or two words is not a paraphrase. He covers the sentence, writes from memory, then checks for 4 or more copied words in a row. Names, numbers and special words may stay.",
  "<b>Pathways Week 14 Reading:</b> it reads a fact sheet and a magazine article about the port of Miami and asks quote or paraphrase, the best paraphrase, which note is plagiarized, and which fact is relevant. He types paraphrase, source and quote from memory, fixes sentences, types a whole quoted sentence with its tag, comma, quotation marks and end mark, and writes his own paraphrase (checked for length, for 4 copied words in a row, and for naming the source). The Writer's Notebook earns XP only.",
 ],
 "packet_key": [
  {"item": "1", "answer": "metric system"}, {"item": "2", "answer": "capacity"}, {"item": "3", "answer": "elapsed time"}, {"item": "4", "answer": "plagiarism"}, {"item": "5", "answer": "paraphrase (customary units is the extra choice)"},
  {"item": "6", "answer": "108 in (9 × 12)"}, {"item": "7", "answer": "5 lb (80 ÷ 16)"}, {"item": "8", "answer": "6,000 m (6 × 1,000)"},
  {"item": "9", "answer": "Feet: 3, 6, 18, 27. Rule: yards × 3 = feet."},
  {"item": "10", "answer": "20 quarts (5 × 4), 40 pints (20 × 2), 80 cups (40 × 2)"},
  {"item": "11", "answer": "6 feet and 72 inches (2 × 3 = 6 feet; 2 × 36 = 72 inches). 24 inches is 2 feet, and 20 feet is much longer."},
  {"item": "12", "answer": "She used 1,000, but centi- means hundredth: 1 meter = 100 centimeters. 5 × 100 = 500 centimeters."},
  {"item": "13", "answer": "165 minutes (2 × 60 = 120; 120 + 45 = 165)"},
  {"item": "14", "answer": "9 ft 5 in (8 ft 17 in; 17 in = 1 ft 5 in)"},
  {"item": "15", "answer": "3 hours 15 minutes (6:25 → 7:00 is 35 min; 7:00 → 9:00 is 2 hours; 9:00 → 9:40 is 40 min; 35 + 40 = 75 min = 1 hour 15 min)"},
  {"item": "16", "answer": "250 boxes (5 tons = 10,000 pounds; 10,000 ÷ 40 = 250)"},
  {"item": "17", "answer": "quote (exact words inside quotation marks, with the author named)"},
  {"item": "18", "answer": "plagiarism"},
  {"item": "19", "answer": "Sentence 3 (each lighthouse flashes in its own pattern)"},
  {"item": "20", "answer": "Paraphrase: any sentence with the same meaning in his own words that names the author, with no 4 words in a row copied. Example: Theo Marsh explains that a lighthouse beam tells captains to keep clear of dangerous rocks and places where the sea is not deep. Quote: Theo Marsh writes, “Each lighthouse flashes in its own pattern, so sailors can tell which one they are seeing.” (comma after the tag, exact words, capital E, period inside the closing mark)"},
 ],
 "notes": "<b>For you only (do not share with Ethan):</b> the math today is mostly new facts plus one decision (multiply or divide), so the class keeps three references in front of him the whole time: the yard strip, the gallon map he draws, and the prefix clues. The warm-up is his Lesson 8 misses, and its last item (a fraction of a 16-foot rope) is the bridge to today. Before class, check his Lesson 8 Show What You Know score and his Pathways Week 13 scores: if Lesson 8 is under 85, give the warm-up two extra minutes and take them from the research sort; if Pathways Week 13 Math or Reading is under 85, add a retake to the Monday line of his task list. Every multi-step problem uses the same named steps (Unit · Convert · Solve · Check), most items are typed, and the 10 Word Power words go on index cards on Friday. All 10 words are new as Word Power cards; convert (Lesson 7) and source (Lesson 4) come back with their measurement and research meanings. The reading block builds on Lesson 6: a quote is punctuated like dialogue (tag, comma, capital, end mark inside). <b>The sources:</b> the fact sheet, the articles and every author, organization, magazine and worker named in this lesson (the Harbor Kids Learning Team, Dana Whitfield, Luis Ferrer, the Bay Boating Club, Jordan Ellis, the Coastal Science Club, Rosa Calloway, Theo Marsh) are invented KCE practice sources, not real publications or real people; the facts in them are general and true. They are not the Pathways sources. <b>Finish:</b> if both math exit-ticket problems are right on the first try, he is ready for Pathways Week 14 Math (Saturday on his task list, aim for 85). Pathways Week 14 Reading is on Thursday. Monday is his retake day for either Pathways lesson under 85. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge; print them from the Pathways pre/post page if you want him to do the pencil breaks on paper. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). If he scores under 85 on Show What You Know, open the Formspree missed list at the start of your next lesson together (Lesson 10 opens with a conversions warm-up for this): a wrong operation means the yard strip and “smaller unit, more of them”; a wrong fact means redrawing the gallon map or saying the prefix clues; a time or regrouping miss means one count-up number line; a multi-step miss means writing the four step names and filling them in; a quote/paraphrase miss means sorting three notes out loud; a missed word means index-card practice. Next week is the Unit 3 review for Checkpoint 3. The Optional Social Studies link is self-paced and never blocks his next lesson. This lesson moves two Florida B.E.S.T. promotion skills: convert measurement units (MA.5.M.1.1) and using and citing sources (ELA.5.C.4.1).",
}
tasks = [
 "Wednesday (after class): do the <a href=\"lesson-09.html\">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.",
 "Thursday: do <a href=\"" + PW + "week14/reading.html\" target=\"_blank\">Pathways Week 14 Reading</a>. Use what you learned in class: quote, paraphrase, plagiarism and relevant facts. Read every choice before you pick. Aim for 85. If it is locked, type 1111.",
 "Friday: do the <a href=\"practice-09.html\">Practice</a> set. Then print the <a href=\"packet-09.html\">Packet</a> and do <b>page 1</b>. On your index cards, write what these 10 words mean from memory: <b>customary units, metric system, conversion table, capacity, elapsed time, quote, paraphrase, plagiarism, citation, relevant</b>. Check your cards on the Word Power slide.",
 "Saturday: do <a href=\"" + PW + "week14/math.html\" target=\"_blank\">Pathways Week 14 Math</a>. Keep your gallon map next to you, work every problem on paper, and ask before you type: should my number be bigger or smaller? Aim for 85. If it is locked, type 1111.",
 "Sunday: do <b>page 2</b> of the <a href=\"packet-09.html\">Packet</a>.",
 "Monday is your retake day: if Pathways Week 14 Math or Reading is under 85, retake it (you get new questions). If both are 85 or more, take Monday off.",
 "Tuesday: do the <a href=\"practice-09.html\">Practice</a> set again. You get a new set of questions.",
]
also = [
 {"label": "Pathways Week 14 Math: Cargo Day at PortMiami", "url": PW + "week14/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Keep your gallon map next to you, work each problem on paper, and decide multiply or divide before you type. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
 {"label": "Pathways Week 14 Reading: Giants of the Bay", "url": PW + "week14/reading.html", "how": "Do this on Thursday (it is on your task list). You practiced quotes, paraphrases, plagiarism and relevant facts in class with different sources, so use what you learned. Read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
 {"label": "OPTIONAL · Social Studies Week 8: The American Revolution: Freedom for Whom?", "url": PW + "week8/socialstudies.html", "how": OPT},
]
L = {"student": "ethan", "n": 9, "title": TITLE,
 "goal": "I can convert lengths, weights, capacities and times to a different unit, solve a multi-step measurement problem with four steps, and use a source honestly with a quote or a paraphrase.",
 "card": {"desc": "You spend a day at PortMiami with Andre and his Aunt Guerline: you <b>convert</b> inches, feet and yards, ounces, pounds and tons, cups to gallons, and metric units; you work with hours and minutes; and you solve multi-step cargo problems with four steps: <b>Unit, Convert, Solve, Check</b>. You start with a warm-up on Lesson 8. Then you help Kiara and Mateo use their sources the honest way: a <b>quote</b> or a <b>paraphrase</b>, never <b>plagiarism</b> (Pathways Week 14)."},
 "win": "Every unit converted and every source given credit. The ship is unloaded, and the report is honest!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher, "tasks": tasks, "also": also}
if __name__ == "__main__":
    save(L)
