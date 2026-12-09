# Review fix, Lesson 21: "sleep in a box like Mimi" contradicted the story and the closing
# (Mimi goes to bed, has a pillow, naps on the bed). Now "like a cat".
p='/home/claude/kingcretot.github.io/elina/Elina_Lesson21_MyRoom.html'
s=open(p,encoding='utf-8').read()
R=[("'Would you rather sleep in a bed or in a box like Mimi?','Tu préfères dormir dans un lit ou dans une boîte comme Mimi ?',['🛏️','in a bed','dans un lit'],['📦','in a box like Mimi','dans une boîte comme Mimi']",
    "'Would you rather sleep in a bed or in a box like a cat?','Tu préfères dormir dans un lit ou dans une boîte comme un chat ?',['🛏️','in a bed','dans un lit'],['📦','in a box like a cat','dans une boîte comme un chat']")]
for old,new in R:
    assert s.count(old)==1,old
    s=s.replace(old,new)
open(p,'w',encoding='utf-8').write(s)
print('L21: %d replacements'%len(R))
