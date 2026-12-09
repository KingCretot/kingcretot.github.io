import json, re, math
OUT='/home/claude/bb-src/_build/building-blocks/data/'
def F(q,answers,why,no,hint=None,ph="Type a number",visual=None):
    d={"type":"fill","q":q,"answers":[str(a) for a in (answers if isinstance(answers,list) else [answers])],"why":why,"no":no}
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
def G(g,e,emoji="🦴",label=None):
    d={"kind":"groups","groups":g,"each":e,"emoji":emoji}
    if label: d["label"]=label
    return d
def NL(jump,jumps): return {"kind":"numberline","start":0,"jump":jump,"jumps":jumps}
def box(t): return '<span style="display:block;border:2px solid #9aa3b2;border-radius:10px;padding:8px 12px;margin:6px 0 2px;font-size:17px;line-height:1.5">'+t+'</span>'
def D(total,by):
    assert total%by==0 and total//by<=10 and by<=10, (total,by)
    return total//by
# ---- spelling: bowl coat tail play chain grow
SPW={"bowl":("🥣","b _ _ l","<b>bowl</b>: <b>ow</b> says long o. Here it comes before the <b>l</b>.","The long o team in this word is o and w. Then comes l.","The missing letters are o and w."),
     "coat":("🧥","c _ _ t","<b>coat</b>: the <b>oa</b> team says long o. It is in the middle.","The long o sound is in the middle. Which team goes in the middle?","The missing letters are o and a."),
     "tail":("🐕","t _ _ l","<b>tail</b>: the <b>ai</b> team says long a. It is in the middle.","The long a sound is in the middle. Which team goes in the middle?","The missing letters are a and i."),
     "play":("🎾","pl _ _","<b>play</b>: the <b>ay</b> team says long a. It is at the end.","The long a sound is at the end. Which team goes at the end?","The missing letters are a and y."),
     "chain":("⛓️","ch _ _ n","<b>chain</b>: <b>ch</b>, then the <b>ai</b> team in the middle, then <b>n</b>.","The long a sound is in the middle. Which team goes in the middle?","The missing letters are a and i."),
     "grow":("🌱","gr _ _","<b>grow</b>: the <b>ow</b> team says long o. It is at the end.","The long o sound is at the end. Which team goes at the end?","The missing letters are o and w.")}
START={"bowl":"b","coat":"c","tail":"t","play":"pl","chain":"ch","grow":"gr"}
TEAM={"bowl":"ow","coat":"oa","tail":"ai","play":"ay","chain":"ai","grow":"ow"}
def SP(word,sent,frame=True,ph="Type the word"):
    e,fr,why,no,hint=SPW[word]
    assert "____" in sent
    if frame: return F(e+" "+sent+" <i>("+fr+")</i>",word,why,no,hint,ph)
    return F(e+" "+sent,word,why,"Say it slowly. Listen for the long sound. Which team spells it?","It starts with <b>"+START[word]+"</b>. The team is <b>"+TEAM[word]+"</b>.",ph)
def JN(sent,ans,why,say=False):
    assert "____" in sent and ans in ("and","but","so")
    v="Say" if say else "Type"
    ph="Say it" if say else "and, but or so"
    if ans=="so":
        return F("Which word shows <b>why</b> it happened? "+v+" <b>and</b>, <b>but</b> or <b>so</b>.<br>"+sent,"so",why,"And can work, but one word shows why. Which one?","One part tells why the other part happened.",ph)
    if ans=="but":
        return F("Join them. "+v+" <b>and</b>, <b>but</b> or <b>so</b>.<br>"+sent,"but",why,"Read it out loud with each word. Which one makes sense?","The second part is a change or a surprise.",ph)
    return F("Join them. "+v+" <b>and</b>, <b>but</b> or <b>so</b>.<br>"+sent,"and",why,"Read it out loud with each word. Which one makes sense?","The second part just adds one more thing.",ph)
def strip(x): return re.sub(r"\s+"," ",re.sub("<[^>]+>","",re.sub(r"<br\s*/?>"," ",str(x)))).strip()
def est_page(pg):
    h=0.75
    for s in pg:
        d=s.get("directions","")
        m=re.search(r'<span style="display:block.*?</span>',d)
        plain=strip(re.sub(r'<span style="display:block.*?</span>','',d))
        h+=0.45+0.24*math.ceil(len(plain)/85) if plain else 0.45
        if m: h+=0.3+0.27*(math.ceil(len(strip(m.group(0)))/80)+1)
        for it in s["items"]:
            t=it["type"]; tx=strip(it.get("text",""))
            h+=0.12+(0.27*math.ceil(len(tx)/80) if tx else 0)
            if t in("problem","write","fill"): h+=0.5*int(it.get("lines",1 if t=="fill" else 3))
            elif t=="draw": h+=it.get("height",1.6)+0.05+0.5*int(it.get("lines",0))
            elif t=="choice": h+=0.3
            elif t=="bank": h+=0.4
    return round(h,2)
def save(L):
    p=OUT+"bristol_L%02d.json"%L["n"]
    json.dump(L,open(p,"w"),ensure_ascii=False,indent=1); print("wrote",p)
    print("packet est (in):",[est_page(pg) for pg in L["packet"]["pages"]])
