# Lesson 13 second-review fixes. Run once: python3 fix13.py
import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/fix_ethan_L11_13")
from lib import Fx, fig_around
f = Fx(13)
if f.done("the crosswalk line splits it"): sys.exit("L13 fixes already applied")
T, A = ["teach", "slides"], ["slides"]
CHK = A + [13, "sets"]
assert f.get(A + [13, "type"]) == "check"

# 1. Feedback named the wrong line ("signpost line") in two problems about a crosswalk line and a bike-lane line.
f.rep(A + [8, "items", 0, "why"], "the signpost line splits it", "the crosswalk line splits it")
f.rep(CHK + [2, 5, "why"], "the signpost line splits it", "the bike-lane line splits it")

# 2. One Math Talk sentence was copied from the Pathways Week 18 page. Same true facts, our own words.
f.rep(T + [1, "text"], "Surveyors Andrew Ellicott and Benjamin Banneker, a self-taught Black astronomer and mathematician, helped measure the city’s boundary lines.",
      "Two surveyors measured the edges of the new city: Andrew Ellicott and Benjamin Banneker. Banneker was a Black astronomer and mathematician who taught himself.")

# 3. Class "Turns and clocks" item 1 asked for 1/3 of a full turn, which the slide before had just answered (120°)
#    and which Pathways Week 18 scores. New fraction: 1/10 of a full turn = 36°.
q = T + [11, "items", 0]
f.rep(q + ["q"], "How many degrees is <b>1/3</b> of a full turn?", "How many degrees is <b>1/10</b> of a full turn?")
f.setv(q + ["answers"], ["120", "120°"], ["36", "36°"])
f.setv(q + ["why"], "Find 1/3 of 360: 360 ÷ 3 = <b>120°</b>.", "Find 1/10 of 360: 360 ÷ 10 = <b>36°</b>.")
f.rep(q + ["no"], "Find 1/3 of 360", "Find 1/10 of 360")
f.setv(q + ["hint"], "360 ÷ 3 = 120.", "360 ÷ 10 = 36.")
f.rep(["teacher", "plan", 6, "do"], "Then 1/3 turn, 10:00", "Then 1/10 turn, 10:00")

# 4. Show What You Know set 2 clock: 11:00 (1 space) was easier than 8:00 (4 spaces) and 7:00 (5 spaces). Now 9:00 (3 spaces).
q = CHK + [1, 3]
f.rep(q + ["q"], "<b>11:00</b>", "<b>9:00</b>")
f.setv(q + ["answers"], ["30", "30°"], ["90", "90°"])
f.rep(q + ["why"], "At 11:00 the hands are 1 space apart: 1 × 30 = <b>30°</b>.", "At 9:00 the hands are 3 spaces apart: 3 × 30 = <b>90°</b>.")
f.setv(q + ["hint"], "The hands are 1 space apart.", "The hands are 3 spaces apart.")

# 5. Show What You Know set 1, question 5 was a one-step straight-line item; sets 2 and 3 need add-then-subtract.
#    Now an around-a-point item with two known angles (130° and 125°; the missing angle is 105°).
q = CHK + [0, 4]
assert f.get(q + ["answers"]) == ["113", "113°"]
a, b = 130, 125; m = 360 - a - b; assert m == 105
f.setv(q + ["q"], f.get(q + ["q"]), "Three sidewalks meet at a flagpole. The three angles fill the space all the way around it. Find the missing angle: <b>____°</b>")
f.setv(q + ["answers"], ["113", "113°"], [str(m), f"{m}°"])
f.setv(q + ["why"], f.get(q + ["why"]), f"Whole: all the way around a point is 360°. Add the parts you know: {a} + {b} = {a+b}. Subtract: 360 − {a+b} = <b>{m}°</b>. Check: {a} + {b} + {m} = 360.")
f.setv(q + ["no"], f.get(q + ["no"]), "What is the WHOLE here: 90°, 180° or 360°? All the way around is a full turn. Add the two parts you know, then subtract.")
f.setv(q + ["hint"], "180 − 67.", f"{a} + {b} = {a+b}.")
f.setv(q + ["visual"], f.get(q + ["visual"]), fig_around(a, b))

# 6. "Which sentence" choices now quote the real, whole sentence from the passage.
f.setv(T + [18, "items", 1, "choices", 3], "I urge you to vote yes on the Linden Street play street.", "For these reasons, I urge you to vote yes on the Linden Street play street.")
assert "For these reasons, I urge you to vote yes on the Linden Street play street." in f.get(T + [18, "visual", "text"])
#    Mr. Lin's letter: the delivery sentence is split in two so the choice is a whole sentence from the letter.
f.rep(A + [9, "visual", "text"], "A truck brings lumber to my store every Saturday at 10:00, and it cannot unload a block away.",
      "A truck brings lumber to my store every Saturday at 10:00. It cannot unload a block away.")
assert f.get(A + [9, "items", 1, "choices", 1]) == "A truck brings lumber to my store every Saturday at 10:00."
f.setv(CHK + [1, 6, "choices", 1], "(1) The blank wall beside Lin’s Hardware should become a mural.", "(1) The blank wall beside Lin’s Hardware should become a mural painted by students.")
f.setv(CHK + [2, 6, "choices", 0], "(1) The city should lower the speed limit on Linden Street.", "(1) The city should lower the speed limit on Linden Street to 20 miles per hour.")
f.setv(CHK + [2, 6, "choices", 2], "(3) A crossing guard counted 96 students walking across Linden Street in one morning.",
       "(3) Ash Avenue Elementary is one block away, and a crossing guard counted 96 students walking across Linden Street in one morning.")
for k in (0, 1, 2):   # every numbered choice must now be a real sentence of its passage
    it = f.get(CHK + [k, 6]); psg = it["visual"]["text"]
    for c in it["choices"]: assert c in psg, c

# 7. The counterclaim vocab example now says what the shop owners say in the class letter.
old = "<b>Counterclaim</b>: some shop owners say customers need to drive up."
new = "<b>Counterclaim</b>: some shop owners say closing the street will keep customers away."
for p in (T + [16, "words", 2, "example"], A + [2, "words", 9, "example"]):
    f.setv(p, old, new)

f.save()
