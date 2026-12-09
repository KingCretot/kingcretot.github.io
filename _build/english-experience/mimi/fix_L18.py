#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 18."""
import glob
f=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson18_*.html")[0]
s=open(f,encoding="utf-8").read()
R=[
(r'''Lunchtime at Bat School 🍽️</h2><span class="fr">C'est l'heure du déjeuner à l'école des chauves-souris</span>''',
 r'''Lunchtime at Cat School 🍽️</h2><span class="fr">C'est l'heure du déjeuner à l'école des chats</span>'''),
(r'''Hi Elina! At Bat School, we eat lunch at midnight.''', r'''Hi Elina! At Cat School, we eat lunch at midnight.'''),
(r'''Salut Elina ! À l'école des chauves-souris, on déjeune''', r'''Salut Elina ! À l'école des chats, on déjeune'''),
(r'''Bats are awake at night, so their lunch is at midnight!''', r'''Cats love the night, so at Cat School, lunch is at midnight!'''),
(r'''("Mimi wants bugs and juice.")''', r'''("Mimi wants fish and juice.")'''),
(r'''Now I can ask for my lunch! "I want bugs and juice, please!"''', r'''Now I can ask for my lunch! "I want fish and juice, please!"'''),
(r'''You want pizza with no bugs on it?''', r'''You want pizza with no fish on it?'''),
(r'''demander mon déjeuner ! « I want bugs and juice, please ! »''', r'''demander mon déjeuner ! « I want fish and juice, please ! »'''),
(r'''Tu veux une pizza sans insectes dessus ?''', r'''Tu veux une pizza sans poisson dessus ?'''),
(r''''🦇','In the evening, I fly to Bat School.''', r''''🐱','In the evening, I walk to Cat School.'''),
(r'''Le soir, je vole jusqu'à l'école des chauves-souris.''', r'''Le soir, je marche jusqu'à l'école des chats.'''),
(r''''🦟','I say: "I want bugs and juice!" The cook says''', r''''🐟','I say: "I want fish and juice!" The cook says'''),
(r'''Je dis : « Je veux des insectes et du jus ! »''', r'''Je dis : « Je veux du poisson et du jus ! »'''),
(r'''I say: "I want bugs and juice, please!" The cook smiles''', r'''I say: "I want fish and juice, please!" The cook smiles'''),
(r'''Je dis : « Je veux des insectes et du jus, s'il vous plaît ! » La cuisinière sourit''', r'''Je dis : « Je veux du poisson et du jus, s'il vous plaît ! » La cuisinière sourit'''),
(r'''Elina, you don't eat bugs! What''', r'''Elina, you are not a cat! What'''),
(r'''Elina, toi, tu ne manges pas d'insectes ! Qu''', r'''Elina, toi, tu n'es pas un chat ! Qu'''),
(r''''When is lunch at Bat School?',"À quelle heure est le déjeuner à l'école des chauves-souris ?"''',
 r''''When is lunch at Cat School?',"À quelle heure est le déjeuner à l'école des chats ?"'''),
(r''''Yes! Bats are awake at night, so lunch is at midnight.','Oui ! Les chauves-souris sont réveillées la nuit, alors le déjeuner est à minuit.''',
 r''''Yes! Cats love the night, so lunch is at midnight.','Oui ! Les chats adorent la nuit, alors le déjeuner est à minuit.'''),
(r'''in the evening, Mimi flies to school. Lunch''', r'''in the evening, Mimi walks to school. Lunch'''),
(r'''le soir, Mimi vole jusqu'à l'école.''', r'''le soir, Mimi marche jusqu'à l'école.'''),
(r'''"That's a lunch for you! Mimi wants bugs and juice.","Ça, c'est un déjeuner pour toi ! Mimi veut des insectes et du jus."''',
 r'''"That's a lunch for you! Mimi wants fish and juice.","Ça, c'est un déjeuner pour toi ! Mimi veut du poisson et du jus."'''),
(r'''['🦟 Bugs and juice','des insectes et du jus',1,'Yes! "I want bugs and juice, please!"',"Oui ! « Je veux des insectes et du jus, s'il vous plaît ! »"]''',
 r'''['🐟 Fish and juice','du poisson et du jus',1,'Yes! "I want fish and juice, please!"',"Oui ! « Je veux du poisson et du jus, s'il vous plaît ! »"]'''),
(r''''Not for a bat! Mimi wants bugs and juice.','Pas pour une chauve-souris ! Mimi veut des insectes et du jus.']''',
 r''''Not today! Mimi wants fish and juice.',"Pas aujourd'hui ! Mimi veut du poisson et du jus."]'''),
(r'''1,'Yes! "I want bugs and juice, please!"',"Oui ! « I want bugs and juice, please ! »"]''',
 r'''1,'Yes! "I want fish and juice, please!"',"Oui ! « I want fish and juice, please ! »"]'''),
]

for old,new in R:
    assert s.count(old)==1,(s.count(old),old)
    s=s.replace(old,new)
open(f,"w",encoding="utf-8").write(s)
print(f.split("/")[-1],"replacements:",len(R))
