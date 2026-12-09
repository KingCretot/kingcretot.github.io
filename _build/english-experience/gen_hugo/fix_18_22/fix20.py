from lib import *
o=load(20)
s=S(o,'sort')
rep(s,'how',"Ask yourself: Is it the reason (why?) → BECAUSE · Is it a surprising contrast (the other side)? → ALTHOUGH · Is it the result (what happened next?) → SO","Ask yourself: Is it the reason? (Why?) → BECAUSE · Is it a surprising contrast? (The other side) → ALTHOUGH · Is it the result? (What happened next?) → SO")
rep(s,'howFr',"Demande-toi : c'est la raison (pourquoi ?) → BECAUSE · C'est un contraste surprenant (l'autre côté) ? → ALTHOUGH · C'est le résultat (et après ?) → SO","Demande-toi : c'est la raison ? (Pourquoi ?) → BECAUSE · C'est un contraste surprenant ? (L'autre côté) → ALTHOUGH · C'est le résultat ? (Et après ?) → SO")
m=S(o,'mcq')['items'][1]
rep(m,'fr',"Tu n'es pas d'accord, poliment. Quelle phrase sonne la plus naturelle ?","Tu n'es pas d'accord, poliment. Quelle phrase est la plus naturelle ?")
p=S(o,'plan')['parts'][0]['opts'][0]
rep(p,2,"bons pour toi parce qu'ils apprennent le travail d'équipe.","bons pour toi parce qu'on y apprend le travail d'équipe.")
t=S(o,'tos'); assert [i['t'] for i in t['items']]==[True,False,True,False,True,False]
t['items']=[t['items'][i] for i in (0,2,1,3,4,5)]
assert [i['t'] for i in t['items']]==[True,True,False,False,True,False]
save(20,o); print('20 saved')
