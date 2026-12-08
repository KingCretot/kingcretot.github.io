"""Dec 8, 2026: fixes applied to Lessons 25-30 AFTER the writers' generators ran (re-running the generators would undo these)."""
import json
def L(w, n): return json.load(open(f'data/{w}_L{n}.json'))
def dump(w, n, o): json.dump(o, open(f'data/{w}_L{n}.json', 'w'), ensure_ascii=False, indent=1)

# 1. Bailey: Long Division Lane in order. Lesson 27 gets Lesson 7; Lesson 29 gets Lesson 8 (the capstone).
def swap(w, n, a, b, extra=()):
    s = json.dumps(L(w, n), ensure_ascii=False)
    assert f'LongDivisionLane_Lesson{a}.html' in s
    s = s.replace(f'LongDivisionLane_Lesson{a}.html', f'LongDivisionLane_Lesson{b}.html').replace(f'Long Division Lane, Lesson {a}', f'Long Division Lane, Lesson {b}')
    for old, new in extra:
        assert s.count(old) >= 1, old; s = s.replace(old, new)
    dump(w, n, json.loads(s))
swap('bailey', 27, 8, 7, [('Lesson 7: Capstone: Mixed Review', 'Lesson 7: Multi-Step Division Word Problems'),
                          ('It is a mixed review of long division.', 'It has division word problems with more than one step.')])
swap('bailey', 29, 7, 8, [('Lesson 8: Multi-Step Division Word Problems', 'Lesson 8: Capstone: Mixed Review')])
d = L('bailey', 30); s = json.dumps(d, ensure_ascii=False).replace('Long Division Lane, Lesson 7', 'Long Division Lane, Lesson 8'); dump('bailey', 30, json.loads(s))
print('fixes done')
