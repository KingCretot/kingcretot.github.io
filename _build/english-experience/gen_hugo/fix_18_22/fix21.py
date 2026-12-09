from lib import *
o=load(21)
c=S(o,'chat')
q=c['items'][0]
rep(q,'q',"Hi Hugo! Have you done anything new since last Friday? What did you do?","Hi Hugo! Have you done anything new since our last lesson? What did you do?")
rep(q,'fr',"Salut Hugo ! As-tu fait quelque chose de nouveau depuis vendredi dernier ? Qu'as-tu fait ?","Salut Hugo ! As-tu fait quelque chose de nouveau depuis notre dernière leçon ? Qu'as-tu fait ?")
sub(c,'tutor',"Question 1 and 2 bring back","Questions 1 and 2 bring back")
v=S(o,'vocab')['items'][0]
rep(v,'ex',"The inventor of the goal net was an engineer from Liverpool.","The inventor of the goal net was an engineer in Liverpool.")
w=S(o,'wheel')
q=w['items'][1]
rep(q,'q',"Yellow and red cards were first used in 1970. How do you think referees warned players before that?","Yellow and red cards were introduced in 1970. How do you think referees warned players before that?")
rep(q,'fr',"Les cartons jaunes et rouges ont été utilisés pour la première fois en 1970. À ton avis, comment les arbitres avertissaient-ils les joueurs avant ?","Les cartons jaunes et rouges ont été introduits en 1970. À ton avis, comment les arbitres avertissaient-ils les joueurs avant ?")
sub(w,'tutor',"goal nets, 1889 (John Brodie, Liverpool); cards first used at the 1970 World Cup.","goal nets, 1889 (John Brodie, an engineer in Liverpool); cards introduced at the 1970 World Cup (only yellow cards were shown there; the first World Cup red card was shown in 1974).")
s=S(o,'sort')
i0=s['items'][0]
rep(i0,'s',"Goal nets ___ (invent) by an engineer from Liverpool in 1889.","Goal nets ___ (invent) by a Liverpool engineer in 1889.")
i3=s['items'][3]
rep(i3,'s',"Yellow and red cards ___ (show) for the first time at the 1970 World Cup.","Yellow and red cards ___ (introduce) at the 1970 World Cup.")
rep(i3,'why',"A finished time (1970), a plural subject → WERE SHOWN.","A finished time (1970), a plural subject → WERE INTRODUCED.")
rep(i3,'fr',"Les cartons jaunes et rouges ___ (montrer) pour la première fois à la Coupe du monde 1970.","Les cartons jaunes et rouges ___ (introduire) à la Coupe du monde 1970.")
rep(i3,'whyFr',"Un moment terminé (1970), un sujet pluriel → WERE SHOWN.","Un moment terminé (1970), un sujet pluriel → WERE INTRODUCED.")
i6=s['items'][6]
rep(i6,'s',"The video game Tetris ___ (create) in Moscow in 1984.","The video game Tetris ___ (create) in Moscow in the 1980s.")
rep(i6,'why',"A finished date (in 1984), and the game didn't create itself → WAS CREATED.","A finished time (the 1980s), and the game didn't create itself → WAS CREATED.")
rep(i6,'fr',"Le jeu vidéo Tetris ___ (créer) à Moscou en 1984.","Le jeu vidéo Tetris ___ (créer) à Moscou dans les années 1980.")
rep(i6,'whyFr',"Une date terminée (en 1984), et le jeu ne s'est pas créé tout seul → WAS CREATED.","Un moment terminé (les années 1980), et le jeu ne s'est pas créé tout seul → WAS CREATED.")
i11=s['items'][11]
rep(i11,'s',"The Telstar ball ___ (design) for the 1970 World Cup.","The black-and-white Telstar ball ___ (use) at the 1970 World Cup.")
rep(i11,'why',"A finished time (1970), and the ball didn't design itself → WAS DESIGNED.","A finished time (1970), and the ball didn't use itself → WAS USED.")
rep(i11,'fr',"Le ballon Telstar ___ (concevoir) pour la Coupe du monde 1970.","Le ballon Telstar noir et blanc ___ (utiliser) à la Coupe du monde 1970.")
rep(i11,'whyFr',"Un moment terminé (1970), et le ballon ne s'est pas conçu tout seul → WAS DESIGNED.","Un moment terminé (1970), et le ballon ne s'est pas utilisé tout seul → WAS USED.")
sub(s,'hint',"a finished date (in 1889, in 1970, in 1984) → was / were.","a finished time (in 1889, in 1970, in the 1980s) → was / were.")
sub(s,'hintFr',"une date terminée (in 1889, in 1970, in 1984) → was / were.","un moment terminé (in 1889, in 1970, in the 1980s) → was / were.")
sub(s,'tutor',"were invented / is used / invented / were shown / are made / invented / was created / are shown / was created / is used / cut / was designed.","were invented / is used / invented / were introduced / are made / invented / was created / are shown / was created / is used / cut / was used.")
b=S(o,'builder')
sub(b,'tutor',"it disappears within minutes.","it disappears in about a minute.")
m=S(o,'mcq')
sub(m,'tutor',"Question 7 is a true story: Ken Aston's wife made his first two cards out of paper.","Question 7 comes from a story that is often told: Ken Aston's wife, Hilda, made his first two cards out of construction paper.")
t=S(o,'tos')
assert [i['t'] for i in t['items']]==[True,False,True,False,True,False,True,True]
c0=t['items'][0]
sub(c0,'why',"The cards were first used at the 1970 World Cup.","The cards were introduced at the 1970 World Cup.")
sub(c0,'whyFr',"Les cartons ont été utilisés pour la première fois à la Coupe du monde 1970.","Les cartons ont été introduits à la Coupe du monde 1970.")
c1=t['items'][1]
sub(c1,'why',"by John Brodie, an engineer from Liverpool.","by John Brodie, an engineer in Liverpool.")
sub(c1,'whyFr',"par John Brodie, un ingénieur de Liverpool.","par John Brodie, un ingénieur qui travaillait à Liverpool.")
c7=t['items'][7]
rep(c7,'s',"The video game Tetris was created in Moscow in 1984.","The video game Tetris was created in Moscow.")
rep(c7,'fr',"Le jeu vidéo Tetris a été créé à Moscou en 1984.","Le jeu vidéo Tetris a été créé à Moscou.")
rep(c7,'why',"It was designed by Alexey Pajitnov, who worked at a science academy in Moscow.","It was designed in the mid-1980s by Alexey Pajitnov, who worked at a science academy in Moscow.")
rep(c7,'whyFr',"Il a été conçu par Alexey Pajitnov, qui travaillait dans une académie des sciences à Moscou.","Il a été conçu au milieu des années 1980 par Alexey Pajitnov, qui travaillait dans une académie des sciences à Moscou.")
t['items']=[t['items'][i] for i in (0,2,1,4,3,5,6,7)]
assert [i['t'] for i in t['items']]==[True,True,False,True,False,False,True,True]
p=S(o,'plan')['parts'][3]['opts'][2]
rep(p,1,"nothing like it was ever invented before.","nothing like it has ever been invented.")
save(21,o); print('21 saved')
