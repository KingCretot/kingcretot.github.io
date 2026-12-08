from lib import F
f = F(26)
# B2
p = 'slides[4].items[2]'
f.rep(p+'.q', 'The kids are loud today.', 'Bristol and Jade are loud today.')
f.setv(p+'.choices', ["She thinks the kids must go home.", "She thinks the kids are too loud.", "She likes a home full of kids."],
       ["She thinks the girls must go home.", "She thinks the girls are too loud.", "She likes a home full of fun."])
assert f.get(p+'.a') == 2
p = 'slides[10].sets[0][5]'
f.rep(p+'.q', 'The kids want to play a game.', 'Bristol wants to play a game.')
f.setv(p+'.no[1]', 'The kids want the game. What does Grandpa want?', 'Bristol wants the game. What does Grandpa want?')
# can not -> cannot ; Can not?
h = f.tree('', [(r'\bcan not\b', 'cannot')])
print('cannot', h)
# post card
h = f.tree('slides[7]', [(r'post card', 'postcard')]); print(h)
# mail man -> mail carrier
h = f.tree('', [(r'mail man', 'mail carrier')]); print(h)
# envelope no longer needed at Lesson 27
f.setv('tasks[5]', 'Lesson 27 is <b>Tuesday, in person</b>. Bring your book and your card envelope.', 'Lesson 27 is <b>Tuesday, in person</b>. Bring your book.')
f.rep('teach.slides[15].notes.do', 'and to bring the card envelope and her book.', 'and to bring her book.')
f.rep('teacher.notes', ' Ask her to bring the card envelope.', '')
# objective
f.rep('teacher.objective', 'Unit: Who Is Telling the Story? Day 2 (Practice it).', 'Week 9 Day 2 (Practice it).')
f.save()
