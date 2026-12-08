import re, json, sys, html
from playwright.sync_api import sync_playwright
B = "/home/claude/bb-src/_build/building-blocks/"
src = open(B + "build.py").read()
m = re.search(r'PACKET_CSS\s*=\s*"""(.*?)"""', src, re.S)
CSS = m.group(1)
def item(it):
    t = it["type"]; s = '<div class="it">'
    if it.get("text"): s += f'<div class="t">{it["text"]}</div>'
    if t in ("problem", "write", "fill"): s += '<div class="ln"></div>' * int(it.get("lines", 1 if t == "fill" else 3))
    elif t == "choice": s += "".join(f'<span class="opt">{o}</span>' for o in it["options"])
    elif t == "bank": s += '<div class="bank"><b>Word bank:</b> ' + "".join(f"<span>{w}</span>" for w in it["words"]) + "</div>"
    return s + "</div>"
def render(L):
    P = L["packet"]; out = ""
    for i, pg in enumerate(P["pages"], 1):
        out += '<div class="pg"><div class="ph"><span class="wm">KingCretot <b>Experience</b> · Building Blocks</span><span class="nd">Name<span></span>Date<span class="d"></span></span></div>'
        if i == 1: out += f'<div class="pt">{P["title"]}</div><div style="font-size:14px;color:#555">Lesson {L["n"]} · Thursday, January 14 · Your task list says which page to do and when.</div>'
        for sec in pg:
            out += f'<div class="sec"><h3>{sec["title"]}</h3>' + (f'<p class="dir">{sec["directions"]}</p>' if sec.get("directions") else "") + "".join(item(it) for it in sec["items"]) + "</div>"
        out += f'<div class="pf">KingCretot Experience, LLC · PO Box 2322, Arcadia, FL 34265 · Page {i} of 2</div></div>'
    return "<!doctype html><html><head><meta charset=utf-8><link rel=stylesheet href='file:///home/claude/bb-src/_build/building-blocks/assets/bb.css'>" + (CSS if "<style" in CSS else f"<style>{CSS}</style>") + "</head><body>" + out + "</body></html>"
with sync_playwright() as p:
    b = p.chromium.launch()
    for n in sys.argv[1:]:
        L = json.load(open(f"{B}data/bristol_L{n}.json"))
        f = f"/tmp/pk/p{n}.html"; open(f, "w").write(render(L))
        pg = b.new_page(viewport={"width": 1100, "height": 900}); pg.goto("file://" + f)
        r = pg.evaluate("""()=>[...document.querySelectorAll('.pg')].map(pg=>{const pf=pg.querySelector('.pf').getBoundingClientRect().top;let max=0;pg.querySelectorAll('.sec,.it').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});return Math.round(pf-max)})""")
        print(n, "spare px per page (negative = overflow):", r)
        pg.screenshot(path=f"/tmp/pk/p{n}.png", full_page=True)
    b.close()
