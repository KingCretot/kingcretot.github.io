import json,re,collections
D='/home/claude/bb-src/_build/building-blocks/data/bristol_L%d.json'
tag=re.compile(r'<[^>]+>')
def strip(s): return re.sub(r'\s+',' ',tag.sub(' ',s)).strip()
items=[]
for n in range(40,49):
    L=json.load(open(D%n))
    for where,sl in (('S',L['slides']),('T',L['teach']['slides'])):
        for i,s in enumerate(sl):
            if s['type']=='check':
                for k,QS in enumerate(s['sets']):
                    for j,q in enumerate(QS): items.append((n,'%s[%d].s[%d][%d]'%(where,i,k,j),q,s,True))
            elif s['type'] in('tap','recall'):
                for j,q in enumerate(s.get('items',[])): items.append((n,'%s[%d].i[%d]'%(where,i,j),q,s,False))
    for j,q in enumerate(L['practice']['questions']): items.append((n,'P[%d]'%j,q,{},True))
def ans(q): return q['answers'][0] if q.get('type')=='fill' else strip(q['choices'][q['a']])
def key(q,s):
    v=q.get('visual') or s.get('visual') or {}
    t=strip(q['q'])+' || '+(strip(v.get('text','')) if v.get('kind')=='passage' else '')
    return t
# 1. correct MC answer sentence of a scored item appears verbatim in an earlier-or-same-lesson item text (not itself)
print('== scored MC whose correct sentence is shown elsewhere (same lesson, or earlier lesson) for the same paragraph')
for n,p,q,s,sc in items:
    if not sc or q.get('type')=='fill': continue
    a=ans(q)
    if len(a)<18: continue
    for n2,p2,q2,s2,sc2 in items:
        if (n2,p2)==(n,p) or n2>n: continue
        t=key(q2,s2)+' '+strip(q2.get('why',''))
        if a in t:
            print(' L%d %s ans=%r  <- L%d %s'%(n,p,a[:50],n2,p2))
