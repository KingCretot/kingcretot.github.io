import json,re,collections
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%d.json'
tag=re.compile(r'<[^>]+>')
def strs(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from strs(v,p+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from strs(v,p+'[%d]'%i)
    elif isinstance(o,str): yield p,o
for n in range(40,49):
    L=json.load(open(D%n)); T=L['teacher']
    # 1 zoom tap/type
    if n in (41,44,47):
        for p,s in strs(L['teach']):
            if '.notes' in p: continue
            if re.search(r'\b(tap|type|typed|typing|click)\b',tag.sub('',s),re.I): print(n,'ZOOM',p,'|',tag.sub('',s)[:160])
    # 2 book title
    for p,s in strs(L):
        if 'Dragon' in s or 'Pirate' in s or 'Cowell' in s or 'Hiccup' in s or 'Toothless' in s:
            if not re.search(r'teach\.slides\[1\]\.notes',p): print(n,'BOOK',p,s[:100])
        if re.search(r'\bsister|Bristol|Simon\b',s): print(n,'SIS',p,tag.sub('',s)[:140])
        if re.search(r'\b(diagnos|dyslex|ADHD|IEP|disab|struggl|behind grade|below grade|therapy|medic)',s,re.I): print(n,'MED',p,tag.sub('',s)[:140])
        if p.startswith('.teacher.materials') and re.search(r'\bprint',s,re.I): print(n,'MATPRINT',p,tag.sub('',s)[:200])
    # 3 notes end
    if not re.search(r'Promotion skill this lesson moves: [^.]*(\([^)]*\))?\.$',T['notes']): print(n,'PROMO END?',T['notes'][-160:])
    # 4 plan slide refs
    nums=[]
    for x in T['plan']:
        m=re.match(r'Class slides? (\d+)(?:[–-](\d+))?',x['do'])
        if not m: print(n,'PLAN no ref',x['do'][:50]); continue
        a=int(m.group(1)); b=int(m.group(2) or a); nums+=list(range(a,b+1))
    if nums!=list(range(1,len(L['teach']['slides'])+1)): print(n,'PLAN REFS',nums,len(L['teach']['slides']))
    # other Class slide refs within range
    for p,s in strs(L):
        for m in re.finditer(r'Class slides? (\d+)',s):
            if int(m.group(1))>len(L['teach']['slides']): print(n,'BADREF',p,m.group(0))
    # 5 duplicates of question text / math expressions
    items=[]
    for where,sl in (('T',L['teach']['slides']),('S',L['slides'])):
        for i,s in enumerate(sl):
            if s['type']=='check':
                for k,QS in enumerate(s['sets']):
                    for j,q in enumerate(QS): items.append(('C%d'%k,'%s[%d].sets[%d][%d]'%(where,i,k,j),q))
            elif s['type'] in('tap','recall'):
                for j,q in enumerate(s.get('items',[])): items.append((where,'%s[%d].i[%d]'%(where,i,j),q))
    for j,q in enumerate(L['practice']['questions']): items.append(('P','P[%d]'%j,q))
    pk=[]
    for pi,pg in enumerate(L['packet']['pages']):
        for si,sec in enumerate(pg):
            for ii,it in enumerate(sec['items']): pk.append(('K','K[%d][%d][%d]'%(pi,si,ii),{'q':sec.get('directions','')+' '+it['text']}))
    allit=items+pk
    def exprs(q):
        t=tag.sub('',q['q']).replace(',','')
        return set(re.findall(r'\d+ [×÷] \d+',t))
    seen=collections.defaultdict(list)
    for g,p,q in allit:
        for e in exprs(q):
            a,op,b=e.split(); key=(op,)+tuple(sorted((a,b))) if op=='×' else (op,a,b)
            seen[key].append((g,p))
    for k,v in seen.items():
        gs=set(g for g,_ in v)
        if len(v)>1 and any(g.startswith('C') for g in gs) and len(gs)>1: print(n,'DUPEXPR',k,v)
    qs=collections.defaultdict(list)
    for g,p,q in items: qs[tag.sub('',q['q']).strip()].append((g,p))
    for k,v in qs.items():
        if len(v)>1 and len(set(q_ for q_ in [json.dumps(x[1]) for x in v]))>1:
            # same text: only flag if no differing passage
            print(n,'DUPQ',k[:70],[p for g,p in v])
    # fill answers appear? MC a/no sanity
    for g,p,q in items:
        if q.get('type')!='fill':
            if q['no'][q['a']] is not None or any(x is None for i,x in enumerate(q['no']) if i!=q['a']): print(n,'NO/A mismatch',p)
