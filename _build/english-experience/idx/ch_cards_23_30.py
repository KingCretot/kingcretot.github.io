# Adds course-page cards for Camille or Hugo Lessons 23-30 (April and May sections). One-time, asserted.
# Also adds Bérénice Episodes 31-34 when called with "berenice".
import json,re,sys,glob,regex
who=sys.argv[1]; W={'camille':'Camille','hugo':'Hugo','berenice':'Berenice'}[who]; base=f'/home/claude/kgh/{who}/'
if who=='berenice':
    D={31:('2027-04-28','Wed, Apr 28','mer. 28 avr.','coral','0.14s'),32:('2027-05-05','Wed, May 5','mer. 5 mai','lime','0.02s'),33:('2027-05-12','Wed, May 12','mer. 12 mai','violet','0.06s'),34:('2027-05-19','Wed, May 19','mer. 19 mai','teal','0.10s')}
    first,last,same,new,label,go,old,newc=31,34,(31,),(32,33,34),'EPISODE','Start episode','30 episodes','34 episodes'; prev=30
else:
    D={23:('2027-04-02','Fri, Apr 2','ven. 2 avr.','grass','0.02s'),24:('2027-04-09','Fri, Apr 9','ven. 9 avr.','grape','0.06s'),25:('2027-04-16','Fri, Apr 16','ven. 16 avr.','tangerine','0.10s'),26:('2027-04-23','Fri, Apr 23','ven. 23 avr.','sky','0.14s'),27:('2027-04-30','Fri, Apr 30','ven. 30 avr.','berry','0.18s'),
       28:('2027-05-07','Fri, May 7','ven. 7 mai','grass','0.02s'),29:('2027-05-14','Fri, May 14','ven. 14 mai','grape','0.06s'),30:('2027-05-21','Fri, May 21','ven. 21 mai','tangerine','0.10s')}
    first,last,same,new,label,go,old,newc=23,30,(),(28,29,30),'LESSON','Start lesson','22 lessons','30 lessons'; prev=22
def e(t): return t.replace('&','&amp;').replace("'",'&#x27;')
def card(n):
    f=glob.glob(base+f'{W}_Lesson{n}_*.html'); assert len(f)==1,f
    s=open(f[0],encoding='utf-8').read(); L=json.loads(re.search(r'^const L = (.*);\s*$',s,re.M).group(1)); i=L['slides'][0]
    d,en,fr,col,dl=D[n]; title=L['lesson'].split(' — ',1)[1]
    return f'''    <a class="lesson" data-date="{d}" href="{f[0].split('/')[-1]}" style="--ac:var(--{col}); animation-delay:{dl}">
      <div class="row1">
        <div class="num"><small>{label}</small>{n}</div>
        <div class="emoji">{regex.findall(r'\X',i['emojis'])[0]}</div>
      </div>
      <div class="when">📅 {en} <span class="fr-d">· {fr}</span></div>
      <h3>{e(title)}</h3>
      <div class="theme-en">{e(i['goal'])}</div>
      <div class="theme-fr">{e(i['goalFr'])}</div>
      <span class="go">{go} <span class="arr">&rarr;</span></span>
    </a>
'''
def sec(name,ns): return f'\n  <div class="seclabel">\n    <h2>{name}</h2>\n    <span class="line"></span>\n  </div>\n\n  <div class="grid">\n\n'+'\n'.join(card(n) for n in ns)+'\n  </div>\n'
p=base+'index.html'; t=open(p,encoding='utf-8').read()
assert f'Lesson{first}_' not in t
k=t.index(f'href="{W}_Lesson{prev}_'); end=t.index('    </a>\n',k)+len('    </a>\n')
tail=t[end:]; assert tail.startswith('\n  </div>\n'), repr(tail[:40])
ins=end+len('\n  </div>\n')
if who=='berenice': t=t[:end]+'\n'+'\n'.join(card(n) for n in same)+'\n  </div>\n'+sec('May / Mai',new)+t[ins:]
else: t=t[:ins]+sec('April / Avril',(23,24,25,26,27))+sec('May / Mai',new)+t[ins:]
assert t.count(old)==1,old; t=t.replace(old,newc)
for c in set(x[3] for x in D.values()): assert f'--{c}:' in t, c
open(p,'w',encoding='utf-8').write(t); print('ok',who,t.count('class="lesson"'))
