"""For fill items: every operand in the 'why' equations must come from the question/passage or from an earlier result; final answer must be a computed result or given."""
import json,re
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%02d.json'
tag=re.compile(r'<[^>]+>')
def st(s): return tag.sub('',re.sub(r'<br\s*/?>',' ',s)).replace('&nbsp;',' ')
W={'one':1,'two':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'twelve':12,'fourteen':14}
def nums(t): 
    s={int(x.replace(',','')) for x in re.findall(r'\d[\d,]*',t)}
    s|={v for k,v in W.items() if re.search(r'\b%s\b'%k,t,re.I)}
    return s
EQ=re.compile(r'((?:\$?\d[\d,]*\s*[×÷+−]\s*)+\$?\d[\d,]*)\s*=\s*\$?(\d[\d,]*)')
flag=0;tot=0
for n in range(31,40):
    L=json.load(open(D%n))
    qs=[]
    for wh,sl in(('T',L['teach']['slides']),('A',L['slides'])):
        for i,s in enumerate(sl):
            ctx=st(s.get('text','')+' '+(s.get('visual') or {}).get('text',''))
            if s['type']=='check':
                for k,Q in enumerate(s['sets']):
                    for j,q in enumerate(Q): qs.append(('%s%d.set%d.%d'%(wh,i+1,k+1,j),q,''))
            elif s['type'] in('tap','recall'):
                prev=''
                for j,q in enumerate(s.get('items') or []):
                    qs.append(('%s%d.%d'%(wh,i+1,j),q,ctx+' '+prev)); prev+=' '+st(q['q'])+' '+' '.join(q.get('answers',[]))+' '+st(q.get('why',''))
    prev=''
    for j,q in enumerate(L['practice']['questions']):
        qs.append(('P.%d'%j,q,prev)); prev=st(q['q'])+' '+' '.join(q.get('answers',[]))+' '+st(q.get('why',''))
    for p,q,ctx in qs:
        if q.get('type')!='fill': continue
        if 'spelling' in q['q'].lower() or re.search(r'\(\w+ \+ \w+\)',st(q['q'])): continue
        t=st(q['q'])+' '+st((q.get('visual') or {}).get('text',''))+' '+ctx
        known=nums(t)|{10,100,1000,2,1,0}
        why=st(q.get('why',''))
        tot+=1
        for m in EQ.finditer(why):
            ops=[int(x.replace(',','').replace('$','')) for x in re.split(r'[×÷+−]',m.group(1))]
            unk=[o for o in ops if o not in known and not any(o in (k//10,k%10,k//10*10,(k+5)//10*10,k*10) for k in known)]
            if unk: flag+=1; print('L%d %s operands %s not from question | Q: %s | WHY: %s'%(n,p,unk,st(q['q'])[:150],why[:200]))
            known.add(int(m.group(2).replace(',','')))
            r=re.match(r'\s*R\s*(\d+)',why[m.end():]); 
            if r: known.add(int(r.group(1))); known.add(int(m.group(2).replace(',',''))+1)
        a=q['answers'][0]
        ma=re.match(r'\$?(\d[\d,]*)',a)
        if ma and int(ma.group(1).replace(',','')) not in known and not re.search(r'[A-Za-z×]',a): flag+=1; print('L%d %s answer %s not derived | Q: %s | WHY: %s'%(n,p,a,st(q['q'])[:150],why[:200]))
print('fill items checked',tot,'flags',flag)
