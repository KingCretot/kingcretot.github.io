# Review fix, Lesson 19: closing joke. In French "chat" (tag), the cat is the one who chases,
# so "You can't catch me" was backwards; Mimi, a real cat, now does the catching.
p='/home/claude/kingcretot.github.io/elina/Elina_Lesson19_ToysAndGames.html'
s=open(p,encoding='utf-8').read()
R=[('in French, tag is called "chat", and I am a cat. You can\'t catch me! 😂',
    'in French, tag is called "chat", and I am a real cat. I will catch you! 😂'),
   ("en français, ce jeu s'appelle « chat », et moi, je suis un chat. Tu ne peux pas m'attraper ! 😂",
    "en français, ce jeu s'appelle « chat », et moi, je suis un vrai chat. Je vais t'attraper ! 😂")]
for old,new in R:
    assert s.count(old)==1,old
    s=s.replace(old,new)
open(p,'w',encoding='utf-8').write(s)
print('L19: %d replacements'%len(R))
