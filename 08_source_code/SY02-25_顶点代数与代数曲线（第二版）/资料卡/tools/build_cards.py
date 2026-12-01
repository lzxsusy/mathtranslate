# -*- coding: utf-8 -*-
"""合并 _partials 下的概念/命题 TSV，校验后写出 01-概念.tsv / 02-命题.tsv 与 JSON 卡。

用法：python 资料卡/tools/build_cards.py
"""
import glob
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.dirname(HERE)
PART = os.path.join(CARD, "_partials")

CON_COLS = ["id", "英文", "中文", "原书页", "PDF页", "一句话直觉",
            "精确陈述", "依赖", "quote", "状态"]
STM_COLS = ["id", "编号", "块", "原书页", "PDF页", "类型", "假设", "结论",
            "证明骨架", "label", "依赖", "quote", "状态"]

problems = []

# 同一概念在不同部分各有一张卡时，后一张按「它在本书里的侧重」另起 id，
# 而不是丢掉（丢卡会丢内容）。键为 (原 id, 原书页)。
RENAME = {
    ("SY02-25.concept.conformal-block", 223): "SY02-25.concept.conformal-block-km",
    ("SY02-25.concept.kz-equation", 232): "SY02-25.concept.kz-equation-explicit",
    ("SY02-25.concept.d-module", 378): "SY02-25.concept.d-module-chiral",
    ("SY02-25.concept.sheaf-of-conformal-blocks", 301):
        "SY02-25.concept.sheaf-of-conformal-blocks-nonqc",
}
# 第二轮校对（2026-11-23）对个别卡片的影响：勘误编号见 工程文件/勘误表.md 第三节。
NOTES = {
    "SY02-25.concept.vertex-algebra":
        "§1.2.1 的场条件原书印作 $j>n+K+\\Delta$，精确界为 $j>n+\\Delta-K$；只见于该段的说明，不影响公理（E127）。",
    "SY02-25.stmt.3.1.1":
        "作者官网勘误第 2 条针对第一版的 §3.2；第二版 p.47–48 已吸收，本卡按第二版陈述。",
    "SY02-25.concept.virasoro":
        "§19.6.3 的「连向量空间都不分裂」应读作「不存在与 $\\Aut\\OO$-扭结构相容的典范分裂」（E140）。",
    "SY02-25.concept.beilinson-drinfeld-grassmannian":
        "§20.3.4 的 $V^E_\\lambda$ 应为 $V^{{}^LE}_\\lambda$，原书漏下标 $L$（E142）。",
    "SY02-25.stmt.20.3.7":
        "同节 $\\mathcal G_{X,x}$ 与 $\\mathcal G_{X\\setminus\\{x_i\\},x}$ 的下标不一致（第一轮已登记）。",
}


def read_tsv(path, cols):
    rows = []
    if not os.path.exists(path):
        return rows
    lines = io.open(path, encoding="utf-8").read().split("\n")
    head = lines[0].split("\t") if lines else []
    if [h.strip() for h in head][:len(cols)] != cols:
        problems.append("%s 表头不符：%s" % (os.path.basename(path), head))
    for ln, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        c = line.split("\t")
        if len(c) < len(cols):
            c = c + [""] * (len(cols) - len(c))
        if len(c) > len(cols):
            c = c[:len(cols) - 1] + ["\t".join(c[len(cols) - 1:])]
        rows.append((ln, dict(zip(cols, [x.strip() for x in c]))))
    return rows


def check_common(where, r):
    q = r.get("quote", "")
    if not q:
        problems.append("%s: 缺 quote" % where)
    elif len(q) > 120:
        problems.append("%s: quote %d 字符，超过 120" % (where, len(q)))
    try:
        if r.get("原书页") and r.get("PDF页") and \
           int(r["PDF页"]) != int(r["原书页"]) + 12:
            problems.append("%s: 页码口径不符（原书 %s / PDF %s）"
                            % (where, r["原书页"], r["PDF页"]))
    except ValueError:
        problems.append("%s: 页码不是整数（%s / %s）"
                        % (where, r.get("原书页"), r.get("PDF页")))


def main():
    seen = {}
    concepts, statements = [], []
    for path in sorted(glob.glob(os.path.join(PART, "*-concepts.tsv"))):
        for ln, r in read_tsv(path, CON_COLS):
            where = "%s:%d" % (os.path.basename(path), ln)
            try:
                key = (r["id"], int(r["原书页"]))
            except ValueError:
                key = (r["id"], None)
            if key in RENAME:
                r["id"] = RENAME[key]
            check_common(where, r)
            if r["id"] in seen:
                problems.append("%s: id 重复 %s" % (where, r["id"]))
                continue
            seen[r["id"]] = path
            concepts.append(r)
    for path in sorted(glob.glob(os.path.join(PART, "*-statements.tsv"))):
        for ln, r in read_tsv(path, STM_COLS):
            where = "%s:%d" % (os.path.basename(path), ln)
            check_common(where, r)
            if r["id"] in seen:
                problems.append("%s: id 重复 %s" % (where, r["id"]))
                continue
            seen[r["id"]] = path
            statements.append(r)

    def dump(path, cols, rows):
        with io.open(path, "w", encoding="utf-8") as f:
            f.write("\t".join(cols) + "\n")
            for r in rows:
                f.write("\t".join(r[c].replace("\t", " ") for c in cols) + "\n")

    dump(os.path.join(CARD, "01-概念.tsv"), CON_COLS, concepts)
    dump(os.path.join(CARD, "02-命题.tsv"), STM_COLS, statements)

    # JSON 卡
    for d in ("cards/concepts", "cards/statements"):
        for f in glob.glob(os.path.join(CARD, d, "*.json")):
            os.remove(f)
    for r in concepts:
        slug = r["id"].split("concept.")[-1]
        card = {
            "id": r["id"],
            "type": "concept",
            "title": r["中文"],
            "aliases": [r["英文"]],
            "summary": r["一句话直觉"],
            "source": {"work": "SY02-25", "pages": [int(r["原书页"])],
                       "pdf_pages": [int(r["PDF页"])], "quote": r["quote"]},
            "definition": r["精确陈述"],
            "depends_on": [x.strip() for x in r["依赖"].split(",") if x.strip() and x.strip() != "-"],
            "rights": "rewritten",
            "status": r["状态"],
        }
        if r["id"] in NOTES:
            card["note"] = NOTES[r["id"]]
        io.open(os.path.join(CARD, "cards", "concepts", slug + ".json"),
                "w", encoding="utf-8").write(
                    json.dumps(card, ensure_ascii=False, indent=2) + "\n")
    for r in statements:
        card = {
            "id": r["id"],
            "type": "statement",
            "number": r["编号"],
            "block": r["块"],
            "kind": r["类型"],
            "hypotheses": [x.strip() for x in r["假设"].split(";") if x.strip()],
            "conclusion": r["结论"],
            "proof_skeleton": [x.strip() for x in re.split(r"→|->", r["证明骨架"]) if x.strip()],
            "tex_label": r["label"],
            "depends_on": [x.strip() for x in r["依赖"].split(",") if x.strip() and x.strip() != "-"],
            "source": {"work": "SY02-25", "pages": [int(r["原书页"])],
                       "pdf_pages": [int(r["PDF页"])], "quote": r["quote"]},
            "rights": "rewritten",
            "status": r["状态"],
        }
        if r["id"] in NOTES:
            card["note"] = NOTES[r["id"]]
        io.open(os.path.join(CARD, "cards", "statements", r["编号"] + ".json"),
                "w", encoding="utf-8").write(
                    json.dumps(card, ensure_ascii=False, indent=2) + "\n")

    print("概念 %d 条、命题 %d 条" % (len(concepts), len(statements)))

    # index.jsonl：概念 + 命题 + 对齐卡，一行一条
    index_path = os.path.join(CARD, "index.jsonl")
    entries = []
    for r in concepts:
        slug = r["id"].split("concept.")[-1]
        entries.append({
            "id": r["id"], "type": "concept", "title": r["中文"],
            "aliases": [r["英文"]], "summary": r["一句话直觉"],
            "pages": [int(r["原书页"])], "pdf_pages": [int(r["PDF页"])],
            "status": r["状态"], "path": "cards/concepts/%s.json" % slug,
            **({"note": NOTES[r["id"]]} if r["id"] in NOTES else {}),
        })
    for r in statements:
        entries.append({
            "id": r["id"], "type": "statement", "title": "%s %s" % (r["类型"], r["编号"]),
            "number": r["编号"], "block": r["块"], "kind": r["类型"],
            "pages": [int(r["原书页"])], "pdf_pages": [int(r["PDF页"])],
            "label": r["label"], "status": r["状态"],
            "path": "cards/statements/%s.json" % r["编号"],
            **({"note": NOTES[r["id"]]} if r["id"] in NOTES else {}),
        })
    align_path = os.path.join(CARD, "alignment.jsonl")
    if os.path.exists(align_path):
        for line in io.open(align_path, encoding="utf-8"):
            if not line.strip():
                continue
            a = json.loads(line)
            for key in ("id", "type", "statement", "status", "source", "rights"):
                if key not in a:
                    problems.append("alignment.jsonl: %s 缺字段 %s" % (a.get("id"), key))
            if len(a["source"]["quote"]) > 120:
                problems.append("alignment.jsonl: %s 的 quote 超过 120 字符" % a["id"])
            entries.append({
                "id": a["id"], "type": "alignment", "title": a["id"].split(".")[-1],
                "concept": a.get("concept"), "pages": a["source"]["pages"],
                "status": a["status"], "path": "alignment.jsonl",
            })
    ids = [e["id"] for e in entries]
    if len(ids) != len(set(ids)):
        problems.append("index.jsonl: id 重复")
    with io.open(index_path, "w", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
    print("index.jsonl %d 条（概念 %d / 命题 %d / 对齐 %d）"
          % (len(entries), len(concepts), len(statements), len(entries) - len(concepts) - len(statements)))

    if problems:
        print("问题 %d 条：" % len(problems))
        for p in problems[:40]:
            print("  -", p)
        return 1
    print("校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
