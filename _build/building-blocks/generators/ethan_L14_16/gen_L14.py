#!/usr/bin/env python3
# Ethan, Lesson 14 (Wed Mar 10, 2027) = Pathways Grades 4-5 Week 19: volume of rectangular prisms; theme across genres and summarizing.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

# ---------------- math item builders (every answer is computed) ----------------
def lwh(desc, l, w, h, u):
    V = l * w * h
    return F(f"{desc} is <b>{l} {u}</b> long, <b>{w} {u}</b> wide and <b>{h} {u}</b> tall. What is its volume in cubic {u}?", c(V),
             f"V = l × w × h. {l} × {w} = {l*w}, and {l*w} × {h} = <b>{c(V)} cubic {u}</b>.",
             "Volume = length × width × height. Multiply all three numbers. Do not add them.", f"{l} × {w} = {l*w}.", NUM)
def layers(desc, l, w, n, u="cubic inches"):
    V = l * w * n
    return F(f"{desc} is <b>{l} cubes long</b> and <b>{w} cubes wide</b>, and it holds <b>{n} layers</b>. Every cube is 1 inch on each side. What is the volume in {u}?", c(V),
             f"One layer: {l} × {w} = {l*w} cubes. {n} layers: {l*w} × {n} = <b>{c(V)} {u}</b>.",
             "Find how many cubes are in ONE layer first (long × wide). Then multiply by the number of layers.", f"One layer has {l*w} cubes.", NUM)
def missing(desc, V, l, w, u, word="tall"):
    assert V % (l * w) == 0; h = V // (l * w)
    return F(f"{desc} holds <b>{c(V)} cubic {u}</b>. It is <b>{l} {u}</b> long and <b>{w} {u}</b> wide. How {word} is it? Type the number of {u}.", h,
             f"Step 1, the base: {l} × {w} = {l*w} square {u}. Step 2, divide: {c(V)} ÷ {l*w} = <b>{h} {u}</b>. Step 3, check: {l} × {w} × {h} = {c(V)}. ✔",
             "Two steps. Multiply the two measurements you know to get the base area. Then divide the volume by that number.", f"{l} × {w} = {l*w}.", NUM)
def comp(desc, A, B, u):
    a = A[0]*A[1]*A[2]; b = B[0]*B[1]*B[2]
    return F(f"{desc} is made of two prisms. <b>Prism A</b> is {A[0]} {u} by {A[1]} {u} by {A[2]} {u}. <b>Prism B</b> is {B[0]} {u} by {B[1]} {u} by {B[2]} {u}. What is the total volume in cubic {u}?", c(a+b),
             f"Prism A: {A[0]} × {A[1]} × {A[2]} = {c(a)}. Prism B: {B[0]} × {B[1]} × {B[2]} = {c(b)}. Add: {c(a)} + {c(b)} = <b>{c(a+b)} cubic {u}</b>.",
             "Split, find, add: find the volume of Prism A, then the volume of Prism B, then ADD the two volumes.", f"Prism A is {c(a)} cubic {u}.", NUM)
def back(desc, total, A, u):
    a = A[0]*A[1]*A[2]; assert total > a
    return F(f"{desc} is made of two prisms. Its total volume is <b>{c(total)} cubic {u}</b>. Prism A is {A[0]} {u} long, {A[1]} {u} wide and {A[2]} {u} tall. What is the volume of <b>Prism B</b>?", c(total-a),
             f"Prism A: {A[0]} × {A[1]} × {A[2]} = {c(a)} cubic {u}. Subtract it from the total: {c(total)} − {c(a)} = <b>{c(total-a)} cubic {u}</b>.",
             "Work backward. Find the volume of Prism A first. Then subtract it from the total.", f"Prism A is {c(a)} cubic {u}.", NUM)
def fit(desc, L, Wd, H, e, thing="crates"):
    assert L % e == 0 and Wd % e == 0 and H % e == 0
    a, b, d = L//e, Wd//e, H//e; n = a*b*d; assert (L*Wd*H) // (e**3) == n
    return F(f"{desc} is <b>{L} feet</b> long, <b>{Wd} feet</b> wide and <b>{H} feet</b> tall. Peach {thing} are cubes with <b>{e}-foot</b> edges. How many {thing} fit?", c(n),
             f"Fit them one direction at a time: {L} ÷ {e} = {a} long, {Wd} ÷ {e} = {b} wide, {H} ÷ {e} = {d} tall. {a} × {b} × {d} = <b>{c(n)} {thing}</b>. Check with volume: {c(L*Wd*H)} ÷ {e**3} = {c(n)}. ✔",
             f"Do not just divide by {e}. Find how many {thing} fit along the length, the width and the height, then multiply those three numbers.", f"{L} ÷ {e} = {a} {thing} long.", NUM)
def left(desc, L, Wd, H, taken, what):
    V = L*Wd*H
    return F(f"{desc} is <b>{L} feet</b> long, <b>{Wd} feet</b> wide and <b>{H} feet</b> tall. {what} take up <b>{taken} cubic feet</b>. How many cubic feet are left for peach boxes?", c(V-taken),
             f"Step 1: {L} × {Wd} × {H} = {c(V)} cubic feet. Step 2: {c(V)} − {taken} = <b>{c(V-taken)} cubic feet</b>.",
             "Two steps. Find the volume of the whole room first. Then subtract the space that is already used.", f"The whole room is {c(V)} cubic feet.", NUM)
def bh_mc(desc, B, h, u, pos):
    V = B*h
    return M(f"The base of {desc} has an area of <b>{B} square {u}</b>. It is <b>{h} {u}</b> tall. What is its volume?", f"{c(V)} cubic {u}",
             [(f"{B+h} cubic {u}", f"That adds {B} + {h}. The base area is one layer, and there are {h} layers, so multiply."),
              (f"{c(B*(h-1))} cubic {u}", f"That is {B} × {h-1}. Count the layers again: the height is {h}."),
              (f"{c(V*10)} cubic {u}", f"That is 10 times too big. {B} × {h} = {c(V)}.")], pos,
             f"V = B × h. The base area, {B}, tells how many cubes fill one layer. {B} × {h} = <b>{c(V)} cubic {u}</b>.")
def cube(desc, e, u):
    return F(f"{desc} is a cube. Every edge is <b>{e} {u}</b> long. What is its volume in cubic {u}?", c(e**3),
             f"A cube has the same length, width and height: {e} × {e} × {e}. {e} × {e} = {e*e}, and {e*e} × {e} = <b>{c(e**3)} cubic {u}</b>.",
             f"Multiply the edge by itself three times: {e} × {e} × {e}. Not {e} × 3.", f"{e} × {e} = {e*e}.", NUM)

# ---------------- reading texts (all original, or Aesop retold in new words) ----------------
CROW = "<b>The Crow and the Pitcher</b><br><i>an Aesop fable, retold</i><br>A thirsty Crow found a pitcher with a little water at the bottom. She pushed her beak in as far as it would go, but she could not reach the water. She tried to tip the pitcher over, but it was too heavy. Then the Crow had an idea. She picked up a pebble and dropped it in. The water rose a tiny bit. She dropped in another pebble, and another. Pebble by pebble, the water climbed to the top, and at last the Crow could drink.<br><b>Moral:</b> Little by little does the trick."
PEPPER = "<b>Pepper and the Top Rail</b><br><i>a real-life story</i><br>(1) Tessa Adebayo had one goal for the summer: to ride her pony, Pepper, over the big red jump in the practice ring. The top rail sat three feet off the ground.<br>(2) On the first morning, she pointed Pepper straight at it and kicked him into a gallop. Pepper slid to a stop, and Tessa nearly flew over his ears. She tried twice more. Twice more, Pepper stopped.<br>(3) “He's just being stubborn,” Tessa told her uncle Femi.<br>(4) “He's telling you the jump is too big for today,” Uncle Femi said. He lifted the rail off its hooks and laid it flat on the dirt. “Start here. When this is easy, raise it one notch.”<br>(5) Stepping over a pole on the ground felt silly, but Tessa did it. The next week the rail went up one notch, and the week after that, one more. Some days Pepper knocked it down, and they tried again.<br>(6) On the last Saturday of August, the rail was back on its top hooks. Pepper cantered toward it, tucked up his knees, and sailed over. Tessa laughed all the way around the ring."
DROP = "<b>Drop by Drop</b><br><i>a poem</i><br><b>1</b>&nbsp; One drop of rain is hardly there,<br>&nbsp;&nbsp;&nbsp; a speck upon the ground.<br>&nbsp;&nbsp;&nbsp; It cannot fill a cup or pail<br>&nbsp;&nbsp;&nbsp; or make a single sound.<br><b>2</b>&nbsp; But drop by drop the puddles spread,<br>&nbsp;&nbsp;&nbsp; and drop by drop they run<br>&nbsp;&nbsp;&nbsp; to creeks that feed the river wide<br>&nbsp;&nbsp;&nbsp; beneath the morning sun.<br><b>3</b>&nbsp; No drop can boast, “I made the stream.”<br>&nbsp;&nbsp;&nbsp; Each only did its part.<br>&nbsp;&nbsp;&nbsp; Yet all together, small and slow,<br>&nbsp;&nbsp;&nbsp; they gave the sea its start.<br><b>4</b>&nbsp; So when your goal seems far away<br>&nbsp;&nbsp;&nbsp; and much too big for you,<br>&nbsp;&nbsp;&nbsp; just add one drop, and then one more,<br>&nbsp;&nbsp;&nbsp; the way the rivers do."
HAY = small("A new real-life story") + "<b>Hay Day</b><br>(1) Forty bales of hay sat on the trailer, and dark clouds were stacking up over the farm. “I'll have them in the barn in an hour,” Bayo told his cousin Tessa. “I don't need any help.”<br>(2) He dragged the first bale up the ramp alone. Then the second. By the sixth bale, his arms were shaking, and the first raindrops hit the dust.<br>(3) Tessa did not say “I told you so.” She just held out one end of the next bale. Bayo looked at the sky, then nodded.<br>(4) Together they made a line with Uncle Femi: one lifting, one carrying, one stacking. The last bale slid into the barn just as the rain came down hard."
OARS = small("A new poem") + "<b>Side by Side</b><br><b>1</b>&nbsp; One oar alone will spin a boat<br>&nbsp;&nbsp;&nbsp; in circles on the lake.<br>&nbsp;&nbsp;&nbsp; It splashes hard and wears you out<br>&nbsp;&nbsp;&nbsp; with every stroke you take.<br><b>2</b>&nbsp; But two oars pulling side by side<br>&nbsp;&nbsp;&nbsp; will send the bow ahead,<br>&nbsp;&nbsp;&nbsp; and four will cross the morning lake<br>&nbsp;&nbsp;&nbsp; as straight as sewing thread.<br><b>3</b>&nbsp; So when the load is more than yours,<br>&nbsp;&nbsp;&nbsp; don't fight it on your own.<br>&nbsp;&nbsp;&nbsp; The farthest shores are reached by crews,<br>&nbsp;&nbsp;&nbsp; not one who rows alone."
ANT = small("Practice text: a fable") + "<b>The Ant and the Grasshopper</b><br><i>an Aesop fable, retold</i><br>All summer long, an Ant carried seeds to her nest, one at a time. A Grasshopper sat under a sunflower and sang. “Why work so hard?” he laughed. “There is plenty to eat.” When winter came, snow covered the fields. The Ant had a full nest. The Grasshopper had nothing, and he shivered at her door.<br><b>Moral:</b> Prepare today for the needs of tomorrow."
SEED = small("Practice text: a poem") + "<b>The Seed</b><br><b>1</b>&nbsp; I pushed a seed into the dirt<br>&nbsp;&nbsp;&nbsp; and watched it every day.<br>&nbsp;&nbsp;&nbsp; For one long week no green came up.<br>&nbsp;&nbsp;&nbsp; I almost walked away.<br><b>2</b>&nbsp; But roots were working underground<br>&nbsp;&nbsp;&nbsp; where no one's eyes could see,<br>&nbsp;&nbsp;&nbsp; and one gray morning, there it stood:<br>&nbsp;&nbsp;&nbsp; a tiny, two-leaf tree.<br><b>3</b>&nbsp; Some things you start take time to show.<br>&nbsp;&nbsp;&nbsp; Keep watering. Stay near.<br>&nbsp;&nbsp;&nbsp; The growing that you cannot see<br>&nbsp;&nbsp;&nbsp; is how the leaves appear."
GLOVE = small("Practice text: a real-life story") + "<b>The Borrowed Glove</b><br>(1) Marcus borrowed his friend Eli's baseball glove for Saturday's game. After the game, he left it on the bench, and by Sunday it was gone.<br>(2) All week he thought about saying that someone had taken it out of his bag. That would be easier. On Friday, he told Eli the truth instead, and he handed him ten dollars of his own chore money to help pay for a new one.<br>(3) Eli was quiet for a second. “Thanks for telling me,” he said. “Want to use my old one tomorrow?”"
LION = small("Practice text: a fable") + "<b>The Lion and the Mouse</b><br><i>an Aesop fable, retold</i><br>A Lion caught a Mouse under his paw. “Let me go,” squeaked the Mouse, “and one day I will help you.” The Lion laughed at the idea, but he lifted his paw. Weeks later, hunters trapped the Lion in a rope net. The Mouse heard his roar, ran to him, and chewed through the ropes until he was free.<br><b>Moral:</b> No act of kindness, however small, is ever wasted."

MATHW = [
 W("volume", "noun", "The amount of space inside a solid figure, such as a box.", "The <b>volume</b> of the peach crate is 600 cubic inches.", "📦"),
 W("unit cube", "noun", "A cube that is 1 unit long, 1 unit wide and 1 unit tall. It is used to measure volume.", "Makena filled the gift tin with 24 <b>unit cubes</b> of peach candy.", "🧊"),
 W("cubic unit", "noun", "The unit for volume: the space one unit cube fills. Cubic inches and cubic feet are cubic units.", "Length is in feet, area is in square feet, and volume is in <b>cubic units</b> like cubic feet.", "📐"),
 W("base", "noun", "The bottom face of a prism. Its area tells how many cubes fill one layer. In a formula it is the letter B.", "The <b>base</b> of the crate is 15 inches by 8 inches, so B = 120 square inches.", "⬛"),
 W("composite figure", "noun", "A solid made of two or more prisms joined together with no overlap.", "The loading ramp is a <b>composite figure</b>: a long low prism with a shorter prism on top.", "🧱"),
]
READW = [
 W("topic", "noun", "What a text is about, in a word or two.", "The <b>topic</b> of the fable is a crow and a pitcher.", "🏷️"),
 W("theme", "noun", "The message about life that a text shows. It is written as a full sentence, and it is true outside the story too.", "The <b>theme</b> of the fable: small steps, repeated, can solve a big problem.", "💡"),
 W("moral", "noun", "A lesson that is stated directly, usually in the last line of a fable.", "“Little by little does the trick” is the <b>moral</b>.", "🦉"),
 W("genre", "noun", "A kind of writing, such as a fable, a poem or a real-life story.", "A fable and a poem are two different <b>genres</b>.", "📚"),
 W("summary", "noun", "A short retelling of only the most important ideas, in order, in your own words, with no opinions.", "A <b>summary</b> of the fable takes two sentences, not ten.", "✂️"),
]
TEN = "volume, unit cube, cubic unit, base, composite figure, topic, theme, moral, genre, summary"

# ---------------- class lesson ----------------
ROWS = [
 (4, "MATH (35 min) · Hello + warm-up: his Lesson 13 misses first", "Class slides 1–2. A quick hello, then lines and angles from last week: angle addition (38° + 47°), a missing angle on a straight line (180° − 124°), acute/right/obtuse for 96°, then the area of a 6 by 4 rectangle."),
 (2, "Math Talk: two candy boxes", "Class slide 3. He guesses which box holds more candy cubes, the long thin one or the short chunky one, and says how he could find out for sure."),
 (2, "Math words", "Class slide 4. Volume, unit cube, cubic unit, base, composite figure. He writes each word on an index card."),
 (5, "Hands-on: cubes and layers", "Class slides 5–6. He builds a 3 by 2 layer with the cubes and stacks 4 layers (24 cubes), then fills in the layer table. Then a 6 by 5 by 2 tin, 16 cubes × 6 layers, and a layer table that counts by 9."),
 (6, "Two formulas", "Class slides 7–8. The 15 by 8 by 5 crate two ways: V = l × w × h and V = B × h (600 cubic inches). He measures the small box with the ruler and finds its volume. Then the 9 by 6 by 3 bin, B = 56 with h = 9, and the 8-inch cube."),
 (6, "Missing measurements and composite figures", "Class slides 9–10. Missing height in three steps (432 ÷ 72 = 6). The loading ramp: split, find, add (120 + 32 = 152), and working backward (250 − 150). Then 420 ÷ 70, the 42 + 36 steps and 310 − 180."),
 (4, "Packing problems", "Class slides 11–12. How many 2-foot crates fit in 12 by 6 by 4 (36), space left in the cold room, and doubling one measurement. Then 14 by 8 by 6, the 1,280 − 95 room and the doubled box."),
 (3, "Find the mistake", "Class slide 13. Adding instead of multiplying (40 + 6), square units on a volume, and dividing by only one measurement (180 ÷ 6). He proves each one."),
 (3, "Math exit ticket", "Class slide 14 on his own: the missing height of the 540-cubic-inch box and the 72 + 40 steps. Note his first answers."),
 (3, "READING (25 min) · Reading words", "Class slide 15. Topic, theme, moral, genre, summary. He spells theme and summary out loud."),
 (4, "Topic or theme?", "Class slide 16. He reads The Crow and the Pitcher aloud. Topic in a word or two, theme as a full sentence, and the three wrong kinds of answer: one word, a command, one event."),
 (5, "Read: Pepper and the Top Rail", "Class slide 17. He reads aloud and highlights what Tessa tries first (color 1) and what changes (color 2). Then the three questions."),
 (4, "Read: Drop by Drop + one theme, two genres", "Class slide 18. He reads the poem aloud, finds the stanza that states the lesson, and names the theme that fits BOTH the story and the poem."),
 (3, "Summarize in four steps", "Class slides 19–20. Weak and strong summaries of the fable on the whiteboard; summary tells what happens, theme tells what it means. Then he puts the story's five key events in order."),
 (3, "Words from memory", "Class slide 21. Theme, moral and summary typed with no peeking."),
 (3, "Wrap-up + task list + spring break", "Class slide 22. He says the two volume formulas and the difference between a topic and a theme. Open the course page and read the task list together, including the spring break line: no lesson on March 17, Lesson 15 is March 24."),
]
teach = [
 {"type": "hello", "title": "The Peach Packing House and Softer Than the Wind",
  "text": "It is peach season in Fort Valley, Georgia. Makena is spending Saturday at the packing house where her Uncle Thaddeus is the packing manager. Boxes, bins, cold rooms and truck trailers all ask the same question: <b>how much space is inside?</b> Today you learn to measure that space. It is called <b>volume</b>. Then you read a fable, a story and a poem and find the one message they share: the <b>theme</b>.",
  "visual": {"kind": "emoji", "text": "🍑📦🧊📖"},
  "notes": N("Before class: check his Lesson 13 Show What You Know score and his Pathways Week 18 Math and Reading scores (Formspree), and note which angle questions he missed. Set out the bag of 24 small cubes, the small empty box, the ruler, grid paper, two highlighters, 10 index cards, the whiteboard and a marker. Math runs 9:30–10:05 (35 min); reading runs 10:05–10:30 (25 min).",
             "Two jobs today. First 35 minutes: volume at the peach packing house. Last 25 minutes: finding the theme of a fable, a story and a poem.",
             "Last week you measured flat things: lines and angles. What is different about a box?",
             "It is solid, it has an inside, you can fill it. Any answer that gets at three directions (long, wide, tall) is a good start.")},
 {"type": "talk", "kick": "Math Talk", "title": "Two candy boxes",
  "text": "Makena has two gift boxes for peach candy cubes. <b>Box A</b> is long and thin: 10 cubes long, 2 cubes wide and 2 cubes tall. <b>Box B</b> is short and chunky: 4 cubes long, 3 cubes wide and 3 cubes tall.",
  "visual": big("10 × 2 × 2 &nbsp;or&nbsp; 4 × 3 × 3", "which box holds more candy cubes?"),
  "prompts": ["Which box LOOKS bigger? Which one do you think holds more?", "How could you find out for sure without counting every cube one by one?", "Box A is 14 cubes “around” if you add 10 + 2 + 2. Does adding tell you how much fits inside?"],
  "starters": ["I think Box … because …", "I could find one layer and then …", "Adding does not work because …"],
  "notes": N("2 minutes. Let him guess and argue before any formula. Write both sets of numbers on the whiteboard and come back to them at slide 7.",
             ask="How many cubes are in the bottom layer of Box A? How many layers?",
             listen="Bottom layer 10 × 2 = 20, and 2 layers = 40. Box B: 4 × 3 = 12 in a layer, 3 layers = 36. The long thin box holds 4 more. If he adds (14 and 10), leave it for now: slide 13 fixes it.")},
 {"type": "tap", "kick": "Warm-up", "title": "Lesson 13 first, then today", "text": "Lines and angles from last week. Paper first, then type.",
  "items": [
   F("Lesson 13 skill: angle RST is <b>38°</b> and angle TSU is <b>47°</b>. Ray ST is between them. Angle RSU = ____ degrees.", "85", "Angles that sit side by side add up: 38 + 47 = <b>85°</b>.", "The two small angles make the big one. Add them.", "38 + 47.", NUM),
   F("Lesson 13 skill: two angles sit on a straight line. One is <b>124°</b>. The other is ____ degrees.", "56", "A straight angle is 180°. 180 − 124 = <b>56°</b>.", "The whole is a straight line, 180°. Missing angle = whole − the part you know.", "180 − 124.", NUM),
   F("Lesson 13 skill: an angle measures <b>96°</b>. Is it acute, right or obtuse? Type the word.", "obtuse", "96° is more than 90° and less than 180°, so it is <b>obtuse</b>. Acute is less than 90°. Right is exactly 90°.", "Compare it to 90°, the square corner. Is 96° smaller, the same, or bigger?", "It is a little bigger than a right angle."),
   F("New today: a rectangle is <b>6 units</b> long and <b>4 units</b> wide. Its area is ____ square units.", "24", "Area = length × width = 6 × 4 = <b>24 square units</b>. Today that area becomes the bottom layer of a box.", "Area of a rectangle = length × width.", "6 × 4.", NUM)],
  "notes": N("He answers out loud, writes on paper, then types. If his Lesson 13 score was under 85, add one more of whatever he missed on the whiteboard (for example: three angles on a straight line, 40° and 85°, find the third) before you move on.",
             "Every corner of a box is a right angle. Last week's 90° is hiding in today's lesson.", "What do the three angle words mean: acute, right, obtuse?", "Acute is less than 90°, right is exactly 90°, obtuse is between 90° and 180°. Watch for 180 − 124 = 66 (a subtraction slip).")},
 {"type": "vocab", "kick": "Word Power", "title": "Math words for today", "text": "Tap each card to flip it. Read the word, the meaning and the example out loud.", "words": MATHW,
  "notes": N("He reads each card aloud, then covers it and says the meaning in his own words. He writes each word on the front of an index card.", "Pathways Week 19 asks him to TYPE unit cube, cubic and prisms. Say them, spell them.", "What is the difference between a square unit and a cubic unit?", "A square unit is flat and measures area (a floor). A cubic unit is solid and measures volume (the space inside a box).")},
 {"type": "learn", "kick": "Hands-on", "title": "Build it in layers", "text": "Makena packs 1-inch cubes of peach candy into a small tin. She builds the bottom layer first, then stacks.",
  "visual": cubes_svg(3, 2, 4, 40, "6 cubes in each layer × 4 layers = 24 cubes"),
  "steps": steps("<b>1. Build the bottom layer.</b> The tin is 3 cubes long and 2 cubes wide: 3 × 2 = <b>6 cubes</b>.",
                 "<b>2. Stack the layers.</b> The tin is 4 layers tall, and every layer is the same: 6 × 4 = <b>24 cubes</b>.",
                 "<b>3. Name the unit.</b> Each cube is 1 cubic inch, so the volume is <b>24 cubic inches</b>.",
                 "<b>A layer table.</b> 1 layer → 6 cubes, 2 layers → 12, 3 layers → 18, 4 layers → 24. The rule: layers × 6 = cubes.",
                 "<b>No gaps, no overlaps.</b> Volume counts the cubes that fill the box completely. You never have to count them one by one."),
  "tip": "Cubes in one layer × number of layers = volume.",
  "notes": N("Hands-on: he builds the 3 by 2 bottom layer with 6 cubes, then stacks until all 24 are used and counts the layers. On grid paper he writes the layer table (1, 2, 3, 4 layers). Then he rebuilds the same 24 cubes as 4 long, 3 wide, 2 tall.",
             "Volume is how many unit cubes fill a box with no gaps. One layer, then how many layers.", "You rebuilt the 24 cubes in a new shape. Did the volume change?", "No: 4 × 3 = 12 in a layer, 2 layers, still 24. Same cubes, same volume, different shape. If he recounts one by one, point to one layer and ask how many layers.")},
 {"type": "tap", "kick": "Your turn", "title": "Cubes and layers", "text": "One layer first. Then how many layers?",
  "items": [layers("A gift tin", 6, 5, 2),
            M("The bottom layer of a box holds <b>16 unit cubes</b>. The box is <b>6 layers</b> tall. What is its volume?", "96 cubic units",
              [("22 cubic units", "That adds 16 + 6. Every one of the 6 layers has 16 cubes, so multiply."), ("32 cubic units", "That is only 2 layers. There are 6."), ("16 cubic units", "That is one layer. The box has 6 layers.")], 2,
              "16 cubes in each layer × 6 layers = <b>96 cubic units</b>."),
            F("Every layer of a box has the same number of cubes. 1 layer → 9 cubes, 2 layers → 18 cubes, 4 layers → 36 cubes. How many cubes fill <b>9 layers</b>?", "81", "The rule is layers × 9 = cubes. 9 × 9 = <b>81 cubes</b>.", "Find the rule from the table: how many cubes does ONE layer add?", "Each layer has 9 cubes.", NUM)],
  "notes": N("He says “one layer is … and there are … layers” before he types each one.", ask="In the table question, how did you know one layer was 9 cubes?", listen="The first row says 1 layer → 9. Watch for 45 (adding 36 + 9, as if 9 layers came right after 4).")},
 {"type": "learn", "kick": "Learn", "title": "Two formulas, one idea", "text": "Uncle Thaddeus orders shipping crates that are <b>15 inches long, 8 inches wide and 5 inches tall</b>. Nobody wants to stack 600 cubes to measure one. The layers idea turns into two formulas.",
  "visual": box_svg(7, 4, 3, 36, ("15 inches long", "8 wide", "5 tall"), "V = 15 × 8 × 5 = 600 cubic inches"),
  "steps": steps("<b>Formula 1: V = l × w × h.</b> Volume = length × width × height. 15 × 8 = 120, and 120 × 5 = <b>600 cubic inches</b>.",
                 "<b>Formula 2: V = B × h.</b> B is the area of the <b>base</b>, the bottom face: 15 × 8 = 120 square inches. That is one layer of cubes! 120 × 5 layers = <b>600 cubic inches</b>.",
                 "<b>Any order works.</b> 8 × 5 = 40, and 40 × 15 = 600. Pick the order that makes the multiplying easiest.",
                 "<b>A cube</b> has the same length, width and height. A crate with 2-foot edges holds 2 × 2 × 2 = <b>8 cubic feet</b>.",
                 "<b>Units tell the story.</b> Length: inches. Area: square inches. Volume: <b>cubic</b> inches. You may see cubic inches written as in³."),
  "tip": "V = l × w × h, or V = B × h. Multiply. Never add. Label it cubic.",
  "notes": N("Hands-on: he measures the small box with the ruler to the nearest inch (length, width, height), writes V = l × w × h on the whiteboard and finds its volume in cubic inches. Then go back to the two candy boxes from slide 3 and let him settle it: 40 and 36.",
             "B × h is the same as l × w × h. The base area IS length × width. It is one layer.", "For 15 × 8 × 5, which two numbers would you multiply first? Why?", "8 × 5 = 40, then 40 × 15 = 600, or 15 × 8 = 120 then × 5. Any order gives 600. Watch for 28 (adding) and for “square inches” on a volume.")},
 {"type": "tap", "kick": "Your turn", "title": "Use the formulas", "text": "Write the formula on paper. Then the numbers. Then type.",
  "items": [lwh("A sorting bin", 9, 6, 3, "feet"), bh_mc("a jam-jar box", 56, 9, "inches", 1), cube("A box of peach candy", 8, "inches")],
  "notes": N("Hands off. He writes V = l × w × h or V = B × h before the numbers each time.", ask="For the cube, why do you multiply 8 three times and not 8 × 3?", listen="Length, width and height are all 8, so 8 × 8 × 8 = 512. 8 × 3 = 24 would only add up three edges.")},
 {"type": "learn", "kick": "Learn", "title": "Missing measurements and composite figures", "text": "Two new jobs. Both use the same formula.",
  "visual": steps_svg((10, 4, 3), (4, 4, 2), 24, "Prism A: 10 × 4 × 3 = 120 cubic feet", "Prism B: 4 × 4 × 2 = 32 cubic feet", "The loading ramp: 120 + 32 = 152 cubic feet"),
  "steps": steps("<b>A missing height.</b> A cooler holds 432 cubic feet. It is 9 feet long and 8 feet wide. <b>Step 1, the base:</b> 9 × 8 = 72 square feet. <b>Step 2, divide:</b> 432 ÷ 72 = <b>6 feet</b> tall. <b>Step 3, check:</b> 9 × 8 × 6 = 432. ✔",
                 "<b>A composite figure</b> is two prisms joined together. The concrete loading ramp is one: a long low prism (A) with a shorter prism (B) on top.",
                 "<b>Split, find, add.</b> Prism A: 10 × 4 × 3 = 120 cubic feet. Prism B: 4 × 4 × 2 = 32 cubic feet. Add: 120 + 32 = <b>152 cubic feet</b> of concrete.",
                 "<b>Careful:</b> ADD the two volumes. Do not multiply them, and do not count any part twice.",
                 "<b>Working backward.</b> A storage shed has a total volume of 250 cubic feet. Prism A is 6 × 5 × 5 = 150 cubic feet. Prism B is 250 − 150 = <b>100 cubic feet</b>."),
  "tip": "Missing measurement: base, divide, check. Composite figure: split, find, add.",
  "notes": N("He writes the three named steps (base, divide, check) on the whiteboard for the cooler. For the ramp he draws a line on the picture where the two prisms meet and labels A and B.",
             "A missing measurement is the formula run backward: you know V, so you divide.", "For the cooler, why do we multiply 9 × 8 before we divide?", "9 × 8 is the base area, one layer of 72 cubes. 432 ÷ 72 tells how many layers: 6. If he divides 432 ÷ 9 and stops (48), ask what the 8 was for.")},
 {"type": "tap", "kick": "Your turn", "title": "Missing and composite", "text": "Use the named steps. Paper first.",
  "items": [missing("A peach box", 420, 10, 7, "inches"), comp("A set of dock steps", (7, 3, 2), (3, 3, 4), "feet"), back("A storage shed", 310, (9, 5, 4), "feet")],
  "notes": N("Hands off. He writes base, divide, check for the first one and A = …, B = … for the others.", ask="In the shed problem, why do you subtract?", listen="The total is A plus B, so B is the total minus A: 310 − 180 = 130. Watch for 42 × 36 on the steps (multiplying the two volumes).")},
 {"type": "learn", "kick": "Learn", "title": "Packing problems", "text": "Before Mr. Kowalski drives to Atlanta, he needs to know what fits. Packing problems take more than one step, so use the same plan every time.",
  "visual": big("12 ÷ 2 · 6 ÷ 2 · 4 ÷ 2", "6 crates long × 3 wide × 2 tall = 36 crates"),
  "steps": steps("<b>The plan:</b> 1. Read it all and find what it asks for: a volume, a missing measurement, or a number of boxes. 2. Write what you know. 3. One step at a time. 4. Label the answer and check that it makes sense.",
                 "<b>How many fit?</b> A space is 12 feet long, 6 feet wide and 4 feet tall. Crates are cubes with 2-foot edges. Fit them one direction at a time: 12 ÷ 2 = 6 long, 6 ÷ 2 = 3 wide, 4 ÷ 2 = 2 tall. 6 × 3 × 2 = <b>36 crates</b>.",
                 "<b>Check with volume.</b> The space is 12 × 6 × 4 = 288 cubic feet. One crate is 2 × 2 × 2 = 8 cubic feet. 288 ÷ 8 = 36. ✔",
                 "<b>What is left?</b> Ms. Lindqvist's cold room is 18 × 10 × 9 = 1,620 cubic feet. The cooling fan takes up 120 cubic feet. 1,620 − 120 = <b>1,500 cubic feet</b> for peaches.",
                 "<b>Doubling.</b> Double just ONE measurement and the volume doubles. A 5 by 4 by 3 box holds 60 cubic feet. Make it 6 tall and it holds 5 × 4 × 6 = <b>120 cubic feet</b>."),
  "tip": "Read the question twice: a volume, a missing measurement, or a number of boxes?",
  "notes": N("He underlines what each problem asks for before he starts. For the crates, he sketches the floor of the space on grid paper (12 by 6, 1 square = 1 foot) and draws the 2-foot crates on it: 6 by 3, then 2 layers.",
             "Pathways' real-world and Boss questions are all two or three steps like these.", "Why is 288 ÷ 2 = 144 crates wrong?", "A crate is 2 feet in EVERY direction, so it takes 8 cubic feet, not 2. Dividing each direction by 2 (or the volume by 8) gives 36.")},
 {"type": "tap", "kick": "Your turn", "title": "Packing jobs", "text": "Underline what the question asks for. One step at a time.",
  "items": [fit("The space in Mr. Kowalski's small truck", 14, 8, 6, 2), left("A cold room", 16, 10, 8, 95, "Metal shelves"),
            M("A shipping box is 9 inches long, 5 inches wide and 2 inches tall. Uncle Thaddeus <b>doubles the length</b> and keeps the width and height the same. What is the new volume?", "180 cubic inches",
              [("90 cubic inches", "That is the volume BEFORE the change: 9 × 5 × 2 = 90."), ("360 cubic inches", "That doubles two measurements. Only the length doubles."), ("99 cubic inches", "That adds 9 to the old volume. Doubling the length doubles the volume.")], 0,
              "The old box: 9 × 5 × 2 = 90 cubic inches. The new box: 18 × 5 × 2 = <b>180 cubic inches</b>. Doubling one measurement doubles the volume.")],
  "notes": N("Hands off. He writes each step on paper with its label.", ask="How many crates fit along the 14-foot side? How do you know?", listen="14 ÷ 2 = 7. Then 4 wide and 3 tall: 7 × 4 × 3 = 84. Watch for 672 ÷ 2 = 336 and for 1,280 typed without subtracting the shelves.")},
 {"type": "tap", "kick": "Find the mistake", "title": "Be the checker", "text": "Each one has a mistake. Find it.",
  "items": [
   M("Otis says a bin with a base area of <b>40 square feet</b> and a height of <b>6 feet</b> has a volume of <b>46 cubic feet</b>. What did he do wrong?", "He added. Multiply the base area by the height: 40 × 6 = 240 cubic feet.",
     [("He should divide: 40 ÷ 6.", "Dividing finds a missing measurement. Here both measurements are known, so multiply."), ("Nothing. 46 cubic feet is correct.", "40 + 6 = 46 is adding. One layer holds 40 cubes, and there are 6 layers."), ("He should double the base first: 80 + 6 = 86.", "Nothing gets doubled or added. V = B × h.")], 1,
     "V = B × h. The base area is one layer of 40 cubes, and there are 6 layers: 40 × 6 = <b>240 cubic feet</b>."),
   M("Priya finds the volume of a box that is 7 inches by 3 inches by 2 inches. She writes <b>42 square inches</b>. What should she fix?", "The unit. Volume is measured in cubic inches: 42 cubic inches.",
     [("The number. 7 × 3 × 2 = 12.", "7 + 3 + 2 = 12 is adding. 7 × 3 × 2 = 42 is right."), ("The number. She should stop at 7 × 3 = 21.", "21 is only the base area, one layer. There are 2 layers."), ("Nothing. Square inches is the right unit.", "Square inches measure flat area. The space inside a box is measured in cubic inches.")], 3,
     "Her number is right: 7 × 3 × 2 = 42. But volume is measured in <b>cubic</b> units. Square inches measure area."),
   M("A shed holds <b>180 cubic feet</b>. It is 6 feet long and 5 feet wide. Lena says it is <b>30 feet tall</b>, because 180 ÷ 6 = 30. Which check proves she made a mistake?", "6 × 5 × 30 = 900, not 180. She must divide by the base area: 180 ÷ 30 = 6 feet.",
     [("30 is an even number, so it cannot be a height.", "Even numbers can be heights. Multiply back to check instead."), ("She should subtract: 180 − 6 − 5 = 169 feet.", "Volume is not found by adding or subtracting the edges."), ("She should divide by 5 instead: 180 ÷ 5 = 36 feet.", "That still uses only one measurement. Use the whole base: 6 × 5 = 30.")], 0,
     "Check by multiplying back: 6 × 5 × 30 = 900, far too big. The base area is 6 × 5 = 30 square feet, and 180 ÷ 30 = <b>6 feet</b>. Check: 6 × 5 × 6 = 180. ✔")],
  "notes": N("He says which step went wrong and proves it by multiplying back.", "These are the three big volume mistakes: adding, the wrong unit, and dividing by only one measurement.", "How does “multiply back” catch Lena's mistake?", "6 × 5 × 30 = 900, not 180. The check step catches it every time.")},
 {"type": "tap", "kick": "Exit ticket", "title": "Math check", "text": "On your own. Paper first, then type.",
  "items": [missing("A shipping box", 540, 12, 9, "inches"), comp("A set of concrete steps", (9, 4, 2), (5, 4, 2), "feet")],
  "notes": N("Hands off. Note his first answers. Then switch to reading (10:05).", listen="5 inches and 112 cubic feet. Both right on the first try means he is ready for Pathways Week 19 Math (Saturday on his task list). Watch for 45 (540 ÷ 12, one measurement only) and 2,880 (72 × 40).")},
 {"type": "vocab", "kick": "Word Power", "title": "Reading words for today", "text": "Tap each card. Read the word, the meaning and the example out loud.", "words": READW,
  "notes": N("He reads each card aloud and covers it. Extra time on topic and theme: mixing them up is the number one mistake this week.", "Now we switch to reading. Three texts today, three genres, and one message they all share.", "You read poems in Lesson 8 and a play in Lesson 12. What genre is a short animal story that ends with a lesson?", "A fable. Have him spell theme and summary out loud: t-h-e-m-e, s-u-m-m-a-r-y.")},
 {"type": "learn", "kick": "Learn", "title": "Topic or theme?", "text": "Read the fable out loud. Then find its topic and its theme.", "visual": passage(CROW),
  "steps": steps("<b>Topic:</b> what the text is about, in a word or two. Here: <b>a crow and a pitcher</b>.",
                 "<b>Theme:</b> the message about life, in a full sentence that is true outside the story too. Here: <b>Small steps, repeated, can solve a big problem.</b>",
                 "<b>Not a theme:</b> “Pebbles” or “patience” (one word is still a topic). “Keep trying.” (a command). “The Crow dropped pebbles into the pitcher.” (one event from the story).",
                 "<b>Four theme clues:</b> 1. What problem does the character face? 2. What does the character try first, and does it work? 3. What changes, and what is learned? 4. What would that lesson mean for anyone?",
                 "<b>Each genre shows its theme in its own way.</b> A fable states it as a <b>moral</b> in the last line. A real-life story shows it through what a character learns. A poem shows it with images, and the speaker often says it in the last stanza."),
  "tip": "Topic = a word or two. Theme = a full sentence about life.",
  "notes": N("He reads the fable aloud. On the whiteboard, make two columns: Topic | Theme. He fills in both for the fable, then you write the three wrong kinds (one word, a command, one event) under them.",
             "A theme has to work for people who have never met a crow. It is about life, not about this one bird.", "What did the Crow try first? Did it work?", "Reaching with her beak and tipping the pitcher: both failed. Then she changed to something small and steady. That change is where the theme lives.")},
 {"type": "tap", "kick": "Read", "title": "Pepper and the Top Rail", "text": "Read the story out loud. Watch what Tessa tries first, what changes, and what she learns.", "visual": passage(PEPPER),
  "items": [
   M("What does Tessa try <b>first</b>, and does it work?", "She gallops Pepper straight at the big jump, and he refuses three times.",
     [("She lays the rail on the ground, and Pepper steps over it.", "That comes later, and it is Uncle Femi's idea (paragraph 4)."), ("She asks Uncle Femi to ride Pepper, and he clears the jump.", "Uncle Femi never rides Pepper. He gives advice."), ("She raises the rail one notch a week, and Pepper knocks it down.", "That is what she does AFTER the advice, and it works over time.")], 2,
     "Paragraph 2: she points Pepper straight at the jump and gallops. He stops, and “twice more, Pepper stopped.” <b>Going straight for the big goal fails.</b>"),
   F("In paragraph 4, Uncle Femi says, “When this is easy, raise it one ________.” Type the missing word.", ["notch"], "“Raise it one <b>notch</b>.” One small step up at a time.", "Look at the last sentence of paragraph 4.", "It starts with n-o."),
   M("Which sentence states the <b>theme</b> of the story?", "A big goal is reached one small step at a time.",
     [("Ponies and jumping", "That is the topic: what the story is about, in a few words. A theme is a full sentence about life."), ("Pepper finally sailed over the top rail.", "That is an event from the story. A theme is the message the events show."), ("Start small.", "That is a command. A theme is a statement about life.")], 1,
     "Tessa fails when she goes straight for the top rail, and she succeeds by raising it one notch at a time. The message: <b>a big goal is reached one small step at a time</b>.")],
  "notes": N("He reads aloud and highlights what Tessa tries first in color 1 (paragraph 2) and what changes in color 2 (paragraphs 4 and 5).", ask="Who gives the advice that changes what Tessa does?", listen="Uncle Femi. In a real-life story, the theme shows in the change: what she did before the advice, what she did after, and how it turned out.")},
 {"type": "tap", "kick": "Read", "title": "One theme, two genres", "text": "Read the poem out loud. The <b>speaker</b> is the voice talking in the poem. Read the last stanza slowly.", "visual": passage(DROP),
  "items": [
   F("In which stanza does the speaker state the lesson directly to the reader? Type the stanza number.", ["4", "four", "stanza 4", "fourth", "the fourth"], "<b>Stanza 4</b> turns to “you”: when your goal seems far away, add one drop, and then one more.", "Find the stanza that says “you” and “your.”", "It is the last stanza.", NUM),
   M("Which sentence states a theme that fits <b>BOTH</b> the story and the poem?", "A big goal is reached one small step at a time.",
     [("Raindrops fill the rivers.", "That is about the poem only, and it is a fact about rain, not a message about life."), ("Ponies can learn to jump.", "That is about the story only."), ("Never give up on rainy days.", "That is a command, and neither text is about rainy days.")], 3,
     "One notch at a time gets Pepper over the top rail. One drop at a time makes the sea. Different topics, different genres, <b>same theme</b>."),
   M("How do the story and the poem show the theme <b>differently</b>?", "The story shows it through what Tessa does and learns. The poem shows it with images of raindrops, then states it in the last stanza.",
     [("Both state the theme as a moral in the last line.", "A stated moral belongs to a fable. The story never states its theme."), ("The story states the theme in paragraph 1. The poem never hints at it.", "Paragraph 1 gives Tessa's goal, not the theme. And the poem's last stanza says it straight out."), ("The poem has characters who talk. The story is written in stanzas.", "It is the other way around: the story has characters and dialogue, and the poem has stanzas.")], 0,
     "A real-life story shows its theme through a character's change. A poem builds it with images and often says it near the end.")],
  "notes": N("He reads the poem aloud once. On the whiteboard, line them up in three rows: Fable (pebble by pebble), Story (notch by notch), Poem (drop by drop).", "Three topics: a crow, a pony, the rain. One theme.", "In the poem, what plays the same part as one notch on the jump?", "One drop of rain. Each is a small step that adds up. If he says “the sea,” ask which thing is small and which is the big goal.")},
 {"type": "learn", "kick": "Learn", "title": "Summarize in four steps", "text": "A summary retells only the most important ideas. Use the same four steps every time.",
  "visual": big("who · problem · key events · cut and check", "four steps to a strong summary"),
  "steps": steps("<b>1. Who or what?</b> Name the main character. For a poem, name the main things the speaker describes.",
                 "<b>2. Problem or big idea.</b> What does the character want, and what gets in the way?",
                 "<b>3. Key events in order:</b> beginning, turning point, ending.",
                 "<b>4. Cut and check.</b> Leave out tiny details, dialogue and your opinions. Use your own words. Do not copy 4 or more words in a row.",
                 "<b>Weak:</b> “I liked the crow. She found a pitcher and it was heavy and she is so smart.” (Opinions, a small detail, and no ending.)<br><b>Strong:</b> “A thirsty crow cannot reach the water at the bottom of a pitcher. She drops in pebbles one at a time until the water rises high enough to drink.”",
                 "<b>Summary or theme?</b> A summary tells what <b>happens</b>. A theme tells what it <b>means</b>."),
  "tip": "Summary = what happens. Theme = what it means.",
  "notes": N("Write the weak summary on the whiteboard. He crosses out the opinions and the tiny detail, then says a strong one out loud before you show the last two steps.", "A summary has no “I think” and no “I liked.” It is short, in order, in your own words.", "Is “Little by little does the trick” a summary or a theme?", "A theme (the moral). It tells what the story means, not what happens in it.")},
 {"type": "order", "kick": "Summary builder", "title": "Key events in order", "text": "A summary keeps the key events in order. Tap the five key events of <b>Pepper and the Top Rail</b> from first to last.",
  "steps": ["Tessa sets a goal: ride Pepper over the big red jump.", "She gallops Pepper straight at the jump, and he refuses.", "Uncle Femi lays the rail on the ground and tells her to start there.", "Week by week, the rail goes up one notch at a time.", "At the end of August, Pepper sails over the top rail."],
  "why": "Goal, first try, turning point, slow progress, ending. Those five events ARE the summary. The pole on the dirt and the laughing are small details that can be cut.", "hint": "Start with what Tessa wants. End with the jump.",
  "notes": N("He reads each event out loud as he taps it. Then he says the whole summary in two sentences without looking.", ask="Which event is the turning point?", listen="Uncle Femi's advice (the rail on the ground). Everything changes after it.")},
 {"type": "tap", "kick": "Exit ticket", "title": "Words from memory", "text": "No word list. Type the answer.",
  "items": [
   F("The message about life that a text shows, written as a full sentence, is its ________.", ["theme", "the theme"], "It is the <b>theme</b>.", "It is not the topic. It is the message, in a full sentence.", "It starts with t-h-e."),
   F("“Little by little does the trick” is stated in the last line of the fable. A lesson stated that way is called the ________.", ["moral", "the moral"], "It is the <b>moral</b>.", "Fables end with one.", "It starts with m-o-r."),
   F("A short retelling of only the most important ideas, in order and in your own words, is a ________.", ["summary", "a summary"], "It is a <b>summary</b>.", "It tells what happens, not what it means.", "It starts with s-u-m.")],
  "notes": N("No peeking at the vocab slides. A missed word is said three times, spelled out loud, then typed again.", listen="Spelling counts on Pathways: t-h-e-m-e, m-o-r-a-l, s-u-m-m-a-r-y (two m's).")},
 {"type": "learn", "kick": "Wrap-up", "title": "Two big skills", "text": "You measured the space inside boxes, and you found one message inside three different texts.",
  "steps": steps("<b>Volume:</b> cubes in one layer × the number of layers. V = l × w × h, or V = B × h. The answer is in cubic units.",
                 "<b>Missing measurement:</b> base, divide, check. <b>Composite figure:</b> split, find, add.",
                 "<b>Packing problems:</b> read the question twice, one step at a time, label the answer.",
                 "<b>Theme:</b> a full sentence about life. Not one word, not a command, not one event. <b>Summary:</b> who, problem, key events in order, cut and check."),
  "tip": "Before you type a volume: did you multiply all three? Is the question asking for something more?",
  "notes": N("Open the course page together and read this week's task list, one day at a time. Read the last line twice: spring break is March 13–21, there is no lesson on March 17, and Lesson 15 is Wednesday, March 24.",
             "Tonight: the after-class lesson and Show What You Know. Thursday: Pathways Week 19 Reading. Friday: Practice, Packet page 1 and your index cards. Saturday: Pathways Week 19 Math. Sunday: Packet page 2. Monday is your retake day, and Tuesday is the Practice set again. Over spring break, read 15 minutes a day.",
             "Say the two volume formulas, and tell me the difference between a topic and a theme, without looking.", "V = l × w × h and V = B × h. A topic is a word or two; a theme is a full sentence about life.")},
]

# ---------------- after-class lesson ----------------
def read3(text, q1, q2, q3): return [dict(q, visual=passage(text)) for q in (q1, q2, q3)]
SET1 = [lwh("A wooden peach bin", 13, 6, 5, "feet"), bh_mc("a storage tub", 42, 8, "inches", 2), missing("A cooler", 384, 8, 6, "feet"),
        comp("A sorting table", (8, 6, 2), (5, 6, 3), "feet"), left("Ms. Lindqvist's second cold room", 14, 10, 8, 180, "Fans and pipes"), layers("A candy tin", 7, 4, 3)] + read3(ANT,
        M("Which sentence states a <b>theme</b> of the fable?", "Getting ready ahead of time helps you through hard times.",
          [("An ant and a grasshopper", "That is the topic: what the fable is about, in a few words."), ("The Grasshopper sang under a sunflower all summer.", "That is an event from the fable, not its message."), ("Work harder.", "That is a command. A theme is a statement about life.")], 1,
          "The Ant prepares and is ready for winter. The Grasshopper does not, and he has nothing. The moral says it: prepare today for the needs of tomorrow."),
        M("Which is the <b>best summary</b> of the fable?", "An ant stores food all summer while a grasshopper sings and laughs at her. When winter comes, the ant has plenty and the grasshopper has nothing.",
          [("The Grasshopper sat under a sunflower. Snow covered the fields. The Ant had a nest.", "It lists small details with no connections, and it leaves out the problem."), ("I think the Grasshopper was lazy and the Ant should have shared with him.", "That is an opinion. A summary leaves opinions out."), ("An ant and a grasshopper become best friends and gather seeds together all summer.", "That did not happen. A summary never changes the events.")], 3,
          "It names both characters, what each one does, and how it ends, in order, in new words, with no opinions."),
        M("Which detail is <b>too small</b> to belong in a summary of the fable?", "The Grasshopper sat under a sunflower.",
          [("The Ant stored seeds all summer.", "That is a key event: it is why she is ready for winter."), ("The Grasshopper sang and did not prepare.", "That is a key event: it is why he has nothing."), ("In winter, the Grasshopper had nothing to eat.", "That is the ending. A summary needs it.")], 0,
          "Where he sat does not change what happens. A summary keeps the key events and cuts details like the <b>sunflower</b>.")) + [
        F("The last line of a fable states its lesson directly. That last line is called the ________.", ["moral", "the moral"], "It is the <b>moral</b>.", "Fables end with one. It starts with “Moral:”.", "It starts with m-o-r.")]
SET2 = [lwh("A cold storage closet", 16, 5, 4, "feet"), bh_mc("a berry crate", 85, 4, "inches", 0), missing("A shipping box", 450, 10, 9, "inches"),
        back("A two-part storage shed", 290, (7, 5, 4), "feet"), fit("The back of a delivery van", 16, 6, 4, 2), layers("A gift box", 9, 3, 5)] + read3(SEED,
        M("What is the <b>topic</b> of the poem (not its theme)?", "Planting a seed and waiting for it to grow",
          [("Good things can take time, so keep going even when you cannot see results yet.", "That is a full-sentence message about life: the theme, not the topic."), ("A week of heavy rain", "The poem never mentions rain."), ("A tall tree that falls in a storm", "There is no storm, and the tree is a tiny sprout.")], 2,
          "The topic is what the poem is about in a few words: <b>planting a seed and waiting</b>."),
        M("Which sentence states the <b>theme</b> of the poem?", "Good things can take time, so keep going even when you cannot see results yet.",
          [("Seeds", "One word is only a topic. A theme is a full sentence."), ("Water your plants.", "That is a command about plants. A theme is a statement about life."), ("The speaker pushed a seed into the dirt.", "That is one event from stanza 1.")], 0,
          "The seed looks like nothing for a week, but the roots are working. Stanza 3 says it: some things you start take time to show."),
        M("How does the poem show its theme?", "Stanzas 1 and 2 show it with the seed, and stanza 3 says it straight to the reader.",
          [("It states the theme as a moral before stanza 1.", "A stated moral belongs to a fable, and this poem has none."), ("It shows it through two characters who argue.", "The poem has one speaker and no argument."), ("It never shows a theme. Poems only describe things.", "Poems have themes. Read stanza 3 again.")], 3,
          "A poem builds its theme with images (the seed, the hidden roots, the sprout). Then the speaker states it in the last stanza.")) + [
        F("A fable, a poem and a real-life story are three different kinds of writing. Each kind is called a ________.", ["genre", "a genre"], "Each kind of writing is a <b>genre</b>.", "It is a French word that means “kind.”", "It starts with g-e-n.")]
SET3 = [lwh("A walk-in cooler", 12, 9, 3, "feet"), bh_mc("a hat box", 38, 9, "inches", 3), missing("A wash tank", 392, 7, 8, "feet"),
        comp("A loading platform", (11, 2, 3), (6, 2, 5), "feet"),
        F("Uncle Thaddeus builds <b>3 raised beds</b> for young peach trees. Each bed is <b>10 feet</b> long, <b>2 feet</b> wide and <b>2 feet</b> deep. One bag of soil fills <b>4 cubic feet</b>. How many bags does he need to fill all 3 beds?", "30",
          f"One bed: 10 × 2 × 2 = {10*2*2} cubic feet. Three beds: {10*2*2} × 3 = {10*2*2*3} cubic feet. Bags: {10*2*2*3} ÷ 4 = <b>{10*2*2*3//4} bags</b>.", "Three steps. Volume of one bed, then all 3 beds, then divide by what one bag fills.", "One bed is 40 cubic feet.", NUM),
        layers("A tin of peach candy", 5, 5, 6)] + read3(GLOVE,
        M("Which sentence states a <b>theme</b> of the story?", "Telling the truth, even when it is hard, keeps a friend's trust.",
          [("Honesty", "One word is only a topic. A theme says something ABOUT honesty in a full sentence."), ("Marcus left Eli's glove on the bench.", "That is an event from paragraph 1."), ("Never borrow things.", "That is a command, and it is not what the story shows. Eli lends Marcus another glove.")], 2,
          "Lying would be easier, but Marcus tells the truth and helps pay. Eli thanks him and offers his old glove: the friendship holds."),
        M("Which is the <b>best summary</b> of The Borrowed Glove?", "Marcus loses a glove he borrowed from his friend Eli. Instead of lying about it, he tells Eli the truth and helps pay for a new one, and Eli stays his friend.",
          [("Marcus has ten dollars of chore money. The game was on Saturday. Eli has an old glove.", "It lists small details and leaves out the problem and the choice Marcus makes."), ("Marcus was careless, and I would be really mad if I were Eli.", "That is an opinion. A summary leaves opinions out."), ("Someone steals Eli's glove from Marcus's bag, and the two boys search for the thief.", "That is the lie Marcus thought about telling. It never happened.")], 1,
          "It gives the main character, the problem, the choice he makes and the ending, in order and in new words."),
        M("Dana wrote: “The theme of the story is baseball.” What is wrong with her answer?", "Baseball is only a topic word. A theme is a full sentence about life, such as a message about telling the truth.",
          [("Nothing is wrong. One word is always a complete theme.", "One word can only be a topic. A theme is a full sentence."), ("The theme should be “gloves,” because the glove is the most important thing.", "“Gloves” is still one word: a topic, not a theme."), ("A real-life story cannot have a theme. Only fables do.", "Every genre can show a theme. A story shows it through what a character does and learns.")], 0,
          "A topic is a word or two. A <b>theme</b> is a full sentence that says something about life, and here it is about honesty, not baseball.")) + [
        F("“Marcus loses a borrowed glove, tells his friend the truth and helps pay for it.” That short retelling of the key events is a ________ of the story.", ["summary", "a summary"], "It is a <b>summary</b>: what happens, in order, in new words.", "It tells what happens, not what it means.", "It starts with s-u-m.")]
for S in (SET1, SET2, SET3): assert len(S) == 10

slides = [
 {"type": "hello", "title": "The Peach Packing House: On Your Own", "text": "In class you built boxes out of cubes, used two volume formulas, found missing measurements, and found one theme in a fable, a story and a poem. Now you do it on your own. Keep paper and a pencil next to you. Work every volume problem on paper first.", "visual": {"kind": "emoji", "text": "🍑📦🧊📖"}},
 {"type": "talk", "kick": "Say it", "title": "Explain it out loud", "text": "Say these to a grown-up, or say them out loud to yourself.",
  "prompts": ["Why does “cubes in one layer × number of layers” give the volume of a box?", "A box holds 432 cubic feet. It is 9 feet long and 8 feet wide. How do you find its height?", "How do you find the volume of a figure made of two prisms?", "What is the difference between a topic and a theme? Between a summary and a theme?"],
  "starters": ["Every layer has the same … so …", "First I find the base … then I divide …", "I split it, then I … and then I …", "A topic is … but a theme is …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Review your words", "text": "Say the meaning out loud first. Then flip the card to check yourself.", "words": MATHW + READW},
 {"type": "learn", "kick": "Remember", "title": "Volume, three ways", "text": "A gift crate is <b>14 inches long, 5 inches wide and 4 inches tall</b>.", "visual": big("14 × 5 × 4 = 280", "cubic inches"),
  "steps": steps(f"<b>1. Volume.</b> V = l × w × h. 14 × 5 = {14*5}, and {14*5} × 4 = <b>{14*5*4} cubic inches</b>. Or V = B × h: the base is {14*5} square inches, times 4 layers.",
                 f"<b>2. A missing measurement: base, divide, check.</b> A box holds 280 cubic inches. It is 14 long and 5 wide. Base: 14 × 5 = 70. Divide: 280 ÷ 70 = <b>4 inches</b> tall. Check: 14 × 5 × 4 = 280. ✔",
                 f"<b>3. A composite figure: split, find, add.</b> Prism A is 6 × 3 × 2 = {6*3*2}. Prism B is 2 × 3 × 4 = {2*3*4}. Total: {6*3*2} + {2*3*4} = <b>{6*3*2+2*3*4} cubic units</b>.",
                 "<b>4. Packing problems.</b> Read the question twice. Is it asking for a volume, a missing measurement, or a number of boxes? One step at a time."),
  "tip": "Multiply all three. Never add. Label it cubic."},
 {"type": "tap", "kick": "Try it", "title": "Cubes, layers and formulas", "text": "Write the formula first. Then type.",
  "items": [layers("A sample box", 8, 3, 4), lwh("A pallet of peach boxes", 11, 7, 2, "feet"),
            M("The base of a cooler has an area of <b>75 square inches</b>. The cooler is <b>6 inches</b> tall. What is its volume?", "450 cubic inches",
              [("81 cubic inches", "That adds 75 + 6. Multiply the base area by the height."), ("450 square inches", "The number is right, but volume is measured in CUBIC inches."), ("4,500 cubic inches", "That is 10 times too big. 75 × 6 = 450.")], 3, "V = B × h = 75 × 6 = <b>450 cubic inches</b>.")]},
 {"type": "tap", "kick": "Try it", "title": "Missing measurements", "text": "Base, divide, check.",
  "items": [missing("A peach bin", 336, 8, 6, "feet"),
            F("A storage room holds <b>600 cubic feet</b>. It is <b>10 feet</b> long and <b>5 feet</b> tall. How wide is it? Type the number of feet.", "12", "Multiply what you know: 10 × 5 = 50. Divide: 600 ÷ 50 = <b>12 feet</b> wide. Check: 10 × 12 × 5 = 600. ✔", "The missing measurement is the width this time. Multiply the two you know, then divide the volume by that number.", "10 × 5 = 50.", NUM),
            cube("A shipping crate", 10, "inches")]},
 {"type": "tap", "kick": "Try it", "title": "Composite figures", "text": "Split, find, add. Or work backward.",
  "items": [comp("A concrete ramp", (12, 3, 2), (4, 3, 3), "feet"), back("A cooling building", 400, (10, 6, 4), "meters"),
            M("Prism A is 5 × 4 × 3 = 60 cubic feet. Prism B is 2 × 4 × 5 = 40 cubic feet. Which shows the right way to find the total volume?", "60 + 40 = 100 cubic feet",
              [("60 × 40 = 2,400 cubic feet", "Never multiply the two volumes. The prisms sit side by side, so their volumes add."), ("60 − 40 = 20 cubic feet", "Subtracting finds a missing part when you know the total. Here you want the total."), ("5 + 4 + 3 + 2 + 4 + 5 = 23 cubic feet", "Adding the edges does not measure the space inside.")], 1, "The two prisms do not overlap, so the total is the sum: 60 + 40 = <b>100 cubic feet</b>.")]},
 {"type": "tap", "kick": "Try it", "title": "Packing problems", "text": "Underline what the question asks for.",
  "items": [fit("A storage space", 10, 8, 4, 2), left("The big cold room", 15, 12, 10, 260, "Cooling units"),
            F("The packing house has <b>4 planter boxes</b>. Each one is <b>6 feet</b> long, <b>2 feet</b> wide and <b>2 feet</b> deep. One bag of soil fills <b>3 cubic feet</b>. How many bags fill all 4 boxes?", "32",
              f"One box: 6 × 2 × 2 = {6*2*2} cubic feet. Four boxes: {6*2*2} × 4 = {6*2*2*4} cubic feet. Bags: {6*2*2*4} ÷ 3 = <b>{6*2*2*4//3} bags</b>.", "Three steps. Volume of one box, then all 4 boxes, then divide by what one bag fills.", "One box is 24 cubic feet.", NUM)]},
 {"type": "tap", "kick": "Read", "title": "Hay Day", "text": "Read the story. Then answer.", "visual": passage(HAY),
  "items": [
   M("What does Bayo try <b>first</b>, and does it work?", "He moves the bales alone, and he is worn out after six of the forty.",
     [("He asks Tessa for help, and they finish in an hour.", "He says “I don't need any help.” Tessa helps later, without being asked."), ("He waits for the rain to stop, and the hay stays dry.", "He never waits. The rain is the reason he must hurry."), ("He makes a line with Uncle Femi, and it is too slow.", "The line comes last, and it works.")], 0,
     "Paragraph 2: by the sixth bale, his arms are shaking, and there are forty bales. <b>Doing it alone is not working.</b>"),
   M("Which sentence states the <b>theme</b> of Hay Day?", "A hard job gets done when people work together.",
     [("Hay bales and rain", "That is the topic, in a few words."), ("Bayo dragged six bales up the ramp.", "That is one event from paragraph 2."), ("Always help your cousin.", "That is a command. A theme is a statement about life.")], 2,
     "Alone, Bayo moves 6 bales. Together, three people move the rest before the rain. The message: <b>a hard job gets done when people work together</b>."),
   M("Which is the <b>best summary</b> of Hay Day?", "Bayo tries to move forty hay bales by himself before a storm, but he tires out quickly. When he lets Tessa and Uncle Femi help, they get all the hay into the barn just in time.",
     [("Bayo's arms were shaking. Tessa held one end of a bale. The first raindrops hit the dust.", "It lists small details and never tells the problem or the ending."), ("Bayo was foolish to turn down help, and I think Tessa was very kind.", "That gives opinions. A summary leaves them out."), ("Bayo carries all forty bales into the barn alone before the rain starts.", "That is not what happens. He cannot do it alone.")], 3,
     "Main character, problem, turning point and ending, in order, in new words, with no opinions.")]},
 {"type": "tap", "kick": "Read", "title": "One theme, two genres", "text": "Read the poem. Think about Hay Day while you read.", "visual": passage(OARS),
  "items": [
   F("Which stanza of Side by Side gives advice straight to the reader? Type the stanza number.", ["3", "three", "stanza 3", "third", "the third"], "<b>Stanza 3</b> turns to the reader: when the load is more than yours, do not fight it on your own.", "Find the stanza that gives advice.", "It is the last stanza.", NUM),
   M("Which sentence states a theme that fits <b>BOTH</b> Hay Day and the poem?", "People get farther together than one person does alone.",
     [("Boats need oars.", "That is a fact about boats, and it has nothing to do with Hay Day."), ("Rowing a boat on a lake", "That is the topic of the poem, not a theme."), ("Rain can ruin hay.", "That is a fact from the story only.")], 1,
     "One oar spins in circles, and one boy tires after six bales. Many oars, and many hands, get the job done. Different topics, <b>same theme</b>."),
   M("In the poem, which image plays the same part as <b>Bayo dragging bales alone</b>?", "One oar spinning the boat in circles",
     [("Four oars crossing the lake", "That is the teamwork that works, like the line of three people."), ("The farthest shores", "That is the goal, like getting the hay into the barn."), ("The sewing thread", "That describes how straight the boat goes with four oars.")], 2,
     "One oar alone works hard and gets nowhere, just like one boy with forty bales.")]},
 {"type": "tap", "kick": "Word Power", "title": "Use your words", "text": "Type the word from memory.",
  "items": [
   F("The amount of space inside a box is its ________.", ["volume", "the volume"], "It is the <b>volume</b>.", "It is not the area. Area is flat.", "It starts with v-o-l."),
   F("Volume is measured in ________ units, like ________ feet. (The same word fits both blanks.)", ["cubic", "cubic units"], "Volume is measured in <b>cubic</b> units.", "Area uses square units. Volume uses the word that comes from “cube.”", "It starts with c-u-b."),
   F("A solid made of two prisms joined together is a ________ figure.", ["composite", "composite figure"], "It is a <b>composite</b> figure.", "You split it, find each volume, and add.", "It starts with c-o-m-p."),
   F("A fable, a poem and a real-life story are each a different ________.", ["genre", "kind of writing"], "Each one is a different <b>genre</b>.", "It means a kind of writing.", "It starts with g-e-n.")]},
 {"type": "recall", "kick": "Remember", "title": "Lessons 11, 12 and 13", "text": "Keep these skills sharp.",
  "items": [
   F("Lesson 11: <b>1/5 ÷ 4 = ____</b>", ["1/20"], "Sharing a unit fraction: keep the 1 and multiply the denominator. 5 × 4 = 20, so 1/5 ÷ 4 = <b>1/20</b>. Check: 1/20 × 4 = 4/20 = 1/5. ✔", "Each share is SMALLER than 1/5. Keep the 1 on top and multiply the denominator by 4.", "5 × 4 = 20.", "Example: 1/8"),
   F("Lesson 12: <b>0.56 ÷ 8 = ____</b>", ["0.07", ".07"], "56 hundredths ÷ 8 = 7 hundredths = <b>0.07</b>. The 0 in the tenths place holds the spot. Check: 0.07 × 8 = 0.56. ✔", "56 hundredths ÷ 8 is 7 hundredths. Where does the 7 go?", "You need a placeholder zero.", "Example: 0.25"),
   F("Lesson 13: three angles sit on a straight line. Two of them are <b>52°</b> and <b>73°</b>. The third angle is ____ degrees.", "55", f"A straight line is 180°. 52 + 73 = {52+73}, and 180 − {52+73} = <b>{180-52-73}°</b>.", "Add the two angles you know. Then subtract from 180.", "52 + 73 = 125.", NUM)]},
 {"type": "check", "title": "Show What You Know", "sets": [SET1, SET2, SET3]},
]

practice = {"intro": "Three tries on each one. Only your first try counts. Work every volume problem on paper first, and read the question twice: does it ask for a volume, a missing measurement, or a number of boxes?",
 "questions": [
  F("Lesson 11 review. <b>1/3 ÷ 6 = ____</b>", ["1/18"], "Keep the 1 and multiply the denominator: 3 × 6 = 18. <b>1/18</b>. Check: 1/18 × 6 = 6/18 = 1/3. ✔", "Sharing 1/3 six ways makes smaller pieces. Multiply the denominator by 6.", "3 × 6 = 18.", "Example: 1/8"),
  F("Lesson 12 review. <b>9.6 ÷ 4 = ____</b>", ["2.4", "2.40"], "9 ones ÷ 4 = 2 ones with 1 left over. 16 tenths ÷ 4 = 4 tenths. <b>2.4</b>. Check: 2.4 × 4 = 9.6. ✔", "Divide like whole numbers, and put the decimal point straight above the one in 9.6.", "96 ÷ 4 = 24.", "Example: 2.5"),
  F("Lesson 13 review. Three angles meet at a point and fill the whole turn around it. Two of them are <b>140°</b> and <b>130°</b>. The third angle is ____ degrees.", "90", f"A full turn is 360°. 140 + 130 = {140+130}, and 360 − {140+130} = <b>{360-270}°</b>.", "A full turn is 360°. Add the two you know, then subtract.", "140 + 130 = 270.", NUM),
  lwh("A stack of peach boxes", 14, 7, 3, "feet"),
  F("The base of a cooler has an area of <b>63 square inches</b>. The cooler is <b>7 inches</b> tall. What is its volume in cubic inches?", c(63*7), f"V = B × h = 63 × 7 = <b>{63*7} cubic inches</b>.", "V = B × h. Multiply the base area by the height.", "60 × 7 = 420 and 3 × 7 = 21.", NUM),
  missing("A storage box", 330, 11, 6, "inches"), comp("A work bench", (9, 3, 3), (4, 3, 2), "feet"), fit("A storage room", 10, 6, 6, 2),
  M("Ravi finds the volume of a box that is 8 feet by 5 feet by 2 feet. He writes <b>15 cubic feet</b>. What did he do wrong?", "He added the three measurements. Multiply them: 8 × 5 × 2 = 80 cubic feet.",
    [("He used the wrong unit. It should be 15 square feet.", "Cubic feet is the right unit for volume. The number is the problem."), ("Nothing. 15 cubic feet is correct.", "8 + 5 + 2 = 15 is adding. Volume multiplies."), ("He forgot to divide by the base area.", "Dividing finds a missing measurement. Here all three are known.")], 2,
    "8 + 5 + 2 = 15 adds the edges. Volume = 8 × 5 × 2 = <b>80 cubic feet</b>."),
  M("Which sentence states a <b>theme</b> of The Lion and the Mouse?", "Even a small kindness can come back to help you.",
    [("A lion and a mouse", "That is the topic, in a few words."), ("The Mouse chewed through the ropes.", "That is an event from the fable."), ("Be kind to mice.", "That is a command, and a theme is about life, not only about mice.")], 1,
    "The Lion's small kindness (letting the Mouse go) saves his life later. The moral says it: no act of kindness, however small, is ever wasted.", passage(LION)),
  F("This text ends with a moral that states its lesson. Which genre is it: a fable, a poem or a real-life story? Type the genre.", ["fable", "a fable"], "Animal characters and a moral in the last line: it is a <b>fable</b>.", "Which genre ends with “Moral:”?", "It starts with f-a-b.", vis=passage(LION)),
  F("“Horses” and “a river” each tell what a text is about in a word or two. A word or two like that is the text's ________, not its theme.", ["topic", "the topic"], "A word or two names the <b>topic</b>. A theme is a full sentence about life.", "It is the opposite of the full-sentence message.", "It starts with t-o-p.")]}

packet = {"title": "The Peach Packing House and Softer Than the Wind", "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.",
  "items": [{"type": "bank", "words": ["volume", "unit cube", "base", "composite figure", "theme", "summary"]},
            pfill("1. The amount of space inside a box is its ____________________."),
            pfill("2. A cube that is 1 inch long on every edge is a ____________________."),
            pfill("3. Loading dock steps made of two prisms are a ____________________."),
            pfill("4. A text's message about life, in a full sentence, is its ____________________."),
            pfill("5. A short retelling of only the key events is a ____________________.")]},
 {"title": "Part 2: Volume", "directions": "Multiply all three measurements. Never add. Label every volume with cubic units.",
  "items": [pfill("6. 5 × 4 × 3 = _____&nbsp;&nbsp;&nbsp;7. B = 30, h = 6: V = _____&nbsp;&nbsp;&nbsp;8. Cube with 3-inch edges: V = _____"),
            boxes(["<b>9.</b> A box holds <b>360 cubic inches</b>. It is 9 inches long and 8 inches wide. How tall is it?<br>Base: ______ × ______ = ______<br>Divide: ______ ÷ ______ = ______ inches<br>Check: ______ × ______ × ______ = ______",
                   "<b>10.</b> Dock steps are two prisms.<br>Prism A: 8 ft by 4 ft by 2 ft = ______<br>Prism B: 3 ft by 4 ft by 2 ft = ______<br>Total: ______ + ______ = ______ cubic feet"], 2.0),
            {"type": "choice", "text": "11. Circle the TWO correct ways to find the volume of a box that is 6 by 5 by 4.", "options": ["6 × 5 × 4", "6 + 5 + 4", "30 × 4", "30 + 4"]},
            {"type": "write", "text": "12. Ricky says a bin that is 5 feet by 4 feet by 2 feet has a volume of 11 cubic feet. Explain his mistake and write the correct volume.", "lines": 3}]}],
 [{"title": "Part 3: Makena's packing day", "directions": "Show your work in each box. Label every answer.",
   "items": [boxes(["<b>13.</b> A cold room is 12 feet long, 10 feet wide and 9 feet tall. What is its volume?<br><br>________ cubic feet",
                    "<b>14.</b> A shed is two prisms. Its total volume is 270 cubic feet. Prism A is 6 ft by 5 ft by 5 ft. What is the volume of Prism B?<br>________ cubic feet",
                    "<b>15.</b> A space is 8 feet long, 6 feet wide and 4 feet tall. How many crates with 2-foot edges fit?<br><br>________ crates",
                    "<b>16.</b> A room is 10 ft by 10 ft by 8 ft. Shelves take up 150 cubic feet. How much space is left?<br><br>________ cubic feet"], 1.3)]},
  {"title": "Part 4: Theme and summary", "directions": "Read the story.<br>(1) On her first morning at the packing house, Makena wanted to be the fastest packer on the line. (2) She dropped peaches into the box two at a time, and Uncle Thaddeus found three bruised ones on top. (3) “Fast is no good if the fruit gets hurt,” he said. (4) So Makena set each peach in its own paper cup, one by one. (5) By lunch, her boxes were the neatest on the table, and not one peach was bruised.",
   "items": [pfill("17. The topic, in a word or two: ______________&nbsp;&nbsp;&nbsp;The genre: ______________"),
             pfill("18. The turning point, where Makena starts to change, is sentence ______."),
             {"type": "choice", "text": "19. Circle the theme.", "options": ["Packing peaches", "Careful work beats fast work.", "Pack slowly."]},
             {"type": "write", "text": "20. Write a summary of the story in 2 or 3 sentences. Use your own words. No opinions.", "lines": 5}]}]]}

key = [("1", "volume"), ("2", "unit cube"), ("3", "composite figure"), ("4", "theme"), ("5", "summary (base is the extra choice)"),
 ("6", f"{5*4*3} cubic units"), ("7", f"{30*6} cubic units (V = B × h = 30 × 6)"), ("8", f"{3**3} cubic inches (3 × 3 × 3)"),
 ("9", f"Base: 9 × 8 = 72. Divide: 360 ÷ 72 = {360//72} inches. Check: 9 × 8 × {360//72} = 360."),
 ("10", f"Prism A: 8 × 4 × 2 = {8*4*2}. Prism B: 3 × 4 × 2 = {3*4*2}. Total: {8*4*2} + {3*4*2} = {8*4*2+3*4*2} cubic feet."),
 ("11", f"6 × 5 × 4 and 30 × 4 (both = {6*5*4}; 30 is the base area). 6 + 5 + 4 and 30 + 4 add instead of multiplying."),
 ("12", f"He added the three measurements (5 + 4 + 2 = 11). Volume multiplies: 5 × 4 × 2 = {5*4*2} cubic feet."),
 ("13", f"{c(12*10*9)} cubic feet (12 × 10 = 120; 120 × 9 = {c(12*10*9)})"), ("14", f"{270-6*5*5} cubic feet (Prism A: 6 × 5 × 5 = {6*5*5}; 270 − {6*5*5} = {270-6*5*5})"),
 ("15", f"{(8//2)*(6//2)*(4//2)} crates (8 ÷ 2 = 4 long, 6 ÷ 2 = 3 wide, 4 ÷ 2 = 2 tall; 4 × 3 × 2 = 24; check: {8*6*4} ÷ 8 = {8*6*4//8})"),
 ("16", f"{10*10*8-150} cubic feet (10 × 10 × 8 = {10*10*8}; {10*10*8} − 150 = {10*10*8-150})"),
 ("17", "Topic: packing peaches (or: a packing house, Makena's first day). Genre: a real-life story (a made-up story that could really happen)."), ("18", "Sentence 3 (Uncle Thaddeus's advice). Accept sentence 4, where she acts on it, if he explains."),
 ("19", "Careful work beats fast work. (“Packing peaches” is the topic; “Pack slowly.” is a command.)"),
 ("20", "Any 2 or 3 sentences in his own words with the main character, the problem, the turning point and the ending, and no opinions. For example: “Makena tries to pack peaches as fast as she can on her first day, but she bruises the fruit. After her uncle tells her that speed does not matter if the peaches get hurt, she packs them one at a time, and her boxes turn out the best.”")]
assert 6*5*4 == 120 and 360 % 72 == 0

L = {"student": "ethan", "n": 14, "title": "The Peach Packing House and Softer Than the Wind",
 "goal": "I can find the volume of a rectangular prism with unit cubes and with the formulas V = l × w × h and V = B × h, find a missing measurement, find the volume of a composite figure, and tell the theme of a fable, a story and a poem and write a short summary.",
 "card": {"desc": "You help Makena at a peach packing house in Fort Valley, Georgia: you build boxes out of <b>unit cubes</b>, find <b>volume</b> with V = l × w × h and V = B × h (15 × 8 × 5 = 600 cubic inches), find a missing height, add the two prisms of a <b>composite figure</b>, and work out how many crates fit in a truck. Then you read a fable, a story and a poem, find the one <b>theme</b> they share, and learn four steps for a strong <b>summary</b> (Pathways Week 19)."},
 "win": "Every box measured and every theme found. The truck is packed and ready for Atlanta. Enjoy your spring break!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet,
 "teacher": {
  "objective": "Math (35 min): Ethan builds a rectangular prism from unit cubes and explains volume as cubes in one layer × the number of layers, uses V = l × w × h and V = B × h and labels the answer in cubic units, finds a missing height or width in three named steps (base, divide, check), finds the volume of a composite figure made of two prisms (split, find, add) and works backward from a total, and solves Pathways-style packing problems: how many cube crates fit, how much space is left, and what doubling one measurement does. Reading (25 min): he tells a topic (a word or two) from a theme (a full sentence about life), finds the theme of a fable (stated as a moral), a real-life story (shown through what the character learns) and a poem (images, then the last stanza), names the one theme that fits two texts, uses four steps to summarize (who, problem, key events in order, cut and check), and types the reading words from memory.",
  "materials": ["The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
   f"24 small cubes in a bag: sugar cubes, dice or centimeter cubes all work (the 3 by 2 by 4 tin at {clock(ROWS, 3)}, rebuilt as 4 by 3 by 2)",
   f"One small empty box, such as a tissue box or a cracker box, and a ruler (he measures it to the nearest inch and finds its volume at {clock(ROWS, 4)})",
   f"Grid paper (the layer table at {clock(ROWS, 3)}; the 12 by 6 truck floor with 2-foot crates at {clock(ROWS, 6)})",
   f"Whiteboard and marker (the two candy boxes at {clock(ROWS, 1)}; base, divide, check at {clock(ROWS, 5)}; Topic | Theme columns at {clock(ROWS, 10)}; the weak summary at {clock(ROWS, 13)})",
   "Two highlighters or colored pencils (color 1 = what Tessa tries first, color 2 = what changes)",
   "10 index cards (Word Power; he writes the words in class and finishes the meanings on Friday)", "Pencil and paper"],
  "plan": plan(ROWS),
  "watch": [
   "<b>Adding instead of multiplying:</b> 15 + 8 + 5 = 28, or a base of 40 and a height of 6 giving 46. Go back to the cubes: one layer, then how many layers. Layers are equal groups, so multiply.",
   "<b>Units:</b> length in inches, area in square inches, volume in CUBIC inches. He says the unit out loud with every answer. Our lessons accept the number alone or the number with its unit; Pathways shows the unit beside the box and wants only the number.",
   "<b>Missing measurements:</b> he must divide by the whole base area, not by one measurement (432 ÷ 72, not 432 ÷ 9). The three named steps are always base, divide, check, and the check (multiply back) catches the mistake.",
   "<b>Composite figures:</b> ADD the two volumes (120 + 32). Multiplying them (120 × 32) is the mistake Pathways tests. When a total is given, subtract to find the other prism.",
   "<b>How many fit:</b> a 2-foot crate takes 8 cubic feet, not 2. He divides each direction by 2 and multiplies the three results, then checks by dividing the volumes.",
   "<b>Pathways Week 19 Math:</b> it opens with a warm-up on Week 18 angles, gives only 2 tries, and only the first try earns points. Its math lesson also has a <b>Fix the Sentence</b> round (quotation marks, its and it's, their and there, commas in a series, a verb that matches its subject): he retypes the sentence with the same words in the same order and fixes only the capitals, the punctuation or the one wrong word.",
   "<b>Topic or theme:</b> one word (“patience”) is only a topic; a command (“Be patient.”) is not a theme; one event is not a theme. A theme is a full sentence about life that is true outside the story.",
   "<b>Summary or theme:</b> a summary tells what happens; a theme tells what it means. A summary has no opinions (“I liked,” “I think”), keeps the events in order and uses his own words.",
   "<b>Pathways Week 19 Reading:</b> it uses a different fable (The Wind and the Sun), a story about a girl and a young horse (Pathways labels that genre with a longer word that means a story that could really happen; our lessons say real-life story), and a poem about a river, with a different shared theme, so nothing in class gives its answers away. It asks him to type one-word answers (the moral, a genre, a stanza number), to quote a sentence as evidence (The author writes, then a comma, quotation marks and the end mark inside), and to write a summary that is checked by three rules: enough words, no 4 words in a row copied from the text, and every key idea included. Its Fix the Sentence round puts the titles of poems, stories and fables inside quotation marks."],
  "packet_key": [{"item": a, "answer": b} for a, b in key],
  "notes": "<b>For you only (do not share with Ethan):</b> this lesson builds on Lesson 13 only lightly (every corner of a box is a right angle), so the warm-up is his Lesson 13 misses first: check his Lesson 13 Show What You Know score and his Pathways Week 18 scores before class, and if either is under 85, add one or two of the angle questions he missed on the whiteboard and put a retake on the Monday line of his task list. Volume leans on multiplication from Lesson 1 and division from Lesson 2; if 432 ÷ 72 is slow, let him write a multiples list for 72 the way he did for long division. Reading is a strength, so the reading block is short and practical: topic against theme, the theme of each genre, one theme across two texts, and the four summary steps, which is what Pathways Week 19 Reading scores. His weak spots are long multi-step procedures, TYPED answers and words from memory, so most items are typed, every missing-measurement problem uses the same three steps (base, divide, check), every composite figure uses split, find, add, and the 10 Word Power words go on index cards on Friday. The class texts (The Crow and the Pitcher, Pepper and the Top Rail, Drop by Drop) and the after-class texts (Hay Day, Side by Side, The Ant and the Grasshopper, The Seed, The Borrowed Glove, The Lion and the Mouse) are KCE texts, not the Pathways texts, and all the numbers are new. <b>Finish:</b> if both math exit-ticket problems are right on the first try, he is ready for Pathways Week 19 Math (Saturday on his task list, aim for 85). Pathways Week 19 Reading is on Thursday. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge; the family can print them from the Pathways pre/post page if he does the pencil breaks on paper. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). <b>Spring break:</b> there is no lesson on March 17 (break is March 13–21), so two weeks pass before Lesson 15 on Wednesday, March 24. His task list keeps the normal week and then asks only for 15 minutes of reading a day over the break. Lesson 15 is the Unit 4 review for Checkpoint 4, and it opens with a welcome back and a volume warm-up, so if he scores under 85 on Show What You Know, open the Formspree missed list at the start of Lesson 15: an adding mistake means 5 minutes with the cubes and layers; a missing-measurement mistake means base, divide, check on the whiteboard; a composite mistake means split, find, add with a drawing; a missed theme question means sorting answers into topic, theme, command and event out loud; a missed word means index-card practice. This lesson moves the Florida B.E.S.T. promotion skills volume (MA.5.GR.3.1, 3.2, 3.3) and theme and summarizing (ELA.5.R.1.2, ELA.5.R.3.2)."},
 "tasks": [
  'Wednesday (after class): do the <a href="lesson-14.html">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.',
  f'Thursday: do <a href="{PW}week19/reading.html" target="_blank">Pathways Week 19 Reading</a>. Use what you learned in class: a topic is a word or two, a theme is a full sentence about life, and a summary has no opinions. Read every choice before you pick. Aim for 85. If it is locked, type 1111.',
  f'Friday: do the <a href="practice-14.html">Practice</a> set. Then print the <a href="packet-14.html">Packet</a> and do <b>page 1</b>. On your index cards, write what these 10 words mean from memory: <b>{TEN}</b>. Check your cards on the Word Power slide.',
  f'Saturday: do <a href="{PW}week19/math.html" target="_blank">Pathways Week 19 Math</a>. Work every problem on paper, multiply all three measurements, and read each question twice before you press Check. Aim for 85. If it is locked, type 1111.',
  'Sunday: do <b>page 2</b> of the <a href="packet-14.html">Packet</a>.',
  'Monday is your retake day: if Pathways Week 19 Math or Reading is under 85, retake it (you get new questions). Tuesday: do the <a href="practice-14.html">Practice</a> set again. You get a new set of questions.',
  "Spring break is March 13–21. No lesson on March 17. Read 15 minutes a day. Lesson 15 is Wednesday, March 24."],
 "also": [
  {"label": "Pathways Week 19 Math: The Peach Packing House", "url": PW + "week19/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Work each problem on paper, multiply all three measurements, and read each question twice: a volume, a missing measurement, or a number of boxes? If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "Pathways Week 19 Reading: Softer Than the Wind", "url": PW + "week19/reading.html", "how": "Do this on Thursday (it is on your task list). You practiced topic, theme and summary in class with different texts, so use what you learned. Read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "OPTIONAL · Social Studies Week 13: Slavery, Abolition and the Civil War", "url": PW + "week13/socialstudies.html", "how": OPT}]}
assert teach[1]["type"] == "talk" and teach[2]["kick"] == "Warm-up"
teach[1], teach[2] = teach[2], teach[1]  # the class lesson opens with his misses: hello, warm-up, then the Math Talk
selfcheck(L); save(L)
