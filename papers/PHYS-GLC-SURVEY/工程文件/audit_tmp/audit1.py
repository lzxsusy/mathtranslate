# -*- coding: utf-8 -*-
import re, json, os, collections
from pathlib import Path
ROOT=Path(r"D:\数译发布\gitee_shuyi")
PROJ=ROOT/"papers"/"PHYS-GLC-SURVEY"
CH=PROJ/"chapters"
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
files={fn:(CH/fn).read_text(encoding="utf-8") for fn in ORDER}
alltext="\n".join(files.values())
# line map
def line_of(pos):
    return alltext[:pos].count("\n")+1
cites=[]
for m in re.finditer(r'〔([^〕]+)〕', alltext):
    cites.append((m.start(), m.group(1)))
print("TOTAL_BRACKET_CITES", len(cites))
# unparsed / internal
internal_pat=re.compile(r'SOURCES\.md|STYLE\.md|EXTERNAL_SOURCES|工程档案|任务书|PAGE_RULES|FACT_CHECK|PLAN\.md')
print("\n== internal mentions inside brackets ==")
for pos,c in cites:
    if internal_pat.search(c): print(line_of(pos), repr(c))
# unique / unknown
sources=set()
for line in (PROJ/"工程文件"/"sources.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    if line.strip(): sources.add(line.split("\t")[0])
declared=set("W11 W14 MW13 GT24 AFO25 GR25 BZN16 GLC1 GLC2 GLC3 GLC4 GLC5 SCHOLZE1252 BENZVI26 CL23".split())
allowed=sources|declared
abbr=collections.Counter(); unknown=collections.Counter(); unparsed=[]
for pos,c in cites:
    # split multi-source
    parts=re.split(r'[；;]',c)
    for part in parts:
        part=part.strip()
        m=re.match(r'([A-Za-z][A-Za-z0-9\-]*)', part)
        if not m:
            unparsed.append((line_of(pos), c)); continue
        a=m.group(1)
        abbr[a]+=1
        if a not in allowed: unknown[a]+=1
print("SOURCES_IN_TSV",len(sources),"ALLOWED",len(allowed))
print("ABBR_COUNTS",dict(sorted(abbr.items(),key=lambda x:(-x[1],x[0]))))
print("UNKNOWN",dict(unknown))
print("UNPARSED_CITES",len(unparsed))
for x in unparsed[:30]: print("  ",x)
# citation format oddities: no p. and no slide and no §? list tokens missing page
print("\n== cite tokens without page/slide ==")
for pos,c in cites:
    for part in re.split(r'[；;]',c):
        part=part.strip()
        if not re.search(r'p\.|pp\.|slide|§|S\d|Ch\.',part):
            print(line_of(pos),repr(part))
