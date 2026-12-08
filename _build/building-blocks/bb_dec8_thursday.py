"""Dec 8, 2026 (evening): Bristol and Bailey, pages re-matched to what happened on Tue Dec 8 and to Thu Dec 10.
Tue Dec 8 was on Zoom. Both girls did the Lesson 9 class lesson. Bristol's big-words tool and Pathways Week 12 Reading
did not happen and move to Thursday. Thursday opens with the Form A skill check for each girl. Run once."""
import json
P = "data/"
def load(f): return json.load(open(P + f, encoding="utf-8"))
def save(f, d): json.dump(d, open(P + f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
BAKERY = '<a href="https://kingcretot.github.io/KCE_Pathways_Curriculum/grade3/week12/reading.html" target="_blank"><b>Pathways Week 12 Reading: A Night at the Bakery</b></a>'

# ── Bristol, Lesson 9 card (Thu Dec 10)
d = load("bristol_L09.json")
old = "Bristol <b>starts this lesson on Tue, Dec 8</b>, in class with Jonathan, and finishes it on Thu, Dec 10. "
assert d["card"]["desc"].startswith(old)
rest = d["card"]["desc"][len(old):].replace(" It is in person: she builds each story with beans on the table.", "")
d["card"]["desc"] = ("Bristol did the <b>class lesson on Tue, Dec 8</b>, on Zoom with Jonathan. On <b>Thu, Dec 10</b>, in person, "
    "she starts with a short <b>skill check</b> on paper: multiplication and division facts. Next she learns one tool for big words: "
    "<b>cover it, chunk it, blend it</b>. Then Jonathan reads <b>A Night at the Bakery</b> out loud and she answers the Pathways Week 12 Reading questions. "
    "Last, they build the hard Lesson 9 stories with beans: <b>how many more</b> and <b>in all</b>. About the lesson: " + rest)
d["tasks"] = [
 'Before Thursday: do the <a href="lesson-09.html"><b>After-Class Lesson</b></a>. Pass <b>Show What You Know</b> with 85.',
 '<span data-ela></span>Thursday, in class with Jonathan: a skill check on paper, then big words, then the reading lesson ' + BAKERY + '. Jonathan reads the booklet out loud. You answer the questions. Aim for 85. If it is locked, type 1111.',
 d["tasks"][1], d["tasks"][2], d["tasks"][3],
 'Every day: read your book for <b>10 minutes</b>. Find one <b>clue</b> to tell Jonathan about.',
 d["tasks"][5],
]
assert "Friday" in d["tasks"][2] and "Saturday" in d["tasks"][3] and "Sunday" in d["tasks"][4] and "Monday" in d["tasks"][6]
d["also"].insert(0, {"label": "Pathways Week 12 Reading: A Night at the Bakery", "url": "https://kingcretot.github.io/KCE_Pathways_Curriculum/grade3/week12/reading.html", "ela": True,
  "how": "Do it on Thursday, in class with Jonathan (it is on your task list). Jonathan reads the booklet out loud. You answer the questions. Aim for 85 or more. If it is locked, type 1111."})
t = d["teacher"]
o1 = " STARTED TUE, DEC 8: you began this lesson in the last part of Tuesday's hour. On Thursday, pick up at the slide where you stopped and finish."
assert o1 in t["objective"]
t["objective"] = t["objective"].replace(o1, " TAUGHT TUE, DEC 8, ON ZOOM: she did the whole class lesson on your screen, in teaching mode, so no score was saved. "
  "THURSDAY, DEC 10, in person, in this order: (1) Form A skill check, on paper, on her own, untimed: 30 multiplication and division facts, pass 26. "
  "(2) 10 minutes on one tool for big words: cover it, chunk it, blend it. (3) Pathways Week 12 Reading, A Night at the Bakery: you read the booklet out loud, she answers on her laptop. "
  "(4) Lesson 9 again with beans, only the parts that were hard on Tuesday: how many more, in all with two amounts, saying the 3 questions in order, and making up an add story.")
t["notes"] = ("From Tuesday's recording (Dec 8, Zoom): she needed help with <b>how many more</b>, with <b>in all</b> when there are two amounts, with facts without the chart (8 × 6), "
  "with reading the problems on the screen, and with the order of the 3 questions. You gave her the After-Class Lesson for Tuesday night; look at her score before Thursday. "
  "The class slides below are the Tuesday lesson; on Thursday use only the story slides you need. " + t["notes"])
save("bristol_L09.json", d)

# ── Bailey, Lesson 9 card (Thu Dec 10)
d = load("bailey_L09.json")
old = "Bailey <b>starts this lesson on Tue, Dec 8</b>, in class with Jonathan, and finishes it on Thu, Dec 10. "
assert d["card"]["desc"].startswith(old)
d["card"]["desc"] = ("Bailey did the <b>class lesson on Tue, Dec 8</b>, on Zoom with Jonathan. On <b>Thu, Dec 10</b>, in person, "
    "she starts with a short <b>skill check</b> on paper: reading a story. Then she and Jonathan go back over Lesson 9 with beans and fact triangles, "
    "with extra time on <b>7 × 7</b> and <b>8 × 8</b>. About the lesson: " + d["card"]["desc"][len(old):])
d["tasks"] = [
 'Before Thursday: do the <a href="lesson-09.html"><b>After-class lesson</b></a>. It ends with <b>Show What You Know</b>. You need 90. If it is locked, type 1111.',
 'Before Thursday: do the <a href="practice-09.html"><b>Lesson 9 Practice</b></a>.',
 'Thursday, in class with Jonathan: a skill check on paper, then Lesson 9 with beans and fact triangles. Bring your three fact triangle cards.',
 'Friday: do <b>page 1</b> of the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>.',
 'Saturday: do <b>page 2</b> of the <a href="packet-09.html"><b>Lesson 9 Packet</b></a>.',
 d["tasks"][3],
 'Every day: read <i>How to Train Your Dragon</i> for 10 minutes. Find one new word to share on Monday.',
 d["tasks"][5],
]
assert "Sunday" in d["tasks"][5] and "Monday" in d["tasks"][7]
t = d["teacher"]
assert o1 in t["objective"]
t["objective"] = t["objective"].replace(o1, " TAUGHT TUE, DEC 8, ON ZOOM. THURSDAY, DEC 10, in person, in this order: "
  "(1) Form A skill check, on paper, on her own, untimed: Reading a Story, The Open Gate, 10 questions, pass 9. "
  "(2) The Lesson 8 check, if a 90 is not on record yet: paper first, on her own laptop. (3) Lesson 9 again with beans and fact triangles: 7 × 7 and 8 × 8, the fact families, and the words dividend, divisor and quotient.")
t["notes"] = ("From Tuesday's lesson (Dec 8, Zoom): you covered division as the undo of multiplication, fact families and the vocabulary. The facts she missed were <b>7 × 7</b> and <b>8 × 8</b>. "
  "You gave her the Lesson 9 Practice and the After-class lesson to do before Thursday. No Lesson 8 check score dated Dec 8 reached the dashboard or the score email, so her best on record is still 70. "
  "The class slides below are the Tuesday lesson; on Thursday use only the slides you need. " + t["notes"])
save("bailey_L09.json", d)

# ── Tue Dec 8 cards (c5)
c = load("catchup.json")
b = c["bristol"][4]; assert b["id"] == "c5"
b["mode"] = "Zoom"; b["ln"] = "Lesson 9 class lesson · on Zoom"; b["title"] = "Word Problem Detective with Jonathan"
b["goal"] = "I can ask the 3 detective questions about a word problem."
b["desc"] = ("Today was on <b>Zoom</b>. Bristol did the <b>Lesson 9 class lesson</b> (Word Problem Detective) with Jonathan: What is happening? Are there equal groups? Which operation? "
  "The big-words tool and <b>A Night at the Bakery</b> move to Thu, Dec 10, in person. Week 13 Reading waits.")
b["also"] = []
b["tasks"] = [
 'Tuesday night: do the <a href="lesson-09.html"><b>Lesson 9 After-Class Lesson</b></a>. Pass <b>Show What You Know</b> with 85.',
 'Tuesday night and Wednesday: read your book <b>out loud</b> to someone for <b>15 minutes</b>. Then tell what happened.',
 b["tasks"][3],
 'Your next lesson is <b>Thursday, in person</b>. It starts with a skill check on paper. Then big words and <b>A Night at the Bakery</b> with Jonathan. Bring your book.',
]
assert "Week 13" in b["tasks"][2]
b["teacher"]["decision"] = ("Thursday, in person: Form A skill check first, then cover it, chunk it, blend it, then Pathways Week 12 Reading with you reading the booklet, then the hard Lesson 9 stories with beans. "
  "From Thursday on, the chunk tool gets the first 10 minutes of every lesson. Week 13 Reading waits until Jonathan says. Her reading on her own is now in Reading Foundations.")
b = c["bailey"][4]; assert b["id"] == "c5"
b["mode"] = "Zoom"; b["ln"] = "Lesson 9 class lesson · on Zoom"; b["title"] = "Division Undoes Multiplication with Jonathan"
b["goal"] = "I can turn a division problem into a multiplication question."
b["desc"] = ("Today was on <b>Zoom</b>. Bailey did the <b>Lesson 9 class lesson</b> (Division Undoes Multiplication) with Jonathan: division as the undo of multiplication, fact families, "
  "and the words dividend, divisor and quotient. Thu, Dec 10 is in person and starts with a short skill check on paper.")
b["tasks"] = [
 'Before Thursday: do the <a href="practice-09.html"><b>Lesson 9 Practice</b></a> and the <a href="lesson-09.html"><b>Lesson 9 After-class lesson</b></a>. You need 90 on <b>Show What You Know</b>. If it is locked, type 1111.',
 b["tasks"][2], b["tasks"][3], b["tasks"][4],
 'Your next lesson is <b>Thursday, in person</b>. It starts with a skill check on paper. Bring your three fact triangle cards.',
]
assert "Fact vs. Opinion" in b["tasks"][1] and "Using Evidence" in b["tasks"][2]
b["teacher"]["decision"] = ("Thursday, in person: Form A skill check first. Then the Lesson 8 check if a 90 is not on record yet (best on record is 70). Then Lesson 9 again with beans and fact triangles, with 7 × 7 and 8 × 8.")
save("catchup.json", c)
print("ok")
# Applied after the first run (validate allows 7 tasks): Bailey's Friday and Saturday packet lines were merged into one.
