#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""qa_quote_check.py — 卡片引文与页锚核验（SY02-150）

对 datasets/sy02150/cards/**/*.json 逐卡检查：
  1) sources[].quote 是否为底本法文 source_fr.tex 的逐字子串（连字归一 + NFKC + 折叠空白）；
  2) sources[].anchor 是否指向 源码/chunks/chNN.tex 或 源码/front/引言.tex 的合法行号；
  3) id 与路径一致、pages 在 1–47 内、related 不断链。

用法（仓库根或任意目录）：
    python 工程文件/work/qa_quote_check.py            # 只检查
    python 工程文件/work/qa_quote_check.py --write    # 同时写 datasets/sy02150/QA_quote_check.md
退出码：0 = 全过；1 = 有失败。
"""
import argparse
import glob
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # 工程根
REPO = os.path.dirname(os.path.dirname(ROOT))          # 仓库根
SET_DIR = os.path.join(REPO, "datasets", "sy02150")
SRC = open(os.path.join(HERE, "source_fr.tex"), encoding="utf-8").read()

LIG = {"\ufb00": "ff", "\ufb01": "fi", "\ufb02": "fl", "\ufb03": "ffi",
       "\ufb04": "ffl", "\ufb05": "st", "\ufb06": "st"}


def norm(s: str) -> str:
    for k, v in LIG.items():
        s = s.replace(k, v)
    s = unicodedata.normalize("NFKC", s)
    return re.sub(r"\s+", " ", s).strip()


SRC_N = norm(SRC)


def check_anchor(anchor: str) -> bool:
    m = re.match(r"源码/(?:chunks/(ch\d+)|front/引言)\.tex:L(\d+)(?:-L?(\d+))?$", anchor or "")
    if not m:
        return False
    if m.group(1):
        p = os.path.join(ROOT, "源码", "chunks", m.group(1) + ".tex")
    else:
        p = os.path.join(ROOT, "源码", "front", "引言.tex")
    if not os.path.exists(p):
        return False
    n = len(open(p, encoding="utf-8").read().split("\n"))
    lo = int(m.group(2))
    hi = int(m.group(3) or lo)
    return 1 <= lo <= hi <= n


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    cards = sorted(glob.glob(os.path.join(SET_DIR, "cards", "**", "*.json"), recursive=True))
    ids = {}
    for p in cards:
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception as e:
            print("JSON 坏了:", p, e)
            return 1
        ids[d.get("id", "")] = p

    n_src = n_ok_src = n_bad_anchor = n_bad_id = n_bad_rel = 0
    fails = []
    for p in cards:
        d = json.load(open(p, encoding="utf-8"))
        rel = os.path.relpath(p, SET_DIR).replace(os.sep, "/")
        cid = d.get("id", "")
        if not cid.startswith("sy02150/") or cid.split("/")[-1] + ".json" not in rel:
            n_bad_id += 1
            fails.append((rel, "id 与路径不一致", cid))
        for r in d.get("related", []) or []:
            if r not in ids:
                n_bad_rel += 1
                fails.append((rel, "related 断链", r))
        for s in d.get("sources", []) or []:
            n_src += 1
            q = s.get("quote", "")
            if q and norm(q) in SRC_N:
                n_ok_src += 1
            else:
                fails.append((rel, "quote 未命中", q[:60]))
            if not check_anchor(s.get("anchor", "")):
                n_bad_anchor += 1
                fails.append((rel, "anchor 非法", s.get("anchor")))
            pg = s.get("pages", [])
            if not pg or any(not (1 <= int(x) <= 47) for x in pg):
                fails.append((rel, "pages 越界", pg))

    print(f"卡片 {len(cards)} 张；sources {n_src} 条；quote 命中 {n_ok_src}/{n_src}；"
          f"anchor 非法 {n_bad_anchor}；id 不一致 {n_bad_id}；related 断链 {n_bad_rel}")
    for f in fails[:20]:
        print("  x", f[0], "|", f[1], "|", f[2])
    ok = not fails
    print("结果:", "PASS" if ok else f"FAIL（{len(fails)} 条）")

    if args.write:
        os.makedirs(SET_DIR, exist_ok=True)
        with open(os.path.join(SET_DIR, "QA_quote_check.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# 引文与页锚核验（sy02150）\n\n")
            fh.write(f"- 卡片数：{len(cards)}（sources 共 {n_src} 条）\n")
            fh.write(f"- quote 命中：{n_ok_src}/{n_src}（逐字，连字归一 + NFKC + 折叠空白；底本 `工程文件/work/source_fr.tex`）\n")
            fh.write(f"- anchor 非法：{n_bad_anchor}；id 不一致：{n_bad_id}；related 断链：{n_bad_rel}\n")
            fh.write(f"- 结果：{'通过' if ok else '失败 ' + str(len(fails)) + ' 条'}\n")
            if fails:
                fh.write("\n| 文件 | 问题 | 值 |\n|---|---|---|\n")
                for f in fails:
                    fh.write(f"| {f[0]} | {f[1]} | `{str(f[2])[:80]}` |\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
