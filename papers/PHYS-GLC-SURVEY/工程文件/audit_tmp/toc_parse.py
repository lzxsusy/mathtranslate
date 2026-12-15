# -*- coding: utf-8 -*-
import re, fitz, pickle
from pathlib import Path
PDFS=Path('工程文件/audit_tmp/pdfs')
offsets={'KW06':1,'W08':0,'F09':0,'W09N':0,'W09-6D':0,'K08QGL':1,'GW08B':1,'W15':2,'G16':3,'GW21':1,'G21':1,'K10':0,'KS07':1,'KSV10':1,'W07':0,'GW08SD':1,'GW08J':1,'GW06R':1,'FG20':0,'T11':0,'GW08Q':1,'GW08R':1,'T07':0,'W11':0,'W14':0,'MW13':1,'SCHOLZE1252':0,'BENZVI26':0,'GR25':0,'GT24':0,'AFO25':0,'BZN16':0,'GLC1':0,'GLC5':0}
def parse_toc(path):
    d=fitz.open(path)
    # find contents pages
    pages=[]
    for i in range(min(8,d.page_count)):
        t=d[i].get_text()
        if 'Contents' in t or 'CONTENTS' in t or 'Table Of Contents' in t:
            pages.append(i)
    if not pages: return None
    # gather lines from TOC pages until body starts
    lines=[]
    for i in range(pages[0], min(pages[0]+4,d.page_count)):
        t=d[i].get_text()
        if i>pages[0] and ('Contents' not in t):
            # stop if page has long paragraphs (heuristic)
            ll=[x.strip() for x in t.splitlines() if x.strip()]
            if sum(1 for x in ll if len(x)>80 and not re.match(r'^[\d\.\s]+$',x))>3:
                break
        lines += [x.strip() for x in t.splitlines() if x.strip()]
    sec={}
    i=0
    while i < len(lines)-2:
        s=lines[i]
        m=re.match(r'^(\d{1,2}(?:\.\d{1,2}){0,3})$',s)
        if m:
            # find title
            j=i+1
            # skip dot lines
            while j<len(lines) and re.match(r'^[\.\s]+$',lines[j]): j+=1
            if j>=len(lines): break
            title=lines[j]
            k=j+1
            while k<len(lines) and (re.match(r'^[\.\s]+$',lines[k]) or re.match(r'^[\.\s]*\d+[\.\s]*$',lines[k]) is None and len(lines[k])<5):
                k+=1
            # find page integer within next 3 lines
            page=None
            for q in range(j+1,min(j+4,len(lines))):
                pp=re.sub(r'[\.\s]','',lines[q])
                if pp.isdigit():
                    page=int(pp); break
            if page is not None and re.match(r'^[A-Z(]',title):
                if m.group(1) not in sec: sec[m.group(1)]=page
                i=q+1; continue
        i+=1
    # special KW06 dots format if parse poor
    return sec
for ab,off in offsets.items():
    f=PDFS/f'{ab}.pdf'
    if not f.exists(): continue
    sec=parse_toc(f)
    if sec:
        print(ab,len(sec),sorted(sec.items(),key=lambda kv:kv[1])[:15])
    else:
        print(ab,"no toc")
