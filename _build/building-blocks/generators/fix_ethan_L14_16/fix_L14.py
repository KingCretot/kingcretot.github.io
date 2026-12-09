"""Second-review fixes for data/ethan_L14.json. Run: python3 fix_L14.py"""
from fixlib import *
p, L = load(14)
T, S, P = L["teach"]["slides"], L["slides"], L["practice"]["questions"]

# 1. Packet 15 used the same space (8 by 6 by 4 with 2-foot crates) as the worked example in Pathways Week 19 Math.
sub(L, "A space is 8 feet long, 6 feet wide and 4 feet tall. How many crates with 2-foot edges fit?",
       "A space is 12 feet long, 4 feet wide and 4 feet tall. How many crates with 2-foot edges fit?", 1)
sub(L, "24 crates (8 ÷ 2 = 4 long, 6 ÷ 2 = 3 wide, 4 ÷ 2 = 2 tall; 4 × 3 × 2 = 24; check: 192 ÷ 8 = 24)",
       "24 crates (12 ÷ 2 = 6 long, 4 ÷ 2 = 2 wide, 4 ÷ 2 = 2 tall; 6 × 2 × 2 = 24; check: 192 ÷ 8 = 24)", 1)

# 2. The order slide called "the pole on the dirt" a detail to cut, but laying the rail on the ground is key event 3.
sub(L, "The pole on the dirt and the laughing are small details that can be cut.",
       "How silly the pole felt and the laughing at the end are small details that can be cut.", 1)

# 3. Two typed vocabulary items had the same wording as Pathways Week 19 Reading items.
q = T[20]["items"][2]
field(q, "q", "A short retelling of only the most important ideas, in order and in your own words, is a ________.",
      "You retell a story in two or three sentences: only the key events, in order, in your own words, with no opinions. What you wrote is a ________.")
q = S[10]["items"][3]
field(q, "q", "A fable, a poem and a real-life story are each a different ________.",
      "Mystery, fable, poem, play: each word names a kind of writing. The word for a kind of writing is ________.")
field(q, "why", "Each one is a different <b>genre</b>.", "A kind of writing is a <b>genre</b>.")
add_answers(q, "genre", ["a genre", "genres"])

# 4. Accept more of the reasonable ways to type a right answer.
add_answers(T[17]["items"][0], "4", ["4th", "the 4th", "stanza four", "fourth stanza", "the fourth stanza"])
add_answers(S[9]["items"][0], "3", ["3rd", "the 3rd", "stanza three", "third stanza", "the third stanza"])
add_answers(T[1]["items"][2], "obtuse", ["obtuse angle", "an obtuse angle"])
add_answers(check_slide(L)["sets"][1][9], "genre", ["genres"])

save(p, L); print("fixed", p)
