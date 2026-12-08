from lib import F
f = F(27)
# B2
f.rep('practice.questions[2].q', 'The kids went to the lake.', 'Mom and Dad went to the lake.')
p = 'practice.questions[5]'
f.rep(p+'.q', 'The kids tell it:', 'Two friends tell it:')
f.rep(p+'.hint', 'The kids are in the story now.', 'The two friends are in the story now.')
# cannot
print(f.tree('', [(r'\bcan not\b', 'cannot')]))
# reading level: sigh
p = 'slides[10].sets[0][3]'
f.rep(p+'.q', 'He let out a sad sigh.', 'He was sad all day.')
f.setv(p+'.choices[2]', 'He let out a sad sigh.', 'He was sad all day.')
f.setv(p+'.why', 'A <b>sad sigh</b> shows how Dad feels.', '<b>Sad all day</b> tells how Dad feels.')
f.rep('teacher.watch[1]', 'a sad sigh', 'a hung head')
# laughs
p = 'slides[10].sets[1][1]'
f.rep(p+'.q', 'I eat so fast that Mom laughs.', 'I eat so fast. Mom grins.')
f.setv(p+'.no[1]', 'Mom sets the dish down and laughs. So the teller is not Mom.', 'Mom sets the dish down and grins. So the teller is not Mom.')
# packet items must differ from practice 3-4
f.setv('packet.pages[0][1].items[0].text', '4. I lost my hat. → She lost ________ hat.', '4. I shut my book. → She shut ________ book.')
f.setv('packet.pages[0][1].items[1].text', '5. I ran home. → ________ ran home. (a boy)', '5. I sat on the step. → ________ sat on the step. (a boy)')
assert f.get('teacher.packet_key[3]') == {"item": "4", "answer": "her"}
assert f.get('teacher.packet_key[4]') == {"item": "5", "answer": "He"}
# envelope not used in Lesson 27
m = f.get('teacher.materials')
assert m[2].startswith('Her card envelope from Lesson 25'), m[2]
del m[2]; f.ops += 1
f.rep('teach.slides[0].notes.do', ' She brings her card envelope; have spare IN and OUT cards.', '')
# under-85 plan: same as Lesson 28 Class slide 7 (whiteboard story)
f.rep('teacher.notes', '5 minutes of the sticky note switch on a new strip (find the clue words, switch them, read it back)', '5 minutes on one short story on the whiteboard (who tells it, the clue words, then she switches the teller)')
# Mrs. Lane is a neighbor
f.setv('teach.slides[12].text', 'Read the sign. Then find the sentence that <b>proves</b> each answer.', 'Our neighbor Mrs. Lane put up a sign. Read it. Then find the sentence that <b>proves</b> each answer.')
f.rep('teacher.plan[11].block', 'a sign on a pole', "a neighbor's sign on a pole")
# objective
f.rep('teacher.objective', 'Unit: Who Is Telling the Story? Day 3 (Prove it).', 'Week 9 Day 3 (Prove it).')
f.save()
