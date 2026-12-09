# Bristol Lesson 43 (Thu Mar 11, in person, Showcase): she presents River and Cam's Pet Care Guide,
# mixed review of the four project weeks, launch of the spring break Field Guide.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from h import *
start(43)
SIGNV = PV(SIGN)
TRI = lambda a, b: {"kind": "triangle", "a": a, "b": b, "c": a * b}

# ---------------- how-to paragraphs (topic sentence, 3 steps, closing sentence) ----------------
class HT:
    def __init__(s, title, topic, steps, closing, em):
        s.title, s.topic, s.steps, s.closing, s.em = title, topic, steps, closing, em
        s.words = ["First", "Next", "Last"]
    def sents(s): return [s.topic] + [f"{w}, {t[0].lower() + t[1:]}" for w, t in zip(s.words, s.steps)] + [s.closing]
    def para(s): return PV(f"<b>{s.em} {s.title}</b><br>" + " ".join(s.sents()))
NAMES = {"Cam", "River", "Bristol"}
def ht_topic(p, pos):
    st = p.sents()
    return M(f"Read <b>{p.title}</b>. Which sentence is the <b>topic sentence</b>?", [st[0], st[2], st[4]], pos,
             f"The topic sentence comes first. It tells what the whole paragraph is about: <b>{st[0]}</b>",
             ["That is one of the steps. Which sentence tells what the whole paragraph is about?", "That is the closing sentence. It comes at the end. Which sentence comes first and tells what it is all about?"], p.para())
def ht_closing(p, pos):
    st = p.sents()
    return M(f"Read <b>{p.title}</b>. Which sentence is the <b>closing sentence</b>?", [st[4], st[0], st[3]], pos,
             f"The closing sentence comes last. It wraps up the paragraph: <b>{st[4]}</b>",
             ["That is the topic sentence. It comes first. Which sentence wraps it up at the end?", "That is the last step. The closing sentence comes after all the steps."], p.para())
def ht_word(p, letters, ask):
    """Steps shown with no order words, in mixed order. ask = index (0, 1, 2) of the step she must name the order word for."""
    order = letters                                   # e.g. [1, 2, 0] = shown order of step indexes
    lab = "ABC"; shown = "<br>".join(f"<b>{lab[i]}.</b> {p.steps[k]}" for i, k in enumerate(order))
    L = lab[order.index(ask)]; w = p.words[ask].lower()
    return F(f"These steps for <b>{p.title}</b> are mixed up.<br>{shown}<br>Which order word goes with step <b>{L}</b>? Type <b>first</b>, <b>next</b> or <b>last</b>. ____", [w, w + ","],
             "In order: " + " ".join(p.sents()[1:4]) + f" Step {L} gets <b>{w}</b>.",
             "Put the three steps in order in your head. What do you have to do before the others?", f"Step {lab[order.index(0)]} comes first.", "first, next or last")

H_BATH = HT("How to Give Cam a Bath", "A bath for Cam takes three steps.", ["Fill the tub with warm water.", "Wash Cam with dog shampoo.", "Dry him with a big towel."], "Now Cam is clean and soft!", "🛁")
H_FEED = HT("How to Feed River and Cam", "It is easy to feed River and Cam.", ["Get the two bowls.", "Put 2 scoops in River's bowl.", "Put 3 scoops in Cam's bowl."], "Now both dogs can eat!", "🥣")
H_WALK = HT("How to Walk River", "You can walk River in three steps.", ["Get the leash.", "Clip it on River.", "Walk with her on the path."], "River loves her walk!", "🐕")
H_WATER = HT("How to Fill the Water Bowl", "Cam needs fresh water each day.", ["Wash the bowl.", "Fill it with cold water.", "Set it on the mat."], "Now Cam has a cool drink!", "💧")
H_BRUSH = HT("How to Brush River", "Brushing River keeps her coat soft.", ["Get the dog brush.", "Brush her coat from head to tail.", "Give her a treat when you are done."], "Now River looks her best!", "🪮")
H_TREAT = HT("How to Give Cam a Treat", "Here is how to give Cam a treat.", ["Tell Cam to sit.", "Wait until he is still.", "Hand him one treat."], "Cam is a good boy!", "🦴")
H_FETCH = HT("How to Play Fetch", "Fetch is a fun game to play with Cam.", ["Show Cam the ball.", "Toss the ball across the yard.", "Say good boy when he brings it back."], "Cam can play fetch all day!", "🎾")

# ---------------- two-step problems (registry: none was used in Lessons 37-39) ----------------
c_t1 = mul_add("Bristol", 4, "toy", "brush"); c_t2 = mul_sub("Dad", 50, 4, "bowl")
c_note = add_sub("Grandma", 20, "brush", "leash")
c_q = half_eat("Cam", 8)
a_t = mul_add("Mom", 5, "treats", "leash")
a_m = mul_sub("Grandpa", 40, 5, "shampoo")
k1a, k1b = mul_add("Bristol", 3, "brush", "shampoo"), add_sub("Mom", 30, "leash", "toy")
k2a, k2b = mul_add("Bristol", 5, "toy", "leash"), add_sub("Dad", 30, "bowl", "treats")
k3a, k3b = mul_add("Bristol", 2, "leash", "bowl"), add_sub("Grandma", 20, "shampoo", "toy")
p_a, p_b, p_c = mul_sub("Mom", 40, 6, "treats"), walks(6, 4), mul_add("Dad", 4, "shampoo", "bowl")
pk_a, pk_b = mul_add("Bristol", 2, "brush", "shampoo"), mul_sub("Mom", 40, 4, "toy")

# ---------------- Show What You Know: 3 parallel sets, 2 questions for each project week ----------------
def checkset(sh, gr, th, nf, ta, tb, ht, hw):
    return [sh, gr, th, nf, ffinal(ta), tb, ht, hw]
set1 = checkset(
    f_share("Bristol packs <b>20</b> treats into <b>4</b> gift bags for her friends' dogs. Each bag gets the same number. How many treats go in each bag?", 20, 4, "treats"),
    f_groups("The dogs eat 5 scoops of food a day. A small bag holds <b>35</b> scoops. At <b>5</b> scoops a day, how many days does the bag last?", 35, 5, "days"),
    f_think(4, 9), m_notfam(5, 7, 2), k1a, mmist(k1b, 0, 1, "Grandpa"), ht_topic(H_WALK, 1), ht_word(H_WATER, [2, 0, 1], 1))
set2 = checkset(
    f_share("Dr. Reyes has <b>30</b> dog treats. She puts the same number in each of <b>5</b> jars. How many treats go in each jar?", 30, 5, "treats"),
    f_groups("Grandpa has <b>24</b> tennis balls for the dogs. He puts <b>3</b> balls in each can. How many cans does he fill?", 24, 3, "cans"),
    f_think(8, 7), m_notfam(4, 9, 0), k2a, mmist(k2b, 1, 2, "Dad"), ht_topic(H_WATER, 2), ht_word(H_BRUSH, [1, 2, 0], 2))
set3 = checkset(
    f_share("Dr. Reyes has <b>32</b> dog toys. She puts the same number in each of <b>4</b> baskets. How many toys go in each basket?", 32, 4, "toys"),
    f_groups("Bristol has <b>40</b> treats. She puts <b>8</b> treats in each small bag. How many small bags does she fill?", 40, 8, "bags"),
    f_think(6, 9), m_notfam(6, 8, 1), k3a, mmist(k3b, 0, 0, "Grandma"), ht_topic(H_BRUSH, 0), ht_word(H_WALK, [2, 1, 0], 0))

practice = [
    f_share("Mom has <b>28</b> dog treats. She shares them equally into <b>4</b> bags for the week. How many treats go in each bag?", 28, 4, "treats"),
    f_groups("Cam eats 3 scoops of food a day. A tub holds <b>27</b> scoops. At <b>3</b> scoops a day, how many days does the tub last for Cam?", 27, 3, "days"),
    F("Bristol has <b>17</b> treats. She puts <b>8</b> treats in River's bag and <b>8</b> in Cam's bag. How many treats are <b>left over</b>? ____", [17 - 2 * 8],
      f"2 × 8 = {2 * 8} treats go in the two bags. 17 − {2 * 8} = <b>{17 - 2 * 8}</b> is left over.", "Find how many treats go in the two bags in all. What is left?", f"The two bags hold {2 * 8} in all."),
    f_think(7, 9),
    m_notfam(3, 9, 1),
    F("One <b>dozen</b> is 12. Grandma has <b>4</b> dozen eggs. How many eggs is that? ____", [4 * 12], f"4 × 12 = 4 × 10 + 4 × 2 = 40 + 8 = <b>{4 * 12}</b> eggs.", "A dozen is 12. You need 4 groups of 12.", "4 × 10 = 40 and 4 × 2 = 8. Add them."),
    mop(p_a, 0, SIGNV),
    ffinal(p_a, pre="<b>Now solve it.</b> "),
    ffinal(p_b),
    ffinal(p_c),
    ht_closing(H_TREAT, 2),
    ht_word(H_FEED, [1, 0, 2], 0),
]

# ---------------- class lesson ----------------
GNOTE = "<b>A note from Grandma</b><br>Bristol,<br>I will take care of River and Cam on Saturday. Your guide will help me a lot! I did not know that Cam eats three scoops a day. I will stop at Paws and Tails for a new brush because Saturday is bath day. I can not wait to see the dogs.<br>Love, Grandma"
RUBRIC = "<b>🎤 Showcase stars</b><br>⭐ I use a <b>loud, clear voice</b>.<br>⭐ I speak in <b>whole sentences</b>.<br>⭐ I <b>explain one math page</b>: what I did and how I know it is right."
teach = [
 {"type": "hello", "title": "Showcase Day!", "text": "Your Pet Care Guide is <b>done</b>! 🎉<br>Today you <b>present</b> it. Then you get a new job for spring break.",
  "visual": {"kind": "emoji", "text": "🎤📘🐾"},
  "notes": {"do": "Set out on the table: her project folder (the cover and Pages 1 to 4 inside), the whiteboard and a marker, plain paper, a pencil, colored pencils and her book. Keep the ruler and the leaf out of sight until Class slides 14 and 15. Open the Class lesson on your laptop; she taps and types her own answers.",
            "say": "\"Four weeks ago you started a guide for anyone who takes care of River and Cam. Today it is done, and you are the author. Authors share their books.\"",
            "ask": "\"Who could use your guide? When would they need it?\"", "listen": "A real person and a real time: Grandma when she watches the dogs, a friend, Mom and Dad on a busy day."}},
 {"type": "talk", "kick": "Book Talk", "title": "Tell it like a reporter", "text": "Think about your chapter book.",
  "prompts": ["What happened in your chapter book since Tuesday?", "Read one sentence out loud, nice and slow.", "Be a <b>reporter</b>. Tell <b>who</b> did <b>what</b>, and <b>where</b>, in one whole sentence."],
  "starters": ["Since Tuesday, …", "My sentence is …", "In my book, … at the …"],
  "notes": {"do": "About 5 minutes. She shows you the page. In December she was reading <i>The Critter Club: Liz Learns a Lesson</i>; ask what she is reading now.",
            "ask": "\"Who did it? What did they do? Where?\"", "listen": "One whole sentence with a who, a what and a where from her own reading. Say: \"That is how a reporter talks. Remember that word. You will need it at the end of class.\""}},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell your guide words", "text": "These words are in your guide. Spell each one out loud. Then type it.",
  "items": [spell("bowl", "River eats from her blue ____."), spell("treat", "Cam sat still, so he got a ____."), spell("morning", "We walk the dogs each ____.")],
  "notes": {"do": "This week has no new list: the six words are review words from the four project weeks, and all six are words from her guide (bowl, treat, leash, yard, store, morning). She spells each word out loud, then types it herself. Then she writes the other three (leash, yard, store) on the whiteboard and underlines the team or the pair of letters in each. First, she writes any word she missed on Tuesday's spelling check (Lesson 42) one time.",
            "ask": "\"Which letters make the long o in bowl? The long e in treat and leash? What two letters do you hear in yard? In store and morning?\"",
            "listen": "ow; ea and ea; ar; or and or. Watch for bole, tret, lesh, yrd, stor and mornig."}},
 {"type": "tap", "kick": "Sentence Workshop", "title": "Pick the joining word", "text": "Read the sentence out loud with each word. Pick the one that makes sense.",
  "items": [M("____ the sun comes up, we walk the dogs.", ["When", "But", "So"], 1, "<b>When</b> tells the time it happens: When the sun comes up, we walk the dogs.",
              ["But shows a change. This sentence tells the time we walk. Try a new word.", "So tells what happens next. It can not start this sentence. Try a new word."]),
            M("Cam gets 3 scoops ____ he is the bigger dog.", ["because", "but", "so"], 0, "<b>because</b> tells why Cam gets more food.",
              ["But shows a change. Being bigger is the reason. Which word tells why?", "Read it out loud with so. Does it sound right? Which word tells why?"]),
            M("River ran to the door, ____ Cam stayed on his bed.", ["but", "because", "when"], 2, "<b>but</b> shows a change: River ran, and Cam did not.",
              ["Cam on his bed is not why River ran. Which word shows a change?", "Read it out loud with when. Which word shows that the two dogs did not do the same thing?"])],
  "notes": {"do": "She reads each sentence out loud with her pick before she taps. These are the joining words from the four project weeks: and, but, so (week 1), because (week 3), when (week 4). Then she says one sentence about her cover with two describing words (week 2).",
            "ask": "\"What does that word do in the sentence?\" \"Tell me about your cover with two describing words.\"",
            "listen": "When tells the time; because tells why; but shows a change. Her own: \"My cover has two happy, furry dogs.\" A comma goes between the two describing words when she writes it."}},
 {"type": "learn", "kick": "Get ready", "title": "Get ready to present", "text": "Good speakers get ready first. Check each one.",
  "steps": [{"text": "☑️ My pages are <b>in order</b>: cover, Page 1, Page 2, Page 3, Page 4."}, {"text": "☑️ I know my <b>first sentence</b>: \"My guide is called River and Cam's Pet Care Guide.\""},
            {"text": "☑️ I picked <b>one math page</b> to explain: Page 1, 2 or 3."}, {"text": "☑️ I will <b>stand tall</b> and hold each page so it can be seen."},
            {"text": "☑️ I will read <b>slow</b>, not fast."}],
  "tip": "It is OK to feel a little shy. Take one big breath, and start!",
  "notes": {"do": "Reveal one line at a time. She does each one for real: she takes the pages out of the folder and puts them in order, says her first sentence, and picks her math page.",
            "ask": "\"Which math page did you pick? Why that one?\"", "listen": "Page 1 (Feeding and Treats), Page 2 (Dog Facts by the Numbers) or Page 3 (The Shopping List), with a reason. Any of the three is fine."}},
 {"type": "learn", "kick": "Get ready", "title": "How Jonathan listens", "text": "Jonathan listens for three things. Each one is a star.", "visual": PV(RUBRIC),
  "steps": [{"text": "<b>Loud and clear</b> means River could hear you from across the yard."}, {"text": "<b>Whole sentences</b> have a who and a what."},
            {"text": "<b>Explain</b> means you tell what you did, step by step, and how you know it is right."}],
  "tip": "You wrote the guide. You know it best!",
  "notes": {"do": "Read the three stars with her. She says each one back in her own words. This is the showcase rubric from the teacher notes, in her words.",
            "ask": "\"Which star will be the easiest for you? Which one will you work on?\"", "listen": "She names one of each. Tell her you will not stop her while she presents; questions come at the end."}},
 {"type": "talk", "kick": "Get ready", "title": "A quick practice", "text": "Try the start one time. Then you do it for real.",
  "prompts": ["Stand up. Hold up your <b>cover</b>.", "Say your <b>first sentence</b>, loud and clear.", "Say <b>one</b> sentence about the math page you picked."],
  "starters": ["My guide is called …", "I made it for …", "On this page, I …"],
  "notes": {"do": "One minute, no more. She stands, holds up the cover and says two or three sentences. Give one tip only (louder, slower, or look up).",
            "ask": "\"Can you say that one more time, so River could hear it from the yard?\"", "listen": "A clear first sentence. If someone at home wants to watch the showcase, invite them in now; nothing depends on it."}},
 {"type": "talk", "kick": "Showcase", "title": "Present your Pet Care Guide", "text": "It is time! Stand up, take a breath, and share your guide. 🎤",
  "prompts": ["Show the <b>cover</b>. Read the title. Say who the guide is for.", "<b>Page 1:</b> Feeding and Treats. Read it out loud.", "<b>Page 2:</b> Dog Facts by the Numbers. Read it out loud.",
              "<b>Page 3:</b> The Shopping List. Read it out loud.", "<b>Page 4:</b> How to Take Care of River and Cam. Read your paragraph.", "<b>Explain</b> your math page: what you did and how you know it is right."],
  "starters": ["My guide is called …", "This page tells …", "First I … Then I …", "I know it is right because …"],
  "notes": {"do": "About 11 minutes. Turn the screen so she can see the list but you do not need it. She stands and presents the cover and all four pages, then explains one math page. Do not stop her or fix anything while she presents. Score her with the showcase rubric in the teacher notes (three lines, 0 to 2 each). Then ask one or two questions.",
            "ask": "After she is done: \"What does this number stand for?\" (point to one number on her math page) \"Which page are you most proud of? Why?\"",
            "listen": "Page 1: 2 + 3 = 5 scoops a day; 24 ÷ 2 = 12 treats for each dog; 12 ÷ 2 = 6 days. Page 2: the families 2, 7, 14 (walks), 3, 7, 21 (Cam's scoops) and 2, 12, 24 (treats). Page 3: 2 × 6 = 12, then 18 + 12 = 30; then her own pick and her change from $20. Page 4: a topic sentence, three steps in order and a closing sentence. Give one true, exact compliment for each star she earned."}},
 {"type": "tap", "kick": "Guide quiz", "title": "Page 1: What if more dogs come?", "text": "Your guide shares treats with <b>2</b> dogs. What if friends bring their dogs?", "visual": {"kind": "groups", "groups": 1, "each": 24, "emoji": "🦴", "label": "one bag: 24 treats"},
  "items": [f_share("Jade brings her dog. Now <b>3</b> dogs share the bag of <b>24</b> treats equally. How many treats does each dog get?", 24, 3, "treats"),
            f_share("Mia brings her dog too. Now <b>4</b> dogs share the <b>24</b> treats equally. How many treats does each dog get?", 24, 4, "treats"),
            f_groups("Bristol puts the <b>24</b> treats in small bags. She puts <b>6</b> treats in each bag. How many small bags does she fill?", 24, 6, "bags"),
            F("Bristol has <b>13</b> treats. She puts <b>6</b> treats in River's bag and <b>6</b> in Cam's bag. How many treats are <b>left over</b>? ____", [13 - 2 * 6],
              f"2 × 6 = {2 * 6} treats go in the two bags. 13 − {2 * 6} = <b>{13 - 2 * 6}</b> is left over.", "Find how many treats go in the two bags in all. What is left?", f"The two bags hold {2 * 6} in all.")],
  "notes": {"do": "Check her Lesson 42 After-Class score first. This starts the mixed review: one slide for each page of her guide. She types her own answers and may use paper.",
            "ask": "\"More dogs share the same bag. Does each dog get more treats or fewer?\" \"Is that one a share story or a make-groups story?\"",
            "listen": f"{24 // 3}; {24 // 4}; {24 // 6} bags; 1 left over. More dogs means fewer treats for each one. The first two are share stories (find how many each); the bags are a make-groups story (find how many groups)."}},
 {"type": "tap", "kick": "Guide quiz", "title": "Page 2: Fact families", "text": "Three numbers make four facts. Use the triangle.", "visual": TRI(3, 9),
  "items": [F(f"Cam eats <b>3</b> scoops a day. In <b>9</b> days he eats ____ scoops.", [3 * 9], f"Equal groups: 9 × 3 = <b>{3 * 9}</b>. The family is 3, 9, {3 * 9}.", "Each day is the same. That is equal groups, so multiply.", "Count by 3s nine times."),
            f_missing(3, 9), m_notfam(3, 8, 1), f_think(7, 6),
            F("One <b>dozen</b> is 12. Mom has <b>3</b> dozen eggs. How many eggs is that? ____", [3 * 12], f"3 × 12 = 3 × 10 + 3 × 2 = 30 + 6 = <b>{3 * 12}</b> eggs.", "A dozen is 12. You need 3 groups of 12.", "3 × 10 = 30 and 3 × 2 = 6. Add them.")],
  "notes": {"do": "She says all four facts of the family 3, 9, 27 out loud before she types the second answer. For the third item the triangle on the screen is 3, 9, 27; write 3, 8, 24 as a triangle on the whiteboard for her.",
            "ask": "\"Say the four facts.\" \"How does a times fact help you divide?\"",
            "listen": f"{3 * 9}; {9}; the fact that starts with the small number is not right (8 ÷ 24 = 3); {7}; {3 * 12}. Four facts: 3 × 9 = 27, 9 × 3 = 27, 27 ÷ 3 = 9, 27 ÷ 9 = 3."}},
 {"type": "tap", "kick": "Guide quiz", "title": "Page 3: Two steps", "text": "Read. Step 1. Write it down. Step 2. Check!", "visual": SIGNV,
  "items": [mfirst(c_t1, 2), S1(c_t1), S2(c_t1), ffinal(c_t2)],
  "notes": {"do": "She writes Step 1 on paper for both problems. The first one is led (what first, Step 1, Step 2). The second one she does alone.",
            "ask": "\"What number is hiding?\" \"How do you know your answer makes sense?\"",
            "listen": f"{c_t1.s1}, then {c_t1.s2}: ${c_t1.ans}. {c_t2.s1}, then {c_t2.s2}: ${c_t2.ans} left, and that is less than $50."}},
 {"type": "order", "kick": "Guide quiz", "title": "Page 4: Put the how-to in order", "text": "This how-to paragraph is mixed up. Tap the sentences in order.",
  "steps": H_BATH.sents(), "why": "Topic sentence first. Then the steps: <b>First</b>, <b>Next</b>, <b>Last</b>. The closing sentence comes at the end.",
  "hint": "Start with the sentence that tells what the whole paragraph is about. Then look for First.",
  "notes": {"do": "She reads each sentence out loud, then taps them in order and reads the whole paragraph back. Bath day is Saturday in her guide.",
            "ask": "\"Which one is the topic sentence? How do you know?\" \"Which words tell you the order?\" \"What is the closing sentence for?\"",
            "listen": "The topic sentence tells what the whole paragraph is about (a bath for Cam takes three steps). First, Next and Last are the order words. The closing sentence wraps it up. If she taught Then in Lesson 41, tell her Then can take the place of Next."}},
 {"type": "tap", "kick": "Read and prove", "title": "A note from Grandma", "text": "Grandma read your guide! Read her note. Find the sentence that <b>proves</b> each answer.", "visual": PV(GNOTE),
  "items": [M("What did Grandma <b>learn</b> from the guide? Which sentence <b>proves</b> it?", ["I did not know that Cam eats three scoops a day.", "I will take care of River and Cam on Saturday.", "I can not wait to see the dogs."], 1,
              "She <b>did not know</b> how much Cam eats. The guide told her.", ["That tells what she will do. It does not tell what she learned.", "That tells how she feels. It does not tell what she learned."]),
            M("Why will Grandma get a new brush? Which sentence <b>proves</b> it?", ["I will stop at Paws and Tails for a new brush because Saturday is bath day.", "Your guide will help me a lot!", "I will take care of River and Cam on Saturday."], 0,
              "The part after <b>because</b> tells why: Saturday is bath day.", ["That tells what she thinks of the guide. It does not tell about the brush.", "That tells when she will come. Look for the word brush."]),
            ffinal(c_note, pre="At the store: ")],
  "notes": {"do": "Echo reading: you read the note aloud first, one sentence at a time, and she reads it back. Then she reads each question and touches the sentence in the note before she taps. The last item is a two-step problem: she writes Step 1 on paper.",
            "ask": "\"Show me the sentence. Put your finger on it.\" \"Which page of your guide tells Grandma what Cam eats?\"",
            "listen": f"She touches the right sentence each time. Page 1 tells the scoops. {c_note.s1}, then {c_note.s2}: ${c_note.ans} left."}},
 {"type": "learn", "kick": "New project", "title": "Your spring break job: Reporter", "text": "Spring break starts this weekend. You have a new project: your <b>Spring Field Guide</b>! 🌼",
  "steps": [{"text": "A <b>field guide</b> is a book about things you find <b>outside</b>."}, {"text": "You are the <b>Reporter</b>. A reporter looks closely and tells what is <b>true</b>."},
            {"text": "It has <b>7 pages</b>: Cover, Weather Log, Plant Page, Animal Watch, Animal Graph, River and Cam's Page, Spring Interview."},
            {"text": "🔢 <b>Count</b> · 📏 <b>Measure</b> · ✏️ <b>Sketch</b> · 📝 <b>Write</b> a few sentences"},
            {"text": "You work in the <b>yard</b> and on <b>walks</b> with River and Cam, about <b>20 minutes</b> a day, <b>on your own</b>."},
            {"text": "At the end, you put on a <b>five-minute show</b> for Mom and Dad."}],
  "tip": "Mom and Dad have two small jobs: answer your two interview questions, and watch your show!",
  "notes": {"do": "Reveal one line at a time. Then open the Spring Field Guide project page from her course page (the Spring Field Guide card) and walk her through it on the screen, one worksheet at a time: on the Weather Log she draws the sky each day; on the Plant Page she measures a leaf to the nearest inch; for Animal Watch she tallies animals for 10 minutes, and she turns the tally into a bar graph on the Animal Graph; she writes River and Cam's Page; for the Spring Interview she asks Mom or Dad two questions. Show her the <b>Print the worksheets</b> button: the family prints the worksheets at home. Give her the ruler.",
            "say": "\"In your Pet Care Guide you were the author. In this one you are the Reporter. You do not need help. Each page tells you what to do.\"",
            "ask": "\"What are the four jobs?\" \"Where will you keep your pages so you can find them each day?\"",
            "listen": "Count, measure, sketch, write. A real place at home (with her book, on her desk). All that is asked of Mom and Dad is to answer her two interview questions and to watch the five-minute show at the end of the break."}},
 {"type": "talk", "kick": "Hands on", "title": "Try it: a practice page", "text": "Do the four jobs one time, right now, with the leaf on the table.",
  "prompts": ["🔢 <b>Count</b> something on it: points, parts or colors.", "📏 <b>Measure</b> it with the ruler. Say: It is <b>about</b> … inches long.", "✏️ <b>Sketch</b> it in one minute. Big and simple!", "📝 <b>Write</b> two whole sentences that tell what is true."],
  "starters": ["I counted …", "It is about … inches long.", "It is … and …", "I found it …"],
  "notes": {"do": "About 6 minutes, on plain paper. This is a practice run for the Plant Page. Put the leaf in front of her. Show her how to line one end up with the 0 on the ruler and read the nearest inch. She counts, measures, sketches for one minute by the clock and writes two sentences. Then she reads her practice page out loud, like a reporter.",
            "ask": "\"Which two inches is it between? Which one is closer?\" \"Is that sentence true? Could a reader check it?\"",
            "listen": "A count, a measure to the nearest inch with the word about (the same two questions she uses to round), a quick sketch and two whole sentences with capital letters and end marks, for example: \"The leaf has five points. It is about four inches long.\" The ruler goes home with her."}},
 {"type": "tap", "kick": "Quick check", "title": "Show me", "items": [f_share("Grandpa has <b>21</b> dog treats. <b>3</b> dogs share them equally. How many treats does each dog get?", 21, 3, "treats"), ffinal(c_q)],
  "notes": {"do": "On her own, no help. She may use paper. She types each answer.", "listen": f"{21 // 3}; {c_q.s1}, then {c_q.s2}: {c_q.ans} treats."}},
 {"type": "talk", "kick": "Wrap-up", "title": "Your plan for spring break", "text": "Your next lesson is Lesson 44. It is on Zoom, the Monday after spring break.",
  "prompts": ["What is the <b>first</b> thing you will do tonight?", "What are the <b>four jobs</b> of a Reporter?", "What will you look for <b>first</b> in your yard?"],
  "starters": ["First I will …", "A Reporter can …", "I want to find …"],
  "notes": {"do": "Turn the screen away for the first two questions. Then open the course page and show the task list. Show her the Print the worksheets button on the project page one more time, and make sure the ruler is in her project folder. The Pet Care Guide stays at home now: it is done.",
            "say": "\"Tonight: the After-Class Lesson and the Lesson 42 Practice. Friday: the Lesson 42 Packet, and print your Field Guide worksheets. Then it is spring break: your Field Guide a little each day, and 15 minutes of reading a day. I will see you on Zoom on Monday, March 22. Have your Field Guide next to you. I can not wait to see it.\"",
            "listen": "The After-Class Lesson first. Count, measure, sketch, write. A real thing she wants to find: a bird, a bug, a flower, a lizard."}},
]

# ---------------- after-class lesson ----------------
DTEXT = "<b>A text from Dad</b><br>Bristol, I read your guide at lunch. It is a big help. Now I know what to get at the store. I got one bag of food for the dogs. I will show the guide to Grandpa next."
slides = [
 {"type": "hello", "title": "Showcase: On Your Own", "text": "You shared your Pet Care Guide today! 🏆<br>Now show what you know from all four pages. Get paper and a pencil.", "visual": {"kind": "emoji", "text": "🏆📘🐾"}},
 {"type": "learn", "kick": "Remember", "title": "Four pages, four tools", "text": "Each page of your guide used one tool.", "visual": BT("➗ · 🔺 · 🛒 · 📝"),
  "steps": [{"text": "<b>Page 1:</b> share equally. That is <b>divide</b>: 24 ÷ 2 = 12."}, {"text": "<b>Page 2:</b> fact families. <b>Three</b> numbers make <b>four</b> facts."},
            {"text": "<b>Page 3:</b> two steps. Step 1, write it down, Step 2, check."}, {"text": "<b>Page 4:</b> a how-to. Topic sentence, steps in order, closing sentence."}],
  "tip": "Not sure? Think of the page in your guide!"},
 {"type": "talk", "kick": "Say it", "title": "Say it out loud", "text": "Say these out loud. You can tell your mom or dad, or River and Cam!",
  "prompts": ["Tell them <b>one thing</b> you said in your showcase.", "Tell them the <b>four jobs</b> of a Reporter.", "Tell them what you will look for <b>first</b> for your Field Guide."],
  "starters": ["In my showcase, I …", "A Reporter can …", "First I will look for …"]},
 {"type": "tap", "kick": "Word Workshop", "title": "Spell it", "text": "Read the clue. Type the word. No letters to help this time!",
  "items": [spell("leash", "You clip it on a dog for a walk. It is a ____.", frame=False), spell("yard", "It has grass and a fence. It is the back ____.", frame=False),
            spell("store", "You go there to shop. It is a ____.", frame=False), spell("bowl", "A dog eats from it. It is a ____.", frame=False)]},
 {"type": "tap", "kick": "Sentence Workshop", "title": "Pick the joining word", "text": "Read the sentence with each word. Pick the one that makes sense.",
  "items": [M("____ it is bath day, River hides under the bed.", ["When", "But", "So"], 0, "<b>When</b> tells the time it happens: When it is bath day, River hides.",
              ["But shows a change. It can not start this sentence. Try a new word.", "So tells what happens next. It can not start this sentence. Try a new word."]),
            M("We shut the gate ____ the dogs could run off.", ["because", "but", "when"], 2, "<b>because</b> tells why we shut the gate.",
              ["But shows a change. Which word tells why we shut the gate?", "Read it out loud with when. Which word tells why we shut the gate?"]),
            M("Cam loves his bath, ____ River does not.", ["but", "because", "when"], 1, "<b>but</b> shows a change: Cam loves it, and River does not.",
              ["River is not the reason Cam loves his bath. Which word shows a change?", "Read it out loud with when. Which word shows that the two dogs are not the same?"])]},
 {"type": "tap", "kick": "Page 1", "title": "Share it", "text": "Share equally means <b>divide</b>.",
  "items": [f_share("Mom has <b>16</b> treats. River and Cam share them equally. That is <b>2</b> dogs. How many treats does each dog get?", 16, 2, "treats"),
            f_groups("River eats 2 scoops of food a day. A small tub holds <b>18</b> scoops. At <b>2</b> scoops a day, how many days does the tub last for River?", 18, 2, "days"),
            F("Bristol has <b>11</b> treats. She puts <b>5</b> treats in River's bag and <b>5</b> in Cam's bag. How many treats are <b>left over</b>? ____", [11 - 2 * 5],
              f"2 × 5 = {2 * 5} treats go in the two bags. 11 − {2 * 5} = <b>{11 - 2 * 5}</b> is left over.", "Find how many treats go in the two bags in all. What is left?", f"The two bags hold {2 * 5} in all.")]},
 {"type": "sort", "kick": "Page 2", "title": "Which family?", "text": "Tap each fact. Then tap its family.", "buckets": ["🔺 4, 6, 24", "🔺 3, 8, 24"],
  "items": [{"text": f"24 ÷ 6 = {24 // 6}", "b": 0, "why": "It uses 4, 6 and 24.", "hint": "Which three numbers does it use?"}, {"text": f"3 × 8 = {3 * 8}", "b": 1, "why": "It uses 3, 8 and 24.", "hint": "Which three numbers does it use?"},
            {"text": f"24 ÷ 3 = {24 // 3}", "b": 1, "why": "It uses 3, 8 and 24.", "hint": "Which three numbers does it use?"}, {"text": f"6 × 4 = {6 * 4}", "b": 0, "why": "It uses 4, 6 and 24.", "hint": "Which three numbers does it use?"},
            {"text": f"24 ÷ 8 = {24 // 8}", "b": 1, "why": "It uses 3, 8 and 24.", "hint": "Which three numbers does it use?"}, {"text": f"24 ÷ 4 = {24 // 4}", "b": 0, "why": "It uses 4, 6 and 24.", "hint": "Which three numbers does it use?"}],
  "done": "24 is in both families. That is why a bag of 24 treats is easy to share!"},
 {"type": "tap", "kick": "Page 3", "title": "Mom's cart", "text": "Read the problem. Use the plan. Write Step 1 on your paper.", "visual": PV("<b>🛒 Mom's cart</b><br>" + a_t.q),
  "items": [mop(a_t, 1, bare=True), S1(a_t), S2(a_t), mmist(a_m, 0, 2, "Dad")]},
 {"type": "order", "kick": "Page 4", "title": "Put the how-to in order", "text": "This how-to paragraph is mixed up. Tap the sentences in order.",
  "steps": H_FEED.sents(), "why": "Topic sentence first. Then <b>First</b>, <b>Next</b>, <b>Last</b>. The closing sentence comes at the end.",
  "hint": "Start with the sentence that tells what the whole paragraph is about. Then look for First."},
 {"type": "tap", "kick": "Read and prove", "title": "A text from Dad", "text": "Read the text. Find the sentence that <b>proves</b> each answer.", "visual": PV(DTEXT),
  "items": [M("Dad used the shopping list in the guide. Which sentence <b>proves</b> it?", ["Now I know what to get at the store.", "I read your guide at lunch.", "I will show the guide to Grandpa next."], 1,
              "The shopping list tells <b>what to get at the store</b>.", ["That tells when he read it. It does not tell about shopping.", "That tells who will see it next. It does not tell about shopping."]),
            M("Who will see the guide after Dad? Which sentence <b>proves</b> it?", ["I will show the guide to Grandpa next.", "It is a big help.", "I got one bag of food for the dogs."], 2,
              "Dad will show it to <b>Grandpa</b> next.", ["That tells what Dad thinks of the guide. Who will see it next?", "That tells what Dad got. Who will see the guide next?"]),
            F("A bag of food is <b>$18</b>. Dad pays with a <b>$20</b> bill. How much change does he get? ____", [20 - PR["food"]], f"20 − 18 = <b>{20 - PR['food']}</b>. Dad gets ${20 - PR['food']} back.", "Change is the money you get back. Take the price away from $20.", "Count up from 18 to 20.")]},
 {"type": "recall", "kick": "Remember?", "title": "Numbers and tellers",
  "items": [f_round(47, 10), m_true(1208, 1280, 1),
            F("<i>I gave Cam a bath. My shirt got wet!</i><br>Is the teller <b>in</b> the story or <b>out</b> of the story? Type <b>in</b> or <b>out</b>. ____", ["in", "in the story"],
              "The clue words are <b>I</b> and <b>my</b>. The teller is <b>in</b> the story.", "Look for the clue words: I, me, my, we mean in. He, she, they mean out.", "Find the words I and my.", "in or out")]},
 {"type": "check", "title": "Show What You Know", "sets": [set1, set2, set3]},
]

# ---------------- packet ----------------
packet = {"title": "My Pet Care Guide: All Four Pages", "pages": [[
  {"title": "Part 1: Share it (Page 1)", "directions": "Share equally means divide. Write the answer.",
   "items": [{"type": "fill", "text": "1. Three dogs share 15 treats equally. Each dog gets ______ treats.", "lines": 0},
             {"type": "fill", "text": "2. Bristol has 30 treats. She puts 6 in each bag. She fills ______ bags.", "lines": 0}]},
  {"title": "Part 2: Fact family (Page 2)", "directions": "Write the four facts for the family <b>4, 7, 28</b>.",
   "items": [{"type": "fill", "text": "3. ____ × ____ = ____ &nbsp;&nbsp;&nbsp;&nbsp; ____ × ____ = ____", "lines": 0},
             {"type": "fill", "text": "4. ____ ÷ ____ = ____ &nbsp;&nbsp;&nbsp;&nbsp; ____ ÷ ____ = ____", "lines": 0}]},
  {"title": "Part 3: Two steps (Page 3)", "directions": "Write Step 1. Then write Step 2." + box(SIGN),
   "items": [{"type": "fill", "text": "5. Bristol buys 2 brushes and 1 bottle of shampoo. How much does she pay?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; $ ______", "lines": 0},
             {"type": "fill", "text": "6. Mom has $40. She buys 4 toys. How much does she have left?", "lines": 0},
             {"type": "fill", "text": "Step 1: ________________ &nbsp;&nbsp; Step 2: ________________ &nbsp;&nbsp; $ ______", "lines": 0}]}],
 [{"title": "Part 4: How-to (Page 4)", "directions": "These steps are mixed up. Write <b>First</b>, <b>Next</b> or <b>Last</b> on each line. " + H_FETCH.topic,
   "items": [{"type": "fill", "text": "7. __________, toss the ball across the yard.", "lines": 0},
             {"type": "fill", "text": "8. __________, say good boy when he brings it back.", "lines": 0},
             {"type": "fill", "text": "9. __________, show Cam the ball.", "lines": 0},
             {"type": "problem", "text": "10. Write a closing sentence for this how-to.", "lines": 1}]},
  {"title": "Part 5: Read and prove", "directions": "<b>Note from Grandma:</b> I used your guide today. I gave River two scoops of food. Cam got three scoops because he is bigger. The dogs and I had a good day.",
   "items": [{"type": "problem", "text": "11. Why did Cam get three scoops? Copy the sentence that proves it.", "lines": 1}]},
  {"title": "Part 6: Spell it", "directions": "Write a word from the word bank. One word is left over.",
   "items": [{"type": "bank", "words": ["bowl", "treat", "leash", "yard", "store", "morning"]},
             {"type": "fill", "text": "12. Clip the ____________ on Cam for his walk.", "lines": 0},
             {"type": "fill", "text": "13. River naps in the back ____________.", "lines": 0},
             {"type": "fill", "text": "14. We feed the dogs each ____________.", "lines": 0},
             {"type": "fill", "text": "15. Mom got dog food at the ____________.", "lines": 0},
             {"type": "fill", "text": "16. Fill the water ____________ to the top.", "lines": 0}]}]]}
key = [("1", f"{15 // 3} (15 ÷ 3 = {15 // 3})"), ("2", f"{30 // 6} (30 ÷ 6 = {30 // 6})"), ("3", f"4 × 7 = {4 * 7} and 7 × 4 = {4 * 7} (either order)"), ("4", f"{4 * 7} ÷ 4 = 7 and {4 * 7} ÷ 7 = 4 (either order)"),
       ("5", f"Step 1: {pk_a.s1}. Step 2: {pk_a.s2}. She pays ${pk_a.ans}."), ("6", f"Step 1: {pk_b.s1}. Step 2: {pk_b.s2}. She has ${pk_b.ans} left."),
       ("7", "Next"), ("8", "Last"), ("9", "First"), ("10", "Any whole sentence that wraps it up, for example: Cam can play fetch all day! or Now you know how to play fetch. Check the capital letter and the end mark."),
       ("11", "Cam got three scoops because he is bigger."), ("12", "leash"), ("13", "yard"), ("14", "morning"), ("15", "store"), ("16", "bowl (treat is left over)")]

teacher = {
 "objective": "Showcase day. Bristol presents River and Cam's Pet Care Guide (the cover and Pages 1 to 4) with a loud, clear voice and whole sentences, and she explains the math on one page. She gets ready with a checklist, then reviews the four project weeks, mixed: sharing equally and making equal groups (Page 1), fact families (Page 2), two-step word problems (Page 3) and the parts of a how-to paragraph (Page 4). She meets her spring break project, the Spring Field Guide, learns the four jobs of the Reporter (count, measure, sketch, write) and tries them one time. Showcase (after project week 4). In person: she taps and types her own answers.",
 "materials": ["The <b>Class lesson</b> open on your laptop or tablet (course page, code 9110); she taps and types her own answers",
               "Her project folder with the finished guide: the cover and Pages 1 to 4 (the cover and Page 4 were made in Lesson 42)",
               "The <b>Spring Field Guide</b> project page (the Spring Field Guide card on her course page). You open it on the screen and walk her through it. The family prints the worksheets at home with the Print the worksheets button.",
               "A 12-inch ruler she keeps for the break, and one leaf from outside for the practice page",
               "Plain paper, a pencil and colored pencils; whiteboard and marker; her book",
               "Anyone at home is welcome to watch the showcase. Nothing depends on them.",
               "The Lesson 42 Practice and Packet are on today's task list (Thursday night and Friday). The family prints the packet at home."],
 "plan": [
  {"time": "0:00–0:02", "block": "Hello", "do": "Class slide 1. Folder, whiteboard, paper and book on the table. Who could use her guide, and when?"},
  {"time": "0:02–0:07", "block": "Book Talk", "do": "Class slide 2. What she read since Tuesday; one sentence out loud; who did what and where, like a reporter."},
  {"time": "0:07–0:12", "block": "Word and Sentence Workshop", "do": "Class slides 3–4. Six review words from her guide (she types three and writes three); when, because and but; one sentence with two describing words."},
  {"time": "0:12–0:17", "block": "Get ready", "do": "Class slides 5–7. The checklist, the three showcase stars, and a one-minute practice of her first sentence."},
  {"time": "0:17–0:28", "block": "Showcase", "do": "Class slide 8. She presents the cover and Pages 1 to 4 and explains one math page. Score the rubric. Ask one or two questions at the end."},
  {"time": "0:28–0:40", "block": "Mixed review: the guide quiz", "do": "Class slides 9–12. Check her Lesson 42 After-Class score first. One slide for each page: sharing, fact families, two steps, how-to in order."},
  {"time": "0:40–0:44", "block": "Read and prove: a note from Grandma", "do": "Class slide 13. Echo reading: you read the note aloud first, she reads it back. She touches the sentence that proves each answer."},
  {"time": "0:44–0:54", "block": "Launch: the Spring Field Guide", "do": "Class slides 14–15. The Reporter and the four jobs; open the project page on the screen and walk her through the 7 worksheets and the Print the worksheets button; give her the ruler; then one practice page on plain paper."},
  {"time": "0:54–0:57", "block": "Quick check", "do": "Class slide 16. On her own. She types each answer."},
  {"time": "0:57–1:00", "block": "Wrap-up", "do": "Class slide 17. Show the task list: tonight, Friday, then spring break. Lesson 44 is Monday, March 22, on Zoom."}],
 "watch": ["Reading the pages too fast or into the paper. Before she starts, agree on a signal (you touch your ear) that means louder and slower. Do not stop her with words.",
           "Explaining a math page by only reading it. Ask at the end: \"What does this number stand for? How do you know it is right?\"",
           "More dogs, more treats each (24 ÷ 4 = 8, or adding). Ask: \"The bag is the same. Do 4 dogs get more or fewer than 2 dogs?\"",
           "A division fact that starts with a small number (8 ÷ 24 = 3). Say: \"The number you share goes first. It is the biggest one.\"",
           "Stopping after Step 1 on a two-step problem. Point to the question and have her read it again.",
           "Putting the closing sentence first in the how-to because it sounds exciting. Ask: \"Does it tell what the paragraph is about, or does it wrap it up?\"",
           "On the practice Field Guide page: a sentence that is a guess, not a fact (\"The leaf is sad\"). Say: \"A reporter tells what is true. What can you see or count?\"",
           "Spelling: bole, tret, lesh, yrd, stor, mornig."],
 "packet_key": [{"item": i, "answer": a} for i, a in key],
 "notes": "Today has two big moments: the showcase (Class slide 8) and the launch of the spring break project (Class slides 14 and 15). <b>Showcase rubric</b> (score each line 0, 1 or 2 and write the total out of 6 in her Weekly Score Log): 1. Loud, clear voice: you can hear every word without leaning in, and she reads slowly. 2. Complete sentences: she speaks in whole sentences when she tells about a page and when she answers your question. 3. She explains one math page: she tells what she did and how she knows it is right, not only what the page says. Anyone at home is welcome to watch; nothing depends on them. Fixed project facts used today: River eats 2 scoops a day and Cam, who is bigger, eats 3; treats come in bags of 24; bath day is Saturday; the store is Paws and Tails with its seven prices (toy $4, shampoo $5, bag of treats $6, brush $7, bowl $8, leash $9, bag of food $18). The guide pages: Page 1 Feeding and Treats (2 + 3 = 5; 24 ÷ 2 = 12; 12 ÷ 2 = 6 days), Page 2 Dog Facts by the Numbers (the families 2, 7, 14; 3, 7, 21; 2, 12, 24), Page 3 The Shopping List (2 × 6 = 12, then 18 + 12 = 30; her own pick and her change from $20), Page 4 How to Take Care of River and Cam, and the cover. The how-to review uses only what Lessons 40 to 42 teach: a topic sentence, three steps in order with order words, and a closing sentence. <b>The Spring Field Guide</b> runs from Saturday, March 13 to Sunday, March 21 (Saturday, March 20 is the first day of spring). She is the Reporter: in the yard and on walks with River and Cam she counts, measures, sketches and writes a few sentences, on her own, about 20 minutes on a work day. It has 7 worksheet pages: Cover, Weather Log (she draws the sky each day), Plant Page (she measures a leaf to the nearest inch), Animal Watch (she tallies animals for 10 minutes), Animal Graph (a bar graph of her tally), River and Cam's Page (she writes it) and Spring Interview (she asks Mom or Dad two questions). Today you open the project page on the screen and walk her through it, and she tries the four jobs one time on plain paper with a leaf. The family prints the worksheets at home with the Print the worksheets button on the project page (it is on her task list for Friday); give her a ruler to keep. All that is asked of Mom and Dad is to answer the two interview questions and to watch a five-minute show at the end. She shows the Field Guide to you on Zoom at Lesson 44. Homework: tonight the After-Class Lesson (it ends with Show What You Know on all four project weeks, 3 sets that rotate on retakes) and the Lesson 42 Practice; Friday the Lesson 42 Packet, which the family prints at home; and she prints her Field Guide worksheets; then the Field Guide and 15 minutes of reading a day. The Lesson 43 Practice and Packet are not on any task list: they are extra mixed review, there if she wants more over the break or if you want to assign them later. There is no new spelling list this week; the six words are review words from her guide. The class text is read with echo reading: you read each sentence aloud first, she reads it back. What she reads on her own tonight is short, with words she can sound out. If she scores under 85 on Show What You Know, note which page the misses come from; Lesson 44 (Monday, March 22, on Zoom) has a short mixed review where you can go back to it, and she retakes it (new set) that night. Promotion skill this lesson moves: Division facts, Multiplication facts through 12 × 12, Two-step word problems, and Write a paragraph that explains a topic (a mixed review of the four project weeks).",
}

L = {"student": "bristol", "n": 43, "title": "Showcase: My Pet Care Guide", "goal": "I can present my Pet Care Guide and explain my math.",
 "card": {"desc": "<b>Showcase day.</b> Bristol presents River and Cam's Pet Care Guide, the cover and all four pages, with a loud, clear voice and whole sentences, and she <b>explains the math</b> on one page. Then a guide quiz reviews the four project weeks: sharing equally, fact families, two-step problems and the how-to paragraph. She also gets her spring break project, the <b>Spring Field Guide</b>: she is the Reporter who counts, measures, sketches and writes a little each day."},
 "win": "You are an author and a math star! 🏆📘",
 "slides": slides, "practice": {"intro": "Three tries on each one. Only your first try counts. Use paper. Think of the page in your guide!", "questions": practice},
 "packet": packet, "teacher": teacher,
 "tasks": ["Thursday night: do the <a href=\"lesson-43.html\">After-Class Lesson</a>. Finish with <b>Show What You Know</b>.",
           "Thursday night: do the <a href=\"practice-42.html\">Lesson 42 Practice</a>. Try to get 85 or more.",
           "Friday: print and do the <a href=\"packet-42.html\">Lesson 42 Packet</a>, pages 1 and 2.",
           "Friday: print your <b>Spring Field Guide</b> worksheets. Use the <b>Print the worksheets</b> button on the project page.",
           "Spring break is March 13–21. Do your <b>Spring Field Guide</b> a little each day and read <b>15 minutes</b> a day.",
           "Lesson 44 is <b>Monday, March 22, on Zoom</b>. Have your Field Guide next to you."],
 "also": [], "teach": {"slides": teach}, "ra_noq": True}
save(L)
