import re, sys, io, os
sys.stdout.reconfigure(encoding='utf-8')
ROOT='.'

MATH_CMDS = r'(?:CB|CA|CR|C|CF|CG|CZ|CO|CP|CL|CM|CV|CH|CS|CT|CU|CC|SS|RR|PP|EE|OO|NN|ZZ|QQ|AA|FF|GG|KK|MM|XX|YY|LL|WW|BB|DD|HH|II|JJ|TT|UU|VV)\b'

def toks(tex):
    """把一段 tex 拆成 token 流：数学段原样，文本段归一化为 TEXT"""
    out=[]
    i=0; n=len(tex)
    buf=[]
    def flush():
        if buf:
            s=''.join(buf)
            s=re.sub(r'%[^\n]*','',s)
            s=re.sub(r'\s+',' ',s).strip()
            if s: out.append(('T',s))
            buf.clear()
    while i<n:
        c=tex[i]
        if c=='\\' and i+1<n:
            if tex.startswith('\\begin{equation',i) or tex.startswith('\\begin{align',i) or tex.startswith('\\begin{displaymath',i) or tex.startswith('\\begin{gather',i) or tex.startswith('\\[',i):
                flush()
                # find matching end
                if tex.startswith('\\[',i): end=tex.find('\\]',i)
                else:
                    m=re.match(r'\\begin\{([a-z]+)(\*?)\}',tex[i:])
                    env=m.group(1)
                    end=tex.find('\\end{'+env+m.group(2)+'}',i)
                if end==-1: end=n
                seg=tex[i:end]
                out.append(('M',seg))
                i=end
                continue
            if tex.startswith('\\begin{',i):
                flush()
                m=re.match(r'\\begin\{([^}]*)\}(?:\[[^\]]*\])?(?:\{([^}]*)\})?',tex[i:])
                out.append(('B',m.group(0)))
                i+=m.end()
                continue
            if tex.startswith('\\end{',i):
                flush()
                m=re.match(r'\\end\{([^}]*)\}',tex[i:])
                out.append(('E',m.group(0)))
                i+=m.end()
                continue
            buf.append(c)
            i+=1
            continue
        if c=='$':
            flush()
            if tex.startswith('$$',i):
                end=tex.find('$$',i+2); 
                if end==-1: end=n
                out.append(('M',tex[i:end+2])); i=end+2; continue
            end=tex.find('$',i+1)
            if end==-1: end=n
            out.append(('M',tex[i:end+1])); i=end+1; continue
        buf.append(c); i+=1
    flush()
    return out

def norm_m(s):
    s=re.sub(r'\s+','',s)
    s=s.replace('\\left','').replace('\\right','').replace('\\!','').replace('\\,','').replace('\\;','').replace('\\:','')
    s=re.sub(r'\\([,;:!])','',s)
    return s

def get(chunk):
    a=io.open(f'工程文件/work/source_sections/{chunk}.tex',encoding='utf-8').read()
    b=io.open(f'源码/chunks/{chunk}.tex',encoding='utf-8').read()
    return a,b

def main():
    for chunk in [f'ch{i:02d}' for i in range(10)]:
        a,b=get(chunk)
        ta=[t for t in toks(a) if t[0]!='T']
        tb=[t for t in toks(b) if t[0]!='T']
        # structural: begin/end sequence
        sa=[x for x in ta if x[0] in 'BE']
        sb=[x for x in tb if x[0] in 'BE']
        ma=[normalize(x[1]) for x in ta if x[0]=='M']
        mb=[normalize(x[1]) for x in tb if x[0]=='M']
        print(f'== {chunk}: envs orig={len(sa)} tr={len(sb)}  mathseg orig={len(ma)} tr={len(mb)}')
        if sa!=sb:
            print('   ENV DIFF:')
            import difflib
            for l in list(difflib.unified_diff([x[1] for x in sa],[x[1] for x in sb],lineterm=''))[:40]:
                print('    ',l)
        if ma!=mb:
            n=max(len(ma),len(mb))
            cnt=0
            for k in range(n):
                x=ma[k] if k<len(ma) else '<MISSING>'
                y=mb[k] if k<len(mb) else '<MISSING>'
                if x!=y:
                    cnt+=1
                    if cnt<=8:
                        print(f'   M#{k} orig: {x[:200]}')
                        print(f'         tr  : {y[:200]}')
            print(f'   math mismatches: {cnt}')

def normalize(x):
    return norm_m(x)
main()
