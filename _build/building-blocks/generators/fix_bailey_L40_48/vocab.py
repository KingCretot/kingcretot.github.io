import json,glob,re,collections
D='/home/claude/bb-src/_build/building-blocks/data/'
seen=collections.defaultdict(list)
for p in sorted(glob.glob(D+'bailey_L*.json')):
    L=json.load(open(p)); n=L['n']
    for where,sl in (('S',L['slides']),('T',L['teach']['slides'])):
        for s in sl:
            if s['type']=='vocab':
                ws=[w['word'] for w in s['words']]
                if n>=40: print(n,where,len(ws),ws)
                for w in ws: seen[w.lower()].append((n,where))
for w,v in seen.items():
    ns=sorted(set(n for n,_ in v))
    if len(ns)>1: print('DUP',w,ns)
# near-dups by stem
ws=sorted(seen)
for i,a in enumerate(ws):
    for b in ws[i+1:]:
        if a!=b and (a.startswith(b[:max(5,len(b)-3)]) and b.startswith(a[:max(5,len(a)-3)])) and set(n for n,_ in seen[a])!=set(n for n,_ in seen[b]): print('NEAR',a,seen[a][0][0],b,seen[b][0][0])
