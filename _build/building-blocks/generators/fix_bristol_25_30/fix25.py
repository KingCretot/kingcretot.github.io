from lib import F
f = F(25)
# B2
f.rep('practice.questions[3].q', 'The kids made a fort.', 'Two friends made a fort.')
# hint
f.setv('slides[10].sets[2][2].hint', 'She is not the one. Look at the end of each sentence.', 'Look for us, me or my.')
# reading level
f.setv('packet.pages[1][0].items[2].text', '12. The ____________ made a big puddle.', '12. The ____________ made the grass wet.')
# comma
f.rep('slides[5].items[0].q', 'I wait and it slides off.', 'I wait. It slides off.')
# objective
f.rep('teacher.objective', 'Unit: Who Is Telling the Story? Day 1 (Learn it).', 'Week 9 Day 1 (Learn it).')
# materials: price tags
m = f.get('teacher.materials')
assert not any('price tag' in x for x in m)
m.insert(3, 'The price tags from Lesson 24, in case Tuesday\'s After-Class score is under 85 (Class slide 6)')
f.ops += 1
# narrator note
f.rep('teacher.notes', ' Promotion skill this lesson moves:', ' One note on the word narrator: in this unit it means only the teller who is out of the story. Later she will learn that a character who tells the story is called a narrator too, so do not say that a character can never be a narrator. Promotion skill this lesson moves:')
f.save()
