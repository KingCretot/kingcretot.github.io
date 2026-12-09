import json,sys
D='/home/claude/bb-src/_build/building-blocks/data/bristol_L%s.json'
def walk(o,p=''):
    if isinstance(o,dict):
        # compact leaf dicts
        if all(not isinstance(v,(dict,list)) or (isinstance(v,list) and all(not isinstance(x,(dict,list)) for x in v)) for v in o.values()):
            print(p,'::',' | '.join('%s=%s'%(k,json.dumps(v,ensure_ascii=False)) for k,v in o.items() if k not in ("placeholder",))); return
        for k,v in o.items(): walk(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        if all(not isinstance(x,(dict,list)) for x in o): print(p,'=',json.dumps(o,ensure_ascii=False)); return
        for i,v in enumerate(o): walk(v,p+'[%d]'%i)
    else: print(p,'=',json.dumps(o,ensure_ascii=False))
L=json.load(open(D%sys.argv[1]))
keys=sys.argv[2:] or list(L)
for k in keys: walk(L[k],k)
