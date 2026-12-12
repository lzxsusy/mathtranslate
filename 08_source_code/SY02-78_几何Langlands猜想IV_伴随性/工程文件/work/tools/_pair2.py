import re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
CJK=re.compile(r'[\u4e00-\u9fff]')
def paras(t):
    out=[]
    for blk in re.split(r'\n\s*\n',t):
        s=blk.strip('\n')
        if s.strip() and not s.strip().startswith('%'): out.append(s)
    return out
c=sys.argv[1]
A=paras(io.open(f'工程文件/work/source_sections/{c}.tex',encoding='utf-8').read())
B=paras(io.open(f'源码/chunks/{c}.tex',encoding='utf-8').read())
for i in range(min(len(A),len(B))):
    tr=B[i]
    if len(CJK.findall(tr))<8 and '\\begin{' not in tr and len(A[i])<200: continue
    print(f'\n==[{i}]== SRC: {re.sub(chr(10)+"+",chr(10),A[i])}')
    print(f'        TR : {tr}')
