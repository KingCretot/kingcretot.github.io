import json,sys
# compact: one line per "item-level" object
def leafy(o):
    if isinstance(o,dict): return all(not isinstance(v,dict) and not (isinstance(v,list) and any(isinstance(x,(dict,list)) for x in v)) for v in o.values())
    return not isinstance(o,(list,dict))
def walk(o,p=''):
    if isinstance(o,dict):
        if leafy(o):
            o={k:v for k,v in o.items() if k not in('placeholder',)}
            print(p,'=',json.dumps(o,ensure_ascii=False)); return
        for k,v in o.items(): walk(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        if all(not isinstance(x,(dict,list)) for x in o): print(p,'=',json.dumps(o,ensure_ascii=False)); return
        for i,v in enumerate(o): walk(v,p+'[%d]'%i)
    else: print(p,'=',json.dumps(o,ensure_ascii=False))
d=json.load(open('/home/claude/bb-src/_build/building-blocks/data/bristol_L%s.json'%sys.argv[1]))
if len(sys.argv)>2:
    for k in sys.argv[2:]: walk(d[k],k)
else: walk(d)
