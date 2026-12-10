# Adds course-page cards for Elina Lessons 30-34 (rest of April, new May section). One-time, asserted.
import re,glob,html
base='/home/claude/kgh/elina/'; p=base+'index.html'; t=open(p,encoding='utf-8').read()
assert 'Lesson30_' not in t
D={30:('2027-04-20','Tue, Apr 20','mar. 20 avr.','🕰️','sky','0.10s'),31:('2027-04-27','Tue, Apr 27','mar. 27 avr.','🎉','tangerine','0.14s'),
   32:('2027-05-04','Tue, May 4','mar. 4 mai','🏖️','sun','0.02s'),33:('2027-05-11','Tue, May 11','mar. 11 mai','🗺️','grape','0.06s'),
   34:('2027-05-18','Tue, May 18','mar. 18 mai','🌟','berry','0.10s')}
def card(n):
    f=glob.glob(base+f'Elina_Lesson{n}_*.html'); assert len(f)==1
    s=open(f[0],encoding='utf-8').read()
    title=re.search(r'<title>.*?Lesson %d: (.*?)</title>'%n,s).group(1)
    sec=re.search(r'<section class="slide[^>]*>(.*?)</section>',s,re.S).group(1)
    k=sec.index('Today I can'); parts=[x.strip() for x in re.sub(r'<[^>]+>','\n',sec[k:]).split('\n') if x.strip()]
    en,fr=html.unescape(parts[1]),html.unescape(parts[2])
    d,den,dfr,emo,col,dl=D[n]
    return f'''    <a class="lesson" data-date="{d}" href="{f[0].split('/')[-1]}" style="--ac:var(--{col}); animation-delay:{dl}">
      <div class="row1">
        <div class="num"><small>LESSON</small>{n}</div>
        <div class="emoji">{emo}</div>
      </div>
      <div class="when">📅 {den} <span class="fr-d">· {dfr}</span></div>
      <h3>{title}</h3>
      <div class="theme-en">I can {en}</div>
      <div class="theme-fr">Je peux {fr}</div>
      <span class="go">Start lesson <span class="arr">&rarr;</span></span>
    </a>
'''
k=t.index('href="Elina_Lesson29_'); end=t.index('    </a>\n',k)+len('    </a>\n')
tail=t[end:]; assert tail.startswith('\n  </div>\n\n  <footer>'), repr(tail[:40])
may='\n  <div class="seclabel">\n    <h2>May / Mai</h2>\n    <span class="line"></span>\n  </div>\n\n  <div class="grid">\n\n'+'\n'.join(card(n) for n in (32,33,34))+'\n  </div>\n'
t=t[:end]+'\n'+'\n'.join(card(n) for n in (30,31))+'\n  </div>\n'+may+tail[len('\n  </div>\n'):]
assert t.count('29 lessons')==1; t=t.replace('29 lessons','34 lessons')
open(p,'w',encoding='utf-8').write(t); print('ok')
