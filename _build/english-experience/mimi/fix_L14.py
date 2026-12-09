#!/usr/bin/env python3
"""Pass 2 (content): Mimi is a cat. Asserted, exact, one-time replacements for Elina Lesson 14."""
import glob
F=glob.glob("/home/claude/kingcretot.github.io/elina/Elina_Lesson14_*.html")[0]
s=open(F,encoding="utf-8").read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old)
    assert old!=new
    s=s.replace(old,new)
R=[
 (r'''At night, I fly over a farm. I hear''', r'''At night, I visit a farm. I hear'''),
 (r'''La nuit, je vole au-dessus d'une ferme. J'entends''', r'''La nuit, je visite une ferme. J'entends'''),
 (r'''Bats sleep in the day, so the rooster's morning is Mimi's bedtime.''', r'''Mimi was out all night, so the rooster's morning is her nap time.'''),
 (r'''And a bat says… squeak! That's me! 😂''', r'''And a cat says… meow! That's me! 😂'''),
 (r'''Et une chauve-souris fait… squeak ! C'est moi ! 😂''', r'''Et un chat fait… meow ! C'est moi ! 😂'''),
 (r''''🦇','Tonight, I fly to a farm. It\'s dark,''', r''''🐱','Tonight, I walk to a farm. It\'s dark,'''),
 (r'''Cette nuit, je vole jusqu\'à une ferme.''', r'''Cette nuit, je marche jusqu\'à une ferme.'''),
 (r'''The rooster wakes up the farm. But it\'s my bedtime!','Le matin : cock-a-doodle-doo ! Le coq réveille la ferme. Mais moi, c\'est l\'heure de dormir !''',
  r'''The rooster wakes up the farm. But it\'s time for my nap!','Le matin : cock-a-doodle-doo ! Le coq réveille la ferme. Mais moi, c\'est l\'heure de ma sieste !'''),
 (r'''Owls hunt at night, like Mimi!','Les chouettes chassent la nuit, comme Mimi !''', r'''Owls hunt at night and sleep in the day!','Les chouettes chassent la nuit et dorment le jour !'''),
 (r'''It\'s a mammal, like Mimi!','Une chauve-souris vole, mais ce n\'est pas un oiseau. C\'est un mammifère, comme Mimi !''',
  r'''It\'s a mammal, like a cat!','Une chauve-souris vole, mais ce n\'est pas un oiseau. C\'est un mammifère, comme un chat !'''),
 (r'''['🦇','sleep all day','dormir toute la journée']''', r'''['😴','sleep all day','dormir toute la journée']'''),
]
for a,b in R: rep(a,b)
N=len(R)

open(F,"w",encoding="utf-8").write(s)
print("Lesson 14:",N,"replacements")
