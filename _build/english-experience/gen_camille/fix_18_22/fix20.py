from fixlib import *
FN='Camille_Lesson20_AtTheRestaurant.html'
lines,i,L=read(FN)
# "I'll take the chicken" is natural American English, so it must not be listed as a mistake
s=slide(L,'intro')
sub(s,'tutor',"“I take the chicken” or “I will take” (from je prends / je vais prendre)","“I take the chicken” (from je prends; in English, “I would like” or “I'll have”)")
write(FN,lines,i,L); print('fixed',FN)
