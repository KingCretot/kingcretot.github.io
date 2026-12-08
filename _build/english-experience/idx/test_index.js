const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const R='/home/claude/kingcretot.github.io/';
const EXP={
 'berenice/index.html':{'2026-12-08':{next:'12',done:10,nine:'none'},'2027-01-15':{next:'17',done:16,nine:'done'},'2027-03-01':{next:'23',done:22,nine:'done'}},
 'elina/index.html':{'2026-12-08':{next:'12',done:11,today:true},'2027-01-15':{next:'17',done:16},'2027-03-01':{next:null,done:22}}};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});let fail=0;
for(const pg of Object.keys(EXP))for(const date of Object.keys(EXP[pg]))for(const vp of [[1280,800],[390,844]]){
  const ctx=await b.newContext({viewport:{width:vp[0],height:vp[1]}});const p=await ctx.newPage();const errs=[];
  p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push('PAGEERR '+e.message));
  await p.clock.setFixedTime(new Date(date+'T12:00:00'));
  await p.goto('file://'+R+pg);await p.waitForTimeout(900);
  const r=await p.evaluate(()=>{const de=document.documentElement;
    const cards=[...document.querySelectorAll('a.lesson')].map(c=>({n:c.querySelector('.num').lastChild.textContent.trim(),date:c.getAttribute('data-date'),href:c.getAttribute('href'),cls:c.className,status:(c.querySelector('.status')||{}).textContent||'',badge:(c.querySelector('.badge-new')||{}).textContent||'',r:c.getBoundingClientRect().right,sw:c.scrollWidth,cw:c.clientWidth}));
    const groups=[...document.querySelectorAll('.grid')].map(g=>[...g.querySelectorAll('a.lesson')].map(c=>c.getAttribute('data-date')));
    return {overflow:de.scrollWidth-de.clientWidth,cards,groups,heads:[...document.querySelectorAll('.seclabel h2')].map(h=>h.textContent),title:document.title,h1:document.querySelector('h1').textContent,chips:[...document.querySelectorAll('.chip')].map(c=>c.textContent.trim())};});
  const probs=[];const e=EXP[pg][date];
  if(errs.length)probs.push('console: '+errs.join(' | '));
  if(r.overflow>0)probs.push('overflow '+r.overflow);
  for(const c of r.cards){if(!c.date)probs.push('no data-date on '+c.n);if(!fs.existsSync(path.join(R,path.dirname(pg),c.href)))probs.push('missing file '+c.href);if(c.r>vp[0]+1)probs.push('card off screen '+c.n);}
  const all=r.cards.map(c=>c.date);if(JSON.stringify(all)!==JSON.stringify([...all].sort()))probs.push('page not in date order');
  for(const g of r.groups){if(JSON.stringify(g)!==JSON.stringify([...g].sort()))probs.push('group out of order '+g);if(new Set(g.map(d=>d.slice(0,7))).size!==1)probs.push('group mixes months '+g);}
  const next=r.cards.filter(c=>/\bnext\b/.test(c.cls));const done=r.cards.filter(c=>/\bdone\b/.test(c.cls));
  if((next[0]?next[0].n:null)!==e.next||next.length>1)probs.push('next is '+next.map(c=>c.n)+' expected '+e.next);
  if(done.length!==e.done)probs.push('done count '+done.length+' expected '+e.done);
  for(const c of r.cards){const want=c.date<date?'done':(next[0]&&c.n===next[0].n?'next':'');const got=/\bdone\b/.test(c.cls)?'done':/\bnext\b/.test(c.cls)?'next':'';if(want!==got)probs.push('card '+c.n+' is '+got+' want '+want);
    if(got==='done'&&!/Finished · Terminé/.test(c.status))probs.push('status text '+c.n);if(got===''&&c.status)probs.push('stray status '+c.n);}
  if(e.today&&!/Today/.test(next[0].status))probs.push('expected Today label');
  if(e.nine){const n9=r.cards.find(c=>c.n==='9');const g=/\bdone\b/.test(n9.cls)?'done':/\bnext\b/.test(n9.cls)?'next':'none';if(g!==e.nine||n9.date!=='2026-12-12')probs.push('ep9 '+g+' '+n9.date);}
  if(r.cards.length!==new Set(r.cards.map(c=>c.n)).size)probs.push('duplicate numbers');
  console.log((probs.length?'FAIL':'OK  ')+' '+pg+' '+date+' '+vp.join('x')+' cards='+r.cards.length+' done='+done.length+' next='+(next[0]?next[0].n+' "'+next[0].status+'"':'none')+(probs.length?'\n   '+probs.join('\n   '):''));
  if(probs.length)fail++;
  if(date==='2027-01-15'&&vp[0]===1280){await p.screenshot({path:'/home/claude/work/ee/idx/'+pg.split('/')[0]+'_1280.png',fullPage:true});console.log('   heads:',r.heads.join(' | '),'\n   title:',r.title,'| h1:',r.h1,'| chips:',r.chips.join(' ; '),'| badges:',r.cards.filter(c=>c.badge).map(c=>c.n+':'+c.badge).join(','));}
  if(date==='2027-01-15'&&vp[0]===390){await p.screenshot({path:'/home/claude/work/ee/idx/'+pg.split('/')[0]+'_390.png',fullPage:true});}
  await ctx.close();}
await b.close();console.log(fail?fail+' FAILED':'ALL OK');process.exit(fail?1:0);})();
