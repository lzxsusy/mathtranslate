# -*- coding: utf-8 -*-
"""把 DAG 两卷工程打包成发布仓要求的目录结构（只收自产内容，不收 original/build）。

用法：python tools/stage_publish.py
"""
from __future__ import annotations
import os, shutil, io, sys

SRC = r"C:/Users/admin/Downloads/DAG-数译"
REPO = r"C:/Users/admin/Desktop/数译发布/gitee_shuyi"
NAME = "SY02-51_导出代数几何两卷（Gaitsgory–Rozenblyum）"
DST = os.path.join(REPO, "08_source_code", NAME)

def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)

def main():
    if os.path.exists(DST):
        print("目标已存在：", DST)
        return 1
    for sub in ("工程文件", "源码", "成品", "资料卡"):
        os.makedirs(os.path.join(DST, sub), exist_ok=True)

    # 工程文件：BRIEF / 术语 / 进度 / 报告 / 工具
    for f in ("BRIEF.md", "TERMINOLOGY.md", "PROGRESS.md"):
        cp(os.path.join(SRC, f), os.path.join(DST, "工程文件", f))
    rep_dst = os.path.join(DST, "工程文件", "reports")
    n = 0
    for root, _, files in os.walk(os.path.join(SRC, "reports")):
        for f in files:
            if f.endswith((".md", ".tsv", ".json", ".txt")):
                cp(os.path.join(root, f), os.path.join(rep_dst, f)); n += 1
    print("reports:", n)
    tools_dst = os.path.join(DST, "工程文件", "tools")
    n = 0
    for root, _, files in os.walk(os.path.join(SRC, "tools")):
        for f in files:
            if f.endswith(".py"):
                cp(os.path.join(root, f), os.path.join(tools_dst, f)); n += 1
    print("tools:", n)

    # 源码：main + src/vol1 + src/vol2（只 .tex）
    cp(os.path.join(SRC, "main.tex"), os.path.join(DST, "源码", "main.tex"))
    cp(os.path.join(SRC, "main-vol2.tex"), os.path.join(DST, "源码", "main-vol2.tex"))
    n = 0
    for vol in ("vol1", "vol2"):
        for root, _, files in os.walk(os.path.join(SRC, "src", vol)):
            for f in files:
                if f.endswith(".tex"):
                    rel = os.path.relpath(os.path.join(root, f), SRC)
                    cp(os.path.join(root, f), os.path.join(DST, "源码", rel)); n += 1
    print("tex:", n)

    # 资料卡：nLab 卡 + 缺口表 + 术语附录
    cards_src = r"C:/Users/admin/Downloads/无穷范畴参考资料"
    cards_dst = os.path.join(DST, "资料卡")
    n = 0
    for f in os.listdir(os.path.join(cards_src, "cards")):
        p = os.path.join(cards_src, "cards", f)
        if os.path.isfile(p) and f.endswith(".json"):
            cp(p, os.path.join(cards_dst, "nlab-cards", f)); n += 1
    print("cards:", n)
    cp(os.path.join(cards_src, "gaps.tsv"), os.path.join(cards_dst, "gaps.tsv"))
    cp(os.path.join(SRC, "reports", "term-vol2-appendix.md"),
       os.path.join(cards_dst, "term-vol2-appendix.md"))
    return 0

if __name__ == "__main__":
    sys.exit(main())
