#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""finalize_meta.py — SY02-150 交付收尾（幂等）"""
import csv, hashlib, io, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
REPO = os.path.dirname(os.path.dirname(ROOT))
PID = "SY02-150"
TITLE = "约化群的受限 chtoucas 与局部 Langlands 参数化"
DIRNAME = "SY02-150_约化群的受限chtoucas与局部Langlands参数化"
PDF_NAME = f"{PID}_{TITLE}.pdf"
DATE = "2026-12-13"
src_pdf = os.path.join(ROOT, "源码", "main.pdf")
dst_pdf = os.path.join(ROOT, "成品", PDF_NAME)

def cjk(s): return len(re.findall(r"[\u4e00-\u9fff]", s))

def main():
    data = open(src_pdf, "rb").read()
    os.makedirs(os.path.dirname(dst_pdf), exist_ok=True)
    if (not os.path.exists(dst_pdf)) or open(dst_pdf, "rb").read() != data:
        shutil.copy(src_pdf, dst_pdf)
    import pymupdf
    pages = pymupdf.open(dst_pdf).page_count
    sha = hashlib.sha256(data).hexdigest()
    tr = "\n".join(open(os.path.join(ROOT, "源码", "chunks", f), encoding="utf-8").read()
                   for f in sorted(os.listdir(os.path.join(ROOT, "源码", "chunks"))) if f.endswith(".tex"))
    fr = open(os.path.join(ROOT, "源码", "front", "引言.tex"), encoding="utf-8").read()
    n_cjk = cjk(tr) + cjk(fr)
    n_note = tr.count("\\zhnote") + fr.count("\\zhnote")
    n_ysrc = tr.count("\\ysrc") + fr.count("\\ysrc")
    print(f"成品 {pages} 页 / {n_cjk} 汉字 / {len(data)} 字节 / sha {sha[:16]}")

    meta = os.path.join(REPO, "03_translations_meta", PID)
    os.makedirs(meta, exist_ok=True)
    open(os.path.join(meta, "投稿信息.md"), "w", encoding="utf-8", newline="\n").write(f"""# {PID} {TITLE}

- 原文：*Chtoucas restreints pour les groupes réductifs et paramétrisation de Langlands locale*
- 原作者：Alain Genestier（Institut Elie Cartan, Université de Lorraine）、Vincent Lafforgue（CNRS et Institut de Mathématiques de Jussieu）；文前题献「谨以此文纪念 Gérard Laumon」
- 底本：arXiv `1709.00978`（https://arxiv.org/abs/1709.00978），47 页**法文**；arXiv LaTeX 电子源（tar 包内 `cht-restreints-coho7.tex`，UTF-8）直译
- 主题：math.AG / math.NT —— 局部 Langlands 参数化：受限 chtoucas、邻近闭链、Drinfeld 引理局部变体、γ-因子
- 队列：`_meta/拉夫格文献翻译队列_2026-12.tsv` 第 05 行（计划日 2026-12-16，实际 2026-12-13 14:05 认领）
- 成品：`成品/{PDF_NAME}`，**{pages} 页**，{len(data):,} 字节，sha256 前 16 位 `{sha[:16]}`
- 源码：`源码/main.tex` + `源码/prefix.tex` + `源码/chunks/ch01–ch13.tex` + `源码/front/引言.tex` + `源码/front/导读.tex` + `源码/refs.tex`；amsart + ctex（`fontset=windows`）+ `[all]{{xy}}`
- 资产：正文 {n_cjk:,} 汉字（13 块 + 引言）；译注 {n_note} 条（均带来源）；`\\ysrc` 页锚 {n_ysrc} 处；术语 107 条、定义/疑点见 work/；资料卡五件套 + `datasets/sy02150/` JSON 卡
- 方法：**法文直译中文**；13 块两波并行（每块一契约、一自检、一交接卡），Lead 负责分块表/术语/契约/导读/验收
- 质检：xelatex 三遍 **0 error / 0 Overfull / 0 Underfull / 0 Missing character / 0 undefined**；`translate_kit.py gate` 通过；结构：9 节 / 3 小节 / 17 xymatrix / 55 文献，与原书一致（1 条原文注释掉的 rem、3 处无编号 display 折算不计）
- 版权：译文是演绎作品，底本权利归原作者；译文按 CC BY-NC-SA 4.0 方式提供，要求即撤下；译者署名「数译（机辅助人校准）」
- 日期：{DATE}
""")

    reg = os.path.join(REPO, "RELEASE_REGISTER.csv")
    raw = open(reg, encoding="utf-8-sig", newline="").read()
    if f"\n{PID}," not in raw and not raw.startswith(f"{PID},"):
        row = [PID, TITLE, f"08_source_code/{DIRNAME}", "arXiv 预印本",
               "Alain Genestier, Vincent Lafforgue, Chtoucas restreints pour les groupes réductifs et paramétrisation de Langlands locale, arXiv:1709.00978（47 页，法文）",
               "演绎作品；底本权利归原作者", "低", "L2 公开·受限（可撤下）", "随仓公开", "是", "",
               "L4 禁入", "auto", "合规", DATE,
               f"译文 {pages} 页；正文 {n_cjk} 汉字（13 块+引言）；术语 107 条、译注 {n_note} 条；法文直译；ctex fontset=windows；xelatex 0 error/0 Overfull/0 Underfull/0 Missing character；gate 通过；资料卡五件套 + datasets/sy02150"]
        with open(reg, "a", encoding="utf-8", newline="") as f:
            csv.writer(f).writerow(row)
        print("register: appended")
    else:
        print("register: exists")

    q = os.path.join(REPO, "_meta", "拉夫格文献翻译队列_2026-12.tsv")
    rows = [l.split("\t") for l in open(q, encoding="utf-8-sig").read().split("\n") if l.strip()]
    for r in rows:
        if r and r[0] == "05":
            r[6] = "已完成"; r[7] = "2026-12-13 14:05"; r[8] = "2026-12-13 15:35"
            r[9] = (r[9].split('；lead 认领')[0] +
                    f"；lead 认领（2026-12-13 14:05），取号 SY02-150；法文底本直译；成品 {pages} 页、正文 {n_cjk} 汉字、译注 {n_note}、资料卡五件套 + sy02150 卡集；gate 通过")
            break
    open(q, "w", encoding="utf-8-sig", newline="").write("\n".join("\t".join(r) for r in rows)+"\n")
    print("queue: row 05 done")
    return 0

if __name__ == "__main__":
    sys.exit(main())
