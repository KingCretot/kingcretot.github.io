"""Second-review fixes for data/ethan_L15.json. Run: python3 fix_L15.py"""
from fixlib import *
p, L = load(15)
T, S, P = L["teach"]["slides"], L["slides"], L["practice"]["questions"]
sets = check_slide(L)["sets"]

# 1. Practice question 6 was the Pathways Unit 4 Checkpoint question (lines m, n and p) with the same four choices.
q = P[5]
assert q["q"].startswith("Week 18. On a map, line m and line n never meet.") and q["a"] == 2
q["q"] = "Week 18. Which pair of streets is <b>parallel</b>?"
q["choices"] = ["Two streets that cross and make four right angles",
                "Two streets that cross and make a 60° angle and a 120° angle",
                "Two streets that stay the same distance apart and never meet",
                "Two streets that start at the same corner and go off in different directions"]
q["a"] = 2
q["why"] = "<b>Parallel</b> lines stay the same distance apart and never meet. Lines that cross at right angles are perpendicular."
q["no"] = ["Those streets are perpendicular: they cross at right angles.",
           "Those streets cross, so they are not parallel. They are not perpendicular either, because 60° is not a right angle.",
           None,
           "Those streets meet at the corner. Parallel lines never meet."]

# 2. Check set 1, question 9: the counterclaim is also "an opinion that cannot be checked," so two choices fit.
q = sets[0][8]
field(q, "q", "Which sentence is an <b>OPINION</b> that cannot be checked?",
      "The writer supports the claim with one sentence that is only an <b>OPINION</b> and cannot be checked. Which sentence is it?")
assert q["choices"][2] == "Some people say a new fountain costs too much." and q["a"] == 3
field(q["no"], 2, "That reports the other side: the counterclaim. You could check that people say it.",
      "That is the counterclaim: what the other side thinks. The writer does not use it to support the claim.")

# 3. Use the step names Lessons 11, 12 and 13 really taught.
#    Lesson 11: Kind, Divide, Keep going, Check. Lesson 12: Estimate. Divide. Point straight up. Check.
#    Lesson 13: Whole, Add, Subtract, Check.
sub(L, "<b>Divide, then keep going.</b> Silas has 1/2 hour to wash 5 bins. 1/2 ÷ 5 = 1/10 hour. 1/10 of 60 minutes is 60 ÷ 10 = <b>6 minutes</b> for each bin.",
       "<b>Two steps: Kind, Divide, Keep going, Check.</b> Silas has 1/2 hour to wash 5 bins. Kind: a share. Divide: 1/2 ÷ 5 = 1/10 hour. Keep going: 1/10 of 60 minutes is 60 ÷ 10 = <b>6 minutes</b> for each bin. Check: 5 × 6 = 30 minutes, and that is 1/2 hour. ✔", 1)
field(T[6], "tip", "Estimate first. Line up the point. Check by multiplying back.",
      "Estimate. Divide. Point straight up. Check by multiplying.")
sub(L, "<b>Missing angle = whole − known parts.</b> Two angles on a straight line, and one is 115°: 180 − 115 = <b>65°</b>.",
       "<b>Missing angle: Whole, Add, Subtract, Check.</b> Two angles on a straight line, and one is 115°. Whole: 180°. Subtract: 180 − 115 = <b>65°</b>. Check: 115 + 65 = 180. ✔", 1)
sub(L, "<b>Week 18:</b> missing angle = whole − known parts. The whole is 90°, 180° or 360°.",
       "<b>Week 18:</b> missing angle: Whole, Add, Subtract, Check. The whole is 90°, 180° or 360°.", 1)
sub(L, "(share or fit, then check; estimate, line up the point, check; name the whole; base, divide, check; split, find, add)",
       "(share it or how many fit, then check by multiplying; Kind, Divide, Keep going, Check; Estimate, Divide, Point straight up, Check; Whole, Add, Subtract, Check; base, divide, check; split, find, add)", 1)

# 4. The Pathways Week 18 reading title is The Lot on Linden Street.
sub(L, "(the lot on Linden Street)", "(The Lot on Linden Street)", 1)

# 5. Packet 14 gave away step 1 of a Checkpoint question (8 streets around a circle). Use 9 paths.
sub(L, "14. 8 evenly spaced paths leave a fountain. Angle between neighbors? Explain.",
       "14. 9 evenly spaced paths leave a fountain. Angle between neighbors? Explain.", 1)
sub(L, "45°. A full turn is 360°, and 8 equal angles fill it: 360 ÷ 8 = 45.",
       "40°. A full turn is 360°, and 9 equal angles fill it: 360 ÷ 9 = 40.", 1)

# 6. Accept unit abbreviations and the full phrase.
add_answers(T[13]["items"][0], "700", ["700 ml"])
add_answers(S[7]["items"][0], "700", ["700 mm"])
add_answers(sets[0][5], "600", ["600 g"])
add_answers(P[8], "900", ["900 ml"])
add_answers(T[20]["items"][1], "perpendicular", ["perpendicular lines", "perpendicular streets"])

save(p, L); print("fixed", p)
