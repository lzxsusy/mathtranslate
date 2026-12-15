# -*- coding: utf-8 -*-
import re, collections
from pathlib import Path
ROOT=Path(r"D:\数译发布\gitee_shuyi")
PROJ=ROOT/"papers"/"PHYS-GLC-SURVEY"
CH=PROJ/"chapters"
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
maxp={"KW06":(1,230),"W08":(1,15),"F09":(1,32),"W09N":(1,37),"W09-6D":(1,30),"K08QGL":(0,17),"GW08B":(1,88),"W15":(1,77),"G16":(1,54),"GW21":(1,111),"G21":(1,32),"K10":(1,22),"KS07":(1,55),"KSV10":(1,60),"W07":(1,63),"GW08SD":(1,171),"GW08J":(1,66),"GW06R":(1,159),"FG20":(1,87),"T11":(1,164),"GW08Q":(1,71),"GW08R":(1,89),"T07":(1,100),"W11":(1,18),"W14":(1,26),"MW13":(1,60),"M24":(1,97),"E24":(1,206),"GLC1":(1,43),"GLC2":(1,448),"GLC3":(1,330),"GLC4":(1,64),"GLC5":(1,62),"SCHOLZE1252":(1,56),"BENZVI26":(1,34),"ELLIOTT16":(1,228),"BENZVI21":(1,89),"GR25":(1,77),"GT24":(1,88),"AFO25":(1,13),"BZN16":(1,32),"W21":(1,54)}
for fn in ORDER:
    text=(CH/fn).read_text(encoding="utf-8")
    lines=text.splitlines()
    total_cites=0; tokens=0
    bad=[]; unk=[]; nopage=[]
    for ln,line in enumerate(lines,1):
        for m in re.finditer(r'〔([^〕]+)〕', line):
            total_cites+=1
            cur=None
            for part in re.split(r'[；;]', m.group(1)):
                part=part.strip()
                if not part: continue
                mm=re.match(r'([A-Za-z][A-Za-z0-9\-]*)(?:–(?:GLC)?\d+)?', part)
                if mm and mm.group(1) not in ('slide',):
                    cur=mm.group(1)
                    if '–' in mm.group(0) and 'GLC' in mm.group(0): cur='GLC1'
                elif part.startswith('§') or part.startswith('p.') or part.startswith('pp.') or part.startswith('slide') or part.startswith('('):
                    pass
                else:
                    # maybe "slide 23"
                    ms=re.match(r'slide\s*(\d+)', part)
                    if ms: cur='W21'
                    else:
                        # unknown token
                        if re.match(r'[A-Za-z]',part): unk.append((ln,part))
                        continue
                if cur is None: continue
                tokens+=1
                if cur not in maxp:
                    unk.append((ln,cur)); continue
                pages=re.findall(r'pp?\.\s*(\d+)(?:\s*[–\-—]\s*(\d+))?', part)
                if not pages and 'slide' not in part:
                    nopage.append((ln,cur,part))
                lo,hi=maxp[cur]
                for a,b in pages:
                    a=int(a); b=int(b) if b else a
                    if a<lo or b>hi or a>b:
                        bad.append((fn,ln,cur,part,a,b,(lo,hi)))
    print(f"== {fn}: cites={total_cites} tokens={tokens} bad_pages={len(bad)} unknown={len(unk)} nopage={len(nopage)}")
    for x in bad: print("  OOB",x)
    for x in unk[:20]: print("  UNK",x)
    for x in nopage[:10]: print("  NOPAGE",x)
