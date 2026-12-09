import json,re,sys,collections
from h import strip
D='/home/claude/bb-src/_build/building-blocks/data/'
def qs(L):
    out=[]
    for where,sl in (("teach",L["teach"]["slides"]),("after",L["slides"])):
        for i,s in enumerate(sl,1):
            for q in s.get("items",[]) if s["type"] in("tap","recall") else []: out.append((f"{where}{i}",q))
            for k,st in enumerate(s.get("sets",[]),1):
                for q in st: out.append((f"check{k}",q))
    for q in L["practice"]["questions"]: out.append(("practice",q))
    return out
allq=collections.defaultdict(list)
for n in sys.argv[1:]:
    L=json.load(open(D+f"bristol_L{n}.json")); zoom=(n=="32")
    txt=json.dumps(L,ensure_ascii=False)
    for bad in ("sister","Bailey","session","Amy","puddle","biscuit","Liz ","remainder"):
        for m in re.finditer(bad,txt): print(n,"WORD",bad,txt[max(0,m.start()-60):m.start()+40])
    for w,q in qs(L):
        allq[strip(q["q"])+("|"+strip(q["visual"].get("text","")) if q.get("visual") else "")].append(f"L{n}:{w}")
        if q.get("type")!="fill":
            assert q["no"][q["a"]] is None and all(x for i,x in enumerate(q["no"]) if i!=q["a"]),q["q"]
    # plan refs
    nums=[int(x) for p in L["teacher"]["plan"] for x in re.findall(r"\d+",re.search(r"Class slides? ([\d–]+)",p["do"]).group(1))]
    print(n,"teach slides",len(L["teach"]["slides"]),"plan refs",nums,"after slides",len(L["slides"]),"practice",len(L["practice"]["questions"]),"tasks",len(L["tasks"]))
    exp=[];
    for p in L["teacher"]["plan"]:
        r=[int(x) for x in re.findall(r"\d+",re.search(r"Class slides? ([\d–]+)",p["do"]).group(1))]
        exp+=list(range(r[0],r[-1]+1))
    assert exp==list(range(1,len(L["teach"]["slides"])+1)),exp
    for i,s in enumerate(L["teach"]["slides"],1):
        if zoom:
            def sv(o):
                if isinstance(o,dict):
                    for k,v in o.items():
                        if k!="notes": yield from sv(v)
                elif isinstance(o,list):
                    for v in o: yield from sv(v)
                elif isinstance(o,str): yield o
            for st in sv(s):
                for m in re.finditer(r"\b([Tt]ap|[Tt]yp(e|ing)|[Cc]lick)\b",st): print(n,"ZOOM teach",i,st[max(0,m.start()-50):m.start()+30])
    # long sentences in after-class/practice/packet
    def walk(o,path=""):
        if isinstance(o,dict):
            for k,v in o.items():
                if k in("notes",): continue
                walk(v,path+"/"+k)
        elif isinstance(o,list):
            for i,v in enumerate(o): walk(v,path+f"[{i}]")
        elif isinstance(o,str):
            for sent in re.split(r"(?<=[.!?])\s+",strip(o)):
                if len(sent.split())>15: print(n,"LONG",path,"::",sent)
    walk(L["slides"],"slides"); walk(L["practice"],"practice"); walk(L["packet"],"packet")
    keys=[k["item"] for k in L["teacher"]["packet_key"]]
    items=re.findall(r'(?:"text": "|&nbsp; )(\d+)\.',json.dumps(L["packet"]))
    print(n,"packet items",items,"keys",keys)
for k,v in allq.items():
    if len(v)>1: print("DUP",v,k[:90])
