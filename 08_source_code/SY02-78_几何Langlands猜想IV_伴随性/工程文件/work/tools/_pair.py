import re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
def paras(t):
    out=[]
    for blk in re.split(r'\n\s*\n',t):
        s=blk.strip('\n')
        if s.strip() and not s.strip().startswith('%'): out.append(s)
    return out
c=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3])
A=paras(io.open(f'工程文件/work/source_sections/{c}.tex',encoding='utf-8').read())
B=paras(io.open(f'源码/chunks/{c}.tex',encoding='utf-8').read())
print(f'paras {len(A)}/{len(B)}; showing {a}..{b}')
for i in range(a,min(b,len(A))):
    print(f'\n--- [{i}] SRC ---')
    print(re.sub(r'\n+','\n',A[i]))
    print(f'--- [{i}] TR ---')
    print(B[i] if i<len(B) else '<MISSING>')
