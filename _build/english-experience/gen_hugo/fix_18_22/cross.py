import glob,json,re,collections
from lib import *
import os
allf={}
for p in sorted(glob.glob(D+'Hugo_Lesson*.html')):
    m=re.search(r'Lesson(\d+)_',p); n=int(m.group(1))
    try:
        lines=open(p,encoding='utf-8').read().split('\n')
        l=[x for x in lines if x.startswith('const L = ')]
        if not l: continue
        o=json.loads(l[0][10:-1])
    except Exception as e: print('skip',p,e); continue
    allf[os.path.basename(p)]=(n,o)
def norm(s): return re.sub(r'[^a-z0-9 ]','',s.lower()).strip()
voc=collections.defaultdict(list); wh=collections.defaultdict(list); tot=collections.defaultdict(list); tos=collections.defaultdict(list); chat=collections.defaultdict(list); bld=collections.defaultdict(list)
for f,(n,o) in allf.items():
    for s in o['slides']:
        t=s['type']
        if t=='vocab':
            for i in s['items']: voc[norm(i['w'])].append(n)
        if t=='wheel':
            for i in s['items']: wh[norm(i['q'])].append(n)
        if t=='tot':
            for i in s['items']: tot[norm(i['a'][1])].append(n); tot[norm(i['b'][1])].append(n)
        if t=='tos':
            for i in s['items']: tos[norm(i['s'])].append(n)
        if t=='chat':
            for i in s['items']: chat[norm(i['q'])].append(n)
        if t=='builder':
            for i in s['rounds']: bld[norm(i['a'])].append(n)
for name,d in [('vocab',voc),('wheel',wh),('tot',tot),('tos',tos),('chat',chat),('builder',bld)]:
    for k,v in d.items():
        if len(v)>1: print('DUP',name,k,v)
# names
for nm in ['Diego','Sofia','Tyler','Zoe','Caleb','Camille','Vega','Okoro','Marsh','Stone','Redrock','Stormhaven','session','certificate','Bérénice','Elina']:
    hits=[]
    for f,(n,o) in allf.items():
        c=json.dumps(o,ensure_ascii=False).count(nm)
        if c: hits.append((n,c))
    print(nm,hits)
# wheel count, mcq positions, tos counts
for f,(n,o) in allf.items():
    if n<18: continue
    print(n,'wheel',len(S(o,'wheel')['items']),'mcq c',[i['c'] for i in S(o,'mcq')['items']],'tos',[i['t'] for i in S(o,'tos')['items']],'sort',collections.Counter(i['b'] for i in S(o,'sort')['items']),'mins',sum(s['min'] for s in o['slides']))
    for r in S(o,'builder')['rounds']:
        t=r['a'].split(' '); print('   ',len(t),r['a'])
