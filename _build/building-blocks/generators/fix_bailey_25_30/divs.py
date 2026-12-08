from lib import *
import re,sys
from collections import defaultdict
def walk(o,p,out):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+'.'+k,out)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'[%d]'%i,out)
    elif isinstance(o,str): out.append((p,o))
for n in sys.argv[1:]:
    out=[];walk(load(n),'',out); m=defaultdict(set)
    for p,s in out:
        for a,b in re.findall(r'([\d,]+) ÷ ([\d,]+\d)',s): m[(a,b)].add(re.sub(r'\.(why|no|q|hint|answer|text|choices|answers|steps|notes.*|visual.*)(\[\d+\])?$','',p).replace('slides','s').replace('teach','T'))
    print('==',n)
    print('; '.join('%s÷%s %s'%(k[0],k[1],','.join(sorted(v))) for k,v in sorted(m.items())))
