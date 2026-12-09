#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 20."""
import glob
f=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson20_*.html")[0]
s=open(f,encoding="utf-8").read()
R=[
(r'''there is a carnival parade near my cave.''', r'''there is a carnival parade near my house.'''),
(r'''il y a un défilé de carnaval près de ma grotte.''', r'''il y a un défilé de carnaval près de ma maison.'''),
(r'''because I can fly like Mimi!''', r'''because I can fly like a superhero!'''),
(r'''"This evening, I wake up. I hear music!''', r'''"This evening, I wake up from my nap. I hear music!'''),
(r'''"Ce soir, je me réveille. J'entends de la musique !''', r'''"Ce soir, je me réveille de ma sieste. J'entends de la musique !'''),
]

for old,new in R:
    assert s.count(old)==1,(s.count(old),old)
    s=s.replace(old,new)
open(f,"w",encoding="utf-8").write(s)
print(f.split("/")[-1],"replacements:",len(R))
