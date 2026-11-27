# -*- coding: utf-8 -*-
"""build_termbase.py —— 把本工程 glossary.tsv 并入 `01_corpus_zh/termbase.jsonl`。

用法（仓库根目录或工程根目录均可）：
    python build_termbase.py            # 只报告：新增 N 条、冲突 M 条
    python build_termbase.py --write    # 追加（按 (foreign,pkg) 去重）

字段：foreign / lang=en / pkg=SY02-49 / level / source / src_format=tsv / status / zh
  * glossary 的 A 级 → status=confirmed；B 级 → status=candidate。
  * 同一 foreign 在**其他 pkg** 已有不同 zh 时，不覆盖，只报告冲突（交 lead 判断）。
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))          # .../08_source_code/SY02-49_…
REPO = os.path.dirname(os.path.dirname(PROJ))          # 仓库根
CLOS = os.path.join(REPO, "01_corpus_zh")
GLOSS = os.path.join(PROJ, "工程文件", "work", "glossary.tsv")
PKG = "SY02-49"


def load_glossary():
    out = []
    for ln in io.open(GLOSS, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        if len(parts) < 3 or parts[0] == "foreign":
            continue
        foreign, zh, level = parts[0].strip(), parts[1].strip(), parts[2].strip()
        source = parts[3].strip() if len(parts) > 3 else ""
        if not foreign or not zh:
            continue
        out.append({
            "foreign": foreign, "lang": "en", "level": level, "pkg": PKG,
            "source": source, "src_format": "tsv",
            "status": "confirmed" if level == "A" else "candidate", "zh": zh,
        })
    return out


def main():
    new = load_glossary()
    path = os.path.join(CLOS, "termbase.jsonl")
    existing = []
    if os.path.exists(path):
        for ln in io.open(path, encoding="utf-8"):
            ln = ln.strip()
            if ln:
                try:
                    existing.append(json.loads(ln))
                except json.JSONDecodeError:
                    pass

    def key(r):
        return (r.get("foreign", "").strip().lower(), r.get("pkg", ""))

    have = {key(r) for r in existing}
    zh_by_foreign = {}
    for r in existing:
        zh_by_foreign.setdefault(r.get("foreign", "").strip().lower(), set()).add(r.get("zh", ""))

    add, conflict = [], []
    for r in new:
        k = key(r)
        if k in have:
            continue
        other = zh_by_foreign.get(k[0], set()) - {r["zh"]}
        if other:
            conflict.append((r["foreign"], r["zh"], sorted(other)))
        add.append(r)

    print("glossary=%d existing=%d new=%d conflict=%d" % (len(new), len(existing), len(add), len(conflict)))
    for c in conflict[:20]:
        print("  CONFLICT:", c)
    if "--write" in sys.argv:
        with io.open(path, "a", encoding="utf-8", newline="\n") as fh:
            for r in add:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("appended", len(add), "rows ->", path)


if __name__ == "__main__":
    main()
