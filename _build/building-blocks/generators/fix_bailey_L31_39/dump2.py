import json,sys,re
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%s.json'
tag=re.compile(r'<[^>]+>')
seen={}
def st(v):
    if isinstance(v,str):
        v=re.sub(r'<br\s*/?>',' / ',v)
        v=tag.sub('',v).replace('&nbsp;',' ').replace('&gt;','>').replace('&lt;','<').replace('&amp;','&')
        return v
    if isinstance(v,list): return [st(x) for x in v]
    return v
def vis(v):
    if not v: return ''
    if v.get('kind')=='svg': return ' {svg}'
    t=st(v.get('text',''))
    if v.get('kind')=='passage':
        if t in seen: return ' {P%d}'%seen[t]
        seen[t]=len(seen)+1; return ' {P%d: %s}'%(seen[t],t)
    if v.get('kind')=='longdiv': return ' {ld: %s}'%t.replace('\n','⏎')
    return ' {%s: %s}'%(v.get('kind'),json.dumps({k:st(x) for k,x in v.items() if k!='kind'},ensure_ascii=False))
def q(x,pre):
    if x.get('type')=='fill':
        print('%s FILL %s => %s | why: %s | no: %s%s%s'%(pre,st(x['q']),x['answers'],st(x.get('why')),st(x.get('no')),(' | hint: '+st(x['hint'])) if x.get('hint') else '',vis(x.get('visual'))))
    else:
        print('%s MC %s%s'%(pre,st(x['q']),vis(x.get('visual'))))
        for i,c in enumerate(x['choices']):
            print('      %s %s%s'%('*' if i==x['a'] else '-',st(c),'' if i==x['a'] else '  [no: %s]'%st((x.get('no') or [None]*9)[i])))
        print('      why: %s%s'%(st(x.get('why')),(' | hint: '+st(x['hint'])) if x.get('hint') else ''))
        extra=set(x)-{'q','choices','a','why','no','hint','visual','type'}
        if extra: print('      EXTRA',{k:x[k] for k in extra})
def slide(s,pre):
    known={'type','kick','title','text','visual','steps','tip','notes','items','prompts','starters','words','buckets','done','sets'}
    print('\n%s <%s> %s — %s'%(pre,s['type'],s.get('kick',''),st(s.get('title',''))))
    if s.get('text'): print('   text: '+st(s['text'])+vis(s.get('visual')))
    elif s.get('visual'): print('   vis:'+vis(s['visual']))
    for st_ in s.get('steps',[]):
        if isinstance(st_,str): print('   step: '+st(st_)); continue
        print('   step: '+st(st_.get('text',''))+vis(st_.get('visual'))+(' EXTRA%s'%list(set(st_)-{'text','visual'}) if set(st_)-{'text','visual'} else ''))
    if s.get('tip'): print('   tip: '+st(s['tip']))
    if s.get('prompts'): print('   prompts:',st(s['prompts']),'starters:',st(s.get('starters')))
    for w in s.get('words',[]): print('   W %s (%s): %s | ex: %s'%(w['word'],w.get('pos'),st(w['meaning']),st(w['example'])))
    if s['type']=='sort':
        print('   buckets',s['buckets'])
        for it in s['items']: print('   - %s -> %d | %s | hint: %s'%(st(it['text']),it['b'],st(it.get('why')),st(it.get('hint'))))
    elif s['type']=='order':
        for it in s.get('items',[]): print('   - '+json.dumps(st(it) if not isinstance(it,dict) else {k:st(v) for k,v in it.items()},ensure_ascii=False))
    elif s['type'] in('tap','recall'):
        for j,x in enumerate(s.get('items') or []): q(x,'   [%d]'%j)
    elif s['type']=='check':
        for k,QS in enumerate(s['sets']):
            print('  -- SET %d'%(k+1))
            for j,x in enumerate(QS): q(x,'   [%d]'%j)
    elif s.get('items'): print('   ITEMS',json.dumps(s['items'],ensure_ascii=False)[:800])
    if s.get('done'): print('   done: '+st(s['done']))
    if s.get('notes'): print('   NOTES: '+' || '.join('%s: %s'%(k,st(v)) for k,v in s['notes'].items()))
    extra=set(s)-known
    if extra: print('   EXTRA',{k:st(s[k]) if isinstance(s[k],str) else s[k] for k in extra})
L=json.load(open(D%sys.argv[1])); part=sys.argv[2] if len(sys.argv)>2 else 'all'
if part in('all','teach'):
    print('TITLE',L['title'],'| GOAL',L['goal'],'\nCARD',L['card'],'\nWIN',L['win'])
    for i,s in enumerate(L['teach']['slides']): slide(s,'T%d'%(i+1))
if part in('all','after'):
    for i,s in enumerate(L['slides']): slide(s,'A%d'%(i+1))
if part in('all','rest'):
    print('\nPRACTICE',st(L['practice'].get('intro')),{k:v for k,v in L['practice'].items() if k not in('intro','questions')})
    for j,x in enumerate(L['practice']['questions']): q(x,'   [%d]'%j)
    print('\nPACKET',L['packet']['title'])
    for pi,pg in enumerate(L['packet']['pages']):
        print(' PAGE',pi+1)
        for sec in pg:
            print('  §',' | '.join('%s=%s'%(k,st(v)) for k,v in sec.items() if k!='items'))
            for it in sec.get('items',[]): print('     ·',json.dumps({k:st(v) for k,v in it.items()},ensure_ascii=False) if isinstance(it,dict) else st(it))
    T=L['teacher']
    print('\nOBJ',T['objective']); 
    for m in T['materials']: print(' MAT',m)
    for b in T['plan']: print(' PLAN',b['time'],b['block'],'::',b['do'])
    for w in T['watch']: print(' WATCH',w)
    for k in T['packet_key']: print(' KEY',k)
    print('NOTES',T['notes']); print({k:v for k,v in T.items() if k not in('objective','materials','plan','watch','packet_key','notes')})
    for t in L['tasks']: print(' TASK',t)
    print('ALSO',L['also'])
