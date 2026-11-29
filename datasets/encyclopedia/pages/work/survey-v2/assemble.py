#!/usr/bin/env python3
"""assemble.py — 把 survey-v2 各节装配成百科 topic 页面（staging）。

用法：
    python assemble.py            # 生成 _assembled.md（不碰正式页）
    python assemble.py --check    # 只做一致性统计，不写文件
    python assemble.py --write    # 写入正式页 datasets/encyclopedia/pages/geometric-langlands.md

装配项：s0-guide.md → s1-rosetta.md → s2-statement.md → s3-proof.md →
        s4-physics.md → s5-outlook.md → appendix-a-chronology.md →
        appendix-b-terms.md → appendix-c-literature.md →
        appendix-d-cards.md → appendix-e-proof-map.md → appendix-f-audit.md

front matter 的 compiled_from 由正文实际出现的 {{card:ID}} 生成，
hash = sha256(卡 JSON 文件) 前 16 位；与 check_survey.py 的算法一致。
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]  # .../gitee_shuyi  (work/survey-v2 -> pages/work/survey-v2)

SECTIONS = [
    "s0-guide.md",
    "s1-rosetta.md",
    "s2-statement.md",
    "s3-proof.md",
    "s4-physics.md",
    "s5-outlook.md",
    "appendix-a-chronology.md",
    "appendix-b-terms.md",
    "appendix-c-literature.md",
    "appendix-d-cards.md",
    "appendix-e-proof-map.md",
    "appendix-f-audit.md",
]

CARD_RE = re.compile(r"\{\{card:([^}]+)\}\}")
CITE_RE = re.compile(r"〔[^〕]+〕")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

TITLE = "几何 Langlands 纲领：综述与导航"
NOTE = (
    "本页是 v2.0.7 长篇综述与导航（2026-11-29 根据盲审清单 B 逐条核原文后的勘误版：按 de Rham/Betti 分开自守范畴、修正 GL₁ 维数与「单值/纤维求值」术语、把 Hitchin 纤维化放回 Higgs 侧、补 SU(2)↔SO(3) 与粗 Langlands 函子的伴随关系；全部改动列在附录 F「勘误与正负对照」；状态 reviewed）。v2.0.5 已含 Ben-Zvi 综述的三幅艺术插图（绘者 Elliot Kienzle，画廊 https://chessapig.github.io/art/langlands）：§1.3 Mellin 变换、§2.2 Bun_G 的尖点分层、§2.4 Hitchin 纤维化与整体幂零锥；图注均标 BZ26 图号、版权与撤下声明；v2.0.7 将绘者 Elliot Kienzle 的官方图说（Mellin 谱分解、Bun_G 分层、Hitchin 纤维化与 Whittaker 层「白色麦田」）译入图注并给出画廊锚点。叙事底本：D. Ben-Zvi, "
    "*What is the Geometric Langlands Correspondence about?*"
    "（AMS Current Events Bulletin / arXiv:2605.23167v1，2026）；"
    "证明底本：P. Scholze, *Geometric Langlands*（Séminaire Bourbaki n°1252，2026）中译；"
    "技术底本：陈麟《几何 Langlands 理论导论》中译、Laumon 2002 Bourbaki 906 中译；"
    "物理侧底本：Kapustin–Witten 2006 中译、Witten 2008 中译、Frenkel 2009 Bourbaki 中译。"
    "概念旁的资料卡宏（card 宏，ID 见附录 D）指向资料卡，〔…〕标记指向仓库内文献页，简称与页码基准见 §0.5 与附录 C。"
)


def card_index() -> dict[str, Path]:
    idx: dict[str, Path] = {}
    for f in (REPO / "datasets").glob("*/cards/**/*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        cid = d.get("id")
        if cid:
            idx[cid] = f
    return idx


def load_sections(missing: list[str]) -> list[str]:
    out: list[str] = []
    for name in SECTIONS:
        p = HERE / name
        if not p.exists():
            missing.append(name)
            continue
        text = p.read_text(encoding="utf-8").strip()
        # 去掉可能误带的 YAML front matter
        if text.startswith("---"):
            end = text.find("\n---", 3)
            if end > 0:
                text = text[end + 4 :].strip()
        out.append(text)
    return out


def build_front_matter(cards: dict[str, Path], used: list[str]) -> str:
    lines = [
        "---",
        "id: page/geometric-langlands",
        f"title: {TITLE}",
        "aliases:",
        "  - 几何 Langlands 纲领",
        "  - 几何 Langlands 对应",
        "  - geometric Langlands correspondence",
        "  - geometric Langlands program",
        "  - 几何朗兰兹纲领",
        "kind: topic",
        "status: reviewed",
        "version: 2.0.7",
        "reviewed_by:",
        "  - lead",
        "reviewed_on: 2026-11-29",
        "related:",
        "  - page/kapustin-witten",
        "  - page/langlands-program",
        "entries:",
        "  - geometry/geometric-langlands",
        "  - geometry/bun-n",
        "  - geometry/local-system",
        "  - geometry/hecke-eigensheaf",
        "  - geometry/hecke-correspondence",
        "  - geometry/perverse-sheaf",
        "  - geometry/verdier-duality",
        "  - geometry/geometric-satake",
        "  - geometry/geometric-class-field-theory",
        "  - geometry/picard-variety",
        "  - geometry/abel-jacobi",
        "  - geometry/affine-grassmannian",
        "  - algebra/langlands-correspondence",
        "  - algebra/hecke-operator",
        "parents:",
        "  - page/langlands-program",
        "order: 20",
        f"note: {NOTE}",
        "compiled_from:",
    ]
    for cid in used:
        p = cards.get(cid)
        if p is None:
            lines.append(f"  - id: {cid}")
            lines.append("    hash: MISSING")
            continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        lines.append(f"  - id: {cid}")
        lines.append(f"    hash: {h}")
    lines.append("---")
    return "\n".join(lines)


def main() -> int:
    check_only = "--check" in sys.argv
    write_page = "--write" in sys.argv

    missing: list[str] = []
    sections = load_sections(missing)
    body = "\n\n".join(sections) + "\n"

    used: list[str] = []
    seen: set[str] = set()
    for m in CARD_RE.finditer(body):
        cid = m.group(1).strip()
        if cid not in seen:
            seen.add(cid)
            used.append(cid)

    cards = card_index()
    unknown = [c for c in used if c not in cards]

    fm = build_front_matter(cards, used)
    page = fm + "\n\n" + body

    cjk = len(CJK_RE.findall(body))
    cites = len(CITE_RE.findall(body))
    print(f"sections: {len(sections)}/{len(SECTIONS)}" + (f"  MISSING: {', '.join(missing)}" if missing else ""))
    print(f"chars(no fm): {len(body)}  CJK: {cjk}  citations 〔…〕: {cites}")
    print(f"cards: {len(used)} unique / {len(CARD_RE.findall(body))} refs; unknown {len(unknown)}")
    if unknown:
        print("  UNKNOWN CARDS:")
        for c in unknown:
            print(f"    {c}")

    if check_only:
        return 0 if not missing and not unknown else 1

    out = HERE / "_assembled.md"
    out.write_text(page, encoding="utf-8")
    print(f"wrote {out}")

    if write_page:
        target = REPO / "datasets/encyclopedia/pages/geometric-langlands.md"
        target.write_text(page, encoding="utf-8")
        print(f"wrote {target}")

    return 0 if not missing and not unknown else 1


if __name__ == "__main__":
    sys.exit(main())
