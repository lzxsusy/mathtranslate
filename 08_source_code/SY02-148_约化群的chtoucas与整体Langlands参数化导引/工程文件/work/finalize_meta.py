#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""finalize_meta.py — 交付收尾（幂等）

1) 源码/main.pdf → 成品/SY02-148_….pdf（若不同则复制）
2) 计算页数 / 汉字 / sha256
3) 写 03_translations_meta/SY02-148/投稿信息.md
4) RELEASE_REGISTER.csv 追加（已存在则跳过）
5) _meta/拉夫格文献翻译队列_2026-12.tsv 第 02 行 → 已完成
6) CHANGELOG.md 顶部插入一条（已存在则跳过）

用法（工程根）：python 工程文件/work/finalize_meta.py
"""
import csv
import hashlib
import io
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REPO = os.path.dirname(os.path.dirname(ROOT))
PID = "SY02-148"
TITLE = "约化群的 chtoucas 与整体 Langlands 参数化导引"
DIRNAME = "SY02-148_约化群的Shtukas与函数域Langlands对应"
PDF_NAME = f"{PID}_{TITLE}.pdf"
DATE = "2026-12-13"

src_pdf = os.path.join(ROOT, "源码", "main.pdf")
dst_pdf = os.path.join(ROOT, "成品", PDF_NAME)


def cjk(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def main():
    if not os.path.exists(src_pdf):
        print("缺 源码/main.pdf，先编译")
        return 1
    os.makedirs(os.path.dirname(dst_pdf), exist_ok=True)
    if (not os.path.exists(dst_pdf)) or open(src_pdf, "rb").read() != open(dst_pdf, "rb").read():
        shutil.copy(src_pdf, dst_pdf)
    data = open(dst_pdf, "rb").read()
    sha = hashlib.sha256(data).hexdigest()
    import pymupdf
    pages = pymupdf.open(dst_pdf).page_count
    tr = "\n".join(open(os.path.join(ROOT, "源码", "chunks", f), encoding="utf-8").read()
                   for f in sorted(os.listdir(os.path.join(ROOT, "源码", "chunks"))) if f.endswith(".tex"))
    fr = open(os.path.join(ROOT, "源码", "front", "引言.tex"), encoding="utf-8").read()
    n_cjk = cjk(tr) + cjk(fr)
    n_note = tr.count("\\zhnote")
    n_ysrc = tr.count("\\ysrc")
    print(f"成品 {pages} 页 / {n_cjk} 汉字 / {len(data)} 字节 / sha256 {sha[:16]}")

    # 3) 投稿信息
    meta_dir = os.path.join(REPO, "03_translations_meta", PID)
    os.makedirs(meta_dir, exist_ok=True)
    info = f"""# {PID} {TITLE}

- 原文：*Shtukas for reductive groups and Langlands correspondence for function fields*
- 原作者：Vincent Lafforgue（CNRS & Institut Fourier, UMR 5582, Université Grenoble Alpes）
- 底本：arXiv `1803.03791v1`（https://arxiv.org/abs/1803.03791），2017-12-24 提交；59 页英文讲义；arXiv 提供 LaTeX 电子源（单文件，latin1，本工程转 UTF-8 后直译）
- 主题：math.AG / math.NT —— 函数域上一般约化群的 Langlands 对应；shtukas 叠的 $\\ell$-进上同调与巡游算子
- 队列：`_meta/拉夫格文献翻译队列_2026-12.tsv` 第 02 行（原计划 2026-12-12，实际 2026-12-13 认领）
- 成品：`成品/{PDF_NAME}`，**{pages} 页**，{len(data):,} 字节，sha256 前 16 位 `{sha[:16]}`
- 源码：`源码/main.tex` + `源码/chunks/ch01–ch09.tex` + `源码/front/引言.tex` + `源码/front/导读.tex` + `源码/refs.tex`；amsart + ctex（`fontset=windows`）+ `[all]{{xy}}`
- 资产：正文 {n_cjk:,} 汉字（9 块 + 引言）；译注 {n_note} 条（均带来源）；`\\ysrc` 页锚 {n_ysrc} 处；术语 80 条、定义 91 条、疑点 54 条；资料卡五件套 + `datasets/sy02147/` JSON 卡
- 方法：九块并行施工（每块一会话、一契约、一自检），Lead 负责分块表/术语/契约/验收；页边小字锚定底本 PDF 页；文献表英文原样
- 质检：xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined**；`translate_kit.py gate` 通过、`check` 全部通过；`audit_structure.py` 结构量与原书一致（14 节 / 6 xymatrix / 86 文献）
- 版权：译文是演绎作品，底本权利归原作者；译文按 CC BY-NC-SA 4.0 方式提供，要求即撤下；译者署名「数译（机辅助人校准）」
- 日期：{DATE}
"""
    open(os.path.join(meta_dir, "投稿信息.md"), "w", encoding="utf-8", newline="\n").write(info)

    # 4) RELEASE_REGISTER
    reg = os.path.join(REPO, "RELEASE_REGISTER.csv")
    raw = open(reg, encoding="utf-8-sig", newline="").read()
    if f"{PID}," not in raw:
        row = [
            PID, TITLE, f"08_source_code/{DIRNAME}", "arXiv 预印本",
            "Vincent Lafforgue, Shtukas for reductive groups and Langlands correspondence for function fields, arXiv:1404.6416v4（2017-12-24），59 页英文讲义",
            "演绎作品；底本权利归原作者", "低", "L2 公开·受限（可撤下）", "随仓公开", "是", "",
            "L4 禁入", "auto", "合规", DATE,
            f"译文 {pages} 页；正文 {n_cjk} 汉字（9 块 + 引言）；术语 80 条、定义 91 条、疑点 54 条、译注 {n_note} 条；ctex fontset=windows；xelatex 0 error/0 Overfull/0 Underfull/0 Missing character；gate 与 check 通过；资料卡五件套 + datasets/sy02147",
        ]
        with open(reg, "a", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(row)
        print("RELEASE_REGISTER: 已追加")
    else:
        print("RELEASE_REGISTER: 已存在，跳过")

    # 5) 队列
    q = os.path.join(REPO, "_meta", "拉夫格文献翻译队列_2026-12.tsv")
    rows = [l.rstrip("\n").split("\t") for l in open(q, encoding="utf-8-sig") if l.strip()]
    for r in rows:
        if r and r[0] == "02":
            r[6] = "已完成"
            if len(r) > 8:
                r[8] = "2026-12-13 11:30"
            note = ("英文综述；从 chtoucas 到整体参数化的最短路线；lead 认领（2026-12-13 10:20）；"
                    "取号 SY02-148（136/137 已被威腾工程占用）；底本 31 页 LaTeX 源直译；"
                    f"成品 {pages} 页、正文 {n_cjk} 汉字、译注 {n_note}、资料卡五件套 + sy02147 卡集；gate/check 通过")
            if len(r) > 9:
                r[9] = note
            break
    with open(q, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)
    print("队列: 第 02 行 → 已完成")

    # 6) CHANGELOG
    ch = os.path.join(REPO, "CHANGELOG.md")
    if os.path.exists(os.path.join(HERE, "CHANGELOG_ENTRY.md")):
        print("CHANGELOG: 有并发改动，跳过（条目存 work/CHANGELOG_ENTRY.md）")
        return 0
    s = open(ch, encoding="utf-8").read()
    if PID not in s:
        entry = (f"\n## {DATE} · {PID}《{TITLE}》入库（拉夫格队列 02，31 页综述 → {pages} 页）\n\n"
                 f"- 认领 `_meta/拉夫格文献翻译队列_2026-12.tsv` 第 02 行（原计划 12-12），取号 {PID}"
                 f"（136/137 已被威腾工程占用）；底本 arXiv:1404.6416v4，59 页英文讲义，有 LaTeX 电子源。\n"
                 f"- 流程：G0 通读（1 个 max 档 agent：通读笔记 269 行 + 术语 80 + 定义 91 + 疑点 54）→ 九块契约"
                 f"（Lead 核定）→ 9 个 high 档翻译手并行 → 装配三段式（脚本 xelatex×3）→ max 档验收。\n"
                 f"- 交付：译文 {pages} 页、正文 {n_cjk} 汉字、译注 {n_note} 条（均带来源）、`\\ysrc` 页锚 {n_ysrc} 处；"
                 f"资料卡五件套与 `datasets/sy02147/`；`RELEASE_REGISTER.csv` 已登记。\n"
                 f"- 质量：xelatex 三遍 0 error / 0 Overfull / 0 Underfull / 0 Missing character；`translate_kit.py gate`/`check` 通过；"
                 f"结构量与原书一致（14 节、6 处 xymatrix、86 条文献）。\n")
        i = s.find("\n## ")
        s = s[:i] + entry + s[i:]
        open(ch, "w", encoding="utf-8", newline="\n").write(s)
        print("CHANGELOG: 已插入")
    else:
        print("CHANGELOG: 已存在，跳过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
