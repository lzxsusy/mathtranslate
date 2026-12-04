# -*- coding: utf-8 -*-
"""填 SY02-88 的 19 张译前契约（每块的接口先定死）。"""
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
CD = os.path.join(ROOT, "工程文件", "work", "contracts")

DATA = {
"w01": dict(
 theme="Maschke/Weyl 半单性→特征 p 失效→IC 层与分解定理→奇偶层与 p-典范基的全文路线",
 asserts=["Maschke 定理：特征 0 有限群表示半单；Weyl 定理：紧 Lie 群有限维表示半单",
          "模表示论中半单性失效；IC 层与 KL 猜想把特征公式编码为 Schubert 簇的 IC 数据",
          "分解定理等价于某种隐藏的半单性（Maschke 是其有限态射特例）",
          "特征 p 下分解定理对 Bott–Samelson 解消失效，导致 Lusztig/James 猜想的反例",
          "奇偶层与 p-典范基被视为「更深一层的半单性」；模 Koszul 对偶仍成立"],
 notes="Z 系数、特征 p、IC 数据、p-典范基首次出现；三节结构（§2 分解定理与奇偶层、§3 Hecke 范畴、§4 Koszul 对偶）",
 deps="无；全卷起点",
 figs="无编号公式；仅有文字引用 \\cite",
 notdo="不展开 KL 猜想的证明、不引入 Soergel 双模细节",
 downstream="给出后文所有术语的中文首次定名"),
"w02": dict(
 theme="Weil 猜想把 Frobenius 特征值/权与上同调联系起来，分解定理给出正向像的半单分解",
 asserts=["Weil 猜想：Frobenius 特征值绝对值与权的关系；Weil II 的权滤过",
          "分解定理：特征 0 系数下有界可构造复形的正向像同构于 IC 层带平移的直接和",
          "相对 Hard Lefschetz 与分解定理的等价形式",
          "分解定理 ⇒ IC 数据可由解消计算"],
 notes="\\Bbbk 为域； parity 记号首次出现；上同调平移 [n] 与 Tate 扭 (n)",
 deps="承接 w01 的 IC 层语言",
 figs="主要结果是定理环境与若干交换图（xy），照抄",
 notdo="不证明分解定理本身",
 downstream="为 w03 的奇偶层定义提供 parity vanishing 的动机"),
"w03": dict(
 theme="奇偶层：以逐层奇偶消没替代 IC 层，在特征 p 下仍良定义",
 asserts=["奇偶层定义：每点茎的上同调按轨道奇偶性消没的 Z-分次复形",
          "若奇偶层存在且上同调自由，则它同构于 IC 层（适当平移）",
          "奇偶性与相交形式：JMW 用相交形式判定奇偶层是否存在",
          "奇偶层在解消下可计算：Bott–Samelson 解消给出奇偶层"],
 notes="parity（奇偶）与 perverse（反常）区分；\\ic 记号；上同调次数",
 deps="承接 w02 的分解定理",
 figs="定义与命题环境；无图",
 notdo="不讨论 p-典范基",
 downstream="w04 给出例子；w05 用奇偶层构造 Hecke 范畴"),
"w04": dict(
 theme="奇偶层的例子，以及特征 p 下分解定理失效的具体计算",
 asserts=["旗簇/环面簇上奇偶层与 IC 层重合的判据",
          "例：P^1、toric 曲面、Grassmann 簇上的奇偶层",
          "特征 p 下 Bott–Samelson 解消的正向像出现非半单现象（Example KS）",
          "上述现象是 p-典范基偏离 KL 基的几何来源"],
 notes="例子中的编号 \\ref{ex:KS} 等保持",
 deps="依赖 w03 的定义",
 figs="例子中的层复形与分解图，照抄",
 notdo="不做一般性证明",
 downstream="为 w05–w08 的 Hecke 范畴与 p-典范基提供动机"),
"w05": dict(
 theme="Hecke 代数与 Hecke 范畴的几何化身（奇偶层 + 卷积）",
 asserts=["Hecke 代数：生成元 T_s、二次关系 (T_s-q)(T_s+1)=0、辫关系",
          "几何化身：旗簇上的 W-等变奇偶层，卷积给出幺半结构",
          "Hecke 范畴的 Grothendieck 群同构于 Hecke 代数（适当完备化）",
          "与 Soergel 双模范畴的等价（Soergel 定理）"],
 notes="q 与 v 的关系；\\HC 记号；反球/球首次提及",
 deps="需要 w03–w04 的奇偶层",
 figs="Hecke 代数生成元图、卷积图，照抄",
 notdo="不展开图解化身（留给 w06–w07）",
 downstream="w06 起转入生成元与关系"),
"w06": dict(
 theme="分解定理在 Hecke 范畴中的角色，以及图解表述的生成元与关系（前半）",
 asserts=["Hecke 范畴的几何定义依赖分解定理；特征 p 下需奇偶层替代",
          "图解表述：红点、合并、分裂、2m 价着色顶点作为生成元",
          "关系：幺半单位、自然性、双辫关系、Zamolodchikov 关系",
          "Elias–Williamson 定理：图解范畴同构于几何 Hecke 范畴"],
 notes="\\HC 与 \\DC 记号；着色顶点 m_{st}；红/蓝/绿三色约定",
 deps="承接 w05 的几何化身",
 figs="大量 TikZ/xy 生成的 Soergel 图，全部照抄，不裁图",
 notdo="不翻译注释掉的旧图（% 行）",
 downstream="w07 续完关系列表"),
"w07": dict(
 theme="图解 Hecke 范畴关系表的后半与 Elias–Williamson 等价定理的陈述",
 asserts=["剩余关系（needle、barbell 等）的图解形式",
          "Elias–Williamson：生成元与关系给出 Hecke 范畴的完全表述",
          "注记：Soergel 双模是证明该定理的工具"],
 notes="注释块中的旧图不译；关系编号保持",
 deps="依赖 w06",
 figs="TikZ 图，照抄",
 notdo="不重复 w06 已给的关系",
 downstream="w08 转入球模与 p-典范基"),
"w08": dict(
 theme="球模/反球模及其范畴化；p-典范基的定义与基本性质",
 asserts=["球模 = 由平凡表示诱导；反球模 = 由符号表示诱导",
          "几何实现：部分旗簇上的奇偶层；图解实现：含 cup/cap 的图解范畴",
          "p-典范基：奇偶层分解数模 p 给出的 Hecke 代数基",
          "p-典范基与 KL 基在 p 充分大时重合；差异度量分解定理失效"],
 notes="p 与 \\ell 的关系；\\EC 记号；p-典范基与 KL 基的矩阵",
 deps="依赖 w05–w07 的 Hecke 范畴",
 figs="球模/反球模的图解与分解矩阵，照抄",
 notdo="不展开挠爆炸（w09）",
 downstream="w09 讨论挠爆炸与开问题"),
"w09": dict(
 theme="挠爆炸：p-典范基随 p 变化的现象与开问题",
 asserts=["挠爆炸：p-典范基中出现的 p-挠随 p 增大而无界",
          "开问题：仿射 Weyl 群中 p-典范基的统一计算",
          "与 Lusztig 猜想、James 猜想的联系",
          "模 Koszul 对偶作为「更深半单性」的证据"],
 notes="torsion explosion 译「挠爆炸」；开问题编号",
 deps="依赖 w08",
 figs="示例矩阵，照抄",
 notdo="不给出新证明",
 downstream="为 w10–w11 的 Koszul 对偶作铺垫"),
"w10": dict(
 theme="经典 Koszul 对偶：Koszul 环、Koszul 分次与 KL 猜想的联系",
 asserts=["Koszul 环定义：分次环带 Koszul 对偶；「尽可能接近半单」",
          "Koszul 分次的存在性推出 KL 型特征公式",
          "BGS 框架：Koszul 分次与分解定理的关系",
          "Koszul 对偶的经典例子（旗簇、BGG 对应）"],
 notes="Koszul 对偶与 Koszul 分次区分；\\ZM-分次",
 deps="承接 w01 的 Koszul 母题",
 figs="Koszul 复形图，照抄",
 notdo="不展开幺半/模版本（w11）",
 downstream="w11 推广到 Hecke 范畴"),
"w11": dict(
 theme="幺半与模 Koszul 对偶：Hecke 范畴层面的 Koszul 对偶",
 asserts=["幺半 Koszul 对偶：Hecke 范畴与其 Koszul 对偶范畴的等价（BGS/AMRW）",
          "模 Koszul 对偶：特征 p 下用奇偶层替代 IC 层，仍得对偶",
          "对偶把球模与反球模互换",
          "模 Koszul 对偶是「更深半单性」的最强证据"],
 notes="\\HC_\\Bbbk 与 \\HC_\\Bbbk^\\vee 记号；p 与 \\ell",
 deps="依赖 w08–w10",
 figs="对偶图与交换图，照抄",
 notdo="不引入新猜想",
 downstream="全篇收束；参考文献不译"),
"e01": dict(
 theme="图解 Hecke 范畴可升级为 Z^2-分次，生成元双分次由四类点和 2m 价顶点给出",
 asserts=["定理：\\HC 可定义为 Z^2-分次幺半范畴",
          "生成元双分次：红点 (1,0)、终点 (0,1)、分裂 (0,-1)、合并 (-1,0)",
          "2m_{st} 价顶点 (0,0)；V 中元素 (1,1)",
          "原分次 = 双分次经 (m,n)↦m+n",
          "杯/帽双分次 (1,-1)/(-1,1)，但双分次不被伴随同构保持"],
 notes="Z^2-分次、\\HC、\\ig 图宏、R=Sym(V) 与 \\End(\\1)",
 deps="假设读者熟悉图解 Hecke 范畴（EMTW §10.2.4）",
 figs="公式 (1)(2)(3)：四类生成元与 2m 价顶点的双分次，照抄",
 notdo="不证明；证明在 e04",
 downstream="e02 分类分次、e03 分类自等价"),
"e02": dict(
 theme="分类所有细化原分次的多分次：必为线性映射的拉回",
 asserts=["任何使原分次为 (m,n)↦m+n 的 Z^2-分次都形如线性映射 A 的拉回",
          "A 的约束来自生成元双分次与原分次的一致性",
          "分类由少数整数参数给出"],
 notes="A∈M_2(Z)；分次函数 deg",
 deps="依赖 e01 的双分次定理",
 figs="线性映射与分次表，照抄",
 notdo="不讨论自等价（e03）",
 downstream="e03 用分类结果研究自等价"),
"e03": dict(
 theme="分类固定对象的幺半自等价：按次数重标度",
 asserts=["保持对象的幺半自等价由按双分次重标度给出",
          "重标度对应 Z^2 的自同构（或线性映射）",
          "与 Rouquier 复形、Frobenius 重标度的关系"],
 notes="自等价与自然同构；分次重标度",
 deps="依赖 e02 的分类",
 figs="重标度示意图，照抄",
 notdo="不证明；证明在 e04",
 downstream="e04 汇总证明"),
"e04": dict(
 theme="e01–e03 全部定理的证明",
 asserts=["双分次良定义性（关系齐次）的验证",
          "分次分类定理的证明",
          "自等价分类定理的证明",
          "singular Hecke 范畴与 HOMFLYPT 第四分次的推论"],
 notes="证明中的线性代数计算保持原样",
 deps="依赖 e01–e03 的陈述",
 figs="证明中的交换图，照抄",
 notdo="不引入新定义",
 downstream="篇二结束；为 W 篇的双分次讨论提供技术支撑"),
"m01": dict(
 theme="2-范畴语言与 fiat 2-范畴，Soergel 双模作为核心例子",
 asserts=["把代数表示看作从 k-线性范畴到 k-mod 的函子",
          "2-范畴定义：对象、1-态射、2-态射；fiat = finite injective abelian tensor",
          "Soergel 双模范畴是 fiat 2-范畴的例子",
          "胞腔结构与 H-胞腔的初步"],
 notes="\\Bbbk、fiat、Soergel 双模、H-胞腔首次出现",
 deps="承接引言；假设读者懂基本范畴论",
 figs="2-态射的串图，照抄",
 notdo="不展开 2-表示（m02）",
 downstream="m02 定义 2-表示"),
"m02": dict(
 theme="2-表示、单射 Abel 化、胞腔 2-表示、2-表示态射与修正",
 asserts=["2-表示定义：2-函子到 k-线性范畴的 2-范畴",
          "单射 Abel 化使 2-表示成为余代数 1-态射上的余模范畴",
          "胞腔 2-表示由 H-胞腔给出；单传递 2-表示",
          "2-表示态射与修正（modification）的定义"],
 notes="modification 译「修正」；单传递、胞腔",
 deps="依赖 m01 的 fiat 2-范畴",
 figs="2-表示与修正的串图，照抄",
 notdo="不进入分类定理",
 downstream="m03 的 H-胞腔归约"),
"m03": dict(
 theme="H-胞腔归约与双中心化定理：分类的两大工具",
 asserts=["H-胞腔归约：单传递 2-表示可归约到 H-胞腔上的 2-表示",
          "双中心化定理：End 与双中心化子的关系",
          "归约保持单传递性",
          "由此把分类问题化为代数问题"],
 notes="H-胞腔、双中心化子、单传递",
 deps="依赖 m02",
 figs="归约示意图，照抄",
 notdo="不展开渐近双范畴（m04）",
 downstream="m04 用归约完成分类"),
"m04": dict(
 theme="渐近 Hecke 代数与渐近双范畴，主分类定理",
 asserts=["渐近 Hecke 代数 J 的定义与胞腔理论",
          "渐近双范畴的 2-表示与 H-胞腔归约等价",
          "主定理：特征 0、有限 Coxeter 型（H_3,H_4 除外）下 Soergel 双模的单传递 2-表示被分类",
          "H_3/H_4 的缺口来自融合范畴的理解不足"],
 notes="J、渐近双范畴、融合范畴；主定理编号",
 deps="依赖 m03 的归约",
 figs="主定理陈述与分类表，照抄",
 notdo="不给出完整证明（引用 MMMTZ2）",
 downstream="全篇结束；参考文献不译"),
}


def fill(cid, d):
    p = os.path.join(CD, cid + ".md")
    t = open(p, encoding="utf-8").read()
    lines = t.split("\n")
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("- 一句话主题:"):
            out.append("- 一句话主题: " + d["theme"])
        elif ln.startswith("- 本块断言清单"):
            out.append(ln)
            out += ["  - " + a for a in d["asserts"]]
            i += 2  # skip the ⟨待填⟩ line
            continue
        elif ln.startswith("- 记号约定"):
            out.append(ln)
            out += ["  - " + d["notes"]]
            i += 2
            continue
        elif ln.startswith("- 前提与依赖"):
            out.append(ln)
            out += ["  - " + d["deps"]]
            i += 2
            continue
        elif ln.startswith("- 公式与图清单"):
            out.append(ln)
            out += ["  - " + d["figs"]]
            i += 2
            continue
        elif ln.startswith("- 明确不做的"):
            out.append(ln)
            out += ["  - " + d["notdo"]]
            i += 2
            continue
        elif ln.startswith("- 下游接口"):
            out.append(ln)
            out += ["  - " + d["downstream"]]
            i += 2
            continue
        elif ln.startswith("- 状态:"):
            out.append("- 状态: 已审")
        elif ln.startswith("- 审阅:"):
            out.append("- 审阅: lead 2026-12-05")
        else:
            out.append(ln.replace(" ⟨核对是否本块首次出现⟩", "（本块首次出现）"))
        i += 1
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(out))


for cid, d in DATA.items():
    fill(cid, d)
print("filled", len(DATA))
