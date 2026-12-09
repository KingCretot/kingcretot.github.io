const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const n of [34, 35, 36]){await p.goto('file:///home/claude/bb-src/_build/building-blocks/generators/bristol_L34_36/pk/b/pk'+n+'.html');await p.emulateMedia({media:'print'});
const r=await p.$$eval('.pg',ps=>ps.map(pg=>{const pf=pg.querySelector('.pf').getBoundingClientRect().top;let max=0;pg.querySelectorAll('.sec,.it').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});return Math.round(pf-max)}));
const pdf=await p.pdf({format:'Letter',printBackground:true});const np=(pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g)||[]).length;
console.log(n,'free px per page',r,'pdf pages',np);}await b.close()})();