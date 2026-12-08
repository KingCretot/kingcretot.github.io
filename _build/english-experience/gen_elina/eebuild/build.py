import re, sys, importlib.util
REPO='/home/claude/kingcretot.github.io/elina/'
T=open(REPO+'Elina_Lesson14_Animals_Sounds.html',encoding='utf-8').read()
D0='/* ---------- lesson data ---------- */\n'; E0='/* ---------- helpers ---------- */'
i_s=T.index('<!-- 1 MISSION -->'); i_e=T.index('</section>\n\n</div>\n<div class="nav">')+len('</section>\n')
HEAD=T[:i_s]; SL=T[i_s:i_e]; MID=T[i_e:T.index(D0)+len(D0)]; ENG=T[T.index(E0):]

def one(sec,pat,rep,count=1):
    new,n=re.subn(pat,lambda m:rep(m) if callable(rep) else rep,sec,flags=re.S)
    assert n==count,(pat,n)
    return new
def fr(t): return '<span class="fr">%s</span>'%t
def kicker(s,t): return one(s,r'<span class="kicker">.*?</span>','<span class="kicker">%s</span>'%t)
def h2(s,en,f): return one(s,r'<h2 class="t">.*?</h2><span class="fr">.*?</span>','<h2 class="t">%s</h2>%s'%(en,fr(f)))
def lead(s,en,f):
    ms=list(re.finditer(r'<p class="lead">.*?</p>',s,flags=re.S)); assert len(ms)==1
    return s[:ms[0].start()]+'<p class="lead">%s%s</p>'%(en,fr(f))+s[ms[0].end():]
def tutor(s,t): return one(s,r'(<details class="tutor"[^>]*><summary>.*?</summary><div class="in">).*?(</div></details>)',lambda m:m.group(1)+t+m.group(2))

def build(L):
    N=L['n']
    parts=[p for p in re.split(r'(?=<!-- \d+[ab]? [A-Z])',SL) if p]; assert len(parts)==17,len(parts)
    s=parts
    # 1 mission
    x=kicker(s[0],'Lesson %d · %s · Episode %d'%(N,L['topic_html'],N)); x=h2(x,L['s1_h2'],L['s1_h2fr'])
    x=one(x,r'(<div class="bibi"><div class="b">🦇</div><p>).*?(</p></div>)',lambda m:m.group(1)+L['s1_bibi']+fr(L['s1_bibifr'])+m.group(2))
    x=one(x,r"(<div class=\"big-goal\"><small>.*?</small>).*?(</div>)",lambda m:m.group(1)+L['goal']+fr(L['goalfr'])+m.group(2))
    zoom=re.search(r'\n    <b>Zoom setup:</b>.*?<br>\n',x,flags=re.S).group(0)
    corr=re.search(r'    <b>Correcting:</b>',x).group(0)
    x=tutor(x,zoom+'    <b>Pattern of the day:</b> '+L['pattern']+'<br>\n    <b>French-speaker traps:</b> '+L['traps']+'<br>\n    <b>Fun fact for her:</b> '+L['funfact']+'<br>\n'+corr+' '+L['correcting']+'\n  ')
    s[0]=x
    # 2 warm-up
    x=s[1]
    for k in ('w2','w3','w4'):
        x=one(x,r'(<div class="qcard" data-st="%s"><button class="spk" data-a="%s">🔊</button><div class="tx">).*?(</div></div>)'%(k,k),lambda m,k=k:m.group(1)+L[k][0]+fr(L[k][1])+m.group(2))
    x=one(x,r'(<div class="askback">🔁 <b>Your turn:</b> ).*?(</div>)',lambda m:m.group(1)+L['askback']+fr(L['askbackfr'])+m.group(2))
    s[1]=tutor(x,'\n    '+L['s2_tutor']+'\n  ')
    # 3 wheel
    s[2]=tutor(lead(s[2],L['s3_lead'],L['s3_leadfr']),L['s3_tutor'])
    # 4 story
    s[3]=tutor(h2(s[3],L['s4_h2'],L['s4_h2fr']),L['s4_tutor'])
    # 5 quiz
    s[4]=tutor(s[4],L['s5_tutor'])
    # 6 words
    x=kicker(s[5],L['s6_kicker']); x=h2(x,L['s6_h2'],L['s6_h2fr']); x=lead(x,L['s6_lead'],L['s6_leadfr']); s[5]=tutor(x,L['s6_tutor'])
    # 7 flash
    x=one(s[6],r'(3️⃣ <div class="tx">).*?(</div></div>)',lambda m:m.group(1)+L['s7_rule']+fr(L['s7_rulefr'])+m.group(2)); s[6]=tutor(x,L['s7_tutor'])
    # 8 chain
    x=h2(s[7],L['s8_h2'],L['s8_h2fr']); x=lead(x,L['s8_lead'],L['s8_leadfr'])
    x=one(x,r'(<div class="starters">)<span class="starter">.*?(</div>\n  <div class="chainbox")',lambda m:m.group(1)+''.join('<span class="starter">%s <span class="fr">%s</span></span>'%p for p in L['s8_starters'])+m.group(2))
    s[7]=tutor(x,'\n    '+L['s8_tutor']+'\n  ')
    # 9 sort
    x=kicker(s[8],L['s9_kicker']); x=h2(x,L['s9_h2'],L['s9_h2fr']); x=lead(x,L['s9_lead'],L['s9_leadfr']); s[8]=tutor(x,L['s9_tutor'])
    # 10 fix
    x=one(s[9],r'(<span class="st" id="fs2">).*?(</span></span>)',lambda m:m.group(1)+'2 · %s <span class="fr inl">%s'%L['s10_step2']+m.group(2))
    x=one(x,r'(<button class="btn gold" id="fixNext">).*?(</button>)',lambda m:m.group(1)+L['s10_next']+m.group(2))
    s[9]=tutor(x,'\n    '+L['s10_tutor']+'\n  ')
    # 11 true or silly
    x=lead(s[10],L['s11_lead'],L['s11_leadfr'])
    r1,r2=L['s11_reels']
    x=one(x,r'(<div class="reel" id="r1">).*?(</div><div class="reel" id="r2">).*?(</div></div>)',lambda m:m.group(1)+'<span class="e">%s</span>%s%s'%(r1[0],r1[1],fr(r1[2]))+m.group(2)+'<span class="e">%s</span>%s%s'%(r2[0],r2[1],fr(r2[2]))+m.group(3))
    s[10]=tutor(x,L['s11_tutor'])
    # 12 sound spot
    x=s[11].replace('<!-- 11 SOUND SPOT EE / I -->','<!-- 11 SOUND SPOT -->')
    x=kicker(x,L['s12_kicker']); x=h2(x,L['s12_h2'],L['s12_h2fr'])
    x=one(x,r'(<div class="tongue">).*?(</div>\n)',lambda m:m.group(1)+L['tongue']+fr(L['tonguefr'])+m.group(2))
    x=lead(x,L['s12_lead'],L['s12_leadfr'])
    prs=''.join('    <div class="pair"><button class="th" data-a="%s">%s</button><button data-a="%s">%s</button></div>\n'%p for p in L['pairs'])
    x=one(x,r'(<div class="pairs">\n).*?(  </div>\n  <div class="twister">)',lambda m:m.group(1)+prs+m.group(2))
    x=one(x,r'(<div class="twister">).*?(</div>)',lambda m:m.group(1)+L['twister']+fr(L['twisterfr'])+m.group(2))
    s[11]=tutor(x,L['s12_tutor'])
    # 13 reveal
    x=lead(s[12],L['s13_lead'],L['s13_leadfr']); x=one(x,r'(<div class="pic-under" id="revealPic">).*?(</div>)',lambda m:m.group(1)+L['s13_pic']+m.group(2)); s[12]=tutor(x,L['s13_tutor'])
    # 14 would you rather
    s[13]=tutor(s[13],L['s14_tutor'])
    # 15 big talk
    x=kicker(s[14],L['s15_kicker']); x=h2(x,L['s15_h2'],L['s15_h2fr']); x=lead(x,L['s15_lead'],L['s15_leadfr'])
    v=L['voices']
    x=one(x,r'(<div class="lvl"><span class="e">)🦁.*?(</div>)',lambda m:m.group(1)+'%s</span>%s%s'%(v[0][0],v[0][1],fr(v[0][2]))+m.group(2))
    x=one(x,r'(<div class="lvl"><span class="e">)🐭.*?(</div>)',lambda m:m.group(1)+'%s</span>%s%s'%(v[1][0],v[1][1],fr(v[1][2]))+m.group(2))
    s[14]=tutor(x,L['s15_tutor'])
    # 16 book
    x=kicker(s[15],'My English Book · Page %d'%N); x=h2(x,L['s16_h2'],L['s16_h2fr']); s[15]=tutor(x,L['s16_tutor'])
    # 17 ceremony
    x=kicker(s[16],'Ceremony · Episode %d complete'%N)
    x=one(x,r'(<div class="bibi" style="text-align:left;"><div class="b">🦇</div><p>).*?(</p></div>)',lambda m:m.group(1)+L['s17_bibi']+fr(L['s17_bibifr'])+m.group(2))
    cd=iter(L['cando'])
    x=one(x,r'<div class="cando">.*?</div>',lambda m:'<div class="cando">%s%s</div>'%((lambda c:(c[0],fr(c[1])))(next(cd))),count=4)
    s[16]=tutor(x,'Mini homework (tell her mom in French): '+L['homework'])
    head=one(HEAD,r'<title>.*?</title>','<title>Elina\'s English — Lesson %d: %s</title>'%(N,L['topic_html']))
    data=L['DATA'].strip('\n')+'\n\n'
    assert '\r' not in data
    return head+''.join(s)+MID+data+ENG

def skeleton(h): return re.sub(r'>[^<]*<','><',re.sub(r'data-a="(?!w\d|snd_twister)[^"]*"','data-a=""',h))
if __name__=='__main__':
    for name in sys.argv[1:]:
        spec=importlib.util.spec_from_file_location(name,'/tmp/eebuild/%s.py'%name); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        out=build(m.L)
        open(REPO+m.L['file'],'w',encoding='utf-8',newline='\n').write(out)
        print('wrote',m.L['file'],len(out))
