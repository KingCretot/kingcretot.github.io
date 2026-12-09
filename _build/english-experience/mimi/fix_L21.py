#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 21."""
import glob
f=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson21_*.html")[0]
s=open(f,encoding="utf-8").read()
R=[
(r'''Tonight, I have a big job: my room in the cave is a mess!''', r'''Tonight, I have a big job: my room is a mess!'''),
(r'''j'ai un gros travail : ma chambre dans la grotte est en désordre !''', r'''j'ai un gros travail : ma chambre est en désordre !'''),
(r'''Then switch to <b>the messy room</b> for the silly places.''', r'''Then switch to <b>the messy room</b> for the silly places (the cat on the desk is Mimi!).'''),
(r'''And me? I sleep upside down, so there is a bat… on the ceiling! 😂''', r'''And me? It's time for my nap, so there is a cat… on the bed! 😂'''),
(r'''Et moi ? Je dors la tête en bas, alors il y a une chauve-souris… au plafond ! 😂''', r'''Et moi ? C'est l'heure de ma sieste, alors il y a un chat… sur le lit ! 😂'''),
(r'''"This evening, I wake up. Oh no!''', r'''"This evening, I wake up from my nap. Oh no!'''),
(r'''"Ce soir, je me réveille. Oh non !''', r'''"Ce soir, je me réveille de ma sieste. Oh non !'''),
(r''''Would you rather sleep in a bed or upside down like Mimi?','Tu préfères dormir dans un lit ou la tête en bas comme Mimi ?',['🛏️','in a bed','dans un lit'],['🦇','upside down like Mimi','la tête en bas comme Mimi']''',
 r''''Would you rather sleep in a bed or in a box like Mimi?','Tu préfères dormir dans un lit ou dans une boîte comme Mimi ?',['🛏️','in a bed','dans un lit'],['📦','in a box like Mimi','dans une boîte comme Mimi']'''),
]

for old,new in R:
    assert s.count(old)==1,(s.count(old),old)
    s=s.replace(old,new)
open(f,"w",encoding="utf-8").write(s)
print(f.split("/")[-1],"replacements:",len(R))
