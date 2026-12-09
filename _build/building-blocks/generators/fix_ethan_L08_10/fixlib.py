# Shared helpers for the second-review fix scripts (Ethan Lessons 8-10).
# Each fix is an exact, asserted replacement: the script stops (and saves nothing)
# if the text it expects is not there.
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def path(n):
    return os.path.join(ROOT, "data", "ethan_L%02d.json" % n)


def load(n):
    with open(path(n), encoding="utf8") as f:
        return json.load(f)


def save(n, L):
    with open(path(n), "w", encoding="utf8") as f:
        json.dump(L, f, ensure_ascii=False, indent=1)


def _walk(o, fn):
    """Apply fn to every string in o (in place). The svg pictures are skipped."""
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "svg":
                continue
            if isinstance(v, str):
                o[k] = fn(v)
            else:
                _walk(v, fn)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                o[i] = fn(v)
            else:
                _walk(v, fn)


def count(o, s):
    c = [0]

    def fn(v):
        c[0] += v.count(s)
        return v

    _walk(o, fn)
    return c[0]


def rep(o, old, new, n):
    """Replace old with new everywhere under o; exactly n occurrences must exist."""
    got = count(o, old)
    assert got == n, "expected %d of %r, found %d" % (n, old, got)
    _walk(o, lambda v: v.replace(old, new))


def setv(d, key, old, new):
    """Set d[key] = new after checking it is exactly old."""
    assert d[key] == old, "at %r expected\n  %r\nfound\n  %r" % (key, old, d[key])
    d[key] = new


def sub(d, key, old, new, n=1):
    """Replace a piece of the string d[key]; it must occur exactly n times."""
    assert isinstance(d[key], str) and d[key].count(old) == n, "at %r expected %d of %r in %r" % (key, n, old, d[key])
    d[key] = d[key].replace(old, new)


def add_answers(q, first, extra):
    """Add accepted typed forms to a fill question whose first answer is `first`."""
    assert q.get("type") == "fill" and q["answers"][0] == first, (first, q.get("answers"))
    for a in extra:
        assert a not in q["answers"], a
        q["answers"].append(a)


def key(L, item):
    ks = [k for k in L["teacher"]["packet_key"] if k["item"] == str(item)]
    assert len(ks) == 1, item
    return ks[0]


def absent(o, *strings):
    for s in strings:
        assert count(o, s) == 0, "still present: %r" % s
