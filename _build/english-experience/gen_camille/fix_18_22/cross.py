import json,re,glob,os,sys
sys.path.insert(0,'.')
from dump import load,D
files=sorted(glob.glob(D+'Camille_Lesson*.html'),key=lambda f:int(re.search(r'Lesson(\d+)',f).group(1)))
Ls={}
for f in files:
    b=os.path.basename(f)
    if 'HistoryDetectives' in b: continue
    n=int(re.search(r'Lesson(\d+)',b).group(1))
    try:
        L=load(b)
    except Exception as e:
        L=None
    if L: Ls[n]=L
print(sorted(Ls))
def slide(L,t): return [s for s in L['slides'] if s['type']==t][0]
norm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower()).strip()
# wheel
seen={}
for n in sorted(Ls):
    for it in slide(Ls[n],'wheel')['items']:
        k=norm(it['q'])
        if k in seen and n>=18: print('WHEEL DUP',n,seen[k],it['q'])
        seen.setdefault(k,n)
    if n>=18: print(n,'wheel count',len(slide(Ls[n],'wheel')['items']))
# vocab
seen={}
for n in sorted(Ls):
    for it in slide(Ls[n],'vocab')['items']:
        k=norm(it['w'])
        if k in seen and n>=18: print('VOCAB DUP',n,seen[k],it['w'])
        seen.setdefault(k,n)
# builder
seen={}
for n in sorted(Ls):
    for it in slide(Ls[n],'builder')['rounds']:
        k=norm(it['a'])
        if k in seen and n>=18: print('BUILDER DUP',n,seen[k],it['a'])
        seen.setdefault(k,n)
        if n>=18:
            t=it['a'].split(' ')
            print(n,len(t),it['a'], '' if 5<=len(t)<=12 else 'TILECOUNT')
# memory
seen={}
for n in sorted(Ls):
    for e,w in slide(Ls[n],'memory')['pairs']:
        if n>=18 and (w in seen or e in seen): print('MEMORY seen before',n,e,w,seen.get(w),seen.get(e))
        seen.setdefault(w,n); seen.setdefault(e,n)
        if n>=18 and len(w)>10: print('LONG',w)
# tot / chat dup
for t,key in (('tot',lambda it:norm(it['a'][1]+' or '+it['b'][1])),('chat',lambda it:norm(it['q']))):
    seen={}
    for n in sorted(Ls):
        for it in slide(Ls[n],t)['items']:
            k=key(it)
            if k in seen and n>=18: print(t.upper(),'DUP',n,seen[k],k)
            seen.setdefault(k,n)
# tos statements dup
seen={}
for n in sorted(Ls):
    for it in slide(Ls[n],'tos')['items']:
        k=norm(it['s'])
        if k in seen and n>=18: print('TOS DUP',n,seen[k],k)
        seen.setdefault(k,n)
# words
for n in range(18,23):
    raw=json.dumps(Ls[n],ensure_ascii=False)
    for w in ['Hugo','session','Session','certificate','Christmas','Easter','holiday','vacation','break','colour','favourite','centre','theatre','grey','Zoe','Léa','\\"',"’","‘",'<','>']:
        if w in raw: print(n,'CONTAINS',repr(w),raw.count(w))
    names=set(re.findall(r'\b(Lily|Max|Tom|Emma|Jack|Zoe|Léa|Ana|Priya|Chloé|Luca|Mateo|Omar|Sora|Wei|Yuki|Amani|Eleni|Jonathan|Camille)\b',raw))
    print(n,'names',names)
    # vocab reuse
    v=slide(Ls[n],'vocab')
    rest=json.dumps([s for s in Ls[n]['slides'] if s['type'] not in('vocab',)],ensure_ascii=False).lower()
    for it in v['items']:
        w=it['w'].split('→')[0].strip().lower()
        w=re.sub(r'^(a|an|the) ','',w)
        c=len(re.findall(r'\b'+re.escape(w),rest))
        if c<1: print(n,'VOCAB NOT REUSED',w)
        else: print(n,w,c,end=' | ')
    print()
# Lily / Max facts in 5-17
for n in sorted(Ls):
    if n>=18: continue
    raw=json.dumps(Ls[n],ensure_ascii=False)
    for m in re.finditer(r'[^.!?"“”]*\b(Lily|Max)\b[^.!?"“”]*[.!?]',raw):
        print(n,'::',m.group(0).strip()[:220])
