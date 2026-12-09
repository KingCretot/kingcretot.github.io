#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 16."""
import glob
F=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson16_*.html")[0]
s=open(F,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old)
    assert old!=new
    s=s.replace(old,new)
R=[
 (r''''🦇🎉',"Hi Elina! It's Mimi.''', r''''🐱🎉',"Hi Elina! It's Mimi.'''),
 (r'''Bats party at night!","Oui ! « Ce soir, il y a une grande fête pour toi ! » Les chauves-souris font la fête la nuit !"''',
  r'''Mimi loves a party at night!","Oui ! « Ce soir, il y a une grande fête pour toi ! » Mimi adore faire la fête la nuit !"'''),
 (r'''['🦇',"Bats sleep in the day.","Les chauves-souris dorment le jour."]''', r'''['🐱',"A cat says meow.","Un chat fait miaou."]'''),
 (r'''Bats sleep in the day and fly at night, like Mimi.','Oui ! Les chauves-souris dorment le jour et volent la nuit, comme Mimi.''',
  r'''Bats sleep in the day and fly at night.','Oui ! Les chauves-souris dorment le jour et volent la nuit.'''),
]
for a,b in R: rep(a,b)
N=len(R)

open(F,"w",encoding="utf-8").write(s)
print("Lesson 16:",N,"replacements")
