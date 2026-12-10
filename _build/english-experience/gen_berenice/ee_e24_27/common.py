import json, re
D = '/home/claude/kingcretot.github.io/berenice/'
TPL = D + 'Berenice_Lesson16_LookingBackMovingForward.html'
TIERS = [[0, "🌟", "Rookie"], [18, "🥉", "Bronze"], [30, "🥈", "Silver"], [42, "🥇", "Gold"]]
HOW = [["⭐ Detailed answer = star", "Réponse détaillée = étoile"], ["🧠 Beat the grammar challenges", "Réussis les défis de grammaire"]]
CHAT_SUB = ("Tap a question for answer starters. Then ask Jonathan back!", "Touche une question pour des débuts de réponse. Puis pose-la à Jonathan !")
def S(type, min, title, sub, subFr, tutor, **kw):
    d = {"type": type, "min": min, "title": title, "sub": sub, "subFr": subFr}
    d.update(kw); d["tutor"] = tutor
    return d
def make(n, fname, title, slides):
    t = open(TPL, encoding='utf-8').read().split('\n')
    assert t[7].startswith('<title>') and t[231].startswith('const L = ')
    L = {"brand": "Bérénice • Lesson %d" % n, "student": "Bérénice", "lesson": "Lesson %d — %s" % (n, title), "slides": slides}
    assert [s['type'] for s in slides] == ['intro','chat','vocab','wheel','sort','builder','mcq','tot','tos','plan','ttl','talk','victory']
    assert sum(s['min'] for s in slides) == 47
    js = json.dumps(L, ensure_ascii=False)
    assert '\\"' not in js and '\n' not in js
    for bad in ('<', '>'): assert bad not in js, bad
    t[7] = '<title>Bérénice • Lesson %d — %s</title>' % (n, title)
    t[231] = 'const L = ' + js + ';'
    open(D + fname, 'w', encoding='utf-8').write('\n'.join(t))
    print('wrote', fname, len(js))
