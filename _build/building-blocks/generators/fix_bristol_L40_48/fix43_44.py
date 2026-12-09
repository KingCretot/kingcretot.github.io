"""Second-review fixes for Bristol Lessons 43-44. Run once: python3 fix43_44.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 43 ----------------
f = F(43)
# Lessons 40-42 teach that a topic sentence names the job and that a plain fact is a weak topic sentence
p = 'slides[11].sets[1][6]'
f.rep(p+'.visual.text', 'Cam needs fresh water each day. First', "Here is how to fill Cam's water bowl. First")
f.setv(p+'.choices[2]', 'Cam needs fresh water each day.', "Here is how to fill Cam's water bowl.")
f.rep(p+'.why', '<b>Cam needs fresh water each day.</b>', "<b>Here is how to fill Cam's water bowl.</b>")
p = 'slides[11].sets[2][6]'
f.rep(p+'.visual.text', 'Brushing River keeps her coat soft. First', 'It is easy to brush River. First')
f.setv(p+'.choices[0]', 'Brushing River keeps her coat soft.', 'It is easy to brush River.')
f.rep(p+'.why', '<b>Brushing River keeps her coat soft.</b>', '<b>It is easy to brush River.</b>')
# Then was taught in Lesson 40 (by Jonathan, not by her)
f.rep('teach.slides[11].notes.listen', 'If she taught Then in Lesson 41, tell her Then can take the place of Next.', 'Lesson 40 taught that Then can take the place of Next; accept it.')
# the guide, as Lesson 42 built it
f.rep('teach.slides[7].notes.listen', 'Page 4: a topic sentence, three steps in order and a closing sentence.',
      'Page 4: her how-to paragraph (a topic sentence, three steps in order and a closing sentence), the Good to know box with her when sentence, and the By the numbers box (2 + 3 = 5, 7 × 2 = 14, 2 × 2 = 4, 24 ÷ 4 = 6). The cover: the title, By Bristol, Vet: Dr. Reyes and the list of the four page titles.')
f.rep('teacher.notes', 'Page 4 How to Take Care of River and Cam, and the cover.',
      'Page 4 How to Take Care of River and Cam (her how-to paragraph, a Good to know box with one when sentence, and a By the numbers box: 2 + 3 = 5, 7 × 2 = 14, 2 × 2 = 4, 24 ÷ 4 = 6), and the cover (the title, By Bristol, Vet: Dr. Reyes and the list of the four page titles).')
# the Spring Field Guide, as the project page has it
f.setv('teach.slides[13].steps[4].text', 'You work in the <b>yard</b> and on <b>walks</b> with River and Cam, about <b>20 minutes</b> a day, <b>on your own</b>.',
       'You work in your <b>yard</b>, about <b>20 minutes</b> on a work day. Each page tells you what to do.')
f.setv('teach.slides[13].steps[5].text', 'At the end, you put on a <b>five-minute show</b> for Mom and Dad.',
       'On <b>Sunday, March 21</b>, you put on a short <b>show</b> for the family. On Monday, March 22, you show it to Jonathan on Zoom.')
f.setv('teach.slides[13].tip', 'Mom and Dad have two small jobs: answer your two interview questions, and watch your show!',
       'Mom or Dad answers your interview questions <b>1 and 2</b>. The family watches your show!')
f.rep('teach.slides[13].notes.do', "on the Weather Log she draws the sky each day; on the Plant Page she measures a leaf to the nearest inch; for Animal Watch she tallies animals for 10 minutes, and she turns the tally into a bar graph on the Animal Graph; she writes River and Cam's Page; for the Spring Interview she asks Mom or Dad two questions.",
      "on the Cover she draws the yard and writes her name next to Reporter; on the Weather Log she draws the sky each day and writes one word (sunny, cloudy, rainy or windy), and at the end she counts the sunny days and the other days; on the Plant Page she draws her plant, measures one leaf to the nearest inch and writes 2 sentences; for Animal Watch she makes tally marks for 10 minutes (Birds, Lizards, Bugs, Squirrels, Other); on the Animal Graph she colors a bar graph of her tally and answers 3 questions (most, fewest, how many more); on River and Cam's Page she does River's part (River's scoops for a day and for a week, how many steps River takes to cross the yard, and 3 sentences about River); for the Spring Interview she asks Mom or Dad questions 1 and 2 and writes a short answer for each.")
f.setv('teach.slides[13].notes.say', '"In your Pet Care Guide you were the author. In this one you are the Reporter. You do not need help. Each page tells you what to do."',
       '"In your Pet Care Guide you were the author. In this one you are the Reporter. Each page tells you what to do."')
f.rep('teach.slides[13].notes.listen', 'All that is asked of Mom and Dad is to answer her two interview questions and to watch the five-minute show at the end of the break.',
      'The project page gives the day-by-day plan, with a short family part on some days (a 10-minute family meeting on Saturday, March 13; a walk around the yard on plant day; sitting outside together for Animal Watch). Mom or Dad answers her interview questions 1 and 2, and the family watches a practice show on Sunday, March 21. Nothing in Lesson 44 depends on the show.')
f.rep('teacher.notes', "She is the Reporter: in the yard and on walks with River and Cam she counts, measures, sketches and writes a few sentences, on her own, about 20 minutes on a work day. It has 7 worksheet pages: Cover, Weather Log (she draws the sky each day), Plant Page (she measures a leaf to the nearest inch), Animal Watch (she tallies animals for 10 minutes), Animal Graph (a bar graph of her tally), River and Cam's Page (she writes it) and Spring Interview (she asks Mom or Dad two questions).",
      "She is the Reporter: in her yard she counts, measures, sketches and writes a few sentences, about 20 minutes on a work day. It has 7 worksheet pages: Cover (she draws the yard), Weather Log (she draws the sky each day and writes one word, then counts the sunny days), Plant Page (she draws her plant, measures one leaf to the nearest inch and writes 2 sentences), Animal Watch (she tallies animals for 10 minutes: Birds, Lizards, Bugs, Squirrels, Other), Animal Graph (a bar graph of her tally and 3 questions: most, fewest, how many more), River and Cam's Page (her part is River: scoops for a day and for a week, steps across the yard, and 3 sentences) and Spring Interview (she asks Mom or Dad questions 1 and 2).")
f.rep('teacher.notes', 'All that is asked of Mom and Dad is to answer the two interview questions and to watch a five-minute show at the end.',
      'The project page has the day-by-day plan, with a short family part on some days; Mom or Dad answers her interview questions 1 and 2, and the family watches a practice show on Sunday, March 21.')
f.save()

# ---------------- Lesson 44 ----------------
f = F(44)
f.rep('teach.slides[0].notes.listen', 'Ask how the five-minute show for Mom and Dad went', 'Ask how the practice show for the family on Sunday went')
# the worksheet says most, fewest, how many more; the Weather Log counts sunny days and other days (8 days)
f.setv('teach.slides[7].prompts[0]', 'Look at your <b>Animal Graph</b>. Which animal did you see the <b>most</b>? The <b>least</b>?', 'Look at your <b>Animal Graph</b>. Which animal did you see the <b>most</b>? The <b>fewest</b>?')
f.setv('teach.slides[7].prompts[1]', 'How many <b>more</b> of the most than the least?', 'How many <b>more</b> of the most than the fewest?')
f.setv('teach.slides[7].prompts[3]', 'Look at your <b>Weather Log</b>. Were there more sunny days or more cloudy days?', 'Look at your <b>Weather Log</b>. How many <b>sunny days</b> did you count? How many other days?')
f.setv('teach.slides[7].starters[3]', 'There were more … days.', 'I counted … sunny days and … other days.')
f.rep('teach.slides[7].notes.listen', 'Most and least read from the graph;', 'Most and fewest read from the graph (questions 1 to 3 on her Animal Graph page); sunny days plus other days make 8 days on the Weather Log;')
f.rep('teacher.plan[5].do', 'Most, least, how many more', 'Most, fewest, how many more')
f.setv('teach.slides[6].prompts[1]', "<b>River and Cam's Page:</b> read two sentences.", "<b>River and Cam's Page:</b> read two of your sentences about River.")
f.setv('teach.slides[6].starters[1]', 'River and Cam …', 'River …')
f.rep('teach.slides[6].notes.listen', 'she asked Mom or Dad two questions and wrote the answers', 'she asked Mom or Dad questions 1 and 2 and wrote a short answer for each')
f.rep('teacher.notes', "She was the Reporter: she drew the sky each day on the Weather Log, measured a leaf to the nearest inch, tallied animals for 10 minutes and made a bar graph, wrote River and Cam's Page, and asked Mom or Dad two interview questions.",
      "She was the Reporter: she drew the sky each day on the Weather Log, wrote one word for it and counted the sunny days; drew her plant, measured one leaf to the nearest inch and wrote 2 sentences; tallied animals for 10 minutes (Birds, Lizards, Bugs, Squirrels, Other); made a bar graph and answered 3 questions (most, fewest, how many more); did River's part of River and Cam's Page (River's scoops for a day and for a week, River's steps across the yard, and 3 sentences); and asked Mom or Dad interview questions 1 and 2.")
f.rep('teach.slides[14].notes.listen', 'Main idea: My page is mostly about River and Cam in spring. Detail: Cam likes to dig.', 'Main idea: My page is mostly about River in spring. Detail: River takes 20 steps to cross the yard.')
# main idea, said the way Lessons 45-47 teach it: a whole sentence (one or two words is the topic)
f.setv('slides[8].buckets', ['🐕 A walk with River', '🌼 Spring in the yard'], ['🐕 River goes for a walk.', '🌼 Spring comes to the yard.'])
f.setv('teach.slides[11].steps[2].text', 'Your <b>Plant Page</b> is mostly about one plant. That is its main idea.', 'What is your <b>Plant Page</b> mostly about? <b>It tells about one plant.</b> That is its main idea.')
f.rep('teach.slides[11].notes.listen', 'Mostly about: the animals she saw in ten minutes.', 'Mostly about, in a whole sentence: It tells about the animals I saw in ten minutes.')
f.setv('teach.slides[13].title', 'Which main idea does it tell about?', 'Which animal does it tell about?')
f.setv('teach.slides[13].done', 'Each detail tells more about one main idea!', 'Details that go together are all about one thing!')
f.rep('teach.slides[13].notes.listen', 'The details are all about one thing; that one thing is the main idea.',
      'The details are all about one thing (tomorrow she learns to call that the topic). The main idea is a whole sentence about it, like: The green anole is a small Florida lizard.')
f.rep('teacher.plan[8].do', 'details sorted under two main ideas', 'details sorted by the animal they tell about')
f.save()
