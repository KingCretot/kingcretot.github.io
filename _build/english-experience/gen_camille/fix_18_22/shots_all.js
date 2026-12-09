// Screenshots + clipping/overflow audit for Camille Lessons 18-22 (review tool; reads only).
const { chromium } = require('playwright');
const path = require('path');
const DIR = '/home/claude/kingcretot.github.io/camille/';
const OUT = '/tmp/shots/';
const files = { 17: 'Camille_Lesson17_FeelingsAndEmotions.html', 18: 'Camille_Lesson18_MyBestFriend.html', 19: 'Camille_Lesson19_AnimalChampions.html', 20: 'Camille_Lesson20_AtTheRestaurant.html', 21: 'Camille_Lesson21_SpringIsHere.html', 22: 'Camille_Lesson22_MyTown.html' };
const SHOOT = new Set((process.argv[2] || '18,22').split(',').map(Number));
const sleep = ms => new Promise(r => setTimeout(r, ms));
const audit = (page, tag, log) => page.evaluate(() => {
  const out = []; const vw = document.documentElement.clientWidth;
  const sec = document.querySelector('#slides > section.slide.active'); if (!sec) return ['no active slide'];
  if (document.documentElement.scrollWidth > vw + 1) out.push('page scrollWidth ' + document.documentElement.scrollWidth + ' > ' + vw);
  for (const el of sec.querySelectorAll('*')) {
    const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    if (el.closest('.vcard') ) { /* flip faces are positioned; check separately */ }
    if (r.right > vw + 1 || r.left < -1) { if (!el.closest('.wheel-wrap, canvas, svg')) out.push('outside viewport: ' + el.className + ' "' + (el.textContent || '').slice(0, 40) + '"'); }
    const clip = /hidden|clip/.test(cs.overflowX + cs.overflowY) || /hidden|clip/.test(cs.overflow);
    if (clip && el.children.length >= 0 && (el.scrollWidth > el.clientWidth + 1 || el.scrollHeight > el.clientHeight + 1) && !/svg|canvas/i.test(el.tagName)) out.push('clipped content: ' + el.tagName + '.' + el.className + ' sw' + el.scrollWidth + '/cw' + el.clientWidth + ' sh' + el.scrollHeight + '/ch' + el.clientHeight + ' "' + (el.textContent || '').slice(0, 50) + '"');
  }
  return out;
}).then(a => a.forEach(m => log.push(tag + ' :: ' + m)));
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const log = [];
  for (const [n, f] of Object.entries(files)) for (const [w, h] of [[390, 844], [1280, 800]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await ctx.route(/fonts\.(googleapis|gstatic)\.com/, r => r.continue().catch(() => r.abort()));
    const page = await ctx.newPage();
    page.on('pageerror', e => log.push(`L${n} ${w} pageerror ${e.message}`));
    await page.goto('file://' + path.join(DIR, f)); await sleep(700);
    const fontsOk = await page.evaluate(() => document.fonts.ready.then(() => [...document.fonts].filter(x => x.status === 'loaded').length));
    if (w === 390) log.push(`L${n}: web fonts loaded: ${fontsOk}`);
    const S = await page.evaluate(() => L.slides);
    const shot = async (i, st) => { if (SHOOT.has(+n)) await page.screenshot({ path: `${OUT}L${n}_${w}_s${String(i + 1).padStart(2, '0')}_${st}.png`, fullPage: true }); };
    for (let i = 0; i < S.length; i++) {
      const s = S[i]; const sec = page.locator('#slides > section.slide').nth(i); const tag = `L${n} ${w}px slide ${i + 1} ${s.type}`;
      await page.evaluate(() => window.scrollTo(0, 0)); await sleep(250);
      // open tutor notes if present
      const det = sec.locator('details'); for (let k = 0; k < await det.count(); k++) await det.nth(k).evaluate(d => d.open = true);
      await audit(page, tag + ' initial', log); await shot(i, 'a');
      switch (s.type) {
        case 'chat': { const c = sec.locator('.chat-card'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); break; }
        case 'vocab': { const c = sec.locator('.vcard'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); await sleep(700); break; }
        case 'wheel': {
          for (let k = 0; k < s.items.length; k++) { await sec.locator('.big-btn').click(); await sleep(4400); await audit(page, tag + ' spin ' + (k + 1), log); if (k === 0) await shot(i, 'b'); if (w === 1280 && k >= 1) break; }
          break; }
        case 'builder': {
          for (let r = 0; r < s.rounds.length; r++) {
            await audit(page, tag + ' round ' + (r + 1) + ' tiles', log);
            for (const wd of s.rounds[r].a.split(' ')) await sec.locator('.tiles .tile:not(.used)').filter({ hasText: new RegExp('^' + wd.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '$') }).first().click();
            await sec.locator('.check').click(); await sleep(150); await audit(page, tag + ' round ' + (r + 1) + ' checked', log);
            if (r === 4) await shot(i, 'b');
            await sec.locator('.row-btns .sm-btn.go').last().click();
          } break; }
        case 'mcq': {
          for (let q = 0; q < s.items.length; q++) {
            const wrong = [0, 1, 2].find(x => x !== s.items[q].c);
            await sec.locator('.opts .opt').nth(wrong).click(); await sleep(100); await audit(page, tag + ' q' + (q + 1) + ' wrong', log);
            if (q === 1) await shot(i, 'b');
            await sec.locator('.opts .opt').nth(s.items[q].c).click(); await sleep(100); await audit(page, tag + ' q' + (q + 1) + ' right', log);
            if (q === 0 || q === 4) await shot(i, q === 0 ? 'c' : 'd');
            await sec.locator('.center .big-btn').click();
          } break; }
        case 'memory': {
          const faces = await sec.locator('.mem').evaluateAll(ms => ms.map(m => m.querySelector('.face').textContent));
          const keyOf = t => s.pairs.findIndex(p => p[0] === t || p[1] === t); const g = {}; faces.forEach((t, k) => (g[keyOf(t)] = g[keyOf(t)] || []).push(k));
          for (const v of Object.values(g)) { await sec.locator('.mem').nth(v[0]).click(); await sec.locator('.mem').nth(v[1]).click(); await sleep(120); }
          break; }
        case 'tot': { for (let q = 0; q < s.items.length; q++) { await audit(page, tag + ' pair ' + (q + 1), log); await sec.locator('.tot').nth(q % 2).click(); if (q === 3) await shot(i, 'b'); if (q < s.items.length - 1) await sec.locator('.next').click(); } break; }
        case 'tos': {
          for (let q = 0; q < s.items.length; q++) {
            await sec.locator(`.tos-btns button[data-v="${s.items[q].t ? 1 : 0}"]`).click(); await sleep(100); await audit(page, tag + ' card ' + (q + 1), log);
            if (q === 2 || q === 6) await shot(i, q === 2 ? 'b' : 'c');
            await sec.locator('.center .big-btn').click();
          } break; }
        case 'plan': {
          const cols = sec.locator('.plan-col'); const nC = await cols.count();
          // longest option of each column
          for (let k = 0; k < nC; k++) { const lens = s.parts[k].opts.map(o => o[1].length + o[2].length); await cols.nth(k).locator('.chip').nth(lens.indexOf(Math.max(...lens))).click(); }
          await sec.locator('.make').click(); await sleep(200); break; }
        case 'talk': { const c = sec.locator('.check-list .check'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); break; }
      }
      await sleep(250); await audit(page, tag + ' final', log); await shot(i, 'z');
      if (i < S.length - 1) await page.click('#nextBtn');
    }
    await ctx.close();
  }
  await browser.close();
  console.log([...new Set(log)].join('\n'));
})();
