"""Dec 29, 2026: leftovers after the spring break move (Lesson 40 Packet now both pages on Tuesday of Lesson 41; Lesson 44
no longer a welcome back). Run once."""
import json
def fix(w, n, pairs):
    p = f'data/{w}_L{n:02d}.json'; s = json.dumps(json.load(open(p)), ensure_ascii=False)
    for o, nw in pairs:
        o2 = json.dumps(o, ensure_ascii=False)[1:-1]; n2 = json.dumps(nw, ensure_ascii=False)[1:-1]
        assert o2 in s, (w, n, o[:70]); s = s.replace(o2, n2)
    json.dump(json.loads(s), open(p, 'w'), ensure_ascii=False, indent=1)
fix('bristol', 42, [("(the Lesson 41 Practice and page 2 of the Lesson 40 Packet)", "(the Lesson 41 Practice and the Lesson 40 Packet, both pages)")])
fix('bailey', 41, [("<b>Tuesday night:</b> only page 2 of the Lesson 40 Packet.", "<b>Tuesday night:</b> only the Lesson 40 Packet, both pages.")])
fix('bailey', 42, [("page 2 of the Lesson 40 Packet", "the Lesson 40 Packet (both pages)")])
fix('bailey', 43, [("The last three are for your spring break project.", "The last three are about your Field Guide.")])
fix('bailey', 44, [("Welcome back, Editor!", "Great work, Editor!"),
                   ("How far did you read over the break? Show the page.", "How far did you read since Thursday? Show the page."),
                   ("you fixed your own pages. Welcome back.", "you checked every step."),
                   ("You showed a whole Field Guide, explained a measurement and an edit, and met the word <b>summary</b>.", "You measured and converted, checked an edit, and met the word <b>summary</b>.")])
fix('bristol', 44, [("Welcome back, Reporter! Great work!", "Great work, Reporter!")])
print('done')
