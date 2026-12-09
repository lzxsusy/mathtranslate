#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_reader_card.py — 通读代理产出校验（50 号流程 §3）

用法：
  python 04_playbook/tools/check_reader_card.py <工程根> [--cover]

检查项：
  1) quote-first：读书笔记 / 译手须知 中的结论条目必须带页锚（p.N / （p.N） / \\srcpage{N}）与原文引文（「…」/ "…"）
  2) --cover：结构图.tsv 的节点数、每节点必备字段；并与 chunks 里出现的 定理/猜想/定义 编号做差集（报告缺失）

退出码：0 = 通过；1 = 有不合格项。
"""
import re
import sys
from pathlib import Path

PAGE = re.compile(r"(?:p\.\s*|（p\.\s*|\(p\.\s*|\\srcpage\{)(\d+)")
QUOTE = re.compile(r"[「『“]([^」』”]{4,})[」』”]|\"([^\"]{6,})\"")
NODE_TYPES = {"章", "节", "定理", "猜想", "定义", "命题", "引理", "推论", "例", "注", "附录"}


def bullets(path):
    """返回 [(lineno, text)]，只取 '- ' 开头的条目。"""
    out = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if s.startswith("- ") or s.startswith("* "):
            out.append((i, s))
    return out


def check_notes(root):
    bad = 0
    for name in ("读书笔记.md", "译手须知.md"):
        p = root / "工程文件" / "work" / name
        if not p.exists():
            print(f"[缺] {name}")
            bad += 1
            continue
        bs = bullets(p)
        no_anchor = [(i, s) for i, s in bs if not PAGE.search(s)]
        no_quote = [(i, s) for i, s in bs if not QUOTE.search(s)]
        print(f"[{name}] 条目 {len(bs)} / 有页锚 {len(bs) - len(no_anchor)} / 有引文 {len(bs) - len(no_quote)}")
        for i, s in no_anchor[:8]:
            print(f"   缺页锚 L{i}: {s[:70]}")
        for i, s in no_quote[:8]:
            print(f"   缺引文 L{i}: {s[:70]}")
        if no_anchor or no_quote:
            bad += 1
    return bad


def check_graph(root, cover):
    p = root / "工程文件" / "work" / "结构图.tsv"
    if not p.exists():
        print("[缺] 结构图.tsv")
        return 1
    rows = [l.split("\t") for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    if rows and rows[0][0] == "id":
        rows = rows[1:]
    bad = [r for r in rows if len(r) < 6 or r[1] not in NODE_TYPES or not PAGE.search(r[3])]
    print(f"[结构图] 节点 {len(rows)} / 格式不合格 {len(bad)}")
    for r in bad[:8]:
        print("   不合格:", "\t".join(r)[:80])
    if not cover:
        return 1 if bad else 0
    # 覆盖度：原文源里各类定理环境的数量 vs 结构图对应类型节点数（chunks 已剥编号，故按类型计数）
    ENVS = {
        "theorem": "定理", "thm": "定理", "proposition": "命题", "prop": "命题",
        "lemma": "引理", "corollary": "推论", "definition": "定义",
        "conjecture": "猜想", "conj": "猜想", "expectation": "猜想",
    }
    ids = {r[2].strip() for r in rows if len(r) > 2}
    src = None
    for cand in (root / "原文源", Path("C:/Users/admin/Desktop/数译发布/_bsv_src/src")):
        if cand.exists() and list(cand.glob("*.tex")):
            src = cand
            break
    if not src:
        print("[覆盖] 未找到原文源目录（--src），跳过覆盖度检查")
        return 1 if bad else 0
    pat = re.compile(r"\\begin\{(" + "|".join(ENVS) + r")\}")
    labpat = re.compile(r"\\label\{([^}]*)\}")
    src_count = {}
    seen_sections = set()
    for f in sorted(src.glob("*.tex")):
        txt = f.read_text(encoding="utf-8", errors="ignore")
        labs = set(labpat.findall(txt))
        # 跳过没被 \input 的重复副本（其 label 集合完全落在已扫文件里）
        if labs and labs <= seen_sections:
            print(f"[覆盖] 跳过重复章节文件: {f.name}")
            continue
        seen_sections |= labs
        for m in pat.finditer(txt):
            t = ENVS[m.group(1)]
            src_count[t] = src_count.get(t, 0) + 1
    tsv_count = {}
    for r in rows:
        if len(r) > 1:
            tsv_count[r[1]] = tsv_count.get(r[1], 0) + 1
    bad_types = []
    for t in sorted(src_count):
        a, b = src_count[t], tsv_count.get(t, 0)
        if a != b:
            bad_types.append((t, a, b))
    print(f"[覆盖] 源={src.name} 环境 {sum(src_count.values())} / 结构图 {sum(tsv_count.get(t,0) for t in src_count)}"
          f"；类型不符 {len(bad_types)}")
    for t, a, b in bad_types:
        print(f"   {t}: 源 {a} / 结构图 {b}")
    return 1 if (bad or bad_types) else 0


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    root = Path(args[0])
    bad = check_notes(root) + check_graph(root, "--cover" in sys.argv)
    print("== 结论:", "通过" if bad == 0 else f"不合格 {bad} 项")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
