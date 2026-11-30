# -*- coding: utf-8 -*-
"""核对每块的编号连续性：段落号 + 定理类环境的编号。"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = os.path.join(ROOT, "源码", "chunks")
OUT = []
EXP = {"ch01": ("1.1", "1.20"), "ch02": ("2.1", "2.17"), "ch03": ("3.1", "3.22"),
       "ch04": ("4.1", "4.28"), "ch05": ("5.1", "5.11"), "ch06": ("5.12", "5.20"),
       "ch07": ("6.1", "6.24"), "ch09": ("9.1", "9.17"), "ch10": ("10.1", "10.9")}


def nums(path):
    s = io.open(path, encoding="utf-8").read()
    got = [(m.start(), m.group(1)) for m in re.finditer(r"\\pnum\{([0-9.]+)\}", s)]
    got += [(m.start(), m.group(1)) for m in
            re.finditer(r"\\begin\{(?:lem|thm|prop|cor|defn|rem|exmp|claim)\}\[([0-9.]+)\]", s)]
    got.sort()
    return [g[1] for g in got]


def key(x):
    parts = x.split(".")
    if len(parts) != 2:
        OUT.append("!! 异常编号: " + x)
        return (0, 0)
    return (int(parts[0]), int(parts[1]))


bad = 0
for cid in ["ch%02d" % i for i in range(1, 11)]:
    p = os.path.join(d, cid + ".tex")
    if not os.path.exists(p):
        OUT.append(f"{cid}: 缺文件"); bad += 1; continue
    ns = nums(p)
    if not ns:
        OUT.append(f"{cid}: 占位（无编号）"); bad += 1; continue
    ks = [key(n) for n in ns]
    dup = sorted({n for n in ns if ns.count(n) > 1}, key=key)
    line = f"{cid}: {len(ns)} 条，{ns[0]}–{ns[-1]}"
    if cid in EXP:
        lo, hi = EXP[cid]
        klo, khi = key(lo), key(hi)
        miss = []
        if klo[0] == khi[0]:
            have = {k[1] for k in ks if k[0] == klo[0]}
            miss = [f"{klo[0]}.{b}" for b in range(klo[1], khi[1] + 1) if b not in have]
        else:
            secs = sorted({k[0] for k in ks})
            if secs and secs[0] != klo[0]:
                miss.append(f"无 §{klo[0]}")
        if miss:
            line += f"  缺: {','.join(miss)}"
            bad += 1
    if dup:
        line += f"  重: {','.join(dup)}"
        bad += 1
    if ks != sorted(ks):
        line += "  顺序不对"
        bad += 1
    OUT.append(line)

p = os.path.join(d, "ch08.tex")
s = io.open(p, encoding="utf-8").read()
secs = re.findall(r"\\section\{([^}]*)\}", s)
OUT.append("ch08 的 section: " + str(secs if secs else "无"))
OUT.append("ch08 编号: " + " ".join(nums(p)))
OUT.append("问题数: %d" % bad)
io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_verify.out"), "w",
        encoding="utf-8").write("\n".join(OUT) + "\n")
