#!/usr/bin/env python3
"""Builder for Elina's Lessons 23-26 (Stage 2, Mimi the cat).

Lesson 14 template (fixed head, CSS, top bar, engine, legal notice) + slides_template.html (the 17 slides
with [[keys]], Mimi version of the ee_l20_22 builder) + one Python module per lesson (l23.py ... l26.py).
The data block is written from Python structures with json.dumps, so quoting is always valid JavaScript.

Usage:  python3 build.py l23 l24 l25 l26
"""
import importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
REPO = '/home/claude/kingcretot.github.io/elina/'
T = open(REPO + 'Elina_Lesson14_Animals_Sounds.html', encoding='utf-8', newline='').read()
SLIDES = open(HERE + 'slides_template.html', encoding='utf-8').read()

def J(x): return json.dumps(x, ensure_ascii=False, separators=(',', ':'))
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))

CON = [['c_first', 'first', "d'abord"], ['c_then', 'then', 'ensuite'], ['c_next', 'next', 'après'],
       ['c_after', 'after that', 'puis'], ['c_finally', 'and finally', 'et enfin']]

FILL_JS = ("function fill(t,it){return t.replace(/\\{(\\w+)\\}/g,function(m,k){return it[k]!==undefined?it[k]:m;});}")

def data_js(L):
    o = []
    o.append('var CONFETTI=%s;' % J(L['CONFETTI']))
    o.append("var BOOK_KEY='elina_book_l%d';" % L['N'])
    o.append('var PRAISE=%s;' % J(L.get('PRAISE', 'Champion of the day! Great job, Elina!')))
    o.append('var VOICE_TOAST=%s;' % J(L['VOICE_TOAST']))
    o.append('\n/* vocabulary: %s */' % L['A_NOTE'])
    o.append('var G=%s;' % J(L['G']))
    o.append(rows('A', L['A']))
    o.append('\n/* warm-up */')
    o.append('var WST={\n %s\n};' % ',\n '.join('%s:%s' % (k, J(L['WST'][k])) for k in ('w1', 'w2', 'w3', 'w4')))
    o.append('\n/* wheel: %s */' % L['W_NOTE'])
    o.append(rows('W', L['W']))
    o.append('\n/* story */')
    o.append(rows('S', L['S']))
    o.append(rows('Q', L['Q']))
    o.append('\n/* sentence chain: %s */' % L['CHAIN_NOTE'])
    o.append(rows('CHAIN', L['CHAIN']))
    o.append('var CHAIN_UNIT=%s,CHAIN_END=%s;' % (J(L['CHAIN_UNIT']), J(L.get('CHAIN_END', '!'))))
    o.append('var CON=%s;' % J(CON))
    o.append('\n/* sorting: %s */' % L['SORT_NOTE'])
    o.append(FILL_JS)
    o.append('var SM=%s;' % J({'right': L['SORT']['right'], 'wrong': L['SORT']['wrong']}))
    o.append('var SORT={zones:%s,\n ok:function(it){return it.ok||[it.z];},\n right:function(it,ok){return fill(SM.right[it.z]||SM.right._,it);},\n wrong:function(it,z){return fill(SM.wrong[it.z]||SM.wrong._,it);},\n doneMsg:%s};'
             % (J(L['SORT']['zones']), J(L['SORT']['doneMsg'])))
    o.append('\n/* critical thinking: intruder + one order */')
    o.append(rows('FIX', L['FIX']))
    o.append('\n/* true or silly: every TRUE sentence is a real fact */')
    o.append(rows('TS', L['TS']))
    o.append('\n/* sound spot: %s */' % L['SND_NOTE'])
    o.append('var SND=%s;' % J(L['SND']))
    o.append('var TWISTER=%s;' % J(L['TWISTER']))
    o.append('\n/* would you rather */')
    o.append(rows('WY', L['WY']))
    o.append('\n/* big talk: %s */' % L['SB_NOTE'])
    o.append(rows('SB', L['SB']))
    o.append('\n/* My English Book: %s */' % L['BOOK_NOTE'])
    o.append(rows('BOOK', L['BOOK']))
    js = '\n'.join(o)
    assert '</script' not in js.lower()
    return js

def check(L):
    """Content checks the validator does not do: emoji clashes, fixed counts, answer keys."""
    A = L['A']
    es = [a['e'] for a in A]
    assert len(set(es)) == len(es), 'two cards share a picture: %s' % [e for e in es if es.count(e) > 1]
    assert len(set(a['w'] for a in A)) == len(A), 'two cards share a label'
    assert len(set(a['s'] for a in A)) == len(A), 'two cards share a sentence'
    zids = [z['id'] for z in L['SORT']['zones']]
    assert set(a['z'] for a in A) == set(zids) == set(g['z'] for g in L['G']), 'groups / boxes / cards do not line up'
    for a in A:
        for f in ('k', 'e', 'w', 'fr', 's', 'sfr', 'z'): assert a.get(f), (a, f)
    assert len(L['W']) == 6 and all(len(r) == 5 for r in L['W'])
    assert len(L['S']) == 5 and all(len(r) == 6 for r in L['S'])
    assert len(L['Q']) == 4
    for q in L['Q'][:3]: assert sum(o[2] for o in q[3]) == 1, q[1]
    assert all(o[2] == 1 for o in L['Q'][3][3])
    for q in L['Q']:
        assert all(len(o) == 5 for o in q[3]) and len(set(o[0] for o in q[3])) == len(q[3])
    assert len(L['FIX']) == 2
    for r in L['FIX']:
        ks = [c['k'] for c in r['cards']]
        assert len(ks) == 5 and r['intruder'] in ks and sorted(r['order']) == sorted(k for k in ks if k != r['intruder'])
        assert r['nextBtn'] == L['FIX'][0]['nextBtn'] and r['back'] == L['FIX'][0]['back']
        assert len(set(c['e'] for c in r['cards'])) == 5
    assert L['C']['s10_next'] == L['FIX'][0]['nextBtn']
    ts = L['TS']
    assert 11 <= len(ts) <= 13 and all(len(r) == 9 for r in ts)
    n_true = sum(1 for r in ts if r[6]); assert abs(2 * n_true - len(ts)) <= 1, n_true
    assert len(set((r[1], r[4]) for r in ts)) == len(ts)
    assert len(L['SND']) == 8 and len(L['PAIRS']) == 4
    for p in L['PAIRS']: assert L['SND'][p[0]] == p[1] and L['SND'][p[2]] == p[3]
    assert 5 <= len(L['WY']) <= 6
    assert len(L['SB']) == 4 and len(L['BOOK']) == 3
    for m in L['CHAIN']: assert len(m['pool']) >= 5
    for k in ('w2', 'w3', 'w4'):
        q = re.sub(r'^\S+\s', '', L['C'][k])          # the card text minus its emoji = what the voice reads
        assert q == L['WST'][k][0], (q, L['WST'][k][0])
    txt = J(L) 
    for bad in ('Bibi', '🦇', 'chatte', 'session', 'Session', 'Easter', 'Pâques'):
        assert bad not in txt, bad

def build(name):
    spec = importlib.util.spec_from_file_location(name, HERE + name + '.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    L = m.L
    check(L)
    C = dict(L['C']); C['N'] = str(L['N']); C['topic'] = L['title']
    C['s12_pairs'] = '\n'.join('    <div class="pair"><button class="th" data-a="%s">%s</button><button data-a="%s">%s</button></div>' % tuple(p) for p in L['PAIRS'])
    i0 = T.index('<!-- 1 MISSION -->'); i1 = T.index('\n</div>\n<div class="nav">')
    D0 = '/* ---------- lesson data ---------- */\n'; E0 = '/* ---------- helpers ---------- */'
    d0 = T.index(D0) + len(D0); d1 = T.index(E0)
    slides = SLIDES; used = set()
    for k, v in C.items():
        if '[[%s]]' % k in slides: used.add(k)
        slides = slides.replace('[[%s]]' % k, v)
    left = re.findall(r'\[\[[^\]]*\]\]', slides); assert not left, left
    unused = set(C) - used; assert not unused, unused
    assert T[i1 - 11:i1] == '</section>\n'
    out = T[:i0] + slides + T[i1:d0] + data_js(L).strip('\n') + '\n\n' + T[d1:]
    out = re.sub(r'<title>.*?</title>', lambda _: "<title>Elina's English — Lesson %d: %s</title>" % (L['N'], L['title'].replace('&', '&amp;')), out, count=1)
    assert '\r' not in out
    open(REPO + L['FILE'], 'w', encoding='utf-8', newline='').write(out)
    print('wrote', L['FILE'], len(out))

if __name__ == '__main__':
    for n in sys.argv[1:]: build(n)
