#!/usr/bin/env python3
"""Second-review fixes for data/ethan_L08.json (run once; every replacement is asserted)."""
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixlib import load, save, rep, setv, sub, key, absent, count

L = load(8)
T, S, K = L["teach"]["slides"], L["slides"], L["teacher"]


def strips_svg(n, d, k, cap):
    """n strips, each cut into d parts with k shaded (same drawing as the writer's helper)."""
    x0, w, h, gap = 60, 360, 22, 8
    o = ['<svg viewBox="0 0 480 %d" width="100%%" style="max-width:480px;display:block;margin:auto" font-family="Fredoka,Arial,sans-serif">' % (n * (h + gap) + 40)]
    for i in range(n):
        y = 6 + i * (h + gap)
        o.append('<text x="%d" y="%d" text-anchor="end" font-size="14" fill="#0A1F3D">%d</text>' % (x0 - 8, y + 16, i + 1))
        for j in range(d):
            o.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" stroke="#0A1F3D" stroke-width="1.5"/>' % (x0 + j * w / d, y, w / d, h, "#C9A84C" if j < k else "#FFFFFF"))
    o.append('<text x="240" y="%d" text-anchor="middle" font-size="17" fill="#5b6578">%s</text>' % (n * (h + gap) + 26, cap))
    o.append('</svg>')
    return "".join(o)


# ---------------------------------------------------------------------------
# 1. The main worked example was 5 x 3/4 = 3 3/4, which is a scored Pathways
#    Week 13 Math question ("Which mixed number is equal to 5 x 3/4?").
#    It is now 7 x 3/4 = 21/4 = 5 1/4 (not a Pathways problem).
# ---------------------------------------------------------------------------
assert Fr(7) * Fr(3, 4) == Fr(21, 4) == 5 + Fr(1, 4)
sub(L["card"], "desc", "(5 × 3/4 = 3 3/4)", "(7 × 3/4 = 5 1/4)")
sub(T[0]["notes"], "do", "Set out 5 paper strips, grid paper, a blue and a red colored pencil, two highlighters,",
    "Set out 7 paper strips, grid paper, a blue and a red colored pencil, the printed copy of class slide 19, two highlighters,")
setv(T[1], "title", "Five pots of soup", "Seven pots of soup")
setv(T[1], "text", "Killa cooks <b>5 pots</b> of quinoa soup. Each pot needs <b>3/4 cup</b> of quinoa.",
     "Killa cooks <b>7 pots</b> of quinoa soup. Each pot needs <b>3/4 cup</b> of quinoa.")
setv(T[1]["visual"], "text", "5 × 3/4", "7 × 3/4")
setv(T[1]["visual"], "sub", "more than 5 cups, or less than 5 cups?", "more than 7 cups, or less than 7 cups?")
setv(T[1]["prompts"], 0, "Will Killa need more than 5 cups of quinoa, or less than 5 cups? How do you know before you work it out?",
     "Will Killa need more than 7 cups of quinoa, or less than 7 cups? How do you know before you work it out?")
sub(T[1]["notes"], "do", "Write 5 × 3/4 on the whiteboard.", "Write 7 × 3/4 on the whiteboard.")
setv(T[1]["notes"], "ask", "If each pot needed 1 whole cup, how many cups would 5 pots need?",
     "If each pot needed 1 whole cup, how many cups would 7 pots need?")
setv(T[1]["notes"], "listen", "5 cups. Each pot needs LESS than a cup, so the total is less than 5. Adding 3/4 five times gives 15/4 = 3 3/4 cups.",
     "7 cups. Each pot needs LESS than a cup, so the total is less than 7. Adding 3/4 seven times gives 21/4 = 5 1/4 cups.")
rep(L, "In 5 × 3/4, the 5 is a <b>whole number</b>.", "In 7 × 3/4, the 7 is a <b>whole number</b>.", 2)
setv(T[3]["notes"], "ask", "Is 3 3/4 a whole number? Why or why not?", "Is 5 1/4 a whole number? Why or why not?")
setv(T[3]["notes"], "listen", "No. It has a fraction part, so it is a mixed number. 3 and 4 are whole numbers.",
     "No. It has a fraction part, so it is a mixed number. 5 and 7 are whole numbers.")
setv(T[4], "text", "5 pots, and each pot needs 3/4 cup. That is <b>5 groups of 3/4</b>: 5 × 3/4.",
     "7 pots, and each pot needs 3/4 cup. That is <b>7 groups of 3/4</b>: 7 × 3/4.")
st = T[4]["steps"]
setv(st[0], "text", "<b>Multiply.</b> Whole number × numerator: 5 × 3 = <b>15</b>. The pieces are still fourths, so the denominator stays 4. <b>5 × 3/4 = 15/4.</b>",
     "<b>Multiply.</b> Whole number × numerator: 7 × 3 = <b>21</b>. The pieces are still fourths, so the denominator stays 4. <b>7 × 3/4 = 21/4.</b>")
setv(st[1], "text", "<b>Simplify.</b> 15 and 4 share no factor except 1, so 15/4 is in simplest form.",
     "<b>Simplify.</b> 21 and 4 share no factor except 1, so 21/4 is in simplest form.")
setv(st[2], "text", "<b>Mixed number.</b> 15 ÷ 4 = 3 R3, so 15/4 = <b>3 3/4 cups</b> of quinoa.",
     "<b>Mixed number.</b> 21 ÷ 4 = 5 R1, so 21/4 = <b>5 1/4 cups</b> of quinoa.")
setv(st[3], "text", "<b>Check with adding:</b> 3/4 + 3/4 + 3/4 + 3/4 + 3/4 = 15/4. ✅ And 3 3/4 is less than 5, just as you predicted.",
     "<b>Check with adding:</b> 3/4 + 3/4 + 3/4 + 3/4 + 3/4 + 3/4 + 3/4 = 21/4. ✅ And 5 1/4 is less than 7, just as you predicted.")
assert "5 groups of 3/4 = 15 fourths = 3 3/4" in T[4]["visual"]["svg"]
T[4]["visual"]["svg"] = strips_svg(7, 4, 3, "7 groups of 3/4 = 21 fourths = 5 1/4")
setv(T[4]["notes"], "do", "Hands-on: he folds each of the 5 paper strips in half and in half again (fourths), then shades 3 parts on every strip. He counts the shaded fourths (15) and groups them by fours: 3 wholes and 3 fourths left.",
     "Hands-on: he stacks the 7 paper strips and folds them together in half and in half again (fourths), then shades 3 parts on every strip. He counts the shaded fourths (21) and groups them by fours: 5 wholes and 1 fourth left.")
setv(T[4]["notes"], "ask", "Why is 5 × 3/4 NOT 15/20?", "Why is 7 × 3/4 NOT 21/28?")
setv(T[4]["notes"], "listen", "Multiplying the bottom by 5 too would make 15/20, which is just 3/4 again. Only the number of pieces changes, not their size.",
     "Multiplying the bottom by 7 too would make 21/28, which is just 3/4 again. Only the number of pieces changes, not their size.")

# The third "Your turn" item was 7 x 3/4, which is now the worked example. New item: 5 x 5/6.
q = T[5]["items"][2]
assert q["q"] == "Which mixed number is equal to <b>7 × 3/4</b>?" and q["a"] == 1
assert Fr(5) * Fr(5, 6) == 4 + Fr(1, 6)
q["q"] = "Which mixed number is equal to <b>5 × 5/6</b>?"
q["choices"] = ["3 1/6", "4 1/6", "25/30", "10/6"]
q["why"] = "5 × 5 = 25, so 25/6. 25 ÷ 6 = 4 R1. <b>4 1/6</b>"
q["no"] = ["25 ÷ 6 = 4 R1, not 3 R1. Divide again.", None,
           "That multiplies the top AND the bottom by 5. 25/30 is just 5/6 again. Keep the denominator 6.",
           "That adds 5 + 5. Multiply the whole number by the numerator: 5 × 5."]

setv(S[1]["prompts"], 0, "Why is 5 × 3/4 less than 5?", "Why is 7 × 3/4 less than 7?")
setv(S[1]["starters"], 0, "It is less than 5 because …", "It is less than 7 because …")
sub(K, "objective", "(5 × 3/4 = 15/4 = 3 3/4)", "(7 × 3/4 = 21/4 = 5 1/4)")
setv(K["materials"], 1, "5 paper strips, each about 1 inch wide, cut from one sheet of paper (at 9:38 he folds each into fourths and shades 3 parts)",
     "7 paper strips, each about 1 inch wide, cut from one sheet of paper (at 9:38 he folds them into fourths and shades 3 parts on each)")
sub(K["materials"], 3, "Whiteboard and marker (5 × 3/4 at 9:30;", "Whiteboard and marker (7 × 3/4 at 9:30;")
setv(K["plan"][0], "block", "9:30 · MATH (35 min) · Hello + five pots of soup", "9:30 · MATH (35 min) · Hello + seven pots of soup")
setv(K["plan"][0], "do", "Class slides 1–2. He predicts whether 5 × 3/4 is more or less than 5 cups and says why. Write 5 × 3/4 on the whiteboard.",
     "Class slides 1–2. He predicts whether 7 × 3/4 is more or less than 7 cups and says why. Write 7 × 3/4 on the whiteboard.")
setv(K["plan"][3], "do", "Class slides 5–6. Five strips folded in fourths, 3 parts shaded on each: 15 fourths = 3 3/4. Multiply · Simplify · Mixed number. Then 3 × 2/7, 6 × 3/5 and 7 × 3/4.",
     "Class slides 5–6. Seven strips folded in fourths, 3 parts shaded on each: 21 fourths = 5 1/4. Multiply · Simplify · Mixed number. Then 3 × 2/7, 6 × 3/5 and 5 × 5/6.")
setv(K["watch"], 0, "<b>Multiplying the denominator by the whole number:</b> 5 × 3/4 = 15/20. Go back to the strips: five groups of fourths are still fourths. Only the number of pieces changes.",
     "<b>Multiplying the denominator by the whole number:</b> 7 × 3/4 = 21/28. Go back to the strips: seven groups of fourths are still fourths. Only the number of pieces changes.")
absent(L, "5 × 3/4", "15/20", "5 pots", "5 paper strips", "Five strips", "five pots", "Five pots")

# ---------------------------------------------------------------------------
# 2. Class slide 11: 6 hats x 2/5 kilogram repeated a Pathways question
#    (6 x 2/5 = 2 2/5). Now 3 hats x 4/5 kilogram: the same 12/5 = 2 2/5 used, 3/5 left.
# ---------------------------------------------------------------------------
assert Fr(3) * Fr(4, 5) == Fr(12, 5) and 3 - Fr(12, 5) == Fr(3, 5)
setv(T[10]["visual"], "sub", "6 hats use 2 2/5 kilograms, so 3/5 kilogram is left", "3 hats use 2 2/5 kilograms, so 3/5 kilogram is left")
setv(T[10]["steps"][0], "text", "<b>The yarn:</b> Grandmother Rosa has <b>3 kilograms</b> of alpaca yarn. Each hat uses <b>2/5 kilogram</b>. She knits <b>6 hats</b>. How much yarn is <b>left</b>?",
     "<b>The yarn:</b> Grandmother Rosa has <b>3 kilograms</b> of alpaca yarn. Each hat uses <b>4/5 kilogram</b>. She knits <b>3 hats</b>. How much yarn is <b>left</b>?")
setv(T[10]["steps"][1], "text", "<b>Step 1, multiply:</b> 6 × 2/5 = 12/5 = <b>2 2/5 kilograms</b> used.",
     "<b>Step 1, multiply:</b> 3 × 4/5 = 12/5 = <b>2 2/5 kilograms</b> used.")
sub(K["plan"][6], "do", "Rosa's 6 hats (3/5 kilogram left)", "Rosa's 3 hats (3/5 kilogram left)")
absent(L, "6 × 2/5", "6 hats")

# ---------------------------------------------------------------------------
# 3. After-class slide 8, item 2 was a Pathways "Quinoa Harvest" problem with the
#    two fractions swapped (2/3 and 3/4). New numbers: 7/8 and 4/7.
# ---------------------------------------------------------------------------
q = S[7]["items"][1]
assert q["answers"] == ["1/6"] and "<b>2/3</b> of a terrace is quinoa" in q["q"]
assert Fr(4, 7) * Fr(7, 8) == Fr(1, 2) and Fr(7, 8) - Fr(1, 2) == Fr(3, 8)
q["q"] = "<b>7/8</b> of a terrace is quinoa. The family harvests <b>4/7</b> of the quinoa part. What fraction of the WHOLE terrace is quinoa that is <b>not harvested</b> yet? Type it in simplest form."
q["answers"] = ["3/8"]
q["why"] = "Step 1: harvested = 4/7 × 7/8 = 28/56 = 1/2 of the terrace. Step 2: 7/8 − 1/2 = 7/8 − 4/8 = <b>3/8</b> of the terrace."
q["no"] = "Two steps. Multiply to find the part that IS harvested. Then subtract that from 7/8."
q["hint"] = "4/7 × 7/8 = 28/56 = 1/2."

# ---------------------------------------------------------------------------
# 4. Packet: items that repeated a Pathways question (7, 9, 12), a question from
#    the after-class lesson (6, 8) or from Show What You Know set 2 (14), and a
#    Pathways product used as an example (1, 11). Same layout, new numbers.
# ---------------------------------------------------------------------------
p1, p2 = L["packet"]["pages"]
setv(p1[0]["items"][1], "text", "1. In 6 × 2/3, the 6 is a ____________________.", "1. In 6 × 3/7, the 6 is a ____________________.")
assert Fr(5) * Fr(1, 6) == Fr(5, 6) and Fr(1, 4) * Fr(3, 7) == Fr(3, 28) and Fr(2, 7) * Fr(4, 5) == Fr(8, 35)
setv(p1[1]["items"][0], "text", "6. 4 × 2/9 = ______&nbsp;&nbsp;&nbsp;&nbsp;7. 1/4 × 3/5 = ______&nbsp;&nbsp;&nbsp;&nbsp;8. 2/7 × 2/3 = ______",
     "6. 5 × 1/6 = ______&nbsp;&nbsp;&nbsp;&nbsp;7. 1/4 × 3/7 = ______&nbsp;&nbsp;&nbsp;&nbsp;8. 2/7 × 4/5 = ______")
setv(key(L, 6), "answer", "8/9 (4 × 2 = 8; the denominator stays 9)", "5/6 (5 × 1 = 5; the denominator stays 6)")
setv(key(L, 7), "answer", "3/20 (1 × 3 = 3 and 4 × 5 = 20)", "3/28 (1 × 3 = 3 and 4 × 7 = 28)")
setv(key(L, 8), "answer", "4/21 (2 × 2 = 4 and 7 × 3 = 21)", "8/35 (2 × 4 = 8 and 7 × 5 = 35)")
assert Fr(3, 8) * Fr(4, 15) == Fr(12, 120) == Fr(1, 10)
sub(p1[1]["items"][1], "text", "5/6 × 3/10", "3/8 × 4/15", 2)
setv(key(L, 9), "answer", "Multiply: 15/60. GCF of 15 and 60: 15. Simplest form: 1/4.", "Multiply: 12/120. GCF of 12 and 120: 12. Simplest form: 1/10.")
assert Fr(6) * Fr(3, 7) == 2 + Fr(4, 7) and Fr(6) * Fr(5, 8) == 3 + Fr(3, 4)
setv(p1[1]["items"][2]["options"], 0, "6 × 2/3", "6 × 3/7")
setv(key(L, 11), "answer", "6 × 2/3 (= 4) and 6 × 5/8 (= 3 3/4). 6 × 1 1/4 = 7 1/2 and 6 × 1 = 6 are not less than 6.",
     "6 × 3/7 (= 2 4/7) and 6 × 5/8 (= 3 3/4). 6 × 1 1/4 = 7 1/2 and 6 × 1 = 6 are not less than 6.")
assert Fr(4, 9) * Fr(2, 9) == Fr(8, 81)
setv(p1[1]["items"][3], "text", "12. Tika says 2/5 × 3/5 = 6/5 because the denominator stays the same. Explain her mistake and write the correct product.",
     "12. Tika says 4/9 × 2/9 = 8/9 because the denominator stays the same. Explain her mistake and write the correct product.")
setv(key(L, 12), "answer", "The denominator stays the same only when you add fractions (or multiply by a whole number). To multiply two fractions, multiply the denominators too: 5 × 5 = 25. 2/5 × 3/5 = 6/25.",
     "The denominator stays the same only when you add fractions (or multiply by a whole number). To multiply two fractions, multiply the denominators too: 9 × 9 = 81. 4/9 × 2/9 = 8/81.")
assert Fr(3, 4) * (2 + Fr(2, 3)) == 2
sub(p2[0]["items"][0], "text", "<b>14.</b> 3/5 × 3 1/3<br>", "<b>14.</b> 3/4 × 2 2/3<br>")
setv(key(L, 14), "answer", "2 (3 1/3 = 10/3; 3/5 × 10/3 = 30/15 = 2)", "2 (2 2/3 = 8/3; 3/4 × 8/3 = 24/12 = 2)")

# ---------------------------------------------------------------------------
# 5. Pathways Week 13 Reading asks "Which device does the poet use?" every time.
#    The lesson only said "tool". The question stems now say "device", and class
#    slide 16 tells him that a poet's tool is called a device.
# ---------------------------------------------------------------------------
rep(L, "Which tool does the poet use?", "Which device does the poet use?", 7)
rep(L, "Which tool is this? Type its name.", "Which device is this? Type its name.", 4)
rep(L, "That tool is called ________.", "That device is called ________.", 3)
rep(L, "Which tool gives a thing human actions?", "Which device gives a thing human actions?", 2)
sub(T[15], "text", "Poets have five tools.", "Poets have five tools. Each tool is also called a <b>device</b>.")
setv(T[16], "title", "Which tool is it?", "Which device is it?")
setv(T[16], "text", "Tap a sentence, then tap the tool the writer used.", "Tap a sentence, then tap the device (the tool) the writer used.")
sub(T[15]["notes"], "say", "The trail is not a real shoelace.", "Pathways calls these tools devices: “Which device does the poet use?” The trail is not a real shoelace.")

# ---------------------------------------------------------------------------
# 6. Printing: only class slide 19 (The Potato Harvest) needs paper, for the
#    two-color highlighting. Slide 18 is pointing on screen; slide 20 never used paper.
# ---------------------------------------------------------------------------
setv(K["materials"], 4, "Class slides 18, 19 and 20 printed on paper before class (Rain on the Roof, The Potato Harvest, Market Bus), and two highlighters or colored pencils (color 1 = rhyming words, color 2 = figurative language)",
     "Print class slide 19 only (the poem The Potato Harvest), one copy, before class. He highlights on it with two highlighters or colored pencils (color 1 = rhyming words, color 2 = figurative language)")
sub(T[17]["notes"], "do", "On the printed copy, he marks the two words that rhyme (time, climb) with one highlighter.",
    "He points on the screen to the two words that rhyme (time, climb).")
assert count(L, "printed copy") == 2 and "printed copy" in T[18]["notes"]["do"]   # hello note + slide 19 only

save(8, L)
print("fixed data/ethan_L08.json")
