# -*- coding: utf-8 -*-
import re, fitz, pickle
from pathlib import Path
PDFS=Path('工程文件/audit_tmp/pdfs')
offsets={'KW06':1,'W08':0,'F09':0,'W09N':0,'W09-6D':0,'K08QGL':1,'GW08B':1,'W15':2,'G16':3,'GW21':1,'G21':1,'K10':0,'KS07':1,'KSV10':1,'W07':0,'GW08SD':1,'GW08J':1,'GW06R':1,'FG20':0,'T11':0,'GW08Q':1,'GW08R':1,'T07':0,'W11':0,'W14':0,'MW13':1,'SCHOLZE1252':0,'BENZVI26':0,'GR25':0,'GT24':0,'AFO25':0,'BZN16':0,'GLC1':0,'GLC5':0}
maps={}
for ab,off in offsets.items():
    f=PDFS/f'{ab}.pdf'
    if not f.exists(): continue
    d=fitz.open(f)
    toc_pages=set()
    for i in range(min(15,d.page_count)):
        t=d[i].get_text()
        dots=sum(1 for l in t.splitlines() if re.search(r'\.\s*\.\s*\.\s*\.',l))
        if 'Contents' in t or 'CONTENTS' in t or 'Table Of Contents' in t or dots>=5:
            toc_pages.add(i)
    start=max(toc_pages)+1 if toc_pages else 0
    sec={}
    def add(num,page):
        if num not in sec: sec[num]=page
    for idx in range(start,d.page_count):
        lines=[l.strip() for l in d[idx].get_text().splitlines() if l.strip()]
        for j,s in enumerate(lines):
            # candidate A/B/C
            m=re.match(r'^(\d{1,2}(?:\.\d{1,2}){0,3})\.\s+([A-Z(].{1,110})$',s)
            if m and len(s)<120:
                add(m.group(1),idx+1-off); continue
            m=re.match(r'^(\d{1,2}(?:\.\d{1,2}){0,3})\s+([A-Z][A-Za-z].{2,100})$',s)
            if m and len(s)<115 and not re.search(r'[=()]',m.group(2)) and s.count(' ')<14:
                add(m.group(1),idx+1-off); continue
            if re.match(r'^(\d{1,2}(?:\.\d{1,2}){0,3})$',s) and idx+1-off>=1:
                if j+1<len(lines):
                    nxt=lines[j+1]
                    if re.match(r'^[A-Z][A-Za-z].{2,90}$',nxt) and not nxt.endswith('.') and len(nxt.split())<12:
                        add(s,idx+1-off)
    maps[ab]=sec
    print(ab,"start",start,"headings",len(sec),sorted(sec.items(),key=lambda kv: kv[1])[:10])
pickle.dump(maps,open('工程文件/audit_tmp/secmaps3.pkl','wb'))
