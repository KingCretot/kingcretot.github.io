#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 19."""
import glob
f=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson19_*.html")[0]
s=open(f,encoding="utf-8").read()
R=[
(r'''Play Night in Mimi's Cave 🧸</h2><span class="fr">Soirée jeux dans la grotte de Mimi</span>''',
 r'''Play Night at Mimi's House 🧸</h2><span class="fr">Soirée jeux chez Mimi</span>'''),
(r'''Tonight, my friends come to my cave to play.''', r'''Tonight, my friends come to my house to play.'''),
(r'''Cette nuit, mes amis viennent jouer dans ma grotte.''', r'''Cette nuit, mes amis viennent jouer chez moi.'''),
(r'''("Mia and Leo come to the cave.")''', r'''("Mia and Leo come to the house.")'''),
(r'''But watch out: bats play tag upside down. You can't catch me! 😂''',
 r'''But watch out: in French, tag is called "chat", and I am a cat. You can't catch me! 😂'''),
(r'''Mais attention : les chauves-souris jouent à chat la tête en bas. Tu ne peux pas m'attraper ! 😂''',
 r'''Mais attention : en français, ce jeu s'appelle « chat », et moi, je suis un chat. Tu ne peux pas m'attraper ! 😂'''),
(r''''🦇','In the evening, my friends Mia and Leo come to my cave. We want to play!','Le soir, mes amis Mia et Léo viennent dans ma grotte. On veut jouer !']''',
 r''''🐱','In the evening, my friends Mia and Leo come to my house. We want to play!','Le soir, mes amis Mia et Léo viennent chez moi. On veut jouer !']'''),
(r'''"Who comes to Mimi's cave?",'Qui vient dans la grotte de Mimi ?',''', r'''"Who comes to Mimi's house?",'Qui vient chez Mimi ?','''),
(r''''Yes! "My friends Mia and Leo come to my cave."','Oui ! « Mes amis Mia et Léo viennent dans ma grotte. »']''',
 r''''Yes! "My friends Mia and Leo come to my house."','Oui ! « Mes amis Mia et Léo viennent chez moi. »']'''),
]

for old,new in R:
    assert s.count(old)==1,(s.count(old),old)
    s=s.replace(old,new)
open(f,"w",encoding="utf-8").write(s)
print(f.split("/")[-1],"replacements:",len(R))
