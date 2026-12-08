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

# 2. Jonathan, Dec 8: River is a girl, Cam is a boy. Bristol L25-27 had River as "he".
def setp(d, path, old, new):
    o = d
    for k in path[:-1]: o = o[k]
    assert o[path[-1]].count(old) == 1, (path, old, o[path[-1]])
    o[path[-1]] = o[path[-1]].replace(old, new)
d = L('bristol', 25)
setp(d, ['slides',2,'prompts',2], 'Use <b>he</b>.', 'Use <b>he</b> or <b>she</b>.')
S = d['slides'][10]['sets'][1][6]
setp(S, ['q'], 'He barked', 'She barked'); setp(S, ['choices',0], 'The word He', 'The word She'); setp(S, ['why'], '<b>He</b> shows', '<b>She</b> shows')
P = d['practice']['questions'][1]
setp(P, ['q'], 'He sniffed', 'She sniffed'); setp(P, ['why'], 'The clue word is <b>He</b>', 'The clue word is <b>She</b>')
setp(d, ['teach','slides',6,'notes','listen'], 'call himself her dog', 'call herself "her dog"')
dump('bristol', 25, d)
d = L('bristol', 26)
setp(d, ['slides',3,'items',2,'q'], 'for his walk', 'for her walk')
setp(d, ['slides',10,'sets',0,0,'why'], 'He gets to go', 'She gets to go')
setp(d, ['slides',10,'sets',0,3,'choices',2], 'He got the ball', 'She got the ball'); setp(d, ['slides',10,'sets',0,3,'no',2], 'He is a narrator word', 'She is a narrator word')
setp(d, ['slides',10,'sets',1,2,'q'], 'stuck his nose out. He got', 'stuck her nose out. She got')
setp(d, ['practice','questions',3,'q'], 'He pulled me', 'She pulled me')
setp(d, ['practice','questions',9,'choices',1], 'get off his bed', 'get off her bed')
setp(d, ['packet','pages',1,0,'directions'], 'He barks at him', 'She barks at him')
setp(d, ['teach','slides',2,'items',0,'q'], 'wags his', 'wags her')
setp(d, ['teach','slides',3,'items',1,'choices',0], 'shook his', 'shook her'); setp(d, ['teach','slides',3,'items',1,'choices',1], 'shook his', 'shook her')
setp(d, ['teach','slides',5,'visual','text'], 'gave him a bath', 'gave her a bath')
setp(d, ['teach','slides',6,'steps',0,'text'], 'He says', 'She says'); setp(d, ['teach','slides',6,'steps',1,'text'], 'He is', 'She is')
setp(d, ['teach','slides',11,'items',2,'no',0], 'what he thinks. That is his', 'what she thinks. That is her')
setp(d, ['teach','slides',14,'items',0,'why'], 'He whines', 'She whines')
dump('bristol', 26, d)
d = L('bristol', 27)
setp(d, ['slides',10,'sets',2,2,'why'], 'lost his bone', 'lost her bone')
setp(d, ['practice','questions',9,'q'], 'Then he licked', 'Then she licked'); setp(d, ['practice','questions',9,'choices',1], 'Then he licked', 'Then she licked')
dump('bristol', 27, d)
print('River pronouns done')
