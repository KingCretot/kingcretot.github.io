import json, re, sys
BASE='/home/claude/bb-src/_build/building-blocks/data/bristol_L%d.json'
def leaves(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from leaves(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from leaves(v,p+'[%d]'%i)
    else: yield p,o
pats = sys.argv[1:]
for n in range(25,31):
    d=json.load(open(BASE%n))
    for p,v in leaves(d):
        if not isinstance(v,str): continue
        for pat in pats:
            for m in re.finditer(pat,v):
                s=max(0,m.start()-45); print('L%d %s :: …%s…'%(n,p,v[s:m.end()+45]))
