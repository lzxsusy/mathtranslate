#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
build_release.py — 生成 Langlands 数据集发布层（清单 + 文档图），不搬数据。

输入：
  _meta/gl_taxonomy.json                     81 部作品 -> 12 个板块
  _meta/Langlands语料盘点_2026-12.tsv        100 部作品盘点
  datasets/langlands_corpus/units/units_v0.jsonl
  datasets/langlands_corpus/cloze/cloze_v0.jsonl
  datasets/*/cards/**/*.json                 既有资料卡

输出：
  datasets/langlands_release/
    README.md  DOCMAP.md  release_manifest.json  work_map.tsv
    splits/<ID>/{README.md,manifest.json}
    graph/{splits.json,doc_edges.tsv}
"""
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASETS = os.path.join(ROOT, "datasets")
CORPUS = os.path.join(DATASETS, "langlands_corpus")

SPLITS = {
    "M1": dict(name="证明与主源", side="math", intro="几何 Langlands 猜想的原始证明与主源论文。"),
    "M2": dict(name="导论、讲义与综述", side="math", intro="进入学科的最短路径：导论、讲义、综述与全书。"),
    "M3": dict(name="几何 Satake、Hecke 与量子 Langlands", side="math", intro="从 Satake 同构到 Hecke 特征层、Kloosterman 层与量子化。"),
    "M4": dict(name="shtuka、局部与函数域", side="math", intro="函数域证明线、shtuka、Fargues–Scholze 与 p 进局部对应。"),
    "M5": dict(name="Hitchin、Higgs 与谱簇", side="math", intro="Hitchin 系统、Higgs 丛、谱曲线与非阿贝尔 Hodge 理论。"),
    "M6": dict(name="范畴、叠与 D-模工具", side="math", intro="∞-范畴、可因子化层、晶体/D-模与叠论工具。"),
    "M7": dict(name="顶点代数与手征代数", side="math", intro="顶点代数、手征代数与共形场论的代数骨架。"),
    "P1": dict(name="S-对偶与拓扑场论（KW 主线）", side="physics", intro="Kapustin–Witten 主线：S-对偶、扭化与拓扑场论。"),
    "P2": dict(name="镜像对称、Hitchin 与几何内窥", side="physics", intro="镜像对称、SYZ、Hitchin 系统与几何内窥的物理侧。"),
    "P3": dict(name="超对称规范理论前史", side="physics", intro="Seiberg–Witten、N=4 SYM 与几何 Langlands 的物理前史。"),
    "P4": dict(name="量子 Langlands 的物理构造", side="physics", intro="边界条件、D-模、顶点代数与量子 Langlands 对偶的构造。"),
    "X1": dict(name="物理 ↔ 数学的翻译", side="bridge", intro="明确以双向翻译为目的的桥梁文献。"),
    "GMN": dict(name="谱网络与 BPS 态", side="bridge", intro="GMN 谱网络、BPS 态、Kontsevich–Soibelman 与相关数学。"),
}

EDGES = [
    ("M2", "M6", "prereq", "导论只给结论；范畴工具在 M6 补齐"),
    ("M6", "M3", "prereq", "D-模/可因子化层是几何 Satake 的语言"),
    ("M3", "M1", "feeds", "Satake/Hecke 是 GLC 证明的第一段"),
    ("M4", "M1", "feeds", "shtuka 与局部对应提供证明的算术侧"),
    ("M5", "M3", "companion", "Hitchin 谱簇给 Satake 的几何图像"),
    ("M7", "M6", "prereq", "顶点代数进入可因子化层之前先读 M7"),
    ("P3", "P1", "prereq", "S-对偶前史先于 KW 主线"),
    ("P1", "X1", "feeds", "KW 主线是物理→数学翻译的主源"),
    ("P2", "M5", "companion", "镜像对称与 Hitchin 系统互为镜像"),
    ("P4", "P1", "companion", "量子 Langlands 是 KW 主线的量子化"),
    ("X1", "M3", "feeds", "物理翻译回数学，落到几何 Satake"),
    ("GMN", "P2", "feeds", "谱网络是 BPS 态的数学化，接镜像对称"),
    ("GMN", "M5", "companion", "谱曲线与 Hitchin 谱簇同源"),
]

# 作品 -> 板块（taxonomy 之外的补丁；其余按标题关键词兜底）
PATCH = {
    "SY02-43": "M4", "SY02-24": "M2", "SY01-25": "P2", "SY02-50": "M6",
    "SY02-51": "X1", "SY02-71": "P4", "SY05-29": "P2", "SY02-57": "P4",
    "SY02-13": "M2", "SY02-45": "M3", "SY02-46": "M1", "SY02-52": "M1",
    "SY02-53": "M1", "SY02-35": "M1", "SY02-33": "M2", "SY02-09": "M2",
    "SY02-08": "M2", "SY02-15": "M4", "SY02-26": "M4", "SY02-28": "M4",
    "SY02-30": "M4", "SY02-32": "M4", "SY02-39": "M4", "SY02-72": "M4",
    "SY02-18": "M4", "SY02-19": "M4", "SY02-131": "M4", "SY02-59": "M6",
}
GMN = {"SY01-27", "SY01-28", "SY01-29", "SY01-30", "SY05-11"}

# 资料卡目录 -> 作品（README 已给出 22 个；其余为人工补丁）
CARD_DIRS = {
    "glc": "SY02-35", "glc1": "SY02-35", "whittaker": "SY02-52", "pchar": "SY02-53",
    "kw06": "SY02-37", "lbook04": "SY02-24", "benzvi_glc": "SY02-33",
    "sy02-29": "SY02-29", "mloc": "SY02-28", "sy02-31": "SY02-31",
    "sy0238": "SY02-38", "sy0246": "SY02-46", "sy02-32": "SY02-32",
    "sy0117": "SY01-17", "sy0530": "SY05-30", "raskin_glc": "SY02-35",
    "raskin_lcft": "SY02-35", "fs21": "SY02-26", "dmod": "SY02-12",
    "dg02": "SY02-12", "functoriality": "SY02-16", "grassmann": "SY02-17",
    "pathintegral": "SY02-03", "satake17": "SY02-17", "seidel": "SY05-25",
    "siebert": "SY99-03", "wit09": "SY02-37", "witten09": "SY02-37",
    "kap10": "SY02-37", "hit06": "SY02-34", "hav04": "SY02-14",
    "hms_lnp757": "SY01-25", "gw06": "SY02-37", "gw08": "SY02-54",
    "gaiotto16": "SY02-63", "gaiotto21": "SY02-63", "ngo08": "SY02-09",
    "be19": "SY02-24", "csw": "SY02-37", "geoq": "SY02-17",
    "leanstmt": "SY02-12", "kp08": "SY02-57", "fg20": "SY02-67",
    "gtgl15": "SY03-20", "lafforgue02": "SY02-39", "goresky04": "SY02-42",
    "frenkel09": "SY02-51", "gaits04": "SY02-13", "qlc": "SY02-71",
    "hausel22": "SY05-29", "yao17": "SY02-43", "ags": "SY02-50",
    "cdm14": "SY02-12", "bdh": "SY02-14", "kshms": "SY01-25",
    "lawrge24": "SY02-15", "pchar2": "SY02-53", "sy0258": "SY02-58",
    "sy0259": "SY02-59", "sy02131": "SY02-131",
}

TITLE_RULES = [
    ("GMN", ("谱网络", "BPS", "GMN")),
    ("M7", ("顶点", "手征")),
    ("M5", ("Hitchin", "Higgs", "谱簇", "Hodge")),
    ("M6", ("范畴", "D-模", "可因子化", "叠", "∞-")),
    ("M3", ("Satake", "Hecke", "Kloosterman")),
    ("M4", ("shtuka", "局部", "函数域", "p 进", "p-进", "Fargues", "相对")),
    ("M1", ("猜想", "证明", "主源")),
    ("P4", ("量子 Langlands", "共形块", "边界条件")),
    ("P2", ("镜像", "SYZ", "内窥")),
    ("P3", ("Seiberg", "超对称", "N=4")),
    ("P1", ("S-对偶", "规范场", "拓扑场论", "Kapustin", "Witten")),
    ("X1", ("物理", "翻译")),
    ("M2", ("导论", "讲义", "综述", "引论", "入门", "教程")),
]


def read_inventory():
    path = os.path.join(ROOT, "_meta", "Langlands语料盘点_2026-12.tsv")
    rows = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            wid = (r.get("id") or "").strip()
            if wid:
                rows[wid] = r
    return rows


def read_taxonomy():
    path = os.path.join(ROOT, "_meta", "gl_taxonomy.json")
    data = json.load(open(path, encoding="utf-8"))
    work2split = {}
    for side in data.get("sides", []):
        for g in side.get("groups", []):
            for item in g.get("items", []):
                work2split[item["id"]] = g["id"]
    return work2split, data


def read_units():
    p = os.path.join(CORPUS, "units", "units_v0.jsonl")
    c = Counter()
    ids = defaultdict(set)
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            try:
                u = json.loads(line)
            except Exception:
                continue
            c[u.get("work_id", "?")] += 1
            ids[u.get("work_id", "?")].add(u.get("unit_id"))
    return c, ids


def read_cloze():
    p = os.path.join(CORPUS, "cloze", "cloze_v0.jsonl")
    c = Counter()
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            try:
                o = json.loads(line)
            except Exception:
                continue
            c[o.get("work_id", "?")] += 1
    return c


def read_ratings():
    p = os.path.join(ROOT, "_meta", "works_rating_2026-12.tsv")
    out = {}
    if not os.path.exists(p):
        return out
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out[(r.get("work_id") or "").strip()] = r
    return out


def read_cards():
    by_work = Counter()
    by_dir = Counter()
    for d in sorted(os.listdir(DATASETS)):
        p = os.path.join(DATASETS, d, "cards")
        if not os.path.isdir(p):
            continue
        n = 0
        for root, _, fs in os.walk(p):
            n += sum(1 for f in fs if f.endswith(".json"))
        if not n:
            continue
        by_dir[d] = n
        wid = CARD_DIRS.get(d)
        if wid:
            by_work[wid] += n
    return by_work, by_dir


def assign_split(wid, title, work2split):
    if wid in GMN:
        return "GMN", "gmn"
    if wid in PATCH:
        return PATCH[wid], "patch"
    if wid in work2split:
        return work2split[wid], "taxonomy"
    t = title or ""
    for sid, keys in TITLE_RULES:
        if any(k in t for k in keys):
            return sid, "title"
    return "M2", "default"


def main():
    inv = read_inventory()
    work2split, tax = read_taxonomy()
    ratings = read_ratings()
    units, _ = read_units()
    cloze = read_cloze()
    cards, card_dirs = read_cards()

    works = {}
    for wid, r in inv.items():
        title = r.get("title", "").strip()
        sid, src = assign_split(wid, title, work2split)
        works[wid] = dict(
            work_id=wid, title=title, category=r.get("category", ""),
            pages=r.get("pages", ""), statements=int(r.get("statements") or 0),
            proofs=int(r.get("proofs") or 0), remarks=int(r.get("remarks") or 0),
            examples=int(r.get("examples") or 0), zh_paras=int(r.get("zh_paras") or 0),
            zh_chars=int(r.get("zh_chars") or 0), tier=r.get("tier", ""),
            action=r.get("action", ""), split=sid, split_source=src,
            units=units.get(wid, 0), cloze=cloze.get(wid, 0), cards=cards.get(wid, 0),
            grade=(ratings.get(wid, {}) or {}).get("grade", ""),
            authority_grade=(ratings.get(wid, {}) or {}).get("authority_grade", ""),
            readiness_grade=(ratings.get(wid, {}) or {}).get("readiness_grade", ""),
            status=(ratings.get(wid, {}) or {}).get("status", ""),
            weight=float((ratings.get(wid, {}) or {}).get("weight", 1.0) or 1.0),
        )

    # GMN 补入盘点表之外的作品
    for wid in sorted(GMN - set(works)):
        works[wid] = dict(
            work_id=wid, title="（GMN 系列，见 10_gmn_series）", category="跨侧",
            pages="", statements=0, proofs=0, remarks=0, examples=0,
            zh_paras=0, zh_chars=0, tier="A", action="ready", split="GMN",
            split_source="gmn", units=0, cloze=0, cards=0, grade="A",
            authority_grade="A", readiness_grade="A", status="trainable", weight=0.85,
        )

    by_split = defaultdict(list)
    for w in works.values():
        by_split[w["split"]].append(w)
    for sid in by_split:
        by_split[sid].sort(key=lambda x: (-x["statements"], x["work_id"]))

    os.makedirs(os.path.join(OUT, "splits"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "graph"), exist_ok=True)

    split_rows = []
    for sid in SPLITS:
        ws = by_split.get(sid, [])
        tot = dict(
            works=len(ws), pages=0, statements=0, proofs=0, remarks=0, examples=0,
            zh_paras=0, zh_chars=0, units=0, cloze=0, cards=0, weighted_units=0.0,
        )
        for w in ws:
            try:
                tot["pages"] += int(w["pages"] or 0)
            except ValueError:
                pass
            for k in ("statements", "proofs", "remarks", "examples", "zh_paras",
                      "zh_chars", "units", "cloze", "cards"):
                tot[k] += w[k]
            tot["weighted_units"] += w["units"] * w.get("weight", 1.0)
        tot["weighted_units"] = round(tot["weighted_units"], 1)
        manifest = dict(
            split_id=sid, **SPLITS[sid], totals=tot,
            works=[{k: w[k] for k in ("work_id", "title", "category", "pages",
                                      "statements", "proofs", "zh_paras", "units",
                                      "cloze", "cards", "tier", "action",
                                      "split_source", "grade", "authority_grade",
                                      "readiness_grade", "status", "weight")} for w in ws],
            assets=dict(
                units="../../langlands_corpus/units/units_v0.jsonl",
                cloze="../../langlands_corpus/cloze/cloze_v0.jsonl",
                cards=[d for d, wid in CARD_DIRS.items() if wid in {w["work_id"] for w in ws}],
            ),
        )
        d = os.path.join(OUT, "splits", sid)
        os.makedirs(d, exist_ok=True)
        json.dump(manifest, open(os.path.join(d, "manifest.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)
        write_split_readme(d, manifest)
        split_rows.append((sid, SPLITS[sid]["name"], tot))

    # 图
    graph = dict(nodes=[dict(id=sid, name=SPLITS[sid]["name"], side=SPLITS[sid]["side"])
                        for sid in SPLITS],
                 edges=[dict(src=a, dst=b, relation=r, note=n) for a, b, r, n in EDGES])
    json.dump(graph, open(os.path.join(OUT, "graph", "doc_edges.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    with open(os.path.join(OUT, "graph", "doc_edges.tsv"), "w", encoding="utf-8") as f:
        f.write("src\tdst\trelation\tnote\n")
        for a, b, r, n in EDGES:
            f.write(f"{a}\t{b}\t{r}\t{n}\n")

    # work_map
    with open(os.path.join(OUT, "work_map.tsv"), "w", encoding="utf-8") as f:
        cols = ["work_id", "title", "split", "split_source", "category", "pages",
                "statements", "proofs", "zh_paras", "units", "cloze", "cards", "tier",
                "action", "grade", "authority_grade", "readiness_grade", "status", "weight"]
        f.write("\t".join(cols) + "\n")
        for w in sorted(works.values(), key=lambda x: (x["split"], x["work_id"])):
            f.write("\t".join(str(w.get(c, "")) for c in cols) + "\n")

    # release manifest
    rel = dict(
        release="langlands-datasets", version="0.1.0-plan",
        generated_by="datasets/langlands_release/tools/build_release.py",
        splits={sid: dict(name=SPLITS[sid]["name"], side=SPLITS[sid]["side"],
                          works=t["works"], statements=t["statements"],
                          proofs=t["proofs"], zh_paras=t["zh_paras"],
                          units=t["units"], cloze=t["cloze"], cards=t["cards"],
                          weighted_units=t["weighted_units"])
                for sid, _, t in split_rows},
        totals={k: sum(t[k] for _, _, t in split_rows)
                for k in ("works", "pages", "statements", "proofs", "remarks",
                          "examples", "zh_paras", "zh_chars", "units", "cloze",
                          "cards", "weighted_units")},
        grade_dist=dict(Counter(w.get("grade", "?") for w in works.values())),
        unmapped_card_dirs={d: n for d, n in card_dirs.items() if d not in CARD_DIRS},
    )
    json.dump(rel, open(os.path.join(OUT, "release_manifest.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    write_docmap(os.path.join(OUT, "DOCMAP.md"), split_rows)
    write_root_readme(os.path.join(OUT, "README.md"), rel)

    print("splits:")
    for sid, name, t in split_rows:
        print(f"  {sid:4s} {name:28s} works={t['works']:3d} stmt={t['statements']:5d} "
              f"zh_paras={t['zh_paras']:6d} units={t['units']:4d} cloze={t['cloze']:3d} cards={t['cards']:4d}")
    print("totals:", rel["totals"])
    print("unmapped card dirs:", len(rel["unmapped_card_dirs"]), "cards:",
          sum(rel["unmapped_card_dirs"].values()))


def write_split_readme(d, m):
    ws = m["works"]
    lines = [f"# {m['split_id']} · {m['name']}", "",
             f"> {m['intro']}", "",
             f"- 侧别：{m['side']}",
             f"- 作品 {m['totals']['works']} 部；陈述 {m['totals']['statements']}；证明 {m['totals']['proofs']}；"
             f"中文语料 {m['totals']['zh_paras']} 段；已抽单元 {m['totals']['units']}；填空 {m['totals']['cloze']}；资料卡 {m['totals']['cards']}。",
             "",
             "## 前置 / 后续 / 伴随", ""]
    for a, b, r, n in EDGES:
        if a == m["split_id"]:
            lines.append(f"- → **{b}**（{r}）：{n}")
        if b == m["split_id"]:
            lines.append(f"- ← **{a}**（{r}）：{n}")
    lines += ["", "## 收录作品", "",
              "| 作品 | 标题 | 页 | 陈述 | 证明 | 中文段 | 单元 | 填空 | 卡 | 状态 |",
              "|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for w in ws:
        lines.append(f"| {w['work_id']} | {w['title']} | {w['pages']} | {w['statements']} | "
                     f"{w['proofs']} | {w['zh_paras']} | {w['units']} | {w['cloze']} | "
                     f"{w['cards']} | {w['action']} |")
    lines += ["", "## 数据文件", "",
              "- 单元：`langlands_corpus/units/units_v0.jsonl`（按 `work_id` 过滤）",
              "- 填空：`langlands_corpus/cloze/cloze_v0.jsonl`（按 `work_id` 过滤）",
              "- 资料卡：`datasets/<dir>/cards/`", "",
              "## 训练注意", "",
              "- 本板块单独成包；跨板块混训必须保留 `split` 字段并在采样时按板块分层。",
              "- 与 `EVAL` 有同位题的作品必须整部 holdout，不得进入训练。", ""]
    open(os.path.join(d, "README.md"), "w", encoding="utf-8").write("\n".join(lines))


def write_docmap(path, split_rows):
    L = ["# DOCMAP · Langlands 数据集板块与逻辑关联", "",
         "```mermaid", "graph TD"]
    for a, b, r, n in EDGES:
        L.append(f"  {a} -->|{r}| {b}")
    L += ["```", "", "## 边表", "",
          "| 起点 | 终点 | 关系 | 说明 |", "|---|---|---|---|"]
    for a, b, r, n in EDGES:
        L.append(f"| {a} | {b} | {r} | {n} |")
    L += ["", "## 板块清单", "",
          "| ID | 名称 | 侧 | 作品 | 陈述 | 单元 | 填空 |", "|---|---|---|---:|---:|---:|---:|"]
    for sid, name, t in split_rows:
        L.append(f"| {sid} | {name} | {SPLITS[sid]['side']} | {t['works']} | {t['statements']} | "
                 f"{t['units']} | {t['cloze']} |")
    L += ["", "## 阅读顺序建议", "",
          "1. 入门：M2 → M6 → M3 → M1。",
          "2. 算术侧：M4 → M1；物理侧：P3 → P1 → X1 → M3。",
          "3. 谱网络专线：GMN → P2/M5；量子线：P4 → P1。", ""]
    open(path, "w", encoding="utf-8").write("\n".join(L))


def write_root_readme(path, rel):
    L = ["# 数译 · Langlands 数据集发布层", "",
         "本目录只放**清单与文档**，不放数据副本；数据分别在 `langlands_corpus/`、`datasets/<dir>/cards/`、`video/`。",
         "", "## 板块", "",
         "| ID | 名称 | 侧 | 作品 | 陈述 | 中文段 | 单元 | 填空 | 卡 |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|"]
    for sid, s in rel["splits"].items():
        L.append(f"| {sid} | {s['name']} | {s['side']} | {s['works']} | {s['statements']} | "
                 f"{s['zh_paras']} | {s['units']} | {s['cloze']} | {s['cards']} |")
    L += ["", f"合计（本发布层）：{rel['totals']['works']} 个作品 / 陈述 {rel['totals']['statements']} / "
              f"证明 {rel['totals']['proofs']} / 中文段 {rel['totals']['zh_paras']} / "
              f"单元 {rel['totals']['units']} / 填空 {rel['totals']['cloze']}。", "",
          "## 文件", "",
          "- `DOCMAP.md`：板块前置/后续/伴随图与阅读顺序",
          "- `work_map.tsv`：100 部作品 → 板块映射",
          "- `splits/<ID>/`：每板块 README + manifest",
          "- `release_manifest.json`：机读总表",
          "- `graph/doc_edges.tsv`：边表", ""]
    open(path, "w", encoding="utf-8").write("\n".join(L))


if __name__ == "__main__":
    main()
