from fixlib import *
FN='Camille_Lesson19_AnimalChampions.html'
lines,i,L=read(FN)
v=slide(L,'vocab')['items'][11]
setv(v,'ex',"An elephant is strong: it can lift a tree trunk.","An elephant is strong: it can pick up heavy things with its trunk.")
t=slide(L,'tos')['items']
# Guinness now lists the blue whale jointly with the extinct whale Perucetus as "heaviest animal ever": keep the claim to living animals
setv(t[0],'why',"A blue whale can weigh more than 150 tons. It is the heaviest animal we know!","A blue whale can weigh more than 150 tons. No animal alive today is heavier!")
setv(t[0],'whyFr',"Une baleine bleue peut peser plus de 150 tonnes. C'est l'animal le plus lourd que l'on connaisse !","Une baleine bleue peut peser plus de 150 tonnes. Aucun animal vivant aujourd'hui n'est plus lourd !")
# whale shark: plankton and small fish (Britannica)
setv(t[4],'why',"The whale shark eats plankton — tiny plants and animals in the water. It is gentle with swimmers!","The whale shark eats plankton — tiny plants and animals in the water — and small fish. It is not dangerous for swimmers!")
setv(t[4],'whyFr',"Le requin-baleine mange du plancton — de minuscules plantes et animaux dans l'eau. Il est tout doux avec les nageurs !","Le requin-baleine mange du plancton — de minuscules plantes et animaux dans l'eau — et de petits poissons. Il n'est pas dangereux pour les nageurs !")
# French name of Mellisuga helenae: standard name first, no hyphen in "colibri abeille"
sub(t[6],'whyFr',"le colibri-abeille (ou colibri d'Elena), qui vit à Cuba","le colibri d'Elena (aussi appelé colibri abeille), qui vit à Cuba")
write(FN,lines,i,L); print('fixed',FN)
