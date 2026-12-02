import io, os
d = 'src/chapters'
inflight = {'c06a1.tex','c06a2.tex','c06b1.tex','c06b2.tex'}
reps = [('内窥资料','内窥数据'), ('内视','内窥'), ('阿贝尔扭子','阿贝尔挠子')]
for f in sorted(os.listdir(d)):
    if not f.endswith('.tex') or f in inflight: continue
    p = os.path.join(d, f)
    s = io.open(p, 'r', encoding='utf-8', newline='').read()
    o = s
    for a,b in reps: s = s.replace(a,b)
    if s != o:
        io.open(p, 'w', encoding='utf-8', newline='').write(s)
        print(f, 'changed')
print('done')
