from lib import *
o=load(19)
s=S(o,'sort')
sub(s,'how',"Look at the word after the blank:","Find the main word after the blank:")
sub(s,'howFr',"Regarde le mot après le trou :","Trouve le mot principal après le trou :")
sub(s,'hint',"Look at the next word.","Find the main word after the blank.")
sub(s,'hintFr',"Regarde le mot suivant.","Trouve le mot principal après le trou.")
# builder round 6: 'That was the scariest roller coaster…' could also be built as 'That roller coaster was the scariest I've ever ridden.'
r=S(o,'builder')['rounds'][5]
rep(r,'a',"That was the scariest roller coaster I've ever ridden.","It was the scariest roller coaster I've ever ridden.")
rep(r,'p',"Superlative: that — scariest — roller coaster — I — ever — ride","Superlative: it — scariest — roller coaster — I — ever — ride")
m=S(o,'mcq')['items'][5]
rep(m,'fr',"Tu as fait les montagnes russes deux fois. Quelle phrase sonne la plus naturelle ?","Tu as fait les montagnes russes deux fois. Quelle phrase est la plus naturelle ?")
# True or Silly: break the T-F-T-F-T-F-T-T pattern that all five lessons shared
t=S(o,'tos'); assert [i['t'] for i in t['items']]==[True,False,True,False,True,False,True,True]
t['items']=[t['items'][i] for i in (0,2,1,3,4,6,5,7)]
assert [i['t'] for i in t['items']]==[True,True,False,False,True,True,False,True]
# character card: 'San Diego' contained the name of Lesson 18's character
e=S(o,'ttl')['example']
rep(e,'who',"Sofia, 12, from San Diego","Sofia, 12, from Phoenix")
save(19,o); print('19 saved')
