import json, sys
from playwright.sync_api import sync_playwright
B = "/home/claude/bb-src/_build/building-blocks/"
def html(L, teach):
    data = dict(teacherView=True, student="bristol", studentName="Bristol", id=f"zz-test-L{L['n']}-{int(teach)}", label=f"Lesson {L['n']}", title=L["title"], goal=L["goal"],
                date="2027-01-14", mastery=85, color="#0047BA", slides=(L["teach"]["slides"] if teach else L["slides"]), win=L.get("win", ""), prev=None, prevTitle="")
    return ('<!DOCTYPE html><html><head><meta charset="UTF-8"><link rel="stylesheet" href="file://%sassets/bb.css"></head><body><div class="stage"><div class="bar"><div class="prog"><i id="pi"></i></div><span class="stars" id="stars">⭐ 0</span></div><div id="stage"></div></div>'
            '<div class="nav"><button class="back" id="back">⬅ Back</button><button class="next" id="next">Next ➜</button></div><script src="file://%sassets/bb.js"></script><script>BBLesson(%s);</script></body></html>') % (B, B, json.dumps(data, ensure_ascii=False))
with sync_playwright() as p:
    b = p.chromium.launch()
    for n in (19, 20, 21):
        L = json.load(open(f"{B}data/bristol_L{n}.json"))
        for teach in (True, False):
            f = f"/tmp/pk/l{n}_{int(teach)}.html"; open(f, "w").write(html(L, teach))
            pg = b.new_page(viewport={"width": 1100, "height": 860}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.route("**/*formspree*", lambda r: r.abort())
            pg.goto("file://" + f); pg.evaluate("localStorage.setItem('kce_bb_teacher','1')"); pg.reload(); k = 0; over = []
            total = len(L["teach"]["slides"] if teach else L["slides"])
            for k in range(60):
                pg.wait_for_timeout(60)
                if pg.evaluate("document.documentElement.scrollWidth-window.innerWidth") > 2: over.append(k)
                if k in (int(sys.argv[1]) if len(sys.argv) > 1 else -1,): pg.screenshot(path=f"/tmp/pk/s{n}_{int(teach)}_{k}.png", full_page=True)
                # answer check questions with junk to get through
                for g in range(80):
                    if not pg.query_selector("#cq"): break
                    nb = pg.query_selector("#cq ~ .btn2")
                    if nb: nb.click(); continue
                    c = pg.query_selector("#cq .ch:not([disabled])")
                    if c: c.click(); pg.wait_for_timeout(20); continue
                    fi = pg.query_selector("#cq .fillin:not([disabled])")
                    if fi: fi.fill("zz"); fi.press("Enter"); pg.wait_for_timeout(20); continue
                    break
                if pg.eval_on_selector("#next", "e=>e.disabled"): break
                pg.click("#next")
            print(n, "teach" if teach else "after", "reached slide", k + 1, "of", total, "errors", errs, "overflow", over)
            pg.close()
    b.close()
