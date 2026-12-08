import json,re,sys
B="/home/claude/bb-src/_build/building-blocks/"
css=re.search(r'PACKET_CSS = """(.*?)"""',open(B+"build.py").read(),re.S).group(1)
def item(it):
    t=it["type"]; s='<div class="it">'
    if it.get("text"): s+=f'<div class="t">{it["text"]}</div>'
    if t in("problem","write","fill"): s+='<div class="ln"></div>'*int(it.get("lines",1 if t=="fill" else 3))
    elif t=="draw": s+=f'<div class="bx" style="height:{it.get("height",1.6)}in"></div>'+'<div class="ln"></div>'*int(it.get("lines",0))
    elif t=="choice": s+="".join(f'<span class="opt">{o}</span>' for o in it["options"])
    elif t=="match": s+='<div class="mt">'+"".join(f'<div>{a} &nbsp;•</div><div>•&nbsp; {b}</div>' for a,b in zip(it["left"],it["right"]))+'</div>'
    return s+"</div>"
for n in sys.argv[1:]:
    L=json.load(open(B+f"data/bailey_L{n}.json")); P=L["packet"]; out=""
    for i,pg in enumerate(P["pages"],1):
        out+='<div class="pg"><div class="ph"><span class="wm">KingCretot <b>Experience</b> · Building Blocks</span><span class="nd">Name<span></span>Date<span class="d"></span></span></div>'
        if i==1: out+=f'<div class="pt">{P["title"]}</div><div style="font-size:14px;color:#555">Lesson {n} · Thursday, January 14 · Your task list says which page to do and when.</div>'
        for sec in pg:
            out+=f'<div class="sec"><h3>{sec["title"]}</h3>'+(f'<p class="dir">{sec["directions"]}</p>' if sec.get("directions") else "")+"".join(item(it) for it in sec["items"])+"</div>"
        out+=f'<div class="pf">KingCretot Experience, LLC · PO Box 2322, Arcadia, FL 34265 · Page {i} of 2</div></div>'
    open(f"pk{n}.html","w").write("<!doctype html><html><head><meta charset=utf-8>"+css+"<style>body{margin:0;font-family:Nunito,Arial,sans-serif}</style></head><body>"+out+"</body></html>")
