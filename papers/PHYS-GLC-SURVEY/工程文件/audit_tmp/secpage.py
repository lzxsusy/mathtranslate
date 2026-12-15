# -*- coding: utf-8 -*-
import re, fitz, collections, json
from pathlib import Path
PROJ=Path('.'); PDFS=PROJ/'工程文件/audit_tmp/pdfs'
offsets={'KW06':1,'W08':0,'F09':0,'W09N':0,'W09-6D':0,'K08QGL':1,'GW08B':1,'W15':2,'G16':3,'GW21':1,'G21':1,'K10':0,'KS07':1,'KSV10':1,'W07':0,'GW08SD':1,'GW08J':1,'GW06R':1,'FG20':0,'T11':0,'GW08Q':1,'GW08R':1,'T07':0,'W11':0,'W14':0,'MW13':1,'SCHOLZE1252':0,'BENZVI26':0,'GR25':0,'GT24':0,'AFO25':0,'BZN16':0,'GLC1':0,'GLC5':0}
maxp={'KW06':230,'W08':15,'F09':32,'W09N':37,'W09-6D':30,'K08QGL':17,'GW08B':88,'W15':77,'G16':54,'GW21':111,'G21':32,'K10':22,'KS07':55,'KSV10':60,'W07':63,'GW08SD':171,'GW08J':66,'GW06R':159,'FG20':87,'T11':164,'GW08Q':71,'GW08R':89,'T07':100,'W11':18,'W14':26,'MW13':60,'SCHOLZE1252':56,'BENZVI26':34,'GR25':77,'GT24':88,'AFO25':13,'BZN16':32,'GLC1':43,'GLC5':62}
# extract section headings per PDF
starts={}
for ab,off in offsets.items():
    f=PDFS/f'{ab}.pdf'
    if not f.exists(): continue
    d=fitz.open(f)
    sec={}
    for idx in range(d.page_count):
        t=d[idx].get_text()
        for line in t.splitlines():
            m=re.match(r'^\s*(\d{1,2}(?:\.\d{1,2}){0,2})\.?\s+([A-Z][A-Za-z].{2,110})$', line.strip())
            if m:
                num=m.group(1); title=m.group(2)
                # avoid obvious equation/number refs: line containing '='? skip
                if '=' in title: continue
                if num not in sec:
                    sec[num]=idx+1-off
    starts[ab]=sec
    print(ab,"headings",len(sec),list(sec.items())[:6])
# parse citations
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
CH=PROJ/'chapters'
cites=[]
for fn in ORDER:
    for ln,line in enumerate((CH/fn).read_text(encoding='utf-8').splitlines(),1):
        for m in re.finditer(r'〔([^〕]+)〕',line):
            cur=None
            for part in re.split(r'[；;]',m.group(1)):
                part=part.strip()
                if not part: continue
                mm=re.match(r'([A-Za-z][A-Za-z0-9\-]*)(?:–(?:GLC)?\d+)?',part)
                if mm and mm.group(1) in maxp: cur=mm.group(1)
                elif re.match(r'slide',part): cur='W21'
                if cur is None or cur not in maxp: continue
                if cur=='W21': continue
                secs=re.findall(r'§\s*(\d+(?:\.\d+)*)',part)
                pages=[]
                for a,b in re.findall(r'pp?\.\s*(\d+)(?:\s*[–\-—]\s*(\d+))?',part):
                    pages.append((int(a), int(b) if b else int(a)))
                if not secs or not pages: continue
                # only citations with a single section number for now
                if len(secs)!=1: continue
                cites.append((fn,ln,cur,secs[0],pages,part))
print("parsed single-section citations",len(cites))
# validate
bad=[]; nohead=[]; ok=0
for fn,ln,ab,sec,pages,part in cites:
    sec=sec.rstrip('.')
    if sec not in starts.get(ab,{}):
        # try if citation sec is x.y but only x heading exists? record
        nohead.append((ab,sec,fn,ln))
        continue
    s0=starts[ab][sec]
    # next section: smallest start > s0 among all headings that are not deeper than sec
    # consider deeper sections extend; end = min start of section that is not prefix extension of sec
    cands=[]
    for k,v in starts[ab].items():
        if v>s0 and not (k.startswith(sec+'.')):
            cands.append(v)
    end=min(cands)-1 if cands else maxp.get(ab,999)
    good=all(max(s0,1)<=p1<=end for p1,p2 in pages) # allow start maybe 0
    if good: ok+=1
    else: bad.append((ab,sec,pages,(s0,end),fn,ln,part))
print("OK",ok,"BAD",len(bad),"NOHEAD",len(nohead))
for x in bad: print("BAD",x)
print("NOHEAD examples",collections.Counter(x[0] for x in nohead), nohead[:20])
