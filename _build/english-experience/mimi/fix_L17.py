#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 17."""
import glob
F=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson17_*.html")[0]
s=open(F,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old)
    assert old!=new
    s=s.replace(old,new)
R=[
 (r'''Ask: "Why doesn't Mimi like cats?"''', r'''Ask: "Why doesn't Mimi like dogs?"'''),
 (r'''And bugs? I like bugs… for dinner! But not Dot. Dot is my friend! 😂''', r'''And fish? I like fish… for dinner! But Dot? Dot is my friend! 😂'''),
 (r'''Et les insectes ? J'aime les insectes… pour le dîner ! Mais pas Dot. Dot, c'est mon amie ! 😂''', r'''Et les poissons ? J'aime les poissons… pour le dîner ! Mais Dot ? Dot, c'est mon amie ! 😂'''),
 (r''''🦇','In the evening, I wake up. I want a pet! Tonight, I look for one.',"Le soir, je me réveille. Je veux''',
  r''''🐱','In the evening, I wake up from my nap. I want a pet! Tonight, I look for one.',"Le soir, je me réveille de ma sieste. Je veux'''),
 (r'''My wings get wet!","Je vois un poisson. J'aime les poissons, mais je n'aime pas l'eau. Mes ailes sont toutes mouillées !"''',
  r'''My paws get wet!","Je vois un poisson. J'aime les poissons, mais je n'aime pas l'eau. Mes pattes sont toutes mouillées !"'''),
 (r''''🐱',"I see a big cat. Uh-oh! Cats run after bats. I don't like cats!","Je vois un gros chat. Oh oh ! Les chats courent après les chauves-souris. Je n'aime pas les chats !"''',
  r''''🐶',"I see a big dog. Uh-oh! Dogs run after cats. I don't like dogs!","Je vois un gros chien. Oh oh ! Les chiens courent après les chats. Je n'aime pas les chiens !"'''),
 (r'''['💦 Her wings get wet','ses ailes sont mouillées',1''', r'''['💦 Her paws get wet','ses pattes sont mouillées',1'''),
 (r'''Look again: her wings get wet!","L'histoire ne dit pas ça. Regarde encore : ses ailes sont mouillées !"''', r'''Look again: her paws get wet!","L'histoire ne dit pas ça. Regarde encore : ses pattes sont mouillées !"'''),
 (r'''Her wings get wet.',"Il n'y a pas de requin dans l'histoire ! Ses ailes sont mouillées."''', r'''Her paws get wet.',"Il n'y a pas de requin dans l'histoire ! Ses pattes sont mouillées."'''),
 (r'''['🐱 A cat','un chat',0,"Hmm… cats run after bats! Mimi's pet is a ladybug.","Hmm… les chats courent après les chauves-souris ! L'animal''',
  r'''['🐶 A dog','un chien',0,"Hmm… dogs run after cats! Mimi's pet is a ladybug.","Hmm… les chiens courent après les chats ! L'animal'''),
 (r'''FC('f_s_cat','🐱','a big cat','un gros chat','I see a big cat. Uh-oh!')''', r'''FC('f_s_cat','🐶','a big dog','un gros chien','I see a big dog. Uh-oh!')'''),
 (r'''Next, she sees a cat. Finally,''', r'''Next, she sees a dog. Finally,'''),
 (r'''Après, elle voit un chat. Enfin,''', r'''Après, elle voit un chien. Enfin,'''),
]
for a,b in R: rep(a,b)
N=len(R)

open(F,"w",encoding="utf-8").write(s)
print("Lesson 17:",N,"replacements")
