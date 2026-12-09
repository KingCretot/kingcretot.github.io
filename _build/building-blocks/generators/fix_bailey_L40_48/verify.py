"""Read-only checks after the fixes: arithmetic in every string, proof sentences word for word, vocabulary, fixed facts."""
import json, re, glob, collections
D = '/home/claude/bb-src/_build/building-blocks/data/'
tag = re.compile(r'<[^>]+>')
def strs(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from strs(v, p + '.' + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strs(v, p + '[%d]' % i)
    elif isinstance(o, str): yield p, o
num = r'\$?(\d[\d,]*)'
bad = 0; nexpr = 0
for n in range(40, 49):
    L = json.load(open(D + 'bailey_L%d.json' % n))
    for p, s in strs(L):
        t = tag.sub('', s).replace('&nbsp;', ' ')
        # skip find-the-mistake statements (a friend "says"/"wrote"/"got")
        for m in re.finditer(num + r' ([×÷+−]) ' + num + r' = ' + num + r'(?: R (\d+))?', t):
            a, op, b, c, r = int(m.group(1).replace(',', '')), m.group(2), int(m.group(3).replace(',', '')), int(m.group(4).replace(',', '')), m.group(5)
            pre = t[max(0, m.start() - 60):m.start()]
            # chained expressions like "6 × 20 + 6 × 10 = 180" or "7 × 50 + 34 = 384"
            if re.search(r'[×÷+−] $', pre) or re.search(r'\d [×+−] $', pre): continue
            nexpr += 1
            if op == '×': ok = a * b == c
            elif op == '+': ok = a + b == c
            elif op == '−': ok = a - b == c
            else: ok = (a // b == c and a % b == int(r)) if r else (a == b * c)
            if not ok:
                if re.search(r'says|said|wrote|got|friend|Lena|Zoe|Maya|Nora', pre): print('  (stated mistake) L%d %s: %s' % (n, p, m.group(0))); continue
                bad += 1; print('BAD MATH L%d %s: %s' % (n, p, m.group(0)))
    # fill answers vs the bold result in why (numbers only)
    def items():
        for where, sl in (('T', L['teach']['slides']), ('S', L['slides'])):
            for i, s in enumerate(sl):
                if s['type'] == 'check':
                    for k, QS in enumerate(s['sets']):
                        for j, q in enumerate(QS): yield '%s[%d].sets[%d][%d]' % (where, i, k, j), q, s
                elif s['type'] in ('tap', 'recall'):
                    for j, q in enumerate(s.get('items', [])): yield '%s[%d].i[%d]' % (where, i, j), q, s
        for j, q in enumerate(L['practice']['questions']): yield 'P[%d]' % j, q, {}
    for p, q, s in items():
        if q.get('type') == 'fill':
            bolds = [tag.sub('', x).replace(',', '').strip('$') for x in re.findall(r'<b>(.*?)</b>', q['why'])]
            a0 = q['answers'][0].replace(',', '')
            if not any(a0.lower() in b.lower() or b.lower() in a0.lower() for b in bolds if b):
                print('  fill answer not bold in why L%d %s: %r | %s' % (n, p, q['answers'], tag.sub('', q['why'])[:90]))
        else:
            ch = tag.sub('', q['choices'][q['a']])
            m = re.match(r'^(?:(Menu|Review|Ad|Flyer) )?\((\d+)\) (.+)$', ch)
            v = q.get('visual') or s.get('visual') or {}
            if m and v.get('kind') == 'passage':
                txt = tag.sub('', v['text'])
                if ('(%s) %s' % (m.group(2), m.group(3))) not in txt: bad += 1; print('PROOF NOT VERBATIM L%d %s: %s' % (n, p, ch[:70]))
                # every lettered distractor must be verbatim too
                for c in q['choices']:
                    c = tag.sub('', c); mm = re.match(r'^(?:(Menu|Review|Ad|Flyer) )?\((\d+)\) (.+)$', c)
                    if mm and ('(%s) %s' % (mm.group(2), mm.group(3))) not in txt: bad += 1; print('CHOICE NOT VERBATIM L%d %s: %s' % (n, p, c[:70]))
            elif m: print('  proof choice without passage? L%d %s' % (n, p))
print('arithmetic statements checked:', nexpr, '| problems:', bad)
# vocabulary across Lessons 1-48
seen = collections.defaultdict(list)
for f in sorted(glob.glob(D + 'bailey_L*.json')):
    L = json.load(open(f))
    S = [[w['word'] for w in s['words']] for s in L['slides'] if s['type'] == 'vocab']
    T = [[w['word'] for w in s['words']] for s in L['teach']['slides'] if s['type'] == 'vocab'] if 'teach' in L else S
    if L['n'] >= 40:
        assert S == T and len(S) == 1 and len(S[0]) == 7, (L['n'], S, T)
        pk = L['packet']['pages'][0][0]['items'][0]['left']; assert pk == S[0], (L['n'], pk)
        key = L['teacher']['packet_key'][0]['answer']; assert all((w + ' →') in key for w in S[0]), L['n']
    for w in S[0]: seen[w.lower()].append(L['n'])
print('exact vocabulary duplicates:', {w: v for w, v in seen.items() if len(v) > 1})
stem = lambda w: re.sub(r'(ative|ation|ize|ise|ary|ing|ed|s)$', '', w)
st = collections.defaultdict(list)
for w, v in seen.items(): st[stem(w)].append((w, v[0]))
print('same-stem vocabulary:', [v for v in st.values() if len(v) > 1])
