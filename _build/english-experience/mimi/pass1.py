#!/usr/bin/env python3
"""Pass 1 (mechanical): Bibi the Bat -> Mimi the Cat in Elina Lessons 13-22.
Renames the visible name and swaps the mascot emoji in mascot-only positions.
Bat-specific story content is left for the per-lesson rewrite (pass 2)."""
import re,glob,sys
R=[('<span>🦇</span> Bibi','<span>🐱</span> Mimi'),('<div class="b">🦇</div>','<div class="b">🐱</div>'),('<h2 class="t">🦇 ','<h2 class="t">🐱 '),
   ("'⭐','🦇'","'⭐','🐱'"),("'🌟','🦇'","'🌟','🐱'"),("['🦇 Bibi'","['🐱 Mimi'"),("['🦇','Bibi'","['🐱','Mimi'")]
for n in range(13,23):
    f=glob.glob(f'/home/claude/kingcretot.github.io/elina/Elina_Lesson{n}_*.html')[0]
    s=open(f,encoding='utf-8').read()
    for a,b in R: s=s.replace(a,b)
    s=re.sub(r'\bBibi\b','Mimi',s)
    open(f,'w',encoding='utf-8').write(s)
    print(n, 'Bibi left:',len(re.findall(r'\bBibi\b',s)),'bat emoji left:',s.count('🦇'))
