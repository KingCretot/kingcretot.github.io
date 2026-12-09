import json, sys
def show(x, ind=0):
    p = " " * ind
    if isinstance(x, dict):
        for k, v in x.items():
            if isinstance(v, (dict, list)):
                print(f"{p}{k}:"); show(v, ind + 1)
            else: print(f"{p}{k}: {v!r}" if not isinstance(v, str) else f"{p}{k}: {v}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, (dict, list)):
                print(f"{p}- [{i+1}]"); show(v, ind + 1)
            else: print(f"{p}- {v}")
d = json.load(open(sys.argv[1]))
keys = sys.argv[2:] or list(d)
for k in keys:
    print("=====", k); show(d[k], 1) if isinstance(d[k], (dict, list)) else print(d[k])
