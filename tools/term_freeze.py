#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""冻结术语门禁：正文出现冻结表的「弃用」译名即失败。

用法：
  python tools/term_freeze.py --check <project_dir>
  python tools/term_freeze.py --check-all
  python tools/term_freeze.py --list

冻结表：01_corpus_zh/数语规范/_清洁/冻结术语.tsv
  列：英文 / 采用 / 弃用 / 生效日 / 范围 / 说明
  新裁定 → 追加一行 → 所有工程的 `translate_kit.py gate` 立即开始拦截。

设计取舍：
  - 只拦「冻结表」里的弃用项，不拦 `裁定表.tsv` 的全部历史弃用词——
    后者是裁决记录，未迁移的旧工程会大面积误报；
  - 扫描 *.tex（跳过 .bak）；.md/.tsv 不扫，避免说明性文字误伤；
  - 一个文件里同一弃用词出现多次，逐行报。

退出码：0 通过；1 有违规；2 表缺失。
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FREEZE = ROOT / "01_corpus_zh" / "数语规范" / "_清洁" / "冻结术语.tsv"

try:  # Windows 控制台默认 GBK，中文会乱码
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def load() -> list[dict[str, str]]:
    """读冻结表；返回 [{en, adopted, deprecated, scope, note}]。"""
    if not FREEZE.exists():
        return []
    rows: list[dict[str, str]] = []
    lines = FREEZE.read_text(encoding="utf-8").splitlines()
    if not lines:
        return rows
    header = lines[0].split("\t")
    idx = {h: i for i, h in enumerate(header)}
    for line in lines[1:]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cells = line.split("\t")
        def col(name: str, default: str = "") -> str:
            i = idx.get(name)
            return cells[i].strip() if i is not None and i < len(cells) else default
        en, adopted, deprecated = col("英文"), col("采用"), col("弃用")
        if not deprecated:
            continue
        rows.append({
            "en": en, "adopted": adopted, "deprecated": deprecated,
            "scope": col("范围", "全库"), "note": col("说明"),
        })
    # 长词优先，避免「Lefschetz 厚片」与「厚片」同一条报两遍
    rows.sort(key=lambda r: len(r["deprecated"]), reverse=True)
    return rows


def check(project: str, rules: list[dict[str, str]]) -> list[str]:
    """返回违规行；project 是工程目录。"""
    base = Path(project)
    hits: list[str] = []
    for tex in sorted(base.rglob("*.tex")):
        if tex.suffix == ".bak" or tex.name.endswith(".bak"):
            continue
        try:
            text = tex.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            reported: list[str] = []
            for r in rules:
                dep = r["deprecated"]
                if not dep or dep in reported:
                    continue
                if any(dep in prev for prev in reported):
                    continue
                if dep in line:
                    reported.append(dep)
                    hits.append(
                        f"{tex.relative_to(base).as_posix()}:{lineno}: "
                        f"弃用「{dep}」→ 应用「{r['adopted']}」"
                    )
    return hits


def main() -> int:
    ap = argparse.ArgumentParser(description="冻结术语门禁")
    ap.add_argument("--check", metavar="DIR", help="检查一个工程目录")
    ap.add_argument("--check-all", action="store_true", help="检查 08_source_code 下全部工程")
    ap.add_argument("--list", action="store_true", help="列出冻结表")
    a = ap.parse_args()

    rules = load()
    if not rules:
        if a.list:
            print("冻结表为空或未建：" + str(FREEZE))
            return 2
        print(f"[错误] 冻结表缺失或为空：{FREEZE}", file=sys.stderr)
        return 2

    if a.list:
        for r in rules:
            print(f"{r['en']} | 采用「{r['adopted']}」| 弃用「{r['deprecated']}」（{r['scope']}）")
        return 0

    targets: list[str] = []
    if a.check:
        targets = [a.check]
    elif a.check_all:
        targets = sorted(p.as_posix() for p in (ROOT / "08_source_code").iterdir() if p.is_dir())
    else:
        ap.print_help()
        return 2

    total = 0
    for t in targets:
        if not Path(t).is_dir():
            print(f"[跳过] 不是目录：{t}")
            continue
        hits = check(t, rules)
        if hits:
            total += len(hits)
            print(f"[违规] {t}（{len(hits)} 处）")
            for h in hits[:20]:
                print("  " + h)
            if len(hits) > 20:
                print(f"  …… 另有 {len(hits) - 20} 处")
    if total:
        print(f"\n合计 {total} 处弃用译名。改词后重跑；若确属新裁定，先更新 冻结术语.tsv。")
        return 1
    print("冻结术语：通过（0 处弃用译名）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
