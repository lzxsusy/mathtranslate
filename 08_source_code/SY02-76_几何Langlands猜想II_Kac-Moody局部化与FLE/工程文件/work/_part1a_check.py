# -*- coding: utf-8 -*-
"""Mechanical cross-checks: source (English) vs target (Chinese) chunk."""
import re, sys, io, difflib, json

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"
SRC = ROOT + r"\工程文件\work\source_sections\%s.tex"
TGT = ROOT + r"\源码\chunks\%s.tex"

def load(p):
    s = io.open(p, encoding="utf-8").read()
    s = s.replace("\r\n", "\n")
    return s

def strip_comments(s):
    out = []
    for line in s.split("\n"):
        # remove unescaped %
        res = []
        i = 0
        while i < len(line):
            c = line[i]
            if c == "\\" and i + 1 < len(line):
                res.append(line[i:i+2]); i += 2; continue
            if c == "%":
                break
            res.append(c); i += 1
        out.append("".join(res))
    return "\n".join(out)

def labels(s):
    return re.findall(r"\\label\{([^}]*)\}", s)

def refs(s):
    return sorted(set(re.findall(r"\\(?:eq)?ref\{([^}]*)\}", s)))

def cites(s):
    ks = []
    for m in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", s):
        for k in m.split(","):
            ks.append(k.strip())
    return sorted(set(ks))

def mathchunks(s):
    """Extract math-mode fragments in order, normalized."""
    s = strip_comments(s)
    chunks = []
    # display math $$...$$ and \[...\]
    for pat in (r"\$\$(.+?)\$\$", r"\\\[(.+?)\\\]"):
        for m in re.finditer(pat, s, re.S):
            chunks.append(("disp", m.group(1)))
    # equation-like environments
    for env in ("equation", "multline", "align", "gather", "eqnarray"):
        for m in re.finditer(r"\\begin\{%s\*?\}(.+?)\\end\{%s\*?\}" % (env, env), s, re.S):
            chunks.append(("env", m.group(1)))
    # inline $...$ (single, not $$)
    t = s
    for m in re.finditer(r"(?<!\$)\$([^$]+?)\$(?!\$)", t, re.S):
        chunks.append(("inl", m.group(1)))
    norm = []
    for kind, c in chunks:
        c = re.sub(r"\s+", "", c)
        norm.append(kind + "|" + c)
    return norm

def envblocks(s, env):
    out = []
    for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (env, env), s, re.S):
        out.append(m.group(1))
    return out

def main(ch):
    a = load(SRC % ch); b = load(TGT % ch)
    sa = strip_comments(a); sb = strip_comments(b)
    print("=" * 100)
    print("## %s   src lines=%d tgt lines=%d" % (ch, a.count("\n"), b.count("\n")))
    la, lb = labels(sa), labels(sb)
    print("-- labels: src=%d tgt=%d" % (len(la), len(lb)))
    for x in la:
        if x not in lb: print("   MISSING label:", x)
    for x in lb:
        if x not in la: print("   EXTRA   label:", x)
    ra, rb = refs(sa), refs(sb)
    miss = [x for x in ra if x not in rb]; extra = [x for x in rb if x not in ra]
    if miss: print("   refs only in src:", miss)
    if extra: print("   refs only in tgt:", extra)
    ca, cb = cites(sa), cites(sb)
    if ca != cb:
        print("   cites only src:", [x for x in ca if x not in cb])
        print("   cites only tgt:", [x for x in cb if x not in ca])
    for env in ("thm", "prop", "cor", "lem", "rem", "defn", "quest", "conj"):
        na, nb = len(envblocks(sa, env)), len(envblocks(sb, env))
        if na or nb:
            flag = "" if na == nb else "  <<< COUNT MISMATCH"
            print("-- env %-6s src=%-3d tgt=%-3d%s" % (env, na, nb, flag))
    ma, mb = mathchunks(a), mathchunks(b)
    print("-- math fragments: src=%d tgt=%d" % (len(ma), len(mb)))
    if ma != mb:
        sm = difflib.SequenceMatcher(None, ma, mb, autojunk=False)
        n = 0
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal": continue
            n += 1
            print("  [MATHDIFF %s] src[%d:%d] tgt[%d:%d]" % (tag, i1, i2, j1, j2))
            for x in ma[i1:i2]: print("     - " + x[:400])
            for x in mb[j1:j2]: print("     + " + x[:400])
            if n > 60:
                print("  ... more"); break
    else:
        print("   MATH IDENTICAL (normalized)")

if __name__ == "__main__":
    for ch in sys.argv[1:]:
        main(ch)
