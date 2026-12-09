from lib import *
o=load(22)
sub(S(o,'intro'),'tutor',"(Vega, Okoro, Marsh, Stone)","(Vega, Okoro, Marsh, Hale)")
v=S(o,'vocab')
lr=v['items'][5]; assert lr['w']=='locker room'
rep(lr,'ex',"At halftime, nobody was talking in the locker room.","At halftime, the players were sitting silently in the locker room.")
h=v['items'][7]; assert h['w']=='header'
rep(h,'ex',"Vega scored with a header in the last minute.","The substitute scored with a header in the 75th minute.")
sub(v,'tutor',"were singing / was losing / were running / was talking = background;","were singing / was losing / were running / were sitting = background;")
b=S(o,'builder')
r=b['rounds'][1]
rep(r,'a',"While Vega was running, a defender pulled his shirt.","While the defenders were arguing, Vega stole the ball.")
rep(r,'p',"While — Vega — run — a defender — pull his shirt","While — the defenders — argue — Vega — steal the ball")
rep(r,'fr',"Pendant que — Vega — courir — un défenseur — tirer son maillot","Pendant que — les défenseurs — se disputer — Vega — voler le ballon")
rep(r,'afr',"Pendant que Vega courait, un défenseur lui a tiré le maillot.","Pendant que les défenseurs se disputaient, Vega a volé le ballon.")
rep(r,'e',"👕","😤")
r=b['rounds'][3]
rep(r,'a',"The defenders were not watching the young substitute.","The defenders were not watching the substitute at all.")
rep(r,'p',"defenders — not watch — the young substitute","defenders — not watch — the substitute — at all")
rep(r,'fr',"défenseurs — ne pas surveiller — le jeune remplaçant","défenseurs — ne pas surveiller — le remplaçant — du tout")
rep(r,'afr',"Les défenseurs ne surveillaient pas le jeune remplaçant.","Les défenseurs ne surveillaient pas du tout le remplaçant.")
t=S(o,'tos')
assert [i['t'] for i in t['items']]==[True,False,True,False,True,False,True,True]
c=t['items'][6]
rep(c,'fr',"La première séance de tirs au but de l'histoire de la Coupe du monde a opposé la RFA et la France.","La première séance de tirs au but de l'histoire de la Coupe du monde a opposé la RFA à la France.")
t['items']=[t['items'][i] for i in (0,1,3,2,4,5,6,7)]
assert [i['t'] for i in t['items']]==[True,False,False,True,True,False,True,True]
e=S(o,'ttl')['example']
rep(e,'lines',["Last Saturday, I was playing goalkeeper when it started to rain.","I was sitting on the bench when our coach called my name.","Then I scored a hat trick: one goal in the first half and one in the second."],
 ["Last Saturday, I was sitting on the bench when our coach called my name.","It was raining hard when I came on in the second half.","Then I scored a hat trick: one goal with my left foot and one header."])
rep(e,'linesFr',["Samedi dernier, je jouais gardien quand il s'est mis à pleuvoir.","J'étais assis sur le banc quand notre entraîneur m'a appelé.","Ensuite, j'ai réussi un coup du chapeau : un but en première mi-temps et un en deuxième."],
 ["Samedi dernier, j'étais assis sur le banc quand notre entraîneur m'a appelé.","Il pleuvait fort quand je suis entré en deuxième mi-temps.","Ensuite, j'ai réussi un coup du chapeau : un but du pied gauche et un but de la tête."])
rep(e,'why',"One goal + one goal = two goals. A hat trick is THREE goals — that's the lie!","One goal + one header = two goals. A hat trick is THREE goals — that's the lie!")
rep(e,'whyFr',"Un but + un but = deux buts. Un coup du chapeau, c'est TROIS buts — voilà le mensonge !","Un but du pied gauche + un but de la tête = deux buts. Un coup du chapeau, c'est TROIS buts — voilà le mensonge !")
assert e['lie']==2
save(22,o); print('22 saved')
