#!/usr/bin/env python3
"""Second-review fixes for data/ethan_L09.json (run once; every replacement is asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixlib import load, save, rep, setv, sub, key, absent, count, add_answers

L = load(9)
T, S, K = L["teach"]["slides"], L["slides"], L["teacher"]
PQ = L["practice"]["questions"]
SETS = S[12]["sets"]
assert S[12]["type"] == "check"

# ---------------------------------------------------------------------------
# 1. Printing: only class slide 16 (One sentence, three ways) needs paper, for
#    highlighting the shared words. Slides 17 and 18 are pointing on screen.
#    The hello note also said 10 index cards; the materials list (and the
#    paraphrase activity) need 11.
# ---------------------------------------------------------------------------
setv(K["materials"], 6, "Class slides 16 and 17 printed on paper before class (One sentence, three ways; Source A and Source B), and one highlighter (at 10:08 he highlights the words each version shares with the source; at 10:12 he circles each author)",
     "Print class slide 16 only (One sentence, three ways), one copy, before class. He highlights on it with one highlighter (at 10:08 he highlights the words each version shares with the source)")
sub(T[0]["notes"], "do", "plain paper, 10 index cards, a highlighter,", "plain paper, 11 index cards, the printed copy of class slide 16, a highlighter,")
setv(T[16]["notes"], "do", "He reads both sources aloud and, on the printed copy, circles the author or organization of each with a pencil.",
     "He reads both sources aloud and points on the screen to the author or organization of each.")
sub(T[17]["notes"], "do", "against the source words on the slide (or his printed copy) before he taps", "against the source words on the slide before he taps")
assert count(L, "printed copy") == 2 and "printed copy" in T[15]["notes"]["do"]   # hello note + slide 16 only
assert count(L, "circles") == 0

# ---------------------------------------------------------------------------
# 2. Lesson 8 now calls a poet's tool a device (the Pathways word).
# ---------------------------------------------------------------------------
sub(T[16]["notes"], "ask", "What Lesson 8 tool is that?", "What Lesson 8 device is that?")

# ---------------------------------------------------------------------------
# 3. The invented sources are labeled as practice sources wherever he reads them.
# ---------------------------------------------------------------------------
LABEL = '<span style="font-size:15px;color:#5b6578">Practice sources, written for this lesson</span><br>'
for i in (16, 19):
    v = T[i]["visual"]
    assert v["kind"] == "passage" and v["text"].startswith("<b>Source A · Fact sheet</b>")
    v["text"] = LABEL + v["text"]
rep(L, '<span style="font-size:15px;color:#5b6578">Another source</span>', '<span style="font-size:15px;color:#5b6578">Another practice source</span>', 2)
sub(L["packet"]["pages"][1][1], "directions", "Read the source. Then answer.", "Read the practice source. Then answer.")

# ---------------------------------------------------------------------------
# 4. Packet: item 16 was a Pathways question with one number changed (a truck,
#    tons of limes, 40-pound boxes); item 8 was a Pathways conversion (6 km);
#    item 11 gave away a Pathways answer (2 yards = 72 inches); item 10 repeated
#    the worked example on the after-class slide (5 gallons).
# ---------------------------------------------------------------------------
p1, p2 = L["packet"]["pages"]
assert 7 * 1000 == 7000 and 6 * 4 == 24 and 24 * 2 == 48 and 48 * 2 == 96 and 4 * 3 == 12 and 4 * 36 == 144 and 5 * 2000 == 10000 and 10000 / 80 == 125
sub(p1[1]["items"][0], "text", "8. 6 km = ______ m", "8. 7 km = ______ m")
setv(key(L, 8), "answer", "6,000 m (6 × 1,000)", "7,000 m (7 × 1,000)")
sub(p1[1]["items"][1], "text", "5 gallons = ______", "6 gallons = ______", 3)
setv(key(L, 10), "answer", "20 quarts (5 × 4), 40 pints (20 × 2), 80 cups (40 × 2)", "24 quarts (6 × 4), 48 pints (24 × 2), 96 cups (48 × 2)")
it = p1[1]["items"][2]
setv(it, "text", "11. Circle the TWO lengths that are equal to 2 yards.", "11. Circle the TWO lengths that are equal to 4 yards.")
assert it["options"] == ["6 feet", "24 inches", "72 inches", "20 feet"]
it["options"] = ["12 feet", "48 inches", "144 inches", "40 feet"]
setv(key(L, 11), "answer", "6 feet and 72 inches (2 × 3 = 6 feet; 2 × 36 = 72 inches). 24 inches is 2 feet, and 20 feet is much longer.",
     "12 feet and 144 inches (4 × 3 = 12 feet; 4 × 36 = 144 inches). 48 inches is 4 feet, and 40 feet is much longer.")
sub(p2[0]["items"][0], "text", "<b>16.</b> A truck carries 5 tons of limes in boxes that weigh 40 pounds each. How many boxes?<br><br>________ boxes",
    "<b>16.</b> A truck carries 5 tons of melons in crates that weigh 80 pounds each. How many crates?<br><br>________ crates")
setv(key(L, 16), "answer", "250 boxes (5 tons = 10,000 pounds; 10,000 ÷ 40 = 250)", "125 crates (5 tons = 10,000 pounds; 10,000 ÷ 80 = 125)")
absent(L, "limes in boxes", "6 km")
assert "5 gallons" not in p1[1]["items"][1]["text"]

# ---------------------------------------------------------------------------
# 5. Typed answers: also accept the short unit a child may add (cm, m, g, h).
#    (A number with a unit word of 3 or more letters is already accepted by the engine.)
# ---------------------------------------------------------------------------
add_answers(T[9]["items"][0], "1,400", ["1,400 cm", "1400 cm"])
add_answers(S[6]["items"][0], "2,500", ["2,500 cm", "2500 cm"])
add_answers(S[7]["items"][2], "2", ["2 h"])
add_answers(SETS[1][2], "14,000", ["14,000 m", "14000 m"])
add_answers(SETS[2][2], "19,000", ["19,000 g", "19000 g"])
add_answers(PQ[6], "2,300", ["2,300 cm", "2300 cm"])

save(9, L)
print("fixed data/ethan_L09.json")
