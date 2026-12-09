import json,sys,re
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%s.json'
tag=re.compile(r'<[^>]+>')
def st(v):
    if isinstance(v,str):
        v=re.sub(r'<br\s*/?>',' / ',v)
        v=tag.sub('',v).replace('&nbsp;',' ').replace('&gt;','>').replace('&lt;','<').replace('&amp;','&')
        if len(v)>1500 and 'svg' in sys.argv[1:]: v=v[:200]+'…'
        return v
    if isinstance(v,list): return [st(x) for x in v]
    return v
def j(v): 
    v=st(v)
    return v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
def walk(o,p=''):
    if isinstance(o,dict):
        if o.get('kind')=='svg': print(p,':: svg',len(json.dumps(o))); return
        if all(not isinstance(v,(dict,list)) or (isinstance(v,list) and all(not isinstance(x,(dict,list)) for x in v)) for v in o.values()):
            print(p,'::',' | '.join('%s=%s'%(k,j(v)) for k,v in o.items() if k not in ("placeholder",))); return
        for k,v in o.items(): walk(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        if all(not isinstance(x,(dict,list)) for x in o): print(p,'=',j(o)); return
        for i,v in enumerate(o): walk(v,p+'[%d]'%i)
    else: print(p,'=',j(o))
L=json.load(open(D%sys.argv[1]))
keys=[k for k in sys.argv[2:] if k!='svg'] or list(L)
for k in keys: walk(L[k],k)
