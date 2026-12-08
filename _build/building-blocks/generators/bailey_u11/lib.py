import json, re
OUT = "/home/claude/bb-src/_build/building-blocks/data/"
PROMO = "Promotion skill this lesson moves: Place value: how a digit’s value changes."
ZP = "Say it. Jonathan types."
def N(n, *extra):
    s = f"{n:,}"; out = [s]
    if "," in s: out.append(str(n))
    return out + list(extra)
def F(q, answers, why, no, hint=None, ph=None, visual=None):
    d = {"type": "fill", "q": q, "answers": [str(a) for a in answers], "why": why, "no": no}
    if hint: d["hint"] = hint
    if ph: d["placeholder"] = ph
    if visual: d["visual"] = visual
    return d
def M(q, choices, a, why, no, visual=None):
    assert len(no) == len(choices) and no[a] is None and all(x for i, x in enumerate(no) if i != a), q
    d = {"q": q, "choices": choices, "a": a, "why": why, "no": no}
    if visual: d["visual"] = visual
    return d
def P(text): return {"kind": "passage", "text": text}
def BT(text, sub=None):
    d = {"kind": "bigtext", "text": text}
    if sub: d["sub"] = sub
    return d
def LD(text): return {"kind": "longdiv", "text": text}
NAMES = ["Millions", "Hundred<br>Thousands", "Ten<br>Thousands", "Thousands", "Hundreds", "Tens", "Ones"]
def PV(rows, cols=None):
    """rows: list of (label, number or string of digits/spaces). Place value chart to millions."""
    strs = [(lab, str(n)) for lab, n in rows]
    w = cols or max(len(s) for _, s in strs)
    names = NAMES[7 - w:]
    lab = any(l for l, _ in strs)
    th = 'style="font-size:12px;line-height:1.15;padding:5px 6px"'
    h = '<div style="overflow-x:auto"><table class="pv"><tr>' + ('<th ' + th + '></th>' if lab else '')
    for i, x in enumerate(names):
        h += '<th ' + th + '>' + x + '</th>'
    h += '</tr>'
    for l, s in strs:
        s = s.rjust(w)
        h += '<tr>' + ('<td style="font-size:15px;padding:4px 8px;border:none;text-align:right">' + l + '</td>' if lab else '')
        for ch in s:
            h += '<td style="font-size:28px;padding:6px 10px;min-width:26px">' + (ch if ch != ' ' else '&nbsp;') + '</td>'
        h += '</tr>'
    return {"kind": "svg", "svg": h + '</table></div>'}
def ld(dividend, divisor, steps=None, bring=False, q=None, rem=False, blank=False):
    """Long division layout like the exemplars. steps = number of divide-multiply-subtract cycles shown
    (None = all). bring=True also shows the next number after bringing down. q = override quotient string."""
    D = str(dividend); off = len(str(divisor)) + 3
    head = f"{divisor} ) {D}"; bar = " " * (off - 1) + "_" * (len(D) + 1)
    first = next(i for i in range(len(D)) if int(D[:i + 1]) >= divisor)
    if blank: return "\n" + bar + "\n" + head
    lines = []; qd = ""; r = int(D[:first]) if first else 0; done = 0
    total = len(D) - first
    if steps is None: steps = total
    last_end = None
    for i in range(first, len(D)):
        cur = r * 10 + int(D[i]); end = off + i
        if done >= steps:
            if bring:
                s = (str(r) if (r or True) else "") + D[i]
                lines.append(s.rjust(end + 1))
            else:
                lines.append(str(r).rjust(off + i))
            break
        if i > first:
            s = str(r) + D[i]
            lines.append(s.rjust(end + 1))
        d = cur // divisor; prod = d * divisor; qd += str(d)
        p = "-" + str(prod)
        lines.append(p.rjust(end + 1)); lines.append(("-" * len(p)).rjust(end + 1))
        r = cur - prod; done += 1; last_end = end
    else:
        lines.append(str(r).rjust(last_end + 1))
    if done == steps and done == total and len(lines) and not lines[-1].strip().isdigit():
        lines.append(str(r).rjust(last_end + 1))
    qs = qd if q is None else q
    ql = " " * (off + first) + qs + ((" R" + str(r)) if rem and done == total else "")
    return ql + "\n" + bar + "\n" + head + ("\n" + "\n".join(lines) if lines else "")
def passage_items(items, text):
    for it in items: it["visual"] = P(text)
    return items
def zoom(items):
    for it in items:
        if it.get("type") == "fill": it["placeholder"] = ZP
    return items
SPELL = {
 "saving": ("save", "ing", "sav", "It means keeping money to use later."),
 "hoping": ("hope", "ing", "hop", "One p. (<i>Hopping</i>, with two p's, means jumping.)"),
 "making": ("make", "ing", "mak", "It means putting something together."),
 "baked": ("bake", "ed", "bak", "Only one e: the e in -ed."),
 "shared": ("share", "ed", "sha", "Only one e: the e in -ed."),
 "dividing": ("divide", "ing", "div", "It means splitting into equal groups."),
 "placing": ("place", "ing", "pla", "It means putting something in its spot."),
 "valuable": ("value", "able", "val", "It means worth a lot."),
}
def SW(word, clue=None, parts=True, z=False, fix=None):
    b, s, st, extra = SPELL[word]
    why = f"<b>{b} + {s}</b> = {word}. Drop the silent e in <i>{b}</i> before -{s}. {extra}"
    if fix:
        q = f"This spelling word has a mistake: <b>{fix}</b>. Type it correctly: ____"
        return F(q, [word], why, "Say the base word and the suffix out loud. What happens to the silent e?", f"{b} + {s}: drop the e in <i>{b}</i>, then add -{s}.")
    q = clue + (f" &nbsp; ({b} + {s})" if parts else "")
    d = F(q, [word], why, f"Start with <i>{b}</i>. Drop the silent e. Then add -{s}.", f"It starts with <b>{st}</b>.")
    if z: d["placeholder"] = ZP
    return d
def save(L):
    json.dump(L, open(OUT + f"bailey_L{L['n']}.json", "w"), ensure_ascii=False, indent=1)
