import json,sys
from h import *
OUT='/home/claude/bb-src/_build/building-blocks/data/'
BOOK='<i>How to Train Your Dragon</i>'
def F(q,answers,why,no,hint=None,ph=None,vis=None):
    d={"type":"fill","q":q,"answers":[str(a) for a in answers],"why":why,"no":no}
    if hint: d["hint"]=hint
    if ph: d["placeholder"]=ph
    if vis: d["visual"]=vis
    return d
def M(q,choices,a,why,no,vis=None):
    assert len(no)==len(choices) and no[a] is None and all(x for i,x in enumerate(no) if i!=a), q
    assert len(set(choices))==len(choices), q
    d={"q":q,"choices":choices,"a":a,"why":why,"no":no}
    if vis: d["visual"]=vis
    return d
SAY="Say it. Jonathan types."
def first_partial(a,b): return trace(a,b)[0]['partial']
def LD(a,b,zoom=False,need_good=False,lead=None,blankvis=True):
    q,r=dv(a,b)
    if need_good: assert good(a,b),(a,b)
    rb=rnd(b)
    lead=lead or ("Use long division on your paper" if zoom else "Use long division")
    return F(f"{lead}: <b>{n(a)} ÷ {b}</b> = ____ &nbsp; (use R if there is a remainder)", RA(q,r),
      f"{n(a)} ÷ {b} = {n(q)}{' R '+str(r) if r else ''}. Check: {chk(a,b)}.",
      "Go one step at a time: round the divisor, estimate the digit, multiply by the real divisor, subtract and compare.",
      hint=f"Start: about how many {rb}s fit in {first_partial(a,b)}?",
      ph=(SAY if zoom else "like 12 R 3"),
      vis={"kind":"longdiv","text":ld(a,b)} if blankvis else None)
def nums(x): return [str(x)]+([f'{x:,}'] if x>=1000 else [])
def passage(t): return {"kind":"passage","text":t}
def withvis(items,v):
    for it in items: it["visual"]=v
    return items
# spelling
SP={ "planned":("plan","n","ed"),"shopping":("shop","p","ing"),"stopped":("stop","p","ed"),"dropped":("drop","p","ed"),
     "grabbed":("grab","b","ed"),"running":("run","n","ing"),"sitting":("sit","t","ing"),"hopping":("hop","p","ing")}
def spell(word,clue,parts=True,zoom=False):
    base,dbl,end=SP[word]
    q=clue+(f" &nbsp; ({base} + {end})" if parts else "")
    return F(q,[word],f"<b>{base}</b> has a short vowel and ends in one consonant, so double the <b>{dbl}</b>: {base} + {dbl} + {end} = <b>{word}</b>.",
      f"Say the base word: {base}. Short vowel, one consonant at the end. Double the {dbl}, then add -{end}.",
      hint=f"It has two {dbl}'s: <b>{base}{dbl}</b>…", ph=(SAY if zoom else None))
def save(L):
    p=OUT+f"bailey_L{L['n']}.json"
    json.dump(L,open(p,'w'),ensure_ascii=False,indent=1); print('wrote',p)
