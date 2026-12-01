#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把工程 glossary.tsv 的中文列同步到 v2 规范（只改中文列，不碰正文/依据/页码）。

用法:
  python tools/term_glossary_sync.py            # dry-run
  python tools/term_glossary_sync.py --write    # 写回，并留 .bak
"""
from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "08_source_code"

# foreign 精确/前缀 -> [(旧, 新)]
RULES: list[tuple[str, list[tuple[str, str]]]] = [
    ("perfectoid", [("完满", "完全胚")]),
    ("sous-perfectoid", [("次完满", "次完全胚")]),
    ("diamond", [("菱形", "钻石")]),
    ("hilbert diamond", [("菱形", "钻石")]),
    ("locally spatial diamond", [("菱形", "钻石")]),
    ("tilt", [("倾斜", "斜置")]),
    ("tilting", [("倾斜", "斜置")]),
    ("adic space", [("adic 空间", "进制空间"), ("解析 adic", "解析进制")]),
    ("analytic adic space", [("adic 空间", "进制空间")]),
    ("affine grassmannian", [("仿射 Grassmann 簇", "仿射 Grassmann 形"), ("仿射 Grassmann 流形", "仿射 Grassmann 形")]),
    ("b_dr-affine grassmannian", [("仿射 Grassmann 簇", "仿射 Grassmann 形"), ("仿射 Grassmann 流形", "仿射 Grassmann 形")]),
    ("loop group", [("圈群", "环路群")]),
    ("positive loop group", [("正圈群", "正环路群")]),
    ("unramified", [("无分歧", "非分歧")]),
    ("parahoric", [("抛孔", "parahoric")]),
    ("unipotent radical", [("单幂根", "幂幺根")]),
    ("p-adic", [("p-进", "p 进")]),
    ("stack", [("栈", "叠")]),
    ("torsor", [("主丛", "torsor"), ("挠子", "torsor"), ("主齐性空间", "torsor")]),
    ("perverse sheaf", [("错致层", "反常层"), ("偏屈层", "反常层")]),
    ("geometric langlands correspondence", [("几何朗兰兹对应", "几何 Langlands 对应"), ("几何Langlands对应", "几何 Langlands 对应")]),
    ("geometric langlands program", [("几何朗兰兹纲领", "几何 Langlands 纲领"), ("几何Langlands纲领", "几何 Langlands 纲领"), ("几何朗兰兹", "几何 Langlands")]),
    ("geometric langlands", [("几何朗兰兹纲领", "几何 Langlands 纲领"), ("几何朗兰兹", "几何 Langlands"), ("几何Langlands", "几何 Langlands")]),
    ("hecke eigensheaf", [("Hecke 本征层", "Hecke 特征层"), ("本征层", "特征层")]),
    ("eigensheaf", [("本征层", "特征层")]),
]


def space_latin_han(s: str) -> str:
    s = re.sub(r"([A-Za-z][A-Za-z0-9_]{1,})([\u4e00-\u9fff])", r"\1 \2", s)
    s = re.sub(r"([\u4e00-\u9fff])([A-Za-z][A-Za-z0-9_]{1,})", r"\1 \2", s)
    return s


def find_cols(header: list[str]) -> tuple[int, int] | None:
    h = [x.strip().lower() for x in header]

    def pick(names: tuple[str, ...]) -> int | None:
        for i, x in enumerate(h):
            if any(n in x for n in names):
                return i
        return None

    fi = pick(("英文", "外文", "原文", "foreign", "english", "term", "en"))
    zi = pick(("中文", "中译", "译名", "chinese", "zh", "译法"))
    if fi is None or zi is None or fi == zi:
        return None
    return fi, zi


def sync_line(line: str, cols: tuple[int, int]) -> tuple[str, list[str]]:
    parts = line.rstrip("\n").split("\t")
    if len(parts) <= max(cols):
        return line, []
    fi, zi = cols
    foreign = parts[fi].strip().lower()
    zh = parts[zi]
    notes: list[str] = []
    # 整格特殊映射（避免「主齐性空间（torsor）」变成「torsor（torsor）」）
    whole = {
        ("torsor", "主齐性空间（torsor）"): "torsor（主齐性空间）",
        ("perverse sheaf", "错致层"): "反常层",
        ("perverse sheaf", "偏屈层"): "反常层",
        ("torsor", "torsor（主齐性空间）"): "torsor（主齐性空间）",
    }.get((foreign, zh.strip()))
    if whole is not None:
        if whole == zh:
            return line, []
        parts[zi] = whole
        return "\t".join(parts) + "\n", [f"{foreign}: {zh} -> {whole}"]
    # 非 p 进义项的排除：diamond operator / 图示，tilting sheaf/module 等
    if "diamond" in foreign and any(x in foreign for x in ("operator", "principle", "graph", "diagram")):
        return line, []
    if "tilting" in foreign and any(x in foreign for x in ("sheaf", "module", "object", "complex", "vector")):
        return line, []
    for key, pairs in RULES:
        if foreign == key or foreign.startswith(key + " ") or foreign.startswith(key + "("):
            new = zh
            for old, rep in pairs:
                if old in new:
                    new = new.replace(old, rep)
            new = space_latin_han(new)
            if new != zh:
                parts[zi] = new
                notes.append(f"{foreign}: {zh} -> {new}")
            break
    return "\t".join(parts) + "\n", notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    total_files = 0
    total_hits = 0
    for p in sorted(SRC.glob("SY02-*/**/glossary.tsv")):
        lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
        if not lines:
            continue
        cols = find_cols(lines[0].split("\t"))
        if cols is None:
            continue
        changed = []
        out = [lines[0]]
        for line in lines[1:]:
            new, notes = sync_line(line, cols)
            out.append(new)
            if notes:
                changed.extend(notes)
        if not changed:
            continue
        total_files += 1
        total_hits += len(changed)
        print(f"## {p.relative_to(ROOT)} ({len(changed)})")
        for x in changed[:8]:
            print("  ", x)
        if args.write:
            bak = p.with_suffix(p.suffix + ".bak")
            if not bak.exists():
                shutil.copy2(p, bak)
            p.write_text("".join(out), encoding="utf-8")
    print(f"\n合计：{total_files} 个术语表，{total_hits} 处；{'已写回' if args.write else 'dry-run'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
