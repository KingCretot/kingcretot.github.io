import sys,json
from lib import *
n=int(sys.argv[1]); o=load(n)
def p(x,ind=0):
    pad='  '*ind
    if isinstance(x,dict):
        for k,v in x.items():
            if isinstance(v,(dict,list)) and not (isinstance(v,list) and all(isinstance(i,(str,int)) for i in v)):
                print(pad+k+':'); p(v,ind+1)
            else: print(pad+k+': '+json.dumps(v,ensure_ascii=False))
    elif isinstance(x,list):
        for i,v in enumerate(x):
            if isinstance(v,(dict,)):
                print(pad+'['+str(i)+']'); p(v,ind+1)
            else: print(pad+'- '+json.dumps(v,ensure_ascii=False))
p(o)
