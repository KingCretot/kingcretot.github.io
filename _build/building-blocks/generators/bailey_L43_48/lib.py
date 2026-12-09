"""Helpers for Bailey Lessons 43, 44 and 48 (Showcase, Field Guide show on Zoom, January-to-March review).
Generic helpers and the fixed project facts are imported (read only) from ../bailey_L37_39/lib.py.
Every number a student sees is computed in Python here or in the lesson script."""
import sys, os, json, re, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("lib39", os.path.join(os.path.dirname(HERE), "bailey_L37_39", "lib.py"))
_l = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_l)
for _k in dir(_l):
    if not _k.startswith("_") and _k not in ("save", "SW", "SPELL", "WORDS", "PROMO"): globals()[_k] = getattr(_l, _k)
assert (DINNER, CUPCAKES, FRIDAY, MUS, GLF, SATURDAY, PHOTOS, PACKS, PRINTS, TOTAL, LEFT) == (322, 56, 378, 108, 78, 186, 384, 8, 96, 660, 240)
# invented details from Lessons 31-33, reused
PASTA, GRILL = 19, 32
COOKIE_BAGS, COOKIES_EACH = 14, 15
PHOTO_BOXES, PHOTOS_EACH = 12, 48

def R(q, r): return RA(q, r)
def ft_in(inches):
    f, i = divmod(inches, 12); return f, i
def why_ft(inches):
    f, i = ft_in(inches)
    return f"12 inches make 1 foot. {inches} ÷ 12 = {f} R {i}, so {inches} inches = <b>{f} feet {i} inches</b>."
def rnd(n): return (n + 5) // 10 * 10
def est(a, b): return rnd(a) * rnd(b)

# ---- spelling: review words from the four project weeks ----
SPELL = {
 # week 1: y to i
 "carried": ("carry + ed", "A consonant comes before the y in carry, so change the y to i, then add -ed", "car"),
 "tried": ("try + ed", "A consonant comes before the y in try, so change the y to i, then add -ed", "tr"),
 "happiest": ("happy + est", "A consonant comes before the y in happy, so change the y to i, then add -est", "hap"),
 "families": ("family + es", "A consonant comes before the y in family, so change the y to i, then add -es", "fam"),
 "easier": ("easy + er", "A consonant comes before the y in easy, so change the y to i, then add -er", "eas"),
 "replied": ("reply + ed", "A consonant comes before the y in reply, so change the y to i, then add -ed", "rep"),
 "studying": ("study + ing", "The suffix is -ing, so keep the y. Never write two i's in a row", "stud"),
 "enjoyed": ("enjoy + ed", "A vowel (o) comes before the y in enjoy, so keep the y and add -ed", "enj"),
 # week 2: double, drop e, y to i
 "planning": ("plan + ing", "Plan has one short vowel and ends in one consonant, so double the n before -ing", "plan"),
 "budgeting": ("budget + ing", "No change: just add -ing. Say BUD-get: the loud part is the first part, so the t is not doubled", "budg"),
 "pricing": ("price + ing", "Drop the silent e in price before -ing", "pri"),
 "estimated": ("estimate + ed", "Drop the silent e in estimate before -ed", "est"),
 "copied": ("copy + ed", "Copy ends in a consonant and y, so change the y to i before -ed", "cop"),
 "hurried": ("hurry + ed", "Hurry ends in a consonant and y, so change the y to i before -ed. Keep both r's", "hur"),
 "shopping": ("shop + ing", "Shop has one short vowel and ends in one consonant, so double the p before -ing", "shop"),
 "deciding": ("decide + ing", "Drop the silent e in decide before -ing", "dec"),
 # week 3: Greek and Latin roots
 "transport": ("trans + port", "<i>Trans</i> means across and <i>port</i> means carry", "tra"),
 "export": ("ex + port", "<i>Ex</i> means out and <i>port</i> means carry", "exp"),
 "telephone": ("tele + phone", "<i>Tele</i> means far and <i>phone</i> means sound", "tele"),
 "photograph": ("photo + graph", "<i>Photo</i> means light and <i>graph</i> means write or draw", "pho"),
 "autograph": ("auto + graph", "<i>Auto</i> means self and <i>graph</i> means write", "aut"),
 "portable": ("port + able", "<i>Port</i> means carry and <i>-able</i> means can be", "port"),
 "telescope": ("tele + scope", "<i>Tele</i> means far and <i>scope</i> means look", "tele"),
 "paragraph": ("para + graph", "<i>Para</i> means beside and <i>graph</i> means write", "par"),
 # week 4: roots vis, aud, scrib/script, dict
 "visitor": ("visit + or", "The root <i>vis</i> means see. The ending is -or, not -er", "vis"),
 "vision": ("vis + ion", "The root <i>vis</i> means see", "vis"),
 "audience": ("aud + ience", "The root <i>aud</i> means hear. The ending is -ience", "aud"),
 "audible": ("aud + ible", "The root <i>aud</i> means hear. The ending is -ible", "aud"),
 "describe": ("de + scribe", "The root <i>scribe</i> means write", "des"),
 "inscription": ("in + script + ion", "The root <i>script</i> means write", "ins"),
 "dictate": ("dict + ate", "The root <i>dict</i> means say or tell", "dic"),
 "predict": ("pre + dict", "<i>Pre</i> means before and <i>dict</i> means say", "pre"),
}
def SW(word, clue=None, parts=False, z=False, fix=None):
    pr, rule, st = SPELL[word]
    why = f"<b>{pr}</b> = {word}. {rule}."
    no = f"Think of the parts: {pr}. Spell one part at a time."
    if fix:
        assert fix != word
        return F(f"This spelling word has a mistake: <b>{fix}</b>. Type it correctly: ____", [word], why, no, f"The parts are <b>{pr}</b>.")
    assert "____" in clue and word not in re.sub(r"<[^>]+>", "", clue).lower().split()
    q = clue + (f" &nbsp; ({pr})" if parts else "")
    d = F(q, [word], why, no, f"It starts with <b>{st}</b>.")
    if z: d["placeholder"] = ZP
    return d
def Z(item):
    return zoom([item])[0]

def save(L, promo):
    plan_ok(L["teacher"]["plan"], len(L["teach"]["slides"]))
    assert L["teacher"]["notes"].endswith(promo)
    for i, s in enumerate(L["teach"]["slides"]): assert s.get("notes"), i
    p = OUT + f"bailey_L{L['n']}.json"
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)
    print("saved", p, "teach", len(L["teach"]["slides"]), "after", len(L["slides"]), "practice", len(L["practice"]["questions"]))
