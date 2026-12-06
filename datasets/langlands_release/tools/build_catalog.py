#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""build_catalog.py — 生成 ASSET_CATALOG.md（资产族 × 板块 × 关联键）。"""
import csv
import glob
import json
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(OUT, "..", ".."))
sys.path.insert(0, HERE)
from build_release import SPLITS, CARD_DIRS, EDGES  # noqa: E402

VIDEO_SPLIT = [
    ("GMN", ("谱网络", "BPS", "GMN")),
    ("M4", ("Fargues", "Scholze", "局部", "shtuka", "p 进", "p进", "相对")),
    ("M5", ("Hitchin", "Higgs", "Simpson")),
    ("M3", ("Satake", "Hecke", "Kloosterman")),
    ("P4", ("量子 Langlands", "边界条件", "共形块")),
    ("P2", ("镜像", "SYZ", "内窥")),
    ("P1", ("Kapustin", "Witten", "S-对偶", "规范场", "拓扑场论")),
    ("X1", ("物理", "翻译")),
    ("M1", ("Raskin", "GLC", "几何朗兰兹", "证明", "Hadamard")),
]


def split_of(title):
    for sid, keys in VIDEO_SPLIT:
        if any(k in title for k in keys):
            return sid
    return "M2"


def read_works():
    rows = []
    p = os.path.join(OUT, "work_map.tsv")
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rows.append(r)
    return rows


def read_video():
    p = os.path.join(ROOT, "_meta", "Langlands视频清单_2026-12.tsv")
    rows = []
    if not os.path.exists(p):
        return rows
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            title = r.get("title", "")
            try:
                dur = int(r.get("dur") or 0)
            except ValueError:
                dur = 0
            rows.append(dict(tag=r.get("tag", ""), section=r.get("section", ""),
                             bvid=r.get("bvid", ""), title=title, dur=dur,
                             hours=dur / 3600.0, split=split_of(title)))
    return rows


def main():
    works = read_works()
    video = read_video()
    units = Counter()
    cloze = Counter()
    up = os.path.join(ROOT, "datasets", "langlands_corpus", "units", "units_v0.jsonl")
    if os.path.exists(up):
        for line in open(up, encoding="utf-8"):
            try:
                units[json.loads(line).get("work_id", "?")] += 1
            except Exception:
                pass
    cp = os.path.join(ROOT, "datasets", "langlands_corpus", "cloze", "cloze_v0.jsonl")
    if os.path.exists(cp):
        for line in open(cp, encoding="utf-8"):
            try:
                cloze[json.loads(line).get("work_id", "?")] += 1
            except Exception:
                pass

    cards_by_split = Counter()
    cards_by_work = Counter()
    for d, wid in CARD_DIRS.items():
        p = os.path.join(ROOT, "datasets", d, "cards")
        if not os.path.isdir(p):
            continue
        n = sum(1 for r, _, fs in os.walk(p) for f in fs if f.endswith(".json"))
        cards_by_work[wid] += n
        w = next((x for x in works if x["work_id"] == wid), None)
        if w:
            cards_by_split[w["split"]] += n

    by_split = defaultdict(lambda: dict(works=0, units=0, cloze=0, cards=0,
                                        video=0, hours=0.0, grades=Counter()))
    for w in works:
        b = by_split[w["split"]]
        b["works"] += 1
        b["units"] += units.get(w["work_id"], 0)
        b["cloze"] += cloze.get(w["work_id"], 0)
        b["cards"] += cards_by_work.get(w["work_id"], 0)
        b["grades"][w.get("grade", "?")] += 1
    for v in video:
        b = by_split[v["split"]]
        b["video"] += 1
        b["hours"] += v["hours"]

    L = ["# ASSET CATALOG · 自有资产分门别类与关联键", "",
         "> 自动生成：`datasets/langlands_release/tools/build_catalog.py`。数字随清单变化。", "",
         "## 0. 一句话", "",
         "本库的资产不是“一堆文章”，而是 **6 个可独立发布的族**：译注工程、文本单元、填空、资料卡、视频、评测；"
         "全部用 `work_id` 与 `split` 两个键串起来，下游按板块取包、按 `grade` 加权、按 `status` 过滤。", "",
         "## 1. 资产族总表", "",
         "| 族 | 数量 | 现状 | 关联键 | 可信度字段 |",
         "|---|---:|---|---|---|",
         f"| 译注工程 | {len(works)} 部（库内 219） | 207 部有 LaTeX；113 个成品 PDF | `work_id` | `grade` / `authority_grade` / `readiness_grade` |",
         f"| 文本单元 | {sum(units.values())} 条（原型） | 2 部作品；目标 10,000 | `unit_id` → `work_id` | `quality.tier` |",
         f"| 填空 | {sum(cloze.values())} 条（原型） | 2 部作品；目标 20,000 | `cloze_id` → `unit_id` | `difficulty` |",
         f"| 资料卡 | {sum(cards_by_work.values())} 张（映射 88 集） | 另有 440 张未映射 | `work_id` / `card_dir` | `status` dev/draft/reviewed/published |",
         f"| 视频 | {len(video)} 项 / {sum(v['hours'] for v in video):.1f}h | 无字幕；L1 全量、L4 精选 | `bvid` → `split` | `L1/L2/L3/L4` 层 |",
         "| 术语 | 2,400 条 | 564 已确认 | `term_en` / `term_zh` | confirmed/candidate |",
         "| 导读/综述 | 5 页 + 6 个讲义笔记工程 | 综述 v2.0.7 | `split` | 人工审阅 |",
         "| 评测 | 1 个文件（原型） | 目标 500 题 | `split` + holdout | 与训练隔离 |", "",
         "## 2. 按板块", "",
         "| 板块 | 作品 | 单元 | 填空 | 卡 | 视频项 | 视频 h | 评级分布 |",
         "|---|---:|---:|---:|---:|---:|---:|---|"]
    for sid in SPLITS:
        b = by_split[sid]
        gd = "/".join(f"{k}{v}" for k, v in sorted(b["grades"].items()))
        L.append(f"| {sid} · {SPLITS[sid]['name']} | {b['works']} | {b['units']} | {b['cloze']} | "
                 f"{b['cards']} | {b['video']} | {b['hours']:.1f} | {gd} |")
    L += ["", "## 3. 关联键", "",
          "- `work_id`：作品主键（如 `SY02-45`），连接译注、单元、填空、卡、视频标签。",
          "- `split`：板块主键（M1–M7/P1–P4/X1/GMN），单元/卡/视频只归一个 primary split。",
          "- `card_dir`：资料卡目录（如 `glc`、`whittaker`），需经 `CARD_DIRS` 映射到 `work_id`。",
          "- `unit_id`：`LG-<work>-<TYPE>-<NNNN>`，如 `LG-SY02-45-T-0004`；`cloze.unit_id` 回指。",
          "- `bvid`：B 站视频主键；`split` 由标题关键词映射，人工可覆盖。", "",
          "## 4. 关联强度（给下游的默认规则）", "",
          "| 关系 | 强度 | 用法 |", "|---|---:|---|",
          "| 同一 `work_id` | 1.0 | 必须同包 |",
          "| 同一 `split` + doc edge（prereq/feeds/companion） | 0.7 | 同 batch 分层采样 |",
          "| 同一 `split` 的兄弟作品 | 0.4 | 可同包，按 grade 加权 |",
          "| 跨 split 但共享 card_dir | 0.3 | 只做检索/提示，不混训 |",
          "| 仅有标题相似 | 0.1 | 不用于训练 |", "",
          "## 5. 评级字段", "",
          "| 字段 | 含义 | 取值 |", "|---|---|---|",
          "| `grade` | 综合语料等级（权威 × 就绪） | S/A/B/C/D |",
          "| `authority_grade` | 底本权威性 | S/A/B/C |",
          "| `readiness_grade` | 翻译/校订/公式/术语就绪度 | S/A/B/C/D |",
          "| `status` | 可训练性 | trainable / review_first / translate_first / exclude |",
          "| `weight` | 建议采样权重 | 1.0 / 0.85 / 0.7 / 0.45 / 0 |", "",
          "> 评级是**元数据级预筛**，不是学术鉴定；`rating_confidence=low` 的条目必须人工复核后才能进训练集。", ""]
    open(os.path.join(OUT, "ASSET_CATALOG.md"), "w", encoding="utf-8").write("\n".join(L))
    print("wrote ASSET_CATALOG.md; works", len(works), "video", len(video),
          "units", sum(units.values()), "cloze", sum(cloze.values()),
          "cards", sum(cards_by_work.values()))


if __name__ == "__main__":
    main()
