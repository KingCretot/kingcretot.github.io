import json
OUT='/home/claude/bb-src/_build/building-blocks/data/'
def F(q,answers,why,no,hint=None,ph="Type the word",visual=None):
    d={"type":"fill","q":q,"answers":answers if isinstance(answers,list) else [answers],"why":why,"no":no}
    if hint: d["hint"]=hint
    d["placeholder"]=ph
    if visual: d["visual"]=visual
    return d
def M(q,choices,a,why,no,visual=None):
    no=list(no); no.insert(a,None)
    assert len(no)==len(choices),q
    d={"q":q,"choices":choices,"a":a,"why":why,"no":no}
    if visual: d["visual"]=visual
    return d
def P(t): return {"kind":"passage","text":t}
def box(t): return '<span style="display:block;border:2px solid #9aa3b2;border-radius:10px;padding:8px 12px;margin:6px 0 2px;font-size:17px;line-height:1.5">'+t+'</span>'
TOPIC3="Type <b>sharing</b>, <b>truth</b> or <b>trying</b>."
def topic(q,ans,why,visual=None,say=False,ph="Type the word"):
    alts={"sharing":["sharing","share","sharing."],"truth":["truth","the truth","truth."],"trying":["trying","try","trying."]}[ans]
    return F(q+" "+(TOPIC3.replace("Type","Say") if say else TOPIC3)+" ____",alts,why,"Ask: what is the story mostly about? Pick one word.","Look at what the character did. Which word fits?",ph,visual)
def TL(text,ans,ph="topic or lesson",say=False):
    why="<b>"+text+"</b> is "+("just one word. It is a <b>topic</b>." if ans=="topic" else "a whole sentence. It tells what we learn. It is a <b>lesson</b>.")
    return F("<b>"+text+"</b><br>Is this a topic or a lesson? "+("Say" if say else "Type")+" <b>topic</b> or <b>lesson</b>. ____",[ans,"a "+ans],why,"A topic is one word. A lesson is a whole sentence.","Count the words. Is it one word, or a whole sentence?",ph)
def save(L):
    p=OUT+"bristol_L%02d.json"%L["n"]
    json.dump(L,open(p,"w"),ensure_ascii=False,indent=1); print("wrote",p)
