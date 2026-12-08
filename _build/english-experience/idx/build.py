import re,glob,json,html
R='/home/claude/kingcretot.github.io/'
def esc_b(t): return t.replace('&','&amp;').replace("'","&#x27;").replace('"','&quot;')
def card(date,href,ac,delay,label,n,emoji,when,title,en,fr,go,badge='',mk=''):
    return ('    <a class="lesson" data-date="%s" href="%s" style="--ac:var(--%s); animation-delay:%s">\n%s      <div class="row1">\n        <div class="num"><small>%s</small>%s</div>\n        <div class="emoji">%s</div>\n      </div>\n      <div class="when">%s</div>\n      <h3>%s</h3>\n      <div class="theme-en">%s</div>\n      <div class="theme-fr">%s</div>\n      <span class="go">%s <span class="arr">&rarr;</span></span>\n    </a>\n'
            % (date,href,ac,delay,badge,label,n,emoji,when,title,en,fr,go))
def sec(t,style=''): return '  <div class="seclabel"%s>\n    <h2>%s</h2>\n    <span class="line"></span>\n  </div>\n' % (style,t)
def rep1(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)

# ---------------- BERENICE
p=R+'berenice/index.html'; s=open(p,encoding='utf-8').read()
s=rep1(s,'<title>Berenice — English Lessons','<title>Bérénice — English Lessons')
s=rep1(s,"<h1>Berenice's <span","<h1>Bérénice's <span")
s=rep1(s,'Season One: a talk-show format where','Two seasons, one talk-show format where')
s=rep1(s,"Saison Un : un format d'émission où","Deux saisons, un format d'émission où")
s=rep1(s,'📚 16 episodes','📚 23 episodes')
s=rep1(s,'<span class="badge-new">FINALE</span>','<span class="badge-new" style="right:66px">SEASON ONE FINALE</span>')
# episode 9: cut and move
m=re.search(r'    <a class="lesson" href="Berenice_Lesson9_IfIWere\.html".*?</a>\n\n',s,re.S); assert m
c9=m.group(0); s=s.replace(c9,'')
c9=rep1(c9,'<a class="lesson" href=','<a class="lesson" data-date="2026-12-12" href=')
c9=rep1(c9,'📅 December · décembre <span class="mk">Make-up lesson, date to be set · Cours de rattrapage, date à fixer</span>','📅 Sat, Dec 12 <span class="fr-d">· sam. 12 déc.</span> <span class="mk">Make-up lesson · Cours de rattrapage</span>')
c9=rep1(c9,'animation-delay:0.06s','animation-delay:0.10s')
a10='href="Berenice_Lesson10_ThatMustHaveBeen.html" style="--ac:var(--lime); animation-delay:0.10s"'
s=rep1(s,a10,a10.replace('0.10s','0.06s'))
a13='    <a class="lesson" data-date="2026-12-16" href="Berenice_Lesson13_ThenVsNow.html" style="--ac:var(--violet); animation-delay:0.10s">'
s=rep1(s,a13,c9+a13.replace('0.10s','0.14s'))
a14='href="Berenice_Lesson14_FirstThenFinally.html" style="--ac:var(--amber); animation-delay:0.14s"'
s=rep1(s,a14,a14.replace('0.14s','0.18s'))
# season one heading
SEASON=' style="margin-bottom:-22px"'
first=sec('September / Septembre')
assert s.count('  <div class="seclabel">\n    <h2>September / Septembre</h2>')==1
s=s.replace('  <div class="seclabel">\n    <h2>September / Septembre</h2>', sec('🎬 Season One · Saison 1',SEASON).rstrip('\n')+'\n\n  <div class="seclabel">\n    <h2>September / Septembre</h2>')
B=[(17,'RaceDayNerves','2027-01-20','Wed, Jan 20','mer. 20 janv.'),(18,'HaveYouEver','2027-01-27','Wed, Jan 27','mer. 27 janv.'),
   (19,'TheNightItAllWentWrong','2027-02-03','Wed, Feb 3','mer. 3 févr.'),(20,'ScreenTime','2027-02-10','Wed, Feb 10','mer. 10 févr.'),
   (21,'TheSoundtrackOfMyLife','2027-02-17','Wed, Feb 17','mer. 17 févr.'),(22,'SheToldMeThat','2027-02-24','Wed, Feb 24','mer. 24 févr.'),
   (23,'BreakingNews','2027-03-03','Wed, Mar 3','mer. 3 mars')]
cols=['coral','violet','amber','lime','teal','coral','violet']
groups={'01':[], '02':[], '03':[]}
for (n,name,date,en,fr),col in zip(B,cols):
    f='Berenice_Lesson%d_%s.html'%(n,name); t=open(R+'berenice/'+f,encoding='utf-8').read()
    i=t.index('{"type": "intro"'); intro,_=json.JSONDecoder().raw_decode(t[i:])
    lesson=re.search(r'"lesson": "Lesson %d — (.*?)"'%n,t).group(1)
    emoji=intro['title'].split(' ')[0]
    assert intro['title'].startswith(emoji+' '+lesson),(intro['title'],lesson)
    g=groups[date[5:7]]
    delay='0.%02ds'%(2+4*len(g)+(8 if date[5:7]=='01' else 0))
    g.append(card(date,f,col,delay,'EPISODE',n,emoji,'📅 %s <span class="fr-d">· %s</span>'%(en,fr),esc_b(lesson).replace('&quot;','"'),esc_b(intro['goal']),esc_b(intro['goalFr']),'Start episode'))
    print(n,emoji,lesson,'|',intro['goal'])
new=('\n'+sec('🎬 Season Two · Saison 2',SEASON)+'\n'+sec('January / Janvier')+'\n  <div class="grid">\n\n'+'\n'.join(groups['01'])+'\n  </div>\n\n'
     +sec('February / Février')+'\n  <div class="grid">\n\n'+'\n'.join(groups['02'])+'\n  </div>\n\n'
     +sec('March / Mars')+'\n  <div class="grid">\n\n'+'\n'.join(groups['03'])+'\n  </div>\n')
s=rep1(s,'  </div>\n\n  <footer>','  </div>\n'+new+'\n  <footer>')
open(p,'w',encoding='utf-8').write(s)

# ---------------- ELINA
p=R+'elina/index.html'; s=open(p,encoding='utf-8').read()
s=rep1(s,'</span> 16 lessons</span>','</span> 22 lessons</span>')
s=rep1(s,'      <span class="badge-new">NEWEST</span>\n','')
s=rep1(s,'<h3>Year-End Celebration</h3>','<h3>Half-Year Review</h3>')
s=rep1(s,'A fun review of everything learned this year.','A fun review of everything learned so far, with a party for finishing the first half.')
s=rep1(s,'Une révision amusante de tout ce qui a été appris cette année.',"Une révision amusante de tout ce qui a été appris jusqu'ici, avec une fête pour la fin de la première moitié.")
E_=[(17,'MyPets','2027-01-19','Tue, Jan 19','mar. 19 janv.','🐾','grape'),(18,'MyLunch','2027-01-26','Tue, Jan 26','mar. 26 janv.','🍽️','grass'),
    (19,'ToysAndGames','2027-02-02','Tue, Feb 2','mar. 2 févr.','🧸','sky'),(20,'CarnivalCostumes','2027-02-09','Tue, Feb 9','mar. 9 févr.','🎭','sun'),
    (21,'MyRoom','2027-02-16','Tue, Feb 16','mar. 16 févr.','🛏️','tangerine'),(22,'MyFriends','2027-02-23','Tue, Feb 23','mar. 23 févr.','💛','berry')]
groups={'01':[], '02':[]}
for n,name,date,en,fr,emoji,col in E_:
    f='Elina_Lesson%d_%s.html'%(n,name); t=open(R+'elina/'+f,encoding='utf-8').read()
    title=re.search(r"<title>Elina's English — Lesson %d: (.*?)</title>"%n,t).group(1)
    m=re.search(r'<div class="big-goal"><small>Today I can… / Aujourd\'hui, je peux…</small>(.*?)<span class="fr">(.*?)</span></div>',t); assert m,f
    assert emoji in t,(n,emoji)
    g=groups[date[5:7]]
    delay='0.%02ds'%(2+4*len(g)+(8 if date[5:7]=='01' else 0))
    g.append(card(date,f,col,delay,'LESSON',n,emoji,'📅 %s <span class="fr-d">· %s</span>'%(en,fr),title,'I can '+m.group(1),'Je peux '+m.group(2),'Start lesson'))
    print(n,title,'|',m.group(1),'|',m.group(2))
tail='      <span class="go">Start lesson <span class="arr">&rarr;</span></span>\n    </a>\n\n  </div>\n\n  <footer>'
s=rep1(s,tail,'      <span class="go">Start lesson <span class="arr">&rarr;</span></span>\n    </a>\n\n'+'\n'.join(groups['01'])+'\n  </div>\n\n'+sec('February / Février')+'\n  <div class="grid">\n\n'+'\n'.join(groups['02'])+'\n  </div>\n\n  <footer>')
open(p,'w',encoding='utf-8').write(s)
