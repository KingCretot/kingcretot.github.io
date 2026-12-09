from fixlib import *
FN='Camille_Lesson18_MyBestFriend.html'
lines,i,L=read(FN)
# The calendar emoji always draws "JULY 17", next to a card about July 30
t=slide(L,'tos')['items'][3]
assert t['s'].startswith("There is an International Day of Friendship")
setv(t,'e',"📅","🌍")
write(FN,lines,i,L); print('fixed',FN)
