# Adds course-page cards for Bérénice Episodes 24-30 (rest of March, new April section). One-time, asserted.
import re,json,glob,regex
base='/home/claude/kgh/berenice/'; p=base+'index.html'; t=open(p,encoding='utf-8').read()
assert 'Lesson24_' not in t
D={24:('2027-03-10','Wed, Mar 10','mer. 10 mars','teal','0.06s'),25:('2027-03-17','Wed, Mar 17','mer. 17 mars','amber','0.10s'),
   26:('2027-03-24','Wed, Mar 24','mer. 24 mars','coral','0.14s'),27:('2027-03-31','Wed, Mar 31','mer. 31 mars','lime','0.18s'),
   28:('2027-04-07','Wed, Apr 7','mer. 7 avr.','violet','0.02s'),29:('2027-04-14','Wed, Apr 14','mer. 14 avr.','teal','0.06s'),
   30:('2027-04-21','Wed, Apr 21','mer. 21 avr.','amber','0.10s')}
def e(x): return x.replace('&','&amp;').replace("'",'&#x27;')
def card(n):
    f=glob.glob(base+f'Berenice_Lesson{n}_*.html'); assert len(f)==1
    s=open(f[0],encoding='utf-8').read(); L=json.loads(re.search(r'^const L = (.*);\s*$',s,re.M).group(1)); i=L['slides'][0]
    d,en,fr,col,dl=D[n]; title=L['lesson'].split(' — ',1)[1]
    return f'''    <a class="lesson" data-date="{d}" href="{f[0].split('/')[-1]}" style="--ac:var(--{col}); animation-delay:{dl}">
      <div class="row1">
        <div class="num"><small>EPISODE</small>{n}</div>
        <div class="emoji">{regex.findall(r'\X',i['emojis'])[0]}</div>
      </div>
      <div class="when">📅 {en} <span class="fr-d">· {fr}</span></div>
      <h3>{e(title)}</h3>
      <div class="theme-en">{e(i['goal'])}</div>
      <div class="theme-fr">{e(i['goalFr'])}</div>
      <span class="go">Start episode <span class="arr">&rarr;</span></span>
    </a>
'''
k=t.index('href="Berenice_Lesson23_'); end=t.index('    </a>\n',k)+len('    </a>\n')
tail=t[end:]; assert tail.startswith('\n  </div>\n\n  <footer>'), repr(tail[:40])
april='\n  <div class="seclabel">\n    <h2>April / Avril</h2>\n    <span class="line"></span>\n  </div>\n\n  <div class="grid">\n\n'+'\n'.join(card(n) for n in (28,29,30))+'\n  </div>\n'
t=t[:end]+'\n'+'\n'.join(card(n) for n in (24,25,26,27))+'\n  </div>\n'+april+tail[len('\n  </div>\n'):]
assert t.count('23 episodes')==1; t=t.replace('23 episodes','30 episodes')
open(p,'w',encoding='utf-8').write(t); print('ok')
