#!/usr/bin/env python3
"""Second-review fixes for data/ethan_L10.json (run once; every replacement is asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fixlib import load, save, rep, setv, sub, absent, count, add_answers

L = load(10)
T, S, K = L["teach"]["slides"], L["slides"], L["teacher"]
SETS = S[13]["sets"]
assert S[13]["type"] == "check"

# ---------------------------------------------------------------------------
# 1. Printing: nothing in this review lesson needs paper. The two short reading
#    slides are done by pointing on screen, so the print line and the
#    highlighters come off the materials list.
# ---------------------------------------------------------------------------
assert K["materials"][5].startswith("Class slides 16 and 18 printed on paper before class")
del K["materials"][5]
sub(T[0]["notes"], "do", "7 index cards, two highlighters, pencil and paper.", "7 index cards, pencil and paper.")
setv(T[15], "text", "Read it out loud with a different voice for each speaker. Highlight Nadia's words in one color and Grandpa's in the other.",
     "Read it out loud with a different voice for each speaker. Point to Nadia's words. Then point to Grandpa's words.")
setv(T[15]["notes"], "do", "He reads aloud and highlights. Then he points to every mark in paragraph 3.",
     "He reads aloud and points on the screen to each speaker's words. Then he points to every mark in paragraph 3.")
setv(T[17]["notes"], "do", "He highlights the rhyming words (milk/silk, sighs/eyes) and names the rhyme scheme.",
     "He points on the screen to the rhyming words (milk/silk, sighs/eyes) and names the rhyme scheme.")
sub(K["plan"][11], "do", "He reads with two voices and highlights each speaker.", "He reads with two voices and points to each speaker's words.")
absent(L, "ighlight", "printed on paper")

# ---------------------------------------------------------------------------
# 2. Lesson 8 now uses the Pathways word "device" in its question stems.
#    The review uses the same word. (marks · jobs · tools · credit stays.)
# ---------------------------------------------------------------------------
rep(L, "Which tool does the poet use?", "Which device does the poet use?", 2)
rep(L, "Which tool is this? Type its name.", "Which device is this? Type its name.", 3)
rep(L, "Which tool gives a thing human actions?", "Which device gives a thing human actions?", 1)
sub(T[14]["steps"][2], "text", "name the <b>tool</b>.", "name the <b>tool</b> (the device).")

# ---------------------------------------------------------------------------
# 3. The invented sources are labeled as practice sources.
# ---------------------------------------------------------------------------
rep(L, '<span style="font-size:15px;color:#5b6578">Week 14 source</span>', '<span style="font-size:15px;color:#5b6578">Week 14 practice source</span>', 2)
sub(T[18], "text", "Kiara and Mateo took notes from this source.", "Kiara and Mateo took notes from this practice source.")

# ---------------------------------------------------------------------------
# 4. Only two of the seven review words are asked by name on Checkpoint 3
#    (tag verb, figurative language). The notes said "several" / "the names".
# ---------------------------------------------------------------------------
sub(T[3]["notes"], "say", "Today they get names, because the Checkpoint uses the names.",
    "Today they get names. The Checkpoint asks for tag verb and figurative language by name.")
sub(K, "notes", "he has met the ideas, and the Checkpoint uses several of the names.",
    "he has met the ideas, and the Checkpoint uses two of the names (tag verb and figurative language).")

# ---------------------------------------------------------------------------
# 5. Typed answers: also accept the short unit a child may add (mL, lb, g).
# ---------------------------------------------------------------------------
add_answers(T[1]["items"][2], "8,000", ["8,000 mL", "8000 mL"])
add_answers(T[11]["items"][1], "26,000", ["26,000 lb", "26000 lb"])
add_answers(T[12]["items"][2], "1,500", ["1,500 g", "1500 g"])
add_answers(S[8]["items"][0], "1,200", ["1,200 g", "1200 g"])
add_answers(SETS[1][5], "4,500", ["4,500 g", "4500 g"])

save(10, L)
print("fixed data/ethan_L10.json")
