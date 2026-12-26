#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-141 分块机械核对（Lead，2026-12-26）
对每个已存在译文的 chNN：源 chunk ↔ 译文：label 集合、ref/cite 多重集、环境序、页锚、$ 奇偶、残留。
用法: python 工程文件/work/qa/mech_check.py [ch01 ...]
输出: work/qa/mech_report.tsv + stdout 摘要。退出码 0 表示 HARD 0。
"""
import sys, os, re, json, collections
sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
PROJ = os.path.dirname(os.path.dirname(WORK))
SRC = os.path.join(PROJ, "源码", "chunks")
SRCC = os.path.join(WORK, "src_chunks")
OUT = os.path.join(HERE, "mech_report.tsv")

def read(p):
    return open(p, encoding="utf-8", errors="replace").read()

def strip_comments(t):
    # remove % comments except escaped \%
    return re.sub(r"(?<!\\)%.*", "", t)

def argmult(t, cmd):
    return collections.Counter(re.findall(r"\\" + cmd + r"\{([^{}]*)\}", t))

def envseq(t):
    return [(m.group(1), m.group(2)) for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", t)]

def envbal(t):
    seq = envseq(t)
    st = []
    bad = []
    for kind, name in seq:
        if kind == "begin":
            st.append(name)
        else:
            if not st:
                bad.append("extra end " + name); continue
            # find nearest open same name
            if st[-1] == name:
                st.pop()
            elif name in st:
                while st and st[-1] != name:
                    bad.append("unclosed " + st.pop())
                st.pop()
            else:
                bad.append("mismatched end " + name)
    bad += ["unclosed " + x for x in st]
    return bad

def dollars_ok(t):
    # count unescaped $ not \$
    s = re.sub(r"\\\$", "", t)
    n = s.count("$")
    return n % 2 == 0, n

def main():
    ids = sys.argv[1:] or ["ch%02d" % i for i in range(1, 9)]
    rows = []
    hard_total = 0
    for cid in ids:
        tp = os.path.join(SRC, cid + ".tex")
        sp = os.path.join(SRCC, cid + ".src.tex")
        if not os.path.exists(tp) or os.path.getsize(tp) < 50:
            print(cid, "MISSING translation"); continue
        st = read(sp); tt = read(tp)
        srct = strip_comments(st); tran = strip_comments(tt)
        issues = []
        # labels
        sl = argmult(srct, "label"); tl = argmult(tran, "label")
        if sl != tl:
            issues.append("LABEL diff missing=%s extra=%s" % (list((sl-tl).elements())[:8], list((tl-sl).elements())[:8]))
        for cmd in ("ref", "eqref", "cite"):
            sc = argmult(srct, cmd); tc = argmult(tran, cmd)
            if sc != tc:
                issues.append("%s diff missing=%d extra=%d ex=%s" % (cmd.upper(), sum((sc-tc).values()), sum((tc-sc).values()), list((sc-tc).elements())[:5]))
        for cmd in ("thmref","propref","lemref","defiref","corref","remref","conjref","questref","constructionref","secref"):
            sc = argmult(srct, cmd); tc = argmult(tran, cmd)
            if sc != tc:
                issues.append("%s diff missing=%d extra=%d" % (cmd, sum((sc-tc).values()), sum((tc-sc).values())))
        # env sequence names (begin only order) compare
        sb = [n for k,n in envseq(srct) if k=="begin"]
        tb = [n for k,n in envseq(tran) if k=="begin"]
        if collections.Counter(sb) != collections.Counter(tb):
            miss = collections.Counter(sb) - collections.Counter(tb); extra = collections.Counter(tb) - collections.Counter(sb)
            issues.append("ENV count diff missing=%s extra=%s" % (dict(miss), dict(extra)))
        bad = envbal(tran)
        if bad: issues.append("ENV unpaired: " + "; ".join(bad[:6]))
        # page anchors
        expected = re.findall(r"^% ===== PDF PAGE (\d+)", st, re.M)
        if cid == "ch01":
            # page 1 starts at source line 1 (title page); the introduction begins on p1, so ch01 must also carry \ysrc{1}
            expected = ["1"] + expected
        got = re.findall(r"\\ysrc\{([^}]+)\}", tt)
        if expected != got:
            if sorted(expected) != sorted(got):
                issues.append("YSRC mismatch expected=%s got=%s" % (expected, got))
            else:
                issues.append("YSRC order differs expected=%s got=%s" % (expected, got))
        # dollars
        ok, n = dollars_ok(tt)
        if not ok: issues.append("DOLLAR odd n=%d" % n)
        # residue
        for pat in ("TODO", "待译", "待补", "⟨", "FIXME"):
            if pat in tt: issues.append("RESIDUE " + pat)
        # unescaped % markers in translated? remove comments anyway
        # count CJK
        cjk = len(re.findall(r"[\u4e00-\u9fff]", strip_comments(tt)))
        zhnotes = len(re.findall(r"\\zhnote\{", tt))
        rows.append((cid, len(tt), cjk, len(expected), len(got), zhnotes, "HARD" if issues else "OK", " | ".join(issues)))
        if issues: hard_total += 1
        print("%s: cjk=%d ysrs=%d/%d zhnotes=%d -> %s %s" % (cid, cjk, len(got), len(expected), zhnotes, "HARD" if issues else "OK", " | ".join(issues)[:400]))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("chunk\tbytes\tcjk\tysrc_expected\tysrc_got\tzhnotes\tstatus\tissues\n")
        for r in rows: f.write("\t".join(map(str, r)) + "\n")
    print("HARD chunks:", hard_total)
    return 0 if hard_total == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
