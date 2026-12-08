"""Dec 8, 2026: fixes from the independent review of bb_dec8_thursday.py. Run once, after it."""
import json
P="data/"
def load(f): return json.load(open(P+f,encoding="utf-8"))
def save(f,d): json.dump(d,open(P+f,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
def rep(s,a,b):
    assert a in s,(a,s[:200]); return s.replace(a,b)
# Bristol L09
d=load("bristol_L09.json")
d["card"]["desc"]=rep(d["card"]["desc"],"About the lesson: Bristol learns","In Lesson 9 she learns")
d["tasks"][1]=rep(d["tasks"][1],"then big words, then the reading lesson","then big words, then Lesson 9 stories with beans, and the reading lesson")
d["tasks"][5]='Thursday, Friday, Saturday and Sunday: read your book for <b>10 minutes</b> each day. Find one <b>clue</b> to tell Jonathan about.'
t=d["teacher"]
t["notes"]=("THURSDAY TIMING: 0:00–0:12 skill check · 0:12–0:22 big words · 0:22–0:42 A Night at the Bakery · 0:42–0:58 Lesson 9 stories with beans · last 2 minutes: the task list and the Lesson 9 Packet. "
  "The plan table on this page is Tuesday's class lesson. The After-Class Lesson was due before Thursday, not Thursday night. ")+t["notes"]
save("bristol_L09.json",d)
# Bailey L09
d=load("bailey_L09.json")
d["card"]["desc"]=rep(d["card"]["desc"],"About the lesson: Bailey learns","In Lesson 9 she learns")
d["card"]["desc"]=rep(d["card"]["desc"],"In the class lesson, in person, she shares beans both ways on the table","In the class lesson she shares beans both ways")
d["tasks"][2]=rep(d["tasks"][2]," Bring your three fact triangle cards."," Bring your book.")
d["tasks"][5]='Thursday, Friday, Saturday and Sunday: read <i>How to Train Your Dragon</i> for 10 minutes each day. Find one new word to share on Monday.'
t=d["teacher"]
t["notes"]=("THURSDAY TIMING: 0:00–0:15 skill check · 0:15–0:30 the Lesson 8 check, only if a 90 is not on record · then Lesson 9 with beans and fact triangles to 0:58 · last 2 minutes: the task list and the Lesson 9 Packet. "
  "The plan table on this page is Tuesday's class lesson. The task list has changed: the Practice and the After-class lesson were due before Thursday; the Packet is Friday and Saturday. ")+t["notes"]
save("bailey_L09.json",d)
# Tue Dec 8 cards and Mon Dec 7 cards
c=load("catchup.json")
b=c["bristol"][4]
b["buttons"]=[["▶ Lesson 9 After-Class Lesson","lesson-09.html","b1"]]
T=b["teacher"]
T["objective"]="What happened: the lesson was on Zoom. She did the whole Lesson 9 class lesson (Word Problem Detective) on your screen, in teaching mode, so no score was saved. The big-words tool and Pathways Week 12 Reading did not happen and move to Thu, Dec 10."
T["materials"]=["Nothing to prepare: this lesson is done. Thursday's plan is on the Lesson 9 teacher page."]
T["plan"]=[["Tue, Dec 8","Done on Zoom","Lesson 9 class lesson, all of it. She needed help with how many more, in all with two amounts, facts without the chart, reading the screen, and the order of the 3 questions."],
           ["Tue night","Homework you gave","The Lesson 9 After-Class Lesson."]]
m=c["bristol"][3]
m["desc"]=rep(m["desc"],"starts Tue, Dec 8, in class with Jonathan","is Tue, Dec 8, with Jonathan")
m["tasks"]=[x.replace("<b>Tuesday, in person</b>","<b>Tuesday</b>").replace("starts <b>Tuesday, in class</b> with Jonathan","is <b>Tuesday</b>, with Jonathan") for x in m["tasks"]]
b=c["bailey"][4]
b["buttons"]=[["▶ Lesson 9 After-class lesson","lesson-09.html","b1"],["✏️ Lesson 9 Practice","practice-09.html","b2"]]
b.pop("teach",None)
b["tasks"][4]=rep(b["tasks"][4]," Bring your three fact triangle cards."," Bring your book.")
T=b["teacher"]
T["objective"]="What happened: the lesson was on Zoom. She did the Lesson 9 class lesson (Division Undoes Multiplication): division as the undo of multiplication, fact families and the vocabulary. No Lesson 8 check score dated Dec 8 is on record."
T["materials"]=["Nothing to prepare: this lesson is done. Thursday's plan is on the Lesson 9 teacher page."]
T["plan"]=[["Tue, Dec 8","Done on Zoom","Lesson 9 class lesson. Facts she missed: 7 × 7 and 8 × 8."],
           ["Before Thu","Homework you gave","The Lesson 9 Practice and the Lesson 9 After-class lesson."]]
m=c["bailey"][3]
m["desc"]=rep(m["desc"],"She retakes the Lesson 8 check on Tuesday, in person. After the check she starts Lesson 9 in class.","Her next lesson is Tuesday.")
m["tasks"]=[x.replace("<b>Tuesday, in person</b>","<b>Tuesday</b>").replace(" You retake the Lesson 8 check with Jonathan.","") for x in m["tasks"]]
save("catchup.json",c); print("ok")
