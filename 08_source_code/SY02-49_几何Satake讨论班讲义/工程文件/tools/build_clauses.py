# -*- coding: utf-8 -*-
"""build_clauses.py —— 从译文章节抽取编号条目，生成 `资料卡/03-条款索引.md` 的数据表。

用法（工程根目录）：
    python 工程文件/tools/build_clauses.py            # 打印统计与预览
    python 工程文件/tools/build_clauses.py --write    # 写 工程文件/work/条款索引.tsv

规则：
  * 一节一文件，按文件名排序即讲序；
  * `\\numthm{7.8}` 与其后最近的 `\\begin{env}` 配对（中间允许空行与 `\\label`）；
  * `\\srcpage{n}` / `\\srcpageinl{n}` 更新当前原文页；
  * 没有 `\\numthm` 的条目记编号为空（原文未编号）；
  * 首句取环境体到第一个「。」为止，去掉 LaTeX 命令与公式，超过 60 字截断。
"""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEC = os.path.join(ROOT, "源码", "sections")
OUT = os.path.join(ROOT, "工程文件", "work", "条款索引.tsv")
MD_OUT = os.path.join(ROOT, "资料卡", "03-条款索引.md")

# 少数没有 \numthm 的条目（§1 用的是自动编号，全节只有定理 1.1 一条）
NUM_OVERRIDE = {("s01", "定理"): "1.1"}

ENVS = ["theorem", "proposition", "lemma", "corollary", "definition", "example",
        "construction", "question", "remark", "conjecture", "exercise", "hope",
        "warning", "notation", "fact"]

ENV_ZH = {
    "theorem": "定理", "proposition": "命题", "lemma": "引理", "corollary": "推论",
    "definition": "定义", "example": "例", "construction": "构造", "question": "问题",
    "remark": "注", "conjecture": "猜想", "exercise": "练习", "hope": "期望",
    "warning": "警告", "notation": "记号", "fact": "事实",
}

SEC_ZH = {
    "s01": "§1 几何 Satake 定理概览", "s02": "§2 Bruhat–Tits 树",
    "s03": "§3 仿射 Grassmann 簇", "s04": "§4 仿射 Grassmann 簇的几何",
    "s05": "§5 反常层", "s06": "§6 反常层周围的导出范畴",
    "s07": "§7 中性 Tannakian 形式理论", "s08": "§8 反常分解定理",
    "s09": "§9 Tannakian：敌还是友", "s10": "§10 卷积与几何 Satake 范畴",
    "s11": "§11 对称幺半结构", "s12": "§12 几何 Satake 的证明",
    "s13": "§13 几何 Satake、物理与导出几何",
}


def clean(s):
    """保留 LaTeX 数学，只去掉结构性命令与排版空白。"""
    s = re.sub(r"\\srcpage(inl)?\{[^}]*\}", "", s)
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"\\numthm\{[^}]*\}", "", s)
    s = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?", "", s)
    s = re.sub(r"\\end\{[^}]*\}", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def first_sentence(body):
    t = clean(body)
    cut = t.find("。")
    if cut > 0:
        t = t[:cut]
    # 截断时别把 $ 撕开
    if len(t) > 70:
        t = t[:70]
        if t.count("$") % 2:
            t = t[:t.rfind("$")] if t.rfind("$") > 0 else t
        t = t.rstrip("，,、；; ") + "…"
    return t


def parse(path, sec_id):
    txt = io.open(path, encoding="utf-8").read()
    page = None
    rows = []
    pos = 0
    pat = re.compile(r"\\numthm\{([^}]*)\}|\\srcpage(inl)?\{(\d+)\}|\\begin\{(" + "|".join(ENVS) + r")\}(\[[^\]]*\])?")
    pending_num = None
    while True:
        m = pat.search(txt, pos)
        if not m:
            break
        pos = m.end()
        if m.group(1) is not None:
            pending_num = m.group(1)
            continue
        if m.group(3) is not None:
            page = int(m.group(3))
            continue
        env = m.group(4)
        # \begin{env}\numthm{5.1} 这种写法：编号在环境内部紧跟着
        m2 = re.match(r"\s*\\numthm\{([^}]*)\}", txt[pos:pos + 80])
        if m2:
            pending_num = m2.group(1)
            pos += m2.end()
        # 找环境体
        endtag = "\\end{%s}" % env
        e = txt.find(endtag, pos)
        body = txt[pos:e] if e > 0 else txt[pos:pos + 400]
        title = (m.group(5) or "").strip("[]")
        rows.append({
            "sec": sec_id,
            "num": pending_num or "",
            "type": ENV_ZH.get(env, env),
            "title": clean(title),
            "page": page if page is not None else 0,
            "first": first_sentence(body),
        })
        pending_num = None
        pos = e + len(endtag) if e > 0 else pos
    return rows


def main():
    files = sorted(f for f in os.listdir(SEC) if f.endswith(".tex") and re.match(r"^s\d\d-", f))
    allrows = []
    for f in files:
        sec_id = f[:3]
        if sec_id in ("s00", "s99"):
            continue
        allrows.extend(parse(os.path.join(SEC, f), sec_id))

    seen = {}
    for r in allrows:
        if r["num"]:
            seen[r["num"]] = seen.get(r["num"], 0) + 1
    dup = {k: v for k, v in seen.items() if v > 1}

    print("sections:", len(files), " items:", len(allrows),
          " numbered:", sum(1 for r in allrows if r["num"]), " dup:", dup)
    for r in allrows[:8]:
        print(r)

    if "--write" in sys.argv:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with io.open(OUT, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("节\t编号\t类型\t标题\t原文页\t首句\n")
            for r in allrows:
                num = r["num"] or NUM_OVERRIDE.get((r["sec"], r["type"]), "")
                fh.write("\t".join([SEC_ZH.get(r["sec"], r["sec"]), num, r["type"],
                                    r["title"], str(r["page"]), r["first"]]) + "\n")
        print("wrote", OUT)

    if "--md" in sys.argv:
        lines = []
        cur = None
        for r in allrows:
            secname = SEC_ZH.get(r["sec"], r["sec"])
            num = r["num"] or NUM_OVERRIDE.get((r["sec"], r["type"]), "")
            if secname != cur:
                lines.append("")
                lines.append("### " + secname)
                lines.append("")
                lines.append("| 编号 | 类型 | 标题 | 原文页 | 首句 |")
                lines.append("| --- | --- | --- | --- | --- |")
                cur = secname
            lines.append("| %s | %s | %s | %s | %s |" % (
                num or "—", r["type"], r["title"] or "—", r["page"], r["first"]))
        head = [
            "# 03 条款索引",
            "",
            "按节列出译注本中的每一条编号条目（定理/命题/引理/推论/定义/例/注…），",
            "「原文页」是底本印刷页，与 PDF 页一致；「首句」由 `工程文件/tools/build_clauses.py`",
            "从 `源码/sections/*.tex` 自动抽取（截断 70 字，数学保留），不要手改本文件——",
            "重跑 `python 工程文件/tools/build_clauses.py --md` 覆盖。",
            "",
            "编号规则：`\\numthm{...}` 手写底本编号；底本未编号的条目（多见于 §1、§13 的注与例）",
            "记作「—」。§1 只有定理 1.1 一条，采用自动编号，抽取时补记。",
        ]
        with io.open(MD_OUT, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(head + lines) + "\n")
        print("wrote", MD_OUT)


if __name__ == "__main__":
    main()
