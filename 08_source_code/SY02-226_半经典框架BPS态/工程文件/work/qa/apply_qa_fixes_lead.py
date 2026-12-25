#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-226 Lead 回改记录：只落实独立语义 QA 的已定位问题，不改公式/标签/结构。

用法：python apply_qa_fixes_lead.py --apply
每个替换都要求当前命中恰好 expected 次；先校验全部，再统一写入。
"""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

QA = Path(__file__).resolve().parent
ROOT = QA.parents[2]
CHUNKS = ROOT / "源码" / "chunks"

# (chunk, 说明, old, new, expected 次数, regex?)
EDITS = [
    ("ch06", "G-01 Abelian/non-Abelian 统一为阿贝尔/非阿贝尔", "非 Abel", "非阿贝尔", 3, False),
    ("ch06", "G-01 剩余 Abel", "Abel", "阿贝尔", 3, False),
    ("ch06", "A-06 degeneracy 在此为多重性", "这种简并？", "这种多重性？", 1, False),
    ("ch03", "A-01 \\textrm{fermi} 与 ch05 同译", r"\textrm{fermi}", r"\textrm{费米项}", 1, False),
    ("ch05", "A-02 电磁电荷格统一", "电荷–磁荷格", "电磁电荷格", 1, False),
    ("ch05", "A-03 transition function 统一为过渡函数", "转移函数", "过渡函数", 1, False),
    ("ch11", "A-03 transition function 统一为过渡函数", "转移函数", "过渡函数", 1, False),
    ("ch03", "A-04 metric 统一为度量", "度规", "度量", 1, False),
    ("ch12", "A-04/G2 metric 统一为度量", "度规", "度量", 7, False),
    ("ch20", "g3 A-04/G2 metric 统一为度量", "度规", "度量", 3, False),
    ("ch20", "g2 A-04 metric 统一为度量", "度规", "度量", 3, False),
    ("ch15", "g3 A-05 明确 A 型电荷指仅一分量", "当只有一个 $A$ 型电荷时", "当 $A$ 型电荷只有一个分量时", 1, False),
    ("ch17", "g3 A-01 补脚注中心语", "然而，这一必须补充如下信息：", "然而，这一表述必须补充如下信息：", 1, False),
    ("ch17", "g3 A-02 去掉多余介词", "约化为对各模零点能之和", "约化为各模零点能之和", 1, False),
    ("ch18", "g3 A-03 理顺小比值展开的语序", r"并预言了在 $\langle \alpha, Y_\infty \rangle^2/ \langle \alpha, X_\infty \rangle^2$ 中修正的形式。", r"并预言了修正按 $\langle \alpha, Y_\infty \rangle^2/ \langle \alpha, X_\infty \rangle^2$ 展开的形式。", 1, False),
    ("ch32", "G-01 motivic 保留拉丁，与 ch01/ch31 一致", "（动机的）", "motivic ", 2, False),
    ("ch37", "G-01 Rather 转折关系", "确切地说，如果我们作出渐近非平凡的规范变换", "不过，如果我们作出渐近非平凡的规范变换", 1, False),
    ("ch46", "G-01 Killing vector 统一为 Killing 向量场", r"Killing 向量(?!场)", "Killing 向量场", 6, True),
    ("ch14", "G-01 相对从句主语是万有覆叠", r"是很有意义的，该因子带有与 $\MM$ 相同的度量 \eqref{metC}。", r"是很有意义的；$\widetilde{\MM}$ 带有与 $\MM$ 相同的度量 \eqref{metC}。", 1, False),
    ("ch14", "G-02 centered 统一为中心化", "被称为中心模空间。", "被称为中心化模空间。", 1, False),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    texts: dict[str, str] = {}
    plan = []
    # 同一文件多次替换：按顺序在内存模拟，校验全部成功后才写入。
    for cid, why, old, new, expected, is_re in EDITS:
        t = texts.get(cid)
        if t is None:
            t = (CHUNKS / f"{cid}.tex").read_text(encoding="utf-8")
        n = len(re.findall(old, t)) if is_re else t.count(old)
        # 同一文件有重复规则（如 ch20 两次），第一次完成后第二次自然命中 0；去重。
        if n == 0 and any(c == cid and o == old for c, _, o, _, _, _ in EDITS[:len(plan)]):
            plan.append((cid, why, old, new, 0, "SKIP_DUPLICATE"))
            continue
        status = "OK" if n == expected else "MISMATCH"
        plan.append((cid, why, old[:55], new[:55], n, status))
        if status == "OK":
            texts[cid] = re.sub(old, new, t) if is_re else t.replace(old, new)
        else:
            texts[cid] = t
    bad = [x for x in plan if x[-1] == "MISMATCH"]
    for x in plan:
        print(x)
    if bad:
        print("ABORT：存在不匹配，未写任何文件")
        sys.exit(1)
    if args.apply:
        for cid, t in texts.items():
            (CHUNKS / f"{cid}.tex").write_text(t, encoding="utf-8", newline="")
        print("APPLIED", len(texts), "files")
    else:
        print("DRY OK")


if __name__ == "__main__":
    main()
