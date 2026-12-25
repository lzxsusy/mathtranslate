#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 mech_check 的公式多重集差异分为“仅自然语言文本宏不同”与“疑似数学骨架不同”。

只读 chunks/excerpts，写 work/qa/math_diff_classification.md。不是语义审校的替代。
"""
from __future__ import annotations
import re
import sys
from collections import Counter
from pathlib import Path

QA = Path(__file__).resolve().parent
WORK = QA.parent
ROOT = WORK.parents[1]
sys.path.insert(0, str(QA))
import mech_check as mc  # noqa: E402

TEXT_MACROS = {
    "text", "textrm", "mbox", "textnormal", "textbf", "textit", "textup",
    "textmd", "textsl", "textsc", "emph", "hbox", "hbox",
}


def blank_text_macros(s: str) -> str:
    """Replace every TeX text-macro argument with a canonical placeholder."""
    out = []
    i = 0
    n = len(s)
    while i < n:
        if s[i] != "\\":
            out.append(s[i])
            i += 1
            continue
        m = re.match(r"\\([A-Za-z]+)", s[i:])
        if not m or m.group(1) not in TEXT_MACROS:
            out.append(s[i])
            i += 1
            continue
        j = i + 1 + len(m.group(1))
        while j < n and s[j].isspace():
            j += 1
        if j >= n or s[j] != "{":
            out.append(s[i])
            i += 1
            continue
        depth = 0
        k = j
        while k < n:
            if s[k] == "\\":
                k += 2
                continue
            if s[k] == "{":
                depth += 1
            elif s[k] == "}":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        if depth != 0:
            raise ValueError("unbalanced text macro in: " + s[max(0, i-40):i+100])
        out.append("\\TEXT{}")
        i = k + 1
    return re.sub(r"\s+", " ", "".join(out)).strip()


def main() -> None:
    report = ["# 公式差异机器分类（辅助人工复核）", "",
              "规则：将 `\\text`, `\\textrm`, `\\mbox` 等自然语言文本宏的参数统一替换为 `\\TEXT{}`，压缩空白后比较公式骨架。",
              "“骨架一致”只说明差异局限于文本宏；文本含义、术语与公式其他部分仍由独立 QA 审校。", ""]
    total_bad = 0
    for c in mc.PLAN:
        cid = c["id"]
        src_path = WORK / "excerpts" / f"{cid}.tex"
        out_path = ROOT / "源码" / "chunks" / f"{cid}.tex"
        if not out_path.exists():
            continue
        src = mc.strip_comments(src_path.read_text(encoding="utf-8", errors="replace"))
        tgt = mc.strip_comments(out_path.read_text(encoding="utf-8", errors="replace"))
        ds1, in1, _ = mc.extract_math(src)
        ds2, in2, _ = mc.extract_math(tgt)
        bad = []
        good = 0
        loose_good = 0
        for kind, a, b in [("display", ds1, ds2), ("inline", in1, in2)]:
            na = Counter(blank_text_macros(x) for x in a)
            nb = Counter(blank_text_macros(x) for x in b)
            if na != nb:
                # 中文常在原公式的文本宏两侧另加“当/时”等说明，使一处 \mbox{when $x>0$}
                # 变成 \mbox{当 $x>0$ 时}。去掉全部自然语言占位后若剩余数学 token 完全一致，
                # 则只是文本宏包裹/切分差异，不列为疑似数学差异。
                def loose(x: str) -> str:
                    y = re.sub(r"\s+", " ", x.replace("\\TEXT{}", "")).strip()
                    # 去掉自然语言占位后可能残留其边界空格（如 `0 ~,`），只归一空白，不动符号。
                    return re.sub(r"\s+([~,.;:])", r"\1", y)
                la = Counter(loose(x) for x in na.elements())
                lb = Counter(loose(x) for x in nb.elements())
                if la == lb:
                    loose_good += sum((Counter(na) | Counter(nb)).values())
                else:
                    for x in list((la - lb).elements()):
                        bad.append((kind + " 源数学骨架缺于译", x))
                    for x in list((lb - la).elements()):
                        bad.append((kind + " 译数学骨架多于此", x))
            good += sum((Counter(a) & Counter(b)).values())
        if bad:
            total_bad += len(bad)
            report += [f"## {cid}（疑似非文本差异 {len(bad)}）", ""]
            report += [f"- {label}: `{x[:700]}`" for label, x in bad]
            report.append("")
        elif good or loose_good:
            notes = []
            if good:
                notes.append(f"文本宏外骨架一致（含文本宏内容置换的交叉计数 {good}）")
            if loose_good:
                notes.append(f"仅文本宏切分/包裹不同、去掉文本宏后数学 token 一致（{loose_good} 组）")
            report += [f"## {cid}", "- " + "；".join(notes) + "。", ""]
    report += ["", f"**疑似非文本差异合计：{total_bad}**", ""]
    (QA / "math_diff_classification.md").write_text("\n".join(report), encoding="utf-8")
    print("SUSPECTED_NON_TEXT_DIFFS", total_bad)


if __name__ == "__main__":
    main()
