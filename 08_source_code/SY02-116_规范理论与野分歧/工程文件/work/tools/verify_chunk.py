# -*- coding: utf-8 -*-
"""逐块自检：结构/数学/引用序列/术语/译注/残留英文。用法：
   python verify_chunk.py ch07            # 单块
   python verify_chunk.py                 # 全部 19 块
退出码 0 = 全部 PASS。"""
import os, re, sys, collections

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # 工程文件/work
SRC = os.path.join(WORK, "src_chunks")
OUT = os.path.abspath(os.path.join(WORK, "..", "..", "源码", "chunks"))
BLACK = ["知乎", "百度百科", "CSDN", "简书", "博客园", "维基百科", "公众号"]
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
MATH_ENVS = ("equation", "equation*", "align", "align*", "gather", "gather*",
             "eqnarray", "eqnarray*", "multline", "multline*", "array", "matrix",
             "pmatrix", "bmatrix", "cases", "split", "aligned")

def strip_comments(s):
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in s.splitlines())

def environments(s):
    return collections.Counter(re.findall(r"\\begin\{([^}]*)\}", s))

def math_bits(s):
    """抽取行内 $...$、$$...$$、\[...\] 以及数学环境体，归一化空白后作为多重集。"""
    s = strip_comments(s)
    out = []
    out += re.findall(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", s, re.S)
    s2 = re.sub(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$", " ", s, flags=re.S)
    out += re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", s2, re.S)
    out += re.findall(r"\\\[(.+?)\\\]", s2, re.S)
    for env in MATH_ENVS:
        for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (re.escape(env), re.escape(env)), s2, re.S):
            body = re.sub(r"\\label\{[^}]*\}", "", m.group(1))
            out.append(body)
    return collections.Counter(re.sub(r"\s+", "", x) for x in out)

def refs(s):
    return [tuple(re.findall(r"\\(%s)\{([^}]*)\}" % k, s)) for k in ("label", "ref", "eqref", "cite", "bibitem")]

def structure(s):
    keys = ["\\section", "\\subsection", "\\subsubsection", "\\begin{equation}", "\\begin{equation*}",
            "\\begin{align}", "\\begin{figure}", "\\caption", "\\item", "\\begin{thebibliography}",
            "\\epsfxsize", "\\includegraphics", "\\def\\", "\\newcommand", "\\bibitem"]
    return [(k, s.count(k)) for k in keys]

def check(name):
    f1 = os.path.join(SRC, name + ".tex")
    f2 = os.path.join(OUT, name + ".tex")
    p = []
    if not os.path.exists(f2):
        return ["缺少译文文件 %s" % f2]
    a = open(f1, encoding="utf-8").read()
    b = open(f2, encoding="utf-8").read()
    ea, eb = environments(a), environments(b)
    for k in set(ea) | set(eb):
        if ea.get(k, 0) != eb.get(k, 0):
            p.append("环境数不符 %s: 原 %d / 译 %d" % (k, ea.get(k, 0), eb.get(k, 0)))
    ma, mb = math_bits(a), math_bits(b)
    if ma != mb:
        miss = ma - mb
        extra = mb - ma
        if miss:
            p.append("丢失数学片段 %d 处，首个：%r" % (sum(miss.values()), list(miss)[0][:120]))
        if extra:
            p.append("新增/改动数学片段 %d 处，首个：%r" % (sum(extra.values()), list(extra)[0][:120]))
    ra, rb = refs(a), refs(b)
    for i, k in enumerate(("label", "ref", "eqref", "cite", "bibitem")):
        if ra[i] != rb[i]:
            p.append("%s 序列不符（原 %d / 译 %d）" % (k, len(ra[i]), len(rb[i])))
    for k, v in structure(a):
        if b.count(k) != v:
            p.append("结构计数不符 %s: 原 %d / 译 %d" % (k, v, b.count(k)))
    for w in BLACK:
        if w in b:
            p.append("黑名单来源词：%s" % w)
    notes = re.findall(r"\\zhnote\{", b)
    if len(notes) < 2:
        p.append("译注不足 2 条（实际 %d）" % len(notes))
    for m in re.finditer(r"\\zhnote\{((?:[^{}]|\{[^{}]*\})*)\}", b, re.S):
        if not re.search(r"\[来源：|\[依据：|\[译者按|\\cite\{", m.group(1)):
            p.append("译注缺出处标注：%r" % m.group(1)[:60])
    if re.search(r"TODO|FIXME|待补|待核|XXX|\?\?\?", b):
        p.append("残留占位符 TODO/待补/待核/???")
    if re.search(r"[\u4e00-\u9fff][,;:!?]", b):
        p.append("汉字后用半角标点：%r" % re.search(r"[\u4e00-\u9fff][,;:!?]", b).group(0))
    if re.search(r"[A-Za-z][,;:][^\s]", b):
        pass
    # 残留英文散文：6 个以上连续英文单词且该行无汉字
    for m in re.finditer(r"(?m)^(?![^\n]*[\u4e00-\u9fff])[^\n]*?(?:[A-Za-z][A-Za-z'\-]*\s+){6,}[A-Za-z]", b):
        p.append("疑似未译英文行：%r" % m.group(0)[:70])
    n_cjk = len(CJK.findall(b))
    if n_cjk < 300:
        p.append("汉字过少（%d），疑似未完成" % n_cjk)
    return p, n_cjk

if __name__ == "__main__":
    args = sys.argv[1:] or ["ch%02d" % i for i in range(1, 20)]
    bad = 0
    for name in args:
        r = check(name)
        if isinstance(r, list):
            print("%s  FAIL(缺文件)" % name); bad += 1; continue
        probs, n = r
        if probs:
            bad += 1
            print("%s  FAIL  汉字 %d" % (name, n))
            for x in probs[:12]:
                print("    - " + x)
        else:
            print("%s  PASS  汉字 %d" % (name, n))
    print("---- %d/%d 通过 ----" % (len(args) - bad, len(args)))
    sys.exit(1 if bad else 0)
