# -*- coding: utf-8 -*-
import sys, re, os, collections
sys.stdout.reconfigure(encoding='utf-8')
W = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-141_约化群的chtoucas与整体Langlands参数化\工程文件\work"
T = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-141_约化群的chtoucas与整体Langlands参数化\源码\chunks"
envs = r"gather\*?|align\*?|equation\*?|multline\*?|eqnarray\*?"

def norm(s):
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = s.replace("\r", "")
    s = re.sub(r"\s+", " ", s)
    return s.strip()

def disp(t):
    return [norm(m.group(0)) for m in re.finditer(r"\\begin\{(" + envs + r")\}.*?\\end\{\1\}", t, flags=re.S)]

def inline(t):
    # remove display envs first, then find $...$ atoms
    t2 = re.sub(r"\\begin\{(" + envs + r")\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t2 = re.sub(r"\$\$.*?\$\$", " ", t2, flags=re.S)
    t2 = re.sub(r"(?<!\\)%.*", "", t2)
    return [m.group(0) for m in re.finditer(r"(?<!\\)\$[^$]*\$", t2)]

for i in range(1, 9):
    cid = f"ch{i:02d}"
    s = open(os.path.join(W, "src_chunks", cid + ".src.tex"), encoding="utf-8").read()
    t = open(os.path.join(T, cid + ".tex"), encoding="utf-8").read()
    sd, td = disp(s), disp(t)
    print("="*20, cid, "display envs", len(sd), len(td))
    # compare after normalizing \text content and whitespace
    def n2(x):
        x = re.sub(r"\\text\{[^{}]*\}", r"\\text{·}", x)
        x = re.sub(r"\s+", "", x)
        return x
    sc = collections.Counter(map(n2, sd)); tc = collections.Counter(map(n2, td))
    miss = sc - tc; extra = tc - sc
    print("  disp missing:", sum(miss.values()), "extra:", sum(extra.values()))
    for k in list(miss)[:4]:
        print("   M ", k[:250])
    for k in list(extra)[:4]:
        print("   E ", k[:250])
    si, ti = inline(s), inline(t)
    # compare atoms after normalize
    def n3(x):
        x = re.sub(r"\\text\{[^{}]*\}", r"\\text{·}", x)
        return re.sub(r"\s+", "", x)
    sc2 = collections.Counter(map(n3, si)); tc2 = collections.Counter(map(n3, ti))
    miss2 = sc2 - tc2; extra2 = tc2 - sc2
    print("  inline atoms", len(si), len(ti), "missing kinds", sum(miss2.values()), "extra kinds", sum(extra2.values()))
    for k,v in list(miss2.items())[:5]: print("   IM", v, k[:160])
    for k,v in list(extra2.items())[:5]: print("   IE", v, k[:160])
