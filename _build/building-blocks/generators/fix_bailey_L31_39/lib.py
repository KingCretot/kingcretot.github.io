import json, re
BASE = '/home/claude/bb-src/_build/building-blocks/data/bailey_L%d.json'
TOK = re.compile(r'([A-Za-z_]+)|\[(\d+)\]')
def toks(path):
    out = []
    for m in TOK.finditer(path):
        out.append(m.group(1) if m.group(1) is not None else int(m.group(2)))
    return out
class F:
    def __init__(s, n):
        s.n = n; s.d = json.load(open(BASE % n)); s.ops = 0
    def _walk(s, path):
        t = toks(path); o = s.d
        for k in t[:-1]: o = o[k]
        return o, t[-1]
    def get(s, path):
        o, k = s._walk(path); return o[k]
    def put(s, path, new):
        o, k = s._walk(path); o[k] = new; s.ops += 1
    def setv(s, path, old, new):
        cur = s.get(path)
        assert cur == old, 'L%d %s: expected %r, found %r' % (s.n, path, old, cur)
        s.put(path, new)
    def rep(s, path, old, new, count=1):
        cur = s.get(path)
        assert isinstance(cur, str), 'L%d %s not a string' % (s.n, path)
        c = cur.count(old)
        assert c == count, 'L%d %s: %r found %d times (want %d) in %r' % (s.n, path, old, c, count, cur)
        s.put(path, cur.replace(old, new))
    def tree(s, path, pairs, need=True):
        """replace substrings in every string under path; each pair must hit at least once if need"""
        hits = {a: 0 for a, _ in pairs}
        def go(o):
            if isinstance(o, dict):
                for k in o: o[k] = go(o[k])
                return o
            if isinstance(o, list):
                return [go(x) for x in o]
            if isinstance(o, str):
                for a, b in pairs:
                    n = len(re.findall(a, o))
                    if n:
                        hits[a] += n; o = re.sub(a, b, o)
                return o
            return o
        if path:
            o, k = s._walk(path); o[k] = go(o[k])
        else:
            s.d = go(s.d)
        if need:
            for a in hits: assert hits[a] > 0, 'L%d %s: %r never found' % (s.n, path, a)
        s.ops += sum(hits.values())
        return hits
    def save(s):
        with open(BASE % s.n, 'w') as f:
            json.dump(s.d, f, ensure_ascii=False, indent=1)
        print('L%d saved, %d ops' % (s.n, s.ops))

def _lit(s, old, new, count):
    """Replace a literal substring in every string of the lesson; the total number of hits must equal count."""
    hits = [0]
    def go(o):
        if isinstance(o, dict):
            for k in o: o[k] = go(o[k])
            return o
        if isinstance(o, list): return [go(x) for x in o]
        if isinstance(o, str) and old in o:
            hits[0] += o.count(old); return o.replace(old, new)
        return o
    s.d = go(s.d)
    assert hits[0] == count, 'L%d: %r found %d times (want %d)' % (s.n, old, hits[0], count)
    s.ops += count
F.lit = _lit
