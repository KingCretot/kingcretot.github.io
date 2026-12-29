"""Dec 29, 2026: fixes from the independent review of Lessons 17-48 (spring break move leftovers). Run once."""
import json, re
def path(w, n): return f'data/{w}_L{n:02d}.json'
def fix(w, n, pairs):
    s = json.dumps(json.load(open(path(w, n))), ensure_ascii=False)
    for o, nw in pairs:
        o2 = json.dumps(o, ensure_ascii=False)[1:-1]; n2 = json.dumps(nw, ensure_ascii=False)[1:-1]
        assert o2 in s, (w, n, o[:70]); s = s.replace(o2, n2)
    json.dump(json.loads(s), open(path(w, n), 'w'), ensure_ascii=False, indent=1)
def edit(w, n, fn):
    d = json.load(open(path(w, n))); fn(d); json.dump(d, open(path(w, n), 'w'), ensure_ascii=False, indent=1)

# projects page (Spring Field Guide)
p = 'projects.py'; s = open(p).read()
for o, nw in [("The girls present it at <b>Lesson 44 on Tuesday, March 23 (in person)</b>", "The girls show it at <b>Lesson 41 on Monday, March 22 (on Zoom)</b>"),
              ("Spring break, part 2 · Thu, Mar 18 – Tue, Mar 23", "Spring break, part 2 · Thu, Mar 18 – Mon, Mar 22"),
              ('("Tue, Mar 23", "Lesson 44 is in person. Pack the field guide to bring to the lesson.", "Show your pages and read them out loud.", "Show your pages and present.")',
               '("Mon, Mar 22", "Lesson 41 is on Zoom. Keep the field guide next to the computer.", "Show your pages to the camera and read them out loud.", "Show your pages to the camera and present.")')]:
    assert o in s, o[:60]; s = s.replace(o, nw)
open(p, 'w').write(s)
# plan.py week 15 topics and day names
p = 'plan.py'; s = open(p).read()
for o, nw in [('15: ("Showcase", "She presents her Pet Care Guide, then the Spring Field Guide", "#C9A84C", []),', '15: ("Showcase", "She presents her Pet Care Guide, then a first look at main idea", "#C9A84C", []),'),
              ('15: ("Showcase", "She presents her plan for the visit, then the Spring Field Guide", "#C9A84C", []),', '15: ("Showcase", "She presents her plan for the visit, then a first look at summarizing", "#C9A84C", []),'),
              ('15: ["Showcase","Showcase"]', '15: ["Showcase","Review"]')]:
    assert o in s, o[:60]; s = s.replace(o, nw)
open(p, 'w').write(s)

# Bailey L44
fix('bailey', 44, [("Welcome Back: The Field Guide Show", "Measure It, Then Sum It Up"),
    ("I can show my Field Guide, explain one measurement and one edit I made, and tell what belongs in a summary.", "I can measure and convert, explain an edit, and tell what belongs in a summary."),
    ("Today you showed your Field Guide on Zoom.", "Today you used your Editor tools on Zoom."),
    ("Over the break, I read up to …", "Since Thursday, I read up to …"),
    (" She will use it in the show.", ""), ("this is a warm-up after the break, not a test.", "this is a warm-up, not a test."),
    ("Saturday was the first day of spring.", "Saturday, March 20, was the first day of spring."),
    ("(a welcome-back mixed review and a first look", "(a mixed review and a first look")])
def b44(d):
    w = d['teacher']['watch']; x = [i for i in w if i.startswith('A page held too far from the camera')]; assert len(x) == 1; w.remove(x[0])
edit('bailey', 44, b44)
def a41w(d): d['teacher']['watch'].append('A page held too far from the camera or moving. "Hold it close and count to three." If it still cannot be read, she reads it out loud.')
edit('bailey', 41, a41w)
fix('bailey', 41, [("(write it down for slide 5)", "(write it down for slide 8)")])

# Bristol L44
fix('bristol', 44, [("Welcome Back: My Spring Field Guide", "Your Numbers and a First Look at Main Idea"),
    ("I can show my Field Guide and tell what a text is mostly about.", "I can use my Field Guide numbers and tell what a text is mostly about."),
    ("Welcome Back: On Your Own", "Your Numbers: On Your Own"), ("You showed your Field Guide today!", "You used your Field Guide numbers today!"),
    ("Welcome Back, Reporter!", "My Numbers and Main Idea"),
    ("and one sentence of her own about the break.", "and one sentence of her own about her Field Guide."),
    ("Then she says one sentence of her own about the break with when, because or but.", "Then she says one sentence of her own about her Field Guide with when, because or but."),
    ("\"Say one about your break.\"", "\"Say one about your Field Guide.\""),
    ("A because sentence about the break, with no comma", "A because sentence about her Field Guide, with no comma"),
    ("Which three spelling words are on the bottle?", "Which three words from your or list are on the bottle?"),
    ("About 4 minutes. She picks one page", "About 3 minutes. She picks one page")])
moved_watch = []
def b44w(d):
    w = d['teacher']['watch']; out = [i for i in w if i.startswith('Waving the page at the camera') or i.startswith('One-word answers about a page')]
    assert len(out) == 2, w[:3]; moved_watch.extend(out); d['teacher']['watch'] = [i for i in w if i not in out]
edit('bristol', 44, b44w)
def b41(d):
    w = d['teacher']['watch']; st = [i for i in w if i.startswith('Not writing Step 1 down')]; assert len(st) == 1; w.remove(st[0]); w.extend(moved_watch)
edit('bristol', 41, b41)
def b44w2(d): d['teacher']['watch'].append('Not writing Step 1 down in the two-step items. On Zoom, she holds her paper up after Step 1.')
edit('bristol', 44, b44w2)
fix('bristol', 41, [("Write down her numbers as she goes: the leaf in inches and each animal's tally. You use them on Class slide 11.",
                     "Write down her numbers as she goes: the leaf in inches and each animal's tally. Keep them for Lesson 44 (Mon Mar 29), Class slide 5."),
                    ("\"Last week you checked your math:", "\"Before the break you checked your math:"),
                    ("Check her Lesson 40 After-Class score and weekend work first.", "Check her Lesson 40 After-Class score and the Friday work first."),
                    ("About 6 minutes. She holds the page up to the camera and reads one sentence.", "About 3 minutes. She holds the page up to the camera and reads one sentence.")])
# Bristol L43 / L40
fix('bristol', 43, [(" Keep the ruler and the leaf out of sight until Class slides 14 and 15.", ""),
                    ("Which three spelling words are on the sign?", "Which three words from your or list are on the sign?")])
w43 = []
def b43(d):
    w = d['teacher']['watch']; x = [i for i in w if i.startswith('On the practice Field Guide page')]; assert len(x) == 1; w.remove(x[0]); w43.extend(x)
edit('bristol', 43, b43)
def b40(d): d['teacher']['watch'].extend(w43)
edit('bristol', 40, b40)
fix('bristol', 40, [("Nothing in Lesson 44 depends on the show.", "Nothing in Lesson 41 depends on the family's Sunday show."),
                    ("About 6 minutes. She shows you the page.", "About 3 minutes. She shows you the page."),
                    ("About 8 minutes. She picks one job", "About 7 minutes. She picks one job"),
                    ("Spring break starts this weekend.", "Spring break starts tomorrow."),
                    ("(March 12 to 21;", "(March 13 to 21;")])
fix('bailey', 40, [("this week she writes Page 4, My Plan for the Visit, on Tuesday.", "she writes Page 4, My Plan for the Visit, on Tuesday, March 23."),
                   ("6 minutes. She holds the book.", "3 minutes. She holds the book."),
                   ("Spring break starts this weekend.", "Spring break starts tomorrow."),
                   ("(March 12 to 21;", "(March 13 to 21;")])
fix('bailey', 41, [("6 minutes. She holds the book up, then reads from it.", "3 minutes. She holds the book up, then reads from it.")])
inch = []
def a43(d):
    w = d['teacher']['watch']; x = [i for i in w if i.startswith('In inches to feet')]; assert len(x) == 1; w.remove(x[0]); inch.extend(x)
edit('bailey', 43, a43)
def a40(d): d['teacher']['watch'].extend(inch)
edit('bailey', 40, a40)
# Bailey L18 momentum
fix('bailey', 18, [("\"What did you accomplish before the break?\" \"How did you keep your momentum over the break?\"", "\"What did you accomplish this month?\" \"How did you keep your momentum over the long weekend?\""),
                   ("Use <i>momentum</i> in a sentence about the break.", "Use <i>momentum</i> in a sentence about the long weekend.")])
# Bristol L20 wording
fix('bristol', 20, [("This week we remember Dr. King. You will read about him in this lesson.", "Today you read about Dr. King."),
                    ("\"On Monday, we remember Dr. King.\"", "\"Last Monday, we remembered Dr. King.\"")])
# Bailey L13 wrap-up
fix('bailey', 13, [("the Lesson 11 Practice and Packet, two Division Station lessons and one reading lesson (they are on your list).",
                    "the Lesson 11 Practice and Packet, the Lesson 13 Practice, two Division Station lessons and one reading lesson (they are on your list).")])
print('done')
