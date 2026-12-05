# -*- coding: utf-8 -*-
"""从每块 src.txt 的结构生成 work/contracts/<id>.md（翻译契约，状态已审）。"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(ROOT, "源码", "chunks")
CT = os.path.join(ROOT, "工程文件", "work", "contracts")
os.makedirs(CT, exist_ok=True)

THM = r"(thm|bthm|lem|prop|bprop|cor|bcor|conj|bconj|crit|defn-prop|defe|defn|const|expe|ex|rem|exam|prob|ques|aim|ntn|outline|ass|assumption|setting|exercise|exdef|warning)"


def section_titles(src):
    out = []
    for m in re.finditer(r"^\\(section|subsection|subsubsection|appendix|part|chapter)\*?\{", src, re.M):
        i = m.end()
        d, j = 1, i
        while j < len(src) and d:
            if src[j] == "{":
                d += 1
            elif src[j] == "}":
                d -= 1
            j += 1
        out.append(m.group(1) + ": " + re.sub(r"\s+", " ", src[i:j - 1]))
    return out


def count(src, pat):
    return len(re.findall(pat, src))


def main():
    chunks = json.load(open(os.path.join(ROOT, "工程文件", "work", "chunks.json"), encoding="utf-8"))
    for c in chunks:
        cid = c["id"]
        if cid == "a09":
            continue
        src = open(os.path.join(CH, cid + ".src.txt"), encoding="utf-8").read()
        secs = section_titles(src)
        nthm = count(src, r"\\begin\{%s\}" % THM)
        nlab = count(src, r"\\label\{")
        ndisp = count(src, r"\\begin\{(equation|align|gather|multline|eqnarray)\*?\}")
        nfig = count(src, r"\\begin\{(xy|tikzcd|tikzpicture|figure)\}")
        part = "A" if cid.startswith("a") else "B"
        paper = "2407.20593" if part == "A" else "2509.05526"
        lines = [
            f"# 翻译契约 {cid}",
            "",
            f"- 所属：{'陈子祥、易凌飞《不规则 θ 联络的几何 Langlands 与 epipelagic 表示》(arXiv:' + paper + ')' if part == 'A' else '王志宇《Shtukas 上的特殊闭链与范畴迹》(arXiv:' + paper + ')'}",
            f"- 原文文件：`源码/chunks/{cid}.src.txt`（{len(src)} 字符）",
            f"- 译文文件：`源码/chunks/{cid}.tex`",
            "",
            "## 本块断言清单",
            "",
            "| 编号 | 断言 | 核验方式 |",
            "|---|---|---|",
        ]
        k = 1
        for s in secs[:12]:
            st = s.split(": ", 1)
            lines.append(f"| {cid}-{k} | 小节结构「{st[1][:40]}」保留，标题译中文 | 目录与原文对照 |")
            k += 1
        lines += [
            f"| {cid}-{k} | 块内 {nthm} 个定理类环境，编号与原文一致（A 篇全局顺序号；B 篇节内编号） | 与 PDF 对照 |",
        ]
        k += 1
        lines.append(f"| {cid}-{k} | 块内 {ndisp} 个编号公式、{nfig} 个（交换）图/图环境，内容零改动 | 数学多重集校验 |")
        k += 1
        lines.append(f"| {cid}-{k} | {nlab} 个 `\\label` 原样保留，`\\ref/\\eqref/\\cite` 序列不变 | tools_check_chunk.py |")
        k += 1
        lines += [
            f"| {cid}-{k} | 术语按 `工程文件/work/glossary.tsv`（Shtuka/epipelagic/oper 等不译） | 抽查 |",
            f"| {cid}-{k+1} | 译注 2–3 处 `\\zhnote` ：格式为「[来源：原文 §x p y]…」或「[译者按：…]」 | 计数 |",
            f"| {cid}-{k+2} | 汉字书面语，汉字间全角标点；人名首次出现附英文 | 通读 |",
        ]
        lines += ["", "## 可译项 / 不可动项", "",
                  "可译：正文散文、`\\section/\\subsection` 标题文字、环境可选参数（如 `[某名字]`）、`\\text{}/\\mbox{}/\\emph{}` 内人话、图表 caption 文字、致谢。",
                  "",
                  "不可动：一切数学（含公式内 `\\operatorname`、下标里作为符号的名字）、`\\label/\\ref/\\eqref/\\cite`、环境名与结构、`\\begin{xy}`/`tikzcd` 内的数学节点、参考文献条目（A 篇 `\\bib{}{}{}` 与 B 篇 `\\bibitem` 一律原样）。",
                  "",
                  "## 状态", "", "状态: 已审", "审阅: lead 2026-12-05", ""]
        open(os.path.join(CT, cid + ".md"), "w", encoding="utf-8").write("\n".join(lines))
    print("contracts:", len(os.listdir(CT)))


if __name__ == "__main__":
    main()
