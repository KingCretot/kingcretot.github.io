# Lesson 11 second-review fixes. Run once: python3 fix11.py
import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/fix_ethan_L11_13")
from lib import Fx
f = Fx(11)
if f.done("1/4 hr ÷ 5 = 1/20 hr = 3 min"): sys.exit("L11 fixes already applied")
T, A = ["teach", "slides"], ["slides"]

# 1. Typo in feedback: "1 inche."
f.rep(A + [7, "items", 0, "why"], "12 ÷ 12 = <b>1</b> inche.", "12 ÷ 12 = <b>1</b> inch.")

# 2. The class two-step worked example was the Pathways Week 16 example (1/4 pound of cinnamon into 2 jars).
#    New example with new numbers and story: 1/4 hour to water 5 young trees = 3 minutes each.
s = T + [10]
assert f.get(s + ["title"]) == "Two steps: divide, then keep going"
f.setv(s + ["visual", "text"], "1/4 lb ÷ 2 = 1/8 lb = 2 oz", "1/4 hr ÷ 5 = 1/20 hr = 3 min")
f.setv(s + ["visual", "sub"], "divide, then convert (Lesson 9: 1 pound = 16 ounces)", "divide, then convert (Lesson 9: 1 hour = 60 minutes)")
f.setv(s + ["steps", 1, "text"], "<b>2. Divide.</b> Grandma Lucinda splits 1/4 pound of cinnamon equally into 2 jars: 1/4 ÷ 2 = 1/8 pound in each jar.",
       "<b>2. Divide.</b> Silas has 1/4 hour to water 5 young trees. Each tree gets the same time: 1/4 ÷ 5 = 1/20 hour for each tree.")
f.setv(s + ["steps", 2, "text"], "<b>3. Keep going.</b> The question asks for OUNCES. 1 pound = 16 ounces, and 16 ÷ 8 = <b>2 ounces</b> in each jar.",
       "<b>3. Keep going.</b> The question asks for MINUTES. 1 hour = 60 minutes, and 60 ÷ 20 = <b>3 minutes</b> for each tree.")
f.setv(s + ["steps", 3, "text"], "<b>4. Check.</b> 2 jars × 2 ounces = 4 ounces, and 4 ounces is 1/4 pound. ✅",
       "<b>4. Check.</b> 5 trees × 3 minutes = 15 minutes, and 15 minutes is 1/4 hour. ✅")
f.rep(s + ["notes", "do"], "for the cinnamon problem", "for the tree-watering problem")
f.rep(["teacher", "plan", 6, "do"], "Cinnamon (1/4 lb ÷ 2 = 1/8 lb = 2 oz)", "Watering the trees (1/4 hr ÷ 5 = 1/20 hr = 3 min)")

# 3. The vocab example gave away a scored Pathways Week 16 Reading answer (the opposite of "tranquil" is "wild").
old = "“The pond was tranquil, not wild” has a <b>context clue</b>: not wild."
new = "“The kitten was timid, not bold” has a <b>context clue</b>: not bold."
for p in (T + [14, "words", 4, "example"], A + [2, "words", 8, "example"]):
    f.setv(p, old, new)

# 4. A multiple-choice stem that began with "Pick" ended in a question mark.
f.rep(A + [4, "items", 2, "q"], "checks that <b>1/7 ÷ 2 = 1/14</b>?", "checks that <b>1/7 ÷ 2 = 1/14</b>.")

# 5. "How much of a gallon is in each cup?" should also take the fraction typed with its unit.
f.setv(["practice", "questions", 3, "answers"], ["1/14"], ["1/14", "1/14 gallon", "1/14 gal", "1/14 of a gallon"])

# 6. The warm-up must review the previous lesson. Lesson 10 was the Unit 3 review; name it (the items are its Lesson 8 skill).
f.setv(T + [2, "title"], "Lesson 8 first: multiplying fractions", "Lesson 10 review first: multiplying fractions")
f.setv(["teacher", "plan", 1, "block"], "9:33 · Warm-up: his misses first (Lesson 8)", "9:33 · Warm-up: his misses first (Lesson 10 review, the Lesson 8 skill)")

assert "cinnamon" not in __import__("json").dumps(f.d) and "tranquil" not in __import__("json").dumps(f.d)
f.save()
