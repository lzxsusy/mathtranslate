#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 datasets/be19 资料卡（quote 逐字取自译文源码，anchor 自动算行号与页码）。

印刷页 = 该段之前最近的页锚 PDF 页 - 13。
"""
import json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "源码", "chapters")
OUT = os.path.abspath(os.path.join(ROOT, "..", "..", "datasets", "be19"))

CARDS = [
 dict(id="orbital-integral", type="concept", track="main",
  title="轨道积分",
  summary="轨道积分是把局部域约化群上的测试函数沿共轭轨道积分所得的分布；取值依赖群与中心化子环面上测度的正规化。",
  question="轨道积分如何定义？为什么同一轨道上不同测度选择会给出不同的正规化？",
  definition={"text":"设 G 为局部域 F 上连通约化群，γ 为正则半单元素，T=C_G(γ) 为环面。取 G 与 T 上的自然测度及商测度 μ_{T\\G}，对 f∈C_c^∞(G) 定义 O_γ(f)=∫_{T\\G} f(g^{-1}γg) dμ_{T\\G}。","notation":"O_γ(f)，μ_{T\\G}"},
  key_points=["轨道积分是 C_c^∞(G) 上的分布，不是函数","商测度在相差常数倍的意义下唯一，但该常数依赖轨道","若在每个环面上取典范测度，所得积分称典范轨道积分","李代数情形可同样定义，只是把群换成 g、环面换成 Cartan 子代数"],
  file="ch05_03.tex", needle="关于该测度的轨道积分为", section="3.4 轨道积分：李代数情形",
  related=["geometric-measure","canonical-measure","weyl-discriminant"]),

 dict(id="geometric-measure", type="concept", track="main",
  title="几何测度",
  summary="几何测度是把稳定轨道看作 Steinberg 映射 c:G→A_G 的正则纤维、并用 G 与 A_G 上测度的商诱导出的轨道测度。",
  question="几何测度与由体积形式给出的测度有何关系？[FLN10] 的公式 (3.31) 在说什么？",
  definition={"text":"对正则半单元素，稳定轨道是 c 的正则纤维，也是有限多个 F-有理轨道的无交并；在 G 与 A_G 上取测度后作商，即得每个有理轨道上的几何测度 |ω^geom_a|。","notation":"|ω^geom_a|，c:G→A_G"},
  key_points=["稳定轨道 = Steinberg 映射的正则纤维","每个稳定轨道分裂为有限多个有理轨道","几何测度由 G 与 A_G 上的商测度给出","与典范测度的比较正是 Gordon 本章的核心（[FLN10] (3.31)）"],
  file="ch05_03.tex", needle="的正则纤维是稳定轨道；正则半单元素的每个稳定轨道", section="3.1 两种正规化",
  related=["orbital-integral","canonical-measure","stable-orbit"]),

 dict(id="canonical-measure", type="concept", track="main",
  title="典范测度",
  summary="典范测度是先固定一个典范子群（如紧子群或整模型单位群），再要求该子群体积为 1 而得到的 Haar 测度。",
  question="典范测度与由微分形式导出的测度相差什么因子？为什么文献更常用前者？",
  definition={"text":"先取定典范子群 K，再取 G 上 Haar 测度使 vol(K)=1；这样得到的测度称为典范测度。它与微分形式测度相差一个显式的 L-因子或判别式因子。","notation":"canonical measure，vol(K)=1"},
  key_points=["典范测度的定义依赖典范子群的选择","对环面，典范子群通常取 Néron 模型的单位群","Gordon 第 4 节把 (3.31) 与 Gross 意义下的典范测度联系起来","GL_2 情形可把因子算到显式"],
  file="ch05_04.tex", needle="然而，文献的许多部分使用的是所谓的典范测度", section="4 轨道积分：从微分形式到“典范测度”",
  related=["orbital-integral","neron-model","geometric-measure"]),

 dict(id="weyl-discriminant", type="concept", track="main",
  title="Weyl 判别式",
  summary="Weyl 判别式 D(X)=∏_{α>0} α(X) 是正根之积，度量正则半单元素偏离非正则的程度，出现在 Weyl 积分公式与轨道积分的换元中。",
  question="Weyl 判别式如何定义？它在轨道积分换元中起什么作用？",
  definition={"text":"对正则半单 X∈g，取正根系 Φ^+，定义 D(X)=∏_{α∈Φ^+} α(X)；对群元素 γ 则取 D(γ)=∏_{α>0}(α(γ)-1) 的相应版本。","notation":"D(X)，D(γ)，|D|^{1/2}"},
  key_points=["D 是正根之积，正则性等价于 D≠0","Weyl 积分公式的 Jacobi 因子就是 |D|","群情形多出一个与 ρ 有关的因子","sl_n 情形 D 等于特征多项式的判别式"],
  file="ch05_02.tex", needle="称为 $X$ 的 Weyl 判别式", section="3.3.1 李代数上的 Weyl 判别式",
  related=["orbital-integral","weyl-integration-formula"]),

 dict(id="weyl-integration-formula", type="concept", track="main",
  title="Weyl 积分公式",
  summary="Weyl 积分公式把 G 上的积分化为极大环面 T 上的积分并乘以 |D| 与 |W|，是轨道积分计算的基本换元公式。",
  question="Weyl 积分公式的群形式与李代数形式分别是什么？",
  definition={"text":"对适当的函数 f，∫_G f(g) dg = (1/|W|)∑_T ∫_T |D(t)| ∫_{T\\G} f(g^{-1}tg) dg dt（按本章记号，群与李代数各有版本）。","notation":"|W_T|，|D|"},
  key_points=["把 G 上的积分约化到环面","|W_T| 来自 Weyl 群的商","群形式的判别式带 ρ 修正","是几何测度与典范测度比较的工具"],
  file="ch05_03.tex", needle="Weyl 积分公式（我们按", section="3.5.1 Weyl 积分公式再探",
  related=["weyl-discriminant","orbital-integral"]),

 dict(id="neron-model", type="concept", track="main",
  title="Néron 模型",
  summary="Néron 模型是环面（或阿贝尔簇）在整数环 O_F 上的光滑整模型，其单位分支的整点给出紧子群，用来正规化 Haar 测度。",
  question="为什么非分裂环面需要 Néron 模型？弱 Néron 模型与 Néron 模型差在哪里？",
  definition={"text":"环面 T 在 O_F 上的光滑整模型 T，其一般纤维为 T；弱 Néron 模型允许非有限型。其单位分支 T^0 的 O_F-点 T^0(O_F) 是 T(F) 的典范紧子群。","notation":"T，T^0，T^0(O_F)"},
  key_points=["整模型使“坐标”与体积形式可在 O_F 上谈","弱 Néron 模型可能有无穷多个连通分支","单位分支的整点给出典范紧子群","典范测度常以此子群体积为 1 来正规化"],
  file="ch05_01.tex", needle="首先需要为 $\\mathbf{T}$ 定义一个整模型", section="2.1.4 Néron 模型",
  related=["canonical-measure","orbital-integral"]),

 dict(id="stable-orbit", type="concept", track="main",
  title="稳定轨道",
  summary="稳定轨道是正则半单元素在 G(F̄) 中共轭轨道的 Galois 不变并，等于有限多个 F-有理轨道的无交并。",
  question="稳定轨道与有理轨道何时重合？为什么稳定化需要它？",
  definition={"text":"γ 的稳定轨道是 {gγg^{-1} | g∈G(F̄)} 在 Galois 作用下的不变并；它分裂为有限多个 G(F)-轨道。对 GL_n，稳定轨道与有理轨道相同。","notation":"O^st(γ)"},
  key_points=["稳定轨道 = Galois 不变的有理轨道并","GL_n 情形二者重合","稳定迹公式按稳定轨道组织几何侧","几何测度定义在稳定轨道上"],
  file="ch05_02.tex", needle="的稳定轨道的概念。它是有限个有理轨道的并", section="3.1 两种正规化",
  related=["geometric-measure","orbital-integral"]),

 dict(id="beyond-endoscopy", type="concept", track="main",
  title="Beyond Endoscopy（内窥之后）",
  summary="Beyond Endoscopy 是 Langlands 提出的纲领：用迹公式研究自守 L-函数的极点，从而证明函子性猜想。",
  question="Beyond Endoscopy 想解决什么？为什么普通内窥不够？",
  definition={"text":"Beyond Endoscopy 提议把函子性转移的检验化归为自守 L-函数在 s=1 处极点的研究；极点由迹公式的谱侧与几何侧比较给出，需要对几何侧作精细的稳定化与截断。","notation":"Beyond Endoscopy，[Lan04]"},
  key_points=["目标是函子性，而不仅是内窥分类","工具是迹公式的谱侧/几何侧比较","核心困难是几何侧的 I_Ram 项与截断","Altuğ 讲义给出 GL(2)、GL(N) 的具体路线"],
  file="ch06_01.tex", needle="Beyond Endoscopy [Lan04] 是 Langlands 提出的一项纲领", section="2 Beyond Endoscopy",
  related=["functoriality-transfer","trace-formula-be","automorphic-l-function"]),

 dict(id="automorphic-l-function", type="concept", track="main",
  title="自守 L-函数",
  summary="自守 L-函数是自守表示 π 与 L-同态 ρ 附带的 Euler 乘积；其亚纯延拓、函数方程与极点是 Langlands 纲领的核心对象。",
  question="部分自守 L-函数如何定义？极点位置与函子性有什么关系？",
  definition={"text":"对尖点自守表示 π 与 ρ:{}^L G→GL_n(C)，局部 L-因子为 det(1-q_v^{-s}ρ(t_v))^{-1} 之积；截断到有限位集 S 得部分 L-函数 L^S(s,π,ρ)。","notation":"L(s,π,ρ)，L^S(s,π,ρ)"},
  key_points=["局部因子由 Satake 参数与 ρ 决定","部分 L-函数是有限 Euler 乘积","全纯/极点行为编码函子性","GL(2) 的对称幂是标准例子"],
  file="ch06_01.tex", needle="\\emph{部分}自守 L-函数", section="1.3 自守 L-函数",
  related=["beyond-endoscopy","functoriality-transfer"]),

 dict(id="functoriality-transfer", type="concept", track="main",
  title="函子性转移",
  summary="函子性转移预言：给定 L-同态 {}^L G→{}^L H，G 的自守表示应转移到 H 的自守表示，并使 L-函数匹配。",
  question="如何判断 π_G 是某个 π_H 的函子性转移？L-函数能提供什么判据？",
  definition={"text":"设 ρ:{}^L G→{}^L H 为 L-同态。函子性预言每个 G 的自守表示 π 对应 H 的自守表示 Π，使得对一切 ρ 有 L(s,π,ρ)=L(s,Π,ρ∘ρ)。","notation":"{}^L G，{}^L H，ρ"},
  key_points=["转移由 L-同态给出","L-函数匹配是主要判据","BE 把存在性化为极点计算","Altuğ 讲义聚焦 GL(2)→GL(N) 的对称幂"],
  file="ch06_01.tex", needle="我们如何判断一个自守表示", section="2.1 函子性转移与自守 L-函数的极点",
  related=["beyond-endoscopy","automorphic-l-function"]),

 dict(id="poisson-summation-be", type="concept", track="main",
  title="A_G 上的 Poisson 求和",
  summary="Poisson 求和把 A_G 上的测试函数和与其 Fourier 变换的和联系起来；在 BE 中它把 I_disc 的平凡表示贡献与几何侧的轨道积分对应起来。",
  question="Poisson 求和在 BE 中作用于哪个空间？它如何分离 I_disc 与 I_Ram？",
  definition={"text":"对 A_G 上的适当函数 h，∑_{a∈A_G(F)} h(a) = ∑_{a∈A_G(F)^*} ĥ(a)（按本章的截断与测度约定）；[FLN10] 用它把平凡表示的贡献写成积分。","notation":"A_G，ĥ"},
  key_points=["Poisson 求和是 BE 的解析核心","作用于 A_G（或 B(N) 坐标）","把谱侧的平凡表示与几何侧的积分对应","需要处理截断与 I_Ram 项"],
  file="ch06_05.tex", needle="对一般的群 $G$，不难想象 Poisson 求和至少会与平凡表示", section="5.1 A_G 上的 Poisson 求和",
  related=["beyond-endoscopy","bk-poisson-global"]),

 dict(id="braverman-kazhdan", type="concept", track="main",
  title="Braverman–Kazhdan 提案",
  summary="Braverman–Kazhdan 提出用 ρ-Schwartz 空间与 ρ-Fourier 变换构造一族分布，使一般 L-函数 L(s,π,ρ) 像 Godement–Jacquet 那样有 zeta 积分表示。",
  question="BK 提案如何把 Godement–Jacquet 从 GL_n 推广到一般 G 与 ρ？",
  definition={"text":"对约化群 G 与 L-同态 ρ，构造 ρ-Schwartz 空间 S_ρ(G(F))、ρ-Fourier 变换 F_{ρ,ψ} 与分布 Φ_{ρ,ψ}，并猜想相应的 Poisson 求和公式成立，从而给出 L(s,π,ρ) 的 zeta 积分。","notation":"S_ρ(G(F))，F_{ρ,ψ}，Φ_{ρ,ψ}"},
  key_points=["原型是 Godement–Jacquet 的 GL_n 理论","核心构件是 Schwartz 空间与 Fourier 变换","一般 L-函数由此获得 zeta 积分表示","整体形式见猜想 5.3.1"],
  file="ch07_01.tex", needle="Braverman 与 Kazhdan（[10]）提出了一个猜想性的框架", section="1 引言", page=381, pdf=394, page_note="该句在原书 p.381 导言；本工程页锚自 PDF 395 起，故按前页记。",
  related=["godement-jacquet","schwartz-bruhat","bk-poisson-global"]),

 dict(id="godement-jacquet", type="concept", track="main",
  title="Godement–Jacquet 理论",
  summary="Godement–Jacquet 用 GL_n 上的 zeta 积分与 Poisson 求和建立标准 L-函数的亚纯延拓与函数方程，是 BK 提案的原型。",
  question="GJ 的 zeta 积分由哪两个构件组成？局部与整体分别怎么走？",
  definition={"text":"对 f∈S(M_n(F))、尖点表示 π 的矩阵系数 φ_π，定义 Z(s,f,φ_π)=∫_{GL_n(F)} f(g)φ_π(g)|det g|^s dg；其极点由 L(s,π) 控制。","notation":"Z(s,f,φ_π)，L(s,π)"},
  key_points=["局部理论：Schwartz 空间 + Fourier 变换","整体理论：Poisson 求和","极点对应标准 L-函数","BK 把这套机械推广到 (G,ρ)"],
  file="ch07_02.tex", needle="Braverman--Kazhdan 提案的原型是 Godement--Jacquet 的理论", section="3 Godement–Jacquet 理论：局部",
  related=["braverman-kazhdan","local-poisson"]),

 dict(id="local-poisson", type="concept", track="main",
  title="局部 Poisson 求和",
  summary="局部 Poisson 求和把 Schwartz 函数的积分表示为其 Fourier 变换的积分，是 GJ 局部函数方程的来源。",
  question="局部 Poisson 求和公式的精确形式是什么？它如何给出局部函数方程？",
  definition={"text":"对 Schwartz–Bruhat 函数 f 与自对偶测度，∑_{γ∈M_n(F)} f(γ)=∑_{γ∈M_n(F)} f̂(γ)（适当归一化）；由此可推出 zeta 积分的局部函数方程。","notation":"f̂，S(M_n(F))"},
  key_points=["局部形式是整体 Poisson 求和的积分解","依赖自对偶测度的选取","给出局部 zeta 积分的函数方程","BK 用 ρ-Fourier 变换替代经典变换"],
  file="ch07_02.tex", needle="Poisson 求和", section="3.1 局部理论",
  related=["godement-jacquet","schwartz-bruhat","poisson-summation-be"]),

 dict(id="schwartz-bruhat", type="concept", track="main",
  title="Schwartz–Bruhat 空间",
  summary="Schwartz–Bruhat 空间是局部域上紧支光滑函数空间，是 GJ 与 BK 理论的函数空间；BK 用 ρ 将其推广为 ρ-Schwartz 空间。",
  question="ρ-Schwartz 空间如何定义？它与经典 Schwartz–Bruhat 空间的关系是什么？",
  definition={"text":"S(M_n(F)) 为 M_n(F) 上局部常值紧支函数空间；BK 的 S_ρ(G(F)) 由 ρ 与一个特征标 Φ_{ρ,ψ} 定义，GJ 情形取 Φ=ψ(tr(·))|det(·)|^n 即回到经典空间。","notation":"S(M_n(F))，S_ρ(G(F))，Φ_{ρ,ψ}"},
  key_points=["经典情形是矩阵空间上的紧支光滑函数","ρ-Schwartz 空间依赖 L-同态 ρ","Φ_{ρ,ψ} 是空间的“权”","Fourier 变换在 S_ρ 上定义"],
  file="ch07_03.tex", needle="Schwartz", section="5.1 Schwartz 空间与 Fourier 变换",
  related=["braverman-kazhdan","local-poisson"]),

 dict(id="local-langlands", type="concept", track="main",
  title="局部 Langlands 对应",
  summary="局部 Langlands 对应断言：F 上约化群 G 的不可约光滑表示与 Weil–Deligne 群的 L-参数之间存在自然双射，并保持 L-函数与 ε-因子。",
  question="LLC 的精确陈述是什么？它与函子性猜想如何衔接？",
  definition={"text":"存在 LLC：Irr(G(F)) ↔ Φ(G)（L-参数的同构类），使得 L(s,π)=L(s,φ)、ε(s,π,ψ)=ε(s,φ,ψ)，且与函子性相容。","notation":"Irr(G(F))，Φ(G)，Weil–Deligne 群 W_F"},
  key_points=["参数取在 Weil–Deligne 群的 L-同态","保持 L-函数与 ε-因子","函子性猜想以 LLC 为局部输入","GL_n 情形由 Harris–Taylor 等建立"],
  file="ch07_01.tex", needle="为描述 $F$ 上任意约化代数群 $G$ 的局部 Langlands 对应", section="2.2 局部 Langlands 对应",
  related=["functoriality-transfer","braverman-kazhdan"]),

 dict(id="trace-formula-be", type="derivation", track="main",
  title="用迹公式检验函子性转移",
  summary="BE 的路线：取测试函数，把迹公式展开为谱侧（自守表示之和）与几何侧（轨道积分之和），稳定化后比较，把函子性转移化为 L-函数极点的计算。",
  question="迹公式如何把“π_G 是否为转移”转化为可计算的极点问题？",
  goal="把函子性转移的存在性化归为自守 L-函数在 s=1 处极点的计算。",
  setup="设 π_G 为 G 的尖点自守表示，取测试函数 f=⊗f_v；迹公式给出 ∑_π m_π tr π(f) = ∑_{γ} O_γ(f)（几何侧）。",
  steps=["选取与 ρ 相关的测试函数，使谱侧出现 L(s,π,ρ) 的展开","把谱侧按 π 的 Satake 参数分组，提取 s=1 处的极点","对几何侧作稳定化，分离 I_disc、I_Ram 与椭圆部分","用 Poisson 求和把 I_disc 的平凡表示贡献写成积分","比较两侧，得到转移存在的判据"],
  result="函子性转移等价于相应 L-函数在 s=1 处有足够阶的极点；BE 的目标是把该极点计算化归为轨道积分的显式计算。",
  gaps="完整的 BE 对一般 G 尚未实现；Altuğ 讲义给出 GL(2) 的完整路线与 GL(N) 的部分结果。",
  file="ch06_04.tex", needle="对迹公式的结构略作说明", section="4 Beyond Endoscopy：GL(2) 的一般情形",
  related=["beyond-endoscopy","poisson-summation-be","functoriality-transfer"]),

 dict(id="bk-poisson-global", type="derivation", track="main",
  title="BK 整体 Poisson 求和与 L-函数",
  summary="BK 猜想 5.3.1：对 ρ-Schwartz 函数成立整体 Poisson 求和；由此像 GJ 一样推出 L(s,π,ρ) 的亚纯延拓与函数方程。",
  question="整体 BK Poisson 求和如何蕴含一般 L-函数的函数方程？",
  goal="由 ρ-Poisson 求和推出 L(s,π,ρ) 的亚纯延拓与函数方程。",
  setup="取 f∈S_ρ(G(A_F))，构造整体 zeta 积分 Z(s,f,φ_π)；BK 猜想 5.3.1 断言 ∑_{γ} f(γ)=∑_{γ} f̂(γ) 的 ρ 版本。",
  steps=["定义 ρ-Schwartz 空间与 ρ-Fourier 变换","写出整体 zeta 积分 Z(s,f,φ_π)","对 Z 作 Mellin 变换并用 Poisson 求和","把极点定位到 L(s,π,ρ) 的极点","由函数方程对称性得到亚纯延拓"],
  result="BK Poisson 求和 ⇒ L(s,π,ρ) 亚纯延拓与函数方程；与 BE 结合可研究极点。",
  gaps="猜想 5.3.1 未证；仅在 GJ（ρ=标准表示）等特殊情形已知。",
  file="ch07_05.tex", needle="Braverman--Kazhdan 提案整体方面的关键部分是非标准的 Poisson 求和公式", section="5.3 整体理论",
  related=["braverman-kazhdan","poisson-summation-be","godement-jacquet"]),

 dict(id="be-gl2-ram", type="example", track="main",
  title="GL(2) 中 I_Ram 的困难",
  summary="对 GL(2)、S={∞}、ρ=Std，标准 L-函数在 s=1 全纯，因此 (2.2) 恒为零；这暴露了仅靠部分平均无法提取极点，必须处理 I_Ram。",
  question="为什么 GL(2) 的标准情形反而说明 BE 的困难所在？",
  setup="取 G=GL(2)、S={∞}、ρ=Std，π 为尖点表示。",
  computation="L(s,π,Std) 在 s=1 全纯 ⇒ 重数 μ_π 的相关项在 s=1 无极点 ⇒ (2.2) 的相应和为零；唯一的非零贡献来自特殊表示 ξ_0 与 I_Ram。",
  result="必须显式计算 I_Ram（与 B(N) 分层相关），否则无法从几何侧读出极点。",
  check="与 ch06_05 定理 4.16 的显式公式对照。",
  file="ch06_04.tex", needle="对于一般线性群，(2.2) 中的重数", section="4.3.3 I_Ram 项",
  related=["trace-formula-be","beyond-endoscopy"]),

 dict(id="weyl-discriminant-gl2", type="example", track="main",
  title="GL(2) 的 Weyl 判别式",
  summary="对 GL(2)，若 γ 的特征值为 λ1,λ2，则 D(γ)=(λ1-λ2)^2（按本章归一化），可直接验证群情形的 ρ 修正。",
  question="Weyl 判别式在 GL(2) 的显式形式是什么？",
  setup="取 G=GL(2)，γ 正则半单，特征值 λ1≠λ2。",
  computation="正根只有一个 α=λ1-λ2，故 D(γ)=α(γ)^2=(λ1-λ2)^2；与 det、tr 的关系为 D=tr(γ)^2-4det(γ)。",
  result="D(γ)=tr(γ)^2-4det(γ)，与 sl_2 的判别式一致。",
  check="与 §3.3.2 的显式公式及 (2.2) 对照。",
  file="ch05_02.tex", needle="在所有例子中，我们给出正则半单元素", section="3.3.2 群上的 Weyl 判别式",
  related=["weyl-discriminant"]),

 dict(id="correction-4-10-z", type="correction", track="main",
  title="(4.10) 右端的 z 应为 s",
  summary="原书 (4.10) 右端印作 L(z, (δ/f^2)/·)，按上下文应为 L(s,·)；译文照录并加译注。",
  question="(4.10) 中的 z 是笔误吗？",
  location="第 2 讲 §4.3，(4.10)",
  original="L(s,δ) := ∑_{f^2|δ} (1/f^{2s-1}) L(z, (δ/f^2)/·)",
  corrected="右端 L 的第一个变量应为 s，即 L(s, (δ/f^2)/·)。",
  why="同一公式左端与本节其余各处均以 s 为变量，z 未在上下文定义。",
  note="译文按原文照录，并在脚注中标出。",
  file="ch06_04.tex", needle="原文 (4.10) 右端作", section="4.3 椭圆部分",
  related=["beyond-endoscopy"]),

 dict(id="correction-xi0", type="correction", track="main",
  title="N=3 时 Ξ⁰(2) 应为 Ξ⁰(3)",
  summary="原书例中 N=3 的最后一行印作 Ξ⁰(2)=A³\\{(ξ,0,ξ)}，按构造应为 Ξ⁰(3)=A³\\Ξ⁰(1,3)；译文照录并加译注。",
  question="该例最后一行的 Ξ⁰(2) 是否为笔误？",
  location="第 2 讲 §5.3，例中 N=3 分支",
  original="Ξ⁰(2)=A³\\{(ξ,0,ξ) | ξ∈A¹}",
  corrected="Ξ⁰(3)=A³\\Ξ⁰(1,3)",
  why="按 (3) 中的构造，N=3 对应 Ξ⁰(3)，且应减去 Ξ⁰(1,3) 而非单点集。",
  note="译文照录原文，脚注说明。",
  file="ch06_06.tex", needle="该例最后一行原文印作", section="5.3 I_Ram 与 B(N) 的分层",
  related=["be-gl2-ram"]),
]


def main():
    global TYPES
    TYPES = {c["id"]: c["type"] for c in CARDS}
    total = 0
    for c in CARDS:
        path = os.path.join(SRC, c["file"])
        lines = open(path, encoding="utf-8").read().splitlines()
        idx = next((i for i, l in enumerate(lines) if c["needle"] in l), None)
        if idx is None:
            print("MISSING NEEDLE", c["id"], c["needle"], file=sys.stderr); sys.exit(1)
        quote = lines[idx].strip()
        pdf = c.get("pdf"); page = c.get("page")
        if pdf is None:
            for j in range(idx, -1, -1):
                m = re.match(r"% <<PDF页(\d+)>>", lines[j].strip())
                if m:
                    pdf = int(m.group(1)); break
            if pdf is None:
                print("NO PAGE ANCHOR", c["id"], file=sys.stderr); sys.exit(1)
            page = pdf - 13
        card = {
            "id": f"be19/{c['type']}/{c['id']}",
            "type": c["type"], "track": c["track"], "title": c["title"],
            "summary": c["summary"], "question": c["question"],
            "sources": [{
                "section": c["section"], "pages": [page], "pdf_pages": [pdf],
                "quote": quote,
                "anchor": f"源码/chapters/{c['file']}:L{idx+1}-L{idx+1}",
                "page_note": c.get("page_note", "印刷页；对应 PDF 页见 pdf_pages。"),
            }],
            "related": [f"be19/{TYPES[r]}/{r}" for r in c["related"]],
            "aliases": [],
            "rights": "rewritten", "status": "dev",
            "provenance_note": "quote 与 anchor 均逐字取自本工程译文源码；印刷页由页锚换算（PDF 页 − 13）。",
        }
        if c["type"] == "example":
            card["concept_refs"] = card["related"]
        for k in ("definition", "key_points", "goal", "setup", "steps", "result", "gaps",
                  "computation", "check", "location", "original", "corrected", "why", "note"):
            if k in c:
                card[k] = c[k]
        d = os.path.join(OUT, "cards", {"concept": "concepts", "derivation": "derivations",
                                        "example": "examples", "correction": "corrections"}[c["type"]])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, c["id"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(card, f, ensure_ascii=False, indent=2)
        total += 1
    print(f"wrote {total} cards -> {OUT}")


if __name__ == "__main__":
    TYPES = {}
    main()
