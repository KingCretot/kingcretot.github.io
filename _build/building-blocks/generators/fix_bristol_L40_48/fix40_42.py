"""Second-review fixes for Bristol Lessons 40-42. Run once: python3 fix40_42.py
Lessons 40-42 draw every item from one pool of how-to paragraphs. Where an unscored class or after-class item showed,
on the same day, the exact sentence that a scored Show What You Know question then asks for, the unscored item gets a
new paragraph here. The scored questions are not changed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import F

# ---------------- Lesson 40 ----------------
f = F(40)
# class slide 13 showed the food tub closing sentence that Show What You Know set 2, question 5 asks for that night
p = 'teach.slides[12].items[0]'
f.rep(p+'.q', 'First, open the new bag of food. Next, pour the food into the tub. Last, shut the lid tight. Now the food will stay fresh.',
      'First, put toothpaste on the brush. Next, brush up and down. Last, rinse with water. Now your teeth are clean!')
f.setv(p+'.choices', ['Here is how to play fetch with Cam.', 'The food tub is big.', 'Here is how to fill the food tub.'],
       ['Here is how to play fetch with Cam.', 'Teeth are white.', 'Here is how to brush your teeth.'])
f.rep(p+'.why', '<b>Here is how to fill the food tub.</b>', '<b>Here is how to brush your teeth.</b>')
f.save()

# ---------------- Lesson 41 ----------------
f = F(41)
# after-class slide 6 showed the fresh-water topic sentence that set 1, question 1 asks for a few slides later
p = 'slides[5].items[0]'
f.rep(p+'.q', 'Here is how to give the dogs fresh water. First, pour out the old water. Next, wash the bowl. Grandma has a red car. Last, fill the bowl with cool water. Now River and Cam have a fresh drink.',
      'Here is how to clean the bird bath. First, dump out the old water. Next, scrub the bath with a brush. Grandma has a red car. Last, fill it with fresh water. Now the birds can drink and splash!')
f.setv(p+'.choices', ['Next, wash the bowl.', 'Grandma has a red car.', 'Now River and Cam have a fresh drink.'],
       ['Next, scrub the bath with a brush.', 'Grandma has a red car.', 'Now the birds can drink and splash!'])
f.rep(p+'.why', 'That is not about giving the dogs fresh water.', 'That is not about cleaning the bird bath.')
# after-class slide 7 showed the shopping closing sentence (and named its topic sentence) that set 1, question 5 asks for
p = 'slides[6].items[0]'
f.rep(p+'.q', 'First, make a list at home. Next, find each thing on your list at the store. Last, pay and count your change. Now the dogs have all they need.',
      'First, get a damp rag. Next, wipe the crumbs into your hand. Last, rinse the rag in the sink. Now the table is clean!')
f.rep(p+'.why', '<b>Here is how to shop at Paws and Tails.</b>', '<b>It is easy to wipe the table.</b>')
# class slide 9 showed three sentences that sets 1, 2 and 3 ask for that night
p = 'teach.slides[8].items[0]'
f.rep(p+'.q', 'Here is how to give the dogs fresh water. First, fill the bowl with cool water. Next, wash the bowl. Last, pour out the old water. Now River and Cam have a fresh drink.',
      'It is easy to pack a lunch. First, zip the lunch bag shut. Next, add a snack and a drink. Last, make a sandwich. Now your lunch is ready to go!')
f.rep(p+'.why', 'You can not fill the bowl with cool water before you pour out the old water.', 'You can not zip the lunch bag shut before you make a sandwich.')
p = 'teach.slides[8].items[1]'
f.rep(p+'.q', 'Here is how to give River a treat. First, tell River to sit. Next, hold the treat in your flat hand. Last, let her take it and say Good girl.',
      'Here is how to put away clean socks. First, find two socks that match. Next, roll them up. Last, put them in the drawer.')
f.rep(p+'.why', '<b>River loves treat time!</b>', '<b>Now your socks are easy to find!</b>')
p = 'teach.slides[8].items[2]'
f.rep(p+'.q', 'First, get the bag by the door. Next, put in a ball and a water bowl. Last, zip the bag shut. Now you are ready for the park.',
      'First, get the rake. Next, rake the leaves into a pile. Last, put the pile in a bag. Now the grass is clear.')
f.rep(p+'.why', '<b>You can pack a bag for the park in three steps.</b>', '<b>You can rake the leaves in three steps.</b>')
# class slide 11 showed the closing sentence for River's bed that set 2, question 5 asks for that night
p = 'teach.slides[10].items[0]'
f.rep(p+'.q', 'First, shake out the blanket. Next, lay the blanket flat in the bed. Last, put her toy on top. Now River has a soft spot to sleep.',
      'First, lay a towel flat. Next, fold it in half two times. Last, put it on the stack. Now the towels are neat.')
f.setv(p+'.choices', ["It is easy to make River's bed.", 'Here is how to get River ready for a walk.', 'River has a bed.'],
       ['Here is how to fold the towels.', 'Here is how to get River ready for a walk.', 'Towels are soft.'])
f.rep(p+'.why', "<b>It is easy to make River's bed.</b>", '<b>Here is how to fold the towels.</b>')
f.rep('teach.slides[10].notes.listen', 'A fact about the dogs is not a topic sentence', 'A plain fact is not a topic sentence')
f.save()

# ---------------- Lesson 42 ----------------
f = F(42)
# class slide 6 named the fetch topic sentence that set 1, question 1 asks for that night
p = 'teach.slides[5].items[2]'
f.rep(p+'.q', 'First, show Cam the ball. Next, throw the ball across the yard. Last, clap when he brings it back. Fetch is a fun way for Cam to run!',
      'First, put a plate at each seat. Next, add a fork and a spoon. Last, set out the cups. Now the table is set for dinner.')
f.rep(p+'.why', '<b>Here is how to play fetch with Cam.</b>', '<b>You can set the table in three steps.</b>')
# after-class slide 6 showed the thank-you card closing sentence that set 2, question 5 asks for a few slides later
p = 'slides[5].items[0]'
f.rep(p+'.q', 'First, fold a sheet of paper in half. Next, draw River and Cam on the front. Last, write Thank you on the inside. Now your card is ready to give.',
      'First, get the broom. Next, sweep the dirt into a pile. Last, scoop the pile into the trash. Now the porch is clean!')
f.setv(p+'.choices', ['Here is how to give River a treat.', 'You can make a thank-you card for Dr. Reyes in three steps.', 'Dr. Reyes is the vet.'],
       ['Here is how to give River a treat.', 'It is easy to sweep the porch.', 'The porch is in front.'])
f.rep(p+'.why', '<b>You can make a thank-you card for Dr. Reyes in three steps.</b>', '<b>It is easy to sweep the porch.</b>')
# after-class slide 7 showed the after-a-walk topic sentence that set 2, question 1 asks for a few slides later
p = 'slides[6].items[1]'
f.rep(p+'.q', 'Here is what to do after a walk. First, give the dogs fresh water. Next, hang the leash on the hook by the door. Last, take off the leash. Now the dogs can rest.',
      'You can make toast in three steps. First, spread butter on the toast. Next, wait for it to pop up. Last, put the bread in the toaster. Now your toast is ready to eat!')
f.rep(p+'.why', 'You can not give the dogs fresh water before you take off the leash.', 'You can not spread butter on the toast before you put the bread in the toaster.')
f.save()
