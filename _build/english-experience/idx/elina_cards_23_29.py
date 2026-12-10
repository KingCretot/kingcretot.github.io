# Adds course-page cards for Elina Lessons 23-29 (March and April sections). One-time, asserted.
p='/home/claude/kgh/elina/index.html'; t=open(p,encoding='utf-8').read()
assert 'Lesson23_' not in t
C=[(23,'2027-03-02','Tue, Mar 2','mar. 2 mars','Elina_Lesson23_AtThePark.html','🌳','grass','0.02s','At the Park',
    'I can ask and answer at the park: "What are you doing? I am flying a kite."',
    'Je peux poser une question et répondre, au parc : « Qu\'est-ce que tu fais ? Je fais voler un cerf-volant. »'),
   (24,'2027-03-09','Tue, Mar 9','mar. 9 mars','Elina_Lesson24_SpringGarden.html','🌷','grape','0.06s','Spring Garden',
    'I can ask where something is, and answer: "Where is the frog? It is in the pond."',
    'Je peux demander où est quelque chose, et répondre : « Où est la grenouille ? Elle est dans la mare. »'),
   (25,'2027-03-16','Tue, Mar 16','mar. 16 mars','Elina_Lesson25_TheBirthdayParty.html','🎂','tangerine','0.10s','The Birthday Party',
    'I can ask and answer at a birthday party: "How old are you? I am seven years old."',
    'Je peux poser des questions et répondre, à une fête d\'anniversaire : « Tu as quel âge ? J\'ai sept ans. »'),
   (26,'2027-03-23','Tue, Mar 23','mar. 23 mars','Elina_Lesson26_TheEggHunt.html','🥚','sun','0.14s','The Egg Hunt',
    'I can ask and answer at the egg hunt: "How many eggs did you find? I found ten eggs."',
    'Je peux poser une question et répondre, à la chasse aux œufs : « Tu as trouvé combien d\'œufs ? J\'ai trouvé dix œufs. »'),
   (27,'2027-03-30','Tue, Mar 30','mar. 30 mars','Elina_Lesson27_AtTheZoo.html','🐧','sky','0.18s','At the Zoo',
    'I can ask what an animal can do, and answer: "Can a penguin swim? Yes, it can."',
    'Je peux demander ce qu\'un animal peut faire, et répondre : « Est-ce qu\'un manchot peut nager ? Oui, il peut. »'),
   (28,'2027-04-06','Tue, Apr 6','mar. 6 avr.','Elina_Lesson28_MySchoolDay.html','🏫','berry','0.02s','My School Day',
    'I can ask and answer about my school day: "When do you eat lunch? At twelve o\'clock, I eat lunch."',
    'Je peux poser des questions sur ma journée d\'école et répondre : « Quand est-ce que tu déjeunes ? À midi, je déjeune. »'),
   (29,'2027-04-13','Tue, Apr 13','mar. 13 avr.','Elina_Lesson29_AtTheShop.html','🛍️','grass','0.06s','At the Shop',
    'I can ask the price and ask politely: "How much is the kite? I would like the kite, please."',
    'Je peux demander le prix et demander poliment : « Combien coûte le cerf-volant ? Je voudrais le cerf-volant, s\'il vous plaît. »')]
import os
def card(c):
    n,d,en,fr,href,emo,col,dl,title,ge,gf=c
    assert os.path.exists('/home/claude/kgh/elina/'+href)
    return f'''    <a class="lesson" data-date="{d}" href="{href}" style="--ac:var(--{col}); animation-delay:{dl}">
      <div class="row1">
        <div class="num"><small>LESSON</small>{n}</div>
        <div class="emoji">{emo}</div>
      </div>
      <div class="when">📅 {en} <span class="fr-d">· {fr}</span></div>
      <h3>{title}</h3>
      <div class="theme-en">{ge}</div>
      <div class="theme-fr">{gf}</div>
      <span class="go">Start lesson <span class="arr">&rarr;</span></span>
    </a>
'''
def sec(name,cs): return f'\n  <div class="seclabel">\n    <h2>{name}</h2>\n    <span class="line"></span>\n  </div>\n\n  <div class="grid">\n\n'+'\n'.join(card(c) for c in cs)+'\n  </div>\n'
k=t.index('href="Elina_Lesson22_'); end=t.index('    </a>\n',k)+len('    </a>\n')
tail=t[end:]; assert tail.startswith('\n  </div>\n\n  <footer>'), repr(tail[:40])
ins=end+len('\n  </div>\n')
t=t[:ins]+sec('March / Mars',C[:5])+sec('April / Avril',C[5:])+t[ins:]
assert t.count('22 lessons')==1; t=t.replace('22 lessons','29 lessons')
open(p,'w',encoding='utf-8').write(t); print('ok')
