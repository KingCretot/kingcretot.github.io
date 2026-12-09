from lib import *
o=load(18)
# intro tutor: rule wording (living vs. died)
sub(S(o,'intro'),'tutor',"A team or a living person: has won. A legend whose career is over (Pelé): won.","A team or a living person: has won. A legend who has died (Pelé, 1940–2022): won.")
# wheel tutor: past simple for legends who have died
w=S(o,'wheel')
sub(w,'tutor',"Follow up with 'What has he won?' to pull out the present perfect.","Follow up with 'What has he won?' to pull out the present perfect (if he picks a legend who has died, like Pelé or Maradona: 'What did he win?' — 'He won…').")
# sort: French cue agrees with the feminine noun; doneMsg no longer asks for 'the best person in your family'
s=S(o,'sort')
it=s['items'][5]; assert it['s'].startswith('She is ___ striker')
rep(it,'fr',"C'est l'attaquante ___ du championnat. (dangereux)","C'est l'attaquante ___ du championnat. (dangereuse)")
rep(s,'doneMsg',"🏆 Superlative champion! Now tell me: who is the best, the funniest, and the most serious person in your family?","🏆 Superlative champion! Now tell me: who is the best cook, the funniest person, and the most serious person in your family?")
rep(s,'doneMsgFr',"🏆 Champion des superlatifs ! Maintenant, dis-moi : qui est la personne la meilleure, la plus drôle et la plus sérieuse de ta famille ?","🏆 Champion des superlatifs ! Maintenant, dis-moi : qui est le meilleur cuisinier, la personne la plus drôle et la personne la plus sérieuse de ta famille ?")
# builder round 6: 'That was the most exciting final…' could also be built as 'That final was the most exciting I have ever seen.'
r=S(o,'builder')['rounds'][5]
rep(r,'a',"That was the most exciting final I have ever seen.","It was the most exciting final I have ever seen.")
rep(r,'p',"That — most exciting — final — I — ever — see","It — most exciting — final — I — ever — see")
# mcq Pelé: the reason is that his story is finished (he died), not merely 'career over'
m=S(o,'mcq')['items'][5]; assert m['q'].startswith('Pelé died in 2022')
rep(m,'why',"His career is finished, so we use the past simple: Pelé WON three World Cups.","Pelé's life and career are finished, so we use the past simple: Pelé WON three World Cups.")
rep(m['no'],'0',"“Has won” is for a team or a person who can still win. Pelé's career is over.","“Has won” is for a team or a living person: their story isn't finished. Pelé died in 2022.")
rep(m,'whyFr',"Pelé a gagné trois Coupes du monde. — Sa carrière est terminée, donc on utilise le past simple : Pelé WON three World Cups.","Pelé a gagné trois Coupes du monde. — Sa vie et sa carrière sont terminées, donc on utilise le past simple : Pelé WON three World Cups.")
# tos
t=S(o,'tos')
b=t['items'][5]; assert b['s'].startswith('Usain Bolt')
sub(b,'whyFr',"Très loin de là !","Loin de là !")
sub(t,'tutor',"but 'Pelé won', 'Fontaine scored', 'Bolt ran' (finished careers).","but 'Pelé won', 'Fontaine scored', 'Bolt ran' (a finished story, or a finished year).")
sub(t,'tutor',"Facts checked in December 2026 against FIFA, UEFA, Guinness World Records, olympics.com and Wikipedia.","Facts checked in December 2026 against FIFA, UEFA, Guinness World Records, Britannica and Wikipedia (Spain won the 2026 World Cup, so Brazil's five titles and France's two are unchanged).")
save(18,o); print('18 saved')
