#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-93 译稿 lint：禁用句式、旧术语、环境配平、\\ysrc 页锚、\\cite。

用法（任意目录）：
    python 工程文件/lint.py
输出：工程文件/reports/lint.md
退出码：0 表示无问题；1 表示有问题（问题、缺页、重复页锚或页锚非递增）。
"""
import os
import re
import sys
import glob

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
SRC = os.path.join(PROJ, "源码")
OUT = os.path.join(HERE, "reports", "lint.md")

BANNED_PATTERNS = [
    (r"被[^。；，]{0,12}所", "禁用句式：被……所"),
    (r"进行[^。；，]{0,8}的", "禁用句式：进行……的"),
    (r"对于[^。；，]{0,10}而言", "禁用句式：对于……而言"),
]
TERM_MAP = {
    "相干层": "凝聚层",
    "模栈": "模叠",
    "派生范畴": "导出范畴",
    "圆环空间": "环路空间",
    "配价": "配边",
}
ENV_RE = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")
YSRC_RE = re.compile(r"\\ysrc\{(\d+)\}")
TN_RE = re.compile(r"\\tn\{")
YZ_RE = re.compile(r"\\yz\{")

EXPECTED_PAGES = list(range(1, 23))  # 底本 22 页，印刷页 = PDF 页


def tex_files():
    files = sorted(glob.glob(os.path.join(SRC, "*.tex")))
    files += sorted(glob.glob(os.path.join(SRC, "front", "*.tex")))
    files += sorted(glob.glob(os.path.join(SRC, "chunks", "*.tex")))
    return files


def strip_comments(line):
    return re.sub(r"(?<!\\)%.*$", "", line)


def main():
    issues = []
    env_stack = []
    ysrc_pages = []
    total_lines = 0
    n_tn = 0
    n_yz = 0
    for path in tex_files():
        rel = os.path.relpath(path, PROJ).replace("\\", "/")
        is_front = os.sep + "front" + os.sep in path
        with open(path, encoding="utf-8") as f:
            for no, raw in enumerate(f, 1):
                total_lines += 1
                line = strip_comments(raw)
                # 行内 erb|...| 里的内容不是真代码，先抹掉
                line = re.sub(r"\\verb\|.*?\|", "", line)
                for pat, msg in BANNED_PATTERNS:
                    if re.search(pat, line):
                        issues.append((rel, no, msg, raw.strip()[:60]))
                for bad, good in TERM_MAP.items():
                    # 术语表里「不译作「相干层」」这类元讨论行豁免
                    if bad in line and "不译作" not in line:
                        issues.append((rel, no, "旧术语：%s → %s" % (bad, good), raw.strip()[:60]))
                for kind, name in ENV_RE.findall(line):
                    if kind == "begin":
                        env_stack.append((rel, no, name))
                    else:
                        if not env_stack:
                            issues.append((rel, no, "环境不配平：多余的 \\end{%s}" % name, ""))
                        else:
                            _, _, top = env_stack.pop()
                            if top != name:
                                issues.append((rel, no, "环境不配平：\\end{%s} 对 \\begin{%s}" % (name, top), ""))
                for p in YSRC_RE.findall(line):
                    ysrc_pages.append(int(p))
                    if is_front:
                        issues.append((rel, no, "前言区不应出现 \\ysrc 页锚", raw.strip()[:60]))
                n_tn += len(TN_RE.findall(line))
                n_yz += len(YZ_RE.findall(line))
                if "\\cite" in line:
                    issues.append((rel, no, "出现 \\cite（本工程用 [n] 编号，不用 bib）", raw.strip()[:60]))
    for rel, no, name in env_stack:
        issues.append((rel, no, "环境未闭合：\\begin{%s}" % name, ""))

    missing = [p for p in EXPECTED_PAGES if p not in ysrc_pages]
    dup = sorted({p for p in ysrc_pages if ysrc_pages.count(p) > 1})
    order_ok = ysrc_pages == sorted(ysrc_pages)

    lines = ["# SY02-93 lint 报告", "",
             "自动生成：`python 工程文件/lint.py`。", "",
             "## 汇总", "",
             "| 项 | 值 |", "|---|---|",
             "| 扫描 tex 文件 | %d |" % len(tex_files()),
             "| 总行数 | %d |" % total_lines,
             "| 问题数 | %d |" % len(issues),
             "| 页锚 `\\ysrc` 个数 | %d |" % len(ysrc_pages),
             "| 缺页 | %s |" % (", ".join(map(str, missing)) if missing else "无"),
             "| 重复页锚 | %s |" % (", ".join(map(str, dup)) if dup else "无"),
             "| 页锚顺序 | %s |" % ("递增" if order_ok else "非递增"),
             "| 原注 `\\yz` 条数 | %d |" % n_yz,
             "| 译者注 `\\tn` 条数 | %d |" % n_tn,
             ""]
    if issues:
        lines += ["## 问题", "", "| 文件 | 行 | 类型 | 片段 |", "|---|---|---|---|"]
        for rel, no, msg, frag in issues:
            lines.append("| %s | %d | %s | `%s` |" % (rel, no, msg, frag.replace("|", "\\|")))
        lines.append("")
    else:
        lines += ["## 问题", "", "无。", ""]

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("lint: %d issues, %d ysrc anchors, %d missing pages -> %s"
          % (len(issues), len(ysrc_pages), len(missing), os.path.basename(OUT)))
    return 1 if issues or missing or dup or not order_ok else 0


if __name__ == "__main__":
    sys.exit(main())
