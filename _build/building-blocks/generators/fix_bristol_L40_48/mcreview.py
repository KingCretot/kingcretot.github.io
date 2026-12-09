import json,re
D='/home/claude/bb-src/_build/building-blocks/data/bristol_L%d.json'
tag=re.compile(r'<[^>]+>')
def strip(s): return tag.sub('',s)
for n in range(40,49):
    L=json.load(open(D%n))
    def qs2():
        for where,sl in (('S',L['slides']),('T',L['teach']['slides'])):
            for i,s in enumerate(sl):
                if s['type']=='check':
                    for k,QS in enumerate(s['sets']):
                        for j,q in enumerate(QS): yield '%s[%d].s[%d][%d]'%(where,i,k,j),q
                elif s['type'] in('tap','recall'):
                    for j,q in enumerate(s.get('items',[])): yield '%s[%d].i[%d]'%(where,i,j),q
        for j,q in enumerate(L['practice']['questions']): yield 'P[%d]'%j,q
    for p,q in qs2():
        if q.get('type')=='fill': continue
        ch=[strip(c) for c in q['choices']]; a=q['a']
        bolds=[strip(x).rstrip('.!?,') for x in re.findall(r'<b>(.*?)</b>',q['why'])]
        hit_a=any(len(b)>3 and (b.lower() in ch[a].lower() or ch[a].rstrip('.!?').lower() in b.lower()) for b in bolds)
        if not hit_a:
            print('L%d %s a=%d\n   Q: %s\n   C: %s\n   why: %s\n   no: %s'%(n,p,a,strip(q['q'])[:200],ch,strip(q['why']),[strip(x) if x else None for x in q['no']]))
