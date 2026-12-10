const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const f = process.argv[2], out = process.argv[3], slides = process.argv.slice(4).map(Number);
  await p.goto('file://' + f); await p.waitForTimeout(500);
  for (const n of slides) { await p.evaluate(n => window.goTo(n), n); await p.waitForTimeout(700); await p.screenshot({ path: out + '_' + n + '.png', fullPage: true }); }
  await b.close();
})();
