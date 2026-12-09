#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 15."""
import glob
F=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson15_*.html")[0]
s=open(F,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old)
    assert old!=new
    s=s.replace(old,new)
R=[
 (r'''Mimi Counts at Bat School 🔢</h2><span class="fr">Mimi compte à l'école des chauves-souris</span>''', r'''Mimi Counts at Cat School 🔢</h2><span class="fr">Mimi compte à l'école des chats</span>'''),
 (r'''🐱 Mimi Counts at Bat School</h2><span class="fr">Mimi compte à l'école des chauves-souris</span>''', r'''🐱 Mimi Counts at Cat School</h2><span class="fr">Mimi compte à l'école des chats</span>'''),
 (r'''a big job at Bat School: I must''', r'''a big job at Cat School: I must'''),
 (r'''une grande mission à l'école des chauves-souris : je dois''', r'''une grande mission à l'école des chats : je dois'''),
 (r'''Thirteen bats and thirty cats! 🦇🐱<span class="fr">Treize chauves-souris et trente chats !</span>''', r'''Thirteen cats and thirty hats! 🐱🎩<span class="fr">Treize chats et trente chapeaux !</span>'''),
 (r'''T('sp_twister','Thirteen bats and thirty cats!')''', r'''T('sp_twister','Thirteen cats and thirty hats!')'''),
 (r''''🦇🏫',"Hi! I'm Mimi. In the evening, I go to Bat School.","Salut ! Je suis Mimi. Le soir, je vais à l'école des chauves-souris."''',
  r''''🐱🏫',"Hi! I'm Mimi. In the evening, I go to Cat School.","Salut ! Je suis Mimi. Le soir, je vais à l'école des chats."'''),
 (r''''🧑‍🏫 1 · 🦇 50',"There is one teacher, and there are fifty bats in my school. Wow!","Il y a un professeur, et il y a cinquante chauves-souris dans mon école. Waouh !"''',
  r''''🧑‍🏫 1 · 🐱 50',"There is one teacher, and there are fifty cats in my school. Wow!","Il y a un professeur, et il y a cinquante chats dans mon école. Waouh !"'''),
 (r'''"No: fifty is the number of bats in the school. There are twenty-five pencils.","Non : cinquante, c'est le nombre de chauves-souris dans l'école.''',
  r'''"No: fifty is the number of cats in the school. There are twenty-five pencils.","Non : cinquante, c'est le nombre de chats dans l'école.'''),
 (r'''"No: there are fifty bats, but there is one teacher.","Non : il y a cinquante chauves-souris, mais''', r'''"No: there are fifty cats, but there is one teacher.","Non : il y a cinquante chats, mais'''),
 (r'''"Would you like to go to Bat School? Why?","Tu aimerais aller à l'école des chauves-souris ? Pourquoi ?"''', r'''"Would you like to go to Cat School? Why?","Tu aimerais aller à l'école des chats ? Pourquoi ?"'''),
 (r'''“Yes, because I want to fly!”","Dis-moi pourquoi ! « Oui, parce que je veux voler ! »"''', r'''“Yes, because I love cats!”","Dis-moi pourquoi ! « Oui, parce que j'adore les chats ! »"'''),
]
for a,b in R: rep(a,b)
N=len(R)

open(F,"w",encoding="utf-8").write(s)
print("Lesson 15:",N,"replacements")
