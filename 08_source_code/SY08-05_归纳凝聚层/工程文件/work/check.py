# -*- coding: utf-8 -*-
"""SY08-05 合稿检查器。

用法（工程根目录）：
    python 工程文件/work/check.py            # 全部检查，打印摘要 + 写 check_report.tsv
    python 工程文件/work/check.py --strict   # 有 FATAL 时以退出码 1 结束

检查项：
  A 文件头 `% 覆盖底本 pNNN–pNNN` 是否存在
  B 禁用词（相干层 / 拟相干层 / Ind-凝聚层 / 固有态射 / 归纳相干）
  C 每文件页注释 `% pNNN` 的页范围与连续性（缺页 = 该页可能漏译）
  D 编号收集：gnum{...} 与 \begin{env}[...]，同节内是否重复、是否单调
  E 环境名合法性（只允许 preamble 里定义的陈述环境）
  F 标签/引用：\ref 未定义、label 重复
"""
import os
import re
import sys
import json
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SEC = os.path.join(ROOT, "源码", "sections")
OUT = os.path.join(HERE, "check_report.tsv")

ORDER = [
    "s00_translator_note", "s01_intro", "s02_sec1", "s03_sec2", "s04_sec3a",
    "s05_sec3b", "s06_sec4", "s07_sec5a", "s08_sec5b", "s09_sec6",
    "s10_sec7a", "s11_sec7b", "s12_sec8", "s13_sec9", "s14_sec10a",
    "s15_sec10b", "s16_sec11", "s19_refs", "s90_glossary",
]

BANNED = ["相干层", "拟相干层", "Ind-凝聚层", "归纳相干", "固有态射", "香干层"]

ENVS = {
    "definition", "theorem", "lemma", "proposition", "corollary", "remark",
    "example", "construction", "conjecture", "notation", "claim", "exercise",
    "question", "gnum", "proof",
}
# 方框环境与常见数学子环境，不算未知
EXTRA_ENVS = {"kanwu", "keytakeaways", "yizhu", "aligned", "aligned*", "gathered",
              "split", "cases", "matrix", "pmatrix", "bmatrix", "CD", "tikzcd*",
              "adjustbox", "landscape", "multicols*", "thebibliography", "list",
              "description", "figure", "quote", "verse", "small"}
# 必须带「% 覆盖底本 pNNN–pNNN」头的翻译文件（说明性/附录文件除外）
NOHEAD = {"s00_translator_note", "s19_refs", "s90_glossary"}

RE_HEAD = re.compile(r"^%\s*覆盖底本\s*p(\d+)\s*[–\-~]\s*p?(\d+)")
RE_PAGE = re.compile(r"^%\s*p(\d+)(?:\s*[（(].*)?\s*$")
RE_GNUM = re.compile(r"\\begin\{gnum\}\{([0-9]+(?:\.[0-9]+)*)\}")
RE_ENVN = re.compile(r"\\begin\{(%s)\}\[([0-9]+(?:\.[0-9]+)*)\]" % "|".join(sorted(ENVS - {"gnum", "proof"})))
RE_ANYENV = re.compile(r"\\begin\{([a-zA-Z*]+)\}")
RE_LABEL = re.compile(r"\\label\{([^}]+)\}")
RE_REF = re.compile(r"\\(?:ref|eqref)\{([^}]+)\}")


def numkey(s):
    return [int(x) for x in s.split(".")]


def main():
    rows = []
    fatal = 0
    all_labels = {}
    all_refs = defaultdict(list)

    for name in ORDER:
        path = os.path.join(SEC, name + ".tex")
        if not os.path.exists(path):
            rows.append((name, "FATAL", "文件不存在"))
            fatal += 1
            continue
        text = open(path, encoding="utf-8").read()
        lines = text.splitlines()

        # A 头注释
        head = RE_HEAD.match(lines[0]) if lines else None
        if not head and name not in NOHEAD:
            rows.append((name, "WARN", "首行缺 `% 覆盖底本 pNNN–pNNN`"))

        # B 禁用词：先剔掉「说明旧译不用」的句子与方框内的引述
        probe = re.sub(r"\\begin\{(yizhu|kanwu)\}.*?\\end\{\1\}", "", text, flags=re.S)
        probe = "\n".join(l for l in probe.splitlines()
                          if not any(k in l for k in ("禁", "旧译", "不用", "一律不")))
        for w in BANNED:
            n = probe.count(w)
            if n:
                rows.append((name, "FATAL", "禁用词「%s」出现 %d 次" % (w, n)))
                fatal += 1

        # C 页注释
        pages = sorted(int(m.group(1)) for m in (RE_PAGE.match(l) for l in lines) if m)
        if head:
            lo, hi = int(head.group(1)), int(head.group(2))
            missing = [p for p in range(lo, hi + 1) if p not in pages]
            if missing:
                rows.append((name, "WARN", "缺页注释 p" + ",".join(map(str, missing))))
        rows.append((name, "INFO", "页注释 %d 个：%s" % (
            len(pages), ("p%d–p%d" % (pages[0], pages[-1])) if pages else "（无）")))

        # D 编号：重复 + 单调
        nums = []
        for m in RE_GNUM.finditer(text):
            nums.append((m.start(), m.group(1), "gnum"))
        for m in RE_ENVN.finditer(text):
            nums.append((m.start(), m.group(2), m.group(1)))
        nums.sort()
        seen = {}
        last = None
        for pos, num, kind in nums:
            if num in seen:
                rows.append((name, "FATAL", "编号重复 %s（%s 与 %s）" % (num, seen[num], kind)))
                fatal += 1
            seen[num] = kind
            if last is not None and numkey(num) < numkey(last):
                rows.append((name, "WARN", "编号逆序 %s → %s" % (last, num)))
            last = num
        rows.append((name, "INFO", "编号 %d 个" % len(nums)))

        # E 环境
        for m in RE_ANYENV.finditer(text):
            e = m.group(1)
            if e in ENVS or e in EXTRA_ENVS:
                continue
            if e in ("itemize", "enumerate", "align*", "equation*", "center", "tabular",
                     "longtable", "tikzcd", "equation", "align", "gather*", "flalign*"):
                continue
            rows.append((name, "WARN", "未知环境 %s" % e))

        # F label / ref
        for m in RE_LABEL.finditer(text):
            lb = m.group(1)
            if lb in all_labels:
                rows.append((name, "FATAL", "label 重复 %s（也在 %s）" % (lb, all_labels[lb])))
                fatal += 1
            all_labels[lb] = name
        for m in RE_REF.finditer(text):
            all_refs[m.group(1)].append(name)

    for lb, where in sorted(all_refs.items()):
        if lb not in all_labels:
            rows.append((",".join(where), "WARN", "\\ref{%s} 未定义" % lb))

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("file\tlevel\tmessage\n")
        for r in rows:
            f.write("\t".join(r) + "\n")

    fat = [r for r in rows if r[1] == "FATAL"]
    warn = [r for r in rows if r[1] == "WARN"]
    print("FATAL %d / WARN %d  →  %s" % (len(fat), len(warn), OUT))
    for r in fat:
        print("  [FATAL] %s: %s" % (r[0], r[2]))
    if warn:
        print("  前 12 条 WARN：")
        for r in warn[:12]:
            print("  [WARN] %s: %s" % (r[0], r[2]))
    return 1 if (fat and "--strict" in sys.argv) else 0


if __name__ == "__main__":
    sys.exit(main())
