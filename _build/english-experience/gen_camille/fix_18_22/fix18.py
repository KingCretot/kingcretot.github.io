from fixlib import *
FN='Camille_Lesson18_MyBestFriend.html'
lines,i,L=read(FN)
# French: avoid the heavy double inversion "est-il ou est-elle"
w=slide(L,'wheel')['items'][6]
setv(w,'fr',"Pourquoi ton meilleur ami ou ta meilleure amie est-il ou est-elle un(e) bon(ne) ami(e) ?","Pourquoi est-ce que ton meilleur ami ou ta meilleure amie est un(e) bon(ne) ami(e) ?")
b=slide(L,'builder')['rounds'][5]
setv(b,'afr',"Ton meilleur ami ou ta meilleure amie est-il ou est-elle plus âgé(e) que toi ?","Est-ce que ton meilleur ami ou ta meilleure amie est plus âgé(e) que toi ?")
# True or Silly: replace the "girls are always taller than boys" card by a neutral one
t=slide(L,'tos')['items']
assert t[2]['s']=="Girls are always taller than boys." and t[2]['t'] is False
t[2]={"e":"🎂","s":"A best friend must be exactly the same age as you.","fr":"Un meilleur ami ou une meilleure amie doit avoir exactement le même âge que toi.","t":False,"why":"Not at all! A friend can be older or younger than you. What matters is that you are kind to each other.","whyFr":"Pas du tout ! Un(e) ami(e) peut être plus âgé(e) ou plus jeune que toi. Ce qui compte, c'est d'être gentils l'un avec l'autre."}
# Story maker, part 2: more natural child French
p=slide(L,'plan')['parts'][1]
setv(p,'connFr',"Mon ami(e) réussit mieux que moi","Mon ami(e) est plus fort(e) que moi")
assert p['opts'][3][2]=="quand il faut raconter des blagues."
p['opts'][3][2]="pour raconter des blagues."
# Big Talk line 3: "Compare-vous" reads like a typo of "Comparez-vous"
k=slide(L,'talk')['items'][2]
assert k[1]=="Compare-vous 2 fois : … is taller / funnier / more… than…"
k[1]="Fais 2 comparaisons entre vous deux : … is taller / funnier / more… than…"
write(FN,lines,i,L); print('fixed',FN)
