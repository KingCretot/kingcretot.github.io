const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const n of [16,17,18,22,23,24]){await p.goto('file:///home/claude/work/bristol_w8/pk'+n+'.html');
const r=await p.$$eval('.pg',ps=>ps.map(pg=>{const pf=pg.querySelector('.pf').getBoundingClientRect().top;let max=0;pg.querySelectorAll('.sec,.it').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});return Math.round(pf-max)}));
console.log(n,'free px per page',r, 'pages',r.length);}
await b.close()})();
