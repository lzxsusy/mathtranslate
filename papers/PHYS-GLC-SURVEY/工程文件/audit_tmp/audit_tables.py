# -*- coding: utf-8 -*-
import re
from pathlib import Path
CH=Path('chapters')
def ncols(line):
    # remove escaped pipes
    s=line.replace(r'\|','')
    # strip leading/trailing pipe
    s=s.strip()
    if s.startswith('|'): s=s[1:]
    if s.endswith('|'): s=s[:-1]
    return len(s.split('|'))
issues=0; blocks=0
for fn in sorted(CH.glob('*.md')):
    lines=fn.read_text(encoding='utf-8').splitlines()
    i=0
    while i<len(lines):
        if lines[i].strip().startswith('|'):
            start=i
            block=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                block.append((i+1,lines[i])); i+=1
            blocks+=1
            hdr=block[0]
            hc=ncols(hdr[1])
            # separator
            if len(block)<2 or not re.match(r'^\s*\|?\s*:?-{2,}',block[1][1]):
                print("NO_SEP",fn.name,start+1,hdr[1][:80]); issues+=1
            for ln,l in block[2:]:
                c=ncols(l)
                if c!=hc:
                    print("COLCOUNT",fn.name,"L",ln,"hdr",hc,"got",c,":",l[:140]); issues+=1
        else:
            i+=1
print("blocks",blocks,"issues",issues)
