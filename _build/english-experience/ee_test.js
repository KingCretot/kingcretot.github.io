#!/usr/bin/env node
/*
 * ee_test.js — click-through test for English Experience lesson pages.
 *
 *   NODE_PATH=$(npm root -g) node ee_test.js [--verbose] [--jobs N] <lesson.html> [more.html ...]
 *
 * For every file, at 1280x800 and at 390x844, the script opens the page from disk,
 * walks every screen from first to last with the lesson's own Next button, and on
 * each screen completes the activity the way a correct answer would, using the
 * lesson's own data:
 *   - Bérénice / Camille / Hugo pages: the `const L = {...}` object in the page;
 *   - Elina pages: the data arrays in the page script (Q, FIX, TS or F, SORT+A or SC),
 *     read by running a copy of the script against a dummy DOM inside Node.
 *
 * Reported per file: screens reached, console errors, page errors, failed network
 * requests (fonts and analytics ignored), elements that overflow the viewport
 * horizontally, activities that did not complete, whether the last screen was reached.
 * One OK/FAIL line per file. Exit code 1 if any file fails.
 */
'use strict';
const path = require('path');
const fs = require('fs');
const vm = require('vm');
const { chromium } = require('playwright');

const VIEWPORTS = [{ width: 1280, height: 800 }, { width: 390, height: 844 }];
const IGNORE_NET = /fonts\.googleapis\.com|fonts\.gstatic\.com|google-analytics\.com|googletagmanager\.com|analytics|doubleclick\.net|plausible\.io|hotjar|clarity\.ms/i;

const args = process.argv.slice(2);
let VERBOSE = false, JOBS = 4; const files = [];
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--verbose' || args[i] === '-v') VERBOSE = true;
  else if (args[i] === '--jobs') JOBS = Math.max(1, parseInt(args[++i], 10) || 1);
  else files.push(args[i]);
}
if (!files.length) { console.error('usage: ee_test.js [--verbose] [--jobs N] lesson.html [...]'); process.exit(2); }

const sleep = ms => new Promise(r => setTimeout(r, ms));
const norm = s => String(s == null ? '' : s).replace(/\s+/g, ' ').trim();

/* ------------------------------------------------------------------ */
/* Elina: read the data arrays out of the page script (in Node, not in the page) */
function elinaData(html) {
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(s => /storyQuiz|var Q=|var FIX=/.test(s));
  const stubTarget = function () {};
  const stub = new Proxy(stubTarget, {
    get(t, k) { if (k === Symbol.toPrimitive) return () => ''; if (k === 'length') return 0; if (k === Symbol.iterator) return function* () {}; if (k === 'then') return undefined; return stub; },
    set() { return true; }, apply() { return stub; }, construct() { return stub; }, has() { return true; }, deleteProperty() { return true; },
  });
  const winStore = {};
  const win = new Proxy(stubTarget, { get(t, k) { return Object.prototype.hasOwnProperty.call(winStore, k) ? winStore[k] : stub[k]; }, set(t, k, v) { winStore[k] = v; return true; }, apply() { return stub; }, has() { return true; } });
  const ctx = { document: stub, window: win, navigator: stub, location: stub, speechSynthesis: stub, SpeechSynthesisUtterance: stub, Audio: stub,
    localStorage: { getItem: () => null, setItem() {}, removeItem() {} }, setTimeout: () => 0, setInterval: () => 0, clearTimeout() {}, clearInterval() {},
    requestAnimationFrame: () => 0, addEventListener() {}, console: { log() {}, warn() {}, error() {} }, innerWidth: 1280, innerHeight: 800 };
  vm.createContext(ctx);
  const errors = [];
  for (let src of scripts) {
    src = src.replace(/^\s*\(function\s*\(\)\s*\{/, '').replace(/\}\)\(\);?\s*$/, '');
    try { vm.runInContext(src, ctx, { timeout: 5000 }); } catch (e) { errors.push(String(e && e.message || e)); }
  }
  return { ctx, errors, trial: [] };
}

/* ------------------------------------------------------------------ */
/* helpers that run in the page */
async function overflowScan(page) {
  return page.evaluate(() => {
    const vw = document.documentElement.clientWidth, out = [];
    const clipped = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const s = getComputedStyle(p); if (/(hidden|clip|auto|scroll)/.test(s.overflowX)) { const r = p.getBoundingClientRect(); if (r.left >= -1 && r.right <= vw + 1) return true; } } return false; };
    const desc = el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : '');
    if (document.documentElement.scrollWidth > vw + 1) out.push('page scrolls sideways (scrollWidth ' + document.documentElement.scrollWidth + ' > ' + vw + ')');
    document.querySelectorAll('body *').forEach(el => {
      const s = getComputedStyle(el); if (s.display === 'none' || s.visibility === 'hidden' || s.pointerEvents === 'none' && s.position === 'fixed') return;
      if (el.closest('#confetti, .confetti, #toast, .toast')) return;
      const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return;
      if ((r.right > vw + 1.5 || r.left < -1.5) && !clipped(el)) out.push(desc(el) + ' [' + Math.round(r.left) + '..' + Math.round(r.right) + ' of ' + vw + ']');
      else if (s.overflowX === 'visible' && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2 && r.left + el.scrollWidth > vw + 1.5 && !clipped(el)) out.push(desc(el) + ' content is wider than its box [needs ' + el.scrollWidth + 'px, starts at ' + Math.round(r.left) + ' of ' + vw + ']');
    });
    return out.slice(0, 6);
  });
}

/* ------------------------------------------------------------------ */
/* Bérénice / Camille / Hugo engine (const L + B.<type> builders) */
const LEngine = {
  async detect(page) { return page.evaluate(() => { try { return typeof L === 'object' && Array.isArray(L.slides) && !!document.querySelector('#slides'); } catch (e) { return false; } }); },
  async count(page) { return page.evaluate(() => L.slides.length); },
  async index(page) { return page.evaluate(() => [...document.querySelectorAll('#slides > section.slide')].findIndex(s => s.classList.contains('active'))); },
  async atLast(page) { return page.evaluate(() => { const a = [...document.querySelectorAll('#slides > section.slide')]; return a.length > 0 && a[a.length - 1].classList.contains('active') && document.querySelector('#nextBtn').disabled; }); },
  async next(page) { await page.click('#nextBtn'); },
  async label(page, i) { return page.evaluate(i => L.slides[i].type, i); },
  async act(page, i, problems) {
    const s = await page.evaluate(i => L.slides[i], i);
    const sec = page.locator('#slides > section.slide').nth(i);
    const bad = m => problems.push(`slide ${i + 1} (${s.type}): ${m}`);
    const starsBefore = await page.evaluate(() => stars);
    switch (s.type) {
      case 'intro': break;
      case 'chat': {
        const cards = sec.locator('.chat-card'); const n = await cards.count();
        if (n !== s.items.length) bad(`${n} cards for ${s.items.length} items`);
        for (let k = 0; k < n; k++) await cards.nth(k).click();
        if (await sec.locator('.chat-card.open').count() !== n) bad('a chat card did not open');
        break;
      }
      case 'vocab': {
        const cards = sec.locator('.vcard'); const n = await cards.count();
        for (let k = 0; k < n; k++) await cards.nth(k).click();
        if (await sec.locator('.vcard.flip').count() !== n) bad('a vocabulary card did not flip');
        if (await page.evaluate(() => stars) !== starsBefore + 1) bad('no star after all words were explored');
        break;
      }
      case 'wheel': {
        await sec.locator('.big-btn').click(); await sleep(4500);
        const q = norm(await sec.locator('.wheel-q .q').textContent());
        if (!s.items.some(it => q === norm(it.e + ' ' + it.q))) bad('wheel did not show one of its questions: "' + q + '"');
        if (norm(await sec.locator('.asked').textContent()) !== '1') bad('asked counter did not move');
        break;
      }
      case 'sort': {
        for (let n = 0; n < s.items.length; n++) {
          const txt = norm(await sec.locator('.sort-item').evaluate(e => e.firstChild.textContent));
          const it = s.items.find(x => norm(x.s) === txt);
          if (!it) { bad('sort item not found in data: "' + txt + '"'); break; }
          await sec.locator(`.bucket[data-k="${it.b}"]`).click();
          if (!(await sec.locator('.explain.show').textContent()).startsWith('✅')) { bad('correct bucket was refused for "' + txt + '"'); break; }
          await sec.locator('.center .big-btn').click();
        }
        if (!/Grammar Boss/.test(await sec.textContent())) bad('sort did not reach its end screen');
        if (await page.evaluate(() => stars) !== starsBefore + s.items.length) bad('sort stars are off');
        break;
      }
      case 'builder': {
        for (let r = 0; r < s.rounds.length; r++) {
          for (const w of s.rounds[r].a.split(' ')) {
            const tile = sec.locator('.tiles .tile:not(.used)').filter({ hasText: new RegExp('^' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '$') }).first();
            if (!(await tile.count())) { bad(`round ${r + 1}: no free tile "${w}"`); break; }
            await tile.click();
          }
          await sec.locator('.check').click();
          if (!(await sec.locator('.feedback.ok').count())) { bad(`round ${r + 1}: the right order was not accepted`); await sleep(600); }
          await sec.locator('.row-btns .sm-btn.go').last().click();
        }
        if (!/Sentence Master/.test(await sec.textContent())) bad('builder did not reach its end screen');
        break;
      }
      case 'mcq': {
        for (let q = 0; q < s.items.length; q++) {
          await sec.locator('.opts .opt').nth(s.items[q].c).click();
          if (!(await sec.locator('.opt.right').count())) { bad(`question ${q + 1}: marked answer was not accepted`); break; }
          await sec.locator('.center .big-btn').click();
        }
        if (!/Quiz complete/.test(await sec.textContent())) bad('quiz did not reach its end screen');
        break;
      }
      case 'tot': {
        for (let q = 0; q < s.items.length; q++) { await sec.locator('.tot').nth(q % 2).click(); if (!(await sec.locator('.tot.pick').count())) bad('choice not highlighted'); await sec.locator('.next').click(); }
        break;
      }
      case 'memory': {
        const faces = await sec.locator('.mem').evaluateAll(ms => ms.map(m => m.querySelector('.face').textContent));
        const keyOf = t => s.pairs.findIndex(p => p[0] === t || p[1] === t);
        const groups = {}; faces.forEach((t, k) => { const g = keyOf(t); (groups[g] = groups[g] || []).push(k); });
        if (groups[-1] || Object.values(groups).some(g => g.length !== 2)) { bad('memory cards do not form clean pairs (duplicate emoji or word?)'); break; }
        for (const g of Object.values(groups)) { await sec.locator('.mem').nth(g[0]).click(); await sec.locator('.mem').nth(g[1]).click(); }
        if (await sec.locator('.mem.done').count() !== faces.length) bad('not every pair matched');
        if (!/Play again/.test(await sec.textContent())) bad('memory did not finish');
        break;
      }
      case 'tos': {
        for (let q = 0; q < s.items.length; q++) {
          await sec.locator(`.tos-btns button[data-v="${s.items[q].t ? 1 : 0}"]`).click();
          if (!(await sec.locator('.explain.show').textContent()).startsWith('✅')) { bad(`card ${q + 1}: marked answer was not accepted`); break; }
          await sec.locator('.center .big-btn').click();
        }
        if (await sec.locator('.tos-card').count()) bad('true-or-silly did not reach its end screen');
        break;
      }
      case 'plan': {
        const cols = sec.locator('.plan-col'); const n = await cols.count();
        if (n !== s.parts.length) bad('plan columns do not match parts');
        for (let k = 0; k < n; k++) await cols.nth(k).locator('.chip').first().click();
        await sec.locator('.make').click();
        if (!(await sec.locator('.story.show').count())) bad('story was not made');
        break;
      }
      case 'ttl': {
        await sec.locator(`.ttl-list .opt[data-k="${s.example.lie}"]`).click();
        if (!(await sec.locator('.ttl-list .opt.right').count())) bad('the marked lie was not accepted');
        await sec.locator('.fool').click();
        break;
      }
      case 'talk': {
        const cs = sec.locator('.check-list .check'); const n = await cs.count();
        for (let k = 0; k < n; k++) await cs.nth(k).click();
        if (await sec.locator('.check.done').count() !== s.items.length) bad('checklist incomplete');
        break;
      }
      case 'victory': {
        const shown = norm(await sec.locator('#finalStars').textContent()); const st = await page.evaluate(() => stars);
        if (shown !== String(st)) bad(`final stars show ${shown}, counter is ${st}`);
        break;
      }
      default: bad('unknown slide type');
    }
  },
};

/* ------------------------------------------------------------------ */
/* Elina engine (static <section class="slide"> + one inline script) */
const ElinaEngine = {
  async detect(page) { return page.evaluate(() => !!document.querySelector('#app section.slide') && !!document.querySelector('#nextB')); },
  async count(page) { return page.evaluate(() => document.querySelectorAll('section.slide').length); },
  async index(page) { return page.evaluate(() => [...document.querySelectorAll('section.slide')].findIndex(s => s.classList.contains('active'))); },
  async atLast(page) { return page.evaluate(() => { const a = [...document.querySelectorAll('section.slide')]; return a.length > 0 && a[a.length - 1].classList.contains('active') && getComputedStyle(document.querySelector('#nextB')).visibility === 'hidden'; }); },
  async next(page) { await page.click('#nextB'); },
  async label(page, i) { return page.evaluate(i => { const k = document.querySelectorAll('section.slide')[i].querySelector('.kicker'); return k ? k.textContent : '?'; }, i); },
  async act(page, i, problems, data) {
    const sec = page.locator('section.slide').nth(i);
    const has = async sel => (await sec.locator(sel).count()) > 0;
    const bad = m => problems.push(`slide ${i + 1}: ${m}`);
    const D = data.ctx;
    if (await has('#warmQs')) { const c = sec.locator('#warmQs .qcard'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); if (!(await sec.locator('#warmStarters .starter').count())) bad('warm-up starters did not show'); }
    if (await has('#spinWheel')) { await sec.locator('#spinWheel').click(); await sleep(3200); if (norm(await sec.locator('#wq').textContent()).length < 5) bad('wheel showed no question'); }
    if (await has('#playStory')) { await sec.locator('#playStory').click(); const p = sec.locator('#story .panel'); const n = await p.count(); if (!n) bad('story has no panels'); for (let k = 0; k < n; k++) await p.nth(k).click(); }
    if (await has('#storyQuiz')) {
      const m = sec.locator('#storyQuiz .mcq'); const n = await m.count();
      if (!Array.isArray(D.Q) || D.Q.length !== n) { /* older page layout: data not readable, answer by trial */
        data.trial.push('story quiz');
        for (let k = 0; k < n; k++) { const o = m.nth(k).locator('.opt'); let ok = false; for (let j = 0; j < await o.count() && !ok; j++) { await o.nth(j).click(); ok = (await m.nth(k).locator('.opt.ok').count()) > 0; } if (!ok) bad(`quiz question ${k + 1}: no answer is accepted`); }
      } else for (let k = 0; k < n; k++) { const c = D.Q[k][3].findIndex(o => o[2]); await m.nth(k).locator('.opt').nth(c).click(); if (!(await m.nth(k).locator('.opt.ok').count()) || !(await m.nth(k).locator('.why.good').count())) bad(`quiz question ${k + 1}: marked answer was not accepted`); }
    }
    if (await has('#wordPics')) { const p = sec.locator('#wordPics .pic'); const n = await p.count(); if (!n) bad('no word cards'); for (let k = 0; k < n; k++) await p.nth(k).click(); await sec.locator('#hideWords').click(); await sec.locator('#hideWords').click(); }
    if (await has('#flashGo')) { await sec.locator('#flashGo').click(); await sleep(150); await sec.locator('#flashGot').click(); }
    if (await has('#chainFinish')) {
      for (let k = 0; k < 3; k++) { const p = sec.locator('#chainPics .pic:not(.used)').first(); if (await p.count()) await p.click(); }
      if (await sec.locator('#chainFinish').isDisabled()) bad('chain cannot be finished after three picks'); else await sec.locator('#chainFinish').click();
      await sec.locator('#chainRead').click(); await sec.locator('#chainMode').click();
    }
    if (await has('#sortNow')) {
      const pool = Array.isArray(D.SC) ? D.SC.map(c => ({ w: c.w, ok: [c.z] })) : (D.SORT && typeof D.SORT.ok === 'function' && Array.isArray(D.A)) ? D.A.map(a => ({ w: a.w, ok: D.SORT.ok(a) })) : null;
      const zones = await sec.locator('.zone').evaluateAll(z => z.map(x => x.dataset.z));
      let guard = 0;
      while (guard++ < 60) {
        const now = norm(await sec.locator('#sortNow').textContent()); if (/All done/.test(now)) break;
        const chips = await sec.locator('.zone .chip').count();
        let target = null;
        if (pool) { const c = pool.filter(p => now.includes(norm(p.w))).sort((a, b) => b.w.length - a.w.length)[0]; if (c) target = c.ok[0]; else { bad('sort card not found in data: "' + now + '"'); break; } }
        if (target !== null) { if (!zones.includes(target)) { bad(`sort card "${now}" points to a box that does not exist (${target})`); break; } await sec.locator(`.zone[data-z="${target}"]`).click(); if (await sec.locator('.zone .chip').count() !== chips + 1) { bad('correct box was refused for "' + now + '"'); break; } }
        else { let placed = false; for (const z of zones) { await sec.locator(`.zone[data-z="${z}"]`).click(); if (await sec.locator('.zone .chip').count() > chips) { placed = true; break; } } if (!placed) { bad('no box accepts "' + now + '"'); break; } }
      }
      if (!/All done/.test(await sec.locator('#sortNow').textContent())) bad('sort did not finish');
    }
    if (await has('#mixed')) {
      const fixKnown = Array.isArray(D.FIX) && D.FIX.every(R => R && Array.isArray(R.cards) && Array.isArray(R.order) && R.intruder !== undefined);
      if (!fixKnown) { /* older page layout: find the intruder and the order by trial, two rounds */
        data.trial.push('fix Bibi');
        const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms(a.filter((_, j) => j !== i)).map(p => [x, ...p]));
        const on = async id => /\bon\b|\bok\b/.test(await sec.locator(id).getAttribute('class'));
        for (let r = 0; r < 2; r++) {
          const n = await sec.locator('#mixed .mx').count(); let found = false;
          for (let k = 0; k < n && !found; k++) { await sec.locator('#mixed .mx').nth(k).click(); found = await on('#fs2'); }
          if (!found) { bad(`fix round ${r + 1}: no card is accepted as the intruder`); break; }
          const rest = await sec.locator('#mixed .mx').evaluateAll(e => e.map((x, i) => x.classList.contains('out') ? -1 : i).filter(i => i >= 0));
          let solved = false;
          for (const p of perms(rest)) { for (const k of p) await sec.locator('#mixed .mx').nth(k).click(); if (await on('#fs3')) { solved = true; break; } await sec.locator('#fixReset').click(); }
          if (!solved) bad(`fix round ${r + 1}: no order of the four cards is accepted`);
          if (r === 0) await sec.locator('#fixNext').click();
        }
      } else for (let r = 0; r < D.FIX.length; r++) {
        const R = D.FIX[r]; const byKey = R.cards.every(c => typeof c === 'string') && D.BY && R.cards.every(c => D.BY[c] && D.BY[c].w); /* Lessons 9-11: cards are word keys */
        const plain = !byKey && R.cards.every(c => typeof c !== 'object'); /* Lesson 15 style: cards are bare numbers shown in .e */
        const wOf = k => { if (byKey) return norm(D.BY[k].w); if (plain) return String(k); const c = R.cards.find(c => c.k === k); return c ? norm(c.w) : null; };
        const clickCard = async k => { const w = wOf(k); const all = await sec.locator(plain ? '#mixed .mx .e' : '#mixed .mx .w').evaluateAll(e => e.map(x => x.textContent.replace(/\s+/g, ' ').trim())); const idx = all.indexOf(w); if (idx < 0) { bad(`fix round ${r + 1}: card "${w}" not on screen`); return false; } await sec.locator('#mixed .mx').nth(idx).click(); return true; };
        if (new Set(R.cards.map(c => wOf(typeof c === 'object' ? c.k : c))).size !== R.cards.length) bad(`fix round ${r + 1}: two cards share the same words`);
        if (R.order.length !== 4 || R.cards.length !== 5 || R.order.indexOf(R.intruder) >= 0) bad(`fix round ${r + 1}: needs 5 cards, 1 intruder and an order of the other 4`);
        if (!(await clickCard(R.intruder))) break;
        if (!/on/.test(await sec.locator('#fs2').getAttribute('class'))) { bad(`fix round ${r + 1}: the intruder was not accepted`); break; }
        for (const k of R.order) await clickCard(k);
        if (!/on/.test(await sec.locator('#fs3').getAttribute('class'))) bad(`fix round ${r + 1}: the marked order was not accepted`);
        if (r + 1 < D.FIX.length) await sec.locator('#fixNext').click();
      }
    }
    if (await has('#spin')) {
      const TS = Array.isArray(D.TS) ? D.TS.map(t => ({ a: t[1], b: t[4], t: !!t[6] })) : Array.isArray(D.F) ? D.F.map(t => ({ a: t[1], b: t[3], t: !!t[5] })) : null;
      if (!TS) { /* older page layout: answer by trial */
        data.trial.push('true or silly');
        for (let n = 0; n < 3; n++) { await sec.locator('#spin').click(); await sleep(1300); await sec.locator('[data-v="true"]').click(); let v = norm(await sec.locator('#verdict').textContent()); if (!/^(✅|🤪)/.test(v)) { await sec.locator('[data-v="silly"]').click(); v = norm(await sec.locator('#verdict').textContent()); } if (!/^(✅|🤪)/.test(v)) bad('true-or-silly: neither answer is accepted: ' + v.slice(0, 60)); }
      } else for (let n = 0; n < 3; n++) {
        await sec.locator('#spin').click(); await sleep(1300);
        const r1 = norm(await sec.locator('#r1').textContent()), r2 = norm(await sec.locator('#r2').textContent());
        const it = TS.find(t => r1.includes(norm(t.a)) && r2.includes(norm(t.b)));
        if (!it) { bad('true-or-silly sentence not found in data: ' + r1 + ' / ' + r2); break; }
        await sec.locator(`[data-v="${it.t ? 'true' : 'silly'}"]`).click();
        const v = norm(await sec.locator('#verdict').textContent());
        if (!/^(✅|🤪)/.test(v)) bad('true-or-silly: marked answer was not accepted: ' + v.slice(0, 60));
        await sec.locator('#sayIt').click();
      }
    }
    if (await has('#mystery')) { const b = sec.locator('.pairs button'); for (let k = 0; k < await b.count(); k++) await b.nth(k).click(); await sec.locator('#mystery').click(); await sec.locator('#thShow').click(); }
    if (await has('#revealNew')) { const t = sec.locator('#tiles .tile'); if (await t.count() !== 9) bad('picture reveal does not have 9 squares'); for (let k = 0; k < 3; k++) await t.nth(k).click(); await sec.locator('#revealGot').click(); await sec.locator('#revealNew').click(); }
    if (await has('#wyrNext')) { for (let k = 0; k < 3; k++) { await sec.locator(k % 2 ? '#wyrB' : '#wyrA').click(); await sec.locator('#wyrNext').click(); } await sec.locator('#wyrSpk').click(); }
    if (await has('#storyboard')) { const sb = sec.locator('#storyboard .sb'); const n = await sb.count(); if (!n) bad('big talk has no boxes'); for (let k = 0; k < n; k++) { const pick = (await sb.nth(k).locator('.choices button').count()) ? sb.nth(k).locator('.choices button').first() : sb.nth(k).locator('.numstep button[data-d="1"]'); await pick.click(); if (!norm(await sb.nth(k).locator('.said').textContent())) bad(`big talk box ${k + 1} shows no sentence`); } const lv = sec.locator('#levels .lvl'); for (let k = 0; k < await lv.count(); k++) await lv.nth(k).click(); }
    if (await has('#book')) { const bl = sec.locator('#book .bline'); const n = await bl.count(); if (!n) bad('book has no lines'); for (let k = 0; k < n; k++) await bl.nth(k).locator('.choices button').first().click(); await sec.locator('#readBook').click(); }
    if (await has('#medal')) { const c = sec.locator('.cando'); for (let k = 0; k < await c.count(); k++) await c.nth(k).click(); await sec.locator('#medal').click(); const shown = norm(await sec.locator('#stStars').textContent()), n = norm(await page.locator('#starN').textContent()); if (shown !== n) bad(`ceremony shows ${shown} stars, counter is ${n}`); }
    if (await has('#starPlus')) { /* top bar only */ }
  },
};

/* ------------------------------------------------------------------ */
async function runOne(browser, file, vp) {
  const res = { vp: vp.width + 'x' + vp.height, screens: 0, total: 0, last: false, console: [], pageErrors: [], net: [], overflow: [], problems: [], notes: [] };
  const html = fs.readFileSync(file, 'utf8');
  const context = await browser.newContext({ viewport: vp, deviceScaleFactor: 1, isMobile: false, hasTouch: false });
  const page = await context.newPage();
  page.setDefaultTimeout(8000);
  page.on('console', m => { if (m.type() === 'error') { const t = m.text(); const loc = (m.location() || {}).url || ''; if (!(IGNORE_NET.test(t) || IGNORE_NET.test(loc))) res.console.push(t.slice(0, 200)); } });
  page.on('pageerror', e => res.pageErrors.push(String(e && e.message || e).slice(0, 200)));
  page.on('requestfailed', r => { if (!IGNORE_NET.test(r.url())) res.net.push(r.url().slice(0, 160) + ' (' + ((r.failure() || {}).errorText || 'failed') + ')'); });
  page.on('response', r => { if (r.status() >= 400 && !IGNORE_NET.test(r.url())) res.net.push(r.url().slice(0, 160) + ' (HTTP ' + r.status() + ')'); });
  page.on('dialog', d => d.dismiss().catch(() => {}));
  try {
    await page.goto('file://' + path.resolve(file), { waitUntil: 'load' });
    await sleep(250);
    let eng = null, data = null;
    if (await LEngine.detect(page)) eng = LEngine;
    else if (await ElinaEngine.detect(page)) { eng = ElinaEngine; data = elinaData(html); if (data.errors.length) res.notes.push('data read: ' + data.errors.join('; ').slice(0, 160)); }
    else { res.problems.push('no known lesson engine found on the page'); await context.close(); return res; }
    res.total = await eng.count(page);
    const seenOverflow = new Set();
    for (let i = 0; i < res.total; i++) {
      const at = await eng.index(page);
      if (at !== i) { res.problems.push(`expected screen ${i + 1}, page shows ${at + 1}`); break; }
      res.screens = i + 1;
      const scan = async when => { for (const o of await overflowScan(page)) { const k = o.replace(/\[.*$/, ''); if (!seenOverflow.has(k)) { seenOverflow.add(k); res.overflow.push(`slide ${i + 1} ${when}: ${o}`); } } };
      await sleep(380); await scan('on open');
      try { await eng.act(page, i, res.problems, data); }
      catch (e) { res.problems.push(`slide ${i + 1} (${await eng.label(page, i).catch(() => '?')}): ${String(e && e.message || e).split('\n')[0].slice(0, 200)}`); }
      await sleep(120); await scan('after activity');
      if (i < res.total - 1) await eng.next(page);
    }
    res.last = res.screens === res.total && await eng.atLast(page);
    if (data && data.trial.length) res.notes.push('older page layout, data not readable: answered by trial for ' + [...new Set(data.trial)].join(', '));
  } catch (e) { res.problems.push('test aborted: ' + String(e && e.message || e).split('\n')[0].slice(0, 200)); }
  await context.close();
  return res;
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.EE_CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-dev-shm-usage', '--mute-audio'] });
  const results = new Array(files.length);
  let nextIdx = 0;
  async function worker() {
    for (;;) {
      const k = nextIdx++; if (k >= files.length) return;
      const f = files[k]; const runs = [];
      if (!fs.existsSync(f)) { results[k] = { file: f, ok: false, runs: [], missing: true }; continue; }
      for (const vp of VIEWPORTS) runs.push(await runOne(browser, f, vp));
      const ok = runs.every(r => r.last && !r.console.length && !r.pageErrors.length && !r.net.length && !r.overflow.length && !r.problems.length);
      results[k] = { file: f, ok, runs };
    }
  }
  await Promise.all(Array.from({ length: Math.min(JOBS, files.length) }, worker));
  await browser.close();
  let failed = 0;
  for (const r of results) {
    if (r.missing) { failed++; console.log(`FAIL ${r.file} — file not found`); continue; }
    const sum = r.runs.map(x => `${x.vp}: ${x.screens}/${x.total} screens, last ${x.last ? 'reached' : 'NOT reached'}, console ${x.console.length}, page errors ${x.pageErrors.length}, network ${x.net.length}, overflow ${x.overflow.length}, activities ${x.problems.length}`).join(' | ');
    const trial = r.runs.some(x => x.notes.some(n => /by trial/.test(n))) ? ' (older layout: some answers found by trial, see --verbose)' : '';
    console.log(`${r.ok ? 'OK  ' : 'FAIL'} ${path.basename(r.file)} — ${sum}${trial}`);
    if (!r.ok) failed++;
    if (!r.ok || VERBOSE) for (const x of r.runs) {
      const show = (t, a) => a.forEach(m => console.log(`       [${x.vp}] ${t}: ${m}`));
      show('console error', x.console); show('page error', x.pageErrors); show('network', x.net); show('overflow', x.overflow); show('activity', x.problems); if (VERBOSE) show('note', x.notes);
    }
  }
  console.log(`${results.length - failed} of ${results.length} files OK`);
  process.exit(failed ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
