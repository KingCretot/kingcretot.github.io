"""Dec 29, 2026: Bristol and Bailey, Lessons 17-39 brought in line with their real dates (Jonathan, Dec 29: "this needs to
be updated and completed ASAP"). The lesson content was written three lesson days later than it now falls (the Dec 16 and
Dec 17 shifts plus the skipped Lesson 12), so only the date-tied pieces move:
- Martin Luther King Jr. Day is Mon Jan 18 = Lesson 17: Lesson 17 now says something about the day; Lesson 20 (Mon Jan 25)
  keeps its Dr. King reading, worded as "last Monday was Martin Luther King Jr. Day".
- Presidents' Day is Mon Feb 15 = Lesson 29 (note moved there from Bailey's Lesson 32).
- Bailey's Lesson 18 "momentum over the break" becomes "over the long weekend" (Lesson 18 follows the MLK weekend).
- Bailey's Lesson 13 Practice goes on her Lesson 13 Sunday line (Jonathan: "where it fits the best").
Run once."""
import json
D = 'data/'
def load(w, n): return json.load(open(f'{D}{w}_L{n:02d}.json', encoding='utf-8'))
def save(w, n, d): json.dump(d, open(f'{D}{w}_L{n:02d}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def rep(o, k, old, new):
    assert old in o[k], (k, old[:70], str(o[k])[:220]); o[k] = o[k].replace(old, new)
def sweep(d, pairs):
    s = json.dumps(d, ensure_ascii=False)
    for old, new in pairs:
        o = json.dumps(old, ensure_ascii=False)[1:-1]; nw = json.dumps(new, ensure_ascii=False)[1:-1]
        assert o in s, ('sweep miss', old[:80]); s = s.replace(o, nw)
    return json.loads(s)

# ── Lesson 17 (Mon Jan 18): Martin Luther King Jr. Day
MLK_TXT = "Today is <b>Martin Luther King Jr. Day</b>. 🕊️ We remember Dr. King, who worked in a peaceful way to make unfair laws fair for everyone.<br>"
MLK_SAY = ("\"Today is Martin Luther King Jr. Day. Dr. King worked in a peaceful way to change unfair laws, so that all people "
           "would be treated fairly. Next Monday you will read a short, true text about him. ")
for w in ('bristol', 'bailey'):
    d = load(w, 17); S0 = d['teach']['slides'][0]
    assert 'King' not in S0['text'], 'run once'
    S0['text'] = MLK_TXT + S0['text']
    assert S0['notes']['say'].startswith('"'); S0['notes']['say'] = MLK_SAY + S0['notes']['say'][1:]
    d['card']['desc'] += " It falls on <b>Martin Luther King Jr. Day</b>, so it opens with a few words about Dr. King."
    P0 = d['teacher']['plan'][0]
    P0['block'] = P0['block'] + ' + Martin Luther King Jr. Day'
    P0['do'] = P0['do'].replace('Class slide 1.', 'Class slide 1. Say a few words about Martin Luther King Jr. Day (her Dr. King reading is next Monday, Lesson 20).', 1)
    assert 'King' in P0['do']
    save(w, 17, d)

# ── Lesson 19 notes (Bristol)
d = load('bristol', 19)
rep(d['teacher'], 'notes', "Lesson 20 is on Zoom on Martin Luther King Jr. Day:", "Lesson 20 is on Zoom, a week after Martin Luther King Jr. Day, with a short true text about Dr. King:")
save('bristol', 19, d)

# ── Lesson 20 (Mon Jan 25): a week after the holiday
d = load('bristol', 20)
d = sweep(d, [
    ("It is <b>Martin Luther King Jr. Day</b>, so", "Last Monday was <b>Martin Luther King Jr. Day</b>, so"),
    ("On Martin Luther King Jr. Day she reads", "A week after Martin Luther King Jr. Day she reads"),
    ("Hello + Martin Luther King Jr. Day", "Hello + Dr. King"),
    ("Happy <b>Martin Luther King Jr. Day</b>! 🕊️<br>Today we remember Dr. King.", "Last Monday was <b>Martin Luther King Jr. Day</b>. 🕊️<br>This week we remember Dr. King."),
    ("Happy Martin Luther King Jr. Day. Today our country remembers", "Last Monday was Martin Luther King Jr. Day. Every January our country remembers"),
])
save('bristol', 20, d)
d = load('bailey', 20)
d = sweep(d, [
    ("Martin Luther King Jr. Day, on Zoom.", "A week after Martin Luther King Jr. Day, on Zoom."),
    ("<b>Happy Martin Luther King Jr. Day!</b> Today the whole country remembers Dr. King.", "<b>Last Monday was Martin Luther King Jr. Day.</b> Every January the whole country remembers Dr. King."),
    ("Happy Martin Luther King Jr. Day, Bailey. Today is a holiday that honors a real person,", "Last Monday was Martin Luther King Jr. Day, Bailey. It is a holiday that honors a real person,"),
    ("Today is the third Monday of January.", "Last Monday was the third Monday of January."),
    ("proves</b> that today is a holiday?", "proves</b> that last Monday was a holiday?"),
    ("why today is a holiday", "why we have a holiday for him"),
    ("Wish her a happy Martin Luther King Jr. Day.", "Remind her that last Monday was Martin Luther King Jr. Day."),
])
save('bailey', 20, d)

# ── Bailey Lesson 18: momentum over the long weekend
d = load('bailey', 18)
d = sweep(d, [("keeps your <b>momentum</b> going over the break.", "keeps your <b>momentum</b> going over a long weekend."),
              ("how you kept your <b>momentum</b> over the break.", "how you kept your <b>momentum</b> over the long weekend."),
              ("how to keep your <b>momentum</b> over the break?", "how to keep your <b>momentum</b> over a long weekend?")])
save('bailey', 18, d)

# ── Presidents' Day: Bailey L32 -> L29 (Mon Feb 15)
d = load('bailey', 32)
rep(d['teacher'], 'notes', "Today is Presidents' Day; the lesson does not mention it, so greet her as you like. ", "")
save('bailey', 32, d)
for w in ('bristol', 'bailey'):
    d = load(w, 29)
    d['teacher']['notes'] = "Today is Presidents' Day (Mon Feb 15); the lesson does not mention it, so greet her as you like. " + d['teacher']['notes']
    save(w, 29, d)

# ── Bailey Lesson 13 Practice on her Lesson 13 Sunday line
d = load('bailey', 13)
assert 'practice-13' not in json.dumps(d['tasks'])
d['tasks'][4] = ('Sunday: do the <a href="practice-13.html"><b>Lesson 13 Practice</b></a>. Then do '
                 '<a href="https://kingcretot.github.io/KCE_Math_Foundations/world4/lesson5.html" target="_blank"><b>Division Station, Lesson 5</b></a>. '
                 'If it is locked, type 1111.')
rep(d['teacher'], 'notes', "Sunday: Division Station, Lesson 5.", "Sunday: the Lesson 13 Practice and Division Station, Lesson 5.")
save('bailey', 13, d)
print('done')
