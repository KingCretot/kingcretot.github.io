#!/usr/bin/env python3
"""
ee_validate.py — quick static checker for an English Experience lesson file.

    python3 ee_validate.py [--final] [--repo DIR] [--student NAME] [--quiet] lesson.html [...]

What it checks (per file):
  1. Fixed blocks are present and byte-identical to that student's template
     (CSS, engine JavaScript, page shell, protection notice).
  2. <meta name="robots" content="noindex, nofollow"> is present.
  3. The KingCretot protection notice (#kce-legal) is present.
  4. The word "session" does not appear in the lesson's own text.
  5. No British spellings from the short list, in the English text.
  6. Nothing the student must type (no <input>, <textarea>, contenteditable, prompt()).
  7. No audio files (<audio>, new Audio(), .mp3 …).
  8. Every activity data block is well formed (fields, counts, answer indexes, keys).
  9. The completion certificate is present with --final and absent without it.
 10. No other student's name in the lesson's own text.

Templates (read from the repo, default /home/claude/kingcretot.github.io, or --repo / $EE_REPO):
  Bérénice  berenice/Berenice_Lesson16_LookingBackMovingForward.html
  Camille   camille/Camille_Lesson17_FeelingsAndEmotions.html
  Hugo      hugo/Hugo_Lesson17_WhoDoIWantToBecome.html
  Elina     elina/Elina_Lesson14_Animals_Sounds.html  (CSS of Lesson 16 also accepted; it is the
            same CSS plus the certificate rules)

Elina's Lessons 15 and 16 were hand-built variants with data and engine mixed together.
They are checked in "legacy" mode (shared engine lines only) and say so. A new Elina lesson
(number 17 or higher) must follow the Lesson 14 layout exactly; legacy layout is an error there.

With --final on a Bérénice / Camille / Hugo lesson the CSS and engine may contain EXTRA lines
(the certificate does not exist in that engine yet and has to be added), but every template
line must still be there, in order.

Exit code 0 when every file passes, 1 otherwise. Elina data checks need `node` on the PATH.
"""
import argparse, json, os, re, subprocess, sys, hashlib

REPO_DEFAULT = os.environ.get('EE_REPO', '/home/claude/kingcretot.github.io')
TEMPLATES = {
    'berenice': 'berenice/Berenice_Lesson16_LookingBackMovingForward.html',
    'camille': 'camille/Camille_Lesson17_FeelingsAndEmotions.html',
    'hugo': 'hugo/Hugo_Lesson17_WhoDoIWantToBecome.html',
    'elina': 'elina/Elina_Lesson14_Animals_Sounds.html',
}
ELINA_ALT_ENGINE = 'elina/Elina_Lesson13_HolidayTraditions.html'     # same engine as Lesson 12; accepted too
ELINA_FINAL_CSS = 'elina/Elina_Lesson16_YearEndCapstone.html'        # Lesson 14 CSS + certificate rules
ELINA_LEGACY = ['elina/Elina_Lesson12_WinterWonderland.html', 'elina/Elina_Lesson14_Animals_Sounds.html',
                'elina/Elina_Lesson15_CountingTo50.html', 'elina/Elina_Lesson16_YearEndCapstone.html']
SEQUENCE = {
    'berenice': ['intro', 'chat', 'vocab', 'wheel', 'sort', 'builder', 'mcq', 'tot', 'tos', 'plan', 'ttl', 'talk', 'victory'],
    'hugo':     ['intro', 'chat', 'vocab', 'wheel', 'sort', 'builder', 'mcq', 'tot', 'tos', 'plan', 'ttl', 'talk', 'victory'],
    'camille':  ['intro', 'chat', 'vocab', 'wheel', 'builder', 'mcq', 'memory', 'tot', 'tos', 'plan', 'talk', 'victory'],
}
MINUTES = {'berenice': (45, 49), 'camille': (44, 48), 'hugo': (49, 53), 'elina': (43, 47)}
STUDENT_FIELD = {'berenice': 'Bérénice', 'camille': 'Camille Carreau', 'hugo': 'Hugo Carreau'}
FIRST = {'berenice': 'Bérénice', 'camille': 'Camille', 'hugo': 'Hugo', 'elina': 'Elina'}
OTHER_NAMES = {'elina': r'Elina', 'berenice': r'B[ée]r[ée]nice', 'camille': r'Camille', 'hugo': r'Hugo'}
BRITISH = re.compile(r'\b(colour\w*|favourite\w*|centre[sd]?|organis\w*|travell\w*|grey\w*|programme[sd]?|practis\w*)\b', re.I)
SESSION = re.compile(r'\bsessions?\b', re.I)
FRENCH_HINT = re.compile(r"[éèêëàâîïôöùûüçœ«»]|\b(le|la|les|un|une|des|du|de|est|et|je|tu|il|elle|on|nous|vous|ils|elles|dans|pour|avec|sur|pas|que|qui|au|aux|ce|ça|mon|ma|mes|ton|ta|tes|son|sa|ses|c'est|j'ai|d'un|d'une|l'[a-z]+)\b", re.I)
TYPING = re.compile(r'<input\b|<textarea\b|contenteditable|\bprompt\s*\(', re.I)
AUDIOFILE = re.compile(r'<audio\b|new\s+Audio\s*\(|\.(mp3|wav|ogg|m4a|aac)\b', re.I)
CERT = re.compile(r'class=\\?["\']cert\b|certificat', re.I)
NOINDEX = re.compile(r'<meta\s+name="robots"\s+content="noindex,\s*nofollow"\s*/?>', re.I)
HOLIDAY = re.compile(r'merry christmas|happy new year|happy holidays|happy easter|joyeux no[eë]l|bonne année|joyeuses (fêtes|pâques)|bonnes vacances', re.I)


class Report:
    def __init__(self, path): self.path, self.errors, self.warns, self.notes = path, [], [], []
    def err(self, m): self.errors.append(m)
    def warn(self, m): self.warns.append(m)
    def note(self, m): self.notes.append(m)


def read(p):
    with open(p, encoding='utf-8', newline='') as f: return f.read()

def between(s, a, b, start=0):
    i = s.find(a, start)
    if i < 0: return None
    j = s.find(b, i + len(a))
    return None if j < 0 else s[i + len(a):j]

def css_of(s): return between(s, '<style>', '</style>')
def legal_of(s):
    i = s.find('<div id="kce-legal"')
    if i < 0: return None
    j = s.find('</script>', i)
    return None if j < 0 else s[i:j + 9]
def head_fixed(s):
    """Everything before <style>, with the <title> text blanked (the title is content)."""
    i = s.find('<style>')
    return None if i < 0 else re.sub(r'<title>.*?</title>', '<title></title>', s[:i], flags=re.S)
def first_diff(a, b):
    la, lb = a.split('\n'), b.split('\n')
    for k, (x, y) in enumerate(zip(la, lb)):
        if x != y: return 'first difference at line %d of the block: "%s" (template: "%s")' % (k + 1, x.strip()[:70], y.strip()[:70])
    return 'block has %d lines, template has %d' % (len(la), len(lb))
def is_superset(block, tmpl):
    """True when every template line is in block, in order (extra lines allowed)."""
    it = iter(block.split('\n'))
    return all(any(l == t for l in it) for t in tmpl.split('\n'))
def student_of(path, forced=None):
    if forced: return forced
    b = os.path.basename(path).lower()
    for s in TEMPLATES:
        if b.startswith(s + '_'): return s
    d = os.path.basename(os.path.dirname(os.path.abspath(path))).lower()
    return d if d in TEMPLATES else None
def lesson_no(path):
    m = re.search(r'_Lesson(\d+)_', os.path.basename(path))
    return int(m.group(1)) if m else None
def strs(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for v in x: yield from strs(v)
    elif isinstance(x, dict):
        for v in x.values(): yield from strs(v)
def nonempty(v): return isinstance(v, str) and v.strip() != ''


# ---------------------------------------------------------------- common text checks
def text_checks(rep, student, english_parts, all_parts, whole):
    for label, t in all_parts:
        for m in SESSION.finditer(t): rep.err('the word "session" in %s: …%s…' % (label, t[max(0, m.start() - 30):m.end() + 30].replace('\n', ' ')))
        for other, pat in OTHER_NAMES.items():
            if other != student:
                for m in re.finditer(r'\b' + pat + r'\b', t): rep.err('another student is named in %s: …%s…' % (label, t[max(0, m.start() - 30):m.end() + 30].replace('\n', ' ')))
    for label, t in english_parts:
        for m in BRITISH.finditer(t): rep.err('British spelling "%s" in %s: …%s…' % (m.group(0), label, t[max(0, m.start() - 30):m.end() + 30].replace('\n', ' ')))
    for m in TYPING.finditer(whole): rep.err('something the student would have to type: %s' % whole[m.start():m.start() + 60].replace('\n', ' '))
    for m in AUDIOFILE.finditer(whole): rep.err('audio file or audio element: …%s…' % whole[max(0, m.start() - 30):m.end() + 10].replace('\n', ' '))
    if not NOINDEX.search(whole[:whole.find('</head>') if '</head>' in whole else 2000]): rep.err('noindex meta tag missing from <head>')
    if '<div id="kce-legal"' not in whole: rep.err('protection notice (#kce-legal) missing')

def cert_check(rep, content, final):
    has = bool(CERT.search(content))
    if final and not has: rep.err('--final: no completion certificate found (expected class="cert" markup / the word "Certificate")')
    if not final and has: rep.err('completion certificate found, but this is not the final lesson (run with --final if it is)')


# ---------------------------------------------------------------- Bérénice / Camille / Hugo
L_RE = re.compile(r'<script>\nconst L = (\{[^\n]*\});\n')

def need(rep, where, d, fields, kind=str):
    ok = True
    for f in fields:
        if f not in d: rep.err('%s: field "%s" is missing' % (where, f)); ok = False
        elif kind is str and not nonempty(d[f]): rep.err('%s: field "%s" is empty' % (where, f)); ok = False
    return ok

def pair_list(rep, where, v, n=2, min_len=1):
    if not isinstance(v, list) or len(v) < min_len: rep.err('%s: expected a list of at least %d entries' % (where, min_len)); return False
    ok = True
    for k, p in enumerate(v):
        if not (isinstance(p, list) and len(p) == n and all(nonempty(x) for x in p)): rep.err('%s[%d]: expected %d non-empty strings' % (where, k, n)); ok = False
    return ok

def check_L(rep, student, path, s, tmpl, final):
    m = L_RE.search(s)
    if not m: rep.err('lesson data line "const L = {...};" not found right after <script>'); return
    tm = L_RE.search(tmpl)
    # ---- fixed blocks
    blocks = [('CSS', css_of(s), css_of(tmpl)),
              ('engine JavaScript', s[m.end():s.find('</script>', m.end())], tmpl[tm.end():tmpl.find('</script>', tm.end())]),
              ('head (meta, fonts)', head_fixed(s), head_fixed(tmpl)),
              ('page shell (masthead, HUD, nav, footer)', between(s, '</style>', '<script>\nconst L = '), between(tmpl, '</style>', '<script>\nconst L = ')),
              ('protection notice', legal_of(s), legal_of(tmpl)),
              ('end of file', s[s.find('</script>', m.end()):][:40] + s[-20:], tmpl[tmpl.find('</script>', tm.end()):][:40] + tmpl[-20:])]
    for name, a, b in blocks:
        if a is None: rep.err('fixed block missing: %s' % name)
        elif a != b:
            if final and name in ('CSS', 'engine JavaScript') and is_superset(a, b): rep.note('%s has extra lines on top of the template (allowed with --final for the certificate): +%d lines' % (name, len(a.split('\n')) - len(b.split('\n'))))
            else: rep.err('%s is not byte-identical to the template; %s' % (name, first_diff(a, b)))
    # ---- data
    try: L = json.loads(m.group(1))
    except Exception as e: rep.err('lesson data is not valid JSON: %s' % e); return
    n = lesson_no(path)
    first = FIRST[student]
    if L.get('student') != STUDENT_FIELD[student]: rep.err('L.student should be "%s", found "%s"' % (STUDENT_FIELD[student], L.get('student')))
    if n is not None:
        if L.get('brand') != '%s • Lesson %d' % (first, n): rep.err('L.brand should be "%s • Lesson %d", found "%s"' % (first, n, L.get('brand')))
        if not str(L.get('lesson', '')).startswith('Lesson %d — ' % n): rep.err('L.lesson should start with "Lesson %d — ", found "%s"' % (n, L.get('lesson')))
    else: rep.warn('file name does not follow %s_Lesson<N>_<Name>.html' % first.replace('é', 'e'))
    t = re.search(r'<title>(.*?)</title>', s, re.S)
    want_title = '%s • %s' % (first, L.get('lesson', ''))
    import html as _h
    if not t or _h.unescape(t.group(1)) != want_title: rep.err('<title> should be "%s", found "%s"' % (want_title, t.group(1) if t else None))
    extra_keys = set(L) - {'brand', 'student', 'lesson', 'slides'}
    if extra_keys: rep.warn('unexpected top-level keys in L: %s' % sorted(extra_keys))
    slides = L.get('slides')
    if not isinstance(slides, list): rep.err('L.slides is missing'); return
    seq = [x.get('type') for x in slides]
    want = SEQUENCE[student]
    if final and seq != want and [x for x in seq if x != 'certificate'] == want: rep.note('slide sequence has an added "certificate" slide')
    elif seq != want: rep.err('slide sequence is %s; this student\'s lessons use %s' % (seq, want))
    total = 0
    for i, x in enumerate(slides):
        ty = x.get('type'); w = 'slide %d (%s)' % (i + 1, ty)
        need(rep, w, x, ['title', 'tutor'])
        if ty != 'certificate': need(rep, w, x, ['sub', 'subFr'])
        if not isinstance(x.get('min'), int) or x['min'] < 1: rep.err('%s: "min" must be a whole number of minutes' % w)
        else: total += x['min']
        if ty == 'intro':
            need(rep, w, x, ['emojis', 'goal', 'goalFr'])
            if pair_list(rep, w + '.how', x.get('how'), 2, 3) and len(x['how']) != 3: rep.warn('%s: existing lessons have exactly 3 "how" lines' % w)
            if not x.get('goal', '').startswith('I can '): rep.warn('%s: goal usually starts with "I can …"' % w)
        elif ty == 'chat':
            it = x.get('items', [])
            if len(it) != 4: rep.warn('%s: existing lessons have 4 warm-up questions, found %d' % (w, len(it)))
            for k, q in enumerate(it):
                if need(rep, '%s item %d' % (w, k + 1), q, ['q', 'fr']): pair_list(rep, '%s item %d starters' % (w, k + 1), q.get('starters'), 2, 2)
        elif ty == 'vocab':
            it = x.get('items', [])
            if len(it) != 12: rep.warn('%s: existing lessons have 12 words, found %d' % (w, len(it)))
            for k, q in enumerate(it): need(rep, '%s item %d' % (w, k + 1), q, ['e', 'w', 'ex', 'fr'])
            ws = [q.get('w') for q in it]
            if len(set(ws)) != len(ws): rep.err('%s: the same word appears twice' % w)
        elif ty == 'wheel':
            need(rep, w, x, ['hub'])
            it = x.get('items', [])
            if len(it) != 12: rep.warn('%s: existing wheels have 12 questions, found %d' % (w, len(it)))
            if len(it) < 2: rep.err('%s: a wheel needs at least 2 questions' % w)
            for k, q in enumerate(it): need(rep, '%s item %d' % (w, k + 1), q, ['e', 'q', 'st', 'fr'])
            qs = [q.get('q') for q in it]
            if len(set(qs)) != len(qs): rep.err('%s: the same question appears twice' % w)
        elif ty == 'sort':
            need(rep, w, x, ['how', 'howFr', 'hint', 'hintFr', 'doneMsg', 'doneMsgFr'])
            bk = x.get('buckets', [])
            if not 2 <= len(bk) <= 3: rep.err('%s: 2 or 3 buckets expected, found %d' % (w, len(bk)))
            for k, b in enumerate(bk):
                need(rep, '%s bucket %d' % (w, k + 1), b, ['name', 'rule', 'fr', 'ex', 'c'])
                if not re.fullmatch(r'#[0-9a-fA-F]{6}', str(b.get('c', ''))): rep.err('%s bucket %d: "c" must be a color like #0F8B8D' % (w, k + 1))
            it = x.get('items', []); used = set()
            if not 8 <= len(it) <= 12: rep.warn('%s: existing lessons sort 9–12 sentences, found %d' % (w, len(it)))
            for k, q in enumerate(it):
                need(rep, '%s item %d' % (w, k + 1), q, ['s', 'why', 'whyFr'])
                if not nonempty(q.get('fr')): rep.warn('%s item %d: no French line ("fr" is empty); the newest lessons give the French with the same blank' % (w, k + 1))
                if not (isinstance(q.get('b'), int) and not isinstance(q.get('b'), bool) and 0 <= q['b'] < len(bk)): rep.err('%s item %d: "b" must be the index of exactly one bucket (0–%d)' % (w, k + 1, len(bk) - 1))
                else: used.add(q['b'])
            if len(used) != len(bk): rep.err('%s: a bucket has no sentence that belongs to it' % w)
            ss = [norm(q.get('s', '')) for q in it]
            if len(set(ss)) != len(ss): rep.err('%s: the same sentence appears twice (the engine and the test tell items apart by their text)' % w)
        elif ty == 'builder':
            rd = x.get('rounds', [])
            if len(rd) != 6: rep.warn('%s: existing lessons have 6 sentences, found %d' % (w, len(rd)))
            for k, r in enumerate(rd):
                ww = '%s round %d' % (w, k + 1)
                if not need(rep, ww, r, ['e', 'p', 'fr', 'a', 'afr']): continue
                a = r['a']
                if a != a.strip() or '  ' in a or '\n' in a or '\t' in a: rep.err('%s: answer has a double space or a space at an end (it would make an empty tile)' % ww)
                toks = a.split(' ')
                if len(toks) < 4: rep.err('%s: answer has fewer than 4 words' % ww)
                if len(toks) > 12: rep.warn('%s: %d tiles; existing lessons stay at 12 or fewer' % (ww, len(toks)))
                if not re.search(r'[.!?]$', a): rep.warn('%s: answer does not end with . ! or ?' % ww)
                movable = [t for t in toks if re.sub(r'[^\w]', '', t).lower() in ('usually', 'sometimes', 'often', 'always', 'never', 'really', 'also', 'probably', 'today', 'tomorrow', 'yesterday', 'now', 'then', 'too')]
                if movable: rep.warn('%s: contains %s — check that only ONE word order is correct English' % (ww, ', '.join(sorted(set(movable)))))
        elif ty == 'mcq':
            it = x.get('items', [])
            if not 6 <= len(it) <= 7: rep.warn('%s: existing lessons have 6–7 questions, found %d' % (w, len(it)))
            for k, q in enumerate(it):
                ww = '%s question %d' % (w, k + 1)
                need(rep, ww, q, ['q', 'why', 'fr', 'whyFr'])
                o = q.get('o')
                if not (isinstance(o, list) and len(o) >= 2 and all(nonempty(v) for v in o)): rep.err('%s: "o" must be a list of answers' % ww); continue
                if len(o) != 3: rep.warn('%s: existing questions have 3 answers, found %d' % (ww, len(o)))
                if len(set(o)) != len(o): rep.err('%s: two answers are identical' % ww)
                c = q.get('c')
                if not (isinstance(c, int) and not isinstance(c, bool) and 0 <= c < len(o)): rep.err('%s: "c" must be the index of the one correct answer (0–%d)' % (ww, len(o) - 1)); continue
                if not (isinstance(q.get('ofr'), list) and len(q['ofr']) == len(o)): rep.err('%s: "ofr" must have one entry per answer (use "" when the French would give the answer away)' % ww)
                no = q.get('no', {})
                if not isinstance(no, dict): rep.err('%s: "no" must be an object keyed by wrong-answer index' % ww)
                else:
                    for kk in no:
                        if not (kk.isdigit() and int(kk) < len(o)) or int(kk) == c: rep.err('%s: "no" has key %s, which is not a wrong-answer index' % (ww, kk))
                    for wi in range(len(o)):
                        if wi != c and str(wi) not in no: rep.warn('%s: wrong answer %d has no explanation in "no"' % (ww, wi))
        elif ty == 'memory':
            pr = x.get('pairs', [])
            if len(pr) != 6: rep.warn('%s: existing lessons have 6 pairs, found %d' % (w, len(pr)))
            if pair_list(rep, w + '.pairs', pr, 2, 2):
                if len(set(p[0] for p in pr)) != len(pr) or len(set(p[1] for p in pr)) != len(pr) or set(p[0] for p in pr) & set(p[1] for p in pr): rep.err('%s: every emoji and every word must be different, or two cards look the same' % w)
        elif ty == 'tot':
            need(rep, w, x, ['frame', 'frameFr'])
            it = x.get('items', [])
            if len(it) != 6: rep.warn('%s: existing lessons have 6 rounds, found %d' % (w, len(it)))
            for k, q in enumerate(it):
                for side in ('a', 'b'):
                    v = q.get(side)
                    if not (isinstance(v, list) and len(v) == 3 and all(nonempty(z) for z in v)): rep.err('%s round %d: "%s" must be [emoji, English, French]' % (w, k + 1, side))
        elif ty == 'tos':
            need(rep, w, x, ['done', 'doneFr'])
            it = x.get('items', [])
            if not 6 <= len(it) <= 8: rep.warn('%s: existing lessons have 6–8 cards, found %d' % (w, len(it)))
            for k, q in enumerate(it):
                need(rep, '%s card %d' % (w, k + 1), q, ['e', 's', 'fr', 'why', 'whyFr'])
                if not isinstance(q.get('t'), bool): rep.err('%s card %d: "t" must be true or false' % (w, k + 1))
            ts = [q.get('t') for q in it]
            if True not in ts or False not in ts: rep.err('%s: needs both true and silly cards' % w)
        elif ty == 'plan':
            pt = x.get('parts', [])
            if len(pt) != 4: rep.warn('%s: existing lessons have 4 parts, found %d' % (w, len(pt)))
            for k, p in enumerate(pt):
                need(rep, '%s part %d' % (w, k + 1), p, ['icon', 'label', 'fr', 'conn', 'connFr'])
                if pair_list(rep, '%s part %d opts' % (w, k + 1), p.get('opts'), 3, 2) and len(p['opts']) != 4: rep.warn('%s part %d: existing lessons give 4 choices' % (w, k + 1))
        elif ty == 'ttl':
            need(rep, w, x, ['turn', 'turnFr'])
            ex = x.get('example', {})
            if need(rep, w + ' example', ex, ['who', 'why', 'whyFr']):
                ln, lf = ex.get('lines'), ex.get('linesFr')
                if not (isinstance(ln, list) and len(ln) == 3 and isinstance(lf, list) and len(lf) == 3 and all(nonempty(v) for v in ln + lf)): rep.err('%s example: "lines" and "linesFr" must each hold 3 sentences' % w)
                if not (isinstance(ex.get('lie'), int) and not isinstance(ex.get('lie'), bool) and 0 <= ex['lie'] <= 2): rep.err('%s example: "lie" must be 0, 1 or 2' % w)
        elif ty == 'talk':
            if pair_list(rep, w + '.items', x.get('items'), 2, 3) and len(x['items']) != 6: rep.warn('%s: existing lessons have 6 checklist lines' % w)
        elif ty == 'victory':
            need(rep, w, x, ['msg', 'msgFr'])
            tr = x.get('tiers', [])
            if not (isinstance(tr, list) and len(tr) >= 2 and all(isinstance(z, list) and len(z) == 3 and isinstance(z[0], int) for z in tr) and tr[0][0] == 0 and [z[0] for z in tr] == sorted(z[0] for z in tr)): rep.err('%s: "tiers" must be [[0, emoji, name], …] with rising star counts' % w)
            if HOLIDAY.search(x.get('msg', '') + ' ' + x.get('msgFr', '')): rep.err('%s: holiday wording in the goodbye line' % w)
        elif ty == 'certificate': pass
        else: rep.err('%s: unknown slide type (the engine has no builder for it)' % w)
        if ty == 'intro' and HOLIDAY.search(x.get('sub', '') + ' ' + x.get('subFr', '')): rep.err('%s: holiday wording in the hello text' % w)
    lo, hi = MINUTES[student]
    if not lo <= total <= hi: rep.warn('slide minutes add up to %d; this student\'s existing lessons add up to %d–%d' % (total, lo, hi))
    else: rep.note('slide minutes add up to %d' % total)
    # ---- text checks on the lesson's own text
    eng, allp = [], []
    FR_KEY = re.compile(r'(^fr$|Fr$|^afr$|^ofr$)')
    def walk(x, label, key=None):
        if isinstance(x, dict):
            for k, v in x.items():
                if FR_KEY.search(k): allp.extend((label + '.' + k, z) for z in strs(v))
                else: walk(v, label + '.' + k, k)
        elif isinstance(x, list):
            pairish = key in ('starters', 'how', 'opts', 'a', 'b') or (key == 'items' and label.startswith('talk'))
            for i, v in enumerate(x):
                if pairish and isinstance(v, list) and all(isinstance(z, str) for z in v):
                    for j, z in enumerate(v): (allp if j == len(v) - 1 else eng).append((label, z))
                elif key in ('a', 'b') and isinstance(v, str): (allp if i == 2 else eng).append((label, v))
                else: walk(v, label, key)
        elif isinstance(x, str): eng.append((label, x))
    for i, x in enumerate(slides): walk(x, '%s(slide %d)' % (x.get('type'), i + 1))
    walk({k: v for k, v in L.items() if k != 'slides'}, 'L')
    eng.append(('<title>', t.group(1) if t else ''))
    text_checks(rep, student, eng, eng + allp, s)
    cert_check(rep, m.group(1) + (s[m.end():] if final else ''), final)

def norm(t): return re.sub(r'\s+', ' ', str(t)).strip()


# ---------------------------------------------------------------- Elina
NODE_DUMP = r"""
const fs=require('fs'),vm=require('vm');const html=fs.readFileSync(process.argv[1],'utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).filter(s=>/storyQuiz|var Q=|var FIX=/.test(s));
const t=function(){};const stub=new Proxy(t,{get(t,k){if(k===Symbol.toPrimitive)return()=>'';if(k==='length')return 0;if(k===Symbol.iterator)return function*(){};if(k==='then'||k==='toJSON')return undefined;return stub;},set(){return true;},apply(){return stub;},construct(){return stub;},has(){return true;}});
const ctx={document:stub,window:stub,navigator:stub,location:stub,speechSynthesis:stub,SpeechSynthesisUtterance:stub,Audio:stub,localStorage:{getItem:()=>null,setItem(){}},setTimeout:()=>0,setInterval:()=>0,clearTimeout(){},clearInterval(){},console:{log(){},warn(){},error(){}}};
vm.createContext(ctx);const errors=[];
for(let src of scripts){src=src.replace(/^\s*\(function\s*\(\)\s*\{/,'').replace(/\}\)\(\);?\s*$/,'');try{vm.runInContext(src,ctx,{timeout:5000});}catch(e){errors.push(String(e&&e.message||e));}}
const out={errors};
for(const k of ['W','WST','S','Q','FIX','TS','F','WY','SND','SPW','TWISTER','CON','BOOK_KEY','KEY','PRAISE','CONFETTI','VOICE_TOAST','G']){try{if(ctx[k]!==undefined)out[k]=JSON.parse(JSON.stringify(ctx[k]));}catch(e){}}
try{out.TEXT=Object.keys(ctx.TEXT||{});}catch(e){}
try{if(Array.isArray(ctx.A))out.A=ctx.A.map(a=>({k:a.k,e:a.e,w:a.w,fr:a.fr,s:a.s,sfr:a.sfr,z:a.z,ok:(ctx.SORT&&typeof ctx.SORT.ok==='function')?ctx.SORT.ok(a):null}));}catch(e){out.errors.push('A: '+e.message);}
try{if(ctx.SORT)out.SORT={zones:JSON.parse(JSON.stringify(ctx.SORT.zones)),doneMsg:ctx.SORT.doneMsg,fns:['ok','right','wrong'].filter(f=>typeof ctx.SORT[f]==='function')};}catch(e){}
try{if(Array.isArray(ctx.SC))out.SC=JSON.parse(JSON.stringify(ctx.SC));}catch(e){}
try{if(Array.isArray(ctx.CHAIN))out.CHAIN=ctx.CHAIN.map(m=>({id:m.id,em:m.em,name:m.name,namefr:m.namefr,frame:m.frame,fr:m.fr,pool:(m.pool||[]).map(p=>({k:p.k,e:p.e,w:p.w,fr:p.fr,c:p.c}))}));}catch(e){}
try{if(Array.isArray(ctx.SB))out.SB=JSON.parse(JSON.stringify(ctx.SB));}catch(e){}
try{if(Array.isArray(ctx.BOOK))out.BOOK=JSON.parse(JSON.stringify(ctx.BOOK));}catch(e){}
process.stdout.write(JSON.stringify(out));
"""

def elina_data(path):
    try:
        r = subprocess.run(['node', '-e', NODE_DUMP, path], capture_output=True, text=True, timeout=60)
        return json.loads(r.stdout) if r.returncode == 0 and r.stdout else {'errors': ['node failed: ' + (r.stderr or '').strip()[:200]]}
    except FileNotFoundError: return {'errors': ['node is not installed, data blocks were not checked']}
    except Exception as e: return {'errors': ['could not read the data blocks: %s' % e]}

def elina_script(s):
    for m in re.finditer(r'<script>(.*?)</script>', s, re.S):
        if 'storyQuiz' in m.group(1): return m.group(1)
    return None

def strip_fr_html(h):
    prev = None
    while prev != h:
        prev = h
        h = re.sub(r'<(span|div|p|i|b)\b[^>]*class="[^"]*\bfr\b[^"]*"[^>]*>(?:(?!<\1\b).)*?</\1>', ' ', h, flags=re.S)
    return h

def check_elina(rep, path, s, repo, final):
    tmpl = read(os.path.join(repo, TEMPLATES['elina']))
    n = lesson_no(path)
    js = elina_script(s)
    if js is None: rep.err('lesson script not found'); return
    tjs = elina_script(tmpl)
    # ---- CSS
    css = css_of(s); ok_css = {css_of(tmpl): 'Lesson 14', css_of(read(os.path.join(repo, ELINA_FINAL_CSS))): 'Lesson 16'}
    if css is None: rep.err('fixed block missing: CSS')
    elif css not in ok_css: rep.err('CSS is not byte-identical to the Lesson 14 CSS (or the Lesson 16 CSS, which adds the certificate rules); ' + first_diff(css, css_of(tmpl)))
    elif final and '.cert{' not in css: rep.err('--final: use the Lesson 16 CSS; the Lesson 14 CSS has no certificate rules')
    else: rep.note('CSS matches %s' % ok_css[css])
    # ---- head, HUD, nav, protection notice
    for name, a, b in [('head (meta, fonts)', head_fixed(s), head_fixed(tmpl)),
                       ('top bar (HUD)', between(s, '<div id="app">', '<!-- 1'), between(tmpl, '<div id="app">', '<!-- 1')),
                       ('nav / toast / confetti', between(s, '</section>\n\n</div>\n', '<script>'), between(tmpl, '</section>\n\n</div>\n', '<script>')),
                       ('protection notice', legal_of(s), legal_of(tmpl))]:
        if a is None: rep.err('fixed block missing or moved: %s' % name)
        elif a != b: rep.err('%s is not byte-identical to the template; %s' % (name, first_diff(a, b)))
    # ---- engine
    D0, E0 = '/* ---------- lesson data ---------- */', '/* ---------- helpers ---------- */'
    legacy = not (D0 in js and E0 in js and js.find(D0) < js.find(E0))
    if not legacy:
        eng, aud = js[js.find(E0):], js[:js.find(D0)]
        alt = elina_script(read(os.path.join(repo, ELINA_ALT_ENGINE)))
        if eng == tjs[tjs.find(E0):]: rep.note('engine matches Lesson 14')
        elif eng == alt[alt.find(E0):]: rep.note('engine matches Lessons 12–13')
        else: rep.err('engine JavaScript (from "%s" to the end) is not byte-identical to the template; %s' % (E0, first_diff(eng, tjs[tjs.find(E0):])))
        if aud != tjs[:tjs.find(D0)]: rep.err('audio block (browser voice) at the top of the script is not byte-identical to the template; ' + first_diff(aud, tjs[:tjs.find(D0)]))
    else:
        if n is not None and n >= 17: rep.err('script does not follow the Lesson 14 layout (audio block, "lesson data" block, then the fixed engine from "helpers" on)')
        else: rep.note('LEGACY layout (data and engine mixed, as in Lessons 15–16): only the engine lines shared by Lessons 12, 14, 15 and 16 were compared')
        core = None
        for f in ELINA_LEGACY:
            lines = [l for l in elina_script(read(os.path.join(repo, f))).split('\n') if len(l.strip()) > 25]
            core = set(lines) if core is None else core & set(lines)
        have = set(js.split('\n'))
        miss = [l for l in core if l not in have]
        if miss: rep.err('%d shared engine line(s) are missing or changed, e.g. "%s…"' % (len(miss), miss[0].strip()[:80]))
    if 'speechSynthesis' not in js: rep.err('browser voice (speechSynthesis) code is missing')
    # ---- slides
    body = s[s.find('<body'):s.find('<script>', s.find('<body'))]
    secs = re.findall(r'<section class="slide(?: active)?">(.*?)</section>', body, re.S)
    tbody = tmpl[tmpl.find('<body'):tmpl.find('<script>', tmpl.find('<body'))]
    if len(secs) != 17: rep.err('%d slides found; Elina\'s lessons have 17' % len(secs))
    if not re.search(r'<section class="slide active">', body) or len(re.findall(r'<section class="slide active">', body)) != 1 or not body[body.find('<section'):].startswith('<section class="slide active">'): rep.err('exactly the first slide must carry class "active"')
    total = 0
    for i, sec in enumerate(secs):
        w = 'slide %d' % (i + 1)
        if 'class="kicker"' not in sec: rep.err('%s: kicker label missing' % w)
        mm = re.search(r'<span class="mins">(\d+) min</span>', sec)
        if not mm: rep.err('%s: "<span class="mins">N min</span>" missing' % w)
        else: total += int(mm.group(1))
        if '<details class="tutor"' not in sec: rep.err('%s: tutor notes (details.tutor) missing' % w)
        if not re.search(r'<h2 class="t">', sec): rep.err('%s: title (h2.t) missing' % w)
        if 'class="fr"' not in sec: rep.err('%s: no French line (class="fr") on this slide' % w)
    lo, hi = MINUTES['elina']
    if secs and not lo <= total <= hi: (rep.warn if legacy else rep.err)('slide minutes add up to %d; a 45-minute lesson should add up to %d–%d' % (total, lo, hi))
    elif secs: rep.note('slide minutes add up to %d' % total)
    ids, tids = re.findall(r'\bid="([^"]+)"', body), re.findall(r'\bid="([^"]+)"', tbody)
    for i in tids:
        if ids.count(i) != 1 and not (legacy and i == 'sortBoard'): rep.err('element id="%s" must appear exactly once (found %d)' % (i, ids.count(i)))
    for i in sorted(set(ids) - set(tids)):
        if not legacy: rep.warn('extra element id="%s" that the template does not have' % i)
    if n is not None:
        t = re.search(r'<title>(.*?)</title>', s, re.S)
        if not t or not t.group(1).startswith("Elina's English — Lesson %d: " % n): rep.err('<title> should start with "Elina\'s English — Lesson %d: ", found "%s"' % (n, t.group(1) if t else None))
        k1 = re.search(r'<span class="kicker">(.*?)</span>', secs[0]).group(1) if secs and 'class="kicker"' in secs[0] else ''
        if not re.fullmatch(r'Lesson %d · .+ · Episode %d' % (n, n), k1): rep.err('first kicker should read "Lesson %d · <Topic> · Episode %d", found "%s"' % (n, n, k1))
        if secs and not legacy:
            kl = re.search(r'<span class="kicker">(.*?)</span>', secs[-1])
            if kl and not final and kl.group(1) != 'Ceremony · Episode %d complete' % n: rep.err('last kicker should read "Ceremony · Episode %d complete", found "%s"' % (n, kl.group(1)))
            bk = re.search(r'<span class="kicker">My English Book · (.*?)</span>', body)
            if not bk or (bk.group(1) != 'Page %d' % n and not final): rep.err('book kicker should read "My English Book · Page %d"' % n)
    else: rep.warn('file name does not follow Elina_Lesson<N>_<Name>.html')
    if 'class="bibi"' not in (secs[0] if secs else ''): rep.err('slide 1: Bibi\'s hello bubble (div.bibi) missing')
    if 'class="big-goal"' not in (secs[0] if secs else ''): rep.err('slide 1: "Today I can…" goal box missing')
    # ---- data blocks
    d = elina_data(path)
    for e in d.get('errors', []): rep.err('data blocks could not be read cleanly: %s' % e)
    def rows(name, v, n_fields, minlen=1):
        if not isinstance(v, list) or len(v) < minlen: rep.err('%s: expected a list of at least %d entries' % (name, minlen)); return False
        ok = True
        for k, r in enumerate(v):
            if not (isinstance(r, list) and len(r) == n_fields): rep.err('%s[%d]: expected %d fields, found %s' % (name, k, n_fields, len(r) if isinstance(r, list) else type(r).__name__)); ok = False
        return ok
    if 'W' in d:
        if rows('W (wheel)', d['W'], 5) and len(d['W']) != 6: rep.err('W (wheel): the wheel is drawn for exactly 6 questions, found %d' % len(d['W']))
    else: rep.err('W (wheel questions) not found')
    if 'S' in d:
        if rows('S (story)', d['S'], 6, 4):
            if not 4 <= len(d['S']) <= 7: rep.warn('S (story): existing stories have 5–7 panels')
            for k, p in enumerate(d['S']):
                if p[1] not in ('dusk', 'night', 'day'): rep.err('S[%d]: panel style must be "dusk", "night" or "day", found "%s"' % (k, p[1]))
                if not all(nonempty(z) for z in p): rep.err('S[%d]: empty field' % k)
            if len(set(p[0] for p in d['S'])) != len(d['S']): rep.err('S (story): panel keys must be unique')
    else: rep.err('S (story panels) not found')
    if 'Q' in d:
        if rows('Q (story quiz)', d['Q'], 4, 3):
            for k, q in enumerate(d['Q']):
                if not (isinstance(q[3], list) and len(q[3]) >= 2 and all(isinstance(o, list) and len(o) == 5 for o in q[3])): rep.err('Q[%d]: answers must be [label, French, 0/1, why, why in French]' % k); continue
                good = [o for o in q[3] if o[2]]
                if not good: rep.err('Q[%d]: no answer is marked correct' % k)
                if k < len(d['Q']) - 1 and len(good) != 1: rep.warn('Q[%d]: %d answers are marked correct (only the last, opinion question normally accepts several)' % (k, len(good)))
    else: rep.err('Q (story quiz) not found')
    if 'FIX' in d:
        fx = d['FIX']
        if not (isinstance(fx, list) and len(fx) == 2): rep.err('FIX: exactly 2 rounds are needed (the button switches between round 1 and round 2)')
        else:
            for k, r in enumerate(fx):
                cards = r.get('cards', []); keys = [c['k'] if isinstance(c, dict) else c for c in cards]
                w = 'FIX round %d' % (k + 1)
                if len(cards) != 5 or len(set(keys)) != 5: rep.err('%s: needs 5 different cards' % w)
                if r.get('intruder') not in keys: rep.err('%s: the intruder is not one of the cards' % w)
                if sorted(map(str, r.get('order', []))) != sorted(str(z) for z in keys if z != r.get('intruder')): rep.err('%s: "order" must list the 4 other cards, each once (one right order)' % w)
                for a in r.get('alts', []) or []:
                    if sorted(map(str, a)) != sorted(map(str, r.get('order', []))): rep.err('%s: an "alts" order does not use the same 4 cards' % w)
                if not legacy:
                    for f in ('intro', 'introfr', 'why', 'whyfr', 'belongs', 'belongsfr', 'hint', 'hintfr', 'done', 'donefr', 'nextBtn', 'back'):
                        if not nonempty(r.get(f)): rep.err('%s: text "%s" is missing' % (w, f))
                    if not (isinstance(r.get('labels'), list) and len(r['labels']) == 4): rep.err('%s: 4 slot labels are needed' % w)
                    ws = [norm(c.get('w')) for c in cards if isinstance(c, dict)]
                    if len(set(ws)) != len(ws): rep.err('%s: two cards show the same words' % w)
    else: rep.err('FIX (fix Bibi\'s mistakes) not found')
    ts = d.get('TS') or d.get('F')
    if ts:
        nf, ti = (9, 6) if 'TS' in d else (8, 5)
        if rows('true or silly', ts, nf, 8):
            vals = [bool(r[ti]) for r in ts]
            if True not in vals or False not in vals: rep.err('true or silly: needs both true and silly sentences')
            if 'TS' in d and not all(isinstance(r[ti], bool) for r in ts): rep.err('TS: field 7 must be true or false')
            if len(set((r[1], r[4 if 'TS' in d else 3]) for r in ts)) != len(ts): rep.err('true or silly: the same sentence appears twice')
    else: rep.err('TS (true or silly) not found')
    if 'WY' in d:
        if rows('WY (would you rather)', d['WY'], 5, 4):
            for k, r in enumerate(d['WY']):
                if not all(isinstance(z, list) and len(z) == 3 for z in r[3:5]): rep.err('WY[%d]: each side must be [emoji, English, French]' % k)
    else: rep.err('WY (would you rather) not found')
    if not legacy:
        A = d.get('A'); SORT = d.get('SORT')
        if not A: rep.err('A (vocabulary list) not found')
        else:
            if not 12 <= len(A) <= 20: rep.warn('A: existing lessons teach 15–20 cards, found %d' % len(A))
            ks = [a.get('k') for a in A]
            if len(set(ks)) != len(ks): rep.err('A: card keys must be unique')
            for a in A:
                for f in ('k', 'e', 'w', 'fr', 's', 'sfr', 'z'):
                    if not nonempty(a.get(f)): rep.err('A card %s: field "%s" is missing or empty' % (a.get('k'), f))
            if 'G' in d:
                gz = [g.get('z') for g in d['G']]
                for a in A:
                    if a.get('z') not in gz: rep.err('A card %s: group "%s" is not in G' % (a.get('k'), a.get('z')))
        if not SORT: rep.err('SORT (sorting game) not found')
        else:
            zid = [z.get('id') for z in SORT.get('zones', [])]
            if not 2 <= len(zid) <= 5: rep.err('SORT: 2 to 5 boxes are needed')
            if set(SORT.get('fns', [])) != {'ok', 'right', 'wrong'}: rep.err('SORT: needs the functions ok, right and wrong')
            if not nonempty(SORT.get('doneMsg')): rep.err('SORT: doneMsg is missing')
            for z in SORT.get('zones', []):
                if z.get('cls') not in ('m', 'a', 'e', 'n'): rep.err('SORT box %s: cls must be one of m, a, e, n (the four box colors in the CSS)' % z.get('id'))
            used = set()
            for a in A or []:
                ok = a.get('ok') or []
                if not ok or any(z not in zid for z in ok): rep.err('SORT: card %s fits no existing box (%s)' % (a.get('k'), ok))
                if len(ok) > 1: rep.note('SORT: card %s is accepted in %d boxes (%s) — fine only if each is really right' % (a.get('k'), len(ok), ', '.join(ok)))
                used.update(ok)
            if set(zid) - used: rep.err('SORT: no card belongs in box %s' % sorted(set(zid) - used))
        ch = d.get('CHAIN')
        if not ch: rep.err('CHAIN (sentence chain) not found')
        else:
            for m in ch:
                if len(m.get('pool', [])) < 5: rep.err('CHAIN mode %s: needs at least 5 cards to reach the 5-star level' % m.get('id'))
                for f in ('id', 'em', 'name', 'namefr', 'frame', 'fr'):
                    if not nonempty(m.get(f)): rep.err('CHAIN mode %s: "%s" is missing' % (m.get('id'), f))
        if not (isinstance(d.get('CON'), list) and len(d['CON']) == 5): rep.err('CON: 5 connectors are needed (first, then, next, after that, and finally)')
        sb = d.get('SB')
        if not (isinstance(sb, list) and 3 <= len(sb) <= 5): rep.err('SB (big talk): 4 boxes are needed (3 to 5 are drawn correctly)')
        else:
            if len(sb) != 4: rep.warn('SB (big talk): %d boxes; every lesson but Lesson 13 has 4' % len(sb))
            for k, b in enumerate(sb):
                if len(b.get('opts', [])) < 2: rep.err('SB box %d: at least 2 choices are needed' % (k + 1))
                for o in b.get('opts', []):
                    if not (nonempty(o.get('s')) and nonempty(o.get('sfr'))): rep.err('SB box %d: a choice has no sentence or no French' % (k + 1)); break
        bk = d.get('BOOK')
        if not (isinstance(bk, list) and len(bk) == 3): rep.err('BOOK (My English Book): 3 lines are needed')
        else:
            for l in bk:
                if len(l.get('opts', [])) < 2 or not all(nonempty(o.get('fr')) and nonempty(o.get('said')) for o in l['opts']): rep.err('BOOK line %s: every choice needs "said" and French' % l.get('id'))
        if n is not None and d.get('BOOK_KEY') != 'elina_book_l%d' % n: rep.err('BOOK_KEY should be "elina_book_l%d" (found "%s"), or this page overwrites another lesson\'s saved book page' % (n, d.get('BOOK_KEY')))
        snd = d.get('SND')
        if not (isinstance(snd, dict) and len(snd) >= 2 and len(snd) % 2 == 0): rep.err('SND (sound spot): an even number of words (pairs) is needed')
        if not nonempty(d.get('TWISTER')): rep.err('TWISTER is missing')
        if not nonempty(d.get('PRAISE')): rep.err('PRAISE is missing')
    # ---- every 🔊 key used in the HTML must have text for the browser voice
    text_keys = set(d.get('TEXT', []))
    if text_keys:
        for k in sorted(set(re.findall(r'data-a="([^"]+)"', body))):
            if k not in text_keys: rep.err('button data-a="%s" has no text for the browser voice (nothing would be said)' % k)
        wst = d.get('WST') or {}
        for k in re.findall(r'data-st="([^"]+)"', body):
            if wst and k not in wst: rep.err('warm-up card data-st="%s" has no answer starters in WST' % k)
        if wst and len(re.findall(r'data-st="', body)) != len(wst): rep.err('warm-up: %d question cards in the HTML but %d entries in WST' % (len(re.findall(r'data-st="', body)), len(wst)))
    # ---- text checks
    data_js = js if legacy else js[js.find(D0):js.find(E0)]
    lits = [m.group(2) for m in re.finditer(r"""(['"])((?:\\.|(?!\1).)*)\1""", data_js)]
    eng_js = [('script text', re.sub(r'<span class=\\?"fr[^>]*>.*?</span>', ' ', l)) for l in lits if not FRENCH_HINT.search(l)]
    html_text = re.sub(r'<[^>]+>', ' ', strip_fr_html(body))
    allp = [('page text', re.sub(r'<[^>]+>', ' ', body)), ('script text', data_js if not legacy else '\n'.join(lits))]
    text_checks(rep, 'elina', [('page text', html_text)] + eng_js, allp, s)
    cert_check(rep, body + data_js, final)
    if final and 'class="cert"' in body and 'class="cert"' not in (secs[-1] if secs else ''): rep.err('--final: the certificate must be on the last slide')
    if HOLIDAY.search((secs[0] if secs else '') + (secs[-1] if secs else '')): rep.err('holiday wording in the hello or goodbye slide')


# ---------------------------------------------------------------- main
def validate(path, repo, final, forced):
    rep = Report(path)
    if not os.path.isfile(path): rep.err('file not found'); return rep
    s = read(path)
    st = student_of(path, forced)
    if st is None: rep.err('cannot tell which student this file is for (name it Elina_/Berenice_/Camille_/Hugo_Lesson<N>_<Name>.html or pass --student)'); return rep
    tp = os.path.join(repo, TEMPLATES[st])
    if not os.path.isfile(tp): rep.err('template not found: %s (use --repo)' % tp); return rep
    if '\r' in s: rep.err('file has Windows line endings (CRLF); the templates use LF')
    if st == 'elina': check_elina(rep, path, s, repo, final)
    else: check_L(rep, st, path, s, read(tp), final)
    return rep

def main():
    ap = argparse.ArgumentParser(description='Static checker for English Experience lesson files.')
    ap.add_argument('files', nargs='+')
    ap.add_argument('--final', action='store_true', help='this is the final lesson of the course: the certificate must be present')
    ap.add_argument('--repo', default=REPO_DEFAULT, help='path of the kingcretot.github.io clone that holds the templates')
    ap.add_argument('--student', choices=sorted(TEMPLATES), help='override the student detected from the file name')
    ap.add_argument('--quiet', action='store_true', help='print only the OK/FAIL line and errors')
    a = ap.parse_args()
    bad = 0
    for f in a.files:
        rep = validate(f, a.repo, a.final, a.student)
        ok = not rep.errors
        bad += 0 if ok else 1
        print('%s %s — %d error(s), %d warning(s)%s' % ('OK  ' if ok else 'FAIL', os.path.basename(f), len(rep.errors), len(rep.warns), ' [--final]' if a.final else ''))
        for e in rep.errors: print('     ERROR: ' + e)
        if not a.quiet:
            for w in rep.warns: print('     warn:  ' + w)
            for n in rep.notes: print('     note:  ' + n)
    print('%d of %d files OK' % (len(a.files) - bad, len(a.files)))
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
