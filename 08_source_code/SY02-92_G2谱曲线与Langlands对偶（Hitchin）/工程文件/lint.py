#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-92 译稿 lint：禁用句式、术语一致性、标点、环境配平、\\ysrc 页锚（1–33）、\\cite。

用法（任意目录）：
    python 工程文件/lint.py
输出：工程文件/reports/lint.md
退出码：0 = 全绿；1 = 有问题
"""
import os
import re
import sys
import glob

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
SRC = os.path.join(PROJ, "源码")
OUT = os.path.join(HERE, "reports", "lint.md")

# ---------- 1. 禁用句式（04_playbook/01 §5） ----------
BANNED_PATTERNS = [
    (r"被[^。；，]{0,12}所", "禁用句式：被……所"),
    (r"进行[^。；，]{0,8}的", "禁用句式：进行……的"),
    (r"对于[^。；，]{0,10}而言", "禁用句式：对于……而言"),
    (r"使得[^。；，]{0,12}得以", "禁用句式：使得……得以"),
]

# ---------- 2. 术语一致性（旧写法 → 冻结写法） ----------
TERM_MAP = {
    "本征值": "特征值",
    "本征向量": "特征向量",
    "本征空间": "特征空间",
    "本征子丛": "特征子丛",
    "三次型": "三次形式",
    "范映射": "范数映射",
    "辛普莱克蒂克": "辛",
    "天穹层": "天窗层",
    "正则形": "正规形",
    "潘瑞姆": "Prym",
    "普吕姆": "Prym",
    "卡梅拉尔": "cameral",
    "纤维化映射": "Hitchin 纤维化",
}

# ---------- 3. 中文标点混用 ----------
PUNCT_PATTERNS = [
    (r"[\u4e00-\u9fff][,;:!?]", "中文后用半角标点"),
    (r"[\u4e00-\u9fff]\.(?![0-9A-Za-z])", "中文后用半角句点"),
    (r"[\u4e00-\u9fff]\"", "中文后用英文引号"),
]

ENV_RE = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")
YSRC_RE = re.compile(r"\\ysrc\{(\d+)\}")
INPUT_RE = re.compile(r"\\input\{([^}]+)\}")
EXPECTED_PAGES = list(range(1, 34))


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
    per_file_ysrc = {}
    inputs = []

    files = tex_files()
    for path in files:
        rel = os.path.relpath(path, PROJ).replace("\\", "/")
        per_file_ysrc[rel] = 0
        with open(path, encoding="utf-8") as f:
            for no, raw in enumerate(f, 1):
                total_lines += 1
                line = strip_comments(raw)
                for pat, msg in BANNED_PATTERNS:
                    if re.search(pat, line):
                        issues.append((rel, no, msg, raw.strip()[:60]))
                for bad, good in TERM_MAP.items():
                    if bad in line:
                        issues.append((rel, no, "旧术语：%s → %s" % (bad, good), raw.strip()[:60]))
                for pat, msg in PUNCT_PATTERNS:
                    if re.search(pat, line):
                        issues.append((rel, no, msg, raw.strip()[:60]))
                for kind, name in ENV_RE.findall(line):
                    if kind == "begin":
                        env_stack.append((rel, no, name))
                    else:
                        if not env_stack:
                            issues.append((rel, no, "环境不配平：多余的 \\end{%s}" % name, ""))
                        else:
                            _, _, top = env_stack.pop()
                            if top != name:
                                issues.append((rel, no,
                                               "环境不配平：\\end{%s} 对 \\begin{%s}" % (name, top), ""))
                for p in YSRC_RE.findall(line):
                    ysrc_pages.append(int(p))
                    per_file_ysrc[rel] += 1
                for m in INPUT_RE.findall(line):
                    inputs.append((rel, m))
                if "\\cite" in line and "\\citep" not in line:
                    issues.append((rel, no, "出现 \\cite（本工程不用 bib，文献按原题照录）", raw.strip()[:60]))
    for rel, no, name in env_stack:
        issues.append((rel, no, "环境未闭合：\\begin{%s}" % name, ""))

    # \input 目标存在性
    for rel, target in inputs:
        base = SRC
        cand = os.path.join(base, target if target.endswith(".tex") else target + ".tex")
        if not os.path.exists(cand):
            issues.append((rel, 0, "\\input 目标不存在：%s" % target, ""))

    # 页锚按页序跨文件分布，允许某个分块本身不含页锚（页界可能落在上一分块末尾）

    missing = [p for p in EXPECTED_PAGES if p not in ysrc_pages]
    dup = sorted({p for p in ysrc_pages if ysrc_pages.count(p) > 1})
    order_ok = ysrc_pages == sorted(ysrc_pages)

    lines = ["# SY02-92 lint 报告", "",
             "自动生成：`python 工程文件/lint.py`。", "",
             "## 汇总", "",
             "| 项 | 值 |", "|---|---|",
             "| 扫描 tex 文件 | %d |" % len(files),
             "| 总行数 | %d |" % total_lines,
             "| 问题数 | %d |" % len(issues),
             "| 页锚 `\\ysrc` 个数 | %d |" % len(ysrc_pages),
             "| 缺页（应为 1–33） | %s |" % (", ".join(map(str, missing)) if missing else "无"),
             "| 重复页锚 | %s |" % (", ".join(map(str, dup)) if dup else "无"),
             "| 页锚顺序 | %s |" % ("递增" if order_ok else "非递增"),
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
    print("lint: %d issues, %d ysrc anchors -> %s" % (len(issues), len(ysrc_pages), OUT))
    return 1 if issues or missing or dup or not order_ok else 0


if __name__ == "__main__":
    sys.exit(main())
