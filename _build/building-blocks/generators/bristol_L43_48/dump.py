import json, sys
def d(o, ind=0, lim=10**9):
    sp = " " * ind
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                print(f"{sp}{k}:"); d(v, ind + 1, lim)
            else:
                s = str(v); print(f"{sp}{k}: {s[:lim]}{'…' if len(s) > lim else ''}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, (dict, list)):
                print(f"{sp}- [{i+1}]"); d(v, ind + 1, lim)
            else:
                s = str(v); print(f"{sp}- {s[:lim]}{'…' if len(s) > lim else ''}")
if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9
    keys = sys.argv[3].split(",") if len(sys.argv) > 3 else None
    d({k: v for k, v in L.items() if not keys or k in keys}, 0, lim)
