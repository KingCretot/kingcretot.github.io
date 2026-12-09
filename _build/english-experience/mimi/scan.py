import re,sys
pat=re.compile(r"bat|chauve|🦇|fl[yi]|flew|vol[eé]|wing|aile|cave|grotte|upside|envers|squeak|bug|insect|Mimi|🐱|night|nuit|sleep|dor[mt]|hang|cat\b|cats\b|chat|kitten|meow|miaou",re.I)
for f in sys.argv[1:]:
    print("=====",f)
    for n,l in enumerate(open(f,encoding='utf8'),1):
        for m in pat.finditer(l):
            a=max(0,m.start()-70);b=min(len(l),m.end()+90)
            print(n,m.start(),'|',l[a:b].strip())
