const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch(); 
 for(const f of process.argv.slice(2)){
  const p=await b.newPage({viewport:{width:1280,height:800}});
  await p.goto('file:///home/claude/kingcretot.github.io/elina/'+f);
  const out=await p.evaluate(()=>{
    const T=window.KCE_AUDIO_TEXT; const o=[];
    o.push('SPOKEN with non-ascii symbols: '+JSON.stringify(Object.entries(T).filter(([k,v])=>/[^\x00-\x7F…’“”éèàçêô—–]/.test(v)).map(e=>e.join('='))));
    o.push('cards: '+[...document.querySelectorAll('#wordPics .pic')].map(x=>x.innerText.replace(/\n+/g,' | ')).join(' ;; '));
    o.push('zones: '+[...document.querySelectorAll('.zone')].map(x=>x.innerText.replace(/\n+/g,' | ')).join(' ;; '));
    o.push('SB: '+[...document.querySelectorAll('#storyboard .sb')].map(x=>x.querySelector('.lab').innerText.replace(/\n+/g,' | ')+' ['+x.querySelectorAll('button').length+']').join(' ;; '));
    o.push('book: '+[...document.querySelectorAll('#book .bline')].map(x=>x.querySelector('.lbl').innerText+' ['+x.querySelectorAll('button').length+']').join(' ;; '));
    o.push('keys: '+Object.keys(T).length);
    o.push('sb texts: '+Object.entries(T).filter(([k])=>/^sb/.test(k)).map(e=>e[1]).join(' / '));
    o.push('book texts: '+Object.entries(T).filter(([k])=>/^b\d_/.test(k)).map(e=>e[1]).join(' / '));
    o.push('card s: '+Object.entries(T).filter(([k])=>/^a_/.test(k)).map(e=>e[1]).join(' / '));
    return o.join('\n');
  });
  console.log('=====',f,'\n'+out);
  const tag=f.match(/Lesson(\d+)/)[1];
  for(const n of [0,5,7,8,9,14,15]){ await p.evaluate(n=>window.goTo(n),n); await p.waitForTimeout(250);
    if(n===7){ for(let k=0;k<4;k++) await p.locator('#chainPics .pic:not(.used)').nth(k*2).click(); await p.click('#chainFinish'); }
    if(n===14){ for(const i of [0,1,2,3]) await p.locator('#storyboard .sb').nth(i).locator('button').nth(1).click(); }
    if(n===15){ for(const i of [0,1,2]) await p.locator('#book .bline').nth(i).locator('button').nth(0).click(); }
    if(n===7) console.log('chain:',(await p.locator('#chainBox').innerText()));
    if(n===14) console.log('bigtalk:',(await p.locator('#storyboard').locator('.said').allInnerTexts()).join(' || '));
    if(n===15) console.log('book:',(await p.locator('#book .bline').allInnerTexts()).map(x=>x.split('\n').slice(0,2).join(' ')).join(' || '));
    await p.screenshot({path:`/tmp/eeshots/L${tag}_s${n+1}.png`,fullPage:true}); }
  await p.close();
 }
 await b.close();
})();
