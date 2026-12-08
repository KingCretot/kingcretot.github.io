const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const n of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1100,height:900}});await p.route(/fonts\.g/,r=>r.abort());
await p.goto('file:///home/claude/kgh/building-blocks/bailey/packet-'+n+'.html');
const r=await p.$$eval('.pg',ps=>ps.map(pg=>{const pf=pg.querySelector('.pf').getBoundingClientRect().top;let max=0;pg.querySelectorAll('.sec,.it').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});return Math.round(pf-max)}));
console.log('L'+n,'spare px per page:',r);await p.close();}
await b.close()})();
