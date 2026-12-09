"""compact read-only dump for review: python3 cdump.py 41"""
import json,sys,re
D='/home/claude/bb-src/_build/building-blocks/data/bristol_L%s.json'
seen={}
def sv(v):
    if isinstance(v,str):
        v=re.sub(r'<(span|div) style="[^"]*">',r'<\1>',v)
        if len(v)>45:
            if v in seen: return '"〃%d"'%seen[v]
            seen[v]=len(seen)
            return '"#%d %s"'%(seen[v],v)
    if isinstance(v,list): return '['+', '.join(sv(x) for x in v)+']'
    return json.dumps(v,ensure_ascii=False)
def walk(o,p=''):
    if isinstance(o,dict):
        if all(not isinstance(v,(dict,list)) or (isinstance(v,list) and all(not isinstance(x,(dict,list)) for x in v)) for v in o.values()):
            print(p,'::',' | '.join('%s=%s'%(k,sv(v)) for k,v in o.items() if k not in ("placeholder",))); return
        for k,v in o.items(): walk(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        if all(not isinstance(x,(dict,list)) for x in o): print(p,'=',sv(o)); return
        for i,v in enumerate(o): walk(v,p+'[%d]'%i)
    else: print(p,'=',sv(o))
L=json.load(open(D%sys.argv[1]))
for k in (sys.argv[2:] or list(L)): walk(L[k],k)
