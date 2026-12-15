# -*- coding: utf-8 -*-
import re
from pathlib import Path
ROOT=Path(r"D:\数译发布\gitee_shuyi")
CH=ROOT/"papers/PHYS-GLC-SURVEY/chapters"
ORDER=["00_front.md","01_start_duality.md","02_hitchin_mirror.md","03_branes.md","04_physics_to_glc.md","05_quantum_6d_status.md","06_ramification_appendices.md","07_appendix_lit_figs.md"]
text="\n".join((CH/f).read_text(encoding="utf-8") for f in ORDER)
def norm(t):
    # remove whitespace; keep punctuation
    return re.sub(r'\s+','',t)
nt=norm(text)
refs={
 'geometric-langlands.md':(ROOT/"datasets/encyclopedia/pages/geometric-langlands.md").read_text(encoding="utf-8"),
 'kapustin-witten.md':(ROOT/"datasets/encyclopedia/pages/kapustin-witten.md").read_text(encoding="utf-8"),
}
L=40
for name,ref in refs.items():
    nr=norm(ref)
    refset={nr[i:i+L] for i in range(len(nr)-L+1)}
    hits=[]; i=0; n=len(nt)
    while i<=n-L:
        if nt[i:i+L] in refset:
            j=i+L
            while j<n and nt[j-L+1:j+1] in refset: # extend
                j+=1
            hits.append((i,j))
            i=j
        else:
            i+=1
    # merge adjacent
    merged=[]
    for a,b in hits:
        if merged and a<=merged[-1][1]:
            merged[-1]=(merged[-1][0],max(merged[-1][1],b))
        else: merged.append((a,b))
    print(f"\n===== {name}: {len(merged)} maximal shared runs >= {L} chars =====")
    for k,(a,b) in enumerate(merged,1):
        s=nt[a:b]
        # locate rough source line by finding s prefix in text? normalized loses whitespace, rebuild not trivial
        ctx=nt[max(0,a-30):min(n,b+30)]
        kind='OTHER'
        if s.startswith('$') or '$' in s and len(re.findall(r'\\[A-Za-z]',s))>0: kind='FORMULA?'
        if '08_source_code' in s or 'datasets/' in s or 'papers/' in s or s.startswith('http'): kind='PATH'
        if '.md' in s or '.xyz' in s: kind='PATH'
        print(f"[{k}] len={b-a} kind={kind}")
        print("   MATCH:",s[:300])
        print("   CTX:",ctx[:360])
