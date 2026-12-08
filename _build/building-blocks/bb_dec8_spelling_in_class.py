"""Dec 8, 2026 (Jonathan: yes): Bristol's Lesson 18 spelling test moves inside the class lesson.
Jonathan reads the 8 words at Class slide 8 and she writes them on page 2 of the printed packet. No one at home reads a test."""
import json
D = 'data/'
def L(n): return json.load(open(f'{D}bristol_L{n:02d}.json'))
def dump(n, o): json.dump(o, open(f'{D}bristol_L{n:02d}.json', 'w'), ensure_ascii=False, indent=1)
def rep(s, old, new):
    assert s.count(old) == 1, (old, s.count(old)); return s.replace(old, new)
WORDS = 'beach, read, team, clean, moon, school, book, good'
SENT = ('1. beach: We played in the sand at the beach. 2. read: I like to read. 3. team: Our team won the game. 4. clean: My room is clean. '
        '5. moon: The moon is bright. 6. school: I learn at school. 7. book: This is my favorite book. 8. good: The cake tastes good.')

d = L(18)
d['card']['desc'] = rep(d['card']['desc'], 'Page 2 of the packet is a <b>spelling test Tia reads aloud</b> at home.',
                        'Her <b>spelling test</b> is inside the class lesson: Jonathan reads the words and she writes them.')
t = d['tasks']
t[5] = rep(t[5], 'On page 2, Mom reads the spelling test to you. Hold it up to the camera at Lesson 20 on Monday.',
           'You already did the spelling test on page 2 in class. Hold your packet up to the camera at Lesson 20 on Monday.')
p2 = d['packet']['pages'][1]
assert p2[0]['title'] == 'Part 3: Spelling test with Mom' and p2[2]['title'].startswith('✂')
p2[0]['title'] = 'Part 3: Spelling test (in class with Jonathan)'
p2[0]['directions'] = 'Jonathan reads each word, then the sentence, then the word again. Write the word.'
del p2[2]
T = d['teacher']
assert T['materials'][1].endswith('beach, read, dream, clean, school, food, book, look')
T['materials'][1] = 'The 10 oo cards from Lesson 17 (ask her to bring them, or make a set), plus 8 new index cards, face down, with the spelling test words: ' + WORDS
T['materials'][4] = 'Printed packet (2 pages): she writes the spelling test on page 2 in class (Class slide 8), then takes the packet home for the weekend.'
T['plan'][6] = {'time': '0:26–0:33', 'block': 'Spelling test', 'do': 'Class slide 8. You read the 8 test words with sentences; she writes each one on page 2 of her packet, then flips the cards to check. Record her score out of 8.'}
T['notes'] = rep(T['notes'], 'Page 2 of this packet is a spelling test Tia reads aloud (the word list is at the bottom of page 2, to fold back); it is on Sunday\'s line of the task list. Ask Tia to send a photo of page 2, or have Bristol show it at her next lesson.',
    'The spelling test is inside this class lesson (Class slide 8): you read the 8 words (' + WORDS + '), she writes them on page 2 of the packet, and you record her first-try score out of 8 in her Weekly Score Log. No one at home reads a test. The rest of the packet is on Sunday\'s line of the task list.')
s = d['teach']['slides'][7]
s['title'] = 'Spelling test'
s['text'] = 'Your teacher reads a word. You write it on page 2 of your packet!'
s['prompts'] = ['Listen to the word and the sentence.', 'Write the word on the line. Do not peek at the cards!', 'When all 8 are done, flip the cards. Did you spell each one right?']
s['notes'] = {
 'do': 'About 7 minutes. This is her spelling test for the week. The 8 word cards are face down on the table. She opens her printed packet to page 2, Part 3. Read each word, then its sentence, then the word again; she writes it on the line. After all 8, she flips the cards and checks each word herself. Record her first-try score out of 8. She rewrites any miss on the whiteboard. ' + SENT,
 'say': '"This is your spelling test. You are ready for it. Listen, think of the team, then write."',
 'listen': 'All 8 spelled right. For school, check s-c-h. For read, check ea (not red). For good and book, check oo.'}
w = d['teach']['slides'][15]['notes']
w['do'] = rep(w['do'], 'the Practice and the Packet (with the spelling test) are on the weekend.', 'the Practice and the rest of the Packet are on the weekend.')
w['say'] = rep(w['say'], ' On Sunday, Mom gives you a spelling test from your packet."', ' Your spelling test is already done!"')
w['listen'] = rep(w['listen'], 'She can name tonight\'s task and knows Mom reads the spelling test.', 'She can name tonight\'s task.')
dump(18, d)

d = L(17)
d['teacher']['notes'] = rep(d['teacher']['notes'], 'and a spelling list Tia reads aloud in the packet.', 'and her spelling test, which you give inside the class lesson.')
dump(17, d)
d = L(19)
d['teacher']['notes'] = rep(d['teacher']['notes'], 'the Lesson 18 Packet (with the spelling test Tia reads)', 'the Lesson 18 Packet (its spelling test was done in class at Lesson 18)')
dump(19, d)
d = L(20)
T = d['teacher']
assert 'spelling test' in T['materials'][3]
T['materials'][3] = 'At her home: the Lesson 18 Packet, to hold up to the camera at the start'
T['plan'][0]['do'] = rep(T['plan'][0]['do'], 'She holds up the Lesson 18 spelling test; check the 8 words.', 'She holds up the Lesson 18 Packet; check her sentence on page 2.')
n = d['teach']['slides'][0]['notes']
n['do'] = rep(n['do'], 'Then she holds page 2 of the Lesson 18 Packet (the spelling test) up to the camera: check the 8 words (beach, read, team, clean, moon, school, book, good) and write down any misses. If she does not have it, ask her to show it on Tuesday.',
              'Then she holds page 2 of the Lesson 18 Packet up to the camera: check her sentence in Part 4 (two spelling words, a capital letter and a period). If she does not have it, ask her to show it on Tuesday.')
dump(20, d)
print('done')

# --- Fixes from the independent review (Dec 8) ---
d = L(18)
s0 = d['teach']['slides'][0]['notes']
s0['do'] = rep(s0['do'], '8 more index cards face down (beach, read, dream, clean, school, food, book, look), the whiteboard, paper, a pencil and her book.',
               '8 more index cards face down in a row, numbered 1 to 8 on the back, in this order (' + WORDS + '), her printed Lesson 18 Packet, the whiteboard, paper, a pencil and her book.')
T = d['teacher']
T['materials'][1] = rep(T['materials'][1], '8 new index cards, face down, with the spelling test words: ', '8 new index cards, face down in a row and numbered 1 to 8 on the back, with the spelling test words in this order: ')
T['plan'][0]['do'] = rep(T['plan'][0]['do'], 'Cards, whiteboard, paper and book on the table.', 'Cards, printed packet, whiteboard, paper, pencil and book on the table.')
T['plan'][6]['do'] = 'Class slide 8. You read the 8 test words with sentences; she writes each one on page 2 of her packet. Mark her first-try score out of 8 for her Weekly Score Log, then she flips the cards and fixes any miss.'
s = d['teach']['slides'][7]
s['kick'] = 'Spelling test'
s['prompts'][2] = 'When all 8 are done, flip the cards. Write any word you missed the right way next to it.'
s['starters'] = ['I hear …', 'I need the … team.', 'I spelled it …']
s['notes']['do'] = ('About 7 minutes. This is her spelling test for the week. The 8 word cards stay face down in their row. She opens her printed packet to page 2, Part 3. '
    'Read each word, then its sentence, then the word again; she writes it on the line. After all 8, look at her page first and write her first-try score out of 8 on your copy for her Weekly Score Log. '
    'Then she flips the cards in order, checks each word herself, and writes the right spelling next to any miss, so the words she uses at home in Part 4 are spelled right. ' + SENT)
w = d['teach']['slides'][15]['notes']
w['do'] = rep(w['do'], 'Tell her Lesson 19 is Thursday, in person.', 'Hand her the packet to take home. Tell her Lesson 19 is Thursday, in person.')
d['tasks'][5] = rep(d['tasks'][5], 'do the <a href="packet-18.html">Lesson 18 Packet</a>. You already did the spelling test on page 2 in class. Hold your packet up to the camera at Lesson 20 on Monday.',
    'finish your paper <a href="packet-18.html">Lesson 18 Packet</a> from class: Parts 1, 2 and 4. You already did the spelling test (Part 3) in class. Hold your packet up to the camera at Lesson 20 on Monday.')
d['packet']['pages'][1][1]['directions'] = rep(d['packet']['pages'][1][1]['directions'], 'Use two words from your spelling test.', 'Use two words from your spelling test in Part 3.')
dump(18, d)
d = L(19)
d['teacher']['notes'] = rep(d['teacher']['notes'], 'page 2 of the Lesson 18 Packet (the spelling test).', 'page 2 of the Lesson 18 Packet (her sentence in Part 4).')
dump(19, d)
print('review fixes done')
