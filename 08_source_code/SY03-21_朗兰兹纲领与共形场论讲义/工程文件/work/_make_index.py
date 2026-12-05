# -*- coding: utf-8 -*-
"""重建 资料卡/03-条款索引.md：节/小节/定理/译注 → 成品 PDF 页序。

页码来源：
  1. 节与小节：编译产物 `源码/mainzh.toc` 里的印刷页（精确）；
  2. 定理 / 引理 / 猜想：`源码/mainzh.aux` 的 \\newlabel（精确），label 的类别从 chunks 里反查；
  3. 印刷页 → PDF 页序：偏移量由 pdftotext 每页页眉的印刷页码取众数得到；
  4. 译注号：扫描 PDF 文本里的 `[译注 n.m]`。
用法：python _make_index.py
"""
import os, re, glob, collections, subprocess

def _find_root(d):
    for _ in range(6):
        if os.path.isdir(os.path.join(d, "源码")):
            return d
        d = os.path.dirname(d)
    return d

ROOT = _find_root(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, "成品", "SY03-21_朗兰兹纲领与共形场论讲义.pdf")
TXT = os.path.join(ROOT, "工程文件", "work", "_pdftext.txt")
TOC = os.path.join(ROOT, "源码", "mainzh.toc")
AUX = os.path.join(ROOT, "源码", "mainzh.aux")
PDFTOTEXT = r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdftotext.exe"

if not os.path.exists(TXT):
    subprocess.check_call([PDFTOTEXT, "-enc", "UTF-8", PDF, TXT])
pages = open(TXT, encoding="utf-8", errors="replace").read().split("\f")
NP = len([p for p in pages if p.strip()])

# 偏移：页眉上的印刷页码 vs 页序
offs = collections.Counter()
for i, p in enumerate(pages):
    for line in [x.strip() for x in p.split("\n") if x.strip()][:2]:
        m = re.fullmatch(r"(\d{1,3})", line)
        if m:
            n = int(m.group(1))
            if 1 <= n <= NP:
                offs[(i + 1) - n] += 1
            break
OFF = offs.most_common(1)[0][0] if offs else 0


def conv(pp):
    try:
        return int(pp) + OFF
    except Exception:
        return None


rows = []
for ln in open(TOC, encoding="utf-8"):
    m = re.search(r"\\contentsline\s*\{(section|subsection)\}\{\\toc(?:section|subsection)\s*\{[^{}]*\}?\{?\s*\{?([^{}]*)\}?\s*\{?(.*?)\}?\s*\}\{(\d+)\}", ln)
    if not m:
        continue
    kind = "节" if m.group(1) == "section" else "小节"
    num = m.group(2).strip()
    title = re.sub(r"\\[a-zA-Z]+\s*", "", m.group(3)).replace("{", "").replace("}", "").strip()
    if not title and num:
        title, num = num, "—"
    rows.append((kind, num, title, conv(m.group(4))))

envname = {"thm": "定理", "lem": "引理", "conj": "猜想"}
lab2env = {}
for f in sorted(glob.glob(os.path.join(ROOT, "源码", "chunks", "c*.tex"))):
    body = open(f, encoding="utf-8").read()
    for m in re.finditer(r"\\begin\{(thm|lem|conj)\}(.*?)\\end\{\1\}", body, re.S):
        lm = re.search(r"\\label\{([^}]*)\}", m.group(2))
        if lm:
            lab2env[lm.group(1)] = envname[m.group(1)]

thm, seen = [], set()
for ln in open(AUX, encoding="utf-8", errors="replace"):
    m = re.search(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}", ln)
    if not m:
        continue
    lab, num, pp = m.groups()
    name = lab2env.get(lab)
    if name and lab not in seen:
        seen.add(lab)
        thm.append((lab, name, num, conv(pp)))
thm.sort(key=lambda x: x[3] or 0)

zn = []
for i in range(9, len(pages)):
    for m in re.finditer(r"译注\s*(\d+)\.(\d+)", pages[i]):
        zn.append((m.group(1) + "." + m.group(2), i + 1))

L, A = [], None
A = L.append
A("# SY03-21 条款索引（中文成品 PDF 页码对照）\n")
A("> 用途：把原书的节、小节、定理与《译注》条目映射到**中文成品 PDF 的页序**"
  "（`成品/SY03-21_朗兰兹纲领与共形场论讲义.pdf`，共 %d 页）。" % NP)
A("> 页码口径：本表页码 = PDF 页序（第 1 页为封面）。印刷页码与 PDF 页序相差 **%d** 页"
  "（封面与前置页不占正文页码）。资料卡 `01-概念.tsv`/`02-命题.tsv` 的「原文页」是 arXiv 原书 128 页版页码，"
  "三者都不同，引用时请以本表为准换页。" % OFF)
A("> 生成方式：页码取自 LaTeX 的 `mainzh.toc` / `mainzh.aux`（精确），再按 offset 换算，"
  "不是猜的；译注号由 PDF 文本扫描得到。重建：`python 工程文件/work/_make_index.py`。\n")
A("## 一、节与小节\n")
A("| 类型 | 编号 | 标题 | 中文成品页 |")
A("| --- | --- | --- | --- |")
for kind, num, title, pg in rows:
    A("| %s | %s | %s | %s |" % (kind, num, title, pg if pg else "—"))
A("")
A("## 二、定理 / 引理 / 猜想\n")
A("> 原书 9 个定理（`thm`）、1 个引理（`lem`）、1 个猜想（`conj`）。`lem` 与 `thm` 共用计数器（原文即如此），"
  "所以引理占掉编号 2，定理编号为 1、3–10；猜想另计，为「猜想 1」。\n")
A("| 类型 | 编号 | label | 中文成品页 |")
A("| --- | --- | --- | --- |")
for lab, name, num, pg in thm:
    A("| %s | %s | `%s` | %s |" % (name, num, lab, pg if pg else "—"))
A("")
A("## 三、译注索引（版面可检出 %d 条；源文件 `zhunote` 共 47 条）\n" % len(zn))
A("> 引言里的注写作「译注 引言.n」，不在本表；以 `源码/chunks/*.tex` 为准。\n")
A("| 译注号 | 中文成品页 |")
A("| --- | --- |")
for a, p in zn:
    A("| %s | %d |" % (a, p))
A("")
A("## 四、其他条款\n")
A("- 公式：正文 100 个 `equation` 环境（原书 101 个，多出的 1 个在导言宏定义里），编号 `(节号.序号)`。")
A("- 参考文献：`thebibliography` 1 组（约 120 条），成品末段，条目保留英文不译。")
A("- 索引：正文 `\\index{}` 编译生成中文主题索引，排在参考文献之后。")
A("- 术语表：成品最后一段，97 条（`源码/front/terms.tex`）。")

out = os.path.join(ROOT, "资料卡", "03-条款索引.md")
open(out, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print("PDF 页", NP, "| offset", OFF, "| 章节条目", len(rows), "| 定理", len(thm), "| 译注", len(zn))
