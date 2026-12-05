# -*- coding: utf-8 -*-
"""SY02-100: 生成 源码/ 下的前导区支撑文件。

从 source/ 的 arXiv 电子版原始文件里取出 sty 与文献，做**只为编译服务**的补丁
（不碰任何数学内容），放到 源码/preamble/ 与 源码/ 下：

  preamble/ulthiel.sty     第一篇的类样式：去 mmap/ngerman/amsaddr/pdftex 驱动、
                           去 AtEndDocument 自动印文献、定理环境名与 autoref 名中文化
  preamble/Pakete.sty      第二篇的宏包集：去 amsaddr、定理环境名中文化
  preamble/Befehle.sty     第二篇记号宏（原样拷贝）
  preamble/dynkin-diagrams.sty / calrsfs.sty   本机 MiKTeX 缺包，取自 CTAN
  main.bbl                 第一篇 biblatex 文献库（biber 产物，直接供 biblatex 读取）
  refs2.tex                第二篇 thebibliography 环境（从 amsalpha 的 .bbl 摘出）
"""
import io, os, re, shutil, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "source"
OUT = ROOT / "源码"
PRE = OUT / "preamble"

NAMES1 = {
    "Theorem": "定理", "Proposition": "命题", "Lemma": "引理", "Corollary": "推论",
    "Definition": "定义", "Example": "例", "Exercise": "练习", "Remark": "注",
    "Caution": "注意", "Conjecture": "猜想", "Construction": "构造",
}
NAMES2 = {
    "Theorem": "定理", "Main Theorem": "主定理", "Example": "例", "Definition": "定义",
    "Lemma": "引理", "Proposition": "命题", "Corollary": "推论", "Conjecture": "猜想",
    "Remark": "注",
}


def rd(p):
    return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")


def wr(p, t):
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)


def localize_thm(text, names):
    """把 \\newtheorem 的显示名与 \\...autorefname 换成中文，随后补 autorefnameplural。"""
    seen = []

    def repl(m):
        head, name, tail = m.group(1), m.group(2).strip(), m.group(3)
        if name in names:
            seen.append((m.group(0), name))
            return head + names[name] + tail
        return m.group(0)

    text = re.sub(r"(\\newtheorem\*?\{[^}]*\}(?:\[[^\]]*\])?\{)([^}]*)(\})", repl, text)

    def repl2(m):
        cmd, name = m.group(1), m.group(2).strip()
        new = names.get(name)
        if new is None:
            return m.group(0)
        return "\\providecommand*{\\%s}{%s}\n\\providecommand*{\\%splural}{%s}" % (
            cmd, new, cmd, new)

    text = re.sub(r"\\providecommand\*\{\\([A-Za-z]*autorefname)\}\{([^}]*)\}", repl2, text)
    return text


def main():
    PRE.mkdir(parents=True, exist_ok=True)

    # ---------- 第一篇 ulthiel.sty ----------
    s = rd(SRC / "tex_a" / "ulthiel.sty")
    s = s.replace("\\RequirePackage[utf8]{inputenc}\n", "")          # xelatex 自带 UTF-8
    s = s.replace("\\RequirePackage[noTeX]{mmap}\n", "")             # 本机缺包，仅影响数学复制映射
    s = s.replace("\\RequirePackage[T1]{fontenc}\n", "")             # xelatex 用 fontspec，T1 会让 – — 缺字
    s = s.replace("\\RequirePackage[ngerman, american]{babel}",
                  "\\RequirePackage[american]{babel}")
    s = s.replace("\\PassOptionsToPackage{pdftex,unicode,pdfusetitle}{hyperref}",
                  "\\PassOptionsToPackage{unicode,pdfusetitle}{hyperref}")
    s = s.replace("    \\RequirePackage[foot]{amsaddr}\n", "")        # 本机缺包，amsart 本来就有 address
    s = s.replace("""  \\AtEndDocument{
    %\\printbibliography[heading=bibintoc]
    \\printbibliography
  }""", "  % 由 main.tex 显式 \\printbibliography（合译卷中途出文献）")
    s = localize_thm(s, NAMES1)
    s = s.replace("\\renewcommand{\\chapterautorefname}{Chapter}",
                  "\\renewcommand{\\chapterautorefname}{第}")
    s = s.replace("\\renewcommand{\\sectionautorefname}{Section}",
                  "\\renewcommand{\\sectionautorefname}{\\S}")
    s = s.replace("\\renewcommand{\\subsectionautorefname}{Section}",
                  "\\renewcommand{\\subsectionautorefname}{\\S}")
    s += """
%==== 数译补丁（2026-12-05）：中文无复数，\\Autoref 的多引用不要加 s ====
\\providecommand*{\\sectionautorefnameplural}{\\S}
\\providecommand*{\\subsectionautorefnameplural}{\\S}
"""
    wr(PRE / "ulthiel.sty", s)

    # ---------- 第二篇 Pakete.sty / Befehle.sty ----------
    p = rd(SRC / "tex_b" / "preamble" / "Pakete.sty")
    p = p.replace("\\usepackage[foot]{amsaddr}\n", "")               # 本机缺包
    p = localize_thm(p, NAMES2)
    p = p.replace("\\usepackage{hyperref}", "\\usepackage{hyperref}\n"
                  "\\providecommand*{\\thmnautorefname}{定理}")
    wr(PRE / "Pakete.sty", p)
    shutil.copyfile(SRC / "tex_b" / "preamble" / "Befehle.sty", PRE / "Befehle.sty")

    # ---------- 本机 MiKTeX 缺的两个包（CTAN 取回） ----------
    for src, dst in [(SRC / "vendor" / "dynkin-diagrams.sty", PRE / "dynkin-diagrams.sty"),
                     (SRC / "vendor" / "calrsfs.sty", PRE / "calrsfs.sty")]:
        if src.exists():
            shutil.copyfile(src, dst)
        else:
            print("!! 缺文件:", src)

    # ---------- 文献 ----------
    shutil.copyfile(SRC / "tex_a" / "lusztig.bbl", OUT / "main.bbl")
    bbl2 = rd(SRC / "tex_b" / "main.bbl")
    i, j = bbl2.index("\\begin{thebibliography}"), bbl2.index("\\end{thebibliography}")
    j = bbl2.index("\n", j) + 1
    wr(OUT / "refs2.tex", "% 第二篇参考文献（由 amsalpha 的 .bbl 摘出，条目零改动）\n"
       + bbl2[i:j])
    print("OK  ->", PRE)
    for f in sorted(os.listdir(PRE)):
        print("   ", f)
    print("   main.bbl, refs2.tex")


if __name__ == "__main__":
    main()
