import json,re,sys
sys.path.insert(0,'.')
from dump import load
F={17:'Camille_Lesson17_FeelingsAndEmotions.html',18:'Camille_Lesson18_MyBestFriend.html',19:'Camille_Lesson19_AnimalChampions.html',20:'Camille_Lesson20_AtTheRestaurant.html',21:'Camille_Lesson21_SpringIsHere.html',22:'Camille_Lesson22_MyTown.html'}
FRKEYS={'fr','subFr','goalFr','afr','whyFr','frameFr','doneFr','connFr','msgFr'}
def walk(o,path,out):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='ofr':
                for i,x in enumerate(v): out.append((path+'.ofr[%d]'%i,x,True))
            elif k in FRKEYS and isinstance(v,str): out.append((path+'.'+k,v,True))
            elif k in('how','starters','opts') or (k=='items' and v and isinstance(v[0],list)):
                for i,x in enumerate(v):
                    out.append((path+'.%s[%d].en'%(k,i),x[-2],False)); out.append((path+'.%s[%d].fr'%(k,i),x[-1],True))
            elif k in('a','b') and isinstance(v,list):
                out.append((path+'.'+k+'.en',v[1],False)); out.append((path+'.'+k+'.fr',v[2],True))
            elif isinstance(v,(dict,list)): walk(v,path+'.'+k,out)
            elif isinstance(v,str): out.append((path+'.'+k,v,False))
    elif isinstance(o,list):
        for i,x in enumerate(o): walk(x,path+'[%d]'%i,out)
for n,f in F.items():
    L=load(f); out=[]; walk(L,'L%d'%n,out)
    raw=json.dumps(L,ensure_ascii=False)
    print(n,'nbsp',raw.count(' '),'nnbsp',raw.count(' '),'curly apos',raw.count('’'),'ellipsis…',raw.count('…'),'...',raw.count('...'),'dblspace',raw.count('  '))
    if n==17: continue
    for p,s,isfr in out:
        if isfr:
            # strip quoted english « ... »
            t=re.sub(r'« [^»]* »','«»',s)
            # english after colon patterns: skip segments with English words
            for m in re.finditer(r'\S[!?;:]',t):
                seg=t[max(0,m.start()-25):m.end()+5]
                ch=t[m.start()]
                if ch in '!?…': continue
                print('  FR nospace',p,'|',seg)
            if re.search(r'«\S|\S»',s): print('  FR guillemet',p,s)
            if '“' in s or '”' in s: print('  FR curly quotes',p,s)
        else:
            if re.search(r' [!?;:](?!\w)',s) and 'tutor' not in p: print('  EN space-before-punct',p,s)
            if '«' in s: print('  EN guillemets',p,s)
