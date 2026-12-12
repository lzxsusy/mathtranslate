import re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
CJK=re.compile(r'[\u4e00-\u9fff]')
KW=re.compile(r'\b(if|only if|sufficient|necessary|equivalent|implies|follow|claim|unless|whenever|assume|provided|precisely|indeed|therefore|hence)\b',re.I)
def paras(t):
    out=[]
    for blk in re.split(r'\n\s*\n',t):
        s=blk.strip('\n')
        if s.strip() and not s.strip().startswith('%'): out.append(s)
    return out
c=sys.argv[1]; lo=int(sys.argv[2]); hi=int(sys.argv[3])
A=paras(io.open(f'工程文件/work/source_sections/{c}.tex',encoding='utf-8').read())
B=paras(io.open(f'源码/chunks/{c}.tex',encoding='utf-8').read())
for i in range(lo,min(hi,len(A))):
    a=A[i]; b=B[i] if i<len(B) else ''
    if not KW.search(a): continue
    if len(CJK.findall(b))<20: continue
    print(f'\n==[{i}]== S: {re.sub(chr(10)+"+"," ",a)[:600]}')
    print(f'         T: {re.sub(chr(10)+"+"," ",b)[:600]}')
