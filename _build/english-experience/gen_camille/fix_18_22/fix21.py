from fixlib import *
FN='Camille_Lesson21_SpringIsHere.html'
lines,i,L=read(FN)
# True or Silly ran strictly true, silly, true, silly...: break the pattern (same seven cards)
t=slide(L,'tos')
assert [x['t'] for x in t['items']]==[True,False,True,False,True,False,True]
assert [x['e'] for x in t['items']]==["🍯","🦋","🐞","🌅","🐣","🐑","🌸"]
o=t['items']; t['items']=[o[0],o[2],o[1],o[4],o[3],o[5],o[6]]
assert [x['t'] for x in t['items']]==[True,True,False,True,False,False,True]
write(FN,lines,i,L); print('fixed',FN)
