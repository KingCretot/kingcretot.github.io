# Shared writer and helpers for Hugo's Lessons 23-27 (Stage 2, "narrate and imagine").
# Copies the Lesson 17 template byte for byte and replaces exactly two lines:
# the <title> line and the "const L = ...;" line.
import json, os

ROOT = '/home/claude/kingcretot.github.io/hugo'
TEMPLATE = os.path.join(ROOT, 'Hugo_Lesson17_WhoDoIWantToBecome.html')
TIERS = [[0, "🌟", "Rookie"], [18, "🥉", "Bronze"], [30, "🥈", "Silver"], [42, "🥇", "Gold"]]
STAR = ["⭐ Full sentence = star", "Phrase complète = étoile"]
CHAT_SUB = "Tap a question for answer starters. Then ask Jonathan back!"
CHAT_SUBFR = "Touche une question pour des débuts de réponse. Puis pose-la à Jonathan !"
MCQ_SUB = "French speakers often make these mistakes. Which sentence is correct in American English?"
MCQ_SUBFR = "Les francophones font souvent ces erreurs. Quelle phrase est correcte en anglais américain ?"
MINS = {'intro': 2, 'chat': 4, 'vocab': 5, 'wheel': 6, 'sort': 5, 'builder': 5, 'mcq': 5, 'tot': 4, 'tos': 3,
        'plan': 4, 'ttl': 4, 'talk': 3, 'victory': 1}


def V(e, w, ex, fr):
    return {"e": e, "w": w, "ex": ex, "fr": fr}


def W(e, q, st, fr):
    return {"e": e, "q": q, "st": st, "fr": fr}


def C(q, fr, *starters):
    return {"q": q, "fr": fr, "starters": [list(s) for s in starters]}


def S(s, b, why, fr, whyFr):
    return {"s": s, "b": b, "why": why, "fr": fr, "whyFr": whyFr}


def R(e, p, fr, a, afr):
    return {"e": e, "p": p, "fr": fr, "a": a, "afr": afr}


def Q(e, q, o, c, why, no, fr, whyFr):
    assert len(o) == 3 and set(no) == set(range(3)) - {c}, q
    return {"e": e, "q": q, "o": o, "c": c, "why": why, "no": {str(k): no[k] for k in sorted(no)},
            "fr": fr, "ofr": ["", "", ""], "whyFr": whyFr}


def T(a, b):
    return {"a": list(a), "b": list(b)}


def F(e, s, fr, t, why, whyFr):
    return {"e": e, "s": s, "fr": fr, "t": t, "why": why, "whyFr": whyFr}


def P(icon, label, fr, conn, connFr, opts):
    assert len(opts) == 4
    return {"icon": icon, "label": label, "fr": fr, "conn": conn, "connFr": connFr, "opts": [list(o) for o in opts]}


def slide(type_, **kw):
    d = {"type": type_, "min": MINS[type_]}
    d.update(kw)
    return d


def write_lesson(n, title, filename, slides):
    L = {"brand": "Hugo • Lesson %d" % n, "student": "Hugo Carreau",
         "lesson": "Lesson %d — %s" % (n, title), "slides": slides}
    assert [s['type'] for s in slides] == list(MINS), [s['type'] for s in slides]
    with open(TEMPLATE, encoding='utf-8', newline='') as f:
        lines = f.read().split('\n')
    ti = [i for i, l in enumerate(lines) if l.startswith('<title>')]
    li = [i for i, l in enumerate(lines) if l.startswith('const L = ')]
    assert len(ti) == 1 and len(li) == 1, (ti, li)
    lines[ti[0]] = '<title>Hugo • %s</title>' % L['lesson'].replace('&', '&amp;')
    data = json.dumps(L, ensure_ascii=False)
    assert '\\"' not in data and '\n' not in data and '"' not in ''.join(
        v for s in slides for v in s.values() if isinstance(v, str))
    for s in slides:  # raw-HTML fields must not contain < or >
        for k in ('title', 'sub', 'tutor', 'emojis'):
            assert '<' not in s.get(k, '') and '>' not in s.get(k, ''), (s['type'], k)
    lines[li[0]] = 'const L = ' + data + ';'
    out = os.path.join(ROOT, filename)
    with open(out, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(lines))
    print('wrote', out, len(data), 'chars of data')
    return L
