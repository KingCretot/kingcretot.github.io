#!/usr/bin/env python3
"""Builder for Elina's Lessons 33-34 (Mimi era, end of Stage 3).
Lesson 14 template (fixed parts) + the slide skeleton used for Lessons 20-22 + per-lesson content (l33.py, l34.py).
Same approach as gen_elina/ee_l27_29/build.py. A lesson whose content sets FINAL=True (Lesson 34, the last lesson
of the course) also gets, exactly as SPEC_ELINA.md section 6 says: the Lesson 16 CSS (Lesson 14 CSS + certificate
rules), the "Course complete!" ceremony heading, and the certificate block between Mimi's bubble and the stars row.
Usage: python3 build.py l33 l34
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
# Mimi: the visible mascot words of the fixed slide skeleton, exactly as live Lessons 21-29 have them
for a, b, n in [('🦇', '🐱', 3), ('🤔 Bibi Quiz', '🤔 Mimi Quiz', 1), ('Le quiz de Bibi', 'Le quiz de Mimi', 1),
                ("Fix Bibi's mistakes", "Fix Mimi's mistakes", 1), ('Bibi Is Mixed Up!', 'Mimi Is Mixed Up!', 1), ("Bibi s'est trompée !", "Mimi s'est trompée !", 1)]:
    assert SLIDES.count(a) == n, (a, SLIDES.count(a)); SLIDES = SLIDES.replace(a, b)
# chain starters row and the French of the flash model are content in the Mimi-era lessons
a = SLIDES[SLIDES.index('  <div class="starters"><span class="starter">first'):SLIDES.index('  <div class="chainbox"')]
SLIDES = SLIDES.replace(a, '  <div class="starters">[[s8_starters]]</div>\n')
a = 'Dis vite : « [[s7_model]] »'; assert SLIDES.count(a) == 1; SLIDES = SLIDES.replace(a, 'Dis vite : « [[s7_modelfr]] »')

def once(s, a, b):
    assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)

def final_slides(slides, cert):
    """The last lesson of the course: ceremony heading as Lesson 16 had it + the certificate block (plain HTML, no script)."""
    slides = once(slides, '<span class="kicker">Ceremony · Episode [[N]] complete</span><span class="mins">1 min</span>',
                  '<span class="kicker">Ceremony · Course complete!</span><span class="mins">1 min</span>')
    slides = once(slides, '<h2 class="t">🏅 Thank You, Expert Elina!</h2><span class="fr">Merci, experte Elina !</span>',
                  '<h2 class="t">🏆 Congratulations, Expert Elina!</h2><span class="fr">Félicitations, experte Elina !</span>')
    slides = once(slides, '<span class="fr">[[s17_bibifr]]</span></p></div>\n  <div class="stats">',
                  '<span class="fr">[[s17_bibifr]]</span></p></div>\n' + cert.strip('\n') + '\n  <div class="stats">')
    return slides

def build(name):
    m = load(HERE + name + '.py', name)
    C = dict(m.C); DATA = m.DATA; FILE = C.pop('FILE'); FINAL = bool(C.pop('FINAL', False)); CERT = C.pop('CERT', '')
    C['s12_pairs'] = '\n'.join('    <div class="pair"><button class="th" data-a="%s">%s</button><button data-a="%s">%s</button></div>' % p for p in C.pop('PAIRS'))
    C['s8_starters'] = ''.join('<span class="starter">%s <span class="fr">%s</span></span>' % p for p in C.pop('STARTERS'))
    i0 = T.index('<!-- 1 MISSION -->'); i1 = T.index('\n</div>\n<div class="nav">')
    D0 = '/* ---------- lesson data ---------- */\n'; E0 = '/* ---------- helpers ---------- */'
    d0 = T.index(D0) + len(D0); d1 = T.index(E0)
    slides = final_slides(SLIDES, CERT) if FINAL else SLIDES
    assert FINAL or not CERT
    used = set()
    for k, v in C.items():
        if '[[%s]]' % k in slides: used.add(k)
        slides = slides.replace('[[%s]]' % k, str(v))
    left = re.findall(r'\[\[[^\]]*\]\]', slides); assert not left, left
    unused = set(C) - used - {'title'}; assert not unused, unused
    assert T[i1 - 11:i1] == '</section>\n'
    out = T[:i0] + slides + T[i1:d0] + DATA.strip('\n') + '\n\n' + T[d1:]
    out = re.sub(r'<title>.*?</title>', lambda _: "<title>Elina's English — Lesson %s: %s</title>" % (C['N'], C['title']), out, count=1)
    if FINAL:
        # the whole <style> block of Lesson 16 = the Lesson 14 CSS + the certificate rules (nothing else changes)
        L16 = open(REPO + 'Elina_Lesson16_YearEndCapstone.html', encoding='utf-8', newline='').read()
        css14 = out[out.index('<style>'):out.index('</style>')]; css16 = L16[L16.index('<style>'):L16.index('</style>')]
        assert css16.startswith(css14.rstrip('\n')) and '.cert{' in css16 and '@media print' not in css16
        out = out.replace(css14, css16, 1)
        assert out.count('class="cert"') == 1
    else:
        assert 'certificat' not in out.lower()
    assert '\r' not in out and 'Bibi' not in out.replace('class="bibi"', '') and '🦇' not in out, 'bat left over'
    assert 'See you next week' not in out or not FINAL
    open(REPO + FILE, 'w', encoding='utf-8', newline='').write(out)
    print('wrote', FILE, len(out))

if __name__ == '__main__':
    for n in sys.argv[1:]: build(n)
