# Asserted edit of l43.py (coordinator change: the family prints the Field Guide worksheets at home; Jonathan shows the project page).
p='/home/claude/bb-src/_build/building-blocks/generators/bristol_L43_48/l43.py'; s=open(p).read()
R=[
('Keep the printed Spring Field Guide pages, the ruler and the small thing from outside (a leaf, a flower or a twig) out of sight until Class slide 14.',
 'Keep the ruler and the leaf out of sight until Class slides 14 and 15.'),
('''{"text": "Each day, go out in the <b>yard</b> or on a <b>walk</b> with River and Cam."}, {"text": "🔢 <b>Count</b> · 📏 <b>Measure</b> · ✏️ <b>Sketch</b> · 📝 <b>Write</b> a few sentences"},
            {"text": "You do it <b>on your own</b>, a little each day. Each page tells you what to do."}, {"text": "On the last day, you put on a <b>five-minute show</b> for Mom and Dad."}],
  "tip": "Mom and Dad have just one job: watch your show!",''',
 '''{"text": "It has <b>7 pages</b>: Cover, Weather Log, Plant Page, Animal Watch, Animal Graph, River and Cam's Page, Spring Interview."},
            {"text": "🔢 <b>Count</b> · 📏 <b>Measure</b> · ✏️ <b>Sketch</b> · 📝 <b>Write</b> a few sentences"},
            {"text": "You work in the <b>yard</b> and on <b>walks</b> with River and Cam, about <b>20 minutes</b> a day, <b>on your own</b>."},
            {"text": "At the end, you put on a <b>five-minute show</b> for Mom and Dad."}],
  "tip": "Mom and Dad have two small jobs: answer your two interview questions, and watch your show!",'''),
('"do": "Now bring out the printed Spring Field Guide pages and the ruler. Reveal one line at a time. Page through the printed pages with her so she sees that every day has the same four jobs. She writes her name on the first page.",',
 '"do": "Reveal one line at a time. Then open the Spring Field Guide project page from her course page (the Spring Field Guide card) and walk her through it on the screen, one worksheet at a time: on the Weather Log she draws the sky each day; on the Plant Page she measures a leaf to the nearest inch; for Animal Watch she tallies animals for 10 minutes, and she turns the tally into a bar graph on the Animal Graph; she writes River and Cam\'s Page; for the Spring Interview she asks Mom or Dad two questions. Show her the <b>Print the worksheets</b> button: the family prints the worksheets at home. Give her the ruler.",'),
('"listen": "Count, measure, sketch, write. A real place at home (with her book, on her desk). The only thing asked of Mom and Dad is to watch the five-minute show at the end of the break."',
 '"listen": "Count, measure, sketch, write. A real place at home (with her book, on her desk). All that is asked of Mom and Dad is to answer her two interview questions and to watch the five-minute show at the end of the break."'),
('You do not need help. Each page tells you what to do that day.','You do not need help. Each page tells you what to do.'),
('"do": "About 6 minutes, on plain paper (the printed pages stay clean for the break). Put the leaf, flower or twig in front of her.',
 '"do": "About 6 minutes, on plain paper. This is a practice run for the Plant Page. Put the leaf in front of her.'),
('"text": "Do the four jobs one time, right now, with the thing on the table."','"text": "Do the four jobs one time, right now, with the leaf on the table."'),
('Hand her the Field Guide pages and the ruler; they go in her project folder with the Pet Care Guide. The Pet Care Guide stays at home now: it is done.',
 'Show her the Print the worksheets button on the project page one more time, and make sure the ruler is in her project folder. The Pet Care Guide stays at home now: it is done.'),
('Friday: the Lesson 42 Packet. Then it is spring break:','Friday: the Lesson 42 Packet, and print your Field Guide worksheets. Then it is spring break:'),
('"The printed <b>Spring Field Guide</b> pages (print them from the spring break project page before class) and a 12-inch ruler she keeps for the break. You hand both to her today.",\n               "One small thing from outside for the practice page: a leaf, a flower or a twig",',
 '"The <b>Spring Field Guide</b> project page (the Spring Field Guide card on her course page). You open it on the screen and walk her through it. The family prints the worksheets at home with the Print the worksheets button.",\n               "A 12-inch ruler she keeps for the break, and one leaf from outside for the practice page",'),
('"do": "Class slides 14–15. Hand her the printed pages and the ruler. The four jobs of the Reporter; then one practice page on plain paper."',
 '"do": "Class slides 14–15. The Reporter and the four jobs; open the project page on the screen and walk her through the 7 worksheets and the Print the worksheets button; give her the ruler; then one practice page on plain paper."'),
('<b>The Spring Field Guide:</b> hand her the printed pages and the ruler today. She is the Reporter: each day of the break, in the yard and on walks with River and Cam, she counts, measures, sketches and writes a few sentences, on her own. The printed pages tell her what to do each day; today she only tries the four jobs one time on plain paper. The only thing asked of Mom and Dad is to watch a five-minute show at the end of the break. She presents the Field Guide to you on Zoom at Lesson 44.',
 '<b>The Spring Field Guide</b> runs from Saturday, March 13 to Sunday, March 21 (Saturday, March 20 is the first day of spring). She is the Reporter: in the yard and on walks with River and Cam she counts, measures, sketches and writes a few sentences, on her own, about 20 minutes on a work day. It has 7 worksheet pages: Cover, Weather Log (she draws the sky each day), Plant Page (she measures a leaf to the nearest inch), Animal Watch (she tallies animals for 10 minutes), Animal Graph (a bar graph of her tally), River and Cam\'s Page (she writes it) and Spring Interview (she asks Mom or Dad two questions). Today you open the project page on the screen and walk her through it, and she tries the four jobs one time on plain paper with a leaf. The family prints the worksheets at home with the Print the worksheets button on the project page (it is on her task list for Friday); give her a ruler to keep. All that is asked of Mom and Dad is to answer the two interview questions and to watch a five-minute show at the end. She shows the Field Guide to you on Zoom at Lesson 44.'),
('then the Field Guide and 15 minutes of reading a day.','and she prints her Field Guide worksheets; then the Field Guide and 15 minutes of reading a day.'),
('''           "Spring break is March 13–21.''','''           "Friday: print your <b>Spring Field Guide</b> worksheets. Use the <b>Print the worksheets</b> button on the project page.",
           "Spring break is March 13–21.'''),
]
for a,b in R:
    assert s.count(a)==1,a[:70]; s=s.replace(a,b)
open(p,'w').write(s); print("patched")
