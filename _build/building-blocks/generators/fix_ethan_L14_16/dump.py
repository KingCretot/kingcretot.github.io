import json, sys, re
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): walk(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, f"{path}[{i}]")
    else:
        if isinstance(o, str) and o.startswith("<svg"):
            o = "SVG texts: " + " | ".join(re.findall(r"<text[^>]*>(.*?)</text>", o)) + f" [circles={o.count('<circle')}]"
        p = re.sub(r"^teach\.slides", "T", path); p = re.sub(r"^slides", "S", p)
        p = p.replace(".items[", ".i[").replace(".answers", ".ans").replace(".choices", ".ch")
        print(f"{p}: {o}")
L = json.load(open(sys.argv[1]))
keys = sys.argv[2:] or list(L.keys())
for k in keys: walk(L[k], k)
