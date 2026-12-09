from fixlib import *
FN='Camille_Lesson22_MyTown.html'
lines,i,L=read(FN)
s=slide(L,'intro')
sub(s,'tutor',"'Across from' is the American way (British: opposite).","'Across from' is the everyday American way (British English often says 'opposite').")
# Max has known Lily since Lesson 10: he is a visitor, not "new in town"
q=slide(L,'mcq')['items'][4]
sub(q,'q',"Max is new in town. He asks Lily,","Max is visiting Lily's town. He asks Lily,")
sub(q,'fr',"Max est nouveau dans la ville. Il demande à Lily :","Max est en visite dans la ville de Lily. Il lui demande :")
# True or Silly ran strictly true, silly, true, silly...: break the pattern (same seven cards)
t=slide(L,'tos')
assert [x['t'] for x in t['items']]==[True,False,True,False,True,False,True]
assert [x['e'] for x in t['items']]==["🗽","💊","📖","🗼","🛶","🚉","⛲"]
o=t['items']; t['items']=[o[0],o[1],o[3],o[2],o[4],o[5],o[6]]
assert [x['t'] for x in t['items']]==[True,False,False,True,True,False,True]
# best friend: same gender-neutral French as Lesson 18
p=slide(L,'plan')['parts'][3]['opts'][2]
assert p[2]=="la boulangerie et la maison de ma meilleure amie."
p[2]="la boulangerie et la maison de mon meilleur ami ou de ma meilleure amie."
write(FN,lines,i,L); print('fixed',FN)
