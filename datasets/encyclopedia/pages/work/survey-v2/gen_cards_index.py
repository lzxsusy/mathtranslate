# -*- coding: utf-8 -*-
"""gen_cards_index.py — regenerate _cards_index.md from card JSON with LaTeX preserved.

用法（cwd = survey-v2）：
    python gen_cards_index.py

输出：_cards_index.md，格式
    - {{card:ID}} — 标题 — 摘要
供 gen_appendix_d.py 取标题/摘要。
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]

DATASETS = [
    ("benzvi_glc", "BZ26 资料卡（Ben-Zvi 2026 综述）"),
    ("glc", "陈麟《几何 Langlands 理论导论》资料卡"),
    ("glc1", "GLC I 资料卡（Gaitsgory–Raskin）"),
    ("kw06", "Kapustin–Witten 资料卡"),
    ("raskin_glc", "Raskin 射影曲线讲义资料卡"),
    ("sy0246", "Laumon Bourbaki 906 资料卡"),
]

TRACK_NAMES = {
    "benzvi_glc": {
        "O": "总览与背景",
        "A": "谱定理与 Fourier–Mellin",
        "B": "Bun_G、Hecke 与几何 Satake",
        "C": "谱侧、Hitchin 与谱作用",
        "D": "因子化、相对 Langlands 与证明架构",
        "E": "分歧、局部、函数域与物理",
    },
    "glc": {
        "O": "总览",
        "A": "Hecke 特征层与几何类域论",
        "B": "Whittaker 与 Laumon",
        "C": "Fourier 变换与洁净性",
        "D": "因子化与 Aut_E",
        "E": "消失猜想、范畴猜想与 Shv_Nilp",
        "F": "谱分解与 LocSys^restr",
        "G": "保守性、Hitchin 量子化与 FLE",
        "H": "整体猜想的证明",
    },
    "glc1": {
        "A": "函子的构造",
        "B": "Betti 与 de Rham 版本",
        "C": "谱作用",
        "D": "Whittaker 与 Hecke 特征层",
        "E": "唯一性与等价",
        "F": "边界与后续",
    },
    "kw06": {
        "O": "总览",
        "A": "N=4 超对称 Yang–Mills 与 S-对偶",
        "B": "拓扑扭化与四维 TQFT",
        "C": "紧化与 Hitchin 模空间",
        "D": "二维 TQFT 与镜像对称",
        "E": "线算子、本征膜与 't Hooft 算子",
        "F": "磁单极子、Hecke 修改与 A-膜",
        "G": "通量、对偶与更一般的边界条件",
    },
    "raskin_glc": {
        "A": "整体几何 Langlands",
        "B": "局部几何 Langlands",
        "C": "证明工具",
        "D": "应用与背景",
    },
    "sy0246": {},
}


def clean_latex(s: str) -> str:
    s = s.replace("\r", " ").replace("\n", " ")
    s = s.replace("\\[", "$$").replace("\\]", "$$")
    s = s.replace("\\(", "$").replace("\\)", "$")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def main() -> int:
    out: list[str] = []
    out.append("# 资料卡索引（自动生成）\n")
    out.append(
        "本文件由 `gen_cards_index.py` 从各卡集 JSON 的 `title`/`summary` 字段生成；"
        "LaTeX 已转换为 `$…$` 形式保存，供 `gen_appendix_d.py` 与人工核对使用。\n"
    )
    total = 0
    for ds, label in DATASETS:
        root = REPO / "datasets" / ds / "cards"
        if not root.exists():
            out.append(f"\n## {label}（目录缺失：`datasets/{ds}/cards`）\n")
            continue
        cards = []
        for p in sorted(root.rglob("*.json")):
            try:
                d = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                continue
            if not isinstance(d, dict):
                continue
            cid, title = d.get("id"), d.get("title")
            if not cid or not title:
                continue
            cards.append((str(d.get("track") or ""), cid, title, d.get("summary") or ""))
        if not cards:
            out.append(f"\n## {label}（无卡片）\n")
            continue
        out.append(f"\n## {label}（{len(cards)} 张）\n")
        tracks: dict[str, list] = {}
        for tr, cid, title, summ in cards:
            tracks.setdefault(tr, []).append((cid, title, summ))
        names = TRACK_NAMES.get(ds, {})
        for tr in sorted(tracks):
            lst = sorted(tracks[tr])
            head = f"### 轨道 {tr}" if tr else "### 未分轨道"
            if names.get(tr):
                head += f" — {names[tr]}"
            head += f"（{len(lst)} 张）\n"
            out.append(head)
            for cid, title, summ in lst:
                summary = clean_latex(summ)
                out.append(f"- {{{{card:{cid}}}}} — {clean_latex(title)} — {summary}\n")
        total += len(cards)
    out.append(f"\n---\n\n合计：{total} 张卡。\n")
    path = HERE / "_cards_index.md"
    path.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {path} : {total} cards")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
