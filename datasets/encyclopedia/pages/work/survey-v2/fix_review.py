# -*- coding: utf-8 -*-
"""Apply review fixes B2/B3/B4/B5, S1-S6, M1-M8 (except B1 expansion + B6 regeneration)."""
import re, pathlib, sys

W = pathlib.Path(r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\datasets\encyclopedia\pages\work\survey-v2")
FILES = ["s0-guide.md", "s1-rosetta.md", "s2-statement.md", "s3-proof.md",
         "s4-physics.md", "s5-outlook.md",
         "appendix-a-chronology.md", "appendix-b-terms.md",
         "appendix-c-literature.md", "appendix-d-cards.md", "appendix-e-proof-map.md"]

misses = []

def sub(t, old, new, label):
    if old not in t:
        misses.append("MISS " + label)
        return t
    return t.replace(old, new)

def suball(t, old, new, label):
    if old not in t:
        misses.append("MISS " + label)
        return t
    return t.replace(old, new)

for name in FILES:
    p = W / name
    if not p.exists():
        continue
    t = p.read_text(encoding="utf-8")

    # ---------- global citation hygiene ----------
    t = t.replace("AGKRV", "AGKRRV")          # B3
    t = t.replace("ABCCCFGLRR", "ABCCFGLRR")  # B4
    # B5: F09 page citations 1010-14-15 -> p.14-15 ; 1010-11 -> p.11
    t = re.sub(r"1010–(\d+)–(\d+)", r"p.\1–\2", t)
    t = re.sub(r"1010–(\d+)(?!\d)", r"p.\1", t)
    # M6: markdown bracket abbreviations -> CJK citation brackets
    t = t.replace("[BZSV24] 与 [Gan]", "〔BZSV24；Gan〕")
    t = t.replace("[AGK`21]", "AGKRRV 2021")
    t = t.replace("[Gai08]、[CF21]、[CDR21]、[GL19a]", "〔Gai08；CF21；CDR21；GL19a〕")

    # ---------- per-file edits ----------
    if name == "s0-guide.md":
        # B1 pieces are inserted by a separate step; here fix M2/M5/M8 and version.
        t = sub(t,
            "凡本文出现「编者按：……」的地方，都是没有单一源文件可核的判断；凡引用，都尽量给到定理/定义编号，而不是只给页码。请把这两条当作阅读时的过滤器。",
            "凡本文出现「编者按：……」的地方，都是没有单一源文件可核的判断——能核的都已核掉，核不掉的会写明依据或标「作者判断」。引用规则是分层的：源文献有编号的给定理/猜想/定义编号；BZ26 这类没有编号定理的综述给「§ + 页码」；其余给节 + 页。请把这两条当作阅读时的过滤器。",
            "s0 M5")
        t = sub(t,
            "  - W08/F09：中译注本与 `ggl_文献库/txt/38/` 的印刷页（F09 为 `1010–NN`）。",
            "  - W08：原文 PDF 页（p.1–15）；F09：印刷页记作 `1010–NN`，正文引用写 `p.NN`（例：`〔F09 §5.2, p.17〕`）。",
            "s0 M8")
        t = sub(t,
            "- 本页版本：v2.0.0（2026-11-28 起笔，替换 v1.0.1）。底本：",
            "- 本页版本：v2.0.1（2026-11-28；同日 2.0.0 首发后按独立审稿意见修订：扩写导读、统一简称与页码规范、补全二级文献表、修复附录 D 公式）。底本：",
            "s0 version")
        t = t.replace("- 写作方式：四个智能体严格顺序接力（§1–§2 → §3 → §4 → §5），每棒由主编审校后放行；不是并行起草再统稿。这一流程本身记录在工作目录的 `README.md`。\n", "")
        t = t.replace("\n\n\n### 0.7 版本", "\n\n### 0.7 版本")

    elif name == "s1-rosetta.md":
        t = sub(t,
            "数域情形连第一层都只有猜想；几何情形第一、二层由谱作用与范畴等价回答",
            "对一般 $G$，数域情形连第一层都只有猜想（$\\mathrm{GL}_1$ 即类域论，$\\mathrm{GL}_2$ 已有大量已证情形）；几何情形第一、二层由谱作用与范畴等价回答",
            "s1 S1")
        t = sub(t,
            "存在一个在 $\\mathbb{C}$ 上参数化 $\\mathrm{Spec}(\\mathbb{Z})$ 上 $\\hat G$-局部系统的叠",
            "存在定义在 $\\mathbb{C}$ 上、参数化 $\\mathrm{Spec}(\\mathbb{Z})$ 上 $\\hat G$-局部系统的叠",
            "s1 S4")
        t = sub(t,
            "就等价于给 $\\mathbb{C}_t$ 上的一个代数族",
            "就等价于给 $\\mathbb{C}_t$（即 $\\mathbb{A}^1_t$；BZ26 用 $\\mathbb{C}_t$ 记 $t$-轴）上的一个代数族",
            "s1 S5")
        t = sub(t,
            "（I、II 在 5 月，III–V 在 9 月；SCH26 按发表年引作 2025b/2024/2024/2024/2026）",
            "（I、II 在 5 月，III–V 在 9 月；据 SCH26 参考文献表，五篇依次引作 2025b/2024/2024/2024/2026）",
            "s1 M3")
        t = sub(t,
            "Hausel–Thaddeus 与 Donagi–Pantev 发现",
            "Hausel–Thaddeus 与 Donagi–Pantev（DP12，Donagi–Pantev 2012）发现",
            "s1 DP12")

    elif name == "s2-statement.md":
        t = sub(t,
            "关于亏格的提醒：主定理的已有证明要求 $g_X>1$（个别 $G$ 的情形另作处理），$g=0,1$ 需要单独讨论；这不是陈述本身的限制，而是证明技术（Kac–Moody 局部化、Eisenstein 归纳）的前提。引用定理时若底曲线亏格不满足，应说明是特例或退化情形（编者按：此范围据五部曲的适用范围说明）。",
            "关于亏格的提醒：定理 2.11 与 2.12 的**陈述本身不限亏格**；证明的关键步骤有额外假设——§4 的局部系统几何排除 $\\mathbb{P}^1$ 并要求 $g\\ge 1$，§9 的 Whittaker 显式化要求 $g\\ge2$，§12 的尖点收口至少要求 $g\\ge2$ 且排除 $g=2$、$G=A_1$ 的情形〔据 SCH26 §4 p.23、§9 p.41–42、§12 p.52 转述〕。引用定理时若底曲线亏格不满足，应说明是特例或退化情形。",
            "s2 S2")
        t = sub(t,
            "| 半单性 | 函数域版本假设 $G/\\mathbb{F}_q$ 分裂、半单、单连通；几何陈述取约化群（编者按：范围假设据 SCH26 假设 1.1 与 CL23 的几何陈述） | SCH26 假设 1.1 p.3；CL23 主定理 p.76 |",
            "| 群假设 | 函数域版本假设 $G/\\mathbb{F}_q$ 分裂、单连通（SCH26 假设 1.1 原文未要求半单）；几何陈述取约化群（据 CL23 的几何陈述） | SCH26 假设 1.1 p.3；CL23 主定理 p.76 |",
            "s2 M7")
        t = sub(t,
            "de Rham 侧则是一个 $\\mathbb{C}^{g}$-丛 over $\\mathrm{Jac}(X)$（普遍向量扩张），即 Serre 的非仿射曲面在 $g=1$ 的推广〔BZ26 §2.3 p.11；SCH26 注 6.1 p.34–35〕。",
            "de Rham 侧则是 $\\mathrm{Jac}(X)$ 上的一个 $\\mathbb{C}^{g}$-丛（纤维是 $H^{0}(X,\\Omega^{1}_{X})$）；$g=1$ 时它就是 BZ26 所说的 Serre 复曲面（$\\mathbb{C}$-丛 over 椭圆曲线，复维 $2$）〔BZ26 §2.3 p.11；SCH26 注 6.1 p.34–35〕。",
            "s2 S3")
        t = sub(t,
            "（编者按：这个「只有曲线才光滑」的观察，是几何 Langlands 只能活在曲线上的技术根源之一）",
            "（这是几何 Langlands 只能活在曲线上的技术根源之一：底空间必须一维，$H^{2}$ 才自动为零。）",
            "s2 M1a")
        t = sub(t,
            "（编者按：另需注意「左完备化」指相对 t-结构的左完备化，不是 Ind-完备化，二者不可混）",
            "",
            "s2 M1b")

    elif name == "s3-proof.md":
        # S6: empty-group superscript in Whittaker notation
        t = t.replace("\\backslash{}^\\psi", "\\backslash^{\\psi}")
        t = sub(t,
            "| Dolbeault | 一般位置已证，整体开放 | 一般位置由 DP12 处理 | 〔BZ26 §6.0.4 p.27〕 |",
            "| Dolbeault | 一般位置已证，整体开放 | 一般位置由 DP12（Donagi–Pantev 2012）处理 | 〔BZ26 §4.1 p.19；§6.0.4 p.27〕 |",
            "s3 M4")
        t = sub(t,
            "它的来源是 ABCCFGLRR 2024 的定理 0.1.2",
            "它的来源是 ABCCFGLRR 2024 的定理 0.1.2（该编号见 SCH26 定理 11.4 的归属说明）",
            "s3 B4note")
        t = sub(t, "（编者按：以下为直观解释）", "（以下是一种直观解释）", "s3 M1c")
        t = sub(t,
            "（编者按：这是把 Beilinson–Drinfeld 的标准局部形式按上述 $\\Theta$-扭写出来的计算，不是 SCH26 的原文）",
            "（这是把 Beilinson–Drinfeld 的标准局部形式按上述 $\\Theta$-扭写出来的计算，不是 SCH26 的原文）",
            "s3 M1d")

    elif name == "s5-outlook.md":
        t = sub(t,
            "| 正特征 · 一般 $p$ | 部分 | 〔BZ26 §6.1.2 p.29〕 | GR25 从特征 0 推出非分歧猜想的「一大部分」 |",
            "| 正特征 · 一般 $p$ | 部分 | 〔BZ26 §6.1.2 p.29〕 | Gaitsgory–Raskin 2025（GR25）从特征 0 推出非分歧猜想的「一大部分」 |",
            "s5 GR25")
        t = t.replace("[BZSV24] 与 [Gan]", "〔BZSV24；Gan〕")
        t = t.replace("[AGK`21]", "AGKRRV 2021")
        t = t.replace("[Gai08]、[CF21]、[CDR21]、[GL19a]", "〔Gai08；CF21；CDR21；GL19a〕")

    elif name == "appendix-a-chronology.md":
        t = t.replace("GR 2025a，arXiv:2508.02237", "GR25，arXiv:2508.02237")

    elif name == "appendix-c-literature.md":
        t = sub(t,
            "| 抽取文本 `ggl_文献库/txt/38/p001.txt`–`p032.txt`（印刷页 1010–NN） | 印刷页 1010–NN |",
            "| 抽取文本 `ggl_文献库/txt/38/p001.txt`–`p032.txt`（印刷页 1010–NN） | 印刷页记作 1010–NN；正文引用写 p.NN |",
            "appendix C F09")

    p.write_text(t, encoding="utf-8")

print("MISSES:", len(misses))
for m in misses:
    print(" ", m)
