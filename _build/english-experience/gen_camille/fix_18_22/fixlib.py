"""Helpers for the second-review fixes of Camille Lessons 18-22.
Only the single `const L = {...};` line of a lesson file is rewritten."""
import json
D='/home/claude/kingcretot.github.io/camille/'
PRE='const L = '
def read(fn):
    lines=open(D+fn,encoding='utf-8').read().split('\n')
    idx=[i for i,l in enumerate(lines) if l.startswith(PRE)]
    assert len(idx)==1, idx
    i=idx[0]; line=lines[i]
    assert line.endswith(';')
    L=json.loads(line[len(PRE):-1])
    assert PRE+json.dumps(L,ensure_ascii=False)+';'==line, 'round trip differs'
    return lines,i,L
def write(fn,lines,i,L):
    new=PRE+json.dumps(L,ensure_ascii=False)+';'
    assert '\n' not in new and '\\"' not in new
    before=list(lines); lines[i]=new
    assert [a for k,a in enumerate(before) if k!=i]==[a for k,a in enumerate(lines) if k!=i]
    open(D+fn,'w',encoding='utf-8').write('\n'.join(lines))
def slide(L,t):
    s=[x for x in L['slides'] if x['type']==t]; assert len(s)==1; return s[0]
def setv(obj,key,old,new):
    assert obj[key]==old, ('unexpected old value',key,obj[key])
    assert old!=new
    obj[key]=new
def sub(obj,key,old,new):
    assert obj[key].count(old)==1, ('old text not found once',key,old,obj[key])
    obj[key]=obj[key].replace(old,new)
