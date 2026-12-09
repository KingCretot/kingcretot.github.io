import json, re, sys, collections, glob
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%02d.json'
ZOOM={32,35,38}
tag=re.compile(r'<[^>]+>')
def strip(s): return tag.sub('',re.sub(r'<br\s*/?>',' ',s)).replace('&nbsp;',' ').replace('&gt;','>').replace('&lt;','<').replace('&amp;','&')
NUM=r'\$?(\d[\d,]*)'
EQ=re.compile(r'((?:\$?\d[\d,]*\s*[×÷+−-]\s*)+\$?\d[\d,]*)\s*=\s*\$?(\d[\d,]*)(?!\s*[×÷]\s*\d)(\s*(?:R|r|remainder|with)\s*(\d+))?')
def ev(expr):
    e=expr.replace('$','').replace(',','').replace('×','*').replace('÷','/').replace('−','-')
    e=re.sub(r'\s+','',e)
    return eval(e)
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+'[%d]'%i)
    elif isinstance(o,str): yield p,o
vocab={}
for n in range(1,40):
    L=json.load(open(D%n))
    for where,sl in (('teach',L.get('teach',{}).get('slides',[])),('slides',L['slides'])):
        for s in sl:
            if s['type']=='vocab':
                for w in s['words']: vocab.setdefault(w['word'].lower(),set()).add(n)
allq=collections.defaultdict(list)
for n in range(31,40):
    L=json.load(open(D%n)); P=[]
    S=list(walk(L))
    for p,s in S:
        t=strip(s)
        for m in EQ.finditer(t):
            try: v=ev(m.group(1))
            except Exception as e: P.append('EQ? %s %s'%(p,m.group(0))); continue
            c=int(m.group(2).replace(',',''))
            if '÷' in m.group(1) and v!=int(v) :
                # allow remainder forms
                a,b=[int(x.replace(',','').replace('$','')) for x in re.split(r'÷',m.group(1))][:2] if m.group(1).count('÷')==1 and not re.search(r'[×+−-]',m.group(1)) else (None,None)
                rest=t[m.end():m.end()+40]
                r=re.search(r'(?:R|r|remainder|with|left)\D{0,12}?(\d+)',t[m.start():m.end()+40])
                if a is not None and a//b==c:
                    if not r: P.append('DIV rem not shown %s: %s | %s'%(p,m.group(0),t[max(0,m.start()-30):m.end()+50]))
                    elif int(r.group(1))!=a%b: P.append('DIV rem WRONG %s: %s (rem %d) | %s'%(p,m.group(0),a%b,t[max(0,m.start()-30):m.end()+50]))
                    continue
            if v!=c: P.append('FALSE EQ %s: %s (=%s) | %s'%(p,m.group(0),v,t[max(0,m.start()-60):m.end()+60]))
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
        allq[re.sub(r'\W+',' ',strip(q['q'])).lower().strip()].append((n,p))
        if q.get('type')=='fill':
            ans=q['answers']; a0=ans[0].lower()
            if a0 not in strip(q['why']).lower().replace('$',''): P.append('FILL why lacks answer %s: %s | %s'%(p,ans,strip(q['why'])))
            m=re.search(r'(\d[\d,]*)\s*([×÷+−])\s*(\d[\d,]*)\s*=\s*_+',strip(q['q']))
            if m:
                v=ev(m.group(1)+m.group(2)+m.group(3))
                if str(int(v)) not in [a.replace(',','') for a in ans] or v!=int(v): P.append('FILL ans wrong %s: %s -> %s vs %s'%(p,m.group(0),v,ans))
            if where=='teach' and n in ZOOM and re.search(r'ype|tap',q.get('placeholder','')+' '+q['q']+' '+str(q.get('no'))+q.get('hint',''),re.I): P.append('ZOOM type in item %s: %s'%(p,strip(q['q'])[:80]))
        else:
            no=q.get('no')
            if no is None: P.append('MCQ no missing %s'%p)
            else:
                if no[q['a']] is not None: P.append('MCQ no[a] not null %s'%p)
                if any(x is None for i,x in enumerate(no) if i!=q['a']): P.append('MCQ no null on wrong %s'%p)
            v=q.get('visual') or s.get('visual')
            if v and v.get('kind')=='passage' and re.search(r'prove|sentence|line',strip(q['q']),re.I):
                txt=strip(v['text'])
                for c in q['choices']:
                    cc=strip(c)
                    if re.match(r'\(\d+\)',cc) or len(cc.split())>5:
                        if cc not in txt: P.append('PROOF choice not in passage %s: %s'%(p,cc))
    if n in ZOOM:
        for i,s in enumerate(L['teach']['slides']):
            for p,t in walk({k:v for k,v in s.items() if k!='notes'},'teach[%d]'%i):
                if re.search(r'\b(tap|taps|type|typed|types|click)\b',strip(t),re.I) and not p.endswith('.type') and not p.endswith('placeholder'):
                    P.append('ZOOM word %s: %s'%(p,strip(t)[:140]))
    T=L['teacher']; ns=len(L['teach']['slides']); seen=set()
    for b in T['plan']:
        for m in re.finditer(r'Class slides? (\d+)(?:–(\d+))?',b['do']):
            a=int(m.group(1)); z=int(m.group(2) or a)
            for x in range(a,z+1):
                if x in seen: P.append('PLAN slide %d twice'%x)
                seen.add(x)
    if seen!=set(range(1,ns+1)): P.append('PLAN slides covered missing %s extra %s of %d'%(sorted(set(range(1,ns+1))-seen),sorted(seen-set(range(1,ns+1))),ns))
    for p,t in S:
        for m in re.finditer(r'[Cc]lass slides? (\d+)(?:–(\d+))?',t):
            if int(m.group(2) or m.group(1))>ns: P.append('slide ref out of range %s'%p)
    txt=json.dumps(L,ensure_ascii=False)
    for w in ['[Ss]ession','[Ss]ister','Bristol','\\bkids\\b','\\d\\.\\d\\d','\\$\\d+\\.\\d','dyslex','diagnos','struggl','disab','\\bIEP\\b','sorry','apolog','[Hh]iccup','Toothless','Dragon','Pirate','Presidents','holiday','ADHD','anxi','behind grade','catch up']:
        for m in re.finditer(w,txt): P.append('WORD %s: ...%s...'%(w,txt[max(0,m.start()-70):m.end()+70]))
    # vocab
    words=[w['word'].lower() for s in L['teach']['slides'] if s['type']=='vocab' for w in s['words']]
    aw=[w['word'].lower() for s in L['slides'] if s['type']=='vocab' for w in s['words']]
    if len(words)!=7 or words!=aw: P.append('VOCAB count/consistency %s vs %s'%(words,aw))
    for w in words:
        if vocab[w]-{n}: P.append('VOCAB dup %s in %s'%(w,sorted(vocab[w])))
    print('L%d vocab: %s'%(n,words))
    # pronouns
    for p,t in S:
        for sent in re.split(r'(?<=[.!?])\s+',strip(t)):
            if 'River' in sent and 'Cam' not in sent and re.search(r'\b(he|his|him|boy)\b',sent,re.I) and not re.search(r'\b(Dad|Grandpa|Jonathan|Jerry|Mr\.)\b',sent): P.append('PRON River? %s: %s'%(p,sent))
            if 'Cam' in sent and 'River' not in sent and re.search(r'\b(she|her|hers|girl)\b',sent,re.I) and not re.search(r'\b(Mom|Grandma|Bailey|Tia|Mrs\.)\b',sent): P.append('PRON Cam? %s: %s'%(p,sent))
    # packet key vs items
    items=[]
    for pg in L['packet']['pages']:
        for sec in pg:
            for it in sec.get('items',[]):
                m=re.match(r'(\d+)\.',strip(it.get('text','')))
                if m: items.append(m.group(1))
                else: P.append('PACKET item without number: %s'%it.get('text','')[:50])
    keys=[k['item'] for k in T['packet_key']]
    if items!=keys: P.append('PACKET items %s vs key %s'%(items,keys))
    # also urls
    print('L%d tasks=%d also=%s'%(n,len(L['tasks']),[(a['label'],a['url']) for a in L['also']]))
    for x in P: print('  L%d %s'%(n,x))
print('--- repeated question text')
for k,v in allq.items():
    if len(v)>1: print(' ',k[:110],v)
