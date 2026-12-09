const { chromium } = require('playwright');
const path = require('path');
const files = process.argv.slice(2);
const sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  for (const f of files) {
    const tag = f.match(/Lesson(\d+)/)[1];
    for (const [w, h] of [[390, 844], [1280, 800]]) {
      const page = await browser.newPage({ viewport: { width: w, height: h } });
      await page.goto('file://' + path.resolve(f)); await sleep(1500);
      const n = await page.evaluate(() => L.slides.length);
      const issues = [];
      const check = async (label) => {
        const r = await page.evaluate(() => {
          const out = []; const sec = document.querySelector('#slides > section.slide.active');
          if (document.documentElement.scrollWidth > window.innerWidth + 1) out.push('page overflow ' + document.documentElement.scrollWidth);
          for (const el of sec.querySelectorAll('*')) {
            const cs = getComputedStyle(el); if (cs.display === 'none') continue;
            if (el.scrollWidth > el.clientWidth + 2 && cs.overflowX !== 'visible' && el.clientWidth > 0) out.push('clip ' + el.className + ': ' + el.textContent.slice(0, 50));
            const rc = el.getBoundingClientRect(); if (rc.width > 0 && (rc.right > window.innerWidth + 1 || rc.left < -1)) out.push('offscreen ' + el.className + ': ' + el.textContent.slice(0, 50));
          }
          return out;
        });
        for (const x of r) issues.push(label + ' ' + x);
      };
      const shot = async (i, suffix) => { await sleep(350); await page.screenshot({ path: `/tmp/shots/L${tag}_${w}_s${String(i + 1).padStart(2, '0')}${suffix || ''}.png`, fullPage: true }); };
      for (let i = 0; i < n; i++) {
        const s = await page.evaluate(i => L.slides[i], i);
        const sec = page.locator('#slides > section.slide').nth(i);
        await check('s' + (i + 1));
        switch (s.type) {
          case 'chat': { const c = sec.locator('.chat-card'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); break; }
          case 'vocab': { const c = sec.locator('.vcard'); await shot(i, 'a'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); break; }
          case 'wheel': { await sec.locator('.big-btn').click(); await sleep(4700); break; }
          case 'sort': {
            const longest = s.items.reduce((a, b) => (a.s + a.why).length > (b.s + b.why).length ? a : b).s;
            for (let k = 0; k < s.items.length; k++) {
              const txt = (await sec.locator('.sort-item').evaluate(e => e.firstChild.textContent)).trim();
              const it = s.items.find(x => x.s.trim() === txt);
              await sec.locator(`.bucket[data-k="${it.b}"]`).click(); await check('s' + (i + 1) + ' item');
              if (it.s === longest || k === s.items.length - 1) { if (it.s === longest) await shot(i, 'a'); }
              if (k < s.items.length - 1) await sec.locator('.center .big-btn').click();
            }
            break;
          }
          case 'builder': {
            const li = s.rounds.reduce((b, r, k) => r.a.length > s.rounds[b].a.length ? k : b, 0);
            for (let r = 0; r < s.rounds.length; r++) {
              if (r === li) await shot(i, 'a');
              for (const wd of s.rounds[r].a.split(' ')) { await sec.locator('.tiles .tile:not(.used)').filter({ hasText: new RegExp('^' + wd.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '$') }).first().click(); }
              await sec.locator('.check').click(); await check('s' + (i + 1) + ' round' + (r + 1));
              if (r === li) await shot(i, 'b');
              if (r < s.rounds.length - 1) await sec.locator('.row-btns .sm-btn.go').last().click();
            }
            break;
          }
          case 'mcq': {
            const li = s.items.reduce((b, r, k) => (r.q + r.o.join('') + r.why).length > (s.items[b].q + s.items[b].o.join('') + s.items[b].why).length ? k : b, 0);
            for (let q = 0; q < s.items.length; q++) {
              const wrong = [0, 1, 2].find(x => x !== s.items[q].c); await sec.locator('.opts .opt').nth(wrong).click(); await check('s' + (i + 1) + ' wrong' + q);
              if (q === li) await shot(i, 'a');
              await sec.locator('.opts .opt').nth(s.items[q].c).click(); await check('s' + (i + 1) + ' q' + q);
              if (q === li) await shot(i, 'b');
              if (q < s.items.length - 1) await sec.locator('.center .big-btn').click();
            }
            break;
          }
          case 'tot': { await sec.locator('.tot').nth(0).click(); break; }
          case 'tos': {
            const li = s.items.reduce((b, r, k) => (r.s + r.why).length > (s.items[b].s + s.items[b].why).length ? k : b, 0);
            for (let q = 0; q < s.items.length; q++) {
              await sec.locator(`.tos-btns button[data-v="${s.items[q].t ? 1 : 0}"]`).click(); await check('s' + (i + 1) + ' card' + q);
              if (q === li) await shot(i, 'a');
              if (q < s.items.length - 1) await sec.locator('.center .big-btn').click();
            }
            break;
          }
          case 'plan': { const cols = sec.locator('.plan-col'); for (let k = 0; k < await cols.count(); k++) await cols.nth(k).locator('.chip').nth(2).click(); await sec.locator('.make').click(); break; }
          case 'ttl': { await sec.locator(`.ttl-list .opt[data-k="${s.example.lie}"]`).click(); break; }
          case 'talk': { const cs = sec.locator('.check-list .check'); for (let k = 0; k < await cs.count(); k++) await cs.nth(k).click(); break; }
        }
        await check('s' + (i + 1) + ' end');
        await shot(i);
        if (i < n - 1) await page.click('#nextBtn');
      }
      console.log(tag, w, 'issues:', issues.length ? [...new Set(issues)].join('\n  ') : 'none');
      await page.close();
    }
  }
  await browser.close();
})();
