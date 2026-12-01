# -*- coding: utf-8 -*-
"""由 results.tsv 生成 资料卡/03-条款索引.md"""
import csv, io, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "资料卡", "03-条款索引.md")

SEC_TITLE = {
    "1": "归纳凝聚层",
    "2": "非诺特情形下的 IndCoh",
    "3": "基本函子性",
    "4": "IndCoh 从 QCoh 继承的性质",
    "5": "几乎有限型态射的 !-拉回函子",
    "6": "定理 5.2.2 的证明",
    "7": "最终余连接的、Gorenstein 与光滑态射",
    "8": "下降",
    "9": "Serre 对偶",
    "10": "预叠上的 IndCoh",
    "11": "Artin 叠上的 IndCoh",
}
SEC_PAGE = {"1": "13–17", "2": "18–21", "3": "22–35", "4": "36–46", "5": "47–58",
            "6": "59–71", "7": "72–83", "8": "84–88", "9": "89–99",
            "10": "100–109", "11": "110–123"}
TYPE_ZH = {"theorem": "定理", "proposition": "命题", "lemma": "引理",
           "corollary": "推论", "definition": "定义", "remark": "注"}
FILE_ZH = {
    "s02_sec1": "s02_sec1.tex", "s03_sec2": "s03_sec2.tex",
    "s04_sec3a": "s04_sec3a.tex", "s05_sec3b": "s05_sec3b.tex",
    "s06_sec4": "s06_sec4.tex", "s07_sec5a": "s07_sec5a.tex",
    "s08_sec5b": "s08_sec5b.tex", "s09_sec6": "s09_sec6.tex",
    "s10_sec7a": "s10_sec7a.tex", "s11_sec7b": "s11_sec7b.tex",
    "s12_sec8": "s12_sec8.tex", "s13_sec9": "s13_sec9.tex",
    "s14_sec10a": "s14_sec10a.tex", "s15_sec10b": "s15_sec10b.tex",
    "s16_sec11": "s16_sec11.tex",
}


def key(n):
    return [int(x) for x in n.split(".")]


def main():
    rows = list(csv.DictReader(io.open(os.path.join(HERE, "results.tsv"),
                                       encoding="utf-8"), delimiter="\t"))
    rows.sort(key=lambda r: key(r["编号"]))
    by = collections.OrderedDict()
    for r in rows:
        by.setdefault(r["编号"].split(".")[0], []).append(r)

    out = []
    out.append("# 03 条款索引\n")
    out.append("> 本表由 `工程文件/work/extract_results.py` 从 `源码/sections/*.tex` 自动抽取，"
               "共 **%d** 条带编号的陈述与定义；编号与底本一一对应（底本把段落、定义、定理、"
               "引理、命题、推论、注放在同一条编号流水线上，因此「编号—类型」的对应关系只能"
               "按本表逐条查）。\n" % len(rows))
    out.append("## 按节统计\n")
    out.append("| 节 | 节标题 | 底本页 | 条目数 | 定理 | 命题 | 引理 | 推论 | 定义 | 注 |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for s, rs in by.items():
        c = collections.Counter(x["类型"] for x in rs)
        out.append("| §%s | %s | p%s | %d | %d | %d | %d | %d | %d | %d |" % (
            s, SEC_TITLE.get(s, ""), SEC_PAGE.get(s, ""), len(rs),
            c["theorem"], c["proposition"], c["lemma"], c["corollary"],
            c["definition"], c["remark"]))
    out.append("\n## 逐条索引\n")
    out.append("| 编号 | 类型 | 底本页 | 源文件 | 首句（供定位，公式已删） |")
    out.append("|---|---|---|---|---|")
    for r in rows:
        first = r["内容首句"].replace("|", "\\|")
        if len(first) > 60:
            first = first[:60] + "…"
        out.append("| %s | %s | %s | `%s` | %s |" % (
            r["编号"], TYPE_ZH.get(r["类型"], r["类型"]), r["底本页"],
            FILE_ZH.get(r["文件"], r["文件"]), first))
    out.append("\n## 使用说明\n")
    out.append("- 想查某条结论的原文：先在本表定位**编号**，再按「源文件」打开对应 `.tex`，"
               "文件内以 `% pNNN` 注释标出底本页，可直接对页图核对。")
    out.append("- 首句里的公式被抽取脚本删掉了（只作定位线索，不能当陈述用）；"
               "**陈述本身以 `.tex` 与底本为准**。")
    out.append("- 正文引用这些条款时用底本编号（如「命题 5.2.2」），本译本不改编号，"
               "故与英文原文逐条互查。")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    io.open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print("wrote", OUT, len(rows), "rows,", len(by), "sections")


if __name__ == "__main__":
    main()
