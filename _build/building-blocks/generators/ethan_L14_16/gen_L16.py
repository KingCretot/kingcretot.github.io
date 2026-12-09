#!/usr/bin/env python3
# Ethan, Lesson 16 (Wed Mar 31, 2027) = Pathways Grades 4-5 Week 21: the coordinate plane and number patterns; text structures in informational text.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
PAIR = "Example: (3, 5)"

# ---------------- math item builders (every answer is computed) ----------------
def name_pt(pts, lab, vis=None):
    x, y = next((p[0], p[1]) for p in pts if p[2] == lab)
    return F(f"What ordered pair names <b>point {lab}</b>? Type it in the form (x, y).", pair(x, y), f"Start at the origin. Point {lab} is <b>{x} right</b> and <b>{y} up</b>, so it is <b>({x}, {y})</b>. The x-coordinate comes first.",
             "Start at (0, 0). Count how far RIGHT first (that is x), then how far UP (that is y).", f"It is {x} units to the right.", PAIR, vis)
def which_pt(pts, x, y, vis=None):
    lab = next(p[2] for p in pts if (p[0], p[1]) == (x, y))
    where = "on the y-axis" if x == 0 else ("on the x-axis" if y == 0 else "")
    return F(f"Which point is located at <b>({x}, {y})</b>? Type its letter.", [lab, f"point {lab}"], f"From the origin, go {x} right and {y} up. You land on <b>point {lab}</b>" + (f", which sits right {where}." if where else "."),
             "Walk before you climb: the first number is how far RIGHT, and the second is how far UP.", f"Go {x} right first.", "Type a letter", vis)
def move(q, x, y, dx, dy):
    nx, ny = x + dx, y + dy; assert 0 <= nx <= 10 and 0 <= ny <= 10
    hx = f"{abs(dx)} {'right' if dx > 0 else 'left'}"; hy = f"{abs(dy)} {'up' if dy > 0 else 'down'}"
    return F(q + f" starts at <b>({x}, {y})</b> and walks <b>{hx}</b> and then <b>{hy}</b>. What ordered pair names the place where the walk ends?", pair(nx, ny),
             f"Right and left change x: {x} {'+' if dx > 0 else '−'} {abs(dx)} = {nx}. Up and down change y: {y} {'+' if dy > 0 else '−'} {abs(dy)} = {ny}. The walk ends at <b>({nx}, {ny})</b>.",
             "Right adds to x and left subtracts from x. Up adds to y and down subtracts from y.", f"The new x-coordinate is {nx}.", PAIR)
def scale(q, a, b, frac, twice=False):
    assert a[0] == b[0] or a[1] == b[1]
    same = "x" if a[0] == b[0] else "y"; other = "y" if same == "x" else "x"
    u = abs(a[0] - b[0]) + abs(a[1] - b[1]); hi, lo = (max(a[1], b[1]), min(a[1], b[1])) if same == "x" else (max(a[0], b[0]), min(a[0], b[0]))
    d = u * Fraction(frac) * (2 if twice else 1)
    why = f"The {same}-coordinates match, so subtract the {other}-coordinates: {hi} − {lo} = {u} units. {u} × {frac} = {mixed(u * Fraction(frac))} miles" + (f" one way. There and back: {mixed(u * Fraction(frac))} × 2 = <b>{mixed(d)} miles</b>." if twice else f". <b>{mixed(d)} miles</b>")
    if not twice: why = why.replace(f"= {mixed(d)} miles. <b>{mixed(d)} miles</b>", f"= <b>{mixed(d)} miles</b>.")
    return F(q, miles(d), why, f"{'Three' if twice else 'Two'} steps. Count the grid units between the points (subtract the coordinates that are different). Then multiply by {frac} mile." + (" Then double it for the trip back." if twice else ""), f"The points are {u} units apart.", "Example: 2 1/2")
def corr(a, b, k):
    assert k % a == 0 and k // a <= 4
    A = [a * i for i in range(5)]; B = [b * i for i in range(5)]
    return F(f"Rule A: start at 0, add {a}. Rule B: start at 0, add {b}. Write the first 5 numbers of each pattern. Which Rule B number <b>corresponds</b> to <b>{k}</b> in Rule A?", str(k * b // a),
             f"Rule A: {', '.join(map(str, A))}. Rule B: {', '.join(map(str, B))}. {k} is number {k//a + 1} in Rule A, and number {k//a + 1} in Rule B is <b>{k*b//a}</b>.",
             "Write both patterns in two rows, one under the other. Corresponding terms are in the same position.", f"Rule A: {', '.join(map(str, A))}.", NUM)
def nextpair(a, b, n):
    return F(f"Rule A: start at 0, add {a}. Rule B: start at 0, add {b}. The ordered pairs are (Rule A, Rule B). Which ordered pair comes right after <b>({a*n}, {b*n})</b>?", pair(a * (n + 1), b * (n + 1)),
             f"Add {a} to the Rule A number: {a*n} + {a} = {a*(n+1)}. Add {b} to the Rule B number: {b*n} + {b} = {b*(n+1)}. The next pair is <b>({a*(n+1)}, {b*(n+1)})</b>.",
             "Each rule keeps going: add to the first number with Rule A, and add to the second number with Rule B.", f"The next Rule A number is {a*(n+1)}.", PAIR)
def predict(a, b, k):
    assert b % a == 0 and k % a == 0; m = b // a
    return F(f"Rule A: start at 0, add {a}. Rule B: start at 0, add {b}. Without listing every number, which Rule B number corresponds to <b>{k}</b> in Rule A?", c(k * m),
             f"{b} is {m} times {a}, so every Rule B number is {m} times the Rule A number. {k} × {m} = <b>{c(k*m)}</b>.",
             "Find the relationship first: how many times bigger is each Rule B number than the Rule A number? Then use it.", f"Each Rule B number is {m} times the Rule A number.", NUM)
def rel_times(a, b, pos):
    m = b // a; assert m * a == b and m > 1
    return M(f"Rule A: start at 0, add {a}. Rule B: start at 0, add {b}. Which statement is true for <b>EVERY</b> pair of corresponding terms?", f"Each Rule B number is {m} times the Rule A number.",
             [(f"Each Rule B number is {b-a} more than the Rule A number.", f"That only works for the pair ({a}, {b}). Try the next pair: ({2*a}, {2*b}). Is {2*b} just {b-a} more than {2*a}?"),
              (f"Each Rule A number is {m} times the Rule B number.", "That is backward. The Rule B numbers are the bigger ones."),
              (f"Each Rule B number is {b} more than the Rule A number.", f"{b} is what Rule B adds to its OWN last number. Compare the two patterns side by side instead.")], pos,
             f"Pairs: (0, 0), ({a}, {b}), ({2*a}, {2*b}), ({3*a}, {3*b}). Every time, the Rule B number is <b>{m} times</b> the Rule A number, because {b} is {m} times {a}.")
def rel_plus(sa, sb, add, pos):
    d = sb - sa; A = [sa + add * i for i in range(4)]; B = [sb + add * i for i in range(4)]; assert sb % sa == 0 and len({d, add, sb}) == 3
    return M(f"Rule A: start at {sa}, add {add}. Rule B: start at {sb}, add {add}. Which statement is true for <b>EVERY</b> pair of corresponding terms?", f"Each Rule B number is {d} more than the Rule A number.",
             [(f"Each Rule B number is {sb//sa} times the Rule A number.", f"That only works for the first pair ({sa}, {sb}). Try the next pair: ({A[1]}, {B[1]})."),
              (f"Each Rule B number is {add} more than the Rule A number.", f"{add} is what each rule adds to its own pattern. Compare the two patterns side by side."),
              (f"Each Rule B number is {sb} more than the Rule A number.", f"{sb} is where Rule B starts. Subtract the pairs: {sb} − {sa}.")], pos,
             f"Rule A: {', '.join(map(str, A))}. Rule B: {', '.join(map(str, B))}. Both rules add {add}, so the gap never changes: each Rule B number is <b>{d} more</b>.")

# ---------------- grids ----------------
G5 = [(3, 6, "B", "nw"), (6, 3, "G", "ne")]
G6 = [(2, 7, "A"), (7, 2, "B"), (0, 3, "C"), (9, 6, "D"), (4, 0, "E"), (5, 4, "F")]
GA = [(4, 8, "H"), (8, 4, "K"), (0, 7, "M"), (6, 0, "N"), (2, 2, "P")]
GS1 = [(3, 8, "P"), (8, 3, "Q"), (0, 6, "R"), (6, 1, "S"), (9, 7, "T")]
GS2 = [(4, 9, "J"), (9, 4, "K"), (7, 0, "L"), (1, 5, "M"), (6, 6, "N")]
GS3 = [(1, 8, "U"), (8, 1, "V"), (0, 2, "W"), (5, 7, "X"), (3, 0, "Y")]
for g in (G6, GA, GS1, GS2, GS3):  # every point sits alone on its own grid crossing, far from the others
    xy = [(p[0], p[1]) for p in g]; assert len(set(xy)) == len(xy)
    assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) >= 3 for i, a in enumerate(xy) for b in xy[i+1:])
def gv(pts, cap="Ranger Roderick's practice grid"): return grid_svg([(p[0], p[1], p[2], p[3] if len(p) > 3 else ("ne" if p[0] < 9 else "nw")) for p in pts], caption=cap)

# ---------------- reading texts (original; facts from the National Park Service) ----------------
TA = "<b>How Mesa Verde Became a Park</b><br>(1) For hundreds of years after the Ancestral Pueblo people moved south, their cliff dwellings stood quiet in the canyons of what is now Colorado. Ute people, who lived in the region, knew the canyons well.<br>(2) Then, in December 1888, two ranchers looking for lost cattle saw the dwelling now called Cliff Palace through the falling snow. Soon, visitors were carrying away pottery, tools and baskets.<br>(3) Next, people who wanted the dwellings protected spent years writing letters and giving speeches.<br>(4) Finally, in 1906, President Theodore Roosevelt signed the law that made Mesa Verde a national park. It was the first national park created to protect things that people had built.<br>(5) Later, in 1978, Mesa Verde was named a World Heritage Site, a place that matters to the whole world."
TB = "<b>Keeping the Cliff Dwellings Safe</b><br>(1) Each year, hundreds of thousands of people visit Mesa Verde. That creates a problem. The cliff dwellings are more than 700 years old, and their sandstone walls are soft and easy to damage.<br>(2) The park solves this problem in several ways. Visitors may enter the largest dwellings, such as Cliff Palace and Balcony House, only on tours led by a ranger. Rangers also ask people not to touch, lean on or sit on the walls.<br>(3) Nature causes trouble, too. Because water seeps into cracks in the cliff and freezes in winter, pieces of rock can break loose. In 2015, rangers saw that rocks might fall from the arch above Spruce Tree House. As a result, the park closed that dwelling to visitors."
TC = small("A new article") + "<b>Two Cliff Dwellings</b><br>(1) Cliff Palace and Balcony House are both cliff dwellings at Mesa Verde, and both can be visited only with a ranger. (2) However, they are very different in size. (3) Cliff Palace is the largest dwelling in the park, with about 150 rooms, while Balcony House has only about 40. (4) Getting in is different, too. (5) Visitors walk down stone steps to reach Cliff Palace, but they must climb a 32-foot ladder to enter Balcony House."
R1 = small("Practice text") + "<b>Why a Geyser Erupts</b><br>(1) Rain and melted snow seep deep under Yellowstone. (2) There, hot rock heats the water far past its boiling point. (3) Because the water is squeezed inside narrow cracks, it cannot turn into steam at first. (4) Then some water bubbles up and spills out at the top, and the squeeze gets weaker. (5) As a result, the hot water below flashes into steam and blasts out of the ground."
R2 = small("Practice text") + "<b>Bears and People Food</b><br>(1) Years ago, bears in Yellowstone learned to eat people's food from open garbage dumps and from cars along the road. (2) This was a serious problem: bears that ate people's food lost their fear of people, and both bears and people were hurt. (3) To solve it, the park closed the dumps and put in bear-proof trash cans. (4) Rangers also made rules for storing food at every campsite. (5) Today, most bears in the park find wild food on their own."
R3 = small("Practice text") + "<b>Bison or Elk?</b><br>(1) Bison and elk are both large plant-eaters that live in Yellowstone, and both graze in its meadows. (2) However, they are easy to tell apart. (3) A bison has a big shoulder hump and short curved horns that it keeps all its life, while a male elk grows tall antlers and sheds them every year. (4) Bison are also much heavier: a male bison can weigh about 2,000 pounds, but a male elk weighs about 700."
R4 = small("Practice text") + "<b>Grand Prismatic Spring</b><br>(1) Grand Prismatic Spring is the largest hot spring in Yellowstone. (2) It is about 370 feet across. (3) Its center is a deep, clear blue. (4) Around the edge are rings of green, yellow and orange. (5) For example, the orange ring is made by tiny living things that grow well in hot water."

MATHW = [
 W("coordinate plane", "noun", "A flat grid made of two number lines that cross at a right angle. Every point on it can be named with two numbers.", "Ranger Roderick's practice map is drawn on a <b>coordinate plane</b>.", "🗺️"),
 W("x-axis", "noun", "The flat (horizontal) number line on a coordinate plane. It runs left and right.", "The point (4, 0) sits right on the <b>x-axis</b>.", "↔️"),
 W("y-axis", "noun", "The number line that goes straight up and down (vertical) on a coordinate plane.", "The point (0, 3) sits right on the <b>y-axis</b>.", "↕️"),
 W("origin", "noun", "The point (0, 0), where the x-axis and the y-axis meet. Every trip on the grid starts there.", "Put your finger on the <b>origin</b>, then walk right and climb up.", "⭕"),
 W("ordered pair", "noun", "Two numbers in a set order, like (3, 6), that name a point. The first number is the x-coordinate and the second is the y-coordinate.", "The <b>ordered pair</b> (3, 6) means 3 right, then 6 up.", "📍"),
 W("corresponding terms", "noun", "Numbers that are in the same position in two patterns.", "The 3rd number of each pattern is 4 and 8. They are <b>corresponding terms</b>.", "🔗"),
]
READW = [
 W("chronology", "noun", "Events or stages told in the order they happened. It is also called time order or sequence.", "“In 1888 … then in 1906 … later in 1978” is <b>chronology</b>.", "⏳"),
 W("description", "noun", "A text structure that gives the features, details or examples of one topic.", "A paragraph that tells the size, colors and heat of one hot spring is a <b>description</b>.", "🔎"),
 W("archeologist", "noun", "A scientist who studies the objects and places people left behind long ago to learn about the past.", "An <b>archeologist</b> studies pottery and stone walls to learn how families lived.", "🏺"),
 W("migrate", "verb", "To move from one region to another to live.", "By about 1300, the families had <b>migrated</b> south.", "🧭"),
]
TEN = "coordinate plane, x-axis, y-axis, origin, ordered pair, corresponding terms, chronology, description, archeologist, migrate"

ROWS = [
 (4, "MATH (35 min) · Hello + warm-up: his Lesson 14 misses first (volume)", "Class slides 1–2. A quick hello, then volume: 9 by 4 by 6, the missing height of a 280-cubic-foot bin, and a bench made of two prisms; then the next number in 0, 4, 8, 12."),
 (2, "Math Talk: meet me at 3 and 6", "Class slide 3. Two helpers hear “meet me at 3 and 6” and end up in different places. He explains why a grid needs a rule about which number comes first."),
 (2, "Math words", "Class slide 4. Coordinate plane, x-axis, y-axis, origin, ordered pair, corresponding terms. He writes each word on an index card."),
 (5, "Hands-on: the coordinate plane", "Class slides 5–6. He draws and numbers both axes on grid paper, then plots (3, 6), (6, 3), (0, 5) and (8, 0): walk before you climb. Then he names point A, finds the point at (7, 2) and names point E on the screen grid."),
 (6, "Moves, distance, scale and real-world graphs", "Class slides 7–8. A walk from (2, 1); the distance from (1, 5) to (8, 5) and the 1/2-mile scale (3 1/2 miles); what the point (3, 15) means on the boardwalk graph. Then the walk from (3, 2), the 8 units at 1/4 mile, and day 2 to day 5."),
 (5, "Two rules, two patterns", "Class slides 9–10. The journal pages: add 2 and add 4, corresponding terms, ordered pairs and the relationship (2 times). Then add 3 with add 15, add 6 with add 12, and the pair after (8, 40)."),
 (5, "Graphing the pairs and predicting", "Class slides 11–12. He plots the journal pairs on grid paper and sees the straight line; predicting with × 2; a relationship that adds instead (4 more). Then add 6 with add 30, the 6-more pair of rules, and the point with x = 6."),
 (3, "Find the mistake", "Class slide 13. Up before right, the distance from (3, 2) to (9, 2), and “10 more” for add 5 and add 15. He proves each one."),
 (3, "Math exit ticket", "Class slide 14 on his own: the Trailhead to the Waterfall in miles, and the Rule B number for 35. Note his first answers."),
 (2, "READING (25 min) · Reading words", "Class slide 15. Chronology, description, archeologist, migrate. He spells chronology out loud."),
 (4, "Five text structures", "Class slide 16. The four structures he sorted in Lessons 4 and 5, with chronology as the new name for sequence, plus description. He writes the five names on the whiteboard with one signal word under each."),
 (5, "Read: How Mesa Verde Became a Park", "Class slide 17. He reads aloud and highlights every word that tells WHEN. He types the structure, puts the events in order and finds the signal word in paragraph 4."),
 (5, "Read: Keeping the Cliff Dwellings Safe", "Class slide 18. He reads aloud and highlights the problem in color 1 and the solutions in color 2. The problem and a solution, the cause in paragraph 3, and why As a result is there."),
 (3, "Sort by text structure", "Class slide 19. Eight cards, five structures. He says the signal word before each tap."),
 (2, "Summarize by structure", "Class slide 20. The frame for each structure; the weak and the strong summary of the second article."),
 (2, "Words from memory", "Class slide 21. Chronology, signal and description typed with no peeking."),
 (2, "Wrap-up + task list", "Class slide 22. He says how to plot (3, 6) and names the five structures. Open the course page and read the task list together. Lesson 17 is Wednesday, April 7."),
]
assert sum(r[0] for r in ROWS[:9]) == 35
teach = [
 {"type": "hello", "title": "The Yellowstone Trail Map and Homes in the Canyon Walls",
  "text": "Cousins Quinlan and Ramona are Junior Rangers in Yellowstone National Park. Ranger Roderick is teaching them to read a map grid, because in a park this big, knowing exactly where you are matters. Today you learn to name any spot with two numbers, an <b>ordered pair</b>, and to turn two number patterns into points on a graph. Then you travel to the cliff dwellings of Mesa Verde and learn how writers <b>build</b> an informational text.",
  "visual": {"kind": "emoji", "text": "🦬🗺️📍📖"},
  "notes": N("Before class: check his Lesson 15 Show What You Know score and his Unit 4 Checkpoint report (Formspree), with its percentage for each week. Set out grid paper (4 or 5 sheets), the ruler, a coin or small game piece, two highlighters, 10 index cards, the whiteboard and a marker. Math runs 9:30–10:05 (35 min); reading runs 10:05–10:30 (25 min).",
             "New unit today. First 35 minutes: a map grid in Yellowstone. Last 25 minutes: how informational texts are built, with the cliff dwellings of Mesa Verde.",
             "Have you ever used a map with letters and numbers along the edges? How did you find a place on it?",
             "Any real example (a mall map, a video game map, a board game like Battleship). The idea to hear: two pieces of information find one spot.")},
 {"type": "talk", "kick": "Math Talk", "title": "Meet me at 3 and 6", "text": "Ranger Roderick radios two helpers: “Meet me at <b>3 and 6</b> on the grid.” One helper walks 3 squares right and 6 squares up. The other walks 6 squares right and 3 squares up.",
  "visual": big("3 and 6?", "3 right, 6 up &nbsp;or&nbsp; 6 right, 3 up"),
  "prompts": ["Do the two helpers end up in the same place? How do you know?", "What rule would fix the problem so everyone reads “3 and 6” the same way?", "Where do you think every trip on the grid should start?"],
  "starters": ["They end up … because …", "The rule could be: always go … first, then …", "Every trip should start at …"],
  "notes": N("2 minutes. He moves the coin on a sheet of grid paper for each helper, starting from the bottom left corner, and marks where each one stops.", ask="How far apart did the two helpers end up?",
             listen="They are in different places: one is 3 over and 6 up, the other 6 over and 3 up. The rule he should reach: decide which number comes first. Mathematicians chose right first, then up.")},
 {"type": "tap", "kick": "Warm-up", "title": "Volume first, then today", "text": "Volume from Lesson 14. Paper first, then type.",
  "items": [
   F("Lesson 14 skill: a bear-proof food locker is <b>9 feet</b> long, <b>4 feet</b> wide and <b>6 feet</b> tall. Its volume is ____ cubic feet.", str(9*4*6), f"V = l × w × h. 9 × 4 = 36, and 36 × 6 = <b>{9*4*6} cubic feet</b>.", "Multiply all three measurements. Do not add them.", "9 × 4 = 36.", NUM),
   F("Lesson 14 skill: a firewood bin holds <b>280 cubic feet</b>. It is <b>8 feet</b> long and <b>7 feet</b> wide. It is ____ feet tall.", str(280//56), f"Base: 8 × 7 = 56. Divide: 280 ÷ 56 = <b>{280//56} feet</b>. Check: 8 × 7 × 5 = 280. ✔", "Base, divide, check. Multiply 8 × 7, then divide 280 by that number.", "8 × 7 = 56.", NUM),
   F("Lesson 14 skill: a stone bench is made of two prisms. Prism A is 5 feet by 4 feet by 3 feet. Prism B is 2 feet by 4 feet by 6 feet. The total volume is ____ cubic feet.", str(5*4*3+2*4*6), f"Split, find, add. Prism A: 5 × 4 × 3 = {5*4*3}. Prism B: 2 × 4 × 6 = {2*4*6}. {5*4*3} + {2*4*6} = <b>{5*4*3+2*4*6} cubic feet</b>.", "Find each prism's volume, then ADD the two volumes.", "Prism A is 60 cubic feet.", NUM),
   F("New today: what number comes next? <b>0, 4, 8, 12, ____</b>", "16", "The rule is “start at 0, add 4.” 12 + 4 = <b>16</b>. Today you run two rules like this side by side.", "How much does the pattern go up each time?", "It adds 4 each time.", NUM)],
  "notes": N("He answers out loud, writes on paper, then types. If Week 19 was his lowest week on the Checkpoint, add one more missing-measurement problem on the whiteboard (a box of 360 cubic inches, 9 long and 5 wide: 8 inches tall) before you move on.",
             "Volume was three numbers multiplied. Today, two numbers name one point.", "What are the three steps for a missing measurement?", "Base, divide, check. Watch for 280 ÷ 8 = 35 (dividing by one measurement only).")},
 {"type": "vocab", "kick": "Word Power", "title": "Math words for today", "text": "Tap each card to flip it. Read the word, the meaning and the example out loud.", "words": MATHW,
  "notes": N("He reads each card aloud, then covers it and says the meaning in his own words. He writes each word on the front of an index card.", "Pathways Week 21 asks him to type x, y and pair, and to pick out corresponding terms.", "Which axis is the flat one? How could you remember?", "The x-axis. One way: x is “a cross,” and it goes across. Walk across before you climb.")},
 {"type": "learn", "kick": "Hands-on", "title": "Walk before you climb", "text": "A <b>coordinate plane</b> is two number lines that cross at a right angle. An ordered pair tells you how to get to a point.",
  "visual": gv(G5, "B is at (3, 6). G is at (6, 3)."),
  "steps": steps("<b>1. Start at the origin.</b> Put your finger on (0, 0), where the x-axis and the y-axis meet.",
                 "<b>2. Walk along the x-axis.</b> The first number is the <b>x-coordinate</b>. For (3, 6), go <b>3 right</b>.",
                 "<b>3. Climb.</b> The second number is the <b>y-coordinate</b>. Go <b>6 up</b>. You are at Bison Meadow, point B: (3, 6).",
                 "<b>Order matters.</b> The Geyser, point G, is at (6, 3): 6 right, then 3 up. Same two numbers, different place!",
                 "<b>Points on an axis.</b> (0, 5) is 0 right and 5 up, so it sits on the y-axis. (8, 0) is 8 right and 0 up, so it sits on the x-axis."),
  "tip": "Walk before you climb: x (right) first, then y (up).",
  "notes": N("Hands-on: on grid paper he draws the x-axis and the y-axis with the ruler, numbers every line from 0 to 10 on both, and labels the origin. He walks the coin to (3, 6) and (6, 3), draws a dot at each and labels it with its ordered pair. Then he plots (0, 5) and (8, 0).",
             "The first number never means up. Walk before you climb.", "Where is (0, 5)? Why is it not on the x-axis?", "On the y-axis: 0 right means you never leave the y-axis, then 5 up. If he plots it at (5, 0), have him walk the coin and say “zero steps right” out loud.")},
 {"type": "tap", "kick": "Your turn", "title": "Name the points", "text": "Start at the origin every time. Right first, then up.", "visual": gv(G6),
  "items": [name_pt(G6, "A"),
            M("Which point is located at <b>(7, 2)</b>?", "Point B", [("Point A", "Point A is at (2, 7): 2 right and 7 up. The numbers are switched."), ("Point D", "Point D is at (9, 6)."), ("Point F", "Point F is at (5, 4).")], 2,
              "From the origin, go 7 right and 2 up. You land on <b>point B</b>. Point A, at (2, 7), uses the same numbers in the other order."),
            name_pt(G6, "E")],
  "notes": N("He puts his finger on the origin and traces right, then up, for every point before he types.", ask="Point E has a 0 in its ordered pair. Which number is 0, and what does that tell you?", listen="The y-coordinate: (4, 0). Zero up means it sits right on the x-axis. Watch for (0, 4) and for (7, 2) typed for point A.")},
 {"type": "learn", "kick": "Learn", "title": "Moves, distances and real-world graphs", "text": "On Ranger Roderick's practice map, the Ranger Station (R) is at (1, 5) and the Footbridge (F) is at (8, 5). Each grid unit stands for <b>1/2 mile</b>.",
  "visual": grid_svg([(1, 5, "R", "nw"), (8, 5, "F", "ne")], caption="R (1, 5) to F (8, 5): 8 − 1 = 7 units", segs=[((1, 5), (8, 5))]),
  "steps": steps("<b>A walk on the grid.</b> Quinlan starts at (2, 1) and walks 5 right and 3 up. Right adds to x: 2 + 5 = 7. Up adds to y: 1 + 3 = 4. He stops at <b>(7, 4)</b>. (Left subtracts from x, and down subtracts from y.)",
                 "<b>Distance on a grid line.</b> R and F have the same y-coordinate, so they are on the same flat line. Subtract the x-coordinates: 8 − 1 = <b>7 units</b>.",
                 "<b>Use the map scale.</b> Each unit is 1/2 mile: 7 × 1/2 = 7/2 = <b>3 1/2 miles</b>.",
                 "<b>A real-world graph.</b> A trail crew graphs (days worked, boards replaced): (1, 5), (2, 10), (3, 15), (4, 20). The point (3, 15) means: after <b>3 days</b>, <b>15 boards</b>.",
                 "<b>Compare two points.</b> From day 1 to day 4, the boards went from 5 to 20: 20 − 5 = <b>15 boards</b> in those 3 days."),
  "tip": "Same y: subtract the x's. Same x: subtract the y's. Then use the scale.",
  "notes": N("On his grid paper he plots R and F, draws the path with the ruler and counts the units to check 8 − 1. Then he writes 7 × 1/2 as a fraction multiplication (Lesson 8).",
             "Counting squares works on a small map. Subtracting works on any map.", "Two points are (4, 2) and (4, 9). Which coordinates do you subtract, and why?", "The y-coordinates, 9 − 2 = 7, because the x-coordinates are the same: the points are on one up-and-down line.")},
 {"type": "tap", "kick": "Your turn", "title": "Walks, miles and graphs", "text": "Sketch it on grid paper if it helps.",
  "items": [move("Ramona", 3, 2, 5, 4),
            scale("On the practice map, the Geyser is at <b>(6, 1)</b> and the Overlook is at <b>(6, 9)</b>. Each grid unit stands for <b>1/4 mile</b>. How many miles apart are they along the grid line?", (6, 1), (6, 9), "1/4"),
            F("Ranger Roderick's crew graphs (days worked, boards replaced). The points are (1, 6), (2, 12), (3, 18) and (5, 30). How many boards did the crew replace <b>from day 2 to day 5</b>?", str(30-12), f"Read the y-coordinates for day 2 and day 5: 12 boards and 30 boards. 30 − 12 = <b>{30-12} boards</b>.", "Find the points whose x-coordinates are 2 and 5. Subtract their y-coordinates.", "Day 5 is the point (5, 30).", NUM)],
  "notes": N("Hands off. He writes the subtraction for the distance before he multiplies by the scale.", ask="In the graph problem, what does the point (5, 30) mean in words?", listen="After 5 days, the crew had replaced 30 boards in all. Watch for 8 miles (forgot the scale) and for 30 typed as the answer (forgot to subtract day 2).")},
 {"type": "learn", "kick": "Learn", "title": "Two rules, two patterns", "text": "Each day of the Junior Ranger program, Quinlan fills <b>2 pages</b> of his field journal and Ramona fills <b>4 pages</b>. They both start with 0. Each cousin's total follows a <b>rule</b>.",
  "visual": big("0, 2, 4, 6, 8 &nbsp;·&nbsp; 0, 4, 8, 12, 16", "Quinlan: start at 0, add 2 · Ramona: start at 0, add 4"),
  "steps": steps("<b>1. Generate each pattern.</b> Quinlan: 0, 2, 4, 6, 8. Ramona: 0, 4, 8, 12, 16.",
                 "<b>2. Line up corresponding terms.</b> Numbers in the same position go together. The 3rd numbers are 4 and 8. The 5th numbers are 8 and 16.",
                 "<b>3. Write ordered pairs</b> (Quinlan, Ramona): (0, 0), (2, 4), (4, 8), (6, 12), (8, 16).",
                 "<b>4. Find the relationship.</b> 4 is 2 times 2, 8 is 2 times 4, 12 is 2 times 6. Each Ramona number is <b>2 times</b> the Quinlan number, because she adds 2 times as much each day.",
                 "<b>5. Check it on EVERY pair.</b> “2 more” works for (2, 4), but not for (4, 8). A true relationship works for all of them."),
  "tip": "Generate, line up, pair, find the relationship. Test it on every pair.",
  "notes": N("On the whiteboard he writes the two patterns in two rows, one under the other, and draws a loop around each pair of corresponding terms.", "Two patterns side by side make ordered pairs. That is how a table becomes a graph.", "Why is “each Ramona number is 2 more” wrong?", "It only fits (2, 4). For (4, 8) the gap is 4, and for (6, 12) it is 6. The gap keeps growing, so it is a “times” relationship.")},
 {"type": "tap", "kick": "Your turn", "title": "Run the rules", "text": "Write both patterns on paper, one under the other.",
  "items": [corr(3, 15, 9), rel_times(6, 12, 1), nextpair(4, 20, 2)],
  "notes": N("Hands off. He writes five numbers for each rule before he answers.", ask="For add 6 and add 12, why isn't “6 more” true for every pair?", listen="It fits (6, 12) only. The next pair is (12, 24), where the gap is 12. Watch for (12, 40) or (8, 60) on the last one (changing only one number).")},
 {"type": "learn", "kick": "Learn", "title": "Graph the pairs, then predict", "text": "Ramona plots the journal pairs on a coordinate plane. Read the numbers on each axis first: these axes count by 2s.",
  "visual": grid_svg([(0, 0, ""), (1, 2, ""), (2, 4, ""), (3, 6, ""), (4, 8, "")], xmax=8, ymax=8, mx=2, my=2, caption="x: Quinlan's pages · y: Ramona's pages"),
  "steps": steps("<b>See the line.</b> The points line up in a straight line that starts at the origin. Each step goes 2 right and 4 up.",
                 "<b>Predict without listing.</b> Ramona's number is always 2 times Quinlan's. When Quinlan has 18 pages, Ramona has 18 × 2 = <b>36 pages</b>. The point is (18, 36).",
                 "<b>Work backward.</b> When Ramona has 50 pages, Quinlan has 50 ÷ 2 = <b>25 pages</b>.",
                 "<b>Not every relationship multiplies.</b> Rule A: start at 1, add 3 (1, 4, 7, 10). Rule B: start at 5, add 3 (5, 8, 11, 14). Both add 3, so the gap never changes: each Rule B number is <b>4 more</b>.",
                 "<b>How to tell:</b> if both rules start at 0, look for “times.” If both rules add the same amount, look for “more.” Then test it on every pair."),
  "tip": "Read the numbers on each axis before you plot or read a point.",
  "notes": N("He plots the five journal pairs on grid paper. He chooses what each axis counts by so that 16 fits (by 2s works), then lays the ruler along the points to see the straight line.",
             "The relationship lets you skip ahead. You do not have to list 9 numbers to find the 9th pair.", "If Quinlan has 100 pages, how many does Ramona have? How did you know so fast?", "200, because hers is always 2 times his. That is the power of the relationship.")},
 {"type": "tap", "kick": "Your turn", "title": "Predict it", "text": "Find the relationship first. Then use it.",
  "items": [predict(6, 30, 60), rel_plus(3, 9, 2, 3),
            F("The points (1, 7), (2, 14) and (3, 21) are on a graph made from two patterns. If the pattern continues, what is the <b>y-coordinate</b> of the point whose x-coordinate is <b>6</b>?", str(6*7), f"Each y-coordinate is 7 times the x-coordinate: 1 × 7, 2 × 7, 3 × 7. So 6 × 7 = <b>{6*7}</b>. The point is (6, {6*7}).", "Compare each x with its y. What do you multiply x by to get y?", "Each y is 7 times its x.", NUM)],
  "notes": N("Hands off. He writes the relationship in words before each answer.", ask="For the rules that start at 3 and 9, how did you decide between “3 times” and “6 more”?", listen="He tested the second pair: (5, 11). 11 is not 3 times 5, but it is 6 more. Watch for 90 on the first one (60 + 30).")},
 {"type": "tap", "kick": "Find the mistake", "title": "Be the checker", "text": "Each one has a mistake. Find it.",
  "items": [
   M("Dario plots the Picnic Area at <b>(2, 8)</b> by moving <b>up 2</b> units and then <b>right 8</b> units. What did he do wrong?", "He switched the order. He should move 2 right, then 8 up.",
     [("Nothing. Up first is correct.", "The first number is always the x-coordinate: how far RIGHT."), ("He should start at (2, 2) instead of the origin.", "Every trip starts at the origin, (0, 0)."), ("He should move 8 right and 8 up.", "The pair is (2, 8): 2 right and 8 up.")], 1,
     "The x-coordinate comes first: <b>2 right</b>, then <b>8 up</b>. Dario's way lands on (8, 2), a different place."),
   M("Mika says the distance from <b>(3, 2)</b> to <b>(9, 2)</b> is <b>2 units</b>, because both y-coordinates are 2. What should she fix?", "The points are on the same flat line, so subtract the x-coordinates: 9 − 3 = 6 units.",
     [("Add the x-coordinates: 3 + 9 = 12 units.", "Distance is the difference between the coordinates, not the sum."), ("Add all four numbers: 3 + 2 + 9 + 2 = 16 units.", "Only the coordinates that are different matter here."), ("Nothing. 2 units is correct.", "The matching 2s tell which line the points are on, not how far apart they are.")], 0,
     "Matching y-coordinates mean the points are on one flat line. The distance is the difference of the x-coordinates: 9 − 3 = <b>6 units</b>."),
   M("Rule A: start at 0, add 5. Rule B: start at 0, add 15. Tavita says each Rule B number is always <b>10 more</b> than the Rule A number. What should he fix?", "Each Rule B number is 3 times the Rule A number. “10 more” only works for the pair (5, 15).",
     [("Each Rule B number is 15 more than the Rule A number.", "15 is what Rule B adds to its own pattern. Compare the pairs: (5, 15), (10, 30), (15, 45)."), ("Each Rule B number is 2 times the Rule A number.", "15 is 3 times 5, and 30 is 3 times 10."), ("Nothing. 10 more is correct.", "Test the next pair: (10, 30). 30 is 20 more than 10, not 10 more.")], 2,
     "Pairs: (5, 15), (10, 30), (15, 45). The gap keeps changing (10, 20, 30), but every Rule B number is <b>3 times</b> the Rule A number.")],
  "notes": N("He proves each one: walks the coin for Dario, subtracts for Mika, and tests a second pair for Tavita.", "These are the three big mistakes this week: the order of the numbers, the wrong coordinates for a distance, and a relationship that was tested on only one pair.", "How can you test a relationship in ten seconds?", "Try it on the SECOND pair. If it only fits the first pair, it is not the relationship.")},
 {"type": "tap", "kick": "Exit ticket", "title": "Math check", "text": "On your own. Paper first, then type.",
  "items": [scale("On the practice map, the Trailhead is at <b>(2, 3)</b> and the Waterfall is at <b>(2, 9)</b>. Each grid unit stands for <b>1/2 mile</b>. How many miles is the walk from the Trailhead to the Waterfall?", (2, 3), (2, 9), "1/2"), predict(7, 21, 35)],
  "notes": N("Hands off. Note his first answers. Then switch to reading (10:05).", listen="3 miles and 105. Both right on the first try means he is ready for Pathways Week 21 Math (Saturday on his task list). Watch for 6 (forgot the scale) and 56 (35 + 21).")},
 {"type": "vocab", "kick": "Word Power", "title": "Reading words for today", "text": "Tap each card. Read the word, the meaning and the example out loud.", "words": READW,
  "notes": N("He reads each card aloud and covers it. Extra time on chronology: Pathways asks him to TYPE it.", "Now we switch to reading, and to a different park: Mesa Verde, in Colorado, where Ancestral Pueblo families built homes in the canyon walls about 800 years ago. Their descendants include the Hopi, Zuni and Acoma people and other Pueblo communities today.", "In Lesson 4 you called time order “sequence.” What does the first part of chronology remind you of?", "Chrono means time (he met Greek roots in Lesson 11): chronology is time order. Have him spell it: c-h-r-o-n-o-l-o-g-y.")},
 {"type": "learn", "kick": "Learn", "title": "Five ways to build a text", "text": "You sorted four text structures in Lessons 4 and 5. Today there are five, and one has a new name. Signal words are the trail markers.",
  "visual": big("when · why · fix · alike or different · features", "five text structures"),
  "steps": steps("<b>Chronology (time order)</b> tells events or stages in the order they happened. You called it sequence. Signal words: first, at first, next, later, then, finally, in 1906.",
                 "<b>Cause and effect</b> explains why something happened and what happened as a result. Signal words: because, so, since, as a result, led to.",
                 "<b>Problem and solution</b> names a problem and how people tried to solve it. Signal words: problem, challenge, solved, to fix this.",
                 "<b>Compare and contrast</b> shows how two things are alike and different. Signal words: both, alike, however, but, unlike, while.",
                 "<b>Description</b> (new) gives the features, details or examples of ONE topic. Signal words: for example, such as, also, in addition.",
                 "<b>Signal words are clues, not proof.</b> One “then” does not make a whole text chronology. Ask: what is the WHOLE text mostly doing? Some texts mix two structures."),
  "tip": "Ask: is the whole text walking through time, explaining why, solving a problem, comparing, or describing?",
  "notes": N("He writes the five names across the whiteboard and one signal word under each from memory. Leave it up for the rest of the lesson.", "A writer picks the structure that fits the job. Knowing the structure tells you what to look for, and later it builds your summary.", "A paragraph tells the size, the color and the smell of one hot spring. Which structure is that?", "Description: features of one topic. If he says compare and contrast, ask what is being compared with what.")},
 {"type": "tap", "kick": "Read", "title": "How Mesa Verde Became a Park", "text": "Read the article out loud. Highlight every word or date that tells WHEN.", "visual": passage(TA),
  "items": [
   F("This article tells events in the order they happened. What is the name of this text structure? Type it.", ["chronology", "chronological", "chronological order", "time order", "sequence", "chronology (time order)"], "Events in time order: <b>chronology</b>. The signal words Then, Next, Finally and Later and the dates 1888, 1906 and 1978 prove it.", "It is the structure that walks through time.", "It starts with c-h-r-o-n."),
   M("Which list puts the events in the order the article gives them?", "Ranchers see Cliff Palace → people work to protect the dwellings → Mesa Verde becomes a national park → it is named a World Heritage Site",
     [("Mesa Verde becomes a national park → ranchers see Cliff Palace → it is named a World Heritage Site → people work to protect the dwellings", "The ranchers came in 1888, before the park was created in 1906."), ("People work to protect the dwellings → ranchers see Cliff Palace → Mesa Verde becomes a national park → it is named a World Heritage Site", "The work to protect the dwellings began after visitors started carrying things away."), ("Ranchers see Cliff Palace → it is named a World Heritage Site → people work to protect the dwellings → Mesa Verde becomes a national park", "The World Heritage name came last, in 1978.")], 1,
     "Follow the signal words: Then (1888), Next, Finally (1906), Later (1978)."),
   F("Paragraph 4 begins with one signal word that tells you the long effort is ending. Which word is it? Type it.", ["finally"], "<b>Finally</b> signals the last step of the effort: the park is created in 1906.", "Look at the first word of paragraph 4.", "It starts with F-i-n.")],
  "notes": N("He reads aloud and highlights Then, in December 1888, Soon, Next, Finally, in 1906, Later, in 1978.", ask="Paragraph 2 says visitors carried away pottery, and paragraph 3 says people wanted the dwellings protected. Is there a cause and an effect hiding there?", listen="Yes: the taking of objects led people to work for protection. One small cause and effect inside a text that is mostly chronology. Signal words are clues, not proof.")},
 {"type": "tap", "kick": "Read", "title": "Keeping the Cliff Dwellings Safe", "text": "Same place, built differently. Highlight the problem in one color and the solutions in the other.", "visual": passage(TB),
  "items": [
   M("In paragraphs 1 and 2, what <b>PROBLEM</b> does the park face, AND what is one <b>SOLUTION</b>?", "Problem: many visitors could damage the soft old walls. Solution: people enter the largest dwellings only on ranger-led tours.",
     [("Problem: too few people visit. Solution: the park builds more roads.", "Paragraph 1 says hundreds of thousands of people visit. Too many, not too few."), ("Problem: rocks fall from an arch. Solution: rangers lead tours.", "The falling rocks are in paragraph 3, and tours do not solve them."), ("Problem: the walls are soft. Solution: visitors are asked to lean on them gently.", "Rangers ask people NOT to touch, lean on or sit on the walls.")], 0,
     "Paragraph 1 names the problem (many visitors, soft old walls). Paragraph 2 gives the solutions (ranger-led tours, and no touching the walls)."),
   F("Paragraph 3 says that because water seeps into cracks in the cliff and ________ in winter, pieces of rock can break loose. Type the missing word.", ["freezes", "freeze"], "The cause: water seeps in and <b>freezes</b>. The effect: rock breaks loose.", "Read the second sentence of paragraph 3.", "It is what water does when it gets very cold."),
   M("The last sentence begins with <b>As a result</b>. Why does the author use this phrase?", "It signals that closing the dwelling is an effect of the danger of falling rocks.",
     [("It signals that two dwellings are about to be compared.", "Nothing is compared. The sentence tells what happened because of the danger."), ("It signals the first stage in a timeline.", "It is the last sentence, and it gives a result, not a first step."), ("It signals a list of the features of an arch.", "No features are listed. It tells the effect.")], 2,
     "<b>As a result</b> is a cause-and-effect signal. Cause: rocks might fall. Effect: the park closed Spruce Tree House to visitors.")],
  "notes": N("He reads aloud and highlights the problem (color 1) and the two solutions (color 2), then circles Because and As a result.", "This article mixes two structures: problem and solution first, then cause and effect.", "Which paragraphs are problem and solution? Which one is cause and effect?", "Paragraphs 1 and 2 are problem and solution; paragraph 3 is cause and effect. Naming both is the full answer.")},
 {"type": "sort", "kick": "Text structures", "title": "Sort by text structure", "text": "Tap a card, then tap its text structure. Look for the signal words.",
  "buckets": ["Chronology", "Cause and effect", "Problem and solution", "Compare and contrast", "Description"],
  "items": [
   {"text": "First, builders shaped sandstone blocks. Next, they stacked them with mud mortar. Finally, they covered the walls with plaster.", "b": 0, "why": "First, Next, Finally: steps in time order.", "hint": "Look at the first word of each sentence."},
   {"text": "Because many alcoves face the low winter sun, the rooms inside stay warmer in cold months.", "b": 1, "why": "Because gives the cause. Warmer rooms are the effect.", "hint": "Because is a clue."},
   {"text": "Corn would spoil if it got wet. To fix this, families sealed it inside small stone storage rooms.", "b": 2, "why": "A problem (wet corn) and how people fixed it.", "hint": "To fix this is a clue."},
   {"text": "A kiva and a tower were both built of stone. However, a kiva was round and partly underground, while a tower stood tall.", "b": 3, "why": "Both, However and while show how two things are alike and different.", "hint": "Are two things being set side by side?"},
   {"text": "Balcony House has about 40 rooms. Visitors reach it by climbing a 32-foot ladder. It also has a narrow tunnel to crawl through.", "b": 4, "why": "Features of ONE place: a description.", "hint": "Is it about one topic and its features?"},
   {"text": "Old Faithful and Steamboat are both geysers in Yellowstone. Old Faithful erupts many times a day, but Steamboat can stay quiet for years.", "b": 3, "why": "Both and but: two geysers, alike and different.", "hint": "Both and but are clues."},
   {"text": "At first, visitors crossed Yellowstone on horseback. Later, crews built a road in a big loop. Today, cars follow that loop.", "b": 0, "why": "At first, Later, Today: time order.", "hint": "Which words tell when?"},
   {"text": "The ground near a hot spring is thin, so visitors must stay on the boardwalk.", "b": 1, "why": "So shows a result: thin ground is the cause.", "hint": "So is a clue."}],
  "done": "Chronology walks through time. Cause and effect explains why. Problem and solution fixes something. Compare and contrast sets two things side by side. Description gives the features of one topic.",
  "notes": N("He says the signal word before each tap.", ask="The Balcony House card says “also.” Why is it description and not chronology?", listen="Also adds one more feature. Nothing happens in time order; it all tells what one place is like.")},
 {"type": "learn", "kick": "Learn", "title": "Let the structure build your summary", "text": "In Lesson 14 you summarized stories. To summarize an informational text, name its structure and pick the matching frame.",
  "visual": big("name it · pick the frame · big ideas only", "summarize by structure"),
  "steps": steps("<b>Chronology:</b> First… later… finally… &nbsp; <b>Cause and effect:</b> Because… as a result… &nbsp; <b>Problem and solution:</b> The problem was… people solved it by…",
                 "<b>Compare and contrast:</b> Both… but… &nbsp; <b>Description:</b> The topic is… its main features are…",
                 "<b>Fill the frame with big ideas only.</b> Keep the stages, the causes or the solutions. Cut small numbers and examples. Use your own words, and add no opinions.",
                 "<b>Weak:</b> “Mesa Verde has visitors. Walls are sandstone. A dwelling closed in 2015. It is really cool.” (A list with no connections, plus an opinion.)",
                 "<b>Strong:</b> “The problem at Mesa Verde is that many visitors could damage the old, soft walls, so the park allows only ranger-led tours and asks people not to touch them. Because freezing water also loosens rock, the park closed one dwelling.”"),
  "tip": "The wrong frame loses the meaning: a “first, second, third” list hides the WHY.",
  "notes": N("He says a one-sentence summary of the first article out loud with the chronology frame (First… later… finally…).", ask="Why would “Both… but…” be the wrong frame for the first article?", listen="Nothing is being compared. The article moves through time, so the frame has to keep the order.")},
 {"type": "tap", "kick": "Exit ticket", "title": "Words from memory", "text": "No word list. Type the answer.",
  "items": [
   F("A text that tells events in the order they happened uses the structure called ________.", ["chronology", "chronological", "chronological order", "time order", "sequence"], "It is <b>chronology</b>, or time order.", "It starts with the Greek root for time.", "It starts with c-h-r-o-n."),
   F("Words like first, because, however and as a result point to a text structure. They are called ________ words.", ["signal", "signal words"], "They are <b>signal</b> words.", "They work like trail markers.", "It starts with s-i-g."),
   F("A text that gives the features, details or examples of ONE topic uses the structure called ________.", ["description", "descriptive", "describe"], "It is <b>description</b>.", "It describes one thing.", "It starts with d-e-s-c.")],
  "notes": N("No peeking at the vocab slides or the whiteboard (cover it). A missed word is said three times, spelled out loud, then typed again.", listen="Spelling counts on Pathways: c-h-r-o-n-o-l-o-g-y, d-e-s-c-r-i-p-t-i-o-n.")},
 {"type": "learn", "kick": "Wrap-up", "title": "Two big skills", "text": "You named places with ordered pairs and built graphs from patterns, and you learned five ways writers build a text.",
  "steps": steps("<b>Ordered pairs:</b> start at the origin. Walk before you climb: x (right) first, then y (up).",
                 "<b>Distance on a grid line:</b> subtract the coordinates that are different. Then use the map scale.",
                 "<b>Two rules:</b> generate, line up, pair, find the relationship. Test it on every pair.",
                 "<b>Text structures:</b> chronology, cause and effect, problem and solution, compare and contrast, description. Signal words are clues. The structure builds the summary."),
  "tip": "Before you type an ordered pair: is the x-coordinate first? Did you use parentheses and a comma?",
  "notes": N("Open the course page together and read this week's task list, one day at a time. Tell him Lesson 17 is next Wednesday, April 7.",
             "Tonight: the after-class lesson and Show What You Know. Thursday: Pathways Week 21 Reading. Friday: Practice, Packet page 1 and your index cards. Saturday: Pathways Week 21 Math. Sunday: Packet page 2. Monday is your retake day, and Tuesday is the Practice set again.",
             "Tell me how to plot (3, 6), and name the five text structures, without looking.", "Start at the origin, 3 right, 6 up. Chronology, cause and effect, problem and solution, compare and contrast, description.")},
]

# ---------------- after-class lesson ----------------
def with_vis(v, *qs): return [dict(q, visual=v) for q in qs]
V1, V2, V3 = gv(GS1), gv(GS2), gv(GS3)
SET1 = [name_pt(GS1, "P", V1), which_pt(GS1, 0, 6, V1), move("Quinlan", 4, 1, 3, 6),
        scale("On the practice map, the Lodge is at <b>(2, 6)</b> and the Footbridge is at <b>(7, 6)</b>. Each grid unit stands for <b>1/2 mile</b>. How many miles apart are they along the grid line?", (2, 6), (7, 6), "1/2"),
        corr(2, 12, 6), rel_plus(2, 8, 3, 2)] + with_vis(passage(R1),
        M("Which text structure does <b>Why a Geyser Erupts</b> mostly use?", "Cause and effect", [("Compare and contrast", "Only one thing, a geyser, is explained. Nothing is compared."), ("Problem and solution", "No one is trying to fix anything. The text explains WHY an eruption happens."), ("Description", "It does more than list features. It explains what makes the eruption happen.")], 1,
          "The text explains WHY a geyser erupts: each event causes the next one. <b>Because</b> and <b>As a result</b> prove it."),
        M("Which two signal words or phrases prove the structure of the geyser text?", "Because and As a result", [("There and Then", "There tells where. Then tells when. Neither one tells why."), ("Rain and snow", "Those are topic words, not signal words."), ("First and Finally", "Those words are not in the text.")], 3,
          "<b>Because</b> (sentence 3) introduces a cause, and <b>As a result</b> (sentence 5) introduces an effect."),
        M("Which is the <b>best summary</b> of the geyser text?", "Because water heated deep underground is squeezed in narrow cracks, it cannot boil at first. When the squeeze weakens, the water turns to steam, and as a result it blasts out of the ground.",
          [("First there is rain. Second there is hot rock. Third there are cracks. Fourth there is steam.", "A first-second-third list loses the WHY. The reader never learns what causes what."), ("Geysers are the most amazing thing in Yellowstone, and everyone should see one.", "That is an opinion. A summary leaves opinions out."), ("A geyser is a kind of hot spring. Some are tall and some are short.", "That describes geysers in general. It is not what this text explains.")], 0,
          "It uses the cause-and-effect frame (Because… as a result…) and keeps only the big ideas, in new words.")) + [
        F("<i>Because</i>, <i>so</i> and <i>as a result</i> each point to cause and effect. Words that point to a text structure are called ________ words.", ["signal", "signal words"], "They are <b>signal</b> words.", "They signal what is coming.", "It starts with s-i-g.")]
SET2 = [name_pt(GS2, "K", V2), which_pt(GS2, 7, 0, V2), move("Ramona", 9, 3, -6, 5),
        scale("On the practice map, the Campsite is at <b>(5, 1)</b> and the Hot Spring is at <b>(5, 7)</b>. Each grid unit stands for <b>1/4 mile</b>. How many miles apart are they along the grid line?", (5, 1), (5, 7), "1/4"),
        nextpair(8, 16, 3), rel_times(4, 16, 0)] + with_vis(passage(R2),
        M("In <b>Bears and People Food</b>, what is the PROBLEM, and what is one SOLUTION?", "Problem: bears that ate people's food lost their fear of people. Solution: the park closed the dumps.",
          [("Problem: there were too many trash cans. Solution: the park took them away.", "The park ADDED bear-proof trash cans."), ("Problem: bears could not find any food. Solution: rangers fed them at campsites.", "The rules keep food AWAY from bears."), ("Problem: campsites were too crowded. Solution: the park closed the roads.", "Crowded campsites and closed roads are not in the text.")], 2,
          "Sentence 2 names the problem. Sentences 3 and 4 give the solutions: closing the dumps, bear-proof cans and food-storage rules."),
        M("Which text structure does the bear text mostly use?", "Problem and solution", [("Compare and contrast", "Bears are not compared with another animal."), ("Description", "It does more than describe bears. It tells about a problem and how it was fixed."), ("Chronology only, with no problem", "It has time words (Years ago, Today), but the WHOLE text is about fixing a problem.")], 3,
          "The signal words <b>problem</b> and <b>To solve it</b> show the structure: a problem and its solutions."),
        M("Which summary frame fits the bear text best?", "The problem was ___. People solved it by ___.", [("Both ___ and ___ are alike, but they differ because ___.", "That frame is for compare and contrast."), ("The topic is ___. Its features are ___, ___ and ___.", "That frame is for description."), ("Once upon a time, ___. They lived happily ever after.", "That is a story frame, not a frame for an informational text.")], 1,
          "Match the frame to the structure: a problem-and-solution text gets the frame <b>The problem was… people solved it by…</b>")) + [
        F("“In 1872 … then in 1916 … today.” A text that tells events in the order they happened is organized by ________.", ["chronology", "chronological order", "time order", "sequence", "time", "chronological"], "Time order is <b>chronology</b>.", "It is the structure that walks through time.", "It starts with c-h-r-o-n.")]
SET3 = [name_pt(GS3, "X", V3), which_pt(GS3, 3, 0, V3), move("Ranger Roderick", 2, 9, 5, -7),
        scale("On the practice map, the Picnic Area is at <b>(1, 2)</b> and the Boardwalk is at <b>(5, 2)</b>. Each grid unit stands for <b>1/2 mile</b>. Quinlan walks from the Picnic Area to the Boardwalk and back the same way. How many miles does he walk in all?", (1, 2), (5, 2), "1/2", twice=True),
        predict(9, 18, 90),
        M("The points (2, 10), (4, 20) and (6, 30) are on a graph made from two patterns. If the pattern continues, which point is also on the graph?", "(10, 50)", [("(10, 40)", "Each y-coordinate is 5 times its x-coordinate. 10 × 5 is not 40."), ("(50, 10)", "The numbers are switched. The x-coordinate comes first."), ("(8, 35)", "8 × 5 = 40, so the point would be (8, 40).")], 3,
          "Each y-coordinate is 5 times the x-coordinate: 2 × 5, 4 × 5, 6 × 5. So 10 × 5 = 50, and the point is <b>(10, 50)</b>.")] + with_vis(passage(R3),
        M("Which text structure does <b>Bison or Elk?</b> use?", "Compare and contrast", [("Chronology", "Nothing is told in time order."), ("Problem and solution", "There is no problem to fix."), ("Cause and effect", "The text does not explain why something happened.")], 0,
          "It tells how two animals are alike (sentence 1) and different (sentences 2 to 4). <b>Both</b>, <b>However</b>, <b>while</b> and <b>but</b> prove it."),
        M("Which signal word <b>starts a sentence</b> and shows that a difference is coming?", "However", [("Both", "Both shows how the animals are ALIKE, and it does not start a sentence."), ("Bison", "That is a topic word, not a signal word."), ("Also", "Also adds one more detail. It does not start a sentence here.")], 2,
          "Sentence 2 begins with <b>However</b>: after telling how the animals are alike, the writer turns to how they differ."),
        M("Which is the <b>best summary</b> of the bison and elk text?", "Both bison and elk are big plant-eaters in Yellowstone, but bison have humps and horns they keep, while elk are lighter and shed their antlers each year.",
          [("Bison weigh about 2,000 pounds. Elk weigh about 700 pounds.", "It keeps two small numbers and leaves out how the animals are alike and the other differences."), ("First there were bison, then elk came, and finally they shared the meadows.", "That is a time-order frame, and the text never says this happened."), ("Bison are much cooler than elk because they are so huge.", "That is an opinion. A summary leaves opinions out.")], 1,
          "It uses the compare-and-contrast frame (Both… but…) with the big ideas only.")) + [
        F("A paragraph tells the size, the colors and the heat of ONE hot spring and compares it with nothing. Its text structure is ________.", ["description", "descriptive", "a description"], "Features of one topic: <b>description</b>.", "It describes one thing.", "It starts with d-e-s-c.")]
for S in (SET1, SET2, SET3): assert len(S) == 10

slides = [
 {"type": "hello", "title": "The Yellowstone Trail Map: On Your Own", "text": "In class you named points with ordered pairs, measured distances on a map grid, and turned two number patterns into a graph. You also learned five text structures. Now you do it on your own. Keep grid paper and a pencil next to you. Sketch a grid whenever it helps.", "visual": {"kind": "emoji", "text": "🦬🗺️📍📖"}},
 {"type": "talk", "kick": "Say it", "title": "Explain it out loud", "text": "Say these to a grown-up, or say them out loud to yourself.",
  "prompts": ["Why are (3, 6) and (6, 3) different places?", "How do you find the distance from (1, 5) to (8, 5)? What if each unit is 1/2 mile?", "Rule A adds 2 and Rule B adds 4, both from 0. How are the corresponding terms related? How do you know?", "What are the five text structures? Give one signal word for each."],
  "starters": ["The first number tells … and the second …", "I subtract … and then I multiply by …", "Each Rule B number is … because …", "Chronology uses words like …"]},
 {"type": "vocab", "kick": "Word Power", "title": "Review your words", "text": "Say the meaning out loud first. Then flip the card to check yourself.", "words": MATHW + READW},
 {"type": "learn", "kick": "Remember", "title": "Points, distances and patterns", "text": "One example of each skill.", "visual": big("(x, y)", "walk before you climb"),
  "steps": steps("<b>1. Plot or name a point.</b> Start at the origin. (4, 8) is 4 right, then 8 up. (0, 7) is on the y-axis. (6, 0) is on the x-axis.",
                 "<b>2. A walk.</b> From (5, 6), go 3 left and 2 up: 5 − 3 = 2 and 6 + 2 = 8. You stop at (2, 8).",
                 f"<b>3. Distance and scale.</b> From (2, 4) to (2, 9), the x's match, so subtract the y's: 9 − 4 = 5 units. If each unit is 1/2 mile: 5 × 1/2 = {mixed(Fraction(5, 2))} miles.",
                 "<b>4. Two rules.</b> Rule A: start at 0, add 3 (0, 3, 6, 9). Rule B: start at 0, add 9 (0, 9, 18, 27). Pairs: (0, 0), (3, 9), (6, 18), (9, 27). Each Rule B number is 3 times the Rule A number.",
                 "<b>5. Predict.</b> When Rule A is 30, Rule B is 30 × 3 = 90."),
  "tip": "x first, then y. Test a relationship on every pair."},
 {"type": "tap", "kick": "Try it", "title": "Name and find points", "text": "Start at the origin. Right first, then up.", "visual": gv(GA),
  "items": [name_pt(GA, "H"), which_pt(GA, 0, 7), name_pt(GA, "N")]},
 {"type": "tap", "kick": "Try it", "title": "Walks, distances and graphs", "text": "Sketch it on grid paper if it helps.",
  "items": [move("Quinlan", 8, 2, -5, 6),
            scale("On the practice map, the Visitor Center is at <b>(1, 4)</b> and the Lake is at <b>(10, 4)</b>. Each grid unit stands for <b>1/2 mile</b>. How many miles apart are they along the grid line?", (1, 4), (10, 4), "1/2"),
            M("Ramona graphs (minutes at the overlook, photos taken). Which point shows “after <b>20 minutes</b>, she had taken <b>8 photos</b>”?", "(20, 8)", [("(8, 20)", "That says 8 minutes and 20 photos. The minutes come first."), ("(20, 28)", "That adds the two numbers. A point just pairs them."), ("(0, 8)", "That says 0 minutes.")], 1,
              "The ordered pair is (minutes, photos), so 20 minutes and 8 photos is <b>(20, 8)</b>.")]},
 {"type": "tap", "kick": "Try it", "title": "Two rules", "text": "Write both patterns, one under the other.",
  "items": [corr(2, 14, 8), M("Rule A: start at 0, add 10. Rule B: start at 0, add 5. Which statement is true for <b>EVERY</b> pair of corresponding terms?", "Each Rule B number is half of the Rule A number.",
              [("Each Rule B number is 5 less than the Rule A number.", "That only works for the pair (10, 5). Try (20, 10): the gap is 10."), ("Each Rule B number is 2 times the Rule A number.", "That is backward. The Rule A numbers are the bigger ones."), ("Each Rule B number equals the Rule A number.", "Only the first pair, (0, 0), is equal.")], 2,
              "Pairs: (0, 0), (10, 5), (20, 10), (30, 15). Every Rule B number is <b>half</b> of the Rule A number, because 5 is half of 10."),
            nextpair(5, 25, 3)]},
 {"type": "tap", "kick": "Try it", "title": "Graphs and predictions", "text": "Find the relationship first.",
  "items": [predict(4, 12, 40),
            M("Which list of ordered pairs comes from Rule A: start at 0, add 3, and Rule B: start at 0, add 4?", "(0, 0), (3, 4), (6, 8), (9, 12)", [("(0, 0), (4, 3), (8, 6), (12, 9)", "The numbers are switched. Rule A comes first in each pair."), ("(0, 0), (3, 4), (6, 7), (9, 10)", "Rule B must add 4 each time: 4, 8, 12."), ("(3, 4), (4, 5), (5, 6), (6, 7)", "Those patterns add 1, and they do not start at 0.")], 3,
              "Rule A: 0, 3, 6, 9. Rule B: 0, 4, 8, 12. Pair the corresponding terms, Rule A first."),
            F("A trail crew graphs (buckets carried, pounds of gravel). The points are (1, 9), (2, 18) and (3, 27). Every bucket holds the same amount. How many pounds of gravel are in <b>7 buckets</b>?", str(7*9), f"Each y-coordinate is 9 times the x-coordinate, so one bucket holds 9 pounds. 7 × 9 = <b>{7*9} pounds</b>. The point is (7, {7*9}).", "How many pounds does ONE bucket hold? Look at the point (1, 9).", "Each bucket holds 9 pounds.", NUM)]},
 {"type": "tap", "kick": "Read", "title": "Two Cliff Dwellings", "text": "Read the article. Then answer.", "visual": passage(TC),
  "items": [
   M("Which text structure does the article use?", "Compare and contrast", [("Chronology", "Nothing is told in time order."), ("Problem and solution", "No problem is being fixed."), ("Cause and effect", "The article does not explain why something happened.")], 2,
     "It tells how two dwellings are alike (sentence 1) and different (sentences 2 to 5). That is <b>compare and contrast</b>."),
   F("Which signal word STARTS sentence 2 and shows that a difference is coming? Type it.", ["however"], "<b>However</b> turns from how the dwellings are alike to how they are different.", "Look at the first word of sentence 2.", "It starts with H-o-w."),
   M("Which is the <b>best summary</b> of the article?", "Both Cliff Palace and Balcony House are cliff dwellings that people visit with a ranger, but Cliff Palace is far bigger, and Balcony House is harder to enter.",
     [("Cliff Palace has about 150 rooms. Balcony House has a 32-foot ladder.", "It keeps two small details and never says how the dwellings are alike or different overall."), ("First people visit Cliff Palace, then they visit Balcony House, and finally they go home.", "That is a time-order frame, and the article does not say this."), ("Balcony House is the best one because the ladder sounds like fun.", "That is an opinion.")], 0,
     "The compare-and-contrast frame, Both… but…, with the big ideas only.")]},
 {"type": "tap", "kick": "Try it", "title": "Structures and frames", "text": "Look for the signal words. Then ask what the whole passage is doing.",
  "items": [
   F("Read: <b>Because the trail was covered in deep snow, rangers closed it for a week.</b> Which signal word introduces the CAUSE? Type it.", ["because"], "<b>Because</b> introduces the cause (deep snow). The effect is that the trail was closed.", "Which word tells why?", "It is the first word."),
   M("Read: <b>Elk were eating the young trees along the river. To solve this, rangers put fences around some of the trees until they grew tall.</b> Which structure is this?", "Problem and solution", [("Compare and contrast", "Elk and trees are not being compared."), ("Chronology", "“Until” is a time word, but the whole passage is about fixing a problem."), ("Description", "It does more than describe. It names a problem and a fix.")], 1,
     "A problem (elk eating young trees) and how people fixed it (fences). <b>To solve this</b> is the signal."),
   M("Which summary frame fits a <b>chronology</b> text?", "First… later… finally…", [("Both… but…", "That frame is for compare and contrast."), ("The problem was… people solved it by…", "That frame is for problem and solution."), ("Because… as a result…", "That frame is for cause and effect.")], 3,
     "A chronology summary has to keep the order, so it uses <b>First… later… finally…</b>")]},
 {"type": "tap", "kick": "Word Power", "title": "Use your words", "text": "Type the word from memory.",
  "items": [
   F("The point (0, 0), where the two axes meet, is called the ________.", ["origin", "the origin"], "It is the <b>origin</b>.", "Every trip on the grid starts there.", "It starts with o-r-i."),
   F("(3, 6) is two numbers in a set order that name a point. It is an ordered ________.", ["pair", "ordered pair"], "It is an ordered <b>pair</b>.", "Two of something is a …", "It starts with p-a."),
   F("The 4th number in Rule A and the 4th number in Rule B are in the same position. They are ________ terms.", ["corresponding", "corresponding terms"], "They are <b>corresponding</b> terms.", "They correspond: they match up.", "It starts with c-o-r-r."),
   F("By about 1300, Ancestral Pueblo families had moved south to live in a new region. To move from one region to another to live is to ________.", ["migrate", "migrated", "migrating"], "To move to a new region to live is to <b>migrate</b>.", "Birds do this every fall.", "It starts with m-i-g.")]},
 {"type": "recall", "kick": "Remember", "title": "Lessons 12, 13 and 14", "text": "Keep these skills sharp.",
  "items": [
   F("Lesson 12: <b>5.4 ÷ 9 = ____</b>", ["0.6", ".6", "0.60"], "54 tenths ÷ 9 = 6 tenths = <b>0.6</b>. Check: 0.6 × 9 = 5.4. ✔", "54 tenths ÷ 9 is how many tenths?", "54 ÷ 9 = 6.", "Example: 0.25"),
   F("Lesson 13: a right angle is split into two parts. One part is <b>26°</b>. The other part is ____ degrees.", str(90-26), f"A right angle is 90°. 90 − 26 = <b>{90-26}°</b>.", "The whole is a right angle: 90°.", "90 − 26.", NUM),
   F("Lesson 14: a storage shed is made of two prisms. Its total volume is <b>260 cubic feet</b>. Prism A is 7 feet by 5 feet by 4 feet. The volume of Prism B is ____ cubic feet.", str(260-7*5*4), f"Prism A: 7 × 5 × 4 = {7*5*4}. Subtract: 260 − {7*5*4} = <b>{260-7*5*4} cubic feet</b>.", "Find Prism A first, then subtract it from the total.", "Prism A is 140 cubic feet.", NUM)]},
 {"type": "check", "title": "Show What You Know", "sets": [SET1, SET2, SET3]},
]

practice = {"intro": "Three tries on each one. Only your first try counts. Sketch a grid on paper when it helps, type ordered pairs with parentheses and a comma, like (3, 5), and test every relationship on more than one pair.",
 "questions": [
  F("Lesson 12 review. <b>0.32 ÷ 4 = ____</b>", ["0.08", ".08"], "32 hundredths ÷ 4 = 8 hundredths = <b>0.08</b>. The 0 in the tenths place holds the spot. Check: 0.08 × 4 = 0.32. ✔", "32 hundredths ÷ 4 is 8 hundredths. Where does the 8 go?", "You need a placeholder zero.", "Example: 0.25"),
  F("Lesson 13 review. Two angles sit on a straight line. One is <b>107°</b>. The other is ____ degrees.", str(180-107), f"A straight line is 180°. 180 − 107 = <b>{180-107}°</b>.", "The whole is a straight line: 180°.", "180 − 107.", NUM),
  F("Lesson 14 review. A crate holds <b>378 cubic inches</b>. It is <b>9 inches</b> long and <b>7 inches</b> wide. It is ____ inches tall.", str(378//63), f"Base: 9 × 7 = 63. Divide: 378 ÷ 63 = <b>{378//63} inches</b>. Check: 9 × 7 × {378//63} = 378. ✔", "Base, divide, check.", "9 × 7 = 63.", NUM),
  move("Ramona", 1, 7, 7, -4),
  scale("On the practice map, the Meadow is at <b>(4, 3)</b> and the Ridge is at <b>(4, 10)</b>. Each grid unit stands for <b>1/4 mile</b>. How many miles apart are they along the grid line?", (4, 3), (4, 10), "1/4"),
  M("Which point lies <b>ON the x-axis</b>?", "(9, 0)", [("(0, 9)", "0 right and 9 up: that point is on the y-axis."), ("(9, 9)", "9 right and 9 up is not on either axis."), ("(1, 9)", "1 right and 9 up is not on an axis.")], 2, "A point on the x-axis has a y-coordinate of 0: no steps up. <b>(9, 0)</b>"),
  corr(5, 20, 15), nextpair(7, 14, 3), predict(3, 18, 30),
  M("Which text structure does <b>Grand Prismatic Spring</b> use?", "Description", [("Chronology", "Nothing is told in time order."), ("Compare and contrast", "The spring is not compared with anything."), ("Problem and solution", "There is no problem to fix.")], 1,
    "Every sentence gives a feature of ONE topic: its size, its colors, what makes the orange ring. That is <b>description</b>.", passage(R4)),
  F("Sentence 5 begins with a signal phrase that tells you an example is coming. Which two words are they? Type them.", ["for example"], "<b>For example</b> introduces one example of the colored rings.", "Look at the first two words of sentence 5.", "It starts with F-o-r.", vis=passage(R4)),
  F("The flat number line on a coordinate plane is the x-axis. The number line that goes straight up is the ____-axis. (Type one letter.)", ["y", "y-axis", "y axis"], "The up-and-down number line is the <b>y</b>-axis.", "It is the other letter in (x, y).", "It comes after x in the alphabet.", "Type a letter")]}

svgp, hp = pgrid(cell=16)
packet = {"title": "The Yellowstone Trail Map and Homes in the Canyon Walls", "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.",
  "items": [{"type": "bank", "words": ["origin", "ordered pair", "x-axis", "corresponding terms", "chronology", "description"]},
            pfill("1. The point (0, 0), where the axes meet, is the ____________________."),
            pfill("2. (4, 7) is an ____________________. It names one point."),
            pfill("3. The point (5, 0) sits right on the ____________________."),
            pfill("4. Numbers in the same position in two patterns are ____________________."),
            pfill("5. A text that tells events in time order uses ____________________.")]},
 {"title": "Part 2: The coordinate plane", "directions": "Start at the origin. Walk before you climb: x (right) first, then y (up).",
  "items": [pfill("6. The origin: (___, ___)&nbsp;&nbsp;&nbsp;7. In (4, 9), x = ___&nbsp;&nbsp;&nbsp;8. From (2, 3), go 4 right, 2 up: (___, ___)"),
            boxes([f"<b>9.</b> Plot and label A (2, 5), B (5, 2), C (0, 4), D (6, 0).{svgp}",
                   "<b>10.</b> On a map, the Lodge is at (1, 3) and the Bridge is at (6, 3). Each grid unit stands for 1/2 mile.<br>Mark both on the grid in number 9.<br><br>Units apart: ______ − ______ = ______<br><br>Miles apart: ______ × 1/2 = ______ miles"], 2.0),
            {"type": "choice", "text": "11. Circle the TWO points that are on the x-axis.", "options": ["(5, 0)", "(0, 5)", "(3, 0)", "(3, 3)"]},
            {"type": "write", "text": "12. Ricky plots (2, 6) by going up 2 and then right 6. Explain his mistake and tell where his point really landed.", "lines": 3}]}],
 [{"title": "Part 3: Patterns on the trail", "directions": "Show your work in each box.",
   "items": [boxes(["<b>13.</b> Write the first 5 numbers.<br>Rule A, start at 0, add 3: ___, ___, ___, ___, ___<br>Rule B, start at 0, add 6: ___, ___, ___, ___, ___",
                    "<b>14.</b> Write the ordered pairs (Rule A, Rule B) from number 13.<br><br>Each Rule B number is ______ times the Rule A number.",
                    "<b>15.</b> Use the relationship from number 14.<br>When Rule A is 30, Rule B is ________.<br>When Rule B is 48, Rule A is ________.",
                    "<b>16.</b> Quinlan walks along the grid lines from (2, 1) to (2, 5) and then to (8, 5). Each unit is 1/4 mile.<br>______ units in all = ________ miles"], 1.3)]},
  {"title": "Part 4: Text structure", "directions": "Read the paragraph.<br>(1) Visitors to Yellowstone once walked right up to the edge of the hot springs. (2) This was a serious problem, because the thin ground could break and the water could burn them. (3) To solve it, the park built wooden boardwalks above the ground. (4) Rangers also put up signs that tell people to stay on the path. (5) As a result, visitors today can see the springs up close and stay safe.",
   "items": [pfill("17. Text structure: ____________________&nbsp;&nbsp;&nbsp;One signal word: ______________"),
             pfill("18. The problem is in sentence ____. The solutions are in sentences ____ and ____."),
             {"type": "choice", "text": "19. Circle the summary frame that fits.", "options": ["First… later… finally…", "The problem was… people solved it by…", "Both… but…"]},
             {"type": "write", "text": "20. Write a summary of the paragraph in 2 sentences. Use the frame you circled. Use your own words. No opinions.", "lines": 4}]}]]}
assert hp <= 140
key = [("1", "origin"), ("2", "ordered pair"), ("3", "x-axis"), ("4", "corresponding terms"), ("5", "chronology (description is the extra choice)"),
 ("6", "(0, 0)"), ("7", "4 (the x-coordinate comes first)"), ("8", f"({2+4}, {3+2}) (right adds to x: 2 + 4; up adds to y: 3 + 2)"),
 ("9", "A is 2 right and 5 up; B is 5 right and 2 up; C is on the y-axis at 4; D is on the x-axis at 6. Check that A and B are not switched."),
 ("10", f"The Lodge and the Bridge are both on the line y = 3. Units apart: 6 − 1 = {6-1}. Miles: {6-1} × 1/2 = {mixed(Fraction(5, 2))} miles."),
 ("11", "(5, 0) and (3, 0). A point on the x-axis has a y-coordinate of 0. (0, 5) is on the y-axis."),
 ("12", "He switched the order: the first number is how far RIGHT and the second is how far UP. (2, 6) is 2 right and 6 up. Going up 2 and right 6 lands on (6, 2)."),
 ("13", f"Rule A: {', '.join(str(3*i) for i in range(5))}. Rule B: {', '.join(str(6*i) for i in range(5))}."),
 ("14", f"{', '.join(f'({3*i}, {6*i})' for i in range(5))}. Each Rule B number is 2 times the Rule A number."),
 ("15", f"When Rule A is 30, Rule B is {30*2}. When Rule B is 48, Rule A is {48//2}."),
 ("16", f"(2, 1) to (2, 5) is {5-1} units; (2, 5) to (8, 5) is {8-2} units; {5-1} + {8-2} = {5-1+8-2} units. {5-1+8-2} × 1/4 = {mixed(Fraction(10, 4))} miles."),
 ("17", "Problem and solution. Signal words: problem, To solve it (also accept because or As a result if he explains that sentence 2 gives a cause and sentence 5 gives an effect)."),
 ("18", "Sentence 2 names the problem. Sentences 3 and 4 give the solutions (boardwalks and signs)."),
 ("19", "The problem was… people solved it by…"),
 ("20", "Any 2 sentences in his own words that give the problem and the solutions, with no opinions. For example: “The problem was that visitors who walked up to Yellowstone's hot springs could fall through thin ground and get burned. The park solved it by building boardwalks and putting up signs, so people can now see the springs safely.”")]

L = {"student": "ethan", "n": 16, "title": "The Yellowstone Trail Map and Homes in the Canyon Walls",
 "goal": "I can name and plot points with ordered pairs, find distances on a map grid, make two number patterns from rules and graph them as ordered pairs, and tell how an informational text is built by naming its text structure.",
 "card": {"desc": "You join Junior Rangers Quinlan and Ramona in Yellowstone: you name and plot points with <b>ordered pairs</b> like (3, 6), find the distance between two map points and use the map scale, and turn two number rules into <b>corresponding terms</b>, ordered pairs and a graph you can use to predict. Then you visit the cliff dwellings of Mesa Verde and learn five <b>text structures</b> (chronology, cause and effect, problem and solution, compare and contrast, description) and how each one builds a summary (Pathways Week 21)."},
 "win": "Every point plotted, every pattern paired and every text structure named. You earned your Junior Ranger map badge!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet,
 "teacher": {
  "objective": "Math (35 min): Ethan draws and labels a coordinate plane, plots and names points with ordered pairs (x first, then y), including points on an axis, describes a walk on the grid as changes to x and y, finds the distance between two points on the same grid line by subtracting and turns it into miles with a unit-fraction map scale, reads a point on a real-world graph in words, generates two number patterns from two rules, lines up corresponding terms, writes them as ordered pairs, states the relationship (times, or more) and tests it on every pair, and uses the relationship to predict without listing. Reading (25 min): he names five text structures (chronology, cause and effect, problem and solution, compare and contrast, and the new one, description) from their signal words and from what the whole text is doing, finds a problem and its solutions and a cause and its effect in an article that mixes two structures, matches a summary frame to a structure, and types the reading words from memory.",
  "materials": ["The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
   f"Grid paper, 4 or 5 sheets (the two helpers at {clock(ROWS, 1)}; his own coordinate plane with both axes numbered 0 to 10 at {clock(ROWS, 3)}; the Ranger Station to Footbridge path at {clock(ROWS, 4)}; the graph of the journal pairs at {clock(ROWS, 6)})",
   "A ruler (to draw the two axes and the path, and to see the straight line through the pattern points)",
   "A coin or a small game piece (he “walks” it on the grid: right first, then up)",
   f"Whiteboard and marker (the two patterns in two rows at {clock(ROWS, 5)}; the five text structures with one signal word each at {clock(ROWS, 10)})",
   "Two highlighters or colored pencils (the WHEN words in the first article; the problem in color 1 and the solutions in color 2 in the second)",
   "10 index cards (Word Power; he writes the words in class and finishes the meanings on Friday)", "Pencil and paper"],
  "plan": plan(ROWS),
  "watch": [
   "<b>The order of the numbers:</b> (3, 6) is 3 right, then 6 up. Going up first lands on (6, 3). He starts every point at the origin and says “walk before you climb.” A 0 in the pair means the point sits on an axis: (0, 5) on the y-axis, (5, 0) on the x-axis.",
   "<b>Reading a grid on screen:</b> every point in our lessons sits exactly where two grid lines cross, and every grid line is numbered on both axes. If he is unsure, he traces down to the x-axis for the first number and across to the y-axis for the second.",
   "<b>Typing ordered pairs:</b> parentheses and a comma, x first: (3, 6). Our lessons also accept 3, 6. Pathways asks for the form (x, y).",
   "<b>Distance on a grid line:</b> subtract the coordinates that are DIFFERENT (from (3, 2) to (9, 2) is 9 − 3 = 6 units, not 2). Then use the scale: 6 units at 1/2 mile each is 3 miles. Forgetting the scale, or forgetting the trip back, is the usual miss. Miles may be typed as a mixed number (2 1/2) or a decimal (2.5).",
   "<b>Relationships:</b> “10 more” fits (5, 15) but not (10, 30). He tests every relationship on the second pair. Rules that both start at 0 give a “times” relationship; rules that add the same amount give a “more” relationship.",
   "<b>Changing only one number:</b> the pair after (8, 40) is (12, 60). Both rules keep going.",
   "<b>Pathways Week 21 Math:</b> it opens with a warm-up on Week 19 volume, gives only 2 tries, and only the first try earns points. Its graphs sometimes count by 3s or 6s on the axes, so he reads the axis numbers before he reads a point. Its math lesson also has a <b>Fix the Sentence</b> round (quotation marks, its and it's, their and there, commas in a series, a comma after an opening phrase, a verb that matches its subject): he retypes the sentence with the same words in the same order and fixes only the capitals, the punctuation or the one wrong word.",
   "<b>Signal words are clues, not proof:</b> one “then” or one “also” does not decide the structure. He asks what the WHOLE text is mostly doing. A text can mix two structures, and the full answer names both.",
   "<b>Chronology:</b> it is the same structure he called sequence in Lessons 4 and 5. Pathways asks him to type the word chronology, so he spells it out loud and writes it on a card.",
   "<b>Pathways Week 21 Reading:</b> it uses two different articles about the Ancestral Pueblo people of Mesa Verde (one built as a timeline, one as a problem and its solutions with causes and effects), so nothing in class gives its answers away. It asks him to type a structure name and single signal words, to choose the best summary and the right summary frame, and to quote a sentence as evidence (The author writes, then a comma, quotation marks and the end mark inside). Its Fix the Sentence round wants a comma after a signal word or phrase that starts a sentence, a comma before so, and capital letters for the names of places, nations and peoples."],
  "packet_key": [{"item": a, "answer": b} for a, b in key],
  "notes": "<b>For you only (do not share with Ethan):</b> this is the first lesson of a new unit, and it comes two days after his Unit 4 Checkpoint (Monday on last week's task list). Before class, open the Checkpoint's Formspree report and look at the percentage for each week: if the total is under 85, the lowest week gets a 2-minute fix at the warm-up and a retake goes on the Monday line of his task list; if Week 19 (volume) was the low one, the warm-up already covers it. Also check his Lesson 15 Show What You Know score. The coordinate plane is new, but it rests on things he knows: number lines, right angles (Lesson 13), subtracting to find a distance, and multiplying a whole number by a unit fraction for the map scale (Lesson 8). Number patterns rest on his multiplication facts; the new idea is running two rules side by side and comparing corresponding terms. Reading is a strength, and text structure is not new: he sorted four structures in Lessons 4 and 5. Today adds the name chronology for sequence, adds description, shows that one article can mix two structures, and uses the structure to build a summary (the summary steps come from Lesson 14). His weak spots are long multi-step procedures, TYPED answers and words from memory, so most items are typed, every pattern problem uses the same four steps (generate, line up, pair, find the relationship), every distance problem uses subtract and then scale, and the 10 Word Power words go on index cards on Friday. The class articles (How Mesa Verde Became a Park, Keeping the Cliff Dwellings Safe) and the after-class texts (Two Cliff Dwellings, Why a Geyser Erupts, Bears and People Food, Bison or Elk?, Grand Prismatic Spring) are KCE texts written for this lesson from National Park Service facts, not the Pathways articles, and all the numbers and grids are new. The lessons name the Ancestral Pueblo people and their descendants (Hopi, Zuni, Acoma and other Pueblo communities) the way the park does; if he asks, they are Indigenous Peoples of the Southwest, and their descendants live there today. <b>Finish:</b> if both math exit-ticket problems are right on the first try, he is ready for Pathways Week 21 Math (Saturday on his task list, aim for 85). Pathways Week 21 Reading is on Thursday. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge; the family can print them from the Pathways pre/post page if he does the pencil breaks on paper. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). If he scores under 85 on Show What You Know, open the Formspree missed list at the start of Lesson 17 (Wed, Apr 7): a switched ordered pair means 5 minutes walking the coin on grid paper; a distance mistake means plotting both points and counting, then subtracting; a pattern mistake means writing both rules in two rows and testing the relationship on the second pair; a missed structure question means sorting sentences by signal word out loud; a missed word means index-card practice. This lesson moves the Florida B.E.S.T. promotion skills the coordinate plane (MA.5.GR.4.1, 4.2), number patterns (MA.5.AR.3.1, 3.2) and text structure (ELA.5.R.2.1)."},
 "tasks": [
  'Wednesday (after class): do the <a href="lesson-16.html">after-class lesson</a>. It ends with <b>Show What You Know</b>. Aim for 85.',
  f'Thursday: do <a href="{PW}week21/reading.html" target="_blank">Pathways Week 21 Reading</a>. Use what you learned in class: look for the signal words, then ask what the WHOLE text is doing. Read every choice before you pick. Aim for 85. If it is locked, type 1111.',
  f'Friday: do the <a href="practice-16.html">Practice</a> set. Then print the <a href="packet-16.html">Packet</a> and do <b>page 1</b>. On your index cards, write what these 10 words mean from memory: <b>{TEN}</b>. Check your cards on the Word Power slide.',
  f'Saturday: do <a href="{PW}week21/math.html" target="_blank">Pathways Week 21 Math</a>. Keep grid paper next to you, type ordered pairs like (3, 5) with the x-coordinate first, and read the numbers on each axis before you press Check. Aim for 85. If it is locked, type 1111.',
  'Sunday: do <b>page 2</b> of the <a href="packet-16.html">Packet</a>.',
  'Monday is your retake day: if Pathways Week 21 Math or Reading is under 85, retake it (you get new questions). If both are 85 or more, take Monday off.',
  'Tuesday: do the <a href="practice-16.html">Practice</a> set again. You get a new set of questions. Lesson 17 is Wednesday, April 7.'],
 "also": [
  {"label": "Pathways Week 21 Math: The Yellowstone Trail Map", "url": PW + "week21/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Keep grid paper next to you, type ordered pairs like (3, 5) with the x-coordinate first, and read the numbers on each axis before you press Check. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "Pathways Week 21 Reading: Homes in the Canyon Walls", "url": PW + "week21/reading.html", "how": "Do this on Thursday (it is on your task list). You practiced text structures and signal words in class with different articles, so use what you learned. Read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "OPTIONAL · Social Studies Week 15: Unit 3 Checkpoint", "url": PW + "week15/socialstudies-checkpoint.html", "how": OPT}]}
assert teach[1]["type"] == "talk" and teach[2]["kick"] == "Warm-up"
teach[1], teach[2] = teach[2], teach[1]  # the class lesson opens with his misses: hello, warm-up, then the Math Talk
selfcheck(L); save(L)
