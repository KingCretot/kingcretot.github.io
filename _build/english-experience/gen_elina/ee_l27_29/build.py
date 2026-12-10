#!/usr/bin/env python3
"""Builder for Elina's Lessons 27-29 (Mimi era).
Lesson 14 template (fixed parts) + the slide skeleton used for Lessons 20-22 + per-lesson content (l27.py, l28.py, l29.py).
Usage: python3 build.py l27 l28 l29
"""
import re, sys, json, importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
REPO = '/home/claude/kingcretot.github.io/elina/'
OLD = HERE + '../ee_l20_22/build.py'

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

old = load(OLD, 'old_build')
T = old.T
SLIDES = old.SLIDES
# Mimi: the visible mascot words of the fixed slide skeleton, exactly as live Lessons 21-22 have them
for a, b, n in [('🦇', '🐱', 3), ('🤔 Bibi Quiz', '🤔 Mimi Quiz', 1), ('Le quiz de Bibi', 'Le quiz de Mimi', 1),
                ("Fix Bibi's mistakes", "Fix Mimi's mistakes", 1), ('Bibi Is Mixed Up!', 'Mimi Is Mixed Up!', 1), ("Bibi s'est trompée !", "Mimi s'est trompée !", 1)]:
    assert SLIDES.count(a) == n, (a, SLIDES.count(a)); SLIDES = SLIDES.replace(a, b)
# chain starters row and the French of the flash model are content in the Mimi-era lessons
a = SLIDES[SLIDES.index('  <div class="starters"><span class="starter">first'):SLIDES.index('  <div class="chainbox"')]
SLIDES = SLIDES.replace(a, '  <div class="starters">[[s8_starters]]</div>\n')
a = 'Dis vite : « [[s7_model]] »'; assert SLIDES.count(a) == 1; SLIDES = SLIDES.replace(a, 'Dis vite : « [[s7_modelfr]] »')

def J(x): return json.dumps(x, ensure_ascii=False)
def rows(name, lst): return 'var %s=[\n %s\n];' % (name, ',\n '.join(J(r) for r in lst))

def build(name):
    m = load(HERE + name + '.py', name)
    C = dict(m.C); DATA = m.DATA; FILE = C.pop('FILE')
    C['s12_pairs'] = '\n'.join('    <div class="pair"><button class="th" data-a="%s">%s</button><button data-a="%s">%s</button></div>' % p for p in C.pop('PAIRS'))
    C['s8_starters'] = ''.join('<span class="starter">%s <span class="fr">%s</span></span>' % p for p in C.pop('STARTERS'))
    i0 = T.index('<!-- 1 MISSION -->'); i1 = T.index('\n</div>\n<div class="nav">')
    D0 = '/* ---------- lesson data ---------- */\n'; E0 = '/* ---------- helpers ---------- */'
    d0 = T.index(D0) + len(D0); d1 = T.index(E0)
    slides = SLIDES; used = set()
    for k, v in C.items():
        if '[[%s]]' % k in slides: used.add(k)
        slides = slides.replace('[[%s]]' % k, str(v))
    left = re.findall(r'\[\[[^\]]*\]\]', slides); assert not left, left
    unused = set(C) - used - {'title'}; assert not unused, unused
    assert T[i1 - 11:i1] == '</section>\n'
    out = T[:i0] + slides + T[i1:d0] + DATA.strip('\n') + '\n\n' + T[d1:]
    out = re.sub(r'<title>.*?</title>', lambda _: "<title>Elina's English — Lesson %s: %s</title>" % (C['N'], C['title']), out, count=1)
    assert '\r' not in out and 'Bibi' not in out.replace('class="bibi"', '') and '🦇' not in out, 'bat left over'
    open(REPO + FILE, 'w', encoding='utf-8', newline='').write(out)
    print('wrote', FILE, len(out))

if __name__ == '__main__':
    for n in sys.argv[1:]: build(n)
