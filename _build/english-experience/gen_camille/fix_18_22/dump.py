import json,sys,re
D='/home/claude/kingcretot.github.io/camille/'
def load(fn):
    for line in open(D+fn,encoding='utf-8'):
        if line.startswith('const L = '):
            return json.loads(line.rstrip('\n')[len('const L = '):-1])
def show(o,ind=0):
    p='  '*ind
    if isinstance(o,dict):
        for k,v in o.items():
            if isinstance(v,(dict,list)):
                print(p+k+':'); show(v,ind+1)
            else: print(p+k+': '+json.dumps(v,ensure_ascii=False))
    elif isinstance(o,list):
        if all(not isinstance(x,(dict,list)) for x in o):
            print(p+json.dumps(o,ensure_ascii=False))
        else:
            for i,x in enumerate(o):
                if isinstance(x,list) and all(not isinstance(y,(dict,list)) for y in x):
                    print(p+'['+str(i)+'] '+json.dumps(x,ensure_ascii=False))
                else:
                    print(p+'['+str(i)+']'); show(x,ind+1)
if __name__=='__main__':
    show(load(sys.argv[1]))
