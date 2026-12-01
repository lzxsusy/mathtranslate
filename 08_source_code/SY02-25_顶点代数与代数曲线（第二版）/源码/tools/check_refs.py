"""检查全书字面交叉引用是否指向本译本里真实存在的编号。

原书按字面编号互引（译手不写 \\ref），所以「定理 3.3.7」这类引用是否正确，
只能靠编号表核对。本脚本：
  1. 收集译本里已定义的编号：\\para{N.M.K}、\\statement{类}{N.M.K}、\\tag{N.M.K}、
     \\stmtlabel{N.M.K}、以及段落式 \\textbf{N.M.K.}；
  2. 收集正文里的引用：定理/命题/引理/推论/定义/注/例/公式/式 N.M.K，
     以及 §N.M / §N.M.K；
  3. 报告指向不存在的编号（可能是原书引用错的页/号，也可能是译文写错）。

用法：python tools/check_refs.py [--verbose]
"""
import io
import os
import re
import sys
from collections import Counter, defaultdict

CHUNK_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chunks")

DEF_RE = [
    re.compile(r"\\para\{(\d+\.\d+(?:\.\d+)?)\}"),
    re.compile(r"\\statement\{[^}]*\}\{(\d+\.\d+(?:\.\d+)?)\}"),
    re.compile(r"\\tag\{(\d+\.\d+(?:\.\d+)?)\}"),
    re.compile(r"\\stmtlabel\{(\d+\.\d+(?:\.\d+)?)\}"),
    re.compile(r"\\textbf\{(\d+\.\d+(?:\.\d+)?)\.\}"),
    # 节号也算可引用编号：\label{sec:6.5} / \label{ch:6}
    re.compile(r"\\label\{sec:(\d+\.\d+)\}"),
    re.compile(r"\\label\{ch:(\d+)\}"),
    # 原书有些小节只以 \para{N.M.x} 出现，两段式节号仍写在 \label 里；
    # 另有若干章内小节（如 "6.5"）由 \section 提供，上面已覆盖。
]

# 引用：中文指示词 + 编号；「式 (1.2.3)」「公式 (1.2.3)」「§1.2.3」都要抓
REF_RE = re.compile(
    r"(?:定理|命题|引理|推论|定义|注|例|公式|式|方程|§)\s*[（(]?\s*(\d+\.\d+(?:\.\d+)?)"
)


def strip_comments(line: str) -> str:
    out = []
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "%" and (i == 0 or line[i - 1] != "\\"):
            break
        out.append(ch)
        i += 1
    return "".join(out)


def main() -> int:
    verbose = "--verbose" in sys.argv
    defined = defaultdict(set)   # 编号 -> {块名}
    refs = []                     # (块, 行号, 指示词, 编号, 原文行)
    for name in sorted(os.listdir(CHUNK_DIR)):
        if not name.endswith(".tex"):
            continue
        block = name[:-4]
        path = os.path.join(CHUNK_DIR, name)
        for lineno, raw in enumerate(io.open(path, encoding="utf-8"), 1):
            line = strip_comments(raw)
            if not line.strip():
                continue
            for pat in DEF_RE:
                for m in pat.finditer(line):
                    defined[m.group(1)].add(block)
            for m in REF_RE.finditer(line):
                # 跳过指向外部文献的编号：「见 [Fu] 定理 1.5.4」里的 1.5.4 是 Fulton 书内编号
                if re.search(r"\]\s*$", line[: m.start()]):
                    continue
                refs.append((block, lineno, m.group(1), line.strip()))

    missing = [r for r in refs if r[2] not in defined]
    print(f"已定义编号 {len(defined)} 个；引用 {len(refs)} 处；指向未定义编号 {len(missing)} 处")
    if missing:
        by_num = Counter(m[2] for m in missing)
        for num, cnt in by_num.most_common():
            print(f"  缺 {num}（被引 {cnt} 次）")
            if verbose:
                for block, lineno, n, line in missing:
                    if n == num:
                        print(f"    {block}.tex:{lineno}: {line[:100]}")
    return 0 if not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
