# -*- coding: utf-8 -*-
"""核对各分块是否把编号陈述一条不少地译出。

用法：
    python tools/_checkchunks.py            # 只查已落盘（非占位）的块
    python tools/_checkchunks.py ch03 ch05  # 只查指定块

判据：
* 占位文件（<300 字节）跳过；
* 从 `\\begin{env}[KEY]` 抽编号，与 work/_chunkmap.tsv 的期望清单逐条比对；
* 另外统计 `\\pnum{...}` 的编号，报告「陈述之外还写了几条编号正文段」；
* 报缺失、重复、越界（不在本块清单里）三类问题。
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.dirname(os.path.dirname(ROOT))
ENVS = "thm|thmstar|lem|prop|cor|claim|defn|exmp|rem|notn|conv"
EXER = re.compile(r"\\begin\{(exer|prob)\}\[(\d{1,2}\.\d{1,3})\]")
STMT = re.compile(rf"\\begin\{{({ENVS})\}}\[(\d{{1,2}}\.\d{{1,3}})\]")
PNUM = re.compile(r"\\pnum\{([^}]*)\}")


def load_map():
    exp = {}
    for line in io.open(os.path.join(ROOT, "_chunkmap.tsv"), encoding="utf-8").read().splitlines()[1:]:
        f = line.split("\t")
        if len(f) >= 8:
            exp[f[0]] = f[7].split()
    return exp


def main(argv):
    exp = load_map()
    ids = argv or sorted(exp)
    bad = 0
    for cid in ids:
        p = os.path.join(PROJ, "源码", "chunks", cid + ".tex")
        if not os.path.exists(p):
            print(f"{cid}: 文件不存在"); bad += 1; continue
        src = io.open(p, encoding="utf-8").read()
        if len(src.encode("utf-8")) < 300:
            print(f"{cid}: 仍是占位（{len(src)} 字符），跳过"); continue
        got = [m.group(2) for m in STMT.finditer(src)]
        want = exp[cid]
        miss = [k for k in want if k not in got]
        extra = [k for k in got if k not in want]
        dup = sorted({k for k in got if got.count(k) > 1})
        pn = PNUM.findall(src)
        exer = [m.group(2) for m in EXER.finditer(src)]
        status = "OK" if not (miss or extra or dup) else "✗"
        if status != "OK":
            bad += 1
        line = (f"{cid}: {status} 期望 {len(want)} 实得 {len(got)}"
                f"（pnum 段 {len(pn)} 条，习题 {len(exer)} 道）")
        if miss:
            line += f"\n    缺: {' '.join(miss)}"
        if extra:
            line += f"\n    多: {' '.join(extra)}"
        if dup:
            line += f"\n    重: {' '.join(dup)}"
        print(line)
    print("\n有问题的块:", bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
