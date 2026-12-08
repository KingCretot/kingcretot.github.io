import sys,json
from lib import *
d=load(sys.argv[1])
for p in sys.argv[2:]:
    print('##',p); print(json.dumps(get(d,p),ensure_ascii=False,indent=None if False else 0)[:9000])
