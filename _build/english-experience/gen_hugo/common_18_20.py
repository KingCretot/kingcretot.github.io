# Shared builder for Hugo's Lessons 18-20.
# Copies the Lesson 17 template byte for byte and replaces exactly two lines:
# the <title> line and the "const L = ...;" line.
import json

REPO = '/home/claude/kingcretot.github.io'
TEMPLATE = REPO + '/hugo/Hugo_Lesson17_WhoDoIWantToBecome.html'
TIERS = [[0, "🌟", "Rookie"], [18, "🥉", "Bronze"], [30, "🥈", "Silver"], [42, "🥇", "Gold"]]
STAR = ["⭐ Full sentence = star", "Phrase complète = étoile"]
MCQ_SUB = "French speakers often make these mistakes. Which sentence is correct in American English?"
MCQ_SUBFR = "Les francophones font souvent ces erreurs. Quelle phrase est correcte en anglais américain ?"
CHAT_SUB = "Tap a question for answer starters. Then ask Jonathan back!"
CHAT_SUBFR = "Touche une question pour des débuts de réponse. Puis pose-la à Jonathan !"
VOCAB_SUB = "Tap to flip. Read the example, then make your own sentence!"
VOCAB_SUBFR = "Touche pour retourner. Lis l'exemple, puis fais ta propre phrase !"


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
    return {"e": e, "q": q, "o": o, "c": c, "why": why, "no": {str(k): v for k, v in no.items()},
            "fr": fr, "ofr": ["" for _ in o], "whyFr": whyFr}


def T(a, b):
    return {"a": list(a), "b": list(b)}


def F(e, s, fr, t, why, whyFr):
    return {"e": e, "s": s, "fr": fr, "t": t, "why": why, "whyFr": whyFr}


def P(icon, label, fr, conn, connFr, opts):
    return {"icon": icon, "label": label, "fr": fr, "conn": conn, "connFr": connFr, "opts": [list(o) for o in opts]}


def build(n, title, fname, slides):
    L = {"brand": "Hugo • Lesson %d" % n, "student": "Hugo Carreau",
         "lesson": "Lesson %d — %s" % (n, title), "slides": slides}
    lines = open(TEMPLATE, encoding='utf-8').read().split('\n')
    assert lines[7].startswith('<title>') and lines[7].endswith('</title>')
    idx = [i for i, l in enumerate(lines) if l.startswith('const L = ')]
    assert len(idx) == 1
    lines[7] = '<title>Hugo • Lesson %d — %s</title>' % (n, title)
    data = json.dumps(L, ensure_ascii=False)
    assert '\\"' not in data and '\n' not in data
    # raw-HTML fields must not contain < or >
    for s in slides:
        for k in ('title', 'sub', 'tutor', 'emojis'):
            assert '<' not in s.get(k, '') and '>' not in s.get(k, ''), (s['type'], k)
    lines[idx[0]] = 'const L = ' + data + ';'
    out = REPO + '/hugo/' + fname
    open(out, 'w', encoding='utf-8').write('\n'.join(lines))
    print('wrote', out, len(data))
    return L
