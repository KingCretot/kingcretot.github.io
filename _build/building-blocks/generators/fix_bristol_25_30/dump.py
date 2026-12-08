import json,sys
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'[%d]'%i)
    else: print(p,'=',json.dumps(o,ensure_ascii=False))
walk(json.load(open('/home/claude/bb-src/_build/building-blocks/data/bristol_L%s.json'%sys.argv[1])))
