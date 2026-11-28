#!/usr/bin/env python3
"""gen_appendix_d.py — 由正文实际引用的 {{card:ID}} 生成附录 D 索引。

用法：python gen_appendix_d.py
读取：s0-guide.md, s1-rosetta.md, s2-statement.md, s3-proof.md,
      s4-physics.md, s5-outlook.md；以及 _cards_index.md（取标题与摘要）。
写出：appendix-d-cards.md
"""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECTIONS = [
    "s0-guide.md",
    "s1-rosetta.md",
    "s2-statement.md",
    "s3-proof.md",
    "s4-physics.md",
    "s5-outlook.md",
]
CARD_RE = re.compile(r"\{\{card:([^}]+)\}\}")
IDX_RE = re.compile(r"^-\s+\{\{card:([^}]+)\}\}\s+—\s+(.*?)\s+—\s+(.*)$")


def main() -> int:
    used: list[str] = []
    seen: set[str] = set()
    for name in SECTIONS:
        p = HERE / name
        if not p.exists():
            continue
        for m in CARD_RE.finditer(p.read_text(encoding="utf-8")):
            cid = m.group(1).strip()
            if cid not in seen:
                seen.add(cid)
                used.append(cid)

    meta: dict[str, tuple[str, str]] = {}
    idx = HERE / "_cards_index.md"
    if idx.exists():
        for line in idx.read_text(encoding="utf-8").splitlines():
            m = IDX_RE.match(line.strip())
            if m:
                meta[m.group(1)] = (m.group(2), m.group(3))

    lines = [
        "## 附录 D　资料卡索引",
        "",
        f"本页正文共引用 **{len(used)}** 张资料卡，按首次出现排序。卡片文件分布在 `datasets/benzvi_glc/`、`datasets/glc/`、`datasets/glc1/`、`datasets/kw06/`、`datasets/raskin_glc/` 之下；`{{card:…}}` 宏就是指向它们的链接。",
        "",
    ]
    for cid in used:
        title, summary = meta.get(cid, ("（标题缺失）", "（摘要缺失）"))
        lines.append(f"- {{{{card:{cid}}}}} — **{title}** — {summary}")

    lines += [
        "",
        "**怎么用这张表。** 每张卡是对应文献某一节的中文重写（`rights: rewritten`），带原文页码与 `[[条目]]` 互链；它不是本页的替代品，而是「想深挖某一句」时的入口。若本页与卡片冲突，以原始文献（附录 C 的 BZ26/SCH26/CL23 页码）为准，并回报勘误。",
        "",
    ]
    out = HERE / "appendix-d-cards.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"cards used: {len(used)}; wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
