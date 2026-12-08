import json
def rnd(d): return int((d+5)//10*10)
def trace(a,b,force=None):
    s=str(a); steps=[]; cur=0; started=False; force=list(force or [])
    for i,ch in enumerate(s):
        cur=cur*10+int(ch)
        if not started and cur<b and i<len(s)-1: continue
        started=True
        q=cur//b; est=min(9,cur//rnd(b)) if rnd(b) else q; raw=cur//rnd(b)
        if force: q=force.pop(0)
        steps.append(dict(i=i,partial=cur,q=q,est=est,raw=raw,prod=q*b,diff=cur-q*b))
        cur=cur-q*b
    return steps
def dv(a,b): return a//b, a%b
def ld(a,b,upto=None,final=False,force=None):
    """ASCII long division. upto=(k,stage): k = index of quotient step, stage in
    'd' (digit written), 'm' (product written), 's' (difference written), 'b' (next digit brought down).
    upto None & final False -> blank problem. final True -> finished with R."""
    s=str(a); off=len(str(b))+3; st=trace(a,b,force)
    if final: upto=(len(st)-1,'s')
    qline=[' ']*(off+len(s)); lines=[]
    if upto is not None:
        K,stage=upto
        for k,t in enumerate(st[:K+1]):
            col=off+t['i']; qline[col]=str(t['q'])
            if k==K and stage=='d': break
            p='-'+str(t['prod']); lines.append(' '*(col+1-len(p))+p); lines.append(' '*(col+1-len(p))+'-'*len(p))
            if k==K and stage=='m': break
            dstr=str(t['diff'])
            if k<K or stage=='b':
                if k+1<len(st):
                    nxt=s[st[k+1]['i']]; dd=dstr+nxt; lines.append(' '*(col+2-len(dd))+dd)
                else: lines.append(' '*(col+1-len(dstr))+dstr)
            else: lines.append(' '*(col+1-len(dstr))+dstr)
    q=''.join(qline).rstrip()
    if final and st[-1]['diff']: q+=' R'+str(st[-1]['diff'])
    return '\n'.join([q,' '*(off-1)+'_'*(len(s)+1),f'{b} ) {s}']+lines)
def RA(q,r):
    if r==0: return [str(q)]+([f'{q:,}'] if q>=1000 else [])
    return [f'{q} R {r}',f'{q}R{r}',f'{q} r {r}',f'{q} remainder {r}',f'{q} rem {r}',f'{q} r{r}']
def qr(a,b):
    q,r=dv(a,b); return f'{q} R {r}' if r else f'{q}'
def n(x): return f'{x:,}'
def chk(a,b):
    q,r=dv(a,b); return f'{n(q)} × {b} + {r} = {n(a)}' if r else f'{n(q)} × {b} = {n(a)}'
def good(a,b):  # estimate by rounding works at every step
    return all(t['est']==t['q'] for t in trace(a,b))

def offs(a,b): return [t['raw']-t['q'] for t in trace(a,b)]
def rawok(a,b): return all(t['raw']<=9 for t in trace(a,b))
def nadj(a,b): return sum(1 for x in offs(a,b) if x)
