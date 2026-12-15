# -*- coding: utf-8 -*-
import re, fitz, collections
from pathlib import Path
# reuse toc parser via exec
exec(open('工程文件/audit_tmp/toc_parse.py',encoding='utf-8').read().split('for ab,off in offsets.items():')[0])
tocmaps={}
for ab in offsets:
    f=PDFS/f'{ab}.pdf'
    if not f.exists(): continue
    sec=parse_toc(f)
    if sec and len(sec)>5: tocmaps[ab]=sec
tocmaps['KW06']={'1': 2, '2': 6, '2.1': 6, '2.2': 11, '3': 16, '3.1': 17, '3.2': 25, '3.3': 28, '3.4': 31, '3.5': 35, '4': 38, '4.1': 40, '4.2': 49, '4.3': 52, '5': 56, '5.1': 58, '5.2': 65, '5.3': 70, '5.4': 71, '5.5': 74, '5.6': 77, '6': 78, '6.1': 79, '6.2': 81, '6.3': 89, '6.4': 93, '7': 103, '7.1': 103, '7.2': 110, '8': 116, '8.1': 116, '8.2': 121, '9': 123, '9.1': 128, '9.2': 135, '9.3': 145, '10': 148, '10.1': 148, '10.2': 155, '10.3': 159, '10.4': 167, '10.5': 179, '11': 184, '11.1': 185, '11.2': 196, '11.3': 201, '12': 207, '12.1': 208, '12.2': 211, '12.3': 215, '12.4': 217}
# curated maps
tocmaps['W08']={1:1,2:2,3:3,4:5,5:7,6:10,'6.1':12}
tocmaps['F09']={'1':3,'2':6,'3':9,'4':11,'5':14,'5.1':15,'5.2':17,'5.3':18,'5.4':20,'6':22,'6.1':22}
tocmaps['W09N']={'1':1,'1.1':1,'1.2':2,'1.3':3,'1.4':3,'1.5':5,'2':6,'2.1':6,'2.2':7,'2.3':7,'2.4':9,'2.5':10,'2.6':10,'2.7':12,'2.8':13,'2.9':14,'2.11':18,'2.12':20,'3':23,'3.1':23,'3.2':26,'3.3':28,'3.4':33}
tocmaps['W09-6D']={'1':1,'1.1':2,'1.2':3,'2':4,'3':6,'4':9,'5':15,'5.1':15,'5.2':17,'5.3':18,'5.4':20,'5.5':23}
tocmaps['K10']={'1':1,'2':3,'2.1':3,'2.2':5,'2.3':9,'3':10,'3.1':10,'3.2':13,'4':16,'4.1':16,'4.2':17,'5':18}
# normalize keys str
for ab in list(tocmaps): tocmaps[ab]={str(k):v for k,v in tocmaps[ab].items()}
quotas={'KW06':12,'W15':8,'F09':5,'W08':4,'W09N':4,'W09-6D':4,'K10':3,'GW08B':2,'G16':2,'GW21':2,'G21':2,'MW13':1,'GW08SD':1}
print("sum quotas",sum(quotas.values()))
CH=Path('chapters')
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
cands=collections.defaultdict(list)
for fn in ORDER:
    for ln,line in enumerate((CH/fn).read_text(encoding='utf-8').splitlines(),1):
        for m in re.finditer(r'〔([^〕]+)〕',line):
            cur=None
            for part in re.split(r'[；;]',m.group(1)):
                part=part.strip()
                mm=re.match(r'([A-Za-z][A-Za-z0-9\-]*)',part)
                if mm: cur=mm.group(1)
                if cur not in quotas: continue
                secs=re.findall(r'§\s*(\d+(?:\.\d+)*)',part)
                pages=[(int(a),int(b) if b else int(a)) for a,b in re.findall(r'pp?\.\s*(\d+)(?:\s*[–\-—]\s*(\d+))?',part)]
                if len(secs)!=1 or not pages: continue
                cands[cur].append((fn,ln,part,secs[0].rstrip('.'),pages))
# sample evenly
sample=[]
for ab,q in quotas.items():
    arr=sorted(cands[ab], key=lambda x:(x[0],x[1],x[2]))
    if not arr: print("NO CANDS",ab); continue
    if q>=len(arr): sel=arr
    elif q==1: sel=[arr[0]]
    else: sel=[arr[round(i*(len(arr)-1)/(q-1))] for i in range(q)]
    for x in sel: sample.append((ab,)+x)
print("sample size",len(sample))
def range_for(ab,sec):
    mp=tocmaps[ab]; s=mp.get(sec)
    if s is None: return None
    cands=[v for k,v in mp.items() if isinstance(v,int) and v>s and not k.startswith(sec+'.')]
    e=min(cands) if cands else 999
    return s,e
out=[]
for i,(ab,fn,ln,part,sec,pages) in enumerate(sample,1):
    r=range_for(ab,sec)
    status='OK' if r and all(r[0]<=a and b<=r[1] for a,b in pages) else ('NO_MAP' if not r else 'MISMATCH')
    out.append((i,ab,fn,ln,part,sec,pages,r,status))
for row in out:
    print("\t".join(str(x) for x in row))
print("SUMMARY",collections.Counter(r[8] for r in out))
