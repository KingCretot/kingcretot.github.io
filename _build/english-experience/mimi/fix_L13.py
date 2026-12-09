#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 13."""
import glob
F=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson13_*.html")[0]
s=open(F,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old)
    assert old!=new
    s=s.replace(old,new)
R=[
 (r'''Mimi Flies Around the World 🌍''', r'''Mimi Travels Around the World 🌍'''),
 (r'''<p>Hi Elina! I can fly very far. I want''', r'''<p>Hi Elina! I travel very far by plane. I want'''),
 (r'''Salut Elina ! Je peux voler très loin. Je veux''', r'''Salut Elina ! Je voyage très loin en avion. Je veux'''),
 (r''''🌙 night · la nuit','🦇','I\'m Mimi. I can fly very far! Now I fly around the world to see how people celebrate.','Je suis Mimi. Je peux voler très loin ! Maintenant, je fais le tour du monde pour voir''',
  r''''🌙 night · la nuit','🐱✈️','I\'m Mimi. I travel very far! Now I go around the world by plane to see how people celebrate.','Je suis Mimi. Je voyage très loin ! Maintenant, je fais le tour du monde en avion pour voir'''),
]
for a,b in R: rep(a,b)
N=len(R)

open(F,"w",encoding="utf-8").write(s)
print("Lesson 13:",N,"replacements")
