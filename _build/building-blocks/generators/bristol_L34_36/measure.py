# Private packet-fit measurement. Renders packet HTML into ./pk only (never the site folder); build.build() is not run.
import sys, os, json, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT); import build
os.makedirs(os.path.join(HERE, "pk", "b"), exist_ok=True)
shutil.copy(os.path.join(ROOT, "assets", "bb.css"), os.path.join(HERE, "pk", "bb.css"))
ns = [int(x) for x in sys.argv[1:]]
for n in ns:
    L = json.load(open(os.path.join(ROOT, "data", f"bristol_L{n:02d}.json")))
    m = {"n": n, "date": "2027-02-18"}
    open(os.path.join(HERE, "pk", "b", f"pk{n}.html"), "w").write(build.packet_page("bristol", L, m))
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const n of %s){await p.goto('file://%s/pk/b/pk'+n+'.html');await p.emulateMedia({media:'print'});
const r=await p.$$eval('.pg',ps=>ps.map(pg=>{const pf=pg.querySelector('.pf').getBoundingClientRect().top;let max=0;pg.querySelectorAll('.sec,.it').forEach(e=>{max=Math.max(max,e.getBoundingClientRect().bottom)});return Math.round(pf-max)}));
const pdf=await p.pdf({format:'Letter',printBackground:true});const np=(pdf.toString('latin1').match(/\\/Type\\s*\\/Page[^s]/g)||[]).length;
console.log(n,'free px per page',r,'pdf pages',np);}await b.close()})();""" % (json.dumps(ns), HERE)
open(os.path.join(HERE, "pk", "m.js"), "w").write(js)
env = dict(os.environ, NODE_PATH=subprocess.check_output(["npm", "root", "-g"]).decode().strip())
print(subprocess.run(["node", os.path.join(HERE, "pk", "m.js")], env=env, capture_output=True, text=True))
