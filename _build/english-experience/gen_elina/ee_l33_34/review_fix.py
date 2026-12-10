#!/usr/bin/env python3
"""One-time, asserted edits to l33.py / l34.py after the independent review of Lessons 30-34 (Dec 9-10, 2026). Already applied; kept as a record."""
def patch(p, edits):
    s = open(p, encoding='utf-8').read()
    for a, b, n in edits:
        assert s.count(a) == n, (p, a, s.count(a), n)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)

BOTH = [
 ("('next', 'puis')", "('next', 'après')", 1),
 ("['c_next', 'next', 'puis']", "['c_next', 'next', 'après']", 1),
 ('"You are going to the beach! What are you going to do?", "Tu vas à la plage ! Qu\'est-ce que tu vas faire ?"', '"You are at the beach! What are you going to do?", "Tu es à la plage ! Qu\'est-ce que tu vas faire ?"', 1),
]
L33 = BOTH + [
 # recycling, in the other writer's wording
 ('"Yesterday, I played … / I watched … / I went to …", "Hier, j\'ai joué … / j\'ai regardé … / je suis allée …"', '"Yesterday, I played …, and then I watched … It was fun!", "Hier, j\'ai joué …, et ensuite j\'ai regardé … C\'était amusant !"', 1),
 ('📺 "Yesterday, I played / watched / went…" (L30)', '📺 "Yesterday, I played…, and then I watched… It was fun!" (L30)', 1),
 # no comma before because
 (', because…\'', ' because…\'', 4), (', parce que…\'', ' parce que…\'', 4),
 ('the park, because I like ducks', 'the park because I like ducks', 2),
 ('the tall tree, because I like climbing', 'the tall tree because I like climbing', 1),
 ('the treasure, because it is a surprise', 'the treasure because it is a surprise', 1),
 ('the end, because Mimi napped on her bed', 'the end because Mimi napped on her bed', 1),
 ("c'est le parc, parce que", "c'est le parc parce que", 1), ("c'est le grand arbre, parce que", "c'est le grand arbre parce que", 1),
 ("c'est le trésor, parce que", "c'est le trésor parce que", 1), ("c'est la fin, parce que", "c'est la fin parce que", 1),
 ("My favorite part is %s, because %s.'", "My favorite part is %s because %s.'", 1), ("c\\'est %s, parce que %s.'", "c\\'est %s parce que %s.'", 1),
 ('grimpé à un grand arbre', 'grimpé dans un grand arbre', 9),
 ("Mimi a grimpé à l'arbre", "Mimi a grimpé dans l'arbre", 1),
 # sort by place: every card belongs to one place by what a child knows
 ("('bag', '🎒', 'packed her bag', 'a préparé son sac', 'first')", "('garden', '🏡', 'walked in her garden', 'a marché dans son jardin', 'first')", 1),
 ("'opened the gate', 'a ouvert le portail'", "'opened the garden gate', 'a ouvert le portail du jardin'", 1),
 ("('flowers', '🌷', 'jumped over the flowers', 'a sauté par-dessus les fleurs', 'then')", "('ball', '⚽', 'kicked a ball in the park', 'a tapé dans un ballon au parc', 'then')", 1),
 ("('squirrel', '🐿️', 'helped a squirrel', 'a aidé un écureuil', 'after')", "('mushroom', '🍄', 'looked at a mushroom', 'a regardé un champignon', 'after')", 1),
 ("'played with the yarn', 'a joué avec la pelote de laine'", "'played with her yarn on the sofa', 'a joué avec sa pelote de laine sur le canapé'", 1),
 ("O('🎒', 'map + bag', 'carte + sac', 'First, Mimi found a map and packed her bag.', 'D\\'abord, Mimi a trouvé une carte et elle a préparé son sac.')", "O('🏡', 'map + garden', 'carte + jardin', 'First, Mimi found a map and walked in her garden.', 'D\\'abord, Mimi a trouvé une carte et elle a marché dans son jardin.')", 1),
 ("O('🌷', 'park + flowers', 'parc + fleurs', 'Then she walked to the park and jumped over the flowers.', 'Ensuite, elle a marché jusqu\\'au parc et elle a sauté par-dessus les fleurs.')", "O('⚽', 'park + ball', 'parc + ballon', 'Then she walked to the park and kicked a ball.', 'Ensuite, elle a marché jusqu\\'au parc et elle a tapé dans un ballon.')", 1),
 ("O('🐿️', 'tree + squirrel', 'arbre + écureuil', 'After that, she climbed a tall tree and helped a squirrel.', 'Après ça, elle a grimpé dans un grand arbre et elle a aidé un écureuil.')", "O('🍄', 'tree + mushroom', 'arbre + champignon', 'After that, she climbed a tall tree and looked at a mushroom.', 'Après ça, elle a grimpé dans un grand arbre et elle a regardé un champignon.')", 1),
 ("'Would you rather climb a tall tree or jump over the flowers?', 'Tu préfères grimper à un grand arbre ou sauter par-dessus les fleurs ?', ['🌲', 'climb a tall tree', 'grimper à un grand arbre'], ['🌷', 'jump over the flowers', 'sauter par-dessus les fleurs']", "'Would you rather climb a tall tree or kick a ball in the park?', 'Tu préfères grimper dans un grand arbre ou taper dans un ballon au parc ?', ['🌲', 'climb a tall tree', 'grimper dans un grand arbre'], ['⚽', 'kick a ball in the park', 'taper dans un ballon au parc']", 1),
 ('"walked", "jumped", "packed", "watched", "talked", "helped", "cooked" and "napped" end with a T sound', '"walked", "kicked", "looked", "watched", "talked", "cooked" and "napped" end with a T sound', 1),
 ('New words: a map, the treasure, a gate, yarn (a ball of yarn), to wave goodbye, to nap.', 'New words: a map, the treasure, a gate, yarn (a ball of yarn), a sofa, to wave goodbye, to nap. Every card belongs to one place: the map, the gate and Dot are in the garden; the ducks, the kites and the ball are at the park; the tall tree, the owl, the mushroom and the treasure are in the forest; the fish dinner, the sofa and the bed are at home.', 1),
 ('"Then Mimi walked to the park, played with the ducks, jumped over the flowers, and watched the kites."', '"Then Mimi walked to the park, played with the ducks, kicked a ball, and watched the kites."', 1),
 ('# Past forms used: regular -ed verbs (walked, jumped, climbed, played, watched, looked, packed, opened, waved, talked,\n# helped, cooked, napped, finished)', '# Past forms used: regular -ed verbs (walked, kicked, climbed, played, watched, looked, opened, waved, talked,\n# cooked, napped, finished; jumped in the second chain and the book)', 1),
 # sound-spot title
 ("s12_h='😮 The Wow Sound: AW', s12_hfr='Le son du « waouh » : AW'", "s12_h='😮 The Open-Mouth Sound: AW', s12_hfr='Le son de la grande bouche : AW'", 1),
 # true or silly: no repeat of Lesson 30 (🪝 is a 2020 emoji, so 🐾)
 ("['🐱', 'A cat', 'Un chat', '🌲', 'can climb a tree.', 'peut grimper aux arbres.', True, 'Cats are great climbers: their claws are like little hooks.', 'Les chats sont de très bons grimpeurs : leurs griffes sont comme de petits crochets.']", "['🐱', 'A cat', 'Un chat', '🐾', 'has sharp claws.', 'a des griffes pointues.', True, 'Cats climb with their claws: they are like little hooks.', 'Les chats grimpent avec leurs griffes : elles sont comme de petits crochets.']", 1),
 ('is a real fact (a cat can climb a tree, ducks can swim', 'is a real fact (a cat has sharp claws, ducks can swim', 1),
 # mission, quiz
 ('What comes first? What comes then? You are the expert!', 'What comes first? What comes next? You are the expert!', 1),
 ("'Comment l\\'histoire se termine ?'", "'Comment se termine l\\'histoire ?'", 1),
 # the Moon, one voice (Mimi)
 ("FC('f_moon', '🚀', 'went to the moon', 'est allée sur la lune')", "FC('f_moon', '🚀', 'went to the Moon', 'est allée sur la Lune')", 1),
 ("why='Mimi didn\\'t go to the moon! That is not in the story. Now put the story in order.', whyfr='Mimi n\\'est pas allée sur la lune ! Ce n\\'est pas dans l\\'histoire. Maintenant, mets l\\'histoire dans l\\'ordre.'", "why='I didn\\'t go to the Moon! That is not in my story. Now put my story in order.', whyfr='Je ne suis pas allée sur la Lune ! Ce n\\'est pas dans mon histoire. Maintenant, mets mon histoire dans l\\'ordre.'", 1),
 ('"Mimi didn\\\'t go to the moon! That is not in the story."', '"Mimi didn\\\'t go to the Moon! That is not in the story."', 1),
 ("belongs='is in Mimi\\'s story.', belongsfr='est dans l\\'histoire de Mimi.'", "belongs='is in my story.', belongsfr='est dans mon histoire.'", 1),
 # round 2 intruder: no repeat of Lesson 30
 ("FC('f_dino', '🦖', 'played with a dinosaur', 'a joué avec un dinosaure')", "FC('f_ele', '🐘', 'danced with an elephant', 'a dansé avec un éléphant')", 1),
 ("intruder='f_dino'", "intruder='f_ele'", 1),
 ("why='There are no dinosaurs in Mimi\\'s house! Now put her evening in order.', whyfr='Il n\\'y a pas de dinosaures dans la maison de Mimi ! Maintenant, mets sa soirée dans l\\'ordre.'", "why='There is no elephant in Mimi\\'s house! Now put her evening in order.', whyfr='Il n\\'y a pas d\\'éléphant dans la maison de Mimi ! Maintenant, mets sa soirée dans l\\'ordre.'", 1),
 ('"There are no dinosaurs in Mimi\\\'s house!"', '"There is no elephant in Mimi\\\'s house!"', 1),
]
L34 = BOTH + [
 ('"First, I …, then I …", "D\'abord, j\'ai …, ensuite j\'ai …"', '"First, I …, then I … because it was sunny.", "D\'abord, j\'ai …, ensuite j\'ai … parce qu\'il faisait beau."', 1),
 ("['Yesterday, first I…, then I…', 'Tomorrow, I am going to… because…']), fr='La grande partie : Hier, d\\'abord j\\'ai…, ensuite j\\'ai… Demain, je vais… parce que…'", "['Yesterday, first I…, then I…', 'It was fun!', 'Tomorrow, I am going to… because…']), fr='La grande partie : Hier, d\\'abord j\\'ai…, ensuite j\\'ai… C\\'était amusant ! Demain, je vais… parce que…'", 1),
 ('("Yesterday, first I played outside, then I watched a movie. Tomorrow, I am going to read because I love stories.")', '("Yesterday, first I played outside, then I watched a movie. It was fun! Tomorrow, I am going to read because I love stories.")', 1),
 # no comma before because
 ('nap all day, because a show', 'nap all day because a show', 3), ("toute la journée, parce qu'un spectacle", "toute la journée parce qu'un spectacle", 1),
 ('the lesson at the zoo, because I like penguins', 'the lesson at the zoo because I like penguins', 1),
 (', because…\'', ' because…\'', 4), (', parce que…\'', ' parce que…\'', 4),
 ('grimpé à un grand arbre', 'grimpé dans un grand arbre', 1),
 # wording
 ('but I am shy on the stage.', 'but I am shy on stage.', 1),
 ("w2='🗺️ Can you tell me Mimi\\'s big adventure?'", "w2='🗺️ Can you tell me the story of Mimi\\'s big adventure?'", 1),
 ("w2=['Can you tell me Mimi\\'s big adventure?'", "w2=['Can you tell me the story of Mimi\\'s big adventure?'", 1),
 ("FC('f_tell', '🎤', 'tell all about me', 'tout raconter sur moi')", "FC('f_tell', '🎤', 'tell everyone about me', 'parler de moi à tout le monde')", 1),
 ('After that, I tell all about me.', 'After that, I tell everyone about me.', 1),
 ('Après ça, je raconte tout sur moi.', 'Après ça, je parle de moi à tout le monde.', 1),
 ("B('🙋', 'talk about me', 'parler de moi')", "B('🙋', 'talk about myself', 'parler de moi')", 1),
 ('👨‍👩‍👧', '💞', 4),
 ("'Yes, you can! You can do a whole show in English.', 'Oui, tu sais ! Tu sais faire tout un spectacle en anglais.'", "'Yes, you can! You can do a whole show in English.', 'Oui, c\\'est vrai ! Tu sais faire tout un spectacle en anglais.'", 1),
 ('time line', 'timeline', 5),
 ('What are you going to do one day, when you are big?', 'What are you going to do one day, when you grow up?', 1),
 ("Tu as terminé les leçons d'anglais avec KingCretot Experience.", "Tu as terminé tes leçons d'anglais avec KingCretot Experience.", 1),
]
if __name__ == '__main__':
    patch('l33.py', L33); patch('l34.py', L34); print('patched')
