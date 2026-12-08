const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const n of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1100,height:900}});
await p.goto('file:///home/claude/work/bailey_w7/pk'+n+'.html');
const r=await p.$$eval('.pg',ps=>ps.map(pg=>{const pf=pg.querySelector('.pf').getBoundingClientRect().top;let max=0;pg.querySelectorAll('.sec,.it').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});return Math.round(pf-max)}));
console.log(n,'free px per page (negative = overflow):',r);await p.screenshot({path:'pk'+n+'.png',fullPage:true});await p.close();}
await b.close()})();
