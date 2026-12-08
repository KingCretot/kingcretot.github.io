"""Dec 8, 2026 (Jonathan: "if this is the best move for her based on her progress then make it"):
Bristol's own-time reading on Lessons 10, 11, 13 and 15 moves from Pathways Grade 3 passages to Reading Foundations
decoding lessons. Grade-level text stays in class with Jonathan."""
import json
RF = 'https://readingfoundations.kingcretot.com/'
def L(n): return json.load(open(f'data/bristol_L{n:02d}.json'))
def dump(n, o): json.dump(o, open(f'data/bristol_L{n:02d}.json', 'w'), ensure_ascii=False, indent=1)
def rep(s, old, new):
    assert s.count(old) == 1, (old, s.count(old)); return s.replace(old, new)
# n: (task index, old url tail, old link text in task, old blurb, also index, new file, new title, new blurb, day)
SW = {
 10: (3, 'week14', 'Pathways Week 14 Reading: Why Did the Author Write It?', 'Tell why the author wrote the piece.', 0,
      'KCE_RF_U5L6_ShortVsLong', 'Short vs. Long', 'Tell short vowel words from long vowel words, like cap and cape.', 'Wednesday'),
 11: (3, 'week2', 'Pathways Week 2 Reading: Plot &amp; Conflict', 'Find the problem in the story and how it gets solved.', 1,
      'KCE_RF_U5L7_MagicSentences', 'Magic-e Sentences', 'Read sentences with magic e words smoothly.', 'Wednesday'),
 13: (5, 'week3', 'Pathways Week 3 Reading: Sequencing &amp; Story Structure', 'Tell the beginning, middle and end of a story.', 2,
      'KCE_RF_U5L8_MagicMaster', 'Magic-e Master', 'Show that you can read magic e words and sentences.', None),
 15: (2, 'week6', 'Pathways Week 6 Reading: The Storm in the Stockroom', 'Find how one thing that happens causes the next thing.', 0,
      'KCE_RF_U8L2_OUOW', 'ou / ow', 'Read words with ou and ow, like out and cow.', 'Wednesday'),
}
for n, (ti, wk, oldtxt, oldblurb, ai, f, title, blurb, day) in SW.items():
    d = L(n)
    old = f'<a href="https://kingcretot.github.io/KCE_Pathways_Curriculum/grade3/{wk}/reading.html" target="_blank"><b>{oldtxt}</b></a>. {oldblurb} Aim for 85.'
    new = f'<a href="{RF}{f}.html" target="_blank"><b>Reading Foundations: {title}</b></a>. {blurb} Aim for 90.'
    d['tasks'][ti] = rep(d['tasks'][ti], old, new)
    a = d['also'][ai]
    assert a['url'].endswith(f'grade3/{wk}/reading.html') and a.get('ela')
    a['label'] = f'Reading Foundations: {title}'; a['url'] = f'{RF}{f}.html'
    a['how'] = rep(rep(a['how'], oldblurb, blurb), 'Aim for 85 or more', 'Aim for 90 or more')
    if n == 10:
        d['teacher']['notes'] = rep(d['teacher']['notes'], 'the Pathways Week 14 reading are on Wednesday', 'the reading lesson (Reading Foundations: Short vs. Long) are on Wednesday')
    if n == 13:
        d['teacher']['notes'] = rep(d['teacher']['notes'], 'the Pathways Week 3 reading in the second week', 'Reading Foundations: Magic-e Master in the second week')
    dump(n, d)
print('done')
