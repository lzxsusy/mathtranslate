# -*- coding: utf-8 -*-
import re, os
from pathlib import Path
ROOT=Path(r"D:\数译发布\gitee_shuyi")
files=["chapters/06_ramification_appendices.md","chapters/07_appendix_lit_figs.md"]
pat=re.compile(r'(?:08_source_code|datasets|papers)/[^\s`）)｜|，。；、"\'<>]+')
allfound={}
for fn in files:
    txt=(ROOT/"papers"/"PHYS-GLC-SURVEY"/fn).read_text(encoding='utf-8')
    for i,l in enumerate(txt.splitlines(),1):
        for m in pat.finditer(l):
            p=m.group(0).rstrip('.,;:')
            allfound.setdefault(p,[]).append((fn,i))
# also backtick contents with paths, slash paths in 06
print("total distinct paths",len(allfound))
missing=[]
for p,locs in sorted(allfound.items()):
    full=ROOT/p.replace('/',os.sep)
    ok=full.exists()
    if not ok: missing.append((p,locs))
print("MISSING",len(missing))
for p,locs in missing:
    print("  ",p, "at", locs[:3])
# Also tokens in backticks that contain / and look like paths but not prefixed
for fn in files:
    txt=(ROOT/"papers"/"PHYS-GLC-SURVEY"/fn).read_text(encoding='utf-8')
    for i,l in enumerate(txt.splitlines(),1):
        for m in re.finditer(r'`([^`]+)`',l):
            t=m.group(1)
            if '/' in t and not pat.search(t) and ('_' in t or '.' in t):
                # ignore URLs
                if t.startswith('http'): continue
                full=ROOT/t.replace('/',os.sep)
                if not full.exists():
                    print("BACKTICK-CHECK",fn,i,repr(t), "MISSING")
