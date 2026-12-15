# -*- coding: utf-8 -*-
import re, fitz, collections, pickle
from pathlib import Path
PDFS=Path('工程文件/audit_tmp/pdfs')
offsets={'KW06':1,'W08':0,'F09':0,'W09N':0,'W09-6D':0,'K08QGL':1,'GW08B':1,'W15':2,'G16':3,'GW21':1,'G21':1,'K10':0,'KS07':1,'KSV10':1,'W07':0,'GW08SD':1,'GW08J':1,'GW06R':1,'FG20':0,'T11':0,'GW08Q':1,'GW08R':1,'T07':0,'W11':0,'W14':0,'MW13':1,'SCHOLZE1252':0,'BENZVI26':0,'GR25':0,'GT24':0,'AFO25':0,'BZN16':0,'GLC1':0,'GLC5':0}
maxp={'KW06':230,'W08':15,'F09':32,'W09N':37,'W09-6D':30,'K08QGL':17,'GW08B':88,'W15':77,'G16':54,'GW21':111,'G21':32,'K10':22,'KS07':55,'KSV10':60,'W07':63,'GW08SD':171,'GW08J':66,'GW06R':159,'FG20':87,'T11':164,'GW08Q':71,'GW08R':89,'T07':100,'W11':18,'W14':26,'MW13':60,'SCHOLZE1252':56,'BENZVI26':34,'GR25':77,'GT24':88,'AFO25':13,'BZN16':32,'GLC1':43,'GLC5':62}
maps={}
for ab,off in offsets.items():
    f=PDFS/f'{ab}.pdf'
    if not f.exists(): continue
    d=fitz.open(f)
    # identify toc pages (many dot leader lines)
    toc_pages=set()
    for i in range(min(15,d.page_count)):
        t=d[i].get_text()
        dots=sum(1 for l in t.splitlines() if re.search(r'\.\s*\.\s*\.\s*\.',l))
        if 'Contents' in t or 'CONTENTS' in t or dots>=5:
            toc_pages.add(i)
    max_toc=max(toc_pages) if toc_pages else -1
    sec={}
    for idx in range(max_toc+1, d.page_count):
        t=d[idx].get_text()
        for line in t.splitlines():
            s=line.strip()
            m=re.match(r'^(\d{1,2}(?:\.\d{1,2}){0,3})\.\s+([A-Z][A-Za-z].{1,100})$', s)
            if not m: continue
            num,title=m.group(1),m.group(2)
            if len(s)>110 or '=' in s or '\\' in s: continue
            # filter sentence-like: if title has >8 words and lower-case start? okay
            if num not in sec:
                sec[num]=idx+1-off
    maps[ab]=sec
    print(ab,"toc_pages",len(toc_pages),"start",max_toc+1,"headings",len(sec),list(sec.items())[:8])
pickle.dump(maps,open('工程文件/audit_tmp/secmaps.pkl','wb'))
