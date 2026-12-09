#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 22."""
import glob
f=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson22_*.html")[0]
s=open(f,encoding="utf-8").read()
R=[
(r'''Me? I can fly in the dark. Can your friends do that?''', r'''Me? I can see in the dark. Can your friends do that?'''),
(r'''Moi ? Je sais voler dans le noir. Est-ce que''', r'''Moi ? Je vois dans le noir. Est-ce que'''),
(r'''"This evening, I wake up, and I am happy.''', r'''"This evening, I wake up from my nap, and I am happy.'''),
(r'''"Ce soir, je me réveille et je suis contente.''', r'''"Ce soir, je me réveille de ma sieste et je suis contente.'''),
(r'''['🦇','a friend who can fly','un ami qui sait voler']''', r'''['🐦','a friend who can fly','un ami qui sait voler']'''),
]

for old,new in R:
    assert s.count(old)==1,(s.count(old),old)
    s=s.replace(old,new)
open(f,"w",encoding="utf-8").write(s)
print(f.split("/")[-1],"replacements:",len(R))
