import json,sys
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%s.json'
def walk(o,p,pat):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+'.'+k,pat)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'[%d]'%i,pat)
    elif isinstance(o,str):
        if any(x.lower() in o.lower() for x in pat): print(p,'=>',o[:int(sys.argv[2])] if False else o[:600]);print()
n=sys.argv[1]; d=json.load(open(D%n))
walk(d,'',sys.argv[2:])
