const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:800}});
for(const [f,n,o] of [['Elina_Lesson21_MyRoom.html',8,'a.png'],['Elina_Lesson22_MyFriends.html',15,'b.png'],['Elina_Lesson20_CarnivalCostumes.html',14,'c.png']]){
await p.goto('file:///home/claude/kingcretot.github.io/elina/'+f);await p.evaluate(n=>window.goTo(n),n);await p.waitForTimeout(600);await p.screenshot({path:'/tmp/ee_l20_22/'+o,fullPage:true});}
await b.close();})();
