import re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
raw=open('工程文件/source.txt',encoding='utf-8').read()
# corpus without page headers
raw=re.sub(r'1239–\d\d','',raw)
corpus_nohyph=re.sub(r'-\s*\n\s*','',raw)
corpus_nohyph=re.sub(r'\s+',' ',corpus_nohyph)
corpus_hyph=re.sub(r'-\s*\n\s*',' ',raw)
corpus_hyph=re.sub(r'\s+',' ',corpus_hyph)
lines=[]
for p in range(46,54):
    for l in open('工程文件/pages/p%02d.txt'%p,encoding='utf-8'):
        l=l.rstrip('\n')
        if re.match(r'^\s*1239–\d\d\s*$', l): continue
        if not l.strip(): continue
        lines.append(l)
i=[k for k,l in enumerate(lines) if l.strip()=='References'][0]
refs=lines[i+1:]
entries=[]; cur=None
for l in refs:
    s=l.strip()
    if l[0]!=' ' or re.match(r'^\((19|20)\d\d|^\(unpublished|^\(forthcoming|^arXiv', s):
        if cur: entries.append(cur)
        cur=[s]
    else:
        cur.append(s)
if cur: entries.append(cur)
report=[]
def join(parts):
    t=''
    for p in parts:
        if not t: t=p
        elif t.endswith('-'):
            x=t[:-1]
            m=re.search(r'([A-Za-z]+)$',x)
            y=re.match(r'([a-z]+)',p)
            if m and y:
                X,Y=m.group(1),y.group(1)
                merged=(X+Y) in corpus_nohyph
                hyph=(X+'-'+Y) in corpus_hyph
                keep = hyph if hyph else (not merged) and (Y[0].isupper())
                report.append((X+'-'+Y, 'KEEP' if keep else 'JOIN', merged, hyph))
                t = (x+'-'+p) if keep else (x+p)
            else:
                t=x+p
        elif t.endswith('–'):
            t=t+p
        else:
            t=t+' '+p
    return t
ents=[join(e) for e in entries]
def tex(t):
    t=t.replace('“','``').replace('”',"''").replace('‘','`').replace('’',"'")
    t=re.sub(r'https\s*:\s*/\s*/\s*', 'https://', t)
    t=re.sub(r'(\w)\s\.\s(\w)', r'\1.\2', t)
    return t
out=['% c13 —— 参考文献（底本 1239--46 至 1239--53）','\\ysrc{1239--46}','\\begin{refs}']
for e in ents:
    t=tex(e).replace('\\','\\textbackslash{}').replace('&','\\&').replace('%','\\%').replace('#','\\#').replace('_','\\_')
    out.append('\\item '+t)
out.append('\\end{refs}')
open('源码/chunks/c13.tex','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print('entries',len(entries))
for r in report: print(r)
