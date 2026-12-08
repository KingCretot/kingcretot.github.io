import json,sys
D='/home/claude/bb-src/_build/building-blocks/data/bailey_L%s.json'
d=json.load(open(D%sys.argv[1]))
print(list(d.keys()))
for k in ['tasks','also']: print(k,json.dumps(d[k],ensure_ascii=False,indent=1))
print('teacher keys',list(d['teacher'].keys())); print('NOTES',d['teacher']['notes']); print('PK',json.dumps(d['teacher'].get('packet_key'),ensure_ascii=False)[:3000])
for name,sl in (('teach',d['teach']['slides']),('slides',d['slides'])):
    for i,s in enumerate(sl): print(name,i,s.get('type'),'|',s.get('title','')[:50],'|',list(s.keys()))
print('practice',type(d['practice']), list(d['practice'].keys()) if isinstance(d['practice'],dict) else len(d['practice']))
print('packet',json.dumps(d['packet'],ensure_ascii=False)[:200])
