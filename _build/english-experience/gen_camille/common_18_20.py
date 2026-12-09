# Shared helpers for Camille Lessons 18-20 (writer: lessons 18, 19, 20 only).
import json, html, os

REPO = '/home/claude/kingcretot.github.io'
TEMPLATE = os.path.join(REPO, 'camille', 'Camille_Lesson17_FeelingsAndEmotions.html')

HOW = [["⭐ Every full sentence = a star!", "Chaque phrase complète = une étoile !"],
       ["🎡 Spin, play, and win games", "Fais tourner la roue, joue et gagne"],
       ["🏅 Collect stars for a medal", "Collectionne les étoiles pour une médaille"]]
TIERS = [[0, "🌟", "Star"], [15, "🥉", "Bronze"], [25, "🥈", "Silver"], [35, "🥇", "Gold"]]

def V(e, w, ex, fr): return {"e": e, "w": w, "ex": ex, "fr": fr}
def W(e, q, st, fr): return {"e": e, "q": q, "st": st, "fr": fr}
def R(e, p, fr, a, afr): return {"e": e, "p": p, "fr": fr, "a": a, "afr": afr}
def Q(e, q, o, c, why, no, fr, ofr, whyFr):
    return {"e": e, "q": q, "o": o, "c": c, "why": why, "no": no, "fr": fr, "ofr": ofr, "whyFr": whyFr}
def T(e, s, fr, t, why, whyFr): return {"e": e, "s": s, "fr": fr, "t": t, "why": why, "whyFr": whyFr}
def C(q, fr, *starters): return {"q": q, "fr": fr, "starters": [list(s) for s in starters]}
def P(icon, label, fr, conn, connFr, opts):
    return {"icon": icon, "label": label, "fr": fr, "conn": conn, "opts": [list(o) for o in opts], "connFr": connFr}

def write_lesson(n, title, filename, slides):
    L = {"brand": "Camille • Lesson %d" % n, "student": "Camille Carreau",
         "lesson": "Lesson %d — %s" % (n, title), "slides": slides}
    lines = open(TEMPLATE, encoding='utf-8').read().split('\n')
    assert lines[7].startswith('<title>') and lines[7].endswith('</title>'), lines[7]
    lines[7] = '<title>%s</title>' % html.escape('Camille • Lesson %d — %s' % (n, title), quote=False)
    idx = [i for i, l in enumerate(lines) if l.startswith('const L = ')]
    assert len(idx) == 1
    data = json.dumps(L, ensure_ascii=False)
    assert '\\"' not in data and '\n' not in data
    lines[idx[0]] = 'const L = ' + data + ';'
    out = os.path.join(REPO, 'camille', filename)
    open(out, 'w', encoding='utf-8').write('\n'.join(lines))
    print('wrote', out, len(data))
