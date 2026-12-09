import json, re, sys, collections
D='/home/claude/bb-src/_build/building-blocks/data/bristol_L%d.json'
ZOOM={41,44,47}
tag=re.compile(r'<[^>]+>')
def strip(s): return tag.sub('',s).replace('&nbsp;',' ').replace('&gt;','>').replace('&lt;','<').replace('&amp;','&')
EQ=re.compile(r'(\d[\d,]*)\s*([×÷+−-])\s*(\d[\d,]*)\s*=\s*(\d[\d,]*)')
def val(a,o,b):
    a=int(a.replace(',',''));b=int(b.replace(',',''))
    if o=='×':return a*b
    if o=='÷':return a/b if b else None
    if o=='+':return a+b
    return a-b
allq=collections.defaultdict(list)
for n in range(40,49):
    L=json.load(open(D%n)); P=[]
    def walk(o,p=''):
        if isinstance(o,dict):
            for k,v in o.items(): yield from walk(v,p+'.'+k if p else k)
        elif isinstance(o,list):
            for i,v in enumerate(o): yield from walk(v,p+'[%d]'%i)
        elif isinstance(o,str): yield p,o
    S=list(walk(L))
    # 1 equations
    for p,s in S:
        t=strip(s)
        for m in EQ.finditer(t):
            a,o,b,c=m.groups()
            if val(a,o,b)!=int(c.replace(',','')):
                P.append('FALSE EQ %s: %s  | %s'%(p,m.group(0),t[:110]))
    # questions
    def qs():
        for where,sl in (('slides',L['slides']),('teach',L['teach']['slides'])):
            for i,s in enumerate(sl):
                if s['type']=='check':
                    for k,QS in enumerate(s['sets']):
                        for j,q in enumerate(QS): yield '%s[%d].sets[%d][%d]'%(where,i,k,j),q,s,where
                elif s['type'] in('tap','recall'):
                    for j,q in enumerate(s.get('items',[])): yield '%s[%d].items[%d]'%(where,i,j),q,s,where
        for j,q in enumerate(L['practice']['questions']): yield 'practice[%d]'%j,q,{},'practice'
    for p,q,s,where in qs():
        allq[strip(q['q'])].append((n,p))
        if q.get('type')=='fill':
            ans=q['answers']
            bolds=[strip(x) for x in re.findall(r'<b>(.*?)</b>',q.get('why',''))]
            a0=ans[0].lower()
            if not any(a0 in b.lower().replace('$','') for b in bolds) and a0 not in strip(q['why']).lower():
                P.append('FILL why lacks answer %s: %s | %s'%(p,ans,strip(q['why'])))
            # recompute from q if it has "a op b = ____"
            m=re.search(r'(\d+)\s*([×÷+−])\s*(\d+)\s*=\s*_+',strip(q['q']))
            if m and str(int(val(*m.groups())))!=ans[0]: P.append('FILL ans wrong %s'%p)
            if where=='teach' and n in ZOOM and 'ype' in q.get('placeholder',''): P.append('ZOOM placeholder %s: %s'%(p,q['placeholder']))
        else:
            no=q.get('no')
            if no is None: P.append('MCQ no missing %s'%p)
            else:
                if no[q['a']] is not None: P.append('MCQ no[a] not null %s'%p)
                if any(x is None for i,x in enumerate(no) if i!=q['a']): P.append('MCQ no null on wrong %s'%p)
            # proof
            if 'prove' in q['q'] or 'sentence' in strip(q['q']).lower():
                v=q.get('visual') or s.get('visual')
                if v and v.get('kind')=='passage':
                    txt=strip(v['text'])
                    for c in q['choices']:
                        if strip(c) not in txt: P.append('PROOF choice not in passage %s: %s'%(p,c))
    # zoom text
    if n in ZOOM:
        for i,s in enumerate(L['teach']['slides']):
            for p,t in walk({k:v for k,v in s.items() if k!='notes'},'teach[%d]'%i):
                if re.search(r'\b(tap|type|typed|click)\b',strip(t),re.I) and not p.endswith('.type') and not p.endswith('placeholder'):
                    P.append('ZOOM word %s: %s'%(p,strip(t)[:100]))
    # plan
    T=L['teacher']; ns=len(L['teach']['slides']); seen=set()
    for b in T['plan']:
        for m in re.finditer(r'Class slides? (\d+)(?:–(\d+))?',b['do']):
            a=int(m.group(1)); z=int(m.group(2) or a)
            for x in range(a,z+1):
                if x in seen: P.append('PLAN slide %d twice'%x)
                seen.add(x)
    if seen!=set(range(1,ns+1)): P.append('PLAN slides covered %s of %d'%(sorted(set(range(1,ns+1))-seen),ns))
    for p,t in S:
        for m in re.finditer(r'Class slide (\d+)',t):
            if int(m.group(1))>ns: P.append('slide ref out of range %s'%p)
    # words
    txt=json.dumps(L,ensure_ascii=False)
    for w in ['session','sister','Bailey','kids','\\d\\.\\d','dyslex','diagnos','struggl','disab','IEP','Amy','Ellie','Marion']:
        for m in re.finditer(w,txt): P.append('WORD %s: ...%s...'%(w,txt[max(0,m.start()-50):m.end()+40]))
    # pronouns
    for p,t in S:
        for sent in re.split(r'(?<=[.!?])\s+',strip(t)):
            if 'River' in sent and 'Cam' not in sent and re.search(r'\b(he|his|him|boy)\b',sent,re.I) and not re.search(r'\b(Dad|Grandpa|Jonathan|Dr\.)\b',sent): P.append('PRON River? %s: %s'%(p,sent))
            if 'Cam' in sent and 'River' not in sent and re.search(r'\b(she|her|hers|girl)\b',sent,re.I) and not re.search(r'\b(Mom|Grandma|Bristol|Jade|Mia|Kate|June)\b',sent): P.append('PRON Cam? %s: %s'%(p,sent))
    # packet key
    nums=set()
    for pg in L['packet']['pages']:
        for sec in pg:
            for it in sec['items']:
                for m in re.finditer(r'(?:^|\s)(\d+)\.\s',strip(it.get('text',''))): nums.add(m.group(1))
    keys=set(k['item'] for k in T['packet_key'])
    if nums!=keys: P.append('PACKET key mismatch items-keys=%s keys-items=%s'%(sorted(nums-keys),sorted(keys-nums)))
    if not T['notes'].rstrip().endswith('.') or 'Promotion skill this lesson moves:' not in T['notes'][-90:]: P.append('NOTES end: '+T['notes'][-90:])
    if L.get('ra_noq') is not True: P.append('ra_noq')
    for m in T['materials']:
        if re.search(r'\b[Pp]rint(ed)?\b',m): print('  material print mention L%d: %s'%(n,strip(m)))
    print('L%d: %d problems'%(n,len(P)))
    for x in P: print('   ',x)
print('--- repeated question text')
for q,w in allq.items():
    if len(w)>1: print(w,'|',q[:90])
# ---- extra checks for 40-48
print('--- MC why-bold vs correct choice')
for n in range(40,49):
    L=json.load(open(D%n))
    def qs2():
        for where,sl in (('slides',L['slides']),('teach',L['teach']['slides'])):
            for i,s in enumerate(sl):
                if s['type']=='check':
                    for k,QS in enumerate(s['sets']):
                        for j,q in enumerate(QS): yield '%s[%d].sets[%d][%d]'%(where,i,k,j),q,s
                elif s['type'] in('tap','recall'):
                    for j,q in enumerate(s.get('items',[])): yield '%s[%d].items[%d]'%(where,i,j),q,s
        for j,q in enumerate(L['practice']['questions']): yield 'practice[%d]'%j,q,{}
    for p,q,s in qs2():
        if q.get('type')=='fill': continue
        ch=[strip(c) for c in q['choices']]; a=q['a']
        bolds=[strip(x).rstrip('.!?,') for x in re.findall(r'<b>(.*?)</b>',q['why'])]
        bolds=[b for b in bolds if len(b)>6]
        hit_other=[i for i,c in enumerate(ch) if i!=a and any(b.lower() in c.lower() or c.rstrip('.!?').lower() in b.lower() for b in bolds)]
        hit_a=any(b.lower() in ch[a].lower() or ch[a].rstrip('.!?').lower() in b.lower() for b in bolds)
        if hit_other and not hit_a: print('  L%d %s: why points at choice %s, key a=%d | %s | %s'%(n,p,hit_other,a,ch,strip(q['why'])[:80]))
        v=q.get('visual') or s.get('visual')
        if v and v.get('kind')=='passage' and 'prove' in q['q']:
            txt=strip(v['text'])
            for c in ch:
                if c not in txt: print('  L%d %s: proof choice not verbatim: %s'%(n,p,c))
