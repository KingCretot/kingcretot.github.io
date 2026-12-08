def sub(fn, pairs, allow_multi=()):
    s = open(fn).read()
    for a, b in pairs:
        assert a in s, (fn, a[:80])
        s = s.replace(a, b)
    open(fn, "w").write(s)
sub("l28.py", [("Mom buys <b>15 boxes</b> for the family reunion.", "Mom buys <b>15 boxes</b> for the school fair.")])
sub("l29.py", [
 ('F("Use long division: <b>836 ÷ 4</b> = ____", ["209"], "8 ÷ 4 = 2; 4 does not fit into 3, so write 0; 36 ÷ 4 = 9. <b>209</b>. Check: 209 × 4 = 836.", "After the hundreds, bring down the 3. Does 4 fit into 3? What do you write?", "The middle digit is 0.", None, LD(ld(836, 4, blank=True)))',
  'F("Use long division: <b>820 ÷ 4</b> = ____", ["205"], "8 ÷ 4 = 2; 4 does not fit into 2, so write 0; 20 ÷ 4 = 5. <b>205</b>. Check: 205 × 4 = 820.", "After the hundreds, bring down the 2. Does 4 fit into 2? What do you write?", "The middle digit is 0.", None, LD(ld(820, 4, blank=True)))'),
])
sub("l30.py", [
 ('''{"word": "reasoning", "pos": "noun", "emoji": "🧠", "meaning": "The thinking that explains why an answer is right.", "example": "Her <b>reasoning</b> was clear: 4 does not fit into 2, so the tens digit is 0."}''',
  '''{"word": "claim", "pos": "noun", "emoji": "📣", "meaning": "Something you say is true. A claim needs a reason or proof to back it up.", "example": "Her <b>claim</b> was that the quotient is 206, and her check proved it."}'''),
 ("Reasoning, defend and inspect are today's working words.", "Claim, defend and inspect are today's working words."),
 ('\\"What is the difference between an answer and the reasoning behind it?\\"",\n            "listen": "Bulk = a lot at once. The answer is the number; the reasoning is why the number is right."', '\\"What is the difference between a claim and a proof?\\"",\n            "listen": "Bulk = a lot at once. A claim is what you say is true; the proof is the reason that shows it."'),
 ('"right": ["to make every amount bigger by the same number of times", "important enough to make a real difference", "the thinking that explains why an answer is right",', '"right": ["to make every amount bigger by the same number of times", "important enough to make a real difference", "something you say is true",'),
 ('reasoning → the thinking that explains why an answer is right;', 'claim → something you say is true;'),
 ('reasoning, defend and inspect are today\'s working words."}', 'claim, defend and inspect are today\'s working words."}'),
 ('Seven new words, including <b>reasoning</b> and <b>defend</b>.', 'Seven new words, including <b>claim</b> and <b>defend</b>.'),
 ('(recipe card, with her note for the reunion)', '(recipe card, with her note for the cookout)'),
 ('(3) For the family reunion we are <b>making</b> 10 times as much,', '(3) For the neighborhood cookout we are <b>making</b> 10 times as much,'),
 ('SW("hoping", "We are ____ the rain stops before the reunion.", parts=False)', 'SW("hoping", "We are ____ the rain stops before the cookout.", parts=False)'),
 ('"text": "Grandma will <b>scale up</b> her recipe for the family reunion.', '"text": "Grandma will <b>scale up</b> her recipe for the neighborhood cookout.'),
 ('F("The reunion recipe is ____ times as much as one batch.", ["10", "ten"], "Sentence 3 says it: <i>we are making 10 times as much</i>.", "Find the sentence about the family reunion. How many times as much?")', 'F("The cookout recipe is ____ times as much as one batch.", ["10", "ten"], "Sentence 3 says it: <i>we are making 10 times as much</i>.", "Find the sentence about the neighborhood cookout. How many times as much?")'),
 ('One batch uses <b>12</b> strawberries. The reunion needs <b>120</b>.', 'One batch uses <b>12</b> strawberries. The cookout needs <b>120</b>.'),
 ('M("Which sentence <b>proves</b> that the reunion needs 250 ice cubes?"', 'M("Which sentence <b>proves</b> that the cookout needs 250 ice cubes?"'),
 ('"(3) For the family reunion we are making 10 times as much, so we need 30 lemons, 120 strawberries and 250 ice cubes.", "(6) Our budget for the fruit is $60."], 2,\n     "Sentence 3 gives the reunion amounts:', '"(3) For the neighborhood cookout we are making 10 times as much, so we need 30 lemons, 120 strawberries and 250 ice cubes.", "(6) Our budget for the fruit is $60."], 2,\n     "Sentence 3 gives the cookout amounts:'),
 ('"text": "Mom ordered the reunion supplies in bulk.', '"text": "Mom ordered the cookout supplies in bulk.'),
 ('SW("baked", "Type the spelling word: <i>Grandma ____ three peach pies for the reunion.</i>", parts=False)', 'SW("baked", "Type the spelling word: <i>Grandma ____ three peach pies for the cookout.</i>", parts=False)'),
 ('F("Dad\'s budget for dog food is <b>$624</b> for <b>3 months</b>, the same amount each month. How many dollars is that each month? ____", ["208", "208 dollars"], "624 ÷ 3 = <b>208</b>. Estimate: 600 ÷ 3 = 200. Check: 208 × 3 = 624.",', 'F("Dad\'s budget for dog food is <b>$627</b> for <b>3 months</b>, the same amount each month. How many dollars is that each month? ____", ["209", "209 dollars"], "627 ÷ 3 = <b>209</b>. Estimate: 600 ÷ 3 = 200. Check: 209 × 3 = 627.",'),
 ('"title": "Dividing 816 by 4", "text": "Put the steps in order for <b>816 ÷ 4</b>.",\n  "steps": ["Estimate: 800 ÷ 4 = 200.", "Divide the hundreds: 8 ÷ 4 = 2.", "Bring down the 1.", "4 does not fit into 1, so write 0 in the tens place.", "Bring down the 6 to make 16.", "Divide: 16 ÷ 4 = 4. The quotient is 204.", "Check: 204 × 4 = 816."]',
  '"title": "Dividing 2,418 by 6", "text": "Put the steps in order for <b>2,418 ÷ 6</b>.",\n  "steps": ["Estimate: 2,400 ÷ 6 = 400.", "6 does not fit into 2, so start with 24: 24 ÷ 6 = 4.", "Bring down the 1.", "6 does not fit into 1, so write 0 in the tens place.", "Bring down the 8 to make 18.", "Divide: 18 ÷ 6 = 3. The quotient is 403.", "Check: 403 × 6 = 2,418."]'),
 ('The 0 is written before the 6 comes down."', 'The 0 is written before the 8 comes down."'),
 ('F("Use long division: <b>457 ÷ 6</b> = ____ &nbsp; (use R for the remainder)", ["76 R 1", "76R1", "76 r 1", "76 remainder 1", "76 rem 1", "76 r1"], "457 ÷ 6 = 76 R 1. Check: 76 × 6 + 1 = 457.", "Go one step at a time: divide, multiply, subtract, bring down.", "Start: 6 does not fit in 4, so start with 45.", "like 12 R 3", LD(ld(457, 6, blank=True)))',
  'F("Use long division: <b>461 ÷ 6</b> = ____ &nbsp; (use R for the remainder)", ["76 R 5", "76R5", "76 r 5", "76 remainder 5", "76 rem 5", "76 r5"], "461 ÷ 6 = 76 R 5. Check: 76 × 6 + 5 = 461.", "Go one step at a time: divide, multiply, subtract, bring down.", "Start: 6 does not fit in 4, so start with 46.", "like 12 R 3", LD(ld(461, 6, blank=True)))'),
 ('(1) Flower pots: 6 boxes, 624 pots in all.', '(1) Flower pots: 7 boxes, 1,428 pots in all.'),
 ('"Estimate: 600 ÷ 6 = 100. Answer: 104 pots (check 104 × 6 = 624)."', '"Estimate: 1,400 ÷ 7 = 200. Answer: 204 pots (check 204 × 7 = 1,428)."'),
])
