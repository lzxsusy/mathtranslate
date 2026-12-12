import re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
def envs(t):
    out=[]
    for m in re.finditer(r'\\begin\{(thm|prop|cor|lem|defn|conj|rem|claim|obs|qthm|qlem|hypoth|mainthm|maincor|mainlem)\}(.*?)\\end\{\1\}',t,re.S):
        body=m.group(2)
        # strip displays and labels/refs for compactness
        b=re.sub(r'\$\$.*?\$\$','[..]',body,flags=re.S)
        b=re.sub(r'\\begin\{equation\}.*?\\end\{equation\}','[eq]',b,flags=re.S)
        b=re.sub(r'\s+',' ',b).strip()
        out.append((m.group(1),b))
    return out
c=sys.argv[1]
A=envs(io.open(f'工程文件/work/source_sections/{c}.tex',encoding='utf-8').read())
B=envs(io.open(f'源码/chunks/{c}.tex',encoding='utf-8').read())
print(f'{c}: envs {len(A)}/{len(B)}')
for i in range(min(len(A),len(B))):
    ta,sa=A[i]; tb,sb=B[i]
    print(f'\n#{i} {ta}: {sa[:180]}')
    print(f'   {tb}: {sb[:180]}')
