import json,sys
L=json.load(open(sys.argv[1])); part=sys.argv[2]
def p(x): print(json.dumps(x,ensure_ascii=False))
if part=='meta':
    for k in L:
        if k not in ('slides','practice','teach','packet','teacher'): print('==',k); p(L[k])
    print('== teacher'); 
    for k,v in L['teacher'].items(): print('--',k); p(v)
    print('== packet'); p(L['packet'])
elif part=='teach':
    a,b=int(sys.argv[3]),int(sys.argv[4])
    for i,s in enumerate(L['teach']['slides'],1):
        if a<=i<=b: print(i); p(s)
elif part=='slides':
    for i,s in enumerate(L['slides'],1):
        if s['type']!='check': print(i); p(s)
elif part=='check':
    c=[s for s in L['slides'] if s['type']=='check'][0]
    print({k:v for k,v in c.items() if k!='sets'})
    for q in c['sets'][int(sys.argv[3])]: p(q)
elif part=='practice':
    print(L['practice'].get('intro')); print([k for k in L['practice']])
    for q in L['practice']['questions']: p(q)
    for k in L['practice']:
        if k not in('intro','questions'): print('==',k); p(L['practice'][k])
