import json, re, sys, os
D='/home/claude/kingcretot.github.io/hugo/'
FILES={18:'Hugo_Lesson18_RecordsAndLegends.html',19:'Hugo_Lesson19_HaveYouEverChallenge.html',20:'Hugo_Lesson20_TheGamingDebate.html',21:'Hugo_Lesson21_InventionsThatChangedTheGame.html',22:'Hugo_Lesson22_TheGreatestMatchEver.html',17:'Hugo_Lesson17_WhoDoIWantToBecome.html'}
def load(n, fn=None):
    p=D+(fn or FILES[n]); lines=open(p,encoding='utf-8').read().split('\n')
    idx=[i for i,l in enumerate(lines) if l.startswith('const L = ')]
    assert len(idx)==1
    l=lines[idx[0]]; assert l.endswith(';')
    return json.loads(l[len('const L = '):-1])
def save(n,obj):
    p=D+FILES[n]; lines=open(p,encoding='utf-8').read().split('\n')
    idx=[i for i,l in enumerate(lines) if l.startswith('const L = ')]
    assert len(idx)==1
    lines[idx[0]]='const L = '+json.dumps(obj,ensure_ascii=False)+';'
    open(p,'w',encoding='utf-8').write('\n'.join(lines))
def S(obj,t):
    return [s for s in obj['slides'] if s['type']==t][0]
def rep(d,k,old,new):
    assert d[k]==old, (k, d[k], old)
    d[k]=new
def sub(d,k,old,new):
    assert isinstance(d[k],str) and d[k].count(old)==1, (k,d[k],old)
    d[k]=d[k].replace(old,new)
