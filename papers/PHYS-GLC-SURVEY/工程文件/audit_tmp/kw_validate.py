# -*- coding: utf-8 -*-
import re,collections
from pathlib import Path
KWMAP={'1': 2, '2': 6, '2.1': 6, '2.2': 11, '3': 16, '3.1': 17, '3.2': 25, '3.3': 28, '3.4': 31, '3.5': 35, '4': 38, '4.1': 40, '4.2': 49, '4.3': 52, '5': 56, '5.1': 58, '5.2': 65, '5.3': 70, '5.4': 71, '5.5': 74, '5.6': 77, '6': 78, '6.1': 79, '6.2': 81, '6.3': 89, '6.4': 93, '7': 103, '7.1': 103, '7.2': 110, '8': 116, '8.1': 116, '8.2': 121, '9': 123, '9.1': 128, '9.2': 135, '9.3': 145, '10': 148, '10.1': 148, '10.2': 155, '10.3': 159, '10.4': 167, '10.5': 179, '11': 184, '11.1': 185, '11.2': 196, '11.3': 201, '12': 207, '12.1': 208, '12.2': 211, '12.3': 215, '12.4': 217}
def check(sec,pages):
    if sec not in KWMAP: return None
    s=KWMAP[sec]
    cands=[v for k,v in KWMAP.items() if v>s and not k.startswith(sec+'.')]
    e=min(cands) if cands else 230
    return s,e
CH=Path('chapters')
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
bad=[]; total=0
for fn in ORDER:
    for ln,line in enumerate((CH/fn).read_text(encoding='utf-8').splitlines(),1):
        for m in re.finditer(r'〔([^〕]+)〕',line):
            cur=None
            for part in re.split(r'[；;]',m.group(1)):
                part=part.strip()
                mm=re.match(r'([A-Za-z][A-Za-z0-9\-]*)',part)
                if mm: cur=mm.group(1)
                if cur!='KW06': continue
                secs=re.findall(r'§\s*(\d+(?:\.\d+)*)',part)
                pages=[(int(a),int(b) if b else int(a)) for a,b in re.findall(r'pp?\.\s*(\d+)(?:\s*[–\-—]\s*(\d+))?',part)]
                if len(secs)!=1 or not pages: continue
                total+=1
                r=check(secs[0].rstrip('.'),pages)
                if r and not all(r[0]<=a and b<=r[1] for a,b in pages):
                    bad.append((fn,ln,part,secs[0],pages,r))
print("KW06 single-section citations",total,"BAD",len(bad))
for x in bad: print(x)
