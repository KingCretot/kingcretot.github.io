"""Shared helpers for the second-review fix scripts (Ethan Lessons 14-16).
Every change is an exact, asserted replacement: the script stops if the text it expects is not there."""
import json, os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
def load(n):
    p = os.path.join(DATA, f"ethan_L{n}.json")
    return p, json.load(open(p, encoding="utf-8"))
def save(p, L):
    with open(p, "w", encoding="utf-8") as f: json.dump(L, f, ensure_ascii=False, indent=1)
def _walk(o, fn):
    if isinstance(o, dict):
        for k in list(o):
            if isinstance(o[k], str): o[k] = fn(o[k])
            else: _walk(o[k], fn)
    elif isinstance(o, list):
        for i in range(len(o)):
            if isinstance(o[i], str): o[i] = fn(o[i])
            else: _walk(o[i], fn)
def sub(L, old, new, count):
    """Replace old with new everywhere in the lesson; assert it occurs exactly `count` times."""
    seen = [0]
    def fn(s):
        c = s.count(old)
        if c: seen[0] += c; return s.replace(old, new)
        return s
    _walk(L, fn)
    assert seen[0] == count, f"expected {count} of {old[:70]!r}, found {seen[0]}"
def field(obj, key, old, new):
    """Replace one whole field after asserting its current value."""
    assert obj[key] == old, f"{key}: expected {old!r}, found {obj[key]!r}"
    obj[key] = new
def add_answers(q, first, extra):
    """Add accepted answers to a typed item after asserting which item it is."""
    assert q.get("type") == "fill" and q["answers"][0] == first, f"expected first answer {first!r}, found {q.get('answers')}"
    for a in extra:
        if a not in q["answers"]: q["answers"].append(a)
def check_slide(L):
    return next(s for s in L["slides"] if s["type"] == "check")
