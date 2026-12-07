import re, fitz, json
tex=open('src.tex',encoding='utf-8').read().split('\n')
# body start
start=next(i for i,l in enumerate(tex) if l.startswith('\\section{Introduction}'))
print('body start line',start+1,'total',len(tex))
low=[l.lower() for l in tex]
doc=fitz.open('底本.pdf')
def words(t):
    return [w for w in re.findall(r'[A-Za-z]{4,}', t.lower())]
pos=start; res=[]
for p in range(doc.page_count):
    t=doc[p].get_text('text')
    t=re.sub(r'arXiv:1101\.3216v2.*?2011','',t)
    ws=words(t)
    if len(ws)<5:
        res.append((p+1,None)); continue
    key=ws[:6]
    found=None
    for i in range(pos, min(len(tex), pos+900)):
        s=low[i]
        if sum(1 for k in key if k in s)>=max(3,len(key)-2):
            found=i; break
    if found is None:  # wider search
        for i in range(start,len(tex)):
            s=low[i]
            if sum(1 for k in key if k in s)>=max(3,len(key)-2):
                found=i; break
    if found is not None: pos=found
    res.append((p+1, found+1 if found is not None else None))
for r in res: print(r[0], r[1])
json.dump(res, open('_work/_pagemap.json','w'), indent=0)
