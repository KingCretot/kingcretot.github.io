import json,re,sys,glob,html
who=sys.argv[1]; W=who.capitalize(); base=f'/home/claude/kgh/{who}/'
DATES={18:('2027-02-26','Fri, Feb 26','ven. 26 févr.'),19:('2027-03-05','Fri, Mar 5','ven. 5 mars'),20:('2027-03-12','Fri, Mar 12','ven. 12 mars'),21:('2027-03-19','Fri, Mar 19','ven. 19 mars'),22:('2027-03-26','Fri, Mar 26','ven. 26 mars')}
COL={18:('grass','0.14s'),19:('grape','0.02s'),20:('tangerine','0.06s'),21:('sky','0.10s'),22:('berry','0.14s')}
def e(t): return t.replace('&','&amp;').replace("'",'&#x27;')
import unicodedata
def first_emoji(s):
    import regex
    return regex.findall(r'\X',s)[0]
cards={}
for n in range(18,23):
    f=glob.glob(base+f'{W}_Lesson{n}_*.html'); assert len(f)==1,f
    s=open(f[0],encoding='utf-8').read(); L=json.loads(re.search(r'^const L = (.*);\s*$',s,re.M).group(1)); i=L['slides'][0]
    title=L['lesson'].split(' — ',1)[1]; d=DATES[n]; c=COL[n]
    cards[n]=f'''    <a class="lesson" data-date="{d[0]}" href="{f[0].split('/')[-1]}" style="--ac:var(--{c[0]}); animation-delay:{c[1]}">
      <div class="row1">
        <div class="num"><small>LESSON</small>{n}</div>
        <div class="emoji">{first_emoji(i['emojis'])}</div>
      </div>
      <div class="when">📅 {d[1]} <span class="fr-d">· {d[2]}</span></div>
      <h3>{e(title)}</h3>
      <div class="theme-en">{e(i['goal'])}</div>
      <div class="theme-fr">{e(i['goalFr'])}</div>
      <span class="go">Start lesson <span class="arr">&rarr;</span></span>
    </a>
'''
p=base+'index.html'; t=open(p,encoding='utf-8').read()
assert 'Lesson18_' not in t
k=t.index(f'href="{W}_Lesson17_'); end=t.index('    </a>\n',k)+len('    </a>\n')
tail=t[end:]; assert tail.startswith('\n  </div>'), repr(tail[:40])
march='\n  <div class="seclabel">\n    <h2>March / Mars</h2>\n    <span class="line"></span>\n  </div>\n\n  <div class="grid">\n\n'+'\n'.join(cards[n] for n in (19,20,21,22))+'\n  </div>'
t=t[:end]+'\n'+cards[18]+'\n  </div>'+'\n'+march+tail[len('\n  </div>'):]
assert t.count('17 lessons')==1; t=t.replace('17 lessons','22 lessons')
open(p,'w',encoding='utf-8').write(t); print('ok',who)
