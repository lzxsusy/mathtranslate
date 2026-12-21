#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write the 30 reviewed pre-translation contracts for SY02-223."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tools_prepare import CHUNKS  # noqa: E402

FOCUS = {
    "ch01": "从 Witten、Seiberg–Witten 到 N=2* 的动机；$X$ 的假设（光滑、紧致、定向、单连通、$b_2^+$ 正奇数）与四类紫外数据；非阿贝尔单极方程、模叠 $\\mathcal M_{k,\\nu,\\mathfrak s}$ 及生成函数的数学定义。",
    "ch02": "路径积分的度规依赖与周期点 $J$、BRST 反常；$b_2^+>1$ 与 $b_2^+=1$ 的公式结构；u-平面积分、背景 Spin$^c$ 耦合、单值性困难、全纯反常、mock 模性、与 VW/Donaldson–Witten 极限及 class S 展望；末尾约定说明。",
    "ch03": "§2 导言与场内容；纯 $SU(2)$ 与 $\\mathcal N=2^*$ 的 Seiberg–Witten 解、判别轨迹四点；预势 $\\mathcal F$、$a,a_D,\\tau$ 与低能耦合。",
    "ch04": "引力耦合 $A^\\chi B^\\sigma$ 与 $\\Omega$-背景；绕四个奇点的单值变换；单值变换对 $\\tau,v,\\xi$ 等耦合的作用。",
    "ch05": "耦合 $C$ 的 Jacobi 形式表达与展开；三种非阿贝尔秩一理论 $\\mathcal T_{SU(2)},\\mathcal T_{SO(3)_\\pm}$ 上的 $S$-对偶作用。",
    "ch06": "四维流形与相交格、$b_2^+$ 奇数的单连通流形；spin、Spin$^c$ 结构、$\\mathrm{Spin}^c(4)$ 与特征类。",
    "ch07": "拓扑扭曲：spin 情形 Donaldson–Witten 扭曲、伴随超多重态要求的一般 $\\mathrm{Spin}^c$ 扭曲与各场变换。",
    "ch08": "与 Vafa–Witten 扭曲之比较（ACS 典范 Spin$^c$、Nijenhuis 张量扰动）；瞬子与阿贝尔／非阿贝尔单极方程的虚拟维数及 Atiyah–Hitchin–Singer 指标。",
    "ch09": "Mathai–Quillen 形式；$\\mathcal N=2^*$ 拓扑路径积分的局域化、固定点方程与等变 Euler 类。",
    "ch10": "一般扭曲有效拉氏量；有效理论耦合背景 Spin$^c$ 结构；积去有质量模；低能光子通量求和 $\\Psi^J_{\\boldsymbol\\mu}$。",
    "ch11": "u-平面积分测度的明确表述；绕 $\\infty,u_1,u_2,u_3$ 的单值性检验；$N_f=0$ 极限。",
    "ch12": "点、曲面及接触项可观测量的定义；u-平面积分的正则化；用 Stokes 定理写成边界贡献。",
    "ch13": "§5 导言；$u\\to\\infty$ 及各 $u\\to u_i$ 边界处耦合与测度行为的渐近展开。",
    "ch14": "$\\Phi^J_{\\boldsymbol\\mu}$ 的周期性与 $S$-对偶关系。",
    "ch15": "对 $\\bar\\tau_{\\rm uv}$ 的全纯反常、$Q$-恰当项与非全纯贡献。",
    "ch16": "度规依赖与穿墙行为；不同周期点的差；爆破公式。",
    "ch17": "固定 $J$ 时分解 $\\Psi^J_{\\boldsymbol\\mu}$；奇数相交形式下 $u=\\infty$ 对 $\\Phi^J_{\\boldsymbol\\mu}$ 的贡献；Spin$^c$ 等于或不等于殆复结构的两类情形。",
    "ch18": "$\\mathbb P^2$ 上点可观测量的拓扑关联函数与表格；奇数相交形式下 $u_i$ 的贡献。",
    "ch19": "偶数相交形式、spin 四维流形、$\\boldsymbol k_m$ 为殆复结构时的求值；有理曲面（$\\mathbb P^2$、Hirzebruch 曲面）的 Vafa–Witten 配分函数回顾。",
    "ch20": "§7 导言；Seiberg–Witten 不变量与穿墙；尖点 $u_j$ 贡献的留数描述。",
    "ch21": "从 $\\Phi^J_{\\boldsymbol\\mu}$ 在 $u_j$ 的穿墙读出耦合 $\\mathcal A_j,\\dots,\\mathcal F_{\\boldsymbol\\mu,j}$ 与 $\\kappa_j$，确定各尖点贡献。",
    "ch22": "点亮／曲面／接触项可观测量进入 Seiberg–Witten 贡献；$S$-对偶的验证；$u_2,u_3,u_1$ 贡献约化到 $N_f=0$，对照 Witten 猜想。",
    "ch23": "与 Göttsche–Kool–Nakajima–Williams 工作的对照表与观察量公式比较。",
    "ch24": "class S 推广的定位；$d=4,\\mathcal N=2$ class S 理论的记号（穿刺、裤子分解、三叉理论等）。",
    "ch25": "一般 $d=4,\\mathcal N=2$ 理论的拓扑扭曲需要额外数据；class S 库仑分支积分的研究提议。",
    "ch26": "从六维 $X\\times\\Sigma$ 的张量多重态、四维约化和二维 $(0,2)$ 场论三个视角看同一候选配分向量，保留推测语气。",
    "ch27": "§9 的开放问题清单与致谢；各项均保留原文的开放性、资助致谢及人名。",
    "ch28": "附录 A：Eisenstein 级数、Dedekind eta、四个 Jacobi theta 函数、Appell–Lerch 和与双模形式的定义和性质。",
    "ch29": "附录 B：$u,\\Delta_{\\rm phys},da/du$ 闭式表达的推导；附录 C：殆复四维流形、典范丛分解与 $\\mathrm{Spin}^c$ 结构。",
    "ch30": "附录 D：长符号表；数学符号和表格结构原样，仅将说明性英文短语译为中文。",
}

by_id = {c[0]: c for c in CHUNKS}
plan = {c["id"]: c for c in json.loads((HERE / "chunks.json").read_text(encoding="utf-8"))}
assert set(FOCUS) == set(by_id)
out = HERE / "contracts"
for cid, a, b, topic in CHUNKS:
    c = plan[cid]
    n = b - a + 1
    extras = {
        "ch28": "源文全是公式与数学定义：公式、label、引用与符号照录，只译连接词、标题、说明句。",
        "ch30": "保留 `longtable`、每行 `&`、`\\\\`、`\\hline` 及所有数学；不要改列数或重排条目。",
    }.get(cid, "公式、编号、label、ref/eqref/cite、脚注标记、列表与表格结构逐字保留；只把自然语言译为中文。")
    text = f"""# 译前契约 {cid}（SY02-223）

- 块范围: 作者源 `2starUplane_v21arXiv.tex` 第 {a}–{b} 行（{n} 行，{c['chars']:,} 源字符）；对应 `源码/chunks/{cid}.tex`。
- 一句话主题: {topic}
- 本块断言清单（可独立检查的结论，一条一行）:
  - 原文自然语言全译、无整段漏译、无增译，保留原作者的情态、否定与条件范围。
  - {FOCUS[cid]}
  - {extras}
- 关键定义（本块涉及的核心概念；同步见 `work/definitions.tsv` 与 `glossary.tsv`）: 按本块主题取冻结表；新概念只写入本块 handoff，交 Lead 补录。
- 记号约定（易混、易漏）: 数学符号与作者宏照录（`\\CN`、`\\CM`、`\\CF`、`\\bfmu`、`\\fs` 等不改名）；wall-crossing=穿墙；mock=保留拉丁；almost complex structure=殆复结构（ACS）；monodromy=单值变换；Euler class/number/characteristic=Euler 类／数／示性数。
- 前提与依赖: 依赖前文低能解、耦合与几何记号；所有跨块引用以源 `label/ref/eqref/cite` 原样连接，由 `main.tex` 统一解析；不得自行补出前块缺失的公式或结论。
- 公式与图清单: 源块内全部数学环境、上下标、数组、矩阵、tikz/picture 图与表格逐字保留；源文件仅一张外部图 `fundgamma2F.pdf`；图注自然语言可译，图内标签一般照录。
- 明确不做的: 不补证、不删作者猜想／预期／批注、不擅改疑似笔误、不新增解释性正文或全局宏、不改他人块、不改共享文件、不做 git。
- 下游接口: 交回 `源码/chunks/{cid}.tex`（完整 UTF-8 中文译文）与 `工程文件/work/handoff/{cid}.md`；发现疑点、新术语、疑似笔误写入 handoff 由 Lead 归档。
- 状态: 已审
- 审阅: Lead 2026-12-21（译前冻结）
"""
    (out / f"{cid}.md").write_text(text, encoding="utf-8")
print("wrote", len(CHUNKS), "contracts")
