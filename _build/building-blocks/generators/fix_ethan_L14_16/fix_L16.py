"""Second-review fixes for data/ethan_L16.json. Run: python3 fix_L16.py"""
from fixlib import *
p, L = load(16)
T, S, P = L["teach"]["slides"], L["slides"], L["practice"]["questions"]
sets = check_slide(L)["sets"]

# ---- Fact check (National Park Service and USGS pages) ----
# 1. The NPS account of December 18, 1888 does not mention snow; the protection campaign used letters, fundraising and press tours.
sub(L, "saw the dwelling now called Cliff Palace through the falling snow.", "saw the dwelling now called Cliff Palace.", 1)
sub(L, "spent years writing letters and giving speeches.", "spent years writing letters and raising money.", 1)
# 2. Spruce Tree House: a rock fall came first (August 2015), then the closure (October 2015).
sub(L, "In 2015, rangers saw that rocks might fall from the arch above Spruce Tree House.",
       "In 2015, after a rock fall, the park found that more rock might fall from the arch above Spruce Tree House.", 1)
# 3. Could not confirm that alcoves were chosen to face the winter sun. Replace the card with a cause and effect that is safe.
sub(L, "Because many alcoves face the low winter sun, the rooms inside stay warmer in cold months.",
       "Because the rock roof of an alcove keeps off rain and snow, many walls built inside are still standing today.", 1)
sub(L, "Because gives the cause. Warmer rooms are the effect.", "Because gives the cause. Walls that are still standing are the effect.", 1)
# 4. NPS: plaster covered many walls, not all of them.
sub(L, "Finally, they covered the walls with plaster.", "Finally, they covered many walls with plaster.", 1)
# 5. Grand Prismatic Spring: USGS says 370 feet at its widest; the NPS page says 200 to 330 feet. Use wording both support.
sub(L, "(2) It is about 370 feet across.", "(2) It is more than 300 feet across at its widest point.", 2)
# 6. NPS: a bull bison weighs UP TO 2,000 pounds; a bull elk about 700.
sub(L, "a male bison can weigh about 2,000 pounds, but a male elk weighs about 700.",
       "a male bison can weigh up to 2,000 pounds, but a male elk weighs about 700.", 3)
sub(L, "Bison weigh about 2,000 pounds. Elk weigh about 700 pounds.", "Bison can weigh 2,000 pounds. Elk weigh about 700 pounds.", 1)

# ---- Items too close to Pathways Week 21 ----
# 7. Same wording as a Pathways typed vocabulary item.
field(T[20]["items"][1], "q", "Words like first, because, however and as a result point to a text structure. They are called ________ words.",
      "Then, so, but, for example: writers use words like these as trail markers to show how a text is built. They are called ________ words.")
# 8. Same pair of rules as a Pathways item (add 2 and add 10 with 8; add 4 and add 12; add 5 and add 20; add 7 and add 14).
q = S[6]["items"][0]
assert q["answers"] == ["56"] and "add 14" in q["q"]
q["q"] = "Rule A: start at 0, add 3. Rule B: start at 0, add 21. Write the first 5 numbers of each pattern. Which Rule B number <b>corresponds</b> to <b>12</b> in Rule A?"
q["answers"] = ["84"]
q["why"] = "Rule A: 0, 3, 6, 9, 12. Rule B: 0, 21, 42, 63, 84. 12 is number 5 in Rule A, and number 5 in Rule B is <b>84</b>."
field(q, "hint", "Rule A: 0, 2, 4, 6, 8.", "Rule A: 0, 3, 6, 9, 12.")
q = S[7]["items"][0]
assert q["answers"] == ["120"] and "add 12" in q["q"]
q["q"] = "Rule A: start at 0, add 4. Rule B: start at 0, add 32. Without listing every number, which Rule B number corresponds to <b>40</b> in Rule A?"
q["answers"] = ["320"]
q["why"] = "32 is 8 times 4, so every Rule B number is 8 times the Rule A number. 40 × 8 = <b>320</b>."
field(q, "hint", "Each Rule B number is 3 times the Rule A number.", "Each Rule B number is 8 times the Rule A number.")
q = P[6]
assert q["answers"] == ["60"] and "add 20" in q["q"]
q["q"] = "Rule A: start at 0, add 5. Rule B: start at 0, add 40. Write the first 5 numbers of each pattern. Which Rule B number <b>corresponds</b> to <b>15</b> in Rule A?"
q["answers"] = ["120"]
q["why"] = "Rule A: 0, 5, 10, 15, 20. Rule B: 0, 40, 80, 120, 160. 15 is number 4 in Rule A, and number 4 in Rule B is <b>120</b>."
q = P[7]
assert q["answers"][0] == "(28, 56)" and "add 14" in q["q"]
q["q"] = "Rule A: start at 0, add 7. Rule B: start at 0, add 28. The ordered pairs are (Rule A, Rule B). Which ordered pair comes right after <b>(21, 84)</b>?"
q["answers"] = ["(28, 112)", "28, 112", "(28,112)", "28 112"]
q["why"] = "Add 7 to the Rule A number: 21 + 7 = 28. Add 28 to the Rule B number: 84 + 28 = 112. The next pair is <b>(28, 112)</b>."
# 9. Packet 13 to 15 used the same two patterns as the Pathways worked example (add 3 and add 6).
sub(L, "Rule A, start at 0, add 3: ___, ___, ___, ___, ___<br>Rule B, start at 0, add 6: ___, ___, ___, ___, ___",
       "Rule A, start at 0, add 4: ___, ___, ___, ___, ___<br>Rule B, start at 0, add 8: ___, ___, ___, ___, ___", 1)
sub(L, "When Rule A is 30, Rule B is ________.<br>When Rule B is 48, Rule A is ________.",
       "When Rule A is 40, Rule B is ________.<br>When Rule B is 48, Rule A is ________.", 1)
sub(L, "Rule A: 0, 3, 6, 9, 12. Rule B: 0, 6, 12, 18, 24.", "Rule A: 0, 4, 8, 12, 16. Rule B: 0, 8, 16, 24, 32.", 1)
sub(L, "(0, 0), (3, 6), (6, 12), (9, 18), (12, 24). Each Rule B number is 2 times the Rule A number.",
       "(0, 0), (4, 8), (8, 16), (12, 24), (16, 32). Each Rule B number is 2 times the Rule A number.", 1)
sub(L, "When Rule A is 30, Rule B is 60. When Rule B is 48, Rule A is 24.",
       "When Rule A is 40, Rule B is 80. When Rule B is 48, Rule A is 24.", 1)

# ---- Accepted answers ----
# 10. A right distance typed as an improper fraction (the lesson itself writes 7 × 1/2 = 7/2) was marked wrong.
def miles(q, first, extra):
    add_answers(q, first, [e + u for e in extra for u in ("", " miles", " mile", " mi")])
miles(S[5]["items"][1], "4 1/2", ["9/2"])
miles(sets[0][3], "2 1/2", ["5/2"])
miles(sets[1][3], "1 1/2", ["3/2", "6/4", "1 2/4"])
miles(P[4], "1 3/4", ["7/4"])
add_answers(T[20]["items"][2], "description", ["a description"])

save(p, L); print("fixed", p)
