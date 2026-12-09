#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""按页抽检译文与底本的对照片段，产出人可读的抽样报告。

目的：给「降本增效」配一条不可作弊的质量刻度。任何提速方案（换流程、换模型、减轮次）
都必须先在同一批抽样页上不比基线差，才可以推广。

做法：
  1. 从 源码/chunks/*.tex 里解析 `\srcpage{N}` 锚点，把译文切成「每个底本页一段」；
  2. 用底本 PDF 抽出同一页的原文文本；
  3. 按 --pages 张抽样（确定性 seed），输出 work/抽样对照.md：
     每页一个块，左原文、右译文，附机器可比的三项计数（公式编号/定理类环境/脚注）。

不做的事：不判断译得对不对（那是人/模型的活），只保证「同页、可读、可复算」。

用法：
    python tools/fidelity_sample.py <工程根> --pdf <底本.pdf> [--pages 8] [--seed 7] [--out ...]
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import random
import re
import sys

ZH_HAN = re.compile(r"[\u4e00-\u9fff]")


def strip_tex(s: str) -> str:
    s = re.sub(r"(?m)(?<!\\)%.*$", "", s)
    s = re.sub(r"\\(srcpage|label|index|footnote)\{[^}]*\}", "", s)
    s = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", "", s)
    s = re.sub(r"\\term\{([^}]*)\}\{[^}]*\}", r"\1", s)
    s = re.sub(r"\\(zhnote|transnote|tutornote)\{([^}]*)\}", r"【译注】\2", s)
    # 交叉引用：保留目标名，提示这是「编号」
    s = re.sub(r"\\(ref|cref|Cref|eqref|autoref|vpageref)\{([^}]*)\}", r"⟨\2⟩", s)
    s = s.replace(r"\S", "§")
    # 未知宏：短命令（≤2 字母，多为 \F \G \X 这类记号宏）保留名字；其余删除
    def _cmd(m: re.Match) -> str:
        name = m.group(1)
        return name if len(name) <= 2 else ""
    s = re.sub(r"\\([a-zA-Z@]+)\*?(?:\[[^\]]*\])?", _cmd, s)
    s = s.replace("{", "").replace("}", "").replace("~", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def parse_chunks(root: str) -> dict[int, list[str]]:
    """返回 {底本页号: [该页的译文片段, ...]}（按块内出现顺序）。"""
    pages: dict[int, list[str]] = {}
    files = sorted(glob.glob(os.path.join(root, "源码", "chunks", "*.tex")))
    if not files:
        files = sorted(glob.glob(os.path.join(root, "src", "chunks", "*.tex")))
    for f in files:
        text = open(f, encoding="utf-8").read()
        parts = re.split(r"\\srcpage\{(\d+)\}", text)
        cur: int | None = None
        for i, piece in enumerate(parts):
            if i % 2 == 1:
                cur = int(piece)
                continue
            if cur is None:
                continue
            clean = strip_tex(piece)
            if clean:
                pages.setdefault(cur, []).append(clean)
    return pages


def pdf_pages(pdf: str) -> list[str]:
    try:
        import fitz  # PyMuPDF
    except Exception:
        from pdfminer.high_level import extract_text  # type: ignore
        return [extract_text(pdf)]
    doc = fitz.open(pdf)
    return [p.get_text() for p in doc]


def counts(s: str) -> dict[str, int]:
    return {
        "汉字": len(ZH_HAN.findall(s)),
        "编号公式": len(re.findall(r"\$\$?.{0,200}?\(\d+\.\d+\)", s)) + len(re.findall(r"\\begin\{equation\}", s)),
        "定理类": len(re.findall(r"(定理|引理|命题|推论|猜想|定义|注|例)\s*\d", s)),
        "脚注": len(re.findall(r"\\footnote|①|②|③", s)),
    }


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--pages", type=int, default=8)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--min-chars", type=int, default=120)
    ap.add_argument("--out")
    a = ap.parse_args(argv)

    tr = parse_chunks(a.root)
    if not tr:
        print("没有找到 源码/chunks/*.tex 中的 \\srcpage 锚点", file=sys.stderr)
        return 2
    candidates = [p for p, segs in tr.items() if sum(len(x) for x in segs) >= a.min_chars]
    random.Random(a.seed).shuffle(candidates)
    picked = sorted(candidates[: a.pages])
    if not picked:
        print("没有满足 --min-chars 的页", file=sys.stderr)
        return 2

    orig = pdf_pages(a.pdf)
    out = a.out or os.path.join(a.root, "工程文件", "work", "抽样对照.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    lines = [
        "# 抽样对照（机器生成，勿手改）",
        "",
        f"- 底本：`{os.path.basename(a.pdf)}`",
        f"- 工程：`{os.path.basename(os.path.normpath(a.root))}`",
        f"- 抽样：{len(picked)} 页，seed={a.seed}，页号：{picked}",
        "",
        "> 判读方式：逐段看「原文说什么 / 译文是否说了同一件事」，公式、假设、限定条件一律算正文。",
        "> 本表只做并排，不做判定；判定写进 `勘误表.tsv`。",
        "",
    ]
    stats = []
    for p in picked:
        o = orig[p - 1] if 0 < p <= len(orig) else ""
        t = "\n\n".join(tr[p])
        oc, tc = counts(o), counts(t)
        stats.append({"page": p, "orig": oc, "trans": tc})
        lines += [f"## 底本 p.{p}", "", "### 原文", "```text", o.strip()[:6000], "```", "", "### 译文", "", t[:6000], ""]
        lines += [
            f"机器计数：原文 {oc} ｜ 译文 {tc}",
            "",
            "---",
            "",
        ]
    lines += ["## 汇总", "", "```json", json.dumps(stats, ensure_ascii=False, indent=1), "```", ""]
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"[ok] {out}  抽样 {len(picked)} 页: {picked}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
