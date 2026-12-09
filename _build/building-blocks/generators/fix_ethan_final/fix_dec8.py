"""Dec 8, 2026: last fixes after the three independent reviews of Ethan Lessons 8-16. Run once from the engine folder."""
import json
def load(n): return json.load(open(f'data/ethan_L{n:02d}.json', encoding='utf-8'))
def save(n, d): json.dump(d, open(f'data/ethan_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def sub(o, a, b, cnt):
    if isinstance(o, dict):
        for k in o: o[k] = sub(o[k], a, b, cnt)
    elif isinstance(o, list):
        for i in range(len(o)): o[i] = sub(o[i], a, b, cnt)
    elif isinstance(o, str) and a in o:
        cnt[0] += o.count(a); return o.replace(a, b)
    return o
P = ' Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge; print them from the Pathways pre/post page if you want him to do the pencil breaks on paper.'
Q = ' Both Pathways lessons stop for a paper Pre-Lesson Warm-Up and a Post-Lesson Challenge; the family prints those sheets at home.'
d = load(8); c = [0]; sub(d, 'Rain on the Roof', 'Rain on the Tin Roof', c); assert c[0] >= 3, c
c = [0]; sub(d, P, Q, c); assert c[0] == 1; save(8, d)
d = load(9); c = [0]; sub(d, P, Q, c); assert c[0] == 1; save(9, d)
d = load(11); it = d['teach']['slides'][2]['items'][2]
assert it['why'] == '3 × 6 = 18, so 18/4. 18 ÷ 4 = 4 R2, so 4 2/4 = <b>4 1/2</b>.', it['why']
it['why'] = 'Multiply: 3 × 6 = 18, so 18/4. Simplify: 18/4 = 9/2. Mixed number: 9 ÷ 2 = 4 R1, so <b>4 1/2</b>.'
assert it['hint'] == '18/4 = 4 R2.'; it['hint'] = 'Multiply, simplify, then write the mixed number: 18/4 = 9/2.'
save(11, d); print('ok')
