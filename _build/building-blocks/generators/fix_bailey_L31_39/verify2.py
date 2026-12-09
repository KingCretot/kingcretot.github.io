"""Pattern checks on answer keys: rows, fix-it items, estimates, division checks, round-up word problems."""
import json,re
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%02d.json'
tag=re.compile(r'<[^>]+>')
def st(s): return tag.sub('',re.sub(r'<br\s*/?>',' ',s)).replace('&nbsp;',' ')
I=lambda s:int(s.replace(',',''))
def rnd(x): return x if x<10 else (x+5)//10*10
bad=0; cnt=0
def chk(cond,msg):
    global bad,cnt
    cnt+=1
    if not cond: bad+=1; print('  !!',msg)
for n in range(31,40):
    L=json.load(open(D%n))
    qs=[]
    for wh,sl in(('T',L['teach']['slides']),('A',L['slides'])):
        for i,s in enumerate(sl):
            if s['type']=='check':
                for k,Q in enumerate(s['sets']):
                    for j,q in enumerate(Q): qs.append(('%s%d.set%d.%d'%(wh,i+1,k+1,j),q))
            for j,q in enumerate(s.get('items') or []):
                if s['type'] in('tap','recall'): qs.append(('%s%d.%d'%(wh,i+1,j),q))
                if s['type']=='sort':
                    t=st(q['text'])
                    m=re.match(r'(\d+) × (\d+) → rows ([\d,]+) and ([\d,]+)(?: → ([\d,]+))?',t)
                    if m:
                        a,b,r1,r2=I(m[1]),I(m[2]),I(m[3]),I(m[4]); ok1=r1==a*(b%10); ok2=r2==a*(b//10*10)
                        bk=st(s['buckets'][q['b']])
                        if 'missing' in bk and '0' in bk: chk(ok1 and not ok2 and r2*10==a*(b//10*10),'%d %s sort %s'%(n,wh,t))
                        elif 'carried' in bk: chk(ok2 and not ok1,'%d sort %s'%(n,t))
                        else: chk(ok1 and ok2 and (m[5] is None or I(m[5])==a*b),'%d sort ok? %s'%(n,t))
                    m=re.match(r'(\d+) × (\d+) = ([\d,]+)$',t)
                    if m:
                        a,b,c=I(m[1]),I(m[2]),I(m[3]); est=rnd(a)*rnd(b); bk=st(s['buckets'][q['b']])
                        if 'Reasonable' in bk and 'Not' not in bk: chk(c==a*b,'%d sort reasonable %s'%(n,t))
                        elif 'Not reasonable' in bk: chk(c!=a*b and (c>=5*a*b or c*5<=a*b),'%d sort notreas %s'%(n,t))
                        elif 'estimate catches' in bk: chk(c>=5*a*b or c*5<=a*b,'%d sort est %s'%(n,t))
                        elif 'division' in bk: chk(c!=a*b and abs(c-a*b)<=20,'%d sort div %s'%(n,t))
                        chk(str(format(est,',')) in st(q['why']) or str(est) in st(q['why']),'%d sort est in why %s | %s'%(n,t,st(q['why'])))
                    m=re.match(r'(\d+) × (\d+)$',t)
                    if m and 'about' in ' '.join(s['buckets']):
                        est=rnd(I(m[1]))*rnd(I(m[2])); chk(format(est,',') in s['buckets'][q['b']],'%d sort about %s'%(n,t))
                    if m and 'row' in ' '.join(s['buckets']).lower():
                        one=(I(m[1])%10==0 or I(m[2])%10==0); chk(('One' in s['buckets'][q['b']])==one,'%d rows %s'%(n,t))
                    m=re.match(r'Budget \$(\d+): (\d+) .* at \$(\d+)',t)
                    if m: chk((I(m[2])*I(m[3])<=I(m[1]))==('Within' in s['buckets'][q['b']]),'%d budget sort %s'%(n,t))
    for j,q in enumerate(L['practice']['questions']): qs.append(('P.%d'%j,q))
    for p,q in qs:
        t=st(q['q']); why=st(q.get('why',''))
        ans=q['answers'][0] if q.get('type')=='fill' else st(q['choices'][q['a']])
        # which two rows
        m=re.search(r'Which two rows belong to (\d+) × (\d+)',t)
        if m:
            a,b=I(m[1]),I(m[2]); chk(ans=='%s and %s'%(format(a*(b%10),','),format(a*(b//10*10),',')),'%d %s rows %s -> %s'%(n,p,t,ans))
            chk(sum(1 for c in q['choices'] if st(c)==ans)==1,'dup')
        m=re.search(r'In (\d+) × (\d+), what number goes in the (ones|tens) row',t)
        if m: a,b=I(m[1]),I(m[2]); chk(I(ans)==(a*(b%10) if m[3]=='ones' else a*(b//10*10)),'%d %s rowq %s'%(n,p,t))
        m=re.search(r'In (\d+) × (\d+), the (?:tens|second) row is ([\d,]+)',t)
        if m: a,b=I(m[1]),I(m[2]); chk(I(m[3])==a*(b//10*10),'%d %s tensrow %s'%(n,p,t))
        m=re.search(r'multiplied (\d+) × (\d+)(?: and got ([\d,]+))?\. (?:The|Her) rows were ([\d,]*\d) and ([\d,]*\d)(?:, and the answer was ([\d,]*\d))?',t)
        if m:
            if not (m[3] or m[6]):
                mg=re.search(r'got ([\d,]+)',t)
                if not mg: print('  ?? no got',n,p,t); continue
                gotv=mg[1]
            else: gotv=m[3] or m[6]
            a,b=I(m[1]),I(m[2]); got=I(gotv); r1,r2=I(m[4]),I(m[5]); t1,t2=a*(b%10),a*(b//10*10)
            if q.get('type')=='fill': chk(I(ans)==a*b,'%d %s fix %s'%(n,p,t)); chk(got==r1+r2,'%d %s fix got sum %s'%(n,p,t)); chk((r1!=t1)!=(r2!=t2),'%d %s exactly one bad row %s'%(n,p,t))
            else:
                if 'added wrong' in ans: chk(r1==t1 and r2==t2 and got!=r1+r2,'%d %s addwrong %s'%(n,p,t))
                elif '0 is missing' in ans or 'left the 0' in ans or '0 in the second' in ans: chk(r1==t1 and r2*10==t2 and got==r1+r2,'%d %s zero %s'%(n,p,t))
                elif 'carried' in ans.lower(): chk(r2==t2 and r1!=t1 and got==r1+r2,'%d %s carry %s'%(n,p,t))
                else: print('  ?? unclassified',n,p,t,ans)
        m=re.search(r'(?:estimate|Estimate)[^.]*?: (\d+) × (\d+) is about ____|Round each factor\. (\d+) × (\d+) is about ____',t)
        if m:
            g=[x for x in m.groups() if x]; chk(I(ans)==rnd(I(g[0]))*rnd(I(g[1])),'%d %s est %s -> %s'%(n,p,t,ans))
        m=re.search(r'best estimate for (\d+) × (\d+)',t)
        if m: chk(ans=='%d × %d'%(rnd(I(m[1])),rnd(I(m[2]))),'%d %s bestest %s -> %s'%(n,p,t,ans))
        m=re.search(r'says (\d+) × (\d+) = ([\d,]+)\. (?:To check, )?[Ss]he divides(?: to check)?: ([\d,]+) ÷ (\d+) = (\d+) R (\d+)',t)
        if m:
            a,b,c,dv,d,qq,r=[I(x) for x in m.groups()]; chk(c==dv and d in(a,b) and c//d==qq and c%d==r and c!=a*b,'%d %s divcheck %s'%(n,p,t))
            chk(format(a*b,',') in why or format(a*b,',') in ' '.join(st(x) for x in q.get('no',[]) if x),'%d %s right product in why'%(n,p))
        m=re.search(r'(\d+) ÷ (\d+) = (\d+) R (\d+)',t+' '+why)
        for m in re.finditer(r'([\d,]+) ÷ (\d+) = (\d+) R (\d+)',t+' '+why+' '+' '.join(st(c) for c in q.get('choices',[]))):
            a,b,c,r=[I(x) for x in m.groups()]; chk(a//b==c and a%b==r,'%d %s rem %s'%(n,p,m.group(0)))
        m=re.search(r'Round up to (\d+)',why)
        if m:
            mm=re.search(r'([\d,]+) ÷ (\d+) = (\d+) R (\d+)',why); 
            if mm: chk(I(m[1])==I(mm[3])+1,'%d %s roundup %s'%(n,p,why))
        if q.get('type')!='fill':
            # single correct: no duplicate choices already validated; check 'no' feedback alignment count
            chk(len(q.get('no',[]))==len(q['choices']) and q['no'][q['a']] is None,'%d %s no-align'%(n,p))
    # packet key equations already covered by verify.py
print('checks run',cnt,'bad',bad)
