import sys; sys.path.insert(0, "/home/claude/bb-src/_build/building-blocks/generators/ethan_L11_13")
from lib import *

TITLE = "Apple Harvest in the Blue Ridge and The Storm Watchers of Norman"
PH_F, PH_N = "Example: 1/8", "Type a number"

# ---------- auto-checked math item builders ----------
def uw(den, n, q=None, units=(), lead=""):
    ans = Fr(1, den) / n; assert ans == Fr(1, den * n)
    q = q or f"{lead}<b>1/{den} ÷ {n} = ____</b>"
    return F(q, fr(f"1/{den*n}", *units),
        f"1/{den} is shared {n} ways, so each share is smaller. Keep the 1 on top and multiply the denominator: {den} × {n} = {den*n}. <b>1/{den} ÷ {n} = 1/{den*n}</b>. Check: 1/{den*n} × {n} = {n}/{den*n} = 1/{den}.",
        f"You are cutting 1/{den} into {n} equal shares, so the answer is a SMALLER fraction. Keep the 1 on top and multiply the denominator by {n}.",
        f"{den} × {n} = {den*n}.", PH_F)
def wu(w, den, q=None, thing="pieces", lead="", sub=None):
    ans = w / Fr(1, den); assert ans == w * den
    q = q or f"{lead}<b>{w} ÷ 1/{den} = ____</b>"
    return F(q, [str(w * den)],
        f"How many pieces of 1/{den} fit in {w}? Each whole has {den} of them, and there are {w} wholes: {w} × {den} = <b>{w*den}</b> {thing}. Check: {w*den} × 1/{den} = {w*den}/{den} = {w}.",
        f"You are counting how many pieces of 1/{den} fit in {w} wholes, so the answer is BIGGER than {w}. How many 1/{den}s are in ONE whole?",
        f"{w} × {den} = {w*den}.", PH_N)
def sub2(w, den, sold, q, thing):
    n = w * den; left = n - sold; assert left > 0
    return F(q, [str(left)],
        f"Step 1, divide: {w} ÷ 1/{den} = {w} × {den} = {n} {thing}. Step 2, keep going: {n} − {sold} = <b>{left}</b> {thing} left.",
        f"Two steps. First find how many {thing} there are in all ({w} ÷ 1/{den}). Then subtract the {sold}.",
        f"{w} ÷ 1/{den} = {n}.", PH_N)
def conv2(den, n, per, unit, q):
    share = Fr(1, den) / n; val = share * per; assert val.denominator == 1
    v = int(val); big = {16: "pound", 60: "hour", 12: "foot"}[per]
    short = {"ounces": "oz", "minutes": "min", "inches": "in"}[unit]
    return F(q, [str(v), f"{v} {short}"],
        f"Step 1, divide: 1/{den} ÷ {n} = 1/{den*n} {big}. Step 2, convert: 1 {big} = {per} {unit}, and {per} ÷ {den*n} = <b>{v}</b> {unit if v != 1 else unit[:-1]}.",
        f"Two steps. First divide: 1/{den} ÷ {n}. Then change that part of 1 {big} into {unit} (1 {big} = {per} {unit}).",
        f"1/{den} ÷ {n} = 1/{den*n} {big}.", PH_N)
def pieces(den, n, k, q, thing):
    part = Fr(1, den) / n * k; g = math.gcd(k, den * n); assert g > 1
    return F(q, fr(f"{part.numerator}/{part.denominator}"),
        f"Step 1, divide: 1/{den} ÷ {n} = 1/{den*n}, so each piece is 1/{den*n} of the whole {thing}. Step 2, keep going: {k} pieces = {k}/{den*n}. Simplify (divide both by {g}): <b>{part.numerator}/{part.denominator}</b>.",
        f"Two steps. First find what fraction of the WHOLE {thing} one piece is (1/{den} ÷ {n}). Then count {k} of those pieces and simplify.",
        f"1/{den} ÷ {n} = 1/{den*n}.", PH_F)
def miss_divisor(den, n):
    return F(f"Type the missing divisor: <b>1/{den} ÷ ____ = 1/{den*n}</b>", [str(n)],
        f"Sharing multiplies the denominator: {den} × ? = {den*n}, and {den*n} ÷ {den} = <b>{n}</b>. Check: 1/{den} ÷ {n} = 1/{den*n}.",
        f"The denominator grew from {den} to {den*n}. What was it multiplied by?", f"{den} × ? = {den*n}.", PH_N)
def miss_dividend(w, den):
    return F(f"Type the missing dividend: <b>____ ÷ 1/{den} = {w*den}</b>", [str(w)],
        f"Each whole has {den} pieces of 1/{den}. ? × {den} = {w*den}, and {w*den} ÷ {den} = <b>{w}</b>. Check: {w} ÷ 1/{den} = {w*den}.",
        f"Each whole holds {den} pieces of 1/{den}. How many wholes make {w*den} pieces?", f"? × {den} = {w*den}.", PH_N)
def check_eq(den, n, pos, lead="Which multiplication equation is true AND checks that"):
    p = den * n
    return M(f"{lead} <b>1/{den} ÷ {n} = 1/{p}</b>?", f"1/{p} × {n} = 1/{den}",
        [(f"1/{p} × {den} = 1/{n}", f"That equation is true, but it multiplies by {den}. To check, multiply the quotient by the DIVISOR, {n}, and look for the dividend, 1/{den}."),
         (f"1/{den} × {n} = 1/{p}", f"1/{den} × {n} = {n}/{den}, not 1/{p}. That equation is false."),
         (f"1/{p} + {n} = 1/{den}", "Division is checked with multiplication, not addition.")], pos,
        f"Multiply the quotient by the divisor: 1/{p} × {n} = {n}/{p} = <b>1/{den}</b>, the dividend. It checks.")

# ---------- vocabulary ----------
MW = [W("tape diagram", "noun", "A bar model. The bar is the whole, and it is cut into equal parts.", "The <b>tape diagram</b> shows 1/3 of the pan cut into 4 equal shares.", "📊"),
      W("number line", "noun", "A line with numbers in order. You can count equal jumps on it.", "On the <b>number line</b>, Silas counts 12 jumps of 1/6 from 0 to 2.", "📏"),
      W("dividend", "noun", "The amount you start with and divide. (You met this word in Lesson 2. Now it can be a fraction.)", "In 1/3 ÷ 4, the <b>dividend</b> is 1/3, the part of the pan that is left.", "🥧"),
      W("divisor", "noun", "The number you divide by. (Also from Lesson 2. Now it can be a fraction.)", "In 2 ÷ 1/6, the <b>divisor</b> is 1/6, the size of each cup.", "✂️")]
RW = [W("root", "noun", "The main part of a word. It carries the meaning. Many roots come from Greek and Latin.", "The <b>root</b> port means carry: portable, transport.", "🌱"),
      W("prefix", "noun", "A word part added to the FRONT of a word. It changes the meaning.", "In <i>preheat</i>, pre- is a <b>prefix</b> that means before.", "⬅️"),
      W("suffix", "noun", "A word part added to the END of a word.", "In <i>washable</i>, -able is a <b>suffix</b> that means can be.", "➡️"),
      W("affix", "noun", "A prefix or a suffix. Affixes are fixed onto a root or a base word.", "<i>Un-</i> and <i>-ful</i> are each an <b>affix</b>.", "🧩"),
      W("context clue", "noun", "A hint about a new word. You find it in the words and sentences around that word.", "“The pond was tranquil, not wild” has a <b>context clue</b>: not wild.", "🔎"),
      W("antonym", "noun", "A word that means the opposite of another word.", "<i>Calm</i> is an <b>antonym</b> of <i>stormy</i>.", "↔️")]
WORDS = [w["word"] for w in MW + RW]

HAIL = ("<b>The Hail Report</b><br>(1) On Saturday, Wyatt and Noor took Ms. Nwosu’s portable weather kit, a small case of tools that is easy to carry, to the soccer field. "
        "(2) The morning had been calm, but by noon the wind was turbulent. (3) Thunder was audible from far away, so Noor counted the seconds after each flash. "
        "(4) Then came hail: lumps of ice that fall from storm clouds. (5) Afterward, Wyatt found debris all over the field, such as broken branches, roof shingles and a bent sign. "
        "(6) “Let’s document it,” said Ms. Nwosu, so Noor wrote the time and the size of the hail in the weather log.")
FOG = ("<span style=\"font-size:15px;color:#5b6578\">A new morning at the weather station</span><br><b>The Fog Morning</b><br>(1) On Monday, a thick fog covered Norman. (2) Fog is a cloud that sits low on the ground. "
       "(3) The mailbox across the street was invisible, and Wyatt could not even find the gate. (4) Most mornings the station is noisy with spinning cups and clicking dials, but today it was silent. "
       "(5) Noor read the hygrometer and found that the air was saturated, or completely full of water. (6) By ten o’clock the fog began to dissipate. First the gate appeared, then the mailbox, and soon the whole street was clear.")
def note(t): return f"<span style=\"font-size:15px;color:#5b6578\">{t}</span><br>"
SOCK = note("Weather log 1") + ("<b>The Wind Sock</b><br>(1) Wyatt hung a wind sock, a cloth tube that shows which way the wind blows, on the fence. "
        "(2) At dawn the air was still, but by lunch it was blustery. (3) The sock whipped back and forth, Noor’s hat flew off, and the gate banged again and again.")
DRY = note("Weather log 2") + ("<b>The Dry Week</b><br>(1) No rain fell for three weeks, and the ground was parched, or completely dried out. "
        "(2) Ms. Nwosu’s rain barrel, usually full, was now depleted. (3) Her plants began to wilt: tomato leaves drooped, bean vines hung limp, and the sunflowers bent toward the dirt.")
ICE = note("Weather log 3") + ("<b>The Ice Storm</b><br>(1) In January, freezing rain made the sidewalks treacherous. (2) Mr. Harjo slipped twice, and a mail truck slid into a ditch. "
        "(3) The power lines, normally slack, were pulled taut by the heavy ice. (4) Every hour, Ms. Nwosu checked her anemometer, a tool that measures wind speed.")

def parts_q(word, right, wrongs, pos):
    return M(f"Which explanation of the word parts in <b>{word}</b> is correct?", right, wrongs, pos, f"<b>{right}</b>")

# =============== CLASS LESSON ===============
teach = [
S("hello", title=TITLE, text="Silas is 10. Every fall he helps at his family’s apple orchard in the Blue Ridge Mountains of North Carolina. Today he shares leftover pans and packs bags, and every job is a <b>division</b> job with a <b>unit fraction</b>. Then you become a <b>word detective</b> with two cousins at a weather station in Norman, Oklahoma.",
  visual=EM("🍎🥧📏🔎"),
  notes=notes(do="Before class: check his Lesson 10 Show What You Know score and his Pathways Unit 3 Checkpoint score (Formspree). Set out 2 sheets of plain paper, a ruler, the 20 word-part cards, 10 blank index cards, the whiteboard and a marker. Math runs 9:30–10:05 (35 min); reading runs 10:05–10:30 (25 min).",
    say="Unit 4 starts today. First 35 minutes: dividing with unit fractions at the orchard. Last 25 minutes: taking words apart.",
    ask="What is a unit fraction? You met the word in Lesson 7.", listen="A fraction with 1 on top, like 1/2, 1/3 or 1/8.")),
S("talk", kick="Math Talk", title="Two orchard questions", text="<b>Question A:</b> 1/2 of a pan of apple cake is left. 4 pickers share it equally. <b>Question B:</b> Mr. Barrera has 4 pounds of apple chips. Each bag holds 1/2 pound.",
  visual=BT("1/2 ÷ 4 · 4 ÷ 1/2", "same numbers, two different stories"),
  prompts=["In Question A, does each picker get more than 1/2 of the pan, or less? How do you know?", "In Question B, will he fill more than 4 bags, or fewer? Why?", "Do you think the two questions have the same answer?"],
  starters=["Each picker gets … because …", "He fills … bags, because each pound makes …", "I think the answers are … because …"],
  notes=notes(do="2 to 3 minutes. Do not solve yet. Write 1/2 ÷ 4 and 4 ÷ 1/2 on the whiteboard and leave them up; you come back to them at 9:49.",
    ask="Which question is about sharing? Which one is about counting how many fit?", listen="A is sharing (less than 1/2 each). B is counting bags (2 bags in every pound, so more than 4). He does not need exact answers yet.")),
S("tap", kick="Warm-up", title="Lesson 8 first: multiplying fractions", text="Paper first, then type.", items=[
  F("Lesson 8 skill: <b>8 × 3/4 = ____</b>", ["6"], "8 × 3 = 24, and 24/4 = <b>6</b>. (Or: 1/4 of 8 is 2, and 3 of those is 6.)", "Multiply the whole number by the numerator. Then divide by the denominator.", "8 × 3 = 24.", PH_N),
  F("Lesson 8 skill: <b>2/5 × 1/3 = ____</b>", ["2/15"], "Multiply the numerators: 2 × 1 = 2. Multiply the denominators: 5 × 3 = 15. <b>2/15</b>", "Top times top, bottom times bottom.", "5 × 3 = 15.", PH_F),
  F("Lesson 8 skill: <b>3/4 × 6 = ____</b> Type a mixed number in simplest form.", ["4 1/2", "4-1/2", "4 and 1/2"], "3 × 6 = 18, so 18/4. 18 ÷ 4 = 4 R2, so 4 2/4 = <b>4 1/2</b>.", "Multiply 3 × 6 and keep the denominator 4. Then change the improper fraction to a mixed number and simplify.", "18/4 = 4 R2.", "Example: 2 1/3"),
  F("Bridge to today: <b>1/3 × 1/4 = ____</b>", ["1/12"], "1 × 1 = 1 and 3 × 4 = 12. <b>1/12</b>. Taking 1/4 OF a third is the same as cutting the third into 4 equal shares.", "Top times top, bottom times bottom.", "3 × 4 = 12.", PH_F)],
  notes=notes(do="His misses first. He answers out loud, writes on paper, then types. If his Lesson 8 or Checkpoint score was under 85, do one more of the kind he missed on the whiteboard before you go on.",
    say="Keep the last one in your head. 1/3 × 1/4 = 1/12 comes back in two minutes.", ask="Why is 1/3 × 1/4 smaller than 1/3?", listen="You only take a part (one fourth) of the third.")),
S("vocab", kick="Word Power", title="Math words for today", text="Tap each card to flip it. Read the word, the meaning and the example out loud.", words=MW,
  notes=notes(do="He reads each card aloud, then covers it and says the meaning in his own words. He writes each word on the front of an index card.",
    say="Dividend and divisor are old friends from Lesson 2. Today either one can be a fraction. Quotient is still the answer.",
    ask="In 2 ÷ 1/6, which number is the divisor?", listen="1/6, the number you divide BY. 2 is the dividend.")),
S("learn", kick="Hands-on", title="Share a fraction: unit fraction ÷ whole number", text="<b>1/3</b> of a pan of apple cake is left. Silas shares it equally among <b>4</b> pickers. How much of the WHOLE pan does each picker get? The problem is <b>1/3 ÷ 4</b>.",
  visual=tape(3, 4, "pan"),
  steps=steps("<b>Fold it.</b> Fold a sheet of paper into 3 equal columns. Shade 1 column. That is the 1/3 of the pan that is left.",
    "<b>Share it.</b> Fold the paper the other way into 4 equal rows. The shaded third is now cut into 4 shares.",
    "<b>Count the whole pan.</b> Open the paper: 3 × 4 = 12 equal pieces. One share is <b>1/12</b> of the pan. <b>1/3 ÷ 4 = 1/12.</b>",
    "<b>The pattern:</b> keep the 1 on top and multiply the denominator by the whole number. 1/3 ÷ 4 = 1/(3 × 4) = 1/12.",
    "<b>Why it works:</b> sharing 4 ways is taking 1/4 of the amount, and 1/4 × 1/3 = 1/12. That was your warm-up!",
    "<b>Check with multiplication:</b> 4 shares should build the third again. 1/12 × 4 = 4/12 = 1/3. ✅"),
  tip="Sharing a unit fraction makes a SMALLER fraction. 1/12 is less than 1/3.",
  notes=notes(do="Hands-on: he folds the first sheet into 3 columns and shades one, then folds it into 4 rows, opens it and counts 12 pieces. He writes 1/3 ÷ 4 = 1/12 on the paper.",
    say="We did not cut the pickers. We cut the third. Smaller pieces mean a bigger denominator.",
    ask="If 5 pickers shared the third instead, what would each one get?", listen="1/15, because 3 × 5 = 15. If he says 5/3 or 4/3, go back to the folded paper: are the shares bigger or smaller than the third?")),
S("tap", kick="Your turn", title="Share it", text="Keep the 1 on top. Multiply the denominator. Then check.", items=[
  uw(5, 3, "Grandma Lucinda splits <b>1/5 of a bag</b> of walnuts equally into <b>3</b> bowls. What fraction of the whole bag is in each bowl? <b>1/5 ÷ 3 = ____</b>"),
  uw(4, 6),
  check_eq(6, 5, 2)],
  notes=notes(do="He draws a quick tape diagram for the first one before he types.", ask="How do you check 1/4 ÷ 6 = 1/24?", listen="1/24 × 6 = 6/24 = 1/4. Watch for 6/4 or 3/5 (multiplying the numerator instead of the denominator).")),
S("learn", kick="Learn", title="How many fit? Whole number ÷ unit fraction", text="Silas has <b>2 gallons</b> of cider. Each tasting cup holds <b>1/6 gallon</b>. How many cups can he fill? The problem is <b>2 ÷ 1/6</b>. This time nothing is shared. You count how many 1/6s fit in 2.",
  visual=numline(2, 6, " gal"),
  steps=steps("<b>One whole first.</b> 1 gallon holds 6 cups of 1/6 gallon.",
    "<b>Now all the wholes.</b> 2 gallons hold 2 × 6 = <b>12</b> cups. <b>2 ÷ 1/6 = 12.</b>",
    "<b>The pattern:</b> multiply the whole number by the denominator. 2 ÷ 1/6 = 2 × 6 = 12.",
    "<b>Check with multiplication:</b> 12 cups of 1/6 gallon should make 2 gallons. 12 × 1/6 = 12/6 = 2. ✅",
    "<b>Does it make sense?</b> The pieces are small, so many of them fit. The quotient is BIGGER than the 2 you started with."),
  tip="Counting small pieces gives a BIGGER number. Dividing does not always make things smaller!",
  notes=notes(do="Hands-on: he puts his finger on 0 on the ruler and counts 1/4-inch jumps up to 4 inches (16 jumps). He writes 4 ÷ 1/4 = 16 and the check, 16 × 1/4 = 4.",
    say="Each inch holds 4 fourths. 4 inches hold 4 × 4 = 16 fourths.", ask="How many 1/4-inch jumps would there be in 6 inches? Do it without counting.", listen="24, because 6 × 4 = 24. If he says 6/4 or 1 1/2, ask: are you counting big pieces or small pieces?")),
S("tap", kick="Your turn", title="How many fit?", text="How many pieces are in ONE whole? Then multiply.", items=[
  wu(7, 3, "The orchard fence is <b>7 miles</b> long. A post with a red flag stands at every <b>1/3 mile</b>, so the fence is split into 1/3-mile sections. How many sections are there? <b>7 ÷ 1/3 = ____</b>", "sections"),
  wu(9, 2),
  M("Which statement about <b>8 ÷ 1/3</b> is true?", "It equals 24, because each whole has 3 thirds.",
    [("It equals 2 2/3, because 8 ÷ 3 = 2 2/3.", "That divides by 3. The divisor is 1/3, a small piece, and 3 of them fit in every whole."),
     ("It equals 1/24, because 1 ÷ (8 × 3) = 1/24.", "That is 1/3 ÷ 8, a different problem. Here you START with 8 wholes."),
     ("It equals 8 1/3, because you add the 1/3.", "Division does not add. Count how many thirds fit in 8.")], 1,
    "Each whole has 3 thirds, and there are 8 wholes: 8 × 3 = <b>24</b>. Check: 24 × 1/3 = 24/3 = 8.")],
  notes=notes(do="He says “each whole has ___ pieces” out loud before each one.", ask="Why is 9 ÷ 1/2 bigger than 9?", listen="Halves are small. 2 of them fit in every whole, so 18 fit in 9.")),
S("learn", kick="Learn", title="Which kind of division is it?", text="All day long, Grandma Lucinda asks two kinds of questions. Both are division, but they go in opposite directions.",
  visual=BT("1/5 ÷ 4 = 1/20 · 4 ÷ 1/5 = 20", "same numbers, very different answers"),
  steps=steps("<b>“How much in each share?”</b> A fraction is shared by a whole number. Unit fraction ÷ whole number → a <b>smaller fraction</b>.",
    "<b>“How many fit?”</b> A whole amount is cut into pieces that are each a unit fraction. Whole number ÷ unit fraction → a <b>bigger whole number</b>.",
    "<b>Start with what you HAVE.</b> Story A: Silas has 1/5 of a crate of apples. He splits it equally into 4 baskets. He HAS 1/5, so 1/5 ÷ 4 = <b>1/20</b> of the crate in each basket.",
    "<b>Story B:</b> Silas has 4 crates. Each basket holds 1/5 of a crate. He HAS 4, so 4 ÷ 1/5 = <b>20</b> baskets.",
    "<b>Order matters.</b> The dividend (what you have) always goes first.",
    "<b>Back to the whiteboard:</b> 1/2 ÷ 4 = 1/8 of the pan for each picker. 4 ÷ 1/2 = 8 bags."),
  tip="Ask: what do I HAVE? That number goes first.",
  notes=notes(do="Point back to 1/2 ÷ 4 and 4 ÷ 1/2 on the whiteboard. He solves both and says which is sharing and which is counting.",
    say="Multiplication lets you switch the order. Division does not.", ask="In Story B, why is the answer not 1/20?", listen="He has 4 whole crates and counts small baskets, so the answer has to be bigger than 4.")),
S("sort", kick="Sort it", title="Share it, or how many fit?", text="Read each story. Tap it, then tap the kind of division. Do not solve yet.",
  buckets=["Share it: unit fraction ÷ whole number", "How many fit: whole number ÷ unit fraction"], items=[
  {"text": "1/4 of a pie is left. 2 friends split it equally.", "b": 0, "why": "You HAVE 1/4 and share it: 1/4 ÷ 2 = 1/8 of the pie each.", "hint": "What do you have: a fraction or a whole number?"},
  {"text": "5 pounds of apple chips go into 1/3-pound bags.", "b": 1, "why": "You HAVE 5 pounds and count bags: 5 ÷ 1/3 = 15 bags.", "hint": "Are you sharing, or counting bags?"},
  {"text": "1/2 gallon of cider is poured equally into 8 cups.", "b": 0, "why": "You HAVE 1/2 gallon and share it: 1/2 ÷ 8 = 1/16 gallon in each cup.", "hint": "The amount you have is a fraction."},
  {"text": "A 3-mile trail has a bench every 1/2 mile.", "b": 1, "why": "You HAVE 3 miles and count sections: 3 ÷ 1/2 = 6 sections.", "hint": "How many half-miles fit in 3 miles?"},
  {"text": "6 yards of ribbon are cut into bows that each use 1/4 yard.", "b": 1, "why": "You HAVE 6 yards and count bows: 6 ÷ 1/4 = 24 bows.", "hint": "You are counting bows."},
  {"text": "1/4 of an hour is split equally between 2 small jobs.", "b": 0, "why": "You HAVE 1/4 hour and share it: 1/4 ÷ 2 = 1/8 hour for each job.", "hint": "The time you have is a fraction of an hour."}],
  done="Share a fraction → a smaller fraction. Count how many fit → a bigger whole number.",
  notes=notes(do="He says the division equation out loud before each tap (for example, “1/4 ÷ 2”). After the sort he solves two of them on paper.", ask="How can you tell the kind before you solve?", listen="Look at what you HAVE. A fraction that gets shared, or wholes that get cut into small pieces.")),
S("learn", kick="Learn", title="Two steps: divide, then keep going", text="Real orchard problems rarely stop after one step. Use the same four steps every time: <b>Kind, Divide, Keep going, Check.</b>",
  visual=BT("1/4 lb ÷ 2 = 1/8 lb = 2 oz", "divide, then convert (Lesson 9: 1 pound = 16 ounces)"),
  steps=steps("<b>1. Kind.</b> Is it “how much in each share?” or “how many fit?”",
    "<b>2. Divide.</b> Grandma Lucinda splits 1/4 pound of cinnamon equally into 2 jars: 1/4 ÷ 2 = 1/8 pound in each jar.",
    "<b>3. Keep going.</b> The question asks for OUNCES. 1 pound = 16 ounces, and 16 ÷ 8 = <b>2 ounces</b> in each jar.",
    "<b>4. Check.</b> 2 jars × 2 ounces = 4 ounces, and 4 ounces is 1/4 pound. ✅",
    "<b>Divide, then subtract:</b> Mr. Barrera packs 5 pounds of chips into 1/3-pound bags: 5 ÷ 1/3 = 15 bags. He sells 6: 15 − 6 = <b>9 bags</b> left.",
    "<b>Divide, then count pieces:</b> Ms. Dunbar cuts 1/3 of a pan of apple crisp into 9 squares: 1/3 ÷ 9 = 1/27 of the pan each. She sells 3 squares: 3/27 = <b>1/9</b> of the pan."),
  tip="Read the question again after you divide. Does it want a different unit, what is left, or a few of the pieces?",
  notes=notes(do="He writes K, D, K, C down the side of his paper and fills in each step for the cinnamon problem.",
    say="Pathways calls these two-step problems. The first step is always today’s division. The second step is something you already know.",
    ask="What is 1/6 of an hour in minutes?", listen="10 minutes, because 60 ÷ 6 = 10. Lesson 9 facts: 16 ounces in a pound, 60 minutes in an hour, 12 inches in a foot.")),
S("tap", kick="Your turn", title="Two-step orchard jobs", text="Write K, D, K, C on your paper. Paper first, then type.", items=[
  conv2(2, 6, 60, "minutes", "Silas has <b>1/2 hour</b> to wash <b>6</b> apple bins. He spends the same time on each bin. How many MINUTES does each bin get?"),
  sub2(3, 6, 7, "Grandma Lucinda fills <b>1/6-gallon</b> jars with <b>3 gallons</b> of apple butter. Then she gives <b>7 jars</b> to the school bake sale. How many jars does she have left?", "jars"),
  pieces(2, 8, 4, "Ms. Dunbar has <b>1/2 of an apple cake</b> left. She cuts it into <b>8 equal pieces</b>. Silas buys <b>4</b> of the pieces. What fraction of the WHOLE cake does he buy? Type it in simplest form.", "cake")],
  notes=notes(do="Hands off. He writes both steps for each one.", ask="For the apple bins, what did you get before you changed to minutes?", listen="1/12 hour. Then 60 ÷ 12 = 5 minutes. Watch for answers that stop after step 1 (18 jars, 1/16 of the cake).")),
S("tap", kick="Find the mistake", title="Be the checker", text="Each one has a mistake. Find it.", items=[
  M("Tessa says <b>5 ÷ 1/2 = 2 1/2</b>, because “dividing always makes a number smaller.” What went wrong?", "She divided by 2. Two halves fit in each whole, so 5 ÷ 1/2 = 10.",
    [("Nothing. 5 ÷ 1/2 = 2 1/2.", "2 1/2 is 5 ÷ 2. Count halves: there are 2 in every whole, so 10 in 5 wholes."),
     ("She should get 1/10, because 1 ÷ (5 × 2) = 1/10.", "1/10 is 1/2 ÷ 5. Here you start with 5 wholes and count halves."),
     ("She should get 5 1/2, because you add the 1/2.", "Division does not add. Count how many halves fit in 5.")], 2,
    "5 ÷ 1/2 asks how many halves fit in 5. Each whole has 2 halves: 5 × 2 = <b>10</b>. Dividing by a unit fraction makes a BIGGER number."),
  M("Omar says <b>1/6 ÷ 2 = 1/3</b>, because 6 ÷ 2 = 3. What should he do?", "Multiply the denominator: half of a sixth is 1/12.",
    [("Nothing. 1/6 ÷ 2 = 1/3.", "1/3 is BIGGER than 1/6. Sharing a sixth must give a smaller piece."),
     ("Multiply the numerator: 1/6 ÷ 2 = 2/6.", "2/6 is bigger than 1/6. A share cannot be bigger than what you started with."),
     ("Flip it: 1/6 ÷ 2 = 12.", "12 is 2 ÷ 1/6. Here you start with 1/6 and share it.")], 0,
    "Cutting a sixth into 2 shares makes twelfths: 6 × 2 = 12, so 1/6 ÷ 2 = <b>1/12</b>. Check: 1/12 × 2 = 2/12 = 1/6. His 1/3 is bigger than 1/6, so it cannot be a share."),
  M("Lena checks <b>1/4 ÷ 5 = 1/20</b> by writing 1/20 × 4 = 1/5. What should she fix?", "Multiply the quotient by the divisor: 1/20 × 5 = 5/20 = 1/4.",
    [("Nothing. Her check is correct.", "A check has to give back the DIVIDEND, 1/4. Hers gives 1/5."),
     ("Check with addition: 1/20 + 5 = 1/4.", "Division is checked with multiplication, its inverse operation."),
     ("1/4 ÷ 5 is really 5/4, so the answer is wrong.", "5/4 is more than a whole pan. A share of 1/4 must be smaller than 1/4.")], 3,
    "To check a division, multiply the quotient by the divisor and look for the dividend: 1/20 × <b>5</b> = 5/20 = <b>1/4</b>. ✅")],
  notes=notes(do="He says which step went wrong and proves each one with a quick sketch or a check.",
    say="These are the three big mistakes: thinking division always makes things smaller, dividing the denominator, and checking with the wrong number.",
    ask="How does the size of the answer warn you about Omar’s mistake?", listen="A share of 1/6 has to be smaller than 1/6. 1/3 is bigger.")),
S("tap", kick="Exit ticket", title="Math check", text="On your own. Paper first, then type.", items=[
  uw(8, 3, lead="Type the quotient: "),
  sub2(6, 5, 12, "Mr. Barrera packs <b>6 pounds</b> of dried apple slices into <b>1/5-pound</b> bags. He sells <b>12 bags</b> at the morning market. How many bags are left?", "bags")],
  notes=notes(do="Hands off. Note his first answers. Then switch to reading (10:05).", listen="1/24 and 18. Both right on the first try means he is ready for Pathways Week 16 Math (Saturday on his task list). Watch for 3/8, 8/3 or 30 (stopped after step 1).")),
S("vocab", kick="Word Power", title="Reading words for today", text="Tap each card. Read the word, the meaning and the example out loud.", words=RW,
  notes=notes(do="He reads each card aloud and covers it. He writes each word on the front of an index card.",
    say="Now we switch to words. In Norman, Oklahoma, Wyatt and Noor help Ms. Nwosu, a retired weather scientist, run a weather station. She says weather words are puzzles.",
    ask="Affix is a new word. What two kinds of affixes are there?", listen="Prefixes (front) and suffixes (end).")),
S("learn", kick="Hands-on", title="Words are built from parts", text="Many English words are built from Greek and Latin parts. Know the parts, and you can work out the whole word.",
  visual=BT("trans + port + able", "across + carry + can be = can be carried from place to place"),
  steps=steps("<b>Root = the main meaning.</b> <b>port</b> = carry · <b>vis</b> = see · <b>aud</b> = hear · <b>dict</b> = say · <b>spect</b> = look · <b>rupt</b> = break.",
    "<b>More roots (Greek):</b> <b>therm</b> = heat · <b>meter</b> = measure · <b>graph</b> = write or record · <b>tele</b> = far · <b>hydro</b> = water · <b>bio</b> = life · <b>geo</b> = earth.",
    "<b>Prefixes (front):</b> un-, dis-, in- = not · pre- = before · re- = again · mis- = wrongly · trans- = across.",
    "<b>Suffixes (end):</b> -able, -ible = can be · -less = without · -ful = full of · -or, -ist = person who · -ology = the study of.",
    "<b>Put them together:</b> tele + graph = a tool that sends writing far away. in + vis + ible = cannot be seen.",
    "<b>Careful!</b> in- can also mean “into,” as in <i>inspect</i> (look into). And in <i>inch</i> or <i>inside</i>, the letters i-n are not the prefix “not” at all."),
  tip="Cover the prefix and the suffix. What root is left? What does it mean?",
  notes=notes(do="Hands-on: lay out the 20 word-part cards. He builds at least six real words (transport, portable, visible, invisible, audible, predict, inspect, inspector, report, export) and says what each one means from its parts.",
    say="You do not have to know the word. You have to know the parts.", ask="Build a word that means “cannot be heard.”", listen="in + aud + ible = inaudible. If he builds a non-word (unport), ask what the parts would mean and whether he has ever seen it.")),
S("tap", kick="Your turn", title="Take it apart", text="Find the root. Then use the affixes.", items=[
  F("<i>Audience</i>, <i>audio</i> and <i>audible</i> share the Latin root <b>aud</b>. Aud means to ____.", ["hear", "listen", "hear sound"], "<b>Aud</b> means <b>hear</b>. An audience hears a show, and an audible sound can be heard.", "What do an audience and an audio book have in common?", "It is something you do with your ears."),
  F("<i>Telescope</i>, <i>telephone</i> and <i>television</i> share the Greek root <b>tele</b>. Tele means ____.", ["far", "far away", "distant", "far off"], "<b>Tele</b> means <b>far</b>. A telescope lets you look at things far away.", "A telescope helps you see things that are not close.", "It is the opposite of near."),
  parts_q("invisible", "in- (not) + vis (see) + -ible (can be): it cannot be seen.",
    [("in- (into) + vis (see) + -ible: it lets you see into something.", "Here in- means not. Something invisible cannot be seen at all."),
     ("in- (not) + vis (hear) + -ible (can be): it cannot be heard.", "Vis means see. The root for hear is aud."),
     ("invis (hidden) + -ible (without): it has nothing to hide.", "The root is vis, and -ible means can be. Without is -less.")], 1)],
  notes=notes(do="He points to the matching cards as he answers.", ask="What would a thermometer measure? How do you know?", listen="Heat: therm = heat, meter = measure.")),
S("learn", kick="Learn", title="Five kinds of context clues", text="When word parts are not enough, look around the word. The words and sentences near it are its <b>context</b>.",
  visual=BT("definition · synonym · antonym · example · inference", "five kinds of clues"),
  steps=steps("<b>Definition:</b> the writer tells you the meaning, often after a comma. “A <b>barometer</b>, a tool that measures air pressure, hung on the wall.”",
    "<b>Synonym:</b> a word that means the same, often after <i>or</i>. “The wind was <b>fierce</b>, or very strong.”",
    "<b>Antonym:</b> a word that means the opposite, often near <i>but</i> or <i>usually</i>. “The creek is usually <b>shallow</b>, but after the storm it was deep.”",
    "<b>Example:</b> examples show what the word means, often after <i>such as</i>. “Noor packed <b>gear</b>, such as boots, a raincoat and a flashlight.”",
    "<b>Inference:</b> you work it out from what happens. “The trail was so <b>slick</b> that Wyatt fell twice.”"),
  tip="Ask: does the sentence tell me, say it again, say the opposite, show examples, or make me figure it out?",
  notes=notes(do="Write the five kinds on the whiteboard. He gives the signal word for each (a comma, or, but, such as).",
    say="Antonym clues trick people. The clue word means the OPPOSITE of the new word.", ask="In the creek sentence, what does shallow mean? Which word helped?", listen="Not deep. The clue is the antonym deep, after but.")),
S("tap", kick="Read", title="The Hail Report", text="Read the report out loud. Find each hard word and the clue that explains it.", visual=P(HAIL), items=[
  F("Sentence 2 has an antonym clue. Type ONE word from sentence 2 that means the OPPOSITE of <b>turbulent</b>: ____", ["calm"], "“The morning had been <b>calm</b>, but by noon the wind was turbulent.” But signals an opposite, so turbulent means wild and rough.", "Look for the word before but. It tells what the morning was like.", "It has 4 letters."),
  M("What KIND of clue helps you with <b>debris</b> in sentence 5, and what does debris mean?", "An example clue; scattered broken pieces.",
    [("A definition clue; a kind of weather tool.", "The sentence does not define debris. It lists things: branches, shingles and a sign."),
     ("An antonym clue; a clean, empty field.", "There is no opposite here. The list after such as shows what debris is."),
     ("An example clue; hail that has not melted.", "It IS an example clue, but the examples are branches, shingles and a sign, not ice.")], 0,
    "“Such as broken branches, roof shingles and a bent sign” gives examples. <b>Debris</b> is scattered broken pieces left behind."),
  F("Use the root. In sentence 3, thunder was <b>audible</b>. That means the thunder could be ____.", ["heard", "hear", "heard by them"], "<b>Aud</b> = hear and <b>-ible</b> = can be. Audible thunder can be <b>heard</b>.", "Aud is the root. What does aud mean?", "Noor counted the seconds because she could ____ it.")],
  notes=notes(do="He reads aloud and points to each hard word and its clue (or highlights them on a printed copy): portable (definition after the comma), turbulent (antonym: calm), hail (definition after the colon), debris (examples), document (inference: Noor wrote it in the log).",
    ask="What does document mean in sentence 6? What kind of clue did you use?", listen="To write down or record. An inference clue: Noor wrote the time and size in the log.")),
S("learn", kick="Learn", title="Build it, then spell it", text="Adding word parts can change the spelling. Five rules keep you right.",
  visual=BT("in- → im- · il- · ir-", "im- before b, m, p · il- before l · ir- before r"),
  steps=steps("<b>The prefix in- (not) changes to fit.</b> im- before b, m or p: <b>impolite</b>, <b>immature</b>. il- before l: <b>illegal</b>. ir- before r: <b>irregular</b>. Before other letters it stays in-: <b>incorrect</b>.",
    "<b>A prefix never changes the base word.</b> un + natural = <b>unnatural</b>. mis + step = <b>misstep</b>. Keep both letters.",
    "<b>Drop a silent e before a vowel suffix.</b> move + able = <b>movable</b>. adore + able = <b>adorable</b>.",
    "<b>Keep the silent e before a consonant suffix.</b> care + less = <b>careless</b>. move + ment = <b>movement</b>.",
    "<b>Change y to i after a consonant.</b> plenty + ful = <b>plentiful</b>. easy + ly = <b>easily</b>.",
    "<b>-able or -ible?</b> Mostly -able after a whole word (wash<b>able</b>) and -ible after a root that cannot stand alone (vis<b>ible</b>, aud<b>ible</b>)."),
  tip="Say the base word. Add the part. Then check the five rules.",
  notes=notes(do="He writes three on the whiteboard: not + possible, un + natural, plenty + ful. He circles the letter that changed (or the double letter that stayed).",
    say="Pathways Week 16 Reading counts spelling on the words you build.", ask="Why does unnatural have two n’s?", listen="un- ends in n and natural starts with n. A prefix never changes the base word, so both stay.")),
S("tap", kick="Exit ticket", title="Words from memory", text="No word list. Type the answer. Spelling counts.", items=[
  F("The main part of a word, the part that carries its meaning, is the ____.", ["root", "root word", "the root"], "It is the <b>root</b>.", "A plant grows from it, and so does a word.", "It starts with r-o."),
  F("A hint about a new word that you find in the sentences around it is a context ____.", ["clue", "clues"], "It is a context <b>clue</b>.", "A detective looks for these.", "It starts with c-l."),
  F("Add the prefix that means “not” to <b>mobile</b>. Type the whole new word: ____", ["immobile"], "In- changes to im- before m, and the base word does not change: <b>immobile</b> (two m’s). It means not able to move.", "Mobile starts with m. Which spelling of in- goes before m? Keep both m’s.", "im + mobile."),
  F("Add the suffix: <b>plenty + ful = ____</b>", ["plentiful"], "Change y to i after a consonant: <b>plentiful</b>. (And -ful has only one l.)", "Plenty ends in a consonant + y. What happens to the y?", "The y becomes i.")],
  notes=notes(do="No peeking at the vocab slides or the cards. A missed word is said three times, spelled out loud, then typed again.", listen="Spelling counts on Pathways: i-m-m-o-b-i-l-e, p-l-e-n-t-i-f-u-l.")),
S("learn", kick="Wrap-up", title="Two big skills", text="You divided with unit fractions two ways, and you took words apart like a detective.",
  steps=steps("<b>Share it:</b> unit fraction ÷ whole number. Multiply the denominator. The answer is a smaller fraction.",
    "<b>How many fit:</b> whole number ÷ unit fraction. Multiply by the denominator. The answer is a bigger whole number.",
    "<b>Two steps:</b> Kind, Divide, Keep going, Check.",
    "<b>Words:</b> prefix + root + suffix. When the parts are not enough, use a context clue."),
  tip="Before you type: what did I HAVE? Is my answer the right size?",
  notes=notes(do="Open the course page together and read this week’s task list, one day at a time.",
    say="Tonight: the after-class lesson and Show What You Know. Thursday: Pathways Week 16 Reading. Friday: Practice, Packet page 1 and your index cards. Saturday: Pathways Week 16 Math. Sunday: Packet page 2. Monday is your retake day, and Tuesday is the Practice set again.",
    ask="Without looking: what is 1/3 ÷ 4, and what is 4 ÷ 1/3?", listen="1/12 and 12. One is a share, one is a count.")),
]

# =============== AFTER-CLASS LESSON ===============
def check_sets():
    s1 = [uw(3, 8, lead="Type the quotient: "),
      wu(9, 4, "Ms. Dunbar has <b>9 cups</b> of oats. Each batch of granola uses <b>1/4 cup</b>. How many batches can she make?", "batches"),
      M("Which equation matches this story? “Silas has <b>1/8 of a bag</b> of plant food. He splits it equally between <b>2</b> young trees. How much of the bag does each tree get?”", "1/8 ÷ 2 = 1/16",
        [("2 ÷ 1/8 = 16", "That starts with 2 whole bags. Silas HAS 1/8 of a bag, so 1/8 goes first."), ("1/8 × 2 = 1/4", "Multiplying makes more plant food. He is sharing it, so each tree gets less than 1/8."), ("8 ÷ 2 = 4", "The story is about 1/8 of a bag, not 8 bags.")], 2,
        "He HAS 1/8 and shares it 2 ways: <b>1/8 ÷ 2 = 1/16</b> of the bag for each tree."),
      miss_divisor(3, 9),
      conv2(2, 10, 60, "minutes", "Grandma Lucinda has <b>1/2 hour</b> to judge <b>10</b> jars of jam. Each jar gets the same time. How many MINUTES does each jar get?"),
      sub2(7, 4, 9, "Mr. Barrera packs <b>7 pounds</b> of pecans into <b>1/4-pound</b> bags. He sells <b>9 bags</b> before lunch. How many bags are left?", "bags"),
      M("In The Wind Sock, what does <b>blustery</b> most likely mean, and what kind of clue tells you?", "Very windy; an antonym clue with “still.”",
        [("Very windy; a definition clue after a comma.", "The meaning is right, but sentence 2 does not define blustery. The clue is the opposite word still, before but."), ("Quiet and calm; a synonym clue with “still.”", "But signals an opposite. Blustery is the opposite of still."), ("Cold and icy; an example clue.", "Nothing in the log is about cold or ice. The hat and the gate show wind.")], 0,
        "“The air was <b>still</b>, but by lunch it was blustery.” But signals an opposite, so blustery means <b>very windy</b>.", P(SOCK)),
      F("In The Wind Sock, sentence 1 tells what a wind sock is right after a comma. That kind of context clue is a ____ clue.", ["definition", "definition clue"], "The writer tells the meaning: “a cloth tube that shows which way the wind blows.” That is a <b>definition</b> clue.", "The writer tells you exactly what the word means.", "It starts with d-e-f.", visual=P(SOCK)),
      parts_q("transport", "trans- (across) + port (carry): to carry something from one place to another.",
        [("trans- (not) + port (carry): something too heavy to carry.", "Trans- means across. The prefixes for not are un-, dis- and in-."), ("trans- (across) + port (see): to look across a room.", "Port means carry. The root for see is vis."), ("tran (fast) + sport (game): a fast game.", "The parts are trans- and port. Sport is not a root here.")], 3),
      F("Add the prefix that means “not” to <b>polite</b>. Type the whole new word: ____", ["impolite"], "In- changes to im- before p: <b>impolite</b>.", "Polite starts with p. Which spelling of in- goes before b, m or p?", "im + polite.")]
    s2 = [uw(5, 6, lead="Find the quotient: "),
      wu(7, 6, "The cider team has <b>7 gallons</b> of cider. Each sample bottle holds <b>1/6 gallon</b>. How many bottles can they fill?", "bottles"),
      M("Which equation matches this story? “Grandma Lucinda has <b>10 feet</b> of twine. She cuts it into pieces that are each <b>1/4 foot</b> long. How many pieces does she get?”", "10 ÷ 1/4 = 40",
        [("1/4 ÷ 10 = 1/40", "That starts with 1/4 foot. She HAS 10 feet, so 10 goes first."), ("10 × 1/4 = 2 1/2", "That finds 1/4 OF 10 feet. She is counting how many pieces fit."), ("10 ÷ 4 = 2 1/2", "The pieces are 1/4 foot long, not 4 feet long.")], 1,
        "She HAS 10 feet and counts 1/4-foot pieces: <b>10 ÷ 1/4 = 40</b> pieces."),
      miss_dividend(3, 8),
      conv2(8, 2, 16, "ounces", "Ms. Dunbar splits <b>1/8 pound</b> of nutmeg equally into <b>2</b> spice tins. How many OUNCES go in each tin? (1 pound = 16 ounces)"),
      sub2(9, 2, 7, "Grandma Lucinda fills <b>1/2-quart</b> jars with <b>9 quarts</b> of applesauce. She gives <b>7 jars</b> to neighbors. How many jars does she have left?", "jars"),
      M("In The Dry Week, what does <b>wilt</b> most likely mean, and what kind of clue tells you?", "To droop; an example clue (leaves drooped, vines hung limp).",
        [("To grow tall; an example clue.", "The examples show plants drooping and bending down, not growing."), ("To droop; a definition clue after the word or.", "The meaning is right, but the clue is the list of examples after the colon."), ("To turn green; an antonym clue.", "There is no opposite word here, and nothing turns green.")], 2,
        "After the colon come examples: leaves drooped, vines hung limp, sunflowers bent. To <b>wilt</b> is to droop.", P(DRY)),
      F("In The Dry Week, sentence 2 has an antonym clue. Type ONE word from sentence 2 that means the OPPOSITE of <b>depleted</b>: ____", ["full"], "“Usually <b>full</b>, was now depleted.” Usually and now signal an opposite, so depleted means used up or empty.", "Look for the word after usually.", "It has 4 letters.", visual=P(DRY)),
      parts_q("telegraph", "tele (far) + graph (write): a tool that sends written messages far away.",
        [("tele (far) + graph (see): a tool for seeing far away.", "Graph means write or record. A tool for seeing far away is a telescope."), ("tele (heat) + graph (write): a tool that records heat.", "Tele means far. The root for heat is therm."), ("tele (far) + graph (carry): a truck that carries things far.", "Graph means write. The root for carry is port.")], 0),
      F("Add the prefix that means “not” to <b>mature</b>. Type the whole new word: ____", ["immature"], "In- changes to im- before m, and the base word does not change: <b>immature</b> (two m’s).", "Mature starts with m. Which spelling of in- goes before b, m or p? Keep both m’s.", "im + mature.")]
    s3 = [uw(4, 7, lead="Divide: "),
      wu(8, 5, "A farm road is <b>8 miles</b> long. A mile marker stands at every <b>1/5 mile</b>, so the road is split into 1/5-mile sections. How many sections are there?", "sections"),
      M("Which statement about <b>1/5 ÷ 5</b> is true?", "It equals 1/25, because each fifth is cut into 5 smaller pieces.",
        [("It equals 1, because 5 fifths make 1 whole.", "That is 5 × 1/5. Here 1/5 is SHARED 5 ways."), ("It equals 25, because 5 × 5 = 25.", "25 is 5 ÷ 1/5. A share of 1/5 must be smaller than 1/5."), ("It equals 1/10, because 5 + 5 = 10.", "Multiply the denominator by 5. Do not add.")], 3,
        "Sharing 1/5 five ways multiplies the denominator: 5 × 5 = 25. <b>1/5 ÷ 5 = 1/25</b>."),
      miss_divisor(6, 8),
      conv2(3, 5, 60, "minutes", "Silas has <b>1/3 hour</b> to feed <b>5</b> goats. Each goat gets the same amount of time. How many MINUTES does each goat get?"),
      sub2(6, 3, 5, "The cider team pours <b>6 gallons</b> of cider into <b>1/3-gallon</b> bottles. They set <b>5 bottles</b> aside for tasting. How many bottles are left to sell?", "bottles"),
      M("In The Ice Storm, what does <b>treacherous</b> most likely mean, and what kind of clue tells you?", "Dangerous; an inference clue (a man slipped and a truck slid).",
        [("Dangerous; a definition clue after a comma.", "The meaning is right, but the log never defines the word. You infer it from what happens in sentence 2."), ("Shiny and pretty; an example clue.", "Slipping and sliding into a ditch show danger, not beauty."), ("Safe to walk on; an antonym clue.", "Nothing in the log is the opposite of treacherous. People and trucks are slipping.")], 1,
        "Mr. Harjo slipped twice and a truck slid into a ditch. You can infer that <b>treacherous</b> means dangerous.", P(ICE)),
      F("In The Ice Storm, sentence 3 has an antonym clue. Type ONE word from sentence 3 that means the OPPOSITE of <b>taut</b>: ____", ["slack"], "“Normally <b>slack</b>, were pulled taut.” Normally signals a change, so taut means pulled tight.", "Look for the word after normally.", "It has 5 letters.", visual=P(ICE)),
      parts_q("spectator", "spect (look) + -or (person who): a person who watches something.",
        [("spect (say) + -or (person who): a person who gives a speech.", "Spect means look. The root for say is dict."), ("spect (look) + -or (can be): something that can be seen.", "-or means a person who. Can be is -able or -ible."), ("spec (small) + tator (potato): a small snack.", "The parts are spect and -or.")], 2),
      F("Add the prefix that means “not” to <b>perfect</b>. Type the whole new word: ____", ["imperfect"], "In- changes to im- before p: <b>imperfect</b>.", "Perfect starts with p. Which spelling of in- goes before b, m or p?", "im + perfect.")]
    return [s1, s2, s3]

slides = [
S("hello", title="Apple Harvest in the Blue Ridge: On Your Own", text="In class you shared unit fractions, counted how many unit fractions fit, solved two-step orchard jobs and took words apart. Now you do it on your own. Keep paper and a pencil next to you. Sketch a tape diagram or a number line when you are not sure.", visual=EM("🍎🥧📏🔎")),
S("talk", kick="Say it", title="Explain it out loud", text="Say these to a grown-up, or say them out loud to yourself.",
  prompts=["Why is 1/3 ÷ 4 smaller than 1/3, but 4 ÷ 1/3 bigger than 4?", "How do you check 1/3 ÷ 4 = 1/12 with multiplication?", "What are the four steps for a two-step problem?", "What do the parts of the word <i>invisible</i> mean?"],
  starters=["1/3 ÷ 4 is a share, so … but 4 ÷ 1/3 counts …", "I multiply the quotient by … and I should get …", "Kind, then …", "in- means … vis means … -ible means …"]),
S("vocab", kick="Word Power", title="Review your words", text="Say the meaning out loud first. Then flip the card to check yourself.", words=MW + RW),
S("learn", kick="Remember", title="Share it, or how many fit?", text="Ask first: what do I HAVE?", visual=BT("1/6 ÷ 3 = 1/18 · 3 ÷ 1/6 = 18", "a share is smaller · a count is bigger"),
  steps=steps("<b>Share it.</b> 1/6 of a pan, 3 people: keep the 1 on top, multiply the denominator. 6 × 3 = 18, so <b>1/6 ÷ 3 = 1/18</b>.",
    "<b>How many fit.</b> 3 pounds, 1/6-pound bags: each pound holds 6 bags. 3 × 6 = 18, so <b>3 ÷ 1/6 = 18</b>.",
    "<b>Check with multiplication.</b> Quotient × divisor = dividend. 1/18 × 3 = 3/18 = 1/6. 18 × 1/6 = 18/6 = 3.",
    "<b>Two steps:</b> Kind, Divide, Keep going (a new unit, what is left, or a few pieces), Check."),
  tip="1 pound = 16 ounces · 1 hour = 60 minutes · 1 foot = 12 inches."),
S("tap", kick="Try it", title="Share it", text="Keep the 1 on top. Multiply the denominator.", items=[
  uw(2, 9),
  uw(6, 5, "Ms. Dunbar has <b>1/6 of a pan</b> of apple bars left. She cuts it into <b>5</b> equal bars. What fraction of the WHOLE pan is each bar?"),
  check_eq(7, 2, 1, "Pick the multiplication equation that is true AND checks that")]),
S("tap", kick="Try it", title="How many fit?", text="How many pieces are in ONE whole? Then multiply.", items=[
  wu(5, 8),
  wu(10, 3, "Grandma Lucinda has <b>10 yards</b> of ribbon. Each gift basket gets <b>1/3 yard</b>. How many baskets can she tie?", "baskets"),
  M("Which statement about <b>9 ÷ 1/5</b> is true?", "It equals 45, because each whole has 5 fifths.",
    [("It equals 1 4/5, because 9 ÷ 5 = 1 4/5.", "That divides by 5. The divisor is 1/5, and 5 of them fit in every whole."), ("It equals 1/45, because 1 ÷ (9 × 5) = 1/45.", "That is 1/5 ÷ 9. Here you START with 9 wholes."), ("It equals 14, because 9 + 5 = 14.", "Division does not add. Count the fifths: 5 in every whole.")], 3,
    "Each whole has 5 fifths, and there are 9 wholes: 9 × 5 = <b>45</b>.")]),
S("tap", kick="Try it", title="Which kind? And what is missing?", text="The amount you HAVE goes first.", items=[
  M("Which equation matches this story? “Silas has <b>2 gallons</b> of cider. Each paper cup holds <b>1/8 gallon</b>. How many cups can he fill?”", "2 ÷ 1/8 = 16",
    [("1/8 ÷ 2 = 1/16", "That starts with 1/8 gallon. Silas HAS 2 gallons, so 2 goes first."), ("2 × 1/8 = 1/4", "That finds 1/8 OF 2 gallons. He is counting how many cups fit."), ("8 ÷ 2 = 4", "The cups hold 1/8 gallon, not 8 gallons.")], 0,
    "He HAS 2 gallons and counts 1/8-gallon cups: <b>2 ÷ 1/8 = 16</b> cups."),
  miss_divisor(4, 9),
  miss_dividend(7, 5)]),
S("tap", kick="Try it", title="Two-step jobs", text="Kind, Divide, Keep going, Check.", items=[
  conv2(3, 4, 12, "inches", "Silas cuts <b>1/3 foot</b> of wire into <b>4</b> equal pieces to tie up a young tree. How many INCHES long is each piece? (1 foot = 12 inches)"),
  sub2(4, 6, 10, "Ms. Dunbar scoops <b>4 pounds</b> of pie dough into balls that each weigh <b>1/6 pound</b>. She uses <b>10 balls</b> this morning. How many balls are left?", "balls"),
  pieces(4, 6, 3, "Ms. Dunbar has <b>1/4 of an apple pie</b> left. She cuts it into <b>6 equal slices</b>. Silas and his cousins eat <b>3</b> of the slices. What fraction of the WHOLE pie do they eat? Type it in simplest form.", "pie")]),
S("tap", kick="Read", title="The Fog Morning", text="Read the log. Then answer.", visual=P(FOG), items=[
  M("What KIND of clue helps you with <b>saturated</b> in sentence 5, and what does saturated mean?", "A synonym clue after “or”; completely full of water.",
    [("An antonym clue; completely dry.", "Or does not signal an opposite. It says the same thing again in other words."), ("An example clue; a kind of weather tool.", "The hygrometer is the tool. Saturated describes the air."), ("A synonym clue after “or”; cold and windy.", "It IS a synonym clue, but the words after or say full of water.")], 2,
    "“Saturated, <b>or completely full of water</b>.” The word or gives the same meaning again: a synonym clue."),
  F("Sentence 4 has an antonym clue. Type ONE word from sentence 4 that means the OPPOSITE of <b>silent</b>: ____", ["noisy"], "“Most mornings the station is <b>noisy</b> … but today it was silent.” But signals an opposite.", "Look before the word but. What is the station like on most mornings?", "It has 5 letters."),
  M("In sentence 6, the fog began to <b>dissipate</b>. Use the sentences after it. Dissipate most likely means:", "to fade away",
    [("to get thicker", "The gate and the mailbox APPEARED, so the fog was going away."), ("to turn into rain", "Nothing says it rained. Things slowly came into view."), ("to move down the street", "The whole street became clear. The fog did not just move.")], 1,
    "First the gate appeared, then the mailbox, then the whole street was clear. The fog was <b>fading away</b>. That is an inference clue.")]),
S("tap", kick="Try it", title="Word parts and spelling", text="Find the root. Then check the spelling rules.", items=[
  parts_q("interrupt", "inter- (between) + rupt (break): to break in between someone’s words.",
    [("inter- (not) + rupt (break): something that cannot break.", "Inter- means between. The prefixes for not are un-, dis- and in-."), ("inter- (between) + rupt (carry): to carry between two places.", "Rupt means break. The root for carry is port."), ("in- (not) + terrupt (talk): not talking.", "The parts are inter- and rupt.")], 0),
  F("The root <b>dict</b> in <i>predict</i>, <i>dictionary</i> and <i>dictate</i> means to ____.", ["say", "speak", "tell", "talk"], "<b>Dict</b> means <b>say</b>. To predict is to say before it happens.", "Pre- means before. To predict is to ____ what will happen before it does.", "It has 3 letters."),
  F("Add the suffix. Remember the silent e rule: <b>move + able = ____</b>", ["movable"], "Drop the silent e before a suffix that starts with a vowel: <b>movable</b>.", "-able starts with a vowel. What happens to the silent e in move?", "Drop the e."),
  F("Add the prefix. Remember the base word rule: <b>un + natural = ____</b>", ["unnatural"], "A prefix never changes the base word, so both n’s stay: <b>unnatural</b>.", "Does a prefix ever change the base word? Keep every letter of natural.", "Two n’s.")]),
S("tap", kick="Word Power", title="Use your words", text="Type the word from memory.", items=[
  F("In <b>1/4 ÷ 3</b>, the number 1/4 is the amount you start with. It is called the ____.", ["dividend", "the dividend"], "The amount you start with and divide is the <b>dividend</b>.", "It is not the number you divide BY. It is what you have.", "It starts with d-i-v-i-d."),
  F("In <b>5 ÷ 1/3</b>, the number 1/3 is the number you divide by. It is called the ____.", ["divisor", "the divisor"], "The number you divide by is the <b>divisor</b>.", "It tells the size of each piece.", "It ends in -or."),
  F("In <i>rebuild</i>, <i>re-</i> is added to the front of the word. A word part added to the front is a ____.", ["prefix", "a prefix"], "A part added to the front is a <b>prefix</b>. (Pre- means before!)", "It comes BEFORE the base word.", "It starts with p-r-e."),
  F("<i>Hot</i> and <i>cold</i> mean the opposite of each other. Each word is an ____ of the other.", ["antonym", "antonyms"], "A word that means the opposite is an <b>antonym</b>.", "It is the opposite of a synonym.", "It starts with a-n-t.")]),
S("recall", kick="Remember", title="Lessons 7, 8 and 9", text="Keep these skills sharp.", items=[
  F("Lesson 8: <b>3/4 × 2/5 = ____</b> Type it in simplest form.", ["3/10"], "3 × 2 = 6 and 4 × 5 = 20, so 6/20. Divide both by 2: <b>3/10</b>.", "Top times top, bottom times bottom. Then simplify.", "6/20.", "Example: 3/4"),
  F("Lesson 9: <b>48 inches = ____ feet</b>", ["4", "4 ft"], "Small unit to big unit: divide. 48 ÷ 12 = <b>4</b> feet.", "12 inches make 1 foot. Inches to feet: divide by 12.", "48 ÷ 12.", PH_N),
  F("Lesson 7: simplify in one step with the GCF. <b>18/30 = ____</b>", ["3/5"], "The GCF of 18 and 30 is 6. 18 ÷ 6 = 3 and 30 ÷ 6 = 5. <b>3/5</b>", "Find the greatest common factor of 18 and 30. Divide both by it.", "The GCF is 6.", "Example: 3/4")]),
S("check", title="Show What You Know", sets=check_sets()),
]

# =============== PRACTICE ===============
practice = {"intro": "Three tries on each one. Only your first try counts. Ask first: what do I HAVE? Is it a share (smaller) or a count (bigger)? Work every problem on paper.", "questions": [
  F("Lesson 8 review. <b>5/8 × 4 = ____</b> Type a mixed number in simplest form.", ["2 1/2", "2-1/2", "2 and 1/2"], "5 × 4 = 20, so 20/8. 20 ÷ 8 = 2 R4, so 2 4/8 = <b>2 1/2</b>.", "Multiply 5 × 4 and keep the denominator 8. Then change to a mixed number and simplify.", "20/8 = 2 R4.", "Example: 2 1/3"),
  F("Lesson 9 review. <b>3 pounds = ____ ounces</b>", ["48", "48 oz"], "Big unit to small unit: multiply. 3 × 16 = <b>48</b> ounces.", "1 pound = 16 ounces. Pounds to ounces: multiply by 16.", "3 × 16.", PH_N),
  uw(9, 3),
  uw(2, 7, "Silas pours <b>1/2 gallon</b> of cider equally into <b>7</b> cups. How much of a gallon is in each cup?"),
  wu(6, 6),
  wu(5, 5, "The orchard path is <b>5 miles</b> long. A water stop stands at every <b>1/5 mile</b>, so the path is split into 1/5-mile sections. How many sections are there?", "sections"),
  M("Which is greater, <b>1/3 ÷ 9</b> or <b>9 ÷ 1/3</b>?", "9 ÷ 1/3, because it equals 27, and 1/3 ÷ 9 is only 1/27.",
    [("They are equal, because they use the same numbers.", "Order matters in division. One is a share and one is a count."), ("1/3 ÷ 9, because dividing by 9 makes a big number.", "Sharing 1/3 nine ways makes a tiny piece: 1/27."), ("9 ÷ 1/3, because it equals 3, and 1/3 ÷ 9 is 1/27.", "9 ÷ 1/3 is not 3. Three thirds fit in every whole, so 27 fit in 9.")], 1,
    "9 ÷ 1/3 = 9 × 3 = <b>27</b>. 1/3 ÷ 9 = <b>1/27</b>. A count of small pieces is much greater than a small share."),
  conv2(5, 3, 60, "minutes", "Mr. Barrera has <b>1/5 hour</b> to check <b>3</b> ladders. He spends the same time on each ladder. How many MINUTES does each ladder get?"),
  pieces(2, 10, 4, "Ms. Dunbar has <b>1/2 of a pan</b> of apple crisp left. She cuts it into <b>10 equal squares</b> and sells <b>4</b> of them. What fraction of the WHOLE pan does she sell? Type it in simplest form.", "pan"),
  M("“Ms. Nwosu keeps many <b>instruments</b> in her shed, such as a thermometer, a barometer and a rain gauge.” What kind of clue helps you, and what are instruments?", "An example clue; tools for measuring.",
    [("An antonym clue; broken toys.", "There is no opposite word. The list after such as shows what instruments are."), ("A definition clue; a kind of storm.", "The sentence lists three tools. It does not define a storm."), ("An example clue; kinds of clouds.", "It IS an example clue, but the examples are measuring tools, not clouds.")], 3,
    "“Such as a thermometer, a barometer and a rain gauge” gives examples. <b>Instruments</b> are tools for measuring."),
  F("The root <b>spect</b> in <i>inspect</i>, <i>spectator</i> and <i>spectacles</i> means to ____.", ["look", "see", "look at", "watch"], "<b>Spect</b> means <b>look</b>. To inspect is to look into something closely.", "What does a spectator do at a game?", "It has 4 letters."),
  F("Add the prefix that means “not” to <b>regular</b>. Type the whole new word: ____", ["irregular"], "In- changes to ir- before r, and the base word does not change: <b>irregular</b> (two r’s).", "Regular starts with r. Which spelling of in- goes before r? Keep both r’s.", "ir + regular.")]}

# =============== PACKET ===============
packet = {"title": TITLE, "pages": [[
 {"title": "Part 1: Word Power", "directions": "Write the best word or words from the bank in each blank. One choice is extra.", "items": [
   {"type": "bank", "words": ["dividend", "divisor", "tape diagram", "root", "prefix", "suffix"]},
   {"type": "fill", "text": "1. In 4 ÷ 1/6, the number 4 is the ____________________. It is what you start with.", "lines": 0},
   {"type": "fill", "text": "2. In 1/3 ÷ 5, the number 5 is the ____________________. It is what you divide by.", "lines": 0},
   {"type": "fill", "text": "3. In <i>rewrite</i>, re- is a ____________________.", "lines": 0},
   {"type": "fill", "text": "4. In <i>careless</i>, -less is a ____________________.", "lines": 0},
   {"type": "fill", "text": "5. In <i>predict</i> and <i>dictionary</i>, dict is the ____________________.", "lines": 0}]},
 {"title": "Part 2: Share it, or how many fit?", "directions": "A share is a smaller fraction. A count is a bigger whole number. Check by multiplying.", "items": [
   {"type": "fill", "text": "6. 1/2 ÷ 9 = ______&nbsp;&nbsp;&nbsp;&nbsp;7. 1/9 ÷ 4 = ______&nbsp;&nbsp;&nbsp;&nbsp;8. 8 ÷ 1/6 = ______", "lines": 0},
   boxes(["<b>9.</b> Draw a tape diagram for <b>1/3 ÷ 5</b>.<br><br><br><br><br>1/3 ÷ 5 = ______&nbsp;&nbsp;Check: ______ × 5 = ______",
          "<b>10.</b> Draw a number line for <b>3 ÷ 1/5</b>.<br><br><br><br><br>3 ÷ 1/5 = ______&nbsp;&nbsp;Check: ______ × 1/5 = ______"], "1.9"),
   {"type": "choice", "text": "11. Circle the TWO problems with a quotient greater than 1.", "options": ["1/2 ÷ 8", "8 ÷ 1/2", "1/6 ÷ 3", "3 ÷ 1/6"]},
   {"type": "write", "text": "12. Joy says 6 ÷ 1/3 = 2 because “dividing always makes a number smaller.” Explain her mistake and write the right quotient.", "lines": 3}]}],
 [{"title": "Part 3: Silas's orchard jobs", "directions": "Two steps each: Kind, Divide, Keep going, Check. Show your work in each box.", "items": [
   boxes(["<b>13.</b> Silas has 1/3 hour to label 10 crates. Each crate gets the same time. How many MINUTES per crate?<br><br>________ minutes",
          "<b>14.</b> Mr. Barrera packs 8 pounds of dried apples into 1/4-pound bags. He sells 15 bags. How many are left?<br><br>________ bags",
          "<b>15.</b> Ms. Dunbar cuts 1/3 of a pan of apple bars into 6 equal bars. Silas buys 2. What fraction of the whole pan is that?<br>________",
          "<b>16.</b> Fill in the missing numbers.<br><br>1/5 ÷ ______ = 1/40<br><br>______ ÷ 1/4 = 36"], "1.3")]},
  {"title": "Part 4: Word detective", "directions": "Read the paragraph. Use word parts and context clues.<br>(1) Ms. Nwosu’s weather radio is portable, so Noor carried it to the repair shop in her backpack. (2) The shop is usually crowded, but that morning it was vacant. (3) The radio’s sound was barely audible until the owner put in a new speaker. (4) He also fixed other flaws, such as a cracked dial and a loose handle.", "items": [
   {"type": "fill", "text": "17. The root <i>port</i> means ______________. The root <i>aud</i> means ______________.", "lines": 0},
   {"type": "fill", "text": "18. Which word in sentence 2 means the opposite of <i>vacant</i>? ______________", "lines": 0},
   {"type": "choice", "text": "19. The clue for <i>flaws</i> in sentence 4 is …", "options": ["a definition", "an antonym", "examples"]},
   {"type": "write", "text": "20. Add the prefix that means “not” (in-, im-, il- or ir-) to each word: possible, legal, regular, correct. Then use two of your new words in sentences.", "lines": 5}]}]]}

# =============== TEACHER ===============
teacher = {
 "objective": "Math (35 min): Ethan warms up with Lesson 8 (multiplying fractions), then divides a unit fraction by a whole number with a folded-paper tape diagram (1/3 ÷ 4 = 1/12: keep the 1, multiply the denominator), divides a whole number by a unit fraction on a number line and a ruler (2 ÷ 1/6 = 12: multiply by the denominator), decides which kind of division a story needs by asking what he HAS, checks every quotient with multiplication (quotient × divisor = dividend), and solves Pathways-style two-step problems with the same four steps each time (Kind, Divide, Keep going, Check): divide then convert to ounces, minutes or inches (Lesson 9 facts), divide then subtract, and divide then count a few of the pieces in simplest form. Reading (25 min): he names root, prefix, suffix and affix, builds and takes apart words from Greek and Latin roots (port, vis, aud, dict, spect, rupt, therm, meter, graph, tele), uses five kinds of context clues (definition, synonym, antonym, example, inference) in a short weather report, spells built words with the affix rules (in- → im-, il-, ir-; a prefix never changes the base word; silent e; y to i), and types the reading words from memory.",
 "materials": ["The <b>class lesson</b> on a laptop or tablet (teacher code 9110)",
   "2 sheets of plain paper and a colored pencil (9:39: fold one sheet into 3 columns, shade 1, then fold into 4 rows for 1/3 ÷ 4; the second sheet is a spare for 1/3 ÷ 5)",
   "A ruler marked in fourths of an inch (9:44: he counts 1/4-inch jumps from 0 to 4 inches for 4 ÷ 1/4 = 16)",
   "20 word-part index cards, written before class, one part per card. Prefixes: un-, in-, im-, re-, pre-, trans-, ex-. Roots: port, vis, aud, dict, spect, rupt, therm, graph, tele. Suffixes: -able, -ible, -or, -ion",
   "10 blank index cards (Word Power: he writes the words in class and finishes the meanings on Friday)",
   "Optional: a printed copy of The Hail Report (class slide 19) and two highlighters, one color for each hard word and the other for its clue. Without a copy, he points on the screen",
   "Whiteboard and marker (1/2 ÷ 4 and 4 ÷ 1/2 at 9:30 and again at 9:49; the five kinds of clues at 10:13; three spelling builds at 10:21)",
   "Pencil and paper"],
 "plan": plan([
   (3, "MATH (35 min) · Hello + two orchard questions", "Class slides 1–2. He talks about 1/2 ÷ 4 (a share) and 4 ÷ 1/2 (a count) without solving. Write both on the whiteboard and leave them up."),
   (4, "Warm-up: his misses first (Lesson 8)", "Class slide 3. 8 × 3/4, 2/5 × 1/3, 3/4 × 6 as a mixed number, then the bridge 1/3 × 1/4 = 1/12. One extra of any kind he missed on Lesson 8 or the Checkpoint."),
   (2, "Math words", "Class slide 4. Tape diagram, number line, dividend, divisor. He writes each word on an index card."),
   (5, "Hands-on: share a fraction", "Class slides 5–6. Fold paper into 3 columns and 4 rows: 1/3 ÷ 4 = 1/12, checked with 1/12 × 4. Then 1/5 ÷ 3, 1/4 ÷ 6 and the equation that checks 1/6 ÷ 5 = 1/30."),
   (5, "How many fit?", "Class slides 7–8. 2 ÷ 1/6 = 12 on the number line; 1/4-inch jumps to 4 inches on the ruler (16). Then 7 ÷ 1/3, 9 ÷ 1/2 and the true statement about 8 ÷ 1/3."),
   (4, "Which kind of division?", "Class slides 9–10. What do you HAVE? 1/5 ÷ 4 = 1/20 and 4 ÷ 1/5 = 20; solve the two whiteboard problems (1/8 and 8). Then sort six stories; he says each equation before he taps."),
   (5, "Two steps: Kind, Divide, Keep going, Check", "Class slides 11–12. Cinnamon (1/4 lb ÷ 2 = 1/8 lb = 2 oz), chips (15 − 6 = 9 bags), crisp (3/27 = 1/9). Then the apple bins (5 minutes), the apple butter jars (11) and the cake (1/4)."),
   (3, "Find the mistake", "Class slide 13. 5 ÷ 1/2 is not 2 1/2, 1/6 ÷ 2 is not 1/3, and the check for 1/4 ÷ 5 = 1/20 multiplies by 5. He proves each one."),
   (4, "Math exit ticket", "Class slide 14 on his own: 1/8 ÷ 3 and the apple-slice bags (30 − 12 = 18). Note his first answers."),
   (3, "READING (25 min) · Reading words", "Class slide 15. Root, prefix, suffix, affix, context clue, antonym. Six more index cards."),
   (5, "Words are built from parts", "Class slides 16–17. The root and affix lists; he builds six words with the word-part cards and says what each means. Then aud, tele and the parts of invisible."),
   (3, "Five kinds of context clues", "Class slide 18. Definition, synonym, antonym, example, inference on the whiteboard with their signal words."),
   (5, "Read: The Hail Report", "Class slide 19. He reads aloud and finds each hard word and its clue: portable, turbulent, audible, hail, debris, document. Then the three questions."),
   (4, "Build it, then spell it", "Class slide 20. in- → im-, il-, ir-; a prefix never changes the base word; silent e; y to i. He writes impossible, unnatural and plentiful on the whiteboard."),
   (3, "Words from memory", "Class slide 21. Root, clue, immobile and plentiful typed with no peeking."),
   (2, "Wrap-up + task list", "Class slide 22. He says 1/3 ÷ 4 and 4 ÷ 1/3 from memory. Open the course page and read the task list together.")]),
 "watch": [
   "<b>“Dividing always makes it smaller”:</b> 5 ÷ 1/2 = 2 1/2 or 8 ÷ 1/3 = 2 2/3. He is dividing by the denominator. Go back to the ruler: how many fourths are in ONE inch? Counting small pieces gives a bigger number.",
   "<b>Dividing the denominator:</b> 1/6 ÷ 2 = 1/3. Fold paper: a sixth cut in 2 makes twelfths. A share of 1/6 has to be smaller than 1/6, and 1/3 is bigger.",
   "<b>Flipping the story:</b> he writes 2 ÷ 1/8 for “1/8 of a bag shared by 2 trees.” He underlines what he HAS; that number goes first. A share is a smaller fraction and a count is a bigger whole number, so the size of the answer catches the flip.",
   "<b>Checking with the wrong number:</b> quotient × DIVISOR = dividend (1/20 × 5 = 1/4, not 1/20 × 4).",
   "<b>Two-step problems:</b> he stops after the division (18 jars, 1/12 hour, 1/16 of the cake). He writes K, D, K, C on his paper and reads the question again at the second K. Conversion facts from Lesson 9: 16 ounces, 60 minutes, 12 inches.",
   "<b>Pathways Week 16 Math:</b> it opens with a multiplying-fractions warm-up, gives only 2 tries, and only the first try earns points. Typed fractions use a slash (1/12); “simplest form is best” on the bakery questions. Missing-number questions ask for the divisor or the dividend. Its <b>Fix the Sentence</b> rounds want the same words in the same order with only capitals, punctuation or one grammar mistake fixed (quotation marks around a question, Grandma Lucinda and I, their/there, commas in a series and after an introductory phrase, verbs that agree).",
   "<b>Word parts:</b> in- means not in inaudible but into in inspect, and it is not a prefix at all in inch or inside. He mixes up vis (see) and aud (hear): eyes and video, ears and audio.",
   "<b>Clue kinds:</b> an antonym clue gives the OPPOSITE of the new word (calm → turbulent means wild). Signal words: a comma or colon (definition), or (synonym), but / usually / now (antonym), such as (example).",
   "<b>Pathways Week 16 Reading:</b> a story and a weather-station guide with paragraph numbers, typed answers where spelling counts (Word Builder: in- becomes im-, il- or ir-; Spell It Right adds two affixes to one base word), Fix the Sentence, and a Writer’s Turn that asks him to rewrite a sentence in plain words using what the roots mean. He practiced all of these in class with different words."],
 "packet_key": [
   {"item": "1", "answer": "dividend"}, {"item": "2", "answer": "divisor"}, {"item": "3", "answer": "prefix"}, {"item": "4", "answer": "suffix"}, {"item": "5", "answer": "root (tape diagram is the extra choice)"},
   {"item": "6", "answer": "1/18 (2 × 9 = 18)"}, {"item": "7", "answer": "1/36 (9 × 4 = 36)"}, {"item": "8", "answer": "48 (8 × 6 = 48)"},
   {"item": "9", "answer": "A bar cut into 3 equal parts with one part cut into 5 shares (15 pieces in the whole bar). 1/3 ÷ 5 = 1/15. Check: 1/15 × 5 = 5/15 = 1/3."},
   {"item": "10", "answer": "A number line from 0 to 3 with each whole cut into fifths and 15 jumps. 3 ÷ 1/5 = 15. Check: 15 × 1/5 = 15/5 = 3."},
   {"item": "11", "answer": "8 ÷ 1/2 (= 16) and 3 ÷ 1/6 (= 18). 1/2 ÷ 8 = 1/16 and 1/6 ÷ 3 = 1/18 are less than 1."},
   {"item": "12", "answer": "She divided by 3 (6 ÷ 3 = 2). 6 ÷ 1/3 asks how many thirds fit in 6: each whole has 3 thirds, so 6 × 3 = 18. Dividing by a unit fraction makes a bigger number."},
   {"item": "13", "answer": "2 minutes (1/3 ÷ 10 = 1/30 hour; 60 ÷ 30 = 2)"},
   {"item": "14", "answer": "17 bags (8 ÷ 1/4 = 32 bags; 32 − 15 = 17)"},
   {"item": "15", "answer": "1/9 of the pan (1/3 ÷ 6 = 1/18 each; 2 bars = 2/18 = 1/9)"},
   {"item": "16", "answer": "8 (5 × 8 = 40) and 9 (9 × 4 = 36)"},
   {"item": "17", "answer": "port = carry; aud = hear"}, {"item": "18", "answer": "crowded"}, {"item": "19", "answer": "examples (such as a cracked dial and a loose handle)"},
   {"item": "20", "answer": "impossible, illegal, irregular, incorrect. Then any two sentences that use two of the words correctly, for example: “It is illegal to park in front of the fire hydrant.” Check the double letters in illegal and irregular."}],
 "notes": "<b>For you only (do not share with Ethan):</b> this is the first lesson of Unit 4 and it comes right after the Unit 3 checkpoint review (Lesson 10). Before class, check his Lesson 10 Show What You Know score and his Pathways Unit 3 Checkpoint score: if multiplying fractions was his low week, stretch the warm-up by two minutes with two more whiteboard problems (a whole number × a fraction, then a fraction × a fraction), because 1/3 × 1/4 = 1/12 is the bridge to today; if the Checkpoint is under 85, add a retake to the Monday line of his task list. Dividing with unit fractions builds on Lesson 7 (unit fraction), Lesson 8 (multiplying fractions) and Lesson 9 (16 ounces, 60 minutes, 12 inches), and it reuses dividend, divisor and quotient from Lesson 2. The two patterns are short, so the real work is choosing the kind: he asks “What do I HAVE?” every time, and he checks the size of the answer (a share is smaller, a count is bigger). Reading is a strength, so the reading block is quick and hands-on: word-part cards, one short report and the spelling rules that Pathways Week 16 Reading scores. Typed answers and words from memory are still his weak spots, so most items are typed, every two-step problem uses the same four steps (Kind, Divide, Keep going, Check), and the 10 Word Power words go on index cards on Friday. Dividend and divisor are review words; the other eight are new. <b>Finish:</b> if both math exit-ticket problems are right on the first try, he is ready for Pathways Week 16 Math (Saturday on his task list, aim for 85). Pathways Week 16 Reading is on Thursday. Monday is his retake day for either Pathways lesson under 85. The family prints the Packet at home on Friday. The after-class lesson, Practice and Show What You Know use KCE weather logs (The Fog Morning, The Wind Sock, The Dry Week, The Ice Storm), not the Pathways story, and new numbers. Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge. Tonight he does the <b>after-class lesson</b> (about 25 to 30 minutes, including Show What You Know): 10 questions (6 math and 4 reading; 3 different sets for retakes; he needs 85). If he scores under 85, open the Formspree missed list at the start of your next lesson together: a share typed as a bigger number, or a count typed as a fraction, means 5 minutes with folded paper and the ruler and the question “What do I HAVE?”; a two-step miss means writing K, D, K, C and redoing one of each kind; a missed clue question means naming the signal word (or, but, such as) out loud; a missed word part or spelling means the word-part cards and the five rules. The Optional Social Studies link is self-paced and never blocks his next lesson. Promotion skill this lesson moves: multiply and divide fractions (MA.5.FR.2.2, 2.3, 2.4), with word parts and context clues (ELA.5.V.1.2, ELA.5.V.1.3) in reading."}

L = {"student": "ethan", "n": 11, "title": TITLE,
 "goal": "I can divide a unit fraction by a whole number, divide a whole number by a unit fraction, check with multiplication and solve two-step problems. I can use Greek and Latin roots, affixes and context clues to work out new words.",
 "card": {"desc": "You help Silas at his family’s apple orchard in the Blue Ridge Mountains: you <b>share</b> a unit fraction (1/3 ÷ 4 = 1/12), count <b>how many fit</b> (2 ÷ 1/6 = 12), choose the right kind of division for a story, and solve two-step orchard jobs. Then you join Wyatt and Noor at a weather station in Norman, Oklahoma, to take words apart with <b>roots</b> and <b>affixes</b> and to use <b>context clues</b> (Pathways Week 16)."},
 "win": "Every pan shared fairly, every bag counted, and every word puzzle solved. Grandma Lucinda’s farm stand is ready for the Apple Festival!",
 "teach": {"slides": teach}, "slides": slides, "practice": practice, "packet": packet, "teacher": teacher,
 "tasks": task_list(11, 16, WORDS,
   "Ask what you HAVE before you divide, check every quotient with multiplication, and read each two-step question twice.",
   "Use what you learned in class: roots, prefixes, suffixes, context clues and the spelling rules. Spelling counts when you build a word."),
 "also": [
  {"label": "Pathways Week 16 Math: Apple Harvest in the Blue Ridge", "url": PW + "week16/math.html", "how": "Do this on Saturday (it is on your task list), after the after-class lesson, the Practice set and Packet page 1. Ask what you HAVE before you divide, and check every quotient with multiplication. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "Pathways Week 16 Reading: The Storm Watchers of Norman", "url": PW + "week16/reading.html", "how": "Do this on Thursday (it is on your task list). You practiced word parts, context clues and the spelling rules in class with different words, so use what you learned. Read every choice: the wrong ones are sneaky. If you already did it, retake it. Aim for 85 or more. If it is locked, type 1111."},
  {"label": "OPTIONAL · Social Studies Week 10: Unit 2 Checkpoint", "url": PW + "week10/socialstudies-checkpoint.html", "how": OPT}]}
save(L)
