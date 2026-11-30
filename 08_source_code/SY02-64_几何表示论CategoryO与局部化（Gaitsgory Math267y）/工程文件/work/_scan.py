import re, os, sys
work = os.path.dirname(os.path.abspath(__file__))
out = []
for n in range(1, 62):
    p = os.path.join(work, 'pages', f'p{n:03d}.txt')
    if not os.path.exists(p):
        continue
    t = open(p, encoding='utf-8', errors='replace').read()
    t = t.replace('\ufb01', 'fi').replace('\ufb02', 'fl').replace('\ufb00', 'ff')
    for ln in t.splitlines():
        s = ln.strip()
        m = re.match(r'^(\d+\.\d+)\.\s+(.{0,64})', s)
        if m:
            out.append(f'p{n:03d} {m.group(1)} {m.group(2)}')
            continue
        m2 = re.match(r'^(Lemma|Theorem|Corollary|Proposition|Claim|Definition|Remark|Example)\s+(\d+\.\d+)', s)
        if m2:
            out.append(f'p{n:03d} [{m2.group(1)} {m2.group(2)}] {s[m2.end():m2.end()+58]}')
open(os.path.join(work, '_statements.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print(len(out))
