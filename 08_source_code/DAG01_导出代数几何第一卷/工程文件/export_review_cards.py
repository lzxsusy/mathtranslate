# -*- coding: utf-8 -*-
"""把 used_in 含 vol1 的 nLab 资料卡导出到发布仓库目录。

用法：
  python tools/export_review_cards.py [--dest <dir>] [--dry-run]

默认 dest = C:/Users/admin/Desktop/数译发布/gitee_shuyi/07_refs_nlab/cards-dag-vol1
只复制 JSON、生成 MANIFEST.tsv 与 INDEX.tsv；不 commit / push。
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

SRC = Path(r"C:/Users/admin/Downloads/无穷范畴参考资料/cards")
DEFAULT_DEST = Path(r"C:/Users/admin/Desktop/数译发布/gitee_shuyi/07_refs_nlab/cards-dag-vol1")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", default=str(DEFAULT_DEST))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    dest = Path(args.dest)

    cards = []
    for p in sorted(SRC.glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"WARN skip {p.name}: {e}")
            continue
        used = d.get("used_in") or []
        if isinstance(used, str):
            used = [used]
        if not any("vol1" in str(x).lower() for x in used):
            continue
        cards.append((p, d))

    print(f"vol1 cards: {len(cards)}")
    errors = 0
    for p, d in cards:
        raw = p.read_text(encoding="utf-8")
        if "C:/Users" in raw or "C:\\Users" in raw:
            print(f"ERROR absolute path in {p.name}")
            errors += 1
        if d.get("status") != "reviewed":
            print(f"ERROR status={d.get('status')} in {p.name}")
            errors += 1
    if errors:
        print(f"abort: {errors} errors")
        return 1
    if args.dry_run:
        for p, _ in cards:
            print(p.name)
        return 0

    dest.mkdir(parents=True, exist_ok=True)
    outdir = dest / "cards"
    outdir.mkdir(exist_ok=True)
    for p, _ in cards:
        shutil.copy2(p, outdir / p.name)

    lines = ["slug\ttitle_zh\tused_in\tstatus"]
    for p, d in cards:
        used = "; ".join(str(x) for x in (d.get("used_in") or []))
        lines.append(
            f"{p.stem}\t{d.get('title_zh','')}\t{used}\t{d.get('status','')}"
        )
    (dest / "MANIFEST.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    idx = ["file\tslug\ttitle_zh\tused_in"]
    for p, d in cards:
        used = "; ".join(str(x) for x in (d.get("used_in") or []))
        idx.append(f"cards/{p.name}\t{p.stem}\t{d.get('title_zh','')}\t{used}")
    (dest / "INDEX.tsv").write_text("\n".join(idx) + "\n", encoding="utf-8")

    readme = dest / "README.md"
    if not readme.exists():
        readme.write_text(
            "# DAG 第一卷 nLab 资料卡\n\n"
            "《导出代数几何》第一卷翻译/校对期间查证 nLab 条目所留的资料卡。\n"
            "源库：本机 `无穷范畴参考资料/cards/`；每张卡含定义、关键点、原文摘录、\n"
            "References（英文原样）、对应冻结术语与使用位置。\n\n"
            "- `cards/*.json`：资料卡（schema 见源库 tools/nlab_card.py）\n"
            "- `MANIFEST.tsv`：slug / 中文标题 / 使用位置 / 状态\n"
            "- `INDEX.tsv`：文件路径索引\n\n"
            "校验：在源库运行 `python tools/nlab_card.py check --strict`。\n",
            encoding="utf-8",
        )
    print(f"wrote {len(cards)} cards -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
