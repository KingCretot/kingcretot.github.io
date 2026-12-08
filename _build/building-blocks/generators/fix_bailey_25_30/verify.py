import json,re
from lib import *
def flat(o,p,out):
    if isinstance(o,dict):
        for k,v in o.items(): flat(v,p+'.'+k,out)
    elif isinstance(o,list):
        for i,v in enumerate(o): flat(v,p+'[%d]'%i,out)
    else: out[p]=o
for n in ['25','26','27','28','29','30']:
    a={};b={}; flat(json.load(open('/tmp/bk/bailey_L%s.json'%n)),'',a); d=load(n); flat(d,'',b)
    ch=[k for k in set(a)|set(b) if a.get(k)!=b.get(k)]
    print('==',n,len(ch),'changed leaves;', 'R0 leaves:',sum(1 for k in ch if k not in a and re.search(r'answers\[\d+\]$',k) and re.search(r'[Rr]\s?(em|emainder)?\s?0$',str(b[k]))))
    for k in sorted(ch):
        if k not in a and re.search(r'[Rr]\s?(em|emainder)?\s?0$',str(b[k])): continue
        print('  ',k,'::',str(b.get(k))[:150].replace('\n','\\n'))
    txt=json.dumps(d,ensure_ascii=False)
    for w in ['session','sister','cousin','colour','favour','centre','grey','practise','Bristol']:
        if re.search(w,txt,re.I): print('  !! found',w)
    if 'R' in txt and re.search(r'remainder\)', txt):
        for m in set(re.findall(r'\((?:use|write)[^)]*remainder[^)]*\)',txt)): print('  wording:',m)
    if n in('26','29'):
        st={k:v for k,v in b.items() if isinstance(v,str) and not re.search(r'notes|^\.teacher|^\.slides|^\.practice|^\.card|^\.tasks|^\.also|^\.packet',k)}
        for k,v in st.items():
            if re.search(r'\b(tap|type)\b',v,re.I) and k in ch: print('  !! zoom tap/type in changed',k,v[:120])
