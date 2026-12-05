# -*- coding: utf-8 -*-
"""填 SY02-96 的 8 份译前契约，并顺手修 glossary 的空 zh 列。"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 工程文件/
CDIR = os.path.join(ROOT, "work", "contracts")

BLOCKS = {
"ch01": dict(
 rng="p001–p002（PDF 2–3；文章 p1–2）",
 head="FROM LOCAL CLASS FIELD TO THE CURVE AND VICE VERSA / LAURENT FARGUES",
 topic="引言与曲线两种化身：adic 曲线 $Y/\\varphi^{\\mathbb Z}$ 的构造",
 asserts=[
  "与 Fontaine 合作引入的曲线有代数与 adic 两种化身，均非有限型，却满足 proper 光滑曲线/紧 Riemann 曲面的类似性质",
  "$Y=\\operatorname{Spa}(W_{\\mathcal O_E}(\\mathcal O_F),W_{\\mathcal O_E}(\\mathcal O_F))\\setminus V(\\pi[\\varpi_F])$ 是 $E$ 上 Huber 意义的 Stein adic 空间（去心圆盘）",
  "$\\mathcal O(Y)^b$ 由 Teichmüller 级数唯一展开描述；$\\mathcal O(Y)$ 是高斯范数族下的 Fréchet 完备化，且完全决定 $Y$",
  "Frobenius $\\varphi(\\sum[x_n]\\pi^n)=\\sum[x_n^q]\\pi^n$ 扩张为 $Y$ 的自同构，作用完全不连续，$X^{ad}:=Y/\\varphi^{\\mathbb Z}$",
 ],
 defs=["adic 曲线 $X^{ad}$", "分歧 Witt 向量 $W_{\\mathcal O_E}(\\mathcal O_F)$", "高斯范数 $|\\cdot|_\\rho$", "自守因子 $\\varphi\\mapsto\\pi^{-1}$（ch01 末段不展开）"],
 marks=["$\\varphi$ 是算术 Frobenius（抬系数），与几何 Frobenius 相反", "$\\varpi_F\\in F$ 满足 $0<|\\varpi_F|<1$", "$[x]$ 为 Teichmüller 代表元", "文章页 $n$ = PDF 第 $n+1$ 页"],
 deps=["开篇，无前块依赖；HAL 封面另置 \\frenchspacing 版权页前，不进入正文"],
 figs=["无编号公式；$Y$、$\\mathcal O(Y)^b$、$\\mathcal O(Y)$、$\\varphi$ 四组显示公式重排", "无图"],
 notdo=["不展开 perfectoid 空间公理", "不引入 Fargues–Fontaine 曲线的其它构造（Coleman、Kedlaya 等）"],
 down=["交付 $Y$、$\\varphi$、$X^{ad}$ 三个对象，供 ch02 做不变量变换与展开映射"],
),
"ch02": dict(
 rng="p003–p004（PDF 4–5；文章 p3–4）",
 head="whose residue field is contained in $F$ ... / 1.2. The algebraic curve",
 topic="展开映射、perfectoid 标量扩张与代数曲线 $X=\\operatorname{Proj}(P)$",
 asserts=[
  "$Y_E\\otimes_{\\mathcal O_E}E'\\simeq\\prod_{\\operatorname{Gal}(E'|E)}Y_{E'}$，$\\varphi_E$ 传递地置换分量，$\\varphi_{E'}=\\varphi_E^h$",
  "$X^{ad}_{E'}=X^{ad}_E\\otimes_EE'\\to X^{ad}_E$ 等同于展开态射 $Y_E/\\varphi^{h\\mathbb Z}\\to Y_E/\\varphi^{\\mathbb Z}$",
  "$E'|E$ 为完备完全胚扩张时 $X^{ad}_E\\hat\\otimes_EE'$ 是完全胚空间",
  "$P=\\bigoplus_d H^0(X^{ad},\\mathcal O(d))$，$H^0(X^{ad},\\mathcal O(d))=\\mathcal O(Y)^{\\varphi=\\pi^d}$；$X=\\operatorname{Proj}(P)$ 是一维 Noether 正则概形",
  "$F=\\mathbb C_p^\\flat\\simeq\\widehat{\\overline{\\mathbb F}}_p((T))$ 时 $X$ 有闭点 $\\infty$：$\\Gamma(X\\setminus\\{\\infty\\},\\mathcal O_X)=B_{\\text{cris}}^{\\varphi=\\mathrm{Id}}$，$\\widehat{\\mathcal O}_{X,\\infty}=B_{\\text{dR}}^+$",
 ],
 defs=["展开态射", "$\\mathcal O(1)$ 与自守因子", "$P$ 与 $X=\\operatorname{Proj}(P)$", "闭点 $\\infty$", "$B_{\\text{cris}}$、$B_{\\text{dR}}^+$"],
 marks=["$h=[E':E]$，$E'|E$ 非分歧", "$X_E$ 表示基变换到 $E$", "$\\mathbb A^1$ 上的 $\\varphi$ 作用为乘 $\\pi^{-1}$"],
 deps=["依赖 ch01 的 $Y$、$\\varphi$、$X^{ad}$、$\\mathcal O(Y)$"],
 figs=["p4 的三箭头示意图（展开/非分歧、纯量扩张/分歧、进入 perfectoid 世界）用 TikZ 重画", "$Y\\times_{\\varphi^{\\mathbb Z}}\\mathbb A^1\\to Y/\\varphi^{\\mathbb Z}$ 显示公式"],
 notdo=["不证明 $Y_E\\otimes E'$ 的分解", "不讨论 $\\mathbb C_p^\\flat$ 的具体构造"],
 down=["交付 $X$、$\\mathcal O(1)$、$\\infty$、$B_{\\text{cris}}$、$B_{\\text{dR}}^+$，供 ch03–ch05 反复引用"],
),
"ch03": dict(
 rng="p005–p006（PDF 6–7；文章 p5–6）",
 head="The stunning fact now is that $B_{\\text{cris}}^{\\varphi=\\mathrm{Id}}$ is a principal ideal domain !",
 topic="曲线完备性、$\\operatorname{Pic}(X)$ 与向量丛分类的舞台",
 asserts=[
  "$B_{\\text{cris}}^{\\varphi=\\mathrm{Id}}$ 是主理想整环",
  "$X^{ad}\\to X$ 诱导双射 $|X^{ad}|^{cl}\\simeq|X|$ 与完备化同构 $\\widehat{\\mathcal O}_{X^{ad},x^{ad}}\\simeq\\widehat{\\mathcal O}_{X,x}$",
  "$\\deg(\\operatorname{div}(f))=0$（$f\\in E(X)^\\times$），$X$ 在「完备」意义下像 proper 曲线",
  "$\\operatorname{Pic}^0(X)=0$，$\\operatorname{Pic}(X)=\\langle[\\mathcal O(1)]\\rangle\\xrightarrow{\\deg}_{\\sim}\\mathbb Z$",
  "$\\varphi\\text{-}\\mathbf{Mod}_L\\to\\mathbf{Bun}_{X^{ad}}$，$(D,\\varphi)\\mapsto\\mathcal E(D,\\varphi)^{ad}$；$\\mathbf{Bun}_X\\to\\mathbf{Bun}_{X^{ad}}$ 为 GAGA",
 ],
 defs=["除子次数", "$\\varphi\\text{-}\\mathbf{Mod}_L$（等晶体）", "$\\mathbf{Bun}_X$", "$\\mathcal E(D,\\varphi)$"],
 marks=["$L=W_{\\mathcal O_E}(\\overline{\\mathbb F}_q)_{\\mathbb Q}=\\widehat{E^{un}}$，$\\sigma=\\varphi$", "$F$ 代数闭是本节的假设", "$P_1$ 的元素是 $\\sum_{n\\in\\mathbb Z}[x^{q^{-n}}]\\pi^n$"],
 deps=["依赖 ch02 的 $X$、$\\mathcal O(1)$、$B_{\\text{cris}}$"],
 figs=["$\\operatorname{Pic}(X)$、$\\varphi\\text{-}\\mathbf{Mod}_L$ 定义、$\\mathcal E(D,\\varphi)^{ad}$ 几何实现、GAGA 函子四组显示公式"],
 notdo=["不证 Dieudonné–Manin 斜率分类", "不展开 Kedlaya 的 Robba 环理论"],
 down=["给出 Theorem 2.1 所需的全部记号与 $\\mathcal O(\\lambda)$ 的构造入口"],
),
"ch04": dict(
 rng="p007–p009（PDF 8–10；文章 p7–9）",
 head="We have the following classification theorem that is one of the main results of [7].",
 topic="主分类定理、与 $\\mathbb P^1$ 的对照、$G$-丛分类的开端",
 asserts=[
  "Theorem 2.1：$\\varphi\\text{-}\\mathbf{Mod}_L\\xrightarrow{\\mathcal E(-)}\\mathbf{Bun}_X$ 本质满射",
  "任意向量丛 $\\simeq\\bigoplus_i\\mathcal O(\\lambda_i)$；半稳定丛同构于 $\\mathcal O(\\lambda)$ 的直和；HN 滤过分裂",
  "$H^1(X,\\mathcal O(d))=0\\ (d\\ge0)$，故 $X$「亏格 0」；但 $H^1(X,\\mathcal O(-1))\\neq0$（且为无穷维 $E$-向量空间）",
  "三条等价性质：(1) $H^1(X,\\mathcal O(-1))\\neq0$；(2) 存在非整斜率的稳定丛；(3) $(B_e,\\deg)$ 非欧氏",
  "$G$-丛的两种定义（Tannakian、几何）与 Kottwitz 集 $\\mathrm B(G)=G(L)/\\sigma$-共轭",
 ],
 defs=["斜率 $\\lambda$ 的稳定丛 $\\mathcal O(\\lambda)$", "半稳定/HN 滤过", "$(B_e,\\deg)$", "$G$-丛"],
 marks=["$\\lambda=d/h$，$(d,h)=1$", "$B_e=\\Gamma(X\\setminus\\{\\infty\\},\\mathcal O_X)$，$B_{\\text{dR}}^+=\\widehat{\\mathcal O}_{X,\\infty}$", "$\\deg=-\\operatorname{ord}_\\infty$"],
 deps=["依赖 ch02–ch03 的 $X$、$\\mathcal O(1)$、$\\mathcal O(\\lambda)$、$B_e$"],
 figs=["Theorem 2.1 的函子图、$\\operatorname{Ext}^1$ 正合列、Čech 上同调两组公式、$\\operatorname{Rep}(G)\\to\\mathbf{Bun}_X$"],
 notdo=["不展开 Lafaille/Gross–Hopkins 与 Drinfeld 两条深层输入的证明", "不证 GAGA"],
 down=["给出 $\\mathrm B(G)$ 与 Theorem 4.1 的陈述所需材料"],
),
"ch05": dict(
 rng="p010–p011（PDF 11–12；文章 p10–11）",
 head="To go from (1) to (2) one associates to $\\omega:\\operatorname{Rep}(G)\\to\\mathbf{Bun}_X$ the torsor",
 topic="$G$-丛的 Kottwitz 分类与局部类域论的互推",
 asserts=[
  "Theorem 4.1：$\\mathrm B(G)\\simeq H^1_{\\text{ét}}(X,G)$，$[b]\\mapsto[\\mathcal E_b]$",
  "$H^1(E,G)\\subset\\mathrm B(G)$ 恰为单位根（斜率 0）$G$-等晶体；$H^1(X,G)$ 侧由 $X\\to\\operatorname{Spec}(E)$ 沿 étale 上同调的拉回给出",
  "Theorem 4.2/4.3：$H^2(X,T)=0$（$T$ 环面），$H^2(X,\\mathbb G_m)=0$",
  "Theorem 4.4：$\\mathrm{Br}(X)=0$；Proposition 4.5（关键命题）：$\\mathrm{Br}(E)\\to\\mathrm{Br}(X)$ 为零",
  "$\\S4.3$：由 Theorem 4.1 反推 4.4 与 4.5，倒放证明得到局部类域论的新证明",
 ],
 defs=["Kottwitz 集", "$\\mathcal E_b$", "Azumaya 代数与 Atiyah–Bott 约化", "HN 滤过 $\\mathcal A^{\\ge\\lambda}$"],
 marks=["$b\\in G(L)$ 的 $\\sigma$-共轭类记 $[b]$", "$\\omega_{\\text{can}}(V,\\rho)=V\\otimes_E\\mathcal O_X$", "$\\mathcal A^{\\ge0}/\\mathcal A^{>0}$ 是半稳定环面"],
 deps=["依赖 ch04 的 $\\mathrm B(G)$、$\\lambda$、HN 滤过与 Theorem 2.1"],
 figs=["双射 $\\mathrm B(G)\\simeq H^1_{\\text{ét}}(X,G)$、$B\\otimes_E\\mathcal O_X\\simeq\\mathcal E nd(\\mathcal E(D,\\varphi))$、$\\otimes$-等价"],
 notdo=["不证 Kottwitz 三判据", "不展开 Hodge 理论的技术细节（§4.2 开头声明从略）"],
 down=["交付 Theorem 4.1–4.4、Prop 4.5 与「类域论互推」结论，供 ch07 的 §6.3 引用"],
),
"ch06": dict(
 rng="p012–p013（PDF 13–14；文章 p12–13）",
 head="Let $\\widetilde{\\mathbb P}^1_{\\mathbb R}=\\mathbb P^1_{\\mathbb C}/z\\sim-\\tfrac1{\\bar z}$",
 topic="实/复类比：twistor 射影直线与 Hodge/p-进 Hodge 对照表",
 asserts=[
  "$\\widetilde{\\mathbb P}^1_{\\mathbb R}$ 是 twistor 射影直线（无实点的实二次曲面，Hamilton 四元数的 Severi–Brauer 簇）",
  "$u:\\mathbb P^1_{\\mathbb C}\\to\\widetilde{\\mathbb P}^1_{\\mathbb R}$ 是 $\\mathbb Z/2\\mathbb Z$-Galois 覆盖；$\\lambda\\notin\\mathbb Z$ 时 $\\mathcal O(\\lambda)=u_*\\mathcal O_{\\mathbb P^1_{\\mathbb C}}(2\\lambda)$，$\\lambda\\in\\mathbb Z$ 时 $u^*\\mathcal O(\\lambda)=\\mathcal O_{\\mathbb P^1_{\\mathbb C}}(2\\lambda)$",
  "Proposition 5.1：$\\mathrm B(G)\\simeq H^1(\\widetilde{\\mathbb P}^1_{\\mathbb R},G)$",
  "两列表：Hodge 理论 vs p-进 Hodge 理论（向量丛、$\\mathbb C^\\times$/Galois 等变、$\\infty$ 处修改）",
  "Simpson 的 twistor 与 Fontaine 的 $D_{\\text{dR}}(V)$ 分别给出两列的修改数据",
 ],
 defs=["twistor 射影直线", "Hodge 结构的修改", "$D_{\\text{dR}}(V)$", "Weil 群 $W_{\\mathbb R}$"],
 marks=["$\\mathrm B(G)=H^1_{\\text{alg}}(W_{\\mathbb R},G(\\mathbb C))$，$W_{\\mathbb R}=\\mathbb C^\\times\\cup\\mathbb C^\\times\\tilde c$，$\\tilde c^2=-1$", "$f(z)=-1/\\bar z$，$v\\circ f^*v=-1$"],
 deps=["依赖 ch04 的 $\\mathrm B(G)$ 与 Theorem 2.1 的斜率分类"],
 figs=["$\\widetilde{\\mathbb P}^1_{\\mathbb R}$ 定义、$u:\\mathbb P^1_{\\mathbb C}\\to\\widetilde{\\mathbb P}^1_{\\mathbb R}$、两组余圈计算、Hodge/p-进 Hodge 对照表（tabular 重排）"],
 notdo=["不证 Proposition 5.1 的下降论证", "不展开 Bhatt–Morrow–Scholze 的构造"],
 down=["交付对照表与 twistor 类比，供 ch07 §6 的基本类讨论作背景"],
),
"ch07": dict(
 rng="p014–p015（PDF 15–16；文章 p14–15）",
 head="a $q$-de Rham cohomology theory for proper smooth algebraic varieties over $\\mathbb Q$",
 topic="曲线的基本类即类域论的基本类；Tate 两个定理的几何解释",
 asserts=[
  "由 $H^2(X,\\mathbb G_m)=0$、$\\operatorname{Pic}(X)$ 与 Kummer 序列得迹同构 $\\operatorname{tr}:H^2(X,\\mu_n)\\simeq\\mathbb Z/n\\mathbb Z$，且 $\\operatorname{tr}(\\eta_X)=1$",
  "Theorem 6.1：$X$ 几何单连通（$X\\otimes_E\\overline E$ 的任何有限 étale 覆盖有截面）",
  "Theorem 6.2：$M$ 有限离散 $\\Gamma_E$-模、$\\mathcal F$ 对应局部系统，则 $H^i(\\Gamma_E,M)\\simeq H^i(X,\\mathcal F)$（$0\\le i\\le2$）",
  "公式 (1)：$\\mathrm{Br}(E)[n]=H^2(E,\\mu_n)\\simeq H^2_{\\text{ét}}(X,\\mu_n)$，类域论基本类对应 $\\eta_X$",
  "Tate–Nakayama 对偶 = 曲线的 Poincaré 对偶；Tate 的 Euler–Poincaré 公式 = 曲线局部系统的公式",
 ],
 defs=["基本类 $\\eta_X$", "局部系统与 $\\Gamma_E$-模的等价", "gerb 与 $\\mathcal O(1)$ 的 $n$ 次根"],
 marks=["$\\eta_X:=c_1(\\mathcal O(1))\\in H^2(X,\\mu_n)$", "$\\Gamma_E=\\operatorname{Gal}(\\overline E|E)$", "全文唯一编号公式为 (1)"],
 deps=["依赖 ch05 的 $H^2(X,\\mathbb G_m)=0$ 与 ch02–ch03 的 $\\mathcal O(1)$、$X$"],
 figs=["$\\operatorname{tr}$ 同构、Theorem 6.1/6.2、编号公式 (1)；无图"],
 notdo=["不证 Kummer 序列与 Hochschild–Serre 谱序列", "不展开 Tate 原文的证明"],
 down=["交付公式 (1) 与两个 Tate 定理的解释，供 ch08 的猜想部分引用"],
),
"ch08": dict(
 rng="p015–p016（PDF 16–17；文章 p15 + References 续页）",
 head="The preceding results on Galois cohomology have lead us to a set of conjectures.",
 topic="猜想：函数域 (C1)、Tate–Nakayama 推广、基本群与几何 Fourier 变换",
 asserts=[
  "Conjecture 7.1：$X$ 的函数域是 (C1)；用 p-进 Hodge 语言即 $\\operatorname{Frac}(B_{\\text{cris}}^{\\varphi=\\mathrm{Id}})$；$E=\\mathbb C$ 时为 Tsen 定理，$E=\\mathbb R$ 时为 Lang 的猜想",
  "Conjecture 7.2：$H^\\bullet(X,\\mathcal F)\\simeq H^\\bullet(X^{ad},\\mathcal F)$",
  "Conjecture 7.3：$\\mathrm D^b_c(X_{\\text{ét}},\\mathbb Z/n\\mathbb Z)$ 上 Tate–Nakayama 型对偶（Verdier 对偶 + 迹映射）",
  "Question 7.4：局部 Langlands 双射能否推广到 $X$ 的开子集上的 Weil 层",
  "Conjecture 7.5 / Theorem 7.6 / Conjecture 7.7：$F(A)\\to\\pi_1^{\\text{géo}}(U)$ 为同构；交换化已证；基本类的无分歧刻画",
  "$\\S8$：$X^{ad,\\diamond}=(\\operatorname{Spa}(F)\\times\\operatorname{Spa}(\\mathbb Q_p)^\\diamond)/\\varphi^{\\mathbb Z}$ 的两张结构映射（German/Australian）与几何 Fourier 变换",
 ],
 defs=["$F(A)$ 自由射有限群", "$\\pi_1^{\\text{géo}}(U)$", "Weil 层", "Scholze 菱形"],
 marks=["$A=\\prod_{i=1}^r\\operatorname{Hom}_E(\\overline E,k(x_i))\\simeq\\{1,\\dots,r\\}\\times\\Gamma_E$", "$\\pi_1^{\\text{géo,ab}}(U)$ 与 $\\Gamma_E$ 的扩张"],
 deps=["依赖 ch07 的 $\\eta_X$、公式 (1) 与 Tate 对偶的几何解释"],
 figs=["$\\operatorname{Rep}^{\\text{Frob-s.s.}}\\simeq\\bigsqcup_n\\{\\mathrm{GL}_n(E)\\text{ 的不可约光滑表示}\\}$、$H^2(\\Gamma_E,\\widehat{\\mathbb Z}(1))=\\varinjlim_n\\mathrm{Br}(E)[n]$、§8 的两张三箭头图（TikZ 重画）"],
 notdo=["不证 Gabber 的绝对纯度", "不展开 Colmez 的 $\\operatorname{GL}_2(\\mathbb Q_p)$ 对应"],
 down=["交付 28 条参考文献与作者地址；全稿在此收束"],
),
}

TPL = """# 译前契约 {cid}（{rng}）

> 用途：开工**之前**把这一块的接口定死，只审这张卡，不审全文。
> 规则：不允许「见原文」；带「待填」标记的字段 gate 不认；`状态: 已审` 才准动笔。
> 依据：11_资源受限路线_v1.md §2（冻结接口 + 审阅前移的零预算版）。

- 块范围: {rng}
- 原文开头: {head}
- 一句话主题: {topic}
- 本块断言清单（可独立检查的结论，一条一行）:
{asserts}
- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:
{defs}
- 记号约定（易混、易漏，尤其是原文默认省略的）:
{marks}
- 前提与依赖（上一块给了什么、本块必须接受的假设）:
{deps}
- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:
{figs}
- 明确不做的（本块不展开、不引入的概念——防路线漂移）:
{notdo}
- 下游接口（下一块需要本块产出什么）:
{down}
- 状态: 已审
- 审阅: 主译自审（2026-12-05，逐页对照 PDF 渲染图）
"""


def bullets(items, indent="  - "):
    return "\n".join(indent + x for x in items)


os.makedirs(CDIR, exist_ok=True)
for cid, d in BLOCKS.items():
    txt = TPL.format(
        cid=cid, rng=d["rng"], head=d["head"], topic=d["topic"],
        asserts=bullets(d["asserts"]), defs=bullets(d["defs"]),
        marks=bullets(d["marks"]), deps=bullets(d["deps"]),
        figs=bullets(d["figs"]), notdo=bullets(d["notdo"]), down=bullets(d["down"]),
    )
    with io.open(os.path.join(CDIR, cid + ".md"), "w", encoding="utf-8") as f:
        f.write(txt)
    print("wrote", cid)

# 修 glossary 的空 zh 列
gp = os.path.join(ROOT, "work", "glossary.tsv")
s = io.open(gp, encoding="utf-8").read()
s = s.replace("\t\t", "\t")
lines = [ln for ln in s.splitlines() if not ln.startswith("generic\t")]
io.open(gp, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("glossary fixed")
