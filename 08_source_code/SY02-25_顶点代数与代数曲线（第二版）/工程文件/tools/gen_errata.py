# -*- coding: utf-8 -*-
"""把各块 block-reports/<block>-formula-fixes.tsv 汇总成 工程文件/勘误表.md。

两种表头并存：
  A: 原书页 位置 原文 应为 依据 处理
  B: 原书页 PDF页 位置 原文照排 问题 处理
统一成四列：原书页 / 位置 / 原文与问题 / 判据与处理。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REP = os.path.join(ROOT, "block-reports")
OUT = os.path.join(ROOT, "勘误表.md")

ORDER = (["intro_a", "intro_b", "ch01"] +
         ["ch%02d%s" % (n, s) for n in range(2, 21) for s in ("a", "b")] +
         ["appendix"])


def cells(line):
    return [c.strip() for c in line.rstrip("\n").split("\t")]


def read_block(block):
    p = os.path.join(REP, "%s-formula-fixes.tsv" % block)
    if not os.path.exists(p):
        return []
    rows = []
    for line in io.open(p, encoding="utf-8"):
        if not line.strip():
            continue
        c = cells(line)
        if c[0] in ("序号", "原书页"):
            continue
        if c[0] == "原书页":
            continue
        if len(c) >= 7 and re.fullmatch(r"\d+", c[0]):      # 带序号 + PDF 页
            page, pos, orig, prob, deal = c[1], c[3], c[4], c[5], c[6]
        elif len(c) >= 6:                                    # 原书页 位置 原文 应为 依据 处理
            page, pos, orig, prob, deal = c[0], c[1], c[2] + " → " + c[3], c[4], c[5]
        elif len(c) == 5:                                    # 原书页 PDF页 位置 原文 问题 处理（少一列）
            page, pos, orig, prob, deal = c[0], c[2], c[3], c[4], ""
        else:
            page, pos, orig, prob, deal = c[0], "", " ".join(c[1:]), "", ""
        rows.append((page, pos, orig, prob, deal))
    return rows


def main():
    stats = {}
    parts = []
    total = 0
    for block in ORDER:
        rows = read_block(block)
        if not rows:
            continue
        stats[block] = len(rows)
        total += len(rows)
        parts.append("### %s（%d 条）\n" % (block, len(rows)))
        for i, (page, pos, orig, prob, deal) in enumerate(rows, 1):
            page = re.sub(r"^pp?\.\s*", "", page).strip()
            parts.append("%d. **p.%s** %s——原文：%s；判据：%s；处理：%s\n"
                         % (i, page, pos, orig, prob, deal))

    head = """# 勘误表

本表登记底本（Frenkel–Ben-Zvi, *Vertex Algebras and Algebraic Curves*, 2nd ed.,
AMS Colloquium Publications 61, 2004）在翻译过程中发现的印刷错误、记号不一致与
排印瑕疵。**正文一律照排原文**，另以【原文如此】脚注或【译注】说明读法；
只有确属译者笔误的才改正文。

- 页码口径：表中「原书页」为底本印刷页码；PDF 页序 = 原书页 + 12。
- 判据：以底本页面图（文字层会丢上下标，不能作准）与书内前后文互证为准。
- 逐块的完整技术细节（含局部裁图放大倍数）见 `block-reports/<块>-formula-fixes.tsv`。

## 统计

| 块 | 条数 |
| --- | --- |
"""
    for k, v in stats.items():
        head += "| %s | %d |\n" % (k, v)
    head += "| **合计** | **%d** |\n\n" % total

    io.open(OUT, "w", encoding="utf-8").write(head + "\n".join(parts) + "\n")
    print("写出 %s：%d 条，%d 块" % (OUT, total, len(stats)))


if __name__ == "__main__":
    main()
