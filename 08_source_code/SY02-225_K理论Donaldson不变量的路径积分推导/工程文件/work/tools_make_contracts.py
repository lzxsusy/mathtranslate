#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write the 49 reviewed pre-translation contracts for SY02-225 (Lead, before first chunk)."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tools_prepare import CHUNKS  # noqa: E402

plan = {c["id"]: c for c in json.loads((HERE / "chunks.json").read_text(encoding="utf-8"))}
assert len(CHUNKS) == 49 and set(plan) == {c[0] for c in CHUNKS}

# 人审要点：每块读原文摘录首尾、标题与主题后写下的验收焦点（不是译文）。
FOCUS = {
    "ch01": "五维 N=1 SU(2) SYM 的动机；K 理论 Donaldson 不变量、部分拓扑扭曲、R-展开系数与 Witten/L² 指标；混合 Chern–Simons 项、整体反常、瞬子数对称性与反常抵消条件；U-平面与局域化两条路线。",
    "ch02": "U-平面积分计算路线：SW 几何、库仑分支、周期点 J、测度、全纯反常、穿墙及 b2+ 分情况；等变局域化与有限维库仑分支积分；作者明示的围道谜题与 CP2 数值结果。",
    "ch03": "综述收束：局域化导出的围道谜题、已知薄弱环节、CP2 等变显式结果与数值表预告；瞬子粒子的量子地位；开放方向；附录导览；致谢与资助、作者声明。",
    "ch04": "§2 导言；五维 N=1 SYM 在定向五维流形上的场、作用量与超对称；R4×S1 上的真空模空间、单极子/dyon 坐标、U 序参量、SQM 量子化。",
    "ch05": "低能有效预势及四维/五维极限；五维 SW 曲线与微分、BPS 质量公式与耦合；公式密集，逐符号照录。",
    "ch06": "SW 曲线的模参数化、重要耦合 C、四维极限的周期与耦合；保持 q、u、a、a_D、τ 与作者宏。",
    "ch07": "四维有效理论的 BPS 态与谱、耦合和周期的显式展开；Remark 与脚注全译；不把单值变换与单值性混同。",
    "ch08": "U-平面的对称性、一形式对称性在周期上的作用、U=∞及 U1..U4 各尖点的单值变换；显式矩阵/参数变换照录。",
    "ch09": "电荷、BPS 箭图、U-平面的模参数化；图 2–3 的 caption/标签译法；图文件由 refs 统一引用。",
    "ch10": "§3 部分拓扑扭曲：沿 X 的 Donaldson–Witten 荷、扭曲场与超对称变换；说明只沿 X 扭曲而非全五维拓扑理论。",
    "ch11": "§4 导言、部分扭曲理论配分函数；沿 X 的万有丛/集体坐标约化到 SQM、整体反常条件；保持手征旋量指标与 w2(P),w2(X) 记号；块内有作者脚注。",
    "ch12": "背景通量诱导的“线丛” L^(I)、其平方与反常；反常抵消条件及 Remarks，注意 scare quotes 的引号语义。",
    "ch13": "配分函数与 SQM Witten 指标、L²-指标；R-展开系数；其他可观测量；点/曲面/接触项与生成函数关系。",
    "ch14": "§5 U-平面积分导言与扭曲理论有效作用量；测度、耦合、作用量展开；保留 \be/\ee 等作者宏。",
    "ch15": "§5.2–5.3 被积函数各构件 C_II,C_IK,C_KK,ν_R,Ψ^J_μ 与单值性；三种通量情形；\paragraph 段首小标题文字须译；列表与公式照录。",
    "ch16": "一形式对称性使 U-平面积分消失；两种定义（形式 R-展开、固定 R）的导言与公式；保持 R 与 \CR 区别。",
    "ch17": "哪种定义正确；对 \bar R 的独立性；形式求值；穿墙导言与弱耦合尖点穿墙、Remark；不替作者解决开放问题。",
    "ch18": "强耦合尖点穿墙；CP1×CP1 特例；Remarks；所有结论保留条件与符号。",
    "ch19": "§6 CP2 直接求值、Remarks、与 Göttsche–Nakajima–Yoshioka 比较；注意公式编号引用与级数系数。",
    "ch20": "Manifolds with b2^->0；保持上标 \pm、b2^\pm 与公式方向；短块仍全译。",
    "ch21": "§7 b2+>1 SW 贡献导言；穿墙与 SW 贡献；强耦合尖点 U1..U4 的普遍形式、完整配分函数、与 Göttsche–Kool–Williams 比较。",
    "ch22": "§8 E1 超共形场论导言；U-平面积分；CP2 求值；表 1 的 caption 与表项说明；表内外公式/数值一律照录。",
    "ch23": "§8.3 E1 情形的穿墙与 Seiberg–Witten 贡献；保留作者对 SW 不变量推广的表述与条件。",
    "ch24": "§9 超对称局域化导言；环面 Kähler 曲面上的超对称变换与拓扑扭曲；等变参数、固定点、向量场与手征旋量记号。",
    "ch25": "§9.1.2 BPS 构型；局域化节标题；BPS 方程、模空间与边界条件；不删作者对退化/奇异性的说明。",
    "ch26": "§9.2.1 将配分函数化为有限维积分；§9.2.2 被积函数奇点结构与积分正则化；§9.3 导言与微扰贡献。",
    "ch27": "§9.3.2 瞬子贡献、§9.3.3 全配分函数、§9.3.4 非等变极限与 Remark；Nekrasov 配分函数、极点/零点相关表达式密集。",
    "ch28": "§9.4 围道与穿墙；各种围道变形、留数/阶跃函数；保留 contour=围道与 puzzle 相关语气。",
    "ch29": "§9.5 从环面局域化到 U-平面积分；长推导与围道对应；不把 → 改成未经证明的等价。",
    "ch30": "§9.6 Puzzle；作者列出看似自然定义导致的矛盾与推理链中已知弱点；保留不确定性、不替作者宣布已解。",
    "ch31": "§9.7 CP2 等变局域化；表 2–4 数值、caption、说明与公式；只译文字，表格 &、\\\\、数值与小数量级原样。",
    "ch32": "§10 Moving Forward 四个方向；各方向保留推测/预期语气；末尾 \appendix 命令不得遗漏或移动。",
    "ch33": "附录 A Spinor Conventions；旋量/γ 矩阵/度规约定；公式、编号与符号原样。",
    "ch34": "附录 B Modular Forms：Jacobi theta series 与 Appell–Lerch 和；标题、定义与恒等式照录。",
    "ch35": "附录 C 四维 N=2 SU(2) SYM 的 SW 解；含一张图 fundgamma04 的 caption；周期与特殊坐标照录。",
    "ch36": "附录 D 序参量 U 的精确结果；级数、u、a、τ 的展开与公式照录。",
    "ch37": "附录 E Polylogarithm；多对数/二重对数定义、分支与函数方程；保持人名与符号。",
    "ch38": "附录 F CP2 的 K 理论 Donaldson 不变量：从 Göttsche–Nakajima–Yoshioka 到 U-平面求值；长而密集的模形式恒等式，公式和引用保真。",
    "ch39": "附录 G Expansions Near The Cusps；U1,U2,U3 尖点展开；保留各渐近符号与系数。",
    "ch40": "附录 H Monopole Equations；扰动 SW 方程物理推导、背景通量下多单极子方程与 Remark；公式与脚注全译。",
    "ch41": "附录 I Toric Geometry：Cones And Fans、生成向量/对偶锥性质、Construction Of Toric Surface、Torus Action、Divisors；保留 \paragraph 与列表结构。",
    "ch42": "附录 I.5 Fluxes 与 CP2 示例；与环面几何、除子、上同调有关的符号密集，公式照录。",
    "ch43": "附录 J Toric Localization And K-theoretic Instanton Partition Functions；环面局部化与 Hilbert 概形；长公式和求和指标保真。",
    "ch44": "附录 K 导言与 K.1 Poles And Zeros（C2×S1 与 X×S1）；极点/零点、留数约定与公式。",
    "ch45": "附录 K.2 5d SU(2) Abstruse Duality 与 K.3 Residue Reduction 开头、留数性质；Abstruse Duality 首现括注英文；公式极密，逐符号。",
    "ch46": "附录 K.3 对所有极点求和、对半数极点求和；长而密的留数恒等式、求和指标与分支约定；绝不能自行化简公式。",
    "ch47": "附录 K.3 插入 Heaviside 阶跃函数；保留阶跃函数、极点贡献、留数符号与公式环境。",
    "ch48": "附录 L Supersymmetric Quantum Mechanics In Ω-background；推导约化与等变指标，保留作者公式和说明。",
    "ch49": "附录 M Donaldson μ-map；定义、映射与公式，短块不得漏段。",
}
assert set(FOCUS) == set(plan)
(HERE / "contracts").mkdir(exist_ok=True)
for cid, a, b, topic in CHUNKS:
    c = plan[cid]
    n = b - a + 1
    extra = ""
    if cid in ("ch19", "ch22", "ch31"):
        extra = " 图/表的 caption 可译，name/label/列格式/&/\\\\/数值与全部数学不可改；图文件已复制入 figures。"
    elif cid in ("ch15", "ch41"):
        extra = " 原稿的 \\paragraph{...} 段首标题保留命令，只译花括号内自然语言。"
    text = f"""# 译前契约 {cid}（SY02-225）

- 块范围: 作者源 `K-DW.tex` 第 {a}–{b} 行（{n} 行，{c['chars']:,} 源字符）；摘录 `工程文件/work/excerpts/{cid}.tex`；产出 `源码/chunks/{cid}.tex`。
- 一句话主题: {topic}
- 本块断言清单（可独立检查的结论，一条一行）:
  - 原文自然语言全译、无整段漏译、无增译；保留原作者的情态、否定、条件范围、限定语、脚注、致谢与幽默。
  - {FOCUS[cid]}
  - 公式、编号、`\\label`、`\\ref`/`\\eqref`/`\\cite`、环境、列表、表格结构逐字保留；只把自然语言译为中文。{extra}
- 关键定义（本块涉及的核心概念；同步见 `work/definitions.tsv` 与 `glossary.tsv`）: 按主题查冻结表；新概念只写 handoff，交 Lead 补录，译手不改共享表。
- 记号约定（易混、易漏）: 作者数学宏照录（`\\CN`、`\\CR`、`\\CF`、`\\BF`、`\\bfmu`、`\\bfn_I`、`\\bfn_K`、`\\SU` 等不改名、不展开、不重排）；$R$ 与 `\\CR` 区分；U-plane=U-平面（大写）；instanton=瞬子；wall-crossing=穿墙；monodromy=单值变换，single-valuedness=单值性；localization=局域化。
- 前提与依赖: 依赖前文 SW 几何、U-平面数据、模形式或环面几何记号；跨块引用以源 label/ref/eqref/cite 原样连接，由 main.tex 统一解析；不自行补出前块缺失的公式或结论。
- 公式与图清单: 源块内全部数学环境、上下标、数组、矩阵、tikz/picture 图与表格逐字保留；图文件名 ``includegraphics`` 路径不改；图注自然语言可译，图内标签一般照录。
- 明确不做的: 不补证、不删作者猜想／预期／批注、不擅改疑似笔误、不新增解释性正文或全局宏、不改他人块、不改共享文件、不做 git。
- 下游接口: 交回 `源码/chunks/{cid}.tex`（完整 UTF-8 中文译文）与 `工程文件/work/handoff/{cid}.md`（范围、完成声明、术语/疑点/重点 QA 位置）；不抄译文。
- 状态: 已审
- 审阅: Lead 2026-12-22（译前通读、术语冻结、分块边界核对后签字）
"""
    (HERE / "contracts" / f"{cid}.md").write_text(text, encoding="utf-8")
print("wrote", len(CHUNKS), "contracts")
