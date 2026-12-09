# Shared helpers and text bank for Bristol Lessons 45-47 (Main Idea and Key Details in nonfiction).
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = '/home/claude/bb-src/_build/building-blocks/data/'
SKILL = "Promotion skill this lesson moves: Nonfiction: text features, main idea and details."
BOOK = "In December she was reading <i>The Critter Club: Liz Learns a Lesson</i>; ask what she is reading now."

def F(q, answers, why, no, hint=None, ph="Type the word", visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in (answers if isinstance(answers, list) else [answers])], "why": why, "no": no}
    if hint: d["hint"] = hint
    d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d
def M(q, choices, a, why, no, visual=None):
    """choices[0] is the correct one; it is moved to index a. no = feedback for the wrong ones, in order."""
    assert len(no) == len(choices) - 1, q
    ch = list(choices[1:]); nn = list(no)
    ch.insert(a, choices[0]); nn.insert(a, None)
    assert len(set(ch)) == len(ch), ("duplicate choices", q, ch)
    d = {"q": q, "choices": ch, "a": a, "why": why, "no": nn}
    if visual: d["visual"] = visual
    return d
def PV(t): return {"kind": "passage", "text": t}
def BT(t, sub=None):
    d = {"kind": "bigtext", "text": t}
    if sub: d["sub"] = sub
    return d
def EM(t): return {"kind": "emoji", "text": t}
def box(t): return '<span style="display:block;border:2px solid #9aa3b2;border-radius:10px;padding:8px 12px;margin:6px 0 2px;font-size:17px;line-height:1.5">' + t + '</span>'
def pic(e, c): return '<br><span style="font-size:38px;line-height:1.3">' + e + '</span><br><i>' + c + '</i>'

# ---------------- text bank ----------------
# t title (also the heading) · e emoji · s sentences · main (default s[0]) · tp topic phrase · topic (answer list, three options)
# off = a sentence that is NOT in the text · nb = a sentence that does not belong · heads = (too small, off topic) wrong headings
# cap = (picture emoji, caption, question, answers, why, hint) · rec = (question, answers, hint)
T = {}
def add(k, t, e, s, tp, **kw):
    assert k not in T, k
    d = {"t": t, "e": e, "s": s, "tp": tp, "main": kw.pop("main", s[0])}; d.update(kw); T[k] = d

# ---- Lesson 45 ----
add("dig", "Cam and the Dirt", "🐕", ["Cam likes to dig.", "He digs in the sand.", "He digs in the mud.", "He digs by the fence."], "Cam",
    topic=(["dig", "digs", "digging"], ["dig", "swim", "nap"]), off="Cam likes to swim.", nb="Grandma has a red car.",
    rec=("Cam digs by the ____.", ["fence", "the fence"], "Read the last sentence."))
add("ants", "Ants", "🐜", ["Ants work as a team.", "They dig a nest in the dirt.", "They bring food back to the nest.", "They help each other lift big things."], "ants",
    topic=(["ants", "ant"], ["ants", "bees", "frogs"]), off="Ants can bite.", nb="River has a red ball.",
    rec=("Ants dig a nest in the ____.", ["dirt", "the dirt"], "Read the second sentence."))
add("toys", "River's Toys", "🧸", ["River has lots of toys.", "She has a red ball.", "She has a long rope.", "She has a soft duck."], "River's toys",
    topic=(["toys", "toy"], ["toys", "food", "baths"]), off="River likes to swim.", nb="Dad drives a truck.",
    rec=("River's rope is ____. Type <b>long</b>, <b>red</b> or <b>soft</b>.", ["long"], "Read the sentence about the rope."))
add("frogs", "Frogs", "🐸", ["A frog is a good jumper.", "It has strong back legs.", "It can jump far.", "It can jump from the grass into the pond."], "frogs",
    topic=(["frogs", "frog"], ["frogs", "fish", "ducks"]), off="A frog eats bugs.", nb="Mom made lunch.",
    rec=("A frog has strong back ____.", ["legs", "leg"], "Read the second sentence."))
add("garden", "Grandma's Garden", "🌱", ["Grandma grows food in her garden.", "She grows beans.", "She grows corn.", "She grows green peas."], "Grandma's garden",
    topic=(["garden", "the garden", "gardens"], ["garden", "kitchen", "store"]), off="Grandma likes to bake.", nb="Cam has a blue leash.",
    rec=("Grandma grows beans, corn and green ____.", ["peas", "pea"], "Read the last sentence."))
add("bees", "Bees", "🐝", ["Bees work hard.", "They fly to the flowers.", "They bring food back to the hive.", "They make honey."], "bees",
    topic=(["bees", "bee"], ["bees", "ants", "birds"]), off="Bees can sting.", nb="The pool is deep.",
    rec=("Bees bring food back to the ____. <i>(h _ v e)</i>", ["hive", "the hive"], "It is the home of the bees."))
add("dogpark", "The Dog Park", "🌳", ["The dog park is a fun place for dogs.", "Dogs can run with no leash.", "Dogs can meet new pals.", "Dogs can drink from a big bowl."], "the dog park",
    topic=(["park", "dog park", "the dog park", "the park", "parks"], ["park", "store", "beach"]), off="Cam is a big dog.", nb="Grandpa likes to fish.",
    rec=("At the dog park, dogs can run with no ____.", ["leash", "leashes"], "Read the second sentence."))
add("ducks", "Ducks", "🦆", ["A duck is made for the water.", "It has wide feet to help it swim.", "Its feathers keep it dry.", "It can dip its head down to find food."], "ducks",
    topic=(["ducks", "duck"], ["ducks", "frogs", "hens"]), off="A duck can quack.", nb="Bristol has a new book.",
    rec=("A duck has wide ____ to help it swim.", ["feet", "foot"], "Read the second sentence."))
add("kitchen", "Our Kitchen", "🍳", ["Our kitchen is a busy room.", "Mom cooks there.", "Dad makes lunch there.", "Bristol feeds the dogs there."], "the kitchen",
    topic=(["kitchen", "the kitchen", "kitchens"], ["kitchen", "yard", "car"]), off="The kitchen has a big window.", nb="A frog can jump far.",
    rec=("Who feeds the dogs in the kitchen? ____", ["Bristol"], "Read the last sentence."))
add("boxturtle", "The Box Turtle", "🐢", ["A box turtle's shell keeps it safe.", "The shell is hard.", "The turtle can pull its head and legs in.", "Then it can shut its shell like a box."], "box turtles",
    topic=(["turtles", "turtle", "box turtles", "box turtle"], ["turtles", "snails", "crabs"]), off="A box turtle eats bugs.", nb="Cam likes to dig.",
    rec=("A box turtle can shut its shell like a ____.", ["box", "a box"], "Read the last sentence."))
add("owls", "Owls", "🦉", ["Most owls hunt at night.", "Their big eyes see well in the dark.", "Their soft wings make almost no sound.", "They can hear a mouse in the grass."], "owls",
    topic=(["owls", "owl"], ["owls", "ducks", "bees"]), off="Owls sleep in a nest.", nb="Mom has a green cup.",
    rec=("An owl's big ____ see well in the dark.", ["eyes", "eye"], "Read the second sentence."))
# ---- Lesson 46 ----
add("feed", "Two Dogs, Two Bowls", "🥣", ["River and Cam do not eat the same.", "River eats 2 scoops of food a day.", "Cam eats 3 scoops a day.", "Cam eats more because he is bigger."], "how the dogs eat",
    heads=("Cam Is Big", "Bath Day"), off="The dogs eat at noon.", nb="The mail truck is white.",
    rec=("Who eats more food, River or Cam? ____", ["Cam"], "Read the last sentence."))
add("library", "The Library", "📚", ["The library is a good place to read.", "It has books on dogs.", "It has soft chairs.", "You can take books home."], "the library",
    mainp="The library is a nice place for readers.", heads=("Soft Chairs", "The Dog Park"), off="The library is far away.", nb="Cam likes to dig.",
    cap=("📖", "Bristol picks a book about dogs.", "Read the caption. What is Bristol's book about? ____", ["dogs", "dog", "about dogs"], "The caption says: Bristol picks a book about <b>dogs</b>.", "Read the words under the picture."),
    rec=("The library has soft ____.", ["chairs", "chair"], "Read the third sentence."))
add("squirrel", "Squirrels", "🐿️", ["A squirrel is a good climber.", "It has sharp claws to grip the tree.", "Its big tail helps it balance.", "It can leap from branch to branch."], "squirrels",
    mainp="A squirrel is good at climbing.", heads=("A Big Tail", "Birds in the Yard"), off="A squirrel hides nuts.", nb="Mom likes hot tea.",
    rec=("A squirrel's big ____ helps it balance.", ["tail"], "Read the third sentence."))
add("tree", "A Tree Helps the Yard", "🌳", ["A tree helps the yard in many ways.", "It gives us shade.", "Birds make nests in it.", "Its roots hold the dirt in place."], "trees",
    heads=("Bird Nests", "Rain in the Yard"), off="A tree can be very old.", nb="River eats 2 scoops a day.",
    rec=("A tree gives us ____ on a hot day.", ["shade"], "Read the second sentence."))
add("beach", "A Day at the Beach", "🏖️", ["There is a lot to see at the beach.", "Shells lie in the sand.", "Small crabs run to their holes.", "Birds hunt for fish in the waves."], "the beach",
    mainp="You can see many things at the beach.", heads=("Shells", "The Pool"), off="The sand is hot.", nb="The library has soft chairs.",
    cap=("🦀", "A crab digs a hole in the sand.", "Read the caption. What does the crab dig? ____", ["hole", "a hole", "holes"], "The caption says: A crab digs a <b>hole</b> in the sand.", "Read the words under the picture."),
    rec=("At the beach, birds hunt for ____ in the waves.", ["fish"], "Read the last sentence."))
add("bath", "Bath Day", "🛁", ["Saturday is bath day for the dogs.", "Mom fills the tub.", "Bristol gets the shampoo.", "Dad dries each dog with a towel."], "bath day",
    heads=("Dad's Towel", "Walk Time"), off="Cam hates the bath.", nb="A duck has wide feet.",
    rec=("Who gets the shampoo on bath day? ____", ["Bristol"], "Read the third sentence."))
add("butterfly", "Butterflies", "🦋", ["A butterfly gets its food from flowers.", "It lands on a bloom.", "It has a long tongue like a straw.", "It sips the sweet juice inside."], "butterflies",
    mainp="Flowers give a butterfly its food.", heads=("A Long Tongue", "Bees in the Hive"), off="A butterfly has four wings.", nb="Dad washed the truck.",
    cap=("🌼", "A butterfly sits on a yellow flower.", "Read the caption. What color is the flower? ____", ["yellow"], "The caption says: A butterfly sits on a <b>yellow</b> flower.", "Read the words under the picture."),
    rec=("A butterfly has a long tongue like a ____.", ["straw", "a straw"], "Read the third sentence."))
add("ears", "A Dog's Ears", "👂", ["A dog has very good ears.", "It can hear a truck far away.", "It can hear you open a bag of treats.", "It can hear sounds that you can not hear."], "a dog's ears",
    heads=("The Truck", "A Dog's Teeth"), off="A dog has a wet nose.", nb="Grandma grows corn.",
    rec=("A dog can hear a ____ far away.", ["truck", "a truck"], "Read the second sentence."))
add("oranges", "Oranges in Florida", "🍊", ["Orange trees grow well in Florida.", "They like warm days.", "They need lots of sun.", "They need rain too."], "orange trees",
    heads=("Rain", "Apples"), off="Orange juice is sweet.", nb="Cam has soft fur.",
    rec=("Orange trees need lots of ____. Type <b>sun</b>, <b>snow</b> or <b>sand</b>.", ["sun"], "Read the third sentence."))
add("snail", "A Snail's Shell", "🐌", ["A snail has a shell that helps it.", "The shell sits on its back.", "The snail can hide in the shell.", "The shell keeps its soft body safe."], "a snail's shell",
    mainp="A snail's shell helps the snail.", off="A snail eats plants.", nb="Bristol rode her bike.",
    cap=("🐌", "A snail leaves a wet trail on a leaf.", "Read the caption. What does the snail leave on the leaf? A wet ____.", ["trail", "a trail", "wet trail"], "The caption says: A snail leaves a wet <b>trail</b> on a leaf.", "Read the words under the picture."),
    rec=("A snail can ____ in its shell. Type <b>hide</b>, <b>run</b> or <b>fly</b>.", ["hide"], "Read the third sentence."))
add("jake", "Jake Next Door", "🐶", ["Jake is the dog next door.", "He lives with Mrs. Lane.", "He is small and tan.", "He likes to play with River and Cam."], "Jake",
    heads=("Small and Tan", "The Shop Cat"), off="Jake is ten years old.", nb="Bees make honey.",
    rec=("Jake lives with Mrs. ____.", ["Lane"], "Read the second sentence."))
add("spider", "Spider Webs", "🕷️", ["A spider uses its web to get food.", "The web is sticky.", "A bug flies into the web and gets stuck.", "Then the spider eats the bug."], "spider webs",
    heads=("A Stuck Bug", "Ants at Work"), off="A spider has eight legs.", nb="Grandpa has a boat.",
    rec=("A spider's web is ____. Type <b>sticky</b>, <b>soft</b> or <b>wet</b>.", ["sticky"], "Read the second sentence."))
add("pool", "Pool Rules", "🏊", ["Pool rules keep us safe.", "Walk by the pool. Do not run.", "Swim with a grown-up.", "Keep glass away from the pool."], "pool rules",
    mainp="Rules help us stay safe at the pool.", heads=("Glass", "Beach Fun"), off="The pool is cold.", nb="Bees make honey.",
    cap=("🏊", "Bristol swims with Dad.", "Read the caption. Who swims with Bristol? ____", ["Dad"], "The caption says: Bristol swims with <b>Dad</b>.", "Read the words under the picture."),
    rec=("By the pool you walk. You do not ____.", ["run"], "Read the second sentence."))
add("tell", "Dog Talk", "🐕", ["A dog can tell you things with no words.", "A wag can mean it is glad.", "A bark can mean a car is here.", "A whine can mean it wants to go out."], "how dogs tell us things",
    heads=("A Bark", "Dog Food"), off="A dog can learn tricks.", nb="The beach has shells.",
    rec=("A wag can mean a dog is ____. Type <b>glad</b>, <b>sad</b> or <b>mad</b>.", ["glad"], "Read the second sentence."))
# ---- Lesson 47 ----
add("heron", "The Heron Fishes", "🐟", ["A heron is good at catching fish.", "It stands still in the water.", "It waits and waits.", "Then it grabs a fish fast."], "herons",
    mainp="A heron is a good fisher.", off="A heron is a tall bird.", nb="Cam likes to dig.",
    cap=("🐟", "The heron grabs a fish with its long bill.", "Read the caption. The heron grabs the fish with its long ____.", ["bill", "beak"], "The caption says: The heron grabs a fish with its long <b>bill</b>.", "Read the words under the picture."),
    rec=("A heron stands ____ in the water. Type <b>still</b>, <b>up</b> or <b>fast</b>.", ["still"], "Read the second sentence."))
add("bats", "Bats at Night", "🦇", ["Bats are busy at night.", "They sleep in the day.", "They come out when it gets dark.", "They hunt bugs in the night sky."], "bats",
    heads=("Bugs", "Birds in the Morning"), off="Bats live in a cave.", nb="Mom has a new hat.",
    rec=("Bats sleep in the ____.", ["day", "the day", "daytime"], "Read the second sentence."))
add("hens", "Hens", "🐔", ["A hen is busy all day.", "She scratches the dirt to find bugs.", "She lays eggs.", "She sits on her nest to keep the eggs warm."], "hens",
    topic=(["hens", "hen"], ["hens", "cows", "pigs"]), off="A hen can not swim.", nb="The mail truck is white.")
add("raccoon", "The Raccoon", "🦝", ["It is easy to spot a raccoon.", "It has a black mask on its face.", "It has rings on its tail.", "It has front paws that work like hands."], "raccoons",
    mainp="A raccoon is easy to tell from other animals.", off="A raccoon eats trash.", nb="Grandma grows beans.",
    cap=("🦝", "A raccoon comes out at night.", "Read the caption. When does the raccoon come out? At ____.", ["night", "at night"], "The caption says: A raccoon comes out at <b>night</b>.", "Read the words under the picture."),
    rec=("A raccoon has rings on its ____.", ["tail"], "Read the third sentence."))
add("sun", "Be Safe in the Sun", "☀️", ["The Florida sun is strong, so be safe.", "Put on sunscreen.", "Wear a hat.", "Drink lots of water."], "sun safety",
    heads=("My Hat", "Rain Is Fun"), off="The sun sets at night.", nb="A hen lays eggs.",
    rec=("In the strong sun, drink lots of ____.", ["water"], "Read the last sentence."))
add("ladybug", "Ladybugs", "🐞", ["A ladybug helps the garden.", "It eats tiny bugs that hurt plants.", "It can eat a lot of them in one day.", "Then the plants can grow well."], "ladybugs",
    topic=(["ladybugs", "ladybug"], ["ladybugs", "spiders", "snails"]), off="A ladybug is red.", nb="Dad likes to fish.")
add("boat", "Grandpa's Boat", "⛵", ["Grandpa gets his boat set to fish.", "He packs the rods.", "He puts the life vests in.", "He brings a snack and cold drinks."], "Grandpa's boat",
    mainp="Grandpa packs his boat for a day of fishing.", off="Grandpa has a big truck.", nb="A hen lays eggs.",
    cap=("🎣", "Grandpa and Bristol fish on the lake.", "Read the caption. Where do Grandpa and Bristol fish? On the ____.", ["lake", "the lake"], "The caption says: Grandpa and Bristol fish on the <b>lake</b>.", "Read the words under the picture."),
    rec=("Grandpa puts the life ____ in the boat. <i>(v _ sts)</i>", ["vests", "vest"], "Read the third sentence."))
add("woodpecker", "The Woodpecker", "🌲", ["A woodpecker uses its bill like a tool.", "It taps on a tree to find bugs.", "It pecks a hole for its nest.", "It drums on wood to call to other woodpeckers."], "woodpeckers",
    heads=("A Hole", "Owls at Night"), off="A woodpecker has a red head.", nb="River has a soft bed.",
    rec=("A woodpecker taps on a tree to find ____.", ["bugs", "bug"], "Read the second sentence."))
add("cows", "Cows", "🐄", ["A cow eats most of the day.", "It eats grass in the field.", "It chews its food for a long time.", "It drinks a lot of water too."], "cows",
    topic=(["cows", "cow"], ["cows", "hens", "dogs"]), off="A cow can run fast.", nb="Jade has a new bike.")
add("crabs", "Crabs", "🦀", ["A crab's body helps it stay safe.", "It has a hard shell.", "It has two claws that can pinch.", "It can dig down in the sand to hide."], "crabs",
    mainp="A crab has ways to stay safe.", off="Crabs live in the sea.", nb="Mom made pancakes.",
    cap=("🦀", "This crab hides under a rock.", "Read the caption. Where does this crab hide? Under a ____.", ["rock", "a rock"], "The caption says: This crab hides under a <b>rock</b>.", "Read the words under the picture."),
    rec=("A crab has two ____ that can pinch.", ["claws", "claw"], "Read the third sentence."))
add("fireflies", "Fireflies", "✨", ["Fireflies light up the summer night.", "They come out when it gets dark.", "They glow as they fly.", "They blink to find each other."], "fireflies",
    heads=("When It Gets Dark", "Bees in the Sun"), off="Fireflies are bugs.", nb="Cam eats 3 scoops a day.",
    rec=("Fireflies ____ to find each other. Type <b>blink</b>, <b>sing</b> or <b>dig</b>.", ["blink"], "Read the last sentence."))
add("horses", "Horses", "🐴", ["A horse needs care each day.", "It needs hay and water.", "It needs a brush for its coat.", "It needs room to run."], "horses",
    topic=(["horses", "horse"], ["horses", "goats", "ducks"]), off="A horse can jump.", nb="The library has books.")
add("vet", "At the Vet", "🩺", ["Dr. Reyes helps keep dogs well.", "Dr. Reyes checks their teeth.", "Dr. Reyes looks in their ears.", "Dr. Reyes tells us how much to feed them."], "the vet",
    heads=("Teeth", "At the Store"), off="Dr. Reyes has a cat.", nb="A crab has two claws.",
    rec=("Dr. Reyes checks the dogs' ____ and looks in their ears.", ["teeth", "tooth"], "Read the second sentence."))
add("walk", "Walk Time", "🦮", ["River and Cam walk two times a day.", "They walk in the morning.", "They walk after dinner.", "They sniff each tree on the way."], "the dogs' walks",
    mainp="The dogs go for a walk two times each day.", heads=("Trees", "Bath Day"), off="The dogs walk to the store.", nb="A snail has a shell.",
    cap=("🦮", "Bristol holds River's leash.", "Read the caption. Bristol holds River's ____.", ["leash"], "The caption says: Bristol holds River's <b>leash</b>.", "Read the words under the picture."),
    rec=("How many times a day do River and Cam walk? ____", ["2", "two", "two times", "2 times"], "Read the first sentence."))
add("rain", "Rain Helps the Yard", "🌧️", ["Rain is good for the yard.", "It helps the grass grow.", "It fills the bird bath.", "It washes the dust off the leaves."], "rain",
    heads=("The Bird Bath", "A Hot, Dry Day"), off="Rain makes mud.", nb="Jake is a tan dog.",
    rec=("Rain fills the bird ____.", ["bath"], "Read the third sentence."))

# ---------------- passages ----------------
def pas(k, head=True, cap=False, nb=None, hide=False):
    d = T[k]; s = list(d["s"])
    if nb is not None: s.insert(nb, d["nb"])
    top = "<b>" + d["e"] + " " + ("Heading: ?" if hide else d["t"]) + "</b><br>" if (head or hide) else ""
    out = top + " ".join(s)
    if cap: out += pic(d["cap"][0], d["cap"][1])
    return out
def V(k, **kw): return PV(pas(k, **kw))
def cap1(s): return s[0].upper() + s[1:]

# ---------------- question makers (every question names its text, so no question text repeats) ----------------
def q_main(k, a, **pk):
    d = T[k]; small = d["s"][2] if d["main"] != d["s"][2] else d["s"][1]; good = d.get("mainp", d["main"])
    return M(f"What is <b>{d['t']}</b> <b>mostly</b> about?", [good, small, d["off"]], a,
             f"All the sentences tell about {d['tp']}. The main idea is: <b>{good}</b>",
             ["That is just one detail. What do <b>all</b> the sentences tell about?", "The text does not say that. Read it again."], V(k, **pk))
def q_topic(k, **pk):
    d = T[k]; ans, op = d["topic"]; pk.setdefault("head", False)
    return F(f"Who or what is this text about? That is its <b>topic</b>. Type <b>{op[0]}</b>, <b>{op[1]}</b> or <b>{op[2]}</b>. ____", ans,
             f"Every sentence is about {d['tp']}. The topic is <b>{ans[0]}</b>.", "Ask: who or what is every sentence about?",
             "Read the first sentence again. Who or what is it about?", visual=V(k, **pk))
def q_rec(k, **pk):
    d = T[k]; q, ans, hint = d["rec"]
    return F("Find the detail in <b>" + d["t"] + "</b>.<br>" + q, ans, f"The answer is <b>{ans[0]}</b>. It is a key detail from the text.",
             "Look back at the text. The answer is in one of the sentences.", hint, visual=V(k, **pk))
def q_mord(k, i, **pk):
    d = T[k]; s = d["s"][i]; ismain = (s == d["main"])
    return F(f"<b>{s}</b><br>In <b>{d['t']}</b>, is this sentence the main idea or a detail? Type <b>main idea</b> or <b>detail</b>. ____",
             ["main idea", "the main idea", "main", "idea"] if ismain else ["detail", "a detail", "details", "key detail", "a key detail"],
             ("This sentence tells what the <b>whole</b> text is about. It is the <b>main idea</b>." if ismain else
              f"This sentence tells one small thing about {d['tp']}. It is a <b>detail</b>."),
             "Does it tell about the whole text, or just one small part?", "The main idea is the big one. The details tell more about it.",
             ph="main idea or detail", visual=V(k, **pk))
def q_detail(k, i, a, **pk):
    d = T[k]
    return M(f"The main idea of <b>{d['t']}</b> is: <i>{d['main']}</i><br>Which <b>key detail</b> from the text tells more about it?", [d["s"][i], d["nb"], d["off"]], a,
             f"<b>{d['s'][i]}</b> It is in the text, and it tells more about {d['tp']}.",
             [f"That is not in the text, and it is not about {d['tp']}.", "That sentence is not in the text. A key detail comes from the text."], V(k, **pk))
def q_nb(k, a, at=2, **pk):
    d = T[k]; s = d["s"]; o1, o2 = (s[1], s[3])
    return M(f"One sentence in <b>{d['t']}</b> does <b>not belong</b>. Which one?", [d["nb"], o1, o2], a,
             f"<b>{d['nb']}</b> That sentence is not about {d['tp']}. It does not belong.",
             [f"That sentence tells about {d['tp']}. It belongs.", f"That sentence tells about {d['tp']}. It belongs."], V(k, nb=at, **pk))
def q_head(k, a):
    d = T[k]; small, off = d["heads"]
    return M(f"This text about {d['tp']} has no heading. Which <b>heading</b> fits it best?", [d["t"], small, off], a,
             f"<b>{d['t']}</b> fits the whole text. A good heading gives a hint about the main idea.",
             ["That fits just one sentence. A heading fits the <b>whole</b> text.", "The text is not about that. Read it again."], V(k, hide=True))
def q_cap(k):
    d = T[k]; e, c, q, ans, why, hint = d["cap"]
    return F("Look at the picture in <b>" + d["t"] + "</b>. " + q, ans, why, "The caption is the words under the picture. Read it again.", hint, visual=V(k, cap=True))

def nv(q):
    """drop the item's own passage (for slides that already show the text)"""
    q = dict(q); q.pop("visual", None); return q
add("deer", "Deer", "🦌", ["A deer can get away fast.", "It has long, strong legs.", "It can run fast.", "It can jump over a fence."], "deer",
    off="A deer eats leaves.", nb="Mom has a green cup.", rec=("A deer can jump over a ____.", ["fence", "a fence"], "Read the last sentence."))

# ---------------- spelling ----------------
SP = {"her": ("er", "h _ _"), "first": ("ir", "f _ _ st"), "turn": ("ur", "t _ _ n"), "girl": ("ir", "g _ _ l"), "fur": ("ur", "f _ _"), "bird": ("ir", "b _ _ d")}
SPUSED = set()
def spell(w, sent, frame=True):
    """sent has ____ where the word goes."""
    assert sent not in SPUSED and "____" in sent, sent
    SPUSED.add(sent); team, fr = SP[w]
    return F(sent + (f" <i>({fr})</i>" if frame else ""), [w], f"<b>{w}</b>: this word uses <b>{team}</b>. The teams er, ir and ur all say the same sound.",
             "Say the word slowly. Three teams say that sound: er, ir, ur. Which one is in this word?", f"The missing letters are {team[0]} and {team[1]}.")

# ---------------- output ----------------
def save(L):
    n = L["n"]; p = OUT + "bristol_L%d.json" % n
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    print("wrote", p, os.path.getsize(p))
