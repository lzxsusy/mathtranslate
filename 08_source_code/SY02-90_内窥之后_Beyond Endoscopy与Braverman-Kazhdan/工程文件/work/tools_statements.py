# -*- coding: utf-8 -*-
import re,json,io
from pathlib import Path
KINDS={'Theorem':'定理','Proposition':'命题','Lemma':'引理','Corollary':'推论','Definition':'定义','Example':'例','Remark':'注','Conjecture':'猜想','Hypothesis':'假设','Question':'问题','Notation':'记号','Claim':'断言'}
out={}
for ch in ['ch05','ch06','ch07']:
    txt=Path(f'src_text/{ch}.txt').read_text(encoding='utf-8')
    page=None; printed=None; seen={}
    for line in txt.splitlines():
        m=re.match(r'%%%\s*PAGE\s+pdf=(\d+)\s+printed=(\d+)',line)
        if m: page=int(m.group(1)); printed=int(m.group(2)); continue
        s=line.strip()
        m=re.match(r'^(Theorem|Proposition|Lemma|Corollary|Definition|Example|Remark|Conjecture|Hypothesis|Question|Notation|Claim)\s+([0-9]+(?:\.[0-9]+)*)\b',s)
        if m:
            k,n=m.group(1),m.group(2)
            key=(k,n)
            if key in seen: continue
            seen[key]=printed
            out.setdefault(ch,[]).append({'kind':k,'zh':KINDS[k],'num':n,'page':printed})
json.dump(out,open('statements.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for ch,v in out.items(): print(ch,len(v))
