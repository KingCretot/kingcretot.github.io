# Shared writer for Hugo Lessons 21 and 22: copies the Lesson 17 template and
# replaces exactly two lines (the <title> line and the "const L = ...;" line).
import json, os, re

ROOT = '/home/claude/kingcretot.github.io/hugo'
TEMPLATE = os.path.join(ROOT, 'Hugo_Lesson17_WhoDoIWantToBecome.html')
TIERS = [[0, "🌟", "Rookie"], [18, "🥉", "Bronze"], [30, "🥈", "Silver"], [42, "🥇", "Gold"]]
OFR = ["", "", ""]


def write_lesson(L, filename):
    with open(TEMPLATE, encoding='utf-8', newline='') as f:
        lines = f.read().split('\n')
    ti = [i for i, l in enumerate(lines) if l.startswith('<title>')]
    li = [i for i, l in enumerate(lines) if l.startswith('const L = ')]
    assert len(ti) == 1 and len(li) == 1, (ti, li)
    lines[ti[0]] = '<title>Hugo • %s</title>' % L['lesson'].replace('&', '&amp;')
    data = json.dumps(L, ensure_ascii=False)
    assert '\\"' not in data and '\n' not in data
    lines[li[0]] = 'const L = ' + data + ';'
    out = os.path.join(ROOT, filename)
    with open(out, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(lines))
    print('wrote', out, len(data), 'chars of data')
