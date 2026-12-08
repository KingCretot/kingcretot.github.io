import json,re
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%s.json'
def load(n): return json.load(open(D%n,encoding='utf-8'))
def save(n,d):
    with open(D%n,'w',encoding='utf-8') as f: json.dump(d,f,ensure_ascii=False,indent=1)
def toks(p): return [int(t) if t.isdigit() else t for t in re.findall(r'[^.\[\]]+',p)]
def get(d,p):
    for t in toks(p): d=d[t]
    return d
def setp(d,p,v):
    t=toks(p)
    for x in t[:-1]: d=d[x]
    d[t[-1]]=v
def rep(d,p,old,new,count=1):
    s=get(d,p); assert isinstance(s,str) and s.count(old)==count,(p,old,s.count(old) if isinstance(s,str) else s)
    setp(d,p,s.replace(old,new))
