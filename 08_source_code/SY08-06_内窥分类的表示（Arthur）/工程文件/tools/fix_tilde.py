import io, os
d = 'src/chapters'
inflight = {'c06a1.tex','c06a2.tex','c06b1.tex','c06b2.tex'}
old = '\\widetilde{\\mathcal{F}}'
new = '\\widetilde{\\Psi}'
tot = 0
for f in sorted(os.listdir(d)):
    if not f.endswith('.tex') or f in inflight: continue
    p = os.path.join(d, f)
    s = io.open(p, 'r', encoding='utf-8', newline='').read()
    n = s.count(old)
    if n:
        io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
        tot += n
        print(f, n)
print('total', tot)
