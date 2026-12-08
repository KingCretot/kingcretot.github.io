import json,re,sys
def walk(x,path=''):
    if isinstance(x,str): yield path,x
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from walk(v,f'{path}[{i}]')
    elif isinstance(x,dict):
        for k,v in x.items(): yield from walk(v,f'{path}.{k}')
I=lambda s:int(s.replace(',',''))
NUM=r'(\d[\d,]*\d|\d)'
def check(p):
    L=json.load(open(p)); bad=0; cnt=0
    for path,s in walk(L):
        t=re.sub(r'<[^>]+>',' | ',s).replace('&nbsp;',' ')
        for m in re.finditer(NUM+r' ÷ '+NUM+r' = '+NUM+r'(?: R ?(\d+))?',t):
            a,b,q,r=I(m[1]),I(m[2]),I(m[3]),int(m[4] or 0); cnt+=1
            if not (q*b+r==a and r<b): bad+=1; print('DIV?',path,m[0])
        t2=t
        for m in re.finditer(NUM+r' × '+NUM+r' \+ '+NUM+r' = '+NUM,t):
            cnt+=1
            if I(m[1])*I(m[2])+I(m[3])!=I(m[4]): bad+=1; print('MULADD?',path,m[0])
            t2=t2.replace(m[0],'')
        for m in re.finditer(NUM+r' × '+NUM+r' = '+NUM,t2):
            cnt+=1
            if I(m[1])*I(m[2])!=I(m[3]): bad+=1; print('MUL?',path,m[0])
        for m in re.finditer(NUM+r' − '+NUM+r' = '+NUM,t2):
            cnt+=1
            if I(m[1])-I(m[2])!=I(m[3]): bad+=1; print('SUB?',path,m[0])
        for m in re.finditer(r'(?<![×\d] )'+NUM+r' \+ '+NUM+r' = '+NUM,t2):
            cnt+=1
            if I(m[1])+I(m[2])!=I(m[3]): bad+=1; print('ADD?',path,m[0])
        if re.search(r'Bristol|sister|\bsession|Viking|Hiccup|Toothless|Snotlout|Fishlegs|Stoick',s) and 'talk' not in path: print('WORD?',path,s[:80])
        if '—' in s: print('EMDASH',path)
    # structure
    if L['n']==26:
        for i,sl in enumerate(L['teach']['slides']):
            for path,s in walk({k:x for k,x in sl.items() if k!='notes'}):
                for m in re.finditer(r'[^.]*\b(tap|type|taps|types)\b[^.]*',s,re.I): print('ZOOM?',i+1,m[0][:140])
    print(p,'equations checked',cnt,'bad',bad)
    print(' teach',len(L['teach']['slides']),'slides',[s['type'] for s in L['slides']],'practice',len(L['practice']['questions']),'tasks',len(L['tasks']),'plan',len(L['teacher']['plan']))
    for k,S in enumerate(L['slides'][-1]['sets']):
        print('  set',k+1,[('F' if q.get('type')=='fill' else 'M%d'%q['a']) for q in S])
    print('  practice',[('F' if q.get('type')=='fill' else 'M%d'%q['a']) for q in L['practice']['questions']])
    # class slide refs
    for pl in L['teacher']['plan']: print('  ',pl['time'],pl['block'],'|',re.findall(r'Class slides? [\d–]+',pl['do']))
    for i,s in enumerate(L['teach']['slides']): print('   T%d'%(i+1),s['type'],s.get('title'))
    # duplicates of question text within file
    qs=[]
    def coll(items):
        for q in items: qs.append(q['q'])
    for s in L['teach']['slides']+L['slides']:
        coll(s.get('items',[]) if s['type'] in('tap','recall') else [])
        if s['type']=='check':
            for S in s['sets']: coll(S)
    coll(L['practice']['questions'])
    import collections
    for q,c in collections.Counter(qs).items():
        if c>1: print('DUPQ',c,q[:90])
    pk=[it['text'][:3] for pg in L['packet']['pages'] for sec in pg for it in sec['items']]
    print('  packet items',pk,'key',[k['item'] for k in L['teacher']['packet_key']])
for p in sys.argv[1:]: check(p)
