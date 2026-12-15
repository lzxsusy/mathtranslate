# -*- coding: utf-8 -*-
import re,collections
from pathlib import Path
CH=Path('chapters')
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
sources=set()
for line in Path('工程文件/sources.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    if line.strip(): sources.add(line.split('\t')[0])
declared=set("W11 W14 MW13 GT24 AFO25 GR25 BZN16 GLC1 GLC2 GLC3 GLC4 GLC5 SCHOLZE1252 BENZVI26 CL23".split())
allowed=sources|declared
alltext=''
zh_total=0; raw_total=0; nonspace_total=0; fig_total=0
print("chapter\tchars\tzh\tnonspace\timgs")
abbr=collections.Counter(); unparsed=[]; bracket_count=0; token_count=0
for fn in ORDER:
    s=(CH/fn).read_text(encoding='utf-8'); alltext+=s
    zh=len(re.findall(r'[\u4e00-\u9fff]',s))
    print(f"{fn}\t{len(s)}\t{zh}\t{len(re.sub(r'\\s','',s))}\t{len(re.findall(r'!\[[^\\]]*\\]\\(([^)]+)\\)',s))}")
    zh_total+=zh; raw_total+=len(s); nonspace_total+=len(re.sub(r'\s','',s)); fig_total+=len(re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s))
    for m in re.finditer(r'〔([^〕]+)〕',s):
        bracket_count+=1
        cur=None
        for part in re.split(r'[；;]',m.group(1)):
            part=part.strip()
            if not part: continue
            mm=re.match(r'([A-Za-z][A-Za-z0-9\-]*)',part)
            if mm:
                if mm.group(1)=='slide': cur='W21'
                elif mm.group(1) in allowed: cur=mm.group(1)
                else:
                    # maybe range GLC1–GLC5
                    if re.match(r'GLC\d+–GLC\d+',part): cur='GLC1–GLC5'
                    else:
                        unparsed.append((fn,part)); cur=mm.group(1)
            # else continuation inherits cur
            if cur:
                token_count+=1; abbr[cur]+=1
print("\nTOTAL raw",raw_total,"zh",zh_total,"nonspace",nonspace_total,"figs",fig_total)
print("brackets",bracket_count,"tokens",token_count)
print("unparsed/unknown tokens",len(unparsed),unparsed[:10])
print("abbr",dict(sorted(abbr.items(),key=lambda kv:(-kv[1],kv[0]))))
print("unknown",sorted(set(abbr)-allowed))
# dollar check per line
for fn in ORDER:
    s=(CH/fn).read_text(encoding='utf-8')
    odd=[i for i,l in enumerate(s.splitlines(),1) if l.count('$')%2]
    print(fn,"odd-dollar-lines",len(odd),odd[:5], "dollars",s.count('$'),"ddollars",s.count('$$'))
