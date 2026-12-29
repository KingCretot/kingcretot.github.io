"""Dec 29, 2026: second-review fixes (page 2 wording in Lesson 14, Bailey L14 joining words, reteach minutes). Run once."""
import json
D='data/'
def load(w,n): return json.load(open(f'{D}{w}_L{n:02d}.json',encoding='utf-8'))
def save(w,n,d): json.dump(d,open(f'{D}{w}_L{n:02d}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
def rep(o,k,old,new):
    assert old in o[k],(k,old[:70],str(o[k])[:200]); o[k]=o[k].replace(old,new)
w='bristol'; d=load(w,14); t=d['teacher']
rep(t,'notes',"The Practice and page 2 of the Lesson 13 Packet are on Tuesday night","The Practice and the Lesson 13 Packet (both pages) are on Tuesday night")
rep(d['teach']['slides'][18]['notes'],'do',"Tuesday night the Practice and page 2 of the Lesson 13 Packet","Tuesday night the Practice and the Lesson 13 Packet (both pages)")
rep(t,'notes',"start Lesson 15 with 10 minutes of card families on the table","give 10 minutes of card families on the table in Lesson 15 right after Hello, in place of the Book Talk (6) and Recall (4)")
save(w,14,d)
w='bailey'; d=load(w,14); t=d['teacher']
rep(d['teach']['slides'][20]['steps'][1],'text',"the Lesson 14 Practice and page 2 of the Lesson 13 Packet.","the Lesson 14 Practice and the Lesson 13 Packet (both pages).")
rep(t,'notes',"The Lesson 14 Practice and page 2 of the Lesson 13 Packet are on Tuesday night","The Lesson 14 Practice and the Lesson 13 Packet (both pages) are on Tuesday night")
t['plan'][1]['do']=("Class slide 2. She joins two short sentences into one with but, so or because, writes it on paper and holds it up. "
  "Check the comma before but and so (none before because), the lowercase start of the second part, and one period at the end.")
save(w,14,d)
w='bristol'; d=load(w,13)
rep(d['teacher'],'notes',"fold 10 minutes of paper strips (do not, is not, did not, can not) into Lesson 14's spelling check, taking the time from the Book Talk and Recall,",
    "fold 6 minutes of paper strips (do not, is not, did not, can not) into Lesson 14's spelling check, taking the time from the Book Talk (3) and Recall (3),")
save(w,13,d)
w='bailey'; d=load(w,13)
rep(d['teacher'],'notes',"give 10 minutes to 2-digit long division in place of the Book Talk and warm-up","give 10 minutes to 2-digit long division in place of the Book Talk (3), warm-up (2) and Word Power (5)")
save(w,13,d)
w='bristol'; d=load(w,16)
rep(d['teacher'],'notes',"give 5 minutes of contraction cards right after Form B, in place of Recall and part of the vowel team intro.",
    "give 5 minutes of contraction cards right after Form B, in place of Recall and part of the vowel team intro. Form B comes first: if it runs long, skip the contraction cards and send them home instead.")
save(w,16,d)
w='bailey'; d=load(w,16); P=d['teacher']['plan']
rep(P[0],'do'," Quick fact after Form B: 50 ÷ 8.","")
P[2]['do']="Quick fact: 50 ÷ 8 (6 R 2). "+P[2]['do']
save(w,16,d)
C=json.load(open(D+'catchup.json'))
for w in ('bristol','bailey'):
    for c in C[w][-2:]:
        assert c['teacher']['decision'].startswith('Monday, Jan 4: '); c['teacher']['decision']=c['teacher']['decision'][len('Monday, Jan 4: '):]
        c['teacher']['decision']=c['teacher']['decision'][0].upper()+c['teacher']['decision'][1:]
json.dump(C,open(D+'catchup.json','w'),ensure_ascii=False,indent=1)
print('done')
