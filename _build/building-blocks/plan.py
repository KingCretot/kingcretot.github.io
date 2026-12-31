# Dec 29 lesson removed Oct 20 (Jonathan away Dec 20 – Jan 3; holiday family project covers it). 30 lessons.
# KCE Building Blocks — schedule and topic map for Bristol and Bailey (Oct 20, 2026 – Jan 28, 2027)
DATES = [
 # (n, iso date, weekday, mode)
 (1,"2026-10-20","Tue","In person"),(2,"2026-10-22","Thu","In person"),
 (3,"2026-10-26","Mon","Zoom"),(4,"2026-10-27","Tue","In person"),(5,"2026-10-29","Thu","In person"),
 (6,"2026-11-02","Mon","Zoom"),(7,"2026-11-03","Tue","In person"),(8,"2026-11-05","Thu","In person"),
 (9,"2026-11-09","Mon","Zoom"),(10,"2026-11-10","Tue","In person"),(11,"2026-11-12","Thu","In person"),
 (12,"2026-12-03","Thu","In person"),
 (13,"2026-12-07","Mon","Zoom"),(14,"2026-12-08","Tue","In person"),(15,"2026-12-10","Thu","In person"),
 (16,"2026-12-14","Mon","Zoom"),(17,"2026-12-15","Tue","In person"),(18,"2026-12-17","Thu","In person"),
 (19,"2027-01-04","Mon","Zoom"),(20,"2027-01-05","Tue","In person"),(21,"2027-01-07","Thu","In person"),
 (22,"2027-01-11","Mon","Zoom"),(23,"2027-01-12","Tue","In person"),(24,"2027-01-14","Thu","In person"),
 (25,"2027-01-18","Mon","Zoom"),(26,"2027-01-19","Tue","In person"),(27,"2027-01-21","Thu","In person"),
 (28,"2027-01-25","Mon","Zoom"),(29,"2027-01-26","Tue","In person"),(30,"2027-01-28","Thu","In person"),
]
WEEKS = [(1,[1,2]),(2,[3,4,5]),(3,[6,7,8]),(4,[9,10,11]),(5,[12]),(6,[13,14,15]),(7,[16,17,18]),(8,[19,20,21]),(9,[22,23,24]),(10,[25,26,27]),(11,[28,29,30])]

MF = "https://kingcretot.github.io/KCE_Math_Foundations/"
PW = "https://kingcretot.github.io/KCE_Pathways_Curriculum/"
RF = "https://readingfoundations.kingcretot.com/"
RP = "https://readingpower.kingcretot.com/"
MF45 = MF + "World%201%20-%20Multiplication%20Mountain/MathFoundations_MultiplicationMountain_Lesson1.html"

# Week topics. Each week: (topic title, focus area from the learner profile, color, existing lessons to link)
TOPICS = {
 "bristol": {
  1: ("Equal Groups: Multiply or Add?", "Multiply vs. add in word problems", "#2E86DE", []),
  2: ("Facts for 4 and 6", "Facts 4, 6, 7, 8, 9", "#10AC84", [("Times Table Trail, Lesson 3: Multiplying by 3 and 4", MF+"world3/lesson3.html")]),
  3: ("Facts for 7, 8 and 9", "Facts 4, 6, 7, 8, 9", "#8E44AD", [("Times Table Trail, Lesson 4: Multiplying by 6, 7, 8 and 9", MF+"world3/lesson4.html"),("Times Table Trail, Lesson 5: Turn-Around Facts", MF+"world3/lesson5.html")]),
  4: ("Word Problem Detective", "Week 7 math to mastery", "#E67E22", [("Times Table Trail, Lesson 7: Multiplication Word Problems", MF+"world3/lesson7.html"),("Pathways Week 7 Math: Pricing Day at the Trading Post", PW+"grade3/week7/math.html")]),
  5: ("Welcome Back Review", "Retention / spaced review", "#C9A84C", []),
  6: ("Contractions", "Contractions", "#E84393", []),
  7: ("Spelling Teams: ea and oo", "Spelling patterns (ea, oo)", "#00A8A8", [("Reading Foundations: ee / ea", RF+"KCE_RF_U6L2_EEEA.html"),("Reading Foundations: oo", RF+"KCE_RF_U6L5_OO.html"),("Reading Foundations: Vowel Team Sentences", RF+"KCE_RF_U6L7_TeamSentences.html")]),
  8: ("Super Sentences", "Complete sentences, capitals, end marks", "#0047BA", []),
  9: ("Compare and Round", "Comparing and rounding to 90+", "#16A085", [("Number Ville, Lesson 2: Comparing Numbers", MF+"world1/lesson2.html"),("Number Ville, Lesson 3: Rounding to the Nearest 10", MF+"world1/lesson3.html")]),
  10: ("Who Is Telling the Story?", "Point of view", "#D35400", [("Pathways Week 7 Reading: The Grumpy Hiker", PW+"grade3/week7/reading.html")]),
  11: ("What Did They Learn? (Theme)", "Theme / lesson of a story + fluency", "#DB2F30", [("Pathways Week 4 Reading: Theme", PW+"grade3/week4/reading.html"),("Reading Foundations: Reading with Expression", RF+"KCE_RF_U8L4_Expression.html")]),
 },
 "bailey": {
  1: ("Fact Shortcuts: x9 and x6", "Facts 6–9 automatic + fact strategies", "#2E86DE", [("Times Table Trail, Lesson 4: Multiplying by 6, 7, 8 and 9", MF+"world3/lesson4.html")]),
  2: ("Fact Shortcuts: x8 and x7", "Facts 6–9 automatic + fact strategies", "#10AC84", [("Times Table Trail, Lesson 5: Turn-Around Facts", MF+"world3/lesson5.html"),("Times Table Trail, Lesson 8: Mixed Review", MF+"world3/lesson8.html")]),
  3: ("The Area Model: Stop Adding, Start Multiplying", "Area model / choosing the efficient method", "#8E44AD", [("Multiplication Mountain, Lesson 1: Meet the Area Model", MF45)]),
  4: ("Division Undoes Multiplication", "Division facts and fact families", "#E67E22", [("Division Station, Lesson 4: Division Facts for 6, 7, 8 and 9", MF+"world4/lesson4.html"),("Division Station, Lesson 5: Fact Families", MF+"world4/lesson5.html")]),
  5: ("Welcome Back Review", "Retention / spaced review", "#C9A84C", []),
  6: ("Long Division, One Step at a Time", "Long division, 1-digit divisors", "#E84393", [("Long Division Lane, Lesson 1: Meet Long Division", MF+"World%203%20-%20Long%20Division%20Lane/MathFoundations_LongDivisionLane_Lesson1.html"),("Long Division Lane, Lesson 2: Dividing 2-Digit Numbers", MF+"World%203%20-%20Long%20Division%20Lane/MathFoundations_LongDivisionLane_Lesson2.html"),("Long Division Lane, Lesson 4: Dividing 3-Digit Numbers by 1-Digit", MF+"World%203%20-%20Long%20Division%20Lane/MathFoundations_LongDivisionLane_Lesson4.html")]),
  7: ("Remainders and Checking", "Long division, remainders + checking", "#00A8A8", [("Long Division Lane, Lesson 3: With Remainder", MF+"World%203%20-%20Long%20Division%20Lane/MathFoundations_LongDivisionLane_Lesson3.html"),("Long Division Lane, Lesson 6: Checking Division with Multiplication", MF+"World%203%20-%20Long%20Division%20Lane/MathFoundations_LongDivisionLane_Lesson6.html")]),
  8: ("Main Idea and Details", "Main idea & details", "#0047BA", [("Reading Power: Main Idea & Details", RP+"KCE_RP_U6L1_MainIdea.html"),("Reading Power: Key Details", RP+"KCE_RP_U7L1_KeyDetails.html")]),
  9: ("Word Power: Context Clues", "Reading vocabulary", "#16A085", [("Reading Power: Context Clues", RP+"KCE_RP_U4L1_ContextClues.html"),("Reading Power: Multiple-Meaning Words", RP+"KCE_RP_U4L4_MultiMeaning.html")]),
  10: ("Two-Digit Divisors", "Long division, 2-digit divisors", "#D35400", [("Pathways Week 7 Math: Deja's Food Drive", PW+"grade4-5/week7/math.html"),("Pathways Week 7A: The Bake Sale Split", PW+"grade4-5/week7a/lesson.html")]),
  11: ("Zeros and Place Value", "Place value, × and ÷ by 10, 100 and 1,000, zeros in the quotient", "#DB2F30", []),  # Dec 8, 2026: was Fraction x Fraction (approved Jan-Mar plan)
 },
}
MASTERY = {"bristol": 85, "bailey": 90}
NAMES = {"bristol": "Bristol", "bailey": "Bailey"}
BOOKS = {"bristol": "Amy and the Missing Puppy", "bailey": "How to Train Your Dragon"}

def week_of(n):
    for w, ns in WEEKS:
        if n in ns: return w
def day_in_week(n):
    for w, ns in WEEKS:
        if n in ns: return ns.index(n)+1, len(ns)

# Family projects for the long breaks, per student (pages live in building-blocks/projects/).
# Each entry: (after week, file, title, dates label, present at, card description)
def _simon_desc(show):
    return f"A family project for the break. Mom, Dad, Bristol, Bailey, River and Cam are all in it. Follow the day-by-day plan. Present it at {show}."
_SIMON = [
 (4, "gratitude.html", "The Simon Family Gratitude Project", "Mon, Nov 16 – Wed, Dec 2", "Lesson 12 · Thu, Dec 3"),
 (7, "holiday.html", "The Simon Family Holiday Gazette", "Sun, Dec 20 – Sun, Jan 3", "Lesson 19 · Mon, Jan 4 (Zoom)"),
]
_SIMON = [p + (_simon_desc(p[4]),) for p in _SIMON]   # Bristol and Bailey share the Simon family projects
PROJECTS = {"bristol": _SIMON, "bailey": _SIMON}

# ── Ethan Ferguson (added Oct 20, 2026): Pathways Grades 4–5 in the Building Blocks format.
# One lesson a week (Wed, in person, KCE Schoolhouse). Each lesson = one Pathways week, so "Week" = Pathways week number.
STU_DATES = {
 "ethan": [(1,"2026-10-21","Wed","In person"),(2,"2026-10-28","Wed","In person"),(3,"2026-11-04","Wed","In person"),
           (4,"2026-11-11","Wed","In person"),(5,"2026-12-02","Wed","In person"),
           (6,"2026-12-09","Wed","In person"),(7,"2026-12-16","Wed","In person")],
}
STU_WEEKS = {"ethan": [(6,[1]),(7,[2]),(8,[3]),(9,[4]),(10,[5]),(11,[6]),(12,[7])]}
PW45 = PW + "grade4-5/"
TOPICS["ethan"] = {
 6: ("Malik's Mural Project", "Multi-digit multiplication: area model, partial products, standard algorithm", "#2E86DE", []),
 7: ("Deja's Food Drive", "Long division (Pathways Week 7)", "#10AC84", []),
 8: ("Sophia's Garden Plot", "Fractions with unlike denominators (Pathways Week 8)", "#8E44AD", []),
 9: ("Elena's Market Stand", "Multiplying decimals + lining up decimal points (Pathways Week 9)", "#E67E22", []),
 10: ("Unit 2 Checkpoint", "Review of Weeks 6–9", "#C9A84C", []),
 11: ("The Dairy Farm Schedule", "Factors, multiples and prime numbers + narrative writing: punctuating dialogue (Pathways Week 11)", "#16A085", []),
 12: ("The Houston Apartment Build", "Equivalent fractions, simplifying and mixed numbers + informative writing: paragraphs and transitions (Pathways Week 12)", "#D35400", []),
}
MASTERY["ethan"] = 85
NAMES["ethan"] = "Ethan"
SINGLE = {"ethan"}   # one lesson per week: card label shows the Pathways week, no Learn/Practice/Prove days
def _ethan_desc(show):
    return f"A family project for the break, and you lead it. Mom, Dad, Joyce and Clyde are all in it. Follow the day-by-day plan. Present it at {show}."
PROJECTS["ethan"] = [
 (9, "ethan-november.html", "The Ferguson Family Feast Planner", "Thu, Nov 12 – Tue, Dec 1", "Lesson 5 · Wed, Dec 2"),
 (12, "ethan-holiday.html", "The Ferguson Family Winter Games", "Thu, Dec 17 – Tue, Jan 5", "your first January lesson · Wed, Jan 6"),
]
PROJECTS["ethan"] = [p + (_ethan_desc(p[4]),) for p in PROJECTS["ethan"]]

def dates_for(who): return STU_DATES.get(who, DATES)
def weeks_for(who): return STU_WEEKS.get(who, WEEKS)

# ── Ce'Line Mosely (added Oct 25, 2026): Pathways Grades 2–3 in the Building Blocks format.
# She is in Grade 4 but stays on Pathways Grades 2–3 (moved down Oct 15; 4–5 was too difficult).
# One lesson a week (Tue 4:00–5:00 PM ET, in person, DeSoto County Library). Each lesson = one Pathways Grades 2–3 week.
# Optional, self-paced Science and Social Studies (Grades 2–3) ride along each week, plus Florida Focus.
# Jonathan is away Dec 20–28 only (no lessons Nov 16–30, Dec 20–28, Jan 1). Tue Dec 29 IS a lesson for Ce'Line.
STU_DATES["celine"] = [(1,"2026-10-27","Tue","In person"),(2,"2026-11-03","Tue","In person"),(3,"2026-11-10","Tue","In person"),
                       (4,"2026-12-01","Tue","In person"),(5,"2026-12-08","Tue","In person"),(6,"2026-12-15","Tue","In person"),(7,"2026-12-29","Tue","In person")]
STU_WEEKS["celine"] = [(1,[1]),(2,[2]),(3,[3]),(4,[4]),(5,[5]),(6,[6]),(7,[7])]
TOPICS["celine"] = {
 1: ("Place Value and Story Elements", "Place value and rounding + story elements (Pathways Week 1)", "#2E86DE", []),
 2: ("Comparing Numbers and Plot", "Comparing and ordering numbers + plot and conflict (Pathways Week 2)", "#10AC84", []),
 3: ("Regrouping and Sequencing", "Adding and subtracting with regrouping + sequencing and story structure (Pathways Week 3)", "#8E44AD", []),
 4: ("Word Problems and Theme", "Word problems and estimation + theme and lesson of a story (Pathways Week 4)", "#E67E22", []),
 5: ("Unit 1 Checkpoint", "Review of Weeks 1–4", "#C9A84C", []),
 6: ("Stocking the Shelves", "Pathways Week 6 math and reading (The Storm in the Stockroom)", "#16A085", []),
 7: ("Pricing Day and The Grumpy Hiker", "Pathways Week 7 math (Pricing Day at the Trading Post) and reading (The Grumpy Hiker)", "#D35400", []),
}
MASTERY["celine"] = 85
NAMES["celine"] = "Ce'Line"
SINGLE.add("celine")

# ── Nov 1, 2026: Bristol and Bailey HALT and SHIFT (Jonathan's decision, Option A).
# Week 2 was not finished, so Mon Nov 2 is a catch-up lesson (no new lesson, no new links).
# Lessons 6–10 each move one slot later with all their linked lessons; Lesson 11 (Week 4 Prove it)
# takes the Thu Dec 3 slot and doubles as the welcome-back lesson. Lesson 12 (Welcome Back Review) is
# dropped; Lesson 13 onward keep their dates, so the course still ends Thu Jan 28, 2027.
_SHIFT = {6: ("2026-11-03", "Tue", "In person"), 7: ("2026-11-05", "Thu", "In person"),
          8: ("2026-11-09", "Mon", "Zoom"), 9: ("2026-11-10", "Tue", "In person"),
          10: ("2026-11-12", "Thu", "In person"), 11: ("2026-12-03", "Thu", "In person")}
_SHIFTED = [(n, *_SHIFT[n]) if n in _SHIFT else (n, d, wd, md) for (n, d, wd, md) in DATES]
_WEEKS_SHIFTED = [(1, [1, 2]), (2, [3, 4, 5]), (3, [6, 7, 8]), (4, [9, 10]), (5, [11]),
                  (6, [13, 14, 15]), (7, [16, 17, 18]), (8, [19, 20, 21]), (9, [22, 23, 24]), (10, [25, 26, 27]), (11, [28, 29, 30])]
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = _SHIFTED
    STU_WEEKS[_w] = _WEEKS_SHIFTED
TOPICS["bristol"][5] = ("Welcome Back: Prove It", "Week 4 Prove it + welcome-back review", "#C9A84C", [])
TOPICS["bailey"][5] = ("Welcome Back: Prove It", "Week 4 Prove it + welcome-back review", "#C9A84C", [])
_SIMON2 = [
 (4, "gratitude.html", "The Simon Family Gratitude Project", "Mon, Nov 16 – Wed, Dec 2", "Lesson 11 · Thu, Dec 3"),
 (7, "holiday.html", "The Simon Family Holiday Gazette", "Sun, Dec 20 – Sun, Jan 3", "Lesson 19 · Mon, Jan 4 (Zoom)"),
]
PROJECTS["bristol"] = PROJECTS["bailey"] = [p + (_simon_desc(p[4]),) for p in _SIMON2]

def lesson_order(who):
    return [n for _, ns in weeks_for(who) for n in ns]
def prev_of(who, n):
    o = lesson_order(who)
    return o[o.index(n) - 1] if n in o and o.index(n) > 0 else None

# ── Nov 1, 2026: Ethan HALT and SHIFT (Jonathan's decision, full halt and shift).
# Lesson 1 (multiplication) is not mastered after 5 tries, so Wed Nov 4 is a catch-up lesson
# ("Finish Lesson 1"). Lessons 2–7 each move one slot later with their linked Pathways weeks.
# The Feast Planner now follows Lesson 2 and is presented at Lesson 3 (Dec 2);
# the Winter Games follows Lesson 5 and is presented at Lesson 6 (Jan 6).
STU_DATES["ethan"] = [(1,"2026-10-21","Wed","In person"),(2,"2026-11-11","Wed","In person"),(3,"2026-12-02","Wed","In person"),
                      (4,"2026-12-09","Wed","In person"),(5,"2026-12-16","Wed","In person"),
                      (6,"2027-01-06","Wed","In person"),(7,"2027-01-13","Wed","In person")]
PROJECTS["ethan"] = [
 (7, "ethan-november.html", "The Ferguson Family Feast Planner", "Thu, Nov 12 – Tue, Dec 1", "Lesson 3 · Wed, Dec 2"),
 (10, "ethan-holiday.html", "The Ferguson Family Winter Games", "Thu, Dec 17 – Tue, Jan 5", "Lesson 6 · Wed, Jan 6"),
]
PROJECTS["ethan"] = [p + (_ethan_desc(p[4]),) for p in PROJECTS["ethan"]]

# ── Nov 4, 2026: Ethan mastered Lesson 1 (100, 6th try) and Pathways Week 3 Reading (100) at home on Tue, Nov 3.
# Jonathan's decision: drop the Nov 4 catch-up and teach Lesson 2 on Wed, Nov 4. Wed, Nov 11 becomes
# "Finish Lesson 2" (catch-up c2 in data/catchup.json), the last class before the break. Lessons 3–7 keep their dates.
STU_DATES["ethan"] = [(1,"2026-10-21","Wed","In person"),(2,"2026-11-04","Wed","In person"),(3,"2026-12-02","Wed","In person"),
                      (4,"2026-12-09","Wed","In person"),(5,"2026-12-16","Wed","In person"),
                      (6,"2027-01-06","Wed","In person"),(7,"2027-01-13","Wed","In person")]

# ── Nov 4, 2026: Bristol and Bailey — Thu Nov 5 CANCELED by Jonathan (next lesson Mon Nov 9).
# Jonathan's decision: shift every lesson one slot later; nothing is cut; the course now ends Mon Feb 1, 2027.
# Before Brazil (away Nov 16–30): L7 Mon 11/9 Zoom, L8 Tue 11/10, L9 Thu 11/12 (last before the break).
# L10 Thu 12/3 is the welcome-back lesson. L11 Mon 12/7 Zoom. L12 stays dropped.
_B_SLOTS = ["2026-11-09","2026-11-10","2026-11-12","2026-12-03","2026-12-07","2026-12-08","2026-12-10",
            "2026-12-14","2026-12-15","2026-12-17","2027-01-04","2027-01-05","2027-01-07","2027-01-11","2027-01-12",
            "2027-01-14","2027-01-18","2027-01-19","2027-01-21","2027-01-25","2027-01-26","2027-01-28","2027-02-01"]
import datetime as _dt
def _slot(iso):
    wd = _dt.date.fromisoformat(iso).strftime("%a")
    return (iso, wd, "Zoom" if wd == "Mon" else "In person")
_B_ORDER = [7, 8, 9, 10, 11] + list(range(13, 31))
_B_NEW = {n: _slot(s) for n, s in zip(_B_ORDER, _B_SLOTS)}
_B_DATES = [(n, *_B_NEW[n]) if n in _B_NEW else (n, d, wd, md) for (n, d, wd, md) in _SHIFTED]
_B_DATES = [(12, "2026-12-03", "Thu", "In person") if n == 12 else r for r in _B_DATES for n in [r[0]]]
_B_WEEKS = [(1, [1, 2]), (2, [3, 4, 5]), (3, [6, 7, 8]), (4, [9]), (5, [10, 11]),
            (6, [13, 14, 15]), (7, [16, 17]), (8, [18, 19, 20]), (9, [21, 22, 23]), (10, [24, 25, 26]), (11, [27, 28, 29, 30])]
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = _B_DATES
    STU_WEEKS[_w] = _B_WEEKS
    TOPICS[_w][5] = ("Welcome Back: Finish Week 4, Then Prove It", "Week 4 lessons + welcome-back review + Prove it", "#C9A84C", TOPICS[_w][5][3])
_SIMON3 = [
 (4, "gratitude.html", "The Simon Family Gratitude Project", "Mon, Nov 16 – Wed, Dec 2", "Lesson 10 · Thu, Dec 3"),
 (7, "holiday.html", "The Simon Family Holiday Gazette", "Sun, Dec 20 – Sun, Jan 3", "Lesson 18 · Mon, Jan 4 (Zoom)"),
]
PROJECTS["bristol"] = PROJECTS["bailey"] = [p + (_simon_desc(p[4]),) for p in _SIMON3]
# Winter break now falls after L17 (Thu Dec 17); L18 (Mon Jan 4, Zoom) is the welcome-back lesson, so week 8 opens with it.
for _w in ("bristol", "bailey"):
    _t7, _t8 = TOPICS[_w][7], TOPICS[_w][8]
    TOPICS[_w][8] = (f"Welcome Back: Finish {_t7[0]}, Then {_t8[0]}", f"{_t7[1]} (finish) + welcome-back review + {_t8[1]}", _t8[2], _t8[3])

# ── Nov 6, 2026: Bristol and Bailey — Mon Nov 9 CANCELED (family trip to Amazon). Jonathan's decision:
# Lesson 7 moves to Sat Nov 7 (Zoom, 1–2 PM Bailey, 2–3 PM Bristol). Sun Nov 8 (Zoom, same times) is a
# bonus lesson, "Inside Amazon" (data/bonus.json), that gets them ready for the trip; it does not lock or unlock
# anything. Lessons 8 (Tue 11/10) and 9 (Thu 11/12) and everything after keep their dates.
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = [(7, "2026-11-07", "Sat", "Zoom") if r[0] == 7 else r for r in STU_DATES[_w]]

# ── Nov 8, 2026: Bristol and Bailey HALT and SHIFT (halt rule: Lesson 7 Show What You Know not mastered —
# Bristol 75 on Sat Nov 7, needs 85; Bailey has no Lesson 6 or Lesson 7 Show What You Know score yet, needs 90).
# Tue Nov 10 becomes a catch-up ("Finish Lesson 7", c2 in data/catchup.json). Lesson 8 and every later lesson move
# one slot later: L8 Thu 11/12 (last before Brazil), L9 Thu 12/3 (welcome back), ... the course now ends Tue Feb 2, 2027.
_C_SLOTS = _B_SLOTS[2:] + ["2027-02-02"]
_C_ORDER = [8, 9, 10, 11] + list(range(13, 31))
_C_NEW = {n: _slot(s) for n, s in zip(_C_ORDER, _C_SLOTS)}
_C_WEEKS = [(1, [1, 2]), (2, [3, 4, 5]), (3, [6, 7, 8]), (4, [9]), (5, [10, 11]),
            (6, [13, 14, 15]), (7, [16]), (8, [17, 18, 19]), (9, [20, 21, 22]), (10, [23, 24, 25]), (11, [26, 27, 28, 29, 30])]
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = [(r[0], *_C_NEW[r[0]]) if r[0] in _C_NEW else r for r in STU_DATES[_w]]
    STU_WEEKS[_w] = _C_WEEKS
    _t4, _t5 = TOPICS[_w][4], TOPICS[_w][5]
    TOPICS[_w][4] = (f"Welcome Back: {_t4[0]}", f"{_t4[1]} + welcome-back review", _t4[2], _t4[3])
    TOPICS[_w][5] = ("Finish Week 4, Then Prove It", "Week 4 lessons + Prove it", _t5[2], _t5[3])
_SIMON4 = [
 (3, "gratitude.html", "The Simon Family Gratitude Project", "Mon, Nov 16 – Wed, Dec 2", "Lesson 9 · Thu, Dec 3"),
 (7, "holiday.html", "The Simon Family Holiday Gazette", "Sun, Dec 20 – Sun, Jan 3", "Lesson 17 · Mon, Jan 4 (Zoom)"),
]
PROJECTS["bristol"] = PROJECTS["bailey"] = [p + (_simon_desc(p[4]),) for p in _SIMON4]

# ── Nov 8, 2026: Ce'Line HALT and SHIFT (halt rule: Lesson 1 Show What You Know 75, needs 85; no Lesson 2 score yet).
# Tue Nov 10 becomes a catch-up ("Finish Lessons 1 and 2", c1 in data/catchup.json). Lessons 3–7 each move one
# lesson later: L3 Dec 1, L4 Dec 8, L5 Dec 15, L6 Dec 29, L7 Tue Jan 5, 2027.
STU_DATES["celine"] = [(1,"2026-10-27","Tue","In person"),(2,"2026-11-03","Tue","In person"),(3,"2026-12-01","Tue","In person"),
                       (4,"2026-12-08","Tue","In person"),(5,"2026-12-15","Tue","In person"),(6,"2026-12-29","Tue","In person"),
                       (7,"2027-01-05","Tue","In person")]

# ── Nov 22, 2026: Ce'Line HALT and SHIFT (halt rule: Lesson 1 Show What You Know still 75, needs 85; no Lesson 2 score).
# Tue Dec 1 becomes a welcome-back catch-up ("Welcome Back: Finish Lessons 1 and 2", c2 in data/catchup.json).
# Lessons 3–7 each move one lesson later: L3 Dec 8, L4 Dec 15 (last before Christmas), L5 Dec 29, L6 Jan 5, L7 Tue Jan 12, 2027.
STU_DATES["celine"] = [(1,"2026-10-27","Tue","In person"),(2,"2026-11-03","Tue","In person"),(3,"2026-12-08","Tue","In person"),
                       (4,"2026-12-15","Tue","In person"),(5,"2026-12-29","Tue","In person"),(6,"2027-01-05","Tue","In person"),
                       (7,"2027-01-12","Tue","In person")]

# ── Nov 29, 2026: Bristol and Bailey HALT and SHIFT (halt rule, first lesson back after the Brazil break).
# Bailey: Lesson 8 Show What You Know 70 (Nov 18, needs 90) and no Lesson 8 Practice score. Bristol: Lesson 8 is
# mastered, but none of the break-week-2 work came in (Pathways Week 12 Reading, Times Table Trail L8 on the
# Gratitude list; the Lesson 7 Packet is paper). They share one schedule, so both get a welcome-back catch-up on
# Thu Dec 3 (c3 in data/catchup.json) and Lesson 9 and every later lesson move one slot later:
# L9 Mon 12/7 (Zoom), L10 Tue 12/8, L11 Thu 12/10, L13 Mon 12/14 (Zoom), L14 Tue 12/15, L15 Thu 12/17 (last before
# the winter break), L16 Mon 1/4 (Zoom, welcome back), L17 Tue 1/5, L18 Thu 1/7 ... the course now ends Thu Feb 4, 2027.
# The weeks line up with the original Mon/Tue/Thu design again (three lessons a week), so the week headers are
# renumbered without a gap: Week 4 = L9–L11, Week 5 = L13–L15, Week 6 = L16–L18 (welcome back), and so on.
_D_SLOTS = ["2026-12-07","2026-12-08","2026-12-10","2026-12-14","2026-12-15","2026-12-17",
            "2027-01-04","2027-01-05","2027-01-07","2027-01-11","2027-01-12","2027-01-14","2027-01-18","2027-01-19",
            "2027-01-21","2027-01-25","2027-01-26","2027-01-28","2027-02-01","2027-02-02","2027-02-04"]
_D_ORDER = [9, 10, 11] + list(range(13, 31))
_D_NEW = {n: _slot(s) for n, s in zip(_D_ORDER, _D_SLOTS)}
_D_WEEKS = [(1, [1, 2]), (2, [3, 4, 5]), (3, [6, 7, 8]), (4, [9, 10, 11]), (5, [13, 14, 15]),
            (6, [16, 17, 18]), (7, [19, 20, 21]), (8, [22, 23, 24]), (9, [25, 26, 27]), (10, [28, 29, 30])]
_ORIG_T = {
 "bristol": {4: ("Word Problem Detective", "Week 7 math to mastery", "#E67E22"),
             8: ("Super Sentences", "Complete sentences, capitals, end marks", "#0047BA")},
 "bailey": {4: ("Division Undoes Multiplication", "Division facts and fact families", "#E67E22"),
            8: ("Main Idea and Details", "Main idea & details", "#0047BA")},
}
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = [(r[0], *_D_NEW[r[0]]) if r[0] in _D_NEW else r for r in STU_DATES[_w]]
    STU_WEEKS[_w] = _D_WEEKS
    _old = dict(TOPICS[_w])
    _t6, _t7 = _old[6], _old[7]
    TOPICS[_w] = {1: _old[1], 2: _old[2], 3: _old[3],
                  4: (*_ORIG_T[_w][4], _old[4][3]),
                  5: _t6,
                  6: (f"Welcome Back: {_t7[0]}", f"{_t7[1]} + welcome-back review", _t7[2], _t7[3]),
                  7: (*_ORIG_T[_w][8], _old[8][3]),
                  8: _old[9], 9: _old[10], 10: _old[11]}
_SIMON5 = [
 (3, "gratitude.html", "The Simon Family Gratitude Project", "Mon, Nov 16 – Wed, Dec 2", "the welcome-back lesson · Thu, Dec 3"),
 (5, "holiday.html", "The Simon Family Holiday Gazette", "Sun, Dec 20 – Sun, Jan 3", "Lesson 16 · Mon, Jan 4 (Zoom)"),
]
PROJECTS["bristol"] = PROJECTS["bailey"] = [p + (_simon_desc(p[4]),) for p in _SIMON5]

# ── Nov 29, 2026: Ethan HALT and SHIFT (halt rule: none of the break work came in — Decimal Depot L7 and
# Fraction Falls L3 have no score — and his Nov 23 Lesson 2 retake (70) repeated the Nov 12 remainder misses).
# Wed Dec 2 becomes a welcome-back catch-up (c3 in data/catchup.json): Feast Report, remainders and the check,
# and the Fraction Falls L3 groundwork for Lesson 3. Lessons 3–7 each move one week later:
# L3 Dec 9, L4 Dec 16 (last before the winter break), L5 Jan 6, L6 Jan 13, L7 Wed Jan 20, 2027.
STU_DATES["ethan"] = [(1,"2026-10-21","Wed","In person"),(2,"2026-11-04","Wed","In person"),(3,"2026-12-09","Wed","In person"),
                      (4,"2026-12-16","Wed","In person"),(5,"2027-01-06","Wed","In person"),
                      (6,"2027-01-13","Wed","In person"),(7,"2027-01-20","Wed","In person")]
PROJECTS["ethan"] = [
 (7, "ethan-november.html", "The Ferguson Family Feast Planner", "Thu, Nov 12 – Tue, Dec 1", "the welcome-back lesson · Wed, Dec 2"),
 (9, "ethan-holiday.html", "The Ferguson Family Winter Games", "Thu, Dec 17 – Tue, Jan 5", "Lesson 5 · Wed, Jan 6"),
]
PROJECTS["ethan"] = [p + (_ethan_desc(p[4]),) for p in PROJECTS["ethan"]]

# ── Dec 6, 2026: Bristol and Bailey HALT and SHIFT, two slots (Jonathan's decision, week plans printed Dec 6).
# Bailey: Lesson 8 Show What You Know 70 on Nov 18 and again on Dec 3 (needs 90); Lesson 8 Practice 67, 83, 67 (Dec 4–5).
# Bristol: Lesson 8 is mastered (88 on Dec 3), but Pathways Week 12 Reading is 44 and Week 13 Reading is 32 on her own.
# They share one schedule. Mon Dec 7 (Zoom, c4) and Tue Dec 8 (in person, c5) are catch-up lessons in data/catchup.json.
# Lesson 9 moves to Thu Dec 10 (in person) and every later lesson moves two slots later:
# L9 Thu 12/10, L10 Mon 12/14 (Zoom), L11 Tue 12/15, L13 Thu 12/17 (last before the winter break),
# L14 Mon 1/4 (Zoom, welcome back), L15 Tue 1/5, L16 Thu 1/7 ... the course now ends Tue Feb 9, 2027.
# Bailey's Lesson 9 on Thursday depends on a 90 on the Lesson 8 check she retakes on Tue Dec 8.
# The two-slot move turns the weekly pattern around (Learn it on Thu, Practice it on Mon Zoom, Prove it on Tue), so the
# task lists, Zoom / in-person notes and break wording of Lessons 10–18 still follow the old days. Lesson 9 is rewritten
# for Thursday in person. Lessons 10–18 are held (PENDING below): their cards show the date and title only until they
# are rewritten after the Tue Dec 8 result is known. When they are: the Lesson 9 Practice, the Lesson 9 Packet and the
# Lesson 9 reading lesson now sit on the Lesson 9 weekend list, so take them off the Lesson 10 list.
_E_SLOTS = _D_SLOTS[2:] + ["2027-02-08", "2027-02-09"]
_E_NEW = {n: _slot(s) for n, s in zip(_D_ORDER, _E_SLOTS)}
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = [(r[0], *_E_NEW[r[0]]) if r[0] in _E_NEW else r for r in STU_DATES[_w]]
_SIMON6 = [
 (3, "gratitude.html", "The Simon Family Gratitude Project", "Mon, Nov 16 – Wed, Dec 2", "the welcome-back lesson · Thu, Dec 3"),
 (5, "holiday.html", "The Simon Family Holiday Gazette", "Sun, Dec 20 – Sun, Jan 3", "Lesson 14 · Mon, Jan 4 (Zoom)"),
]
PROJECTS["bristol"] = PROJECTS["bailey"] = [p + (_simon_desc(p[4]),) for p in _SIMON6]
# The winter break now falls inside Week 5 (after Lesson 13), so the Holiday Gazette card follows Lesson 13, not the week.
PROJECT_AFTER_LESSON = {"bristol": {"holiday.html": 13}, "bailey": {"holiday.html": 13}}
PENDING = {"bristol": set(range(10, 19)), "bailey": set(range(10, 19))}
# ── Dec 8, 2026: Lessons 10–18 rewritten for the new days (bb_dec8_rewrite.py), so nothing is held any more.
# Each lesson started from its Nov 8 version (same Thu / Mon Zoom / Tue pattern) and was adjusted for the break:
# Lesson 13 (Thu Dec 17) is the last lesson before the winter break and carries the break list; Lesson 14 (Mon Jan 4,
# Zoom) is the welcome-back lesson with the Holiday Gazette; Lessons 16 and 17 are ordinary lessons again.
# For the Lesson 19+ build: the Lesson 18 Practice and Packet sit on the weekend after Lesson 19 (already on the
# Lesson 18 list); Bailey's Long Division Lane capstone (Lesson 8) left the winter stay-sharp list and needs a home
# after Lesson 18.
PENDING = {"bristol": set(), "bailey": set()}
PENDING_NOTE = "The plan for this lesson is being updated. It will be posted after the lesson on Tue, Dec 8. The date may change."
# Lesson 14 (Mon Jan 4, Zoom) is now the first lesson back, so Week 6 (Lessons 16–18) is no longer the welcome-back week.
for _w in ("bristol", "bailey"):
    _t = TOPICS[_w][6]
    TOPICS[_w][6] = (_t[0].replace("Welcome Back: ", ""), _t[1].replace(" + welcome-back review", ""), _t[2], _t[3])

# ── Dec 8, 2026: Ethan, Lessons 8–16 (Jonathan: "build ethan's lessons out to the end of march").
# One lesson each Wednesday, in person; each follows one Pathways Grades 4–5 week. No lesson Wed Mar 17 (spring break, Mar 13–21).
# L8 Jan 27 (Wk 13), L9 Feb 3 (Wk 14), L10 Feb 10 (Wk 15, Checkpoint 3), L11 Feb 17 (Wk 16), L12 Feb 24 (Wk 17),
# L13 Mar 3 (Wk 18), L14 Mar 10 (Wk 19), L15 Mar 24 (Wk 20, Checkpoint 4), L16 Mar 31 (Wk 21).
STU_DATES["ethan"] = STU_DATES["ethan"] + [(8,"2027-01-27","Wed","In person"),(9,"2027-02-03","Wed","In person"),(10,"2027-02-10","Wed","In person"),
    (11,"2027-02-17","Wed","In person"),(12,"2027-02-24","Wed","In person"),(13,"2027-03-03","Wed","In person"),
    (14,"2027-03-10","Wed","In person"),(15,"2027-03-24","Wed","In person"),(16,"2027-03-31","Wed","In person")]
STU_WEEKS["ethan"] = STU_WEEKS["ethan"] + [(13,[8]),(14,[9]),(15,[10]),(16,[11]),(17,[12]),(18,[13]),(19,[14]),(20,[15]),(21,[16])]
TOPICS["ethan"].update({
 13: ("Market Day in the Andes", "Multiplying fractions + figurative language and poetry (Pathways Week 13)", "#2E86DE", []),
 14: ("Cargo Day at PortMiami", "Measurement conversions and multi-step problems + quoting vs. paraphrasing (Pathways Week 14)", "#10AC84", []),
 15: ("Unit 3 Checkpoint", "Review of Weeks 11–14", "#C9A84C", []),
 16: ("Apple Harvest in the Blue Ridge", "Dividing with unit fractions + Greek and Latin roots, affixes and context clues (Pathways Week 16)", "#8E44AD", []),
 17: ("Market Morning in Honolulu", "Dividing decimals + reading drama (Pathways Week 17)", "#E67E22", []),
 18: ("The Capital Street Survey", "Lines, rays and angles + opinion and argument (Pathways Week 18)", "#16A085", []),
 19: ("The Peach Packing House", "Volume of rectangular prisms + theme across genres and summarizing (Pathways Week 19)", "#D35400", []),
 20: ("Unit 4 Checkpoint", "Review of Weeks 16–19", "#C9A84C", []),
 21: ("The Yellowstone Trail Map", "The coordinate plane and number patterns + text structures (Pathways Week 21)", "#0047BA", []),
})

# ── Dec 8, 2026 (night): Bristol and Bailey, Lessons 31–48, Thu Feb 11 – Tue Mar 30, 2027 (plan approved Dec 8).
# Four project weeks (Bristol: River and Cam's Pet Care Guide; Bailey: Planning Grandma and Grandpa's Visit), each
# Thu (in person, Learn it) / Mon (Zoom, Practice it) / Tue (in person, Make it); Thu Mar 11 Showcase; spring break
# Mar 13–21 (The Simon Sisters' Spring Field Guide); Mon Mar 22 (Zoom) they present it; then one unit Tue Mar 23 /
# Thu Mar 25 / Mon Mar 29 (Zoom); Tue Mar 30 Show What You Know: January to March.
_F_SLOTS = ["2027-02-11","2027-02-15","2027-02-16","2027-02-18","2027-02-22","2027-02-23","2027-02-25","2027-03-01","2027-03-02",
            "2027-03-04","2027-03-08","2027-03-09","2027-03-11","2027-03-22","2027-03-23","2027-03-25","2027-03-29","2027-03-30"]
_F_WEEKS = [(11,[31,32,33]),(12,[34,35,36]),(13,[37,38,39]),(14,[40,41,42]),(15,[43,44]),(16,[45,46,47]),(17,[48])]
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = list(STU_DATES[_w]) + [(n, *_slot(s)) for n, s in zip(range(31, 49), _F_SLOTS)]
    STU_WEEKS[_w] = list(weeks_for(_w)) + _F_WEEKS
TOPICS["bristol"].update({
 11: ("Pet Care Guide: Sharing Equally", "Division as equal sharing + her guide, page 1", "#0047BA", []),
 12: ("Pet Care Guide: Fact Families", "Multiplication and division fact families + her guide, page 2", "#16A085", []),
 13: ("Pet Care Guide: Two-Step Supply Problems", "Two-step word problems + her guide, page 3", "#D35400", []),
 14: ("Pet Care Guide: Write the Guide", "Writing a how-to paragraph + finishing her guide", "#8E44AD", []),
 15: ("Showcase", "She presents her Pet Care Guide, then a first look at main idea", "#C9A84C", []),
 16: ("Main Idea and Key Details", "Nonfiction: main idea and details", "#DB2F30", []),
 17: ("Show What You Know: January to March", "Review of everything since January", "#C9A84C", []),
})
TOPICS["bailey"].update({
 11: ("Grandparents' Visit: Two-Digit × Two-Digit", "Multiplying two-digit numbers the standard way + her plan, page 1", "#0047BA", []),
 12: ("Grandparents' Visit: Estimate and Check", "Estimating products and checking answers + her plan, page 2", "#16A085", []),
 13: ("Grandparents' Visit: Multi-Step Budget Problems", "Multi-step word problems with money + her plan, page 3", "#D35400", []),
 14: ("Grandparents' Visit: Write the Plan", "Writing to inform from more than one source + finishing her plan", "#8E44AD", []),
 15: ("Showcase", "She presents her plan for the visit, then a first look at summarizing", "#C9A84C", []),
 16: ("Summarizing", "Summarize what she read", "#DB2F30", []),
 17: ("Show What You Know: January to March", "Review of everything since January", "#C9A84C", []),
})
# Day names for these weeks (build.py reads DAYNAMES first, then falls back to Learn it / Practice it / Prove it).
DAYNAMES = {11: ["Learn it","Practice it","Make it"], 12: ["Learn it","Practice it","Make it"], 13: ["Learn it","Practice it","Make it"],
            14: ["Learn it","Practice it","Make it"], 15: ["Showcase","Review"], 16: ["Learn it","Practice it","Prove it"], 17: ["Review"]}
WEEKS = list(WEEKS) + [(100 + w, ns) for w, ns in _F_WEEKS]   # day_in_week() finds a lesson's place by its lesson list; week numbers here are not shown

# ── Spring break project (Mar 13–21, 2027): the card follows Lesson 43 inside Week 15; shown at Lesson 44.
def _sisters_desc(show):
    return f"A project for spring break. Bristol is the Reporter and Bailey is the Editor; Mom, Dad, River and Cam are all in it. Follow the day-by-day plan. Present it at {show}."
_SPRING = (15, "spring.html", "The Simon Sisters' Spring Field Guide", "Sat, Mar 13 – Sun, Mar 21", "Lesson 44 · Mon, Mar 22 (Zoom)")
PROJECTS["bristol"] = PROJECTS["bailey"] = PROJECTS["bristol"] + [_SPRING + (_sisters_desc(_SPRING[4]),)]
for _w in ("bristol", "bailey"):
    PROJECT_AFTER_LESSON[_w] = dict(PROJECT_AFTER_LESSON[_w], **{"spring.html": 43})

# ── Dec 12, 2026: Bristol and Bailey — Mon Dec 14 CANCELED (family field trip). Jonathan's decision ("build it",
# "Mon Jan 4, shift all"): Lesson 10 moves to Tue Dec 15 (in person), Lesson 11 to Thu Dec 17 (in person, the last
# lesson before the winter break), Lesson 13 to Mon Jan 4 (Zoom, the first lesson back, with the Holiday Gazette),
# and every later lesson moves one lesson day later. Each unit is Mon (Zoom) / Tue / Thu inside one calendar week
# again. Lesson 19 now falls on Martin Luther King Jr. Day (Mon Jan 18). The Showcase (Lesson 43) moves from
# Thu Mar 11 to Mon Mar 22 (Zoom), after spring break; Lesson 48 moves from Tue Mar 30 to Thu Apr 1, 2027.
# Lessons 10, 11 and 13 are rewritten for their new days (bb_dec12_shift.py). Lessons 14–48 still carry the wording
# of their old days, so they are held (PENDING): their cards show the date and title only until each one is rewritten.
# When they are rewritten: the Lesson 13 Practice, Packet and reading lesson belong on the Lesson 14 list (Tue night
# and Wed); the Martin Luther King Jr. Day text moves from Lesson 20 to Lesson 19; the spring break card and the
# Spring Field Guide presentation need a new home around Lessons 42–44 (below they follow Lesson 42 and are shown
# at Lesson 44, Tue Mar 23, in person). Tuesday night and Wednesday after Lesson 14 would then carry two Practices,
# four packet pages and two reading lessons: move the Lesson 14 Packet to the Lesson 15 list.
_G_ORDER = [10, 11] + list(range(13, 49))
_G_SLOTS = ["2026-12-15", "2026-12-17",
            "2027-01-04", "2027-01-05", "2027-01-07", "2027-01-11", "2027-01-12", "2027-01-14", "2027-01-18", "2027-01-19", "2027-01-21",
            "2027-01-25", "2027-01-26", "2027-01-28", "2027-02-01", "2027-02-02", "2027-02-04", "2027-02-08", "2027-02-09", "2027-02-11",
            "2027-02-15", "2027-02-16", "2027-02-18", "2027-02-22", "2027-02-23", "2027-02-25", "2027-03-01", "2027-03-02", "2027-03-04",
            "2027-03-08", "2027-03-09", "2027-03-11", "2027-03-22", "2027-03-23", "2027-03-25", "2027-03-29", "2027-03-30", "2027-04-01"]
assert len(_G_ORDER) == len(_G_SLOTS) == 38
_G_NEW = {n: _slot(s) for n, s in zip(_G_ORDER, _G_SLOTS)}
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = [(r[0], *_G_NEW[r[0]]) if r[0] in _G_NEW else r for r in STU_DATES[_w]]
    PENDING[_w] = set(range(14, 49))
    # Lessons 11 and 42 are the last lessons of Weeks 4 and 14, so the break cards go between the weeks (no "after the break" header).
    PROJECT_AFTER_LESSON[_w] = {}
PENDING_NOTE = "The plan for this lesson is being updated for its new day. It will be posted before the lesson."
def _relabel(p, show, desc_fn, wk):
    return (wk,) + p[1:4] + (show, desc_fn(show))
PROJECTS["bristol"] = PROJECTS["bailey"] = [
    _relabel(p, "Lesson 13 · Mon, Jan 4 (Zoom)", _simon_desc, 4) if p[1] == "holiday.html"
    else _relabel(p, "Lesson 44 · Tue, Mar 23", _sisters_desc, 14) if p[1] == "spring.html" else p
    for p in PROJECTS["bristol"]]

# ── Dec 13, 2026 (Sunday weekly run): HALT and SHIFT for Bailey and for Ethan (halt rule). Bristol moves on (no change).
# Bailey: Lesson 9 Show What You Know 80 on Thu Dec 10 (needs 90); Lesson 9 Practice and Pathways Week 12 Reading have no
# score; reading skill check 8 of 10. Tue Dec 15 is a catch-up (c6 in data/catchup.json). Her lessons now run one lesson
# day behind Bristol's: L10 Thu Dec 17 (last lesson before the winter break), L11 Mon Jan 4 (Zoom, first lesson back,
# Holiday Gazette), L13 Tue Jan 5, L14 Thu Jan 7 ... L42 Mon Mar 22 (Zoom, after spring break), L48 Mon Apr 5 (Zoom).
# Lessons 10, 11 and 13 were written for their Dec 12 days (Tue / Thu / Mon Zoom), so they are held (PENDING) with the
# rest until rewritten after her Tue Dec 15 result: Lesson 10 then needs Lesson 11's break list, Lesson 11 needs Lesson
# 13's welcome-back opening (Holiday Gazette), Lesson 13 the Tuesday wording. The Holiday Gazette card follows her
# Lesson 10; the spring break card follows her Lesson 41 (Thu Mar 11). The shared projects/holiday.html still says
# "Lesson 13 on Monday, January 4": the date is right for both girls, the lesson number is Bristol's.
_H_ORDER = [10, 11] + list(range(13, 49))
_H_SLOTS = _G_SLOTS[1:] + ["2027-04-05"]
assert len(_H_ORDER) == len(_H_SLOTS) == 38
_H_NEW = {n: _slot(s) for n, s in zip(_H_ORDER, _H_SLOTS)}
STU_DATES["bailey"] = [(r[0], *_H_NEW[r[0]]) if r[0] in _H_NEW else r for r in STU_DATES["bailey"]]
PENDING["bailey"] = {10, 11} | set(range(13, 49))
PROJECT_AFTER_LESSON["bailey"] = {"holiday.html": 10, "spring.html": 41}
PROJECTS["bailey"] = [
    _relabel(p, "Lesson 11 · Mon, Jan 4 (Zoom)", _simon_desc, p[0]) if p[1] == "holiday.html"
    else _relabel(p, "Lesson 43 · Tue, Mar 23", _sisters_desc, p[0]) if p[1] == "spring.html" else p
    for p in PROJECTS["bristol"]]

# Ethan: no Lesson 3 Show What You Know score and nothing from the Lesson 3 list since Wed Dec 9; skill check Form A
# (multiplying big numbers) 5 of 10. Wed Dec 16 is a catch-up (c4, last class before the break, carries the Winter Games).
# Lessons 4–16 each move one week later (no lesson Wed Mar 17, spring break): L4 Jan 6 ... L13 Mar 10, L14 Mar 24,
# L15 Mar 31, L16 Apr 7. The Winter Games card now follows Week 8 (Lesson 3 and the catch-up) and is presented at
# Lesson 4. Lessons 4 and 5 are held (PENDING) until rewritten: Lesson 4 still says it is the last lesson before the
# break and hands out the Winter Games; Lesson 5 opens with the Record Book. Lessons 6–16 keep their content.
_E2 = ["2027-01-06", "2027-01-13", "2027-01-20", "2027-01-27", "2027-02-03", "2027-02-10", "2027-02-17",
       "2027-02-24", "2027-03-03", "2027-03-10", "2027-03-24", "2027-03-31", "2027-04-07"]
_E2_NEW = dict(zip(range(4, 17), _E2))
STU_DATES["ethan"] = [(r[0], _E2_NEW[r[0]], "Wed", "In person") if r[0] in _E2_NEW else r for r in STU_DATES["ethan"]]
PROJECTS["ethan"] = [(8,) + p[1:4] + ("Lesson 4 · Wed, Jan 6", _ethan_desc("Lesson 4 · Wed, Jan 6")) if p[1] == "ethan-holiday.html" else p
                     for p in PROJECTS["ethan"]]
PENDING["ethan"] = {4, 5}

# ── Dec 16, 2026: Ethan's Wed Dec 16 class was canceled by Jonathan (c4 is now a canceled card; bb_dec16_ethan_cancel.py).
# The Dec 13 one-week shift went live Dec 16 on his "go live". Lessons 13, 14 and 15 are held with 4 and 5 until rewritten:
# spring break (Mar 13-21, no lesson Mar 17) now falls after Lesson 13, not Lesson 14, so Lesson 13 needs the spring
# break line, Lesson 14 the welcome-back opening, and Lesson 15 loses it (its Checkpoint day moves to Mon Apr 5).
PENDING["ethan"] = {4, 5, 13, 14, 15}

# ── Dec 16, 2026 (later the same morning): the wording edits are done (bb_dec16_ethan_reword.py), so Ethan's holds are
# released. Lesson 4 opens with the Record Book (first lesson back), Lesson 5 opens with a carries warm-up, Lesson 13
# carries the spring break line, Lesson 14 the welcome back, Lesson 15 neither. No teaching content changed.
PENDING["ethan"] = set()

# ── Dec 16, 2026: Bristol and Bailey. Tue Dec 15 was NOT HELD (Jonathan's emergency). His decision Dec 15, 8:12 PM:
# Lesson 10 is Thu Dec 17 for both girls (in person, the last lesson before the winter break). Bristol now follows the
# same dates as Bailey's Dec 13 plan: L11 Mon Jan 4 (Zoom, first lesson back, Holiday Gazette), L13 Tue Jan 5 ...
# L48 Mon Apr 5. Dec 15 is a "no class" card for each girl (c6; bb_dec16_simon_shift.py), which also re-words
# Lesson 10's task list and wrap-up for its new day, so Lesson 10 is released. Lesson 11 and Lessons 13-48 are held
# (PENDING) until rewritten: Lesson 11 still reads as a Thursday in-person lesson before the break.
STU_DATES["bristol"] = [(r[0], *_H_NEW[r[0]]) if r[0] in _H_NEW else r for r in STU_DATES["bristol"]]
for _w in ("bristol", "bailey"):
    PENDING[_w] = {11} | set(range(13, 49))
PROJECT_AFTER_LESSON["bristol"] = dict(PROJECT_AFTER_LESSON["bailey"])
PROJECTS["bristol"] = PROJECTS["bailey"]

# ── Dec 17, 2026: Bristol and Bailey. Thu Dec 17 was held on Zoom as a catch-up day; Lesson 10 was NOT taught (Jonathan,
# Dec 17). Mon Dec 21 and Tue Dec 22 are catch-up lessons on Zoom. Cards c7, c8, c9 in data/catchup.json
# (bb_dec17_simon_catchup.py). Lesson 10 moves to Mon Jan 4 (Zoom, first lesson back, Holiday Gazette), Lesson 11 to
# Tue Jan 5, Lesson 13 to Thu Jan 7 ... Lesson 48 to Tue Apr 6. Lesson 10 was worded for Thu Dec 17 (last lesson before
# the break), so it is held (PENDING) again with Lesson 11 and Lessons 13-48 until each is rewritten for its new day.
# The Holiday Gazette card follows Lesson 9 and the catch-up cards; the spring break card follows Lesson 40 (Thu Mar 11).
_I_SLOTS = _H_SLOTS[1:] + ["2027-04-06"]
assert len(_H_ORDER) == len(_I_SLOTS) == 38 and _I_SLOTS[0] == "2027-01-04"
_I_NEW = {n: _slot(s) for n, s in zip(_H_ORDER, _I_SLOTS)}
PROJECTS["bristol"] = PROJECTS["bailey"] = [
    _relabel(p, "Lesson 10 · Mon, Jan 4 (Zoom)", _simon_desc, p[0]) if p[1] == "holiday.html"
    else _relabel(p, "Lesson 42 · Tue, Mar 23", _sisters_desc, p[0]) if p[1] == "spring.html" else p
    for p in PROJECTS["bailey"]]
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = [(r[0], *_I_NEW[r[0]]) if r[0] in _I_NEW else r for r in STU_DATES[_w]]
    PENDING[_w] = {10, 11} | set(range(13, 49))
    PROJECT_AFTER_LESSON[_w] = {"holiday.html": 9, "spring.html": 40}

# ── Dec 17, 2026 (later): Lessons 10, 11 and 13 are rewritten for the first week back (bb_dec17_simon_jan_week.py):
# Lesson 10 Mon Jan 4 on Zoom with the Holiday Gazette welcome back, Lesson 11 Tue Jan 5 in person, Lesson 13 Thu Jan 7
# in person. Their holds are released. Lessons 14-48 stay held until rewritten.
for _w in ("bristol", "bailey"):
    PENDING[_w] = set(range(14, 49))

# ── Dec 29, 2026: Bristol and Bailey. Mon Dec 21 and Tue Dec 22 were not held; no break work expected (Jonathan, Dec 29).
# Lesson 10 (Mon Jan 4) is the welcome back, picking up from Dec 17 (bb_dec29_simon_restart.py). Lessons 14-16 (week of
# Jan 11) rewritten (bb_dec29_simon_jan11.py): no Gazette or break references; Bailey's Lesson 15 reteaches character
# actions and resolution; Lesson 16 (Thu Jan 14) opens with each girl's Form B skill check. Holds on 14-16 released.
for _w in ("bristol", "bailey"):
    PENDING[_w] = set(range(17, 49))
# Dec 29 (review fix): the Holiday Gazette card reads as optional; no break work is expected.
PROJECTS["bristol"] = PROJECTS["bailey"] = [
    p[:4] + ("Lesson 10 · Mon, Jan 4 (Zoom), optional",
             "An optional family project for the break. Mom, Dad, Bristol, Bailey, River and Cam are all in it. "
             "If you made any pages, you can show one at Lesson 10 · Mon, Jan 4 (Zoom).") + p[6:]
    if p[1] == "holiday.html" else p for p in PROJECTS["bailey"]]

# ── Dec 29, 2026 (later): Lessons 17-48 brought in line with their real dates (bb_dec29_simon_jan_feb_dates.py: MLK Day
# in Lesson 17, Presidents' Day in Lesson 29; bb_dec29_simon_spring_break.py: the Spring Field Guide launches in Lesson 40,
# Thu Mar 11, and is shown in Lesson 41, Mon Mar 22). All holds released.
PROJECTS["bristol"] = PROJECTS["bailey"] = [
    p[:4] + ("Lesson 41 · Mon, Mar 22 (Zoom)",
             "A project for spring break. Bristol is the Reporter and Bailey is the Editor; Mom, Dad, River and Cam are all in it. "
             "Follow the day-by-day plan. Show it at Lesson 41 · Mon, Mar 22 (Zoom).") + p[6:]
    if p[1] == "spring.html" else p for p in PROJECTS["bailey"]]
for _w in ("bristol", "bailey"):
    PENDING[_w] = set()

# ── Dec 31, 2026: April–May build (plan approved by Jonathan Dec 31: "Approved, build it"; stop at the calendar's last
# regular lessons, Thu May 20 for Bristol and Bailey and Wed May 19 for Ethan).
# Bristol and Bailey, Lessons 49–67: L49 Thu Apr 8 (in person) launches the spring unit; then Mon (Zoom) / Tue / Thu weeks.
# Weeks 22–23 are project weeks (Bristol: The Simon Family Garden; Bailey: The Peace River Camping Trip):
# Mon Learn it / Tue Practice it / Thu Make it. Week 24: Mon May 17 (Zoom) get ready, Tue May 18 Showcase,
# Thu May 20 Show What You Know: April to May (last lesson of the school year).
_J_SLOTS = ["2027-04-08", "2027-04-12", "2027-04-13", "2027-04-15", "2027-04-19", "2027-04-20", "2027-04-22",
            "2027-04-26", "2027-04-27", "2027-04-29", "2027-05-03", "2027-05-04", "2027-05-06",
            "2027-05-10", "2027-05-11", "2027-05-13", "2027-05-17", "2027-05-18", "2027-05-20"]
assert len(_J_SLOTS) == 19
_J_WEEKS = [(18, [49]), (19, [50, 51, 52]), (20, [53, 54, 55]), (21, [56, 57, 58]), (22, [59, 60, 61]),
            (23, [62, 63, 64]), (24, [65, 66, 67])]
for _w in ("bristol", "bailey"):
    STU_DATES[_w] = list(STU_DATES[_w]) + [(n, *_slot(s)) for n, s in zip(range(49, 68), _J_SLOTS)]
    STU_WEEKS[_w] = list(weeks_for(_w)) + _J_WEEKS
MF23 = MF + "world{w}/lesson{n}.html"                                     # Grades 2–3 Worlds 5–8 (Fraction Forest … Word Problem Wilds)
MF45 = {5: "World%205%20-%20Decimal%20Docks/MathFoundations_DecimalDocks_Lesson{n}.html",
        6: "World%206%20-%20Measurement%20Mesa/MathFoundations_MeasurementMesa_Lesson{n}.html",
        7: "World%207%20-%20Geometry%20Grove/MathFoundations_GeometryGrove_Lesson{n}.html",
        8: "World%208%20-%20Coordinate%20Cove/MathFoundations_CoordinateCove_Lesson{n}.html"}
TOPICS["bristol"].update({
 18: ("Our Garden: Fractions Are Equal Parts", "Fractions name equal parts + the Simon Family Garden begins", "#27AE60", []),
 19: ("Fractions on a Number Line", "Unit fractions, fractions on a number line, fractions equal to 1", "#0047BA", []),
 20: ("Compare and Match Fractions", "Comparing fractions and equivalent fractions", "#16A085", []),
 21: ("Poems and Picture Words", "Reading poems: rhyme, rhythm, describing and figurative words", "#8E44AD", []),
 22: ("Garden Project: Fence and Soil", "Perimeter and area + her garden plan, page 1", "#D35400", []),
 23: ("Garden Project: Time, Measuring and Our Plant Plot", "Time, elapsed time, measuring and a line plot + her garden plan, page 2 and an opinion paragraph", "#DB2F30", []),
 24: ("Showcase and Show What You Know: April to May", "She presents her garden plan; review of April and May", "#C9A84C", []),
})
TOPICS["bailey"].update({
 18: ("Camping Trip: Decimals to Thousandths", "Decimal place value, reading, comparing and rounding decimals + the Peace River Camping Trip begins", "#27AE60", []),
 19: ("Adding and Subtracting Decimals", "Adding and subtracting decimals, money and measurements", "#0047BA", []),
 20: ("Adding and Subtracting Fractions", "Equivalent fractions; adding and subtracting fractions and mixed numbers with unlike denominators", "#16A085", []),
 21: ("Figurative Language and Theme", "Similes, metaphors, personification; theme in poems and stories", "#8E44AD", []),
 22: ("Camping Project: Scaling the Recipes", "Multiplying fractions and decimals + her trip plan, page 1", "#D35400", []),
 23: ("Camping Project: Cooler, Map and My Argument", "Volume, the coordinate plane and an argument paragraph + her trip plan, page 2", "#DB2F30", []),
 24: ("Showcase and Show What You Know: April to May", "She presents her trip plan; review of April and May", "#C9A84C", []),
})
DAYNAMES.update({18: ["Learn it"], 19: ["Learn it", "Practice it", "Prove it"], 20: ["Learn it", "Practice it", "Prove it"],
                 21: ["Learn it", "Practice it", "Prove it"], 22: ["Learn it", "Practice it", "Make it"],
                 23: ["Learn it", "Practice it", "Make it"], 24: ["Get ready", "Showcase", "Review"]})
WEEKS = list(WEEKS) + [(100 + w, ns) for w, ns in _J_WEEKS]

# Ethan, Lessons 17–22 (Wednesdays, in person), Pathways Grades 4–5 Weeks 22–27. Lesson 22 (May 19) is the last lesson of the year.
STU_DATES["ethan"] = list(STU_DATES["ethan"]) + [(17, "2027-04-14", "Wed", "In person"), (18, "2027-04-21", "Wed", "In person"),
    (19, "2027-04-28", "Wed", "In person"), (20, "2027-05-05", "Wed", "In person"), (21, "2027-05-12", "Wed", "In person"),
    (22, "2027-05-19", "Wed", "In person")]
STU_WEEKS["ethan"] = list(STU_WEEKS["ethan"]) + [(22, [17]), (23, [18]), (24, [19]), (25, [20]), (26, [21]), (27, [22])]
TOPICS["ethan"].update({
 22: ("Ship Day in Duluth Harbor", "Measurement conversions and multistep problems + firsthand and secondhand accounts (Pathways Week 22)", "#2E86DE", []),
 23: ("The Tide Pool Survey", "Line plots with fractions + figurative language and word choice (Pathways Week 23)", "#10AC84", []),
 24: ("The Bridge Design Studio", "Classifying two-dimensional figures + character change and inference (Pathways Week 24)", "#8E44AD", []),
 25: ("Unit 5 Checkpoint", "Review of Weeks 21–24", "#C9A84C", []),
 26: ("The Motor City Robot Rally", "Numerical expressions and order of operations + myths and allusions (Pathways Week 26)", "#E67E22", []),
 27: ("The Planetarium Number Hunt", "Powers of 10 and exponents + mystery stories (Pathways Week 27)", "#16A085", []),
})
