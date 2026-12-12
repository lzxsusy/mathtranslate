import re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
CJK=re.compile(r'[\u4e00-\u9fff]')
def strip(t):
    t=re.sub(r'\$\$.*?\$\$',' [式] ',t,flags=re.S)
    t=re.sub(r'\\begin\{(equation|multline|align|CD)\*?\}.*?\\end\{\1\*?\}',' [式] ',t,flags=re.S)
    t=re.sub(r'\$[^$]*\$',' [m] ',t)
    t=re.sub(r'\s+',' ',t)
    return t.strip()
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
    a=strip(A[i]); b=strip(B[i]) if i<len(B) else ''
    if len(a)<40 and len(b)<40: continue
    print(f'\n[{i}] S: {a[:520]}')
    print(f'     T: {b[:520]}')
