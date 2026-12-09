# Lesson 12 second-review fixes. Run once: python3 fix12.py
import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/fix_ethan_L11_13")
from lib import Fx
f = Fx(12)
if f.done("4.9 ÷ 100"): sys.exit("L12 fixes already applied")
T, A = ["teach", "slides"], ["slides"]

# 1. 6.2 ÷ 100 = 0.062 is a scored Pathways Week 17 match pair, the Learn slide gave its answer right before the
#    "Your turn" item asked it, and the 5 digit cards (5, 1, 7, 0, 0) cannot build 6.2.
#    Learn example -> 1.7 ÷ 100 (built with the cards he has). Your-turn item -> 4.9 ÷ 100 (a new problem).
f.rep(T + [8, "steps", 4, "text"], "6.2 ÷ 100 = <b>0.062</b>. The 6 lands in the hundredths place", "1.7 ÷ 100 = <b>0.017</b>. The 1 lands in the hundredths place")
f.rep(T + [8, "notes", "do"], "For 6.2 ÷ 100 he needs the 0 cards.", "For 1.7 ÷ 100 he uses the 1, the 7 and both 0 cards.")
q = T + [9, "items", 1]
f.setv(q + ["q"], "<b>6.2 ÷ 100 = ____</b> Fill the empty place with a zero.", "<b>4.9 ÷ 100 = ____</b> Fill the empty place with a zero.")
f.setv(q + ["answers"], ["0.062"], ["0.049"])
f.rep(q + ["why"], "<b>6.2 ÷ 100 = 0.062</b>", "<b>4.9 ÷ 100 = 0.049</b>")
f.setv(T + [9, "notes", "do"], "He uses the digit cards for the first two, then works in his head.",
       "He points to each digit’s new place on the place-value strip for the first two, then works in his head.")
f.rep(["teacher", "plan", 5, "do"], "6.2 ÷ 100", "4.9 ÷ 100")

# 2. Exit-ticket 0.56 ÷ 7 = 0.08 is also a scored Pathways match pair. New problem, same answer and same skill.
q = T + [15, "items", 1]
f.setv(q + ["q"], "Type the quotient. <b>0.56 ÷ 7 = ____</b>", "Type the quotient. <b>0.64 ÷ 8 = ____</b>")
assert f.get(q + ["answers"]) == ["0.08"]
f.setv(q + ["why"], "0.56 is 56 hundredths. 56 hundredths ÷ 7 = 8 hundredths = <b>0.08</b>. The 0 in the tenths place is a placeholder zero. Check: 0.08 × 7 = 0.56.",
       "0.64 is 64 hundredths. 64 hundredths ÷ 8 = 8 hundredths = <b>0.08</b>. The 0 in the tenths place is a placeholder zero. Check: 0.08 × 8 = 0.64.")
f.rep(q + ["no"], "Think of 0.56 as 56 hundredths.", "Think of 0.64 as 64 hundredths.")
f.setv(q + ["hint"], "56 ÷ 7 = 8, so 8 hundredths.", "64 ÷ 8 = 8, so 8 hundredths.")
f.rep(["teacher", "plan", 9, "do"], "0.56 ÷ 7", "0.64 ÷ 8")

# 3. After-class 9.5 ÷ 5 = 1.9 is a scored Pathways match pair too. New numbers: 6.5 kilograms into 5 baskets.
q = A + [4, "items", 1]
f.rep(q + ["q"], "packs <b>9.5 kilograms</b> of mangoes", "packs <b>6.5 kilograms</b> of mangoes")
f.setv(q + ["answers"], ["1.9", "1.9 kg", "1.9 kilograms"], ["1.3", "1.3 kg", "1.3 kilograms", "1.3 kilogram"])
f.setv(q + ["why"], "Divide as if there were no decimal point: 95 ÷ 5 = 19. Put the decimal point straight above the one in the dividend: <b>1.9</b>. Check: 1.9 × 5 = 9.5.",
       "Divide as if there were no decimal point: 65 ÷ 5 = 13. Put the decimal point straight above the one in the dividend: <b>1.3</b>. Check: 1.3 × 5 = 6.5.")
f.setv(q + ["no"], "Divide the digits the usual way. Then put the decimal point in the quotient straight above the decimal point in 9.5. Estimate first: 9.5 is about 10.",
       "Divide the digits the usual way. Then put the decimal point in the quotient straight above the decimal point in 6.5. Estimate first: 5 ÷ 5 = 1, so the answer is a bit more than 1.")
f.setv(q + ["hint"], "95 ÷ 5 = 19.", "65 ÷ 5 = 13.")

# 4. Show What You Know set 2, question 5 was a metric move-the-digits item (a second ÷ 1,000 in that set),
#    while sets 1 and 3 ask for a unit price with long division. Make set 2 parallel.
q = A + [13, "sets", 1, 4]
assert f.get(q + ["answers"])[0] == "0.925"
f.setv(q + ["q"], f.get(q + ["q"]), "A box of <b>4 jars</b> of mango jam costs <b>$14.60</b>. What is the unit price, the cost of one jar? <b>$____</b>")
f.setv(q + ["answers"], f.get(q + ["answers"]), ["3.65"])
f.setv(q + ["why"], f.get(q + ["why"]), "Unit price = total ÷ how many. $14.60 ÷ 4 = <b>$3.65</b>. Check: $3.65 × 4 = $14.60.")
f.setv(q + ["no"], f.get(q + ["no"]), "The unit price is the cost of ONE. Divide $14.60 by 4. Line up the decimal point, and write a zero if you need to keep dividing.")
f.setv(q + ["hint"], f.get(q + ["hint"]), "Estimate: about $15 ÷ 4.")
f.setv(q + ["placeholder"], "Example: 2.5", "Example: 2.50")

# 5. Accepted answers: duplicates removed; "1.4 liter" accepted like the other liter items.
f.setv(T + [9, "items", 3, "answers"], ["100", "100"], ["100"])
f.setv(A + [6, "items", 3, "answers"], ["10", "10"], ["10"])
f.setv(T + [5, "items", 1, "answers"], ["1.4", "1.4 L", "1.4 liters"], ["1.4", "1.4 L", "1.4 liters", "1.4 liter"])

# 6. "Which stage direction" choice now quotes the whole stage direction from the scene.
f.setv(T + [18, "items", 1, "choices", 2], "(PALOMA laughs for the first time all night.)", "(PALOMA laughs for the first time all night. She closes her notebook.)")
assert "(PALOMA laughs for the first time all night. She closes her notebook.)" in f.get(T + [18, "visual", "text"]).replace("<i>", "").replace("</i>", "")

f.save()
