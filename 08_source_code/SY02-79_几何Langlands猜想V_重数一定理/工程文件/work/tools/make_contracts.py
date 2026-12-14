# -*- coding: utf-8 -*-
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
W = os.path.join(ROOT, "工程文件", "work")
C = os.path.join(W, "contracts")
os.makedirs(C, exist_ok=True)

items = {
"ch00": ("front/译者说明", "交代底本、译名、版本与体例，不含数学断言。",
         ["本文件仅说明译底、版本与体例", "不引入正文任何定理或记号"],
         ["无"], ["无"], ["底本 arXiv:2409.09856，62 页，版本 v1.1"], ["§0 体例"], ["不翻译原文的致谢与个人致谢"], ["向 ch01 提供正文入口"]),
"ch01": ("Introduction（引言）", "给出 GLC 五篇中的位置、重数一证明的三条观察与全篇结构。",
         ["$\\BL_G$ 是 GLC I 构造的函子，GLC 断言其为等价", "由 III 的可约轨迹同构与 IV 的结构把问题化到不可约轨迹", "三条观察推出 $\\CA_{G,\\mathrm{irred}}\\simeq\\mathcal O$：单连通性、CM/余维、真空 Poincaré 自同态", "§8 的 2-FM 处理非平凡中心"],
         ["GLC", "A_G", "A_{G,irred}", "重数一", "半扭 D-模", "真空 Poincaré 层"],
         ["引言无编号节，公式为 (0.1)–(0.12)；$\\LS_\\cG$ 与 $\\LS_\\cG$ 上下标严格保留"],
         ["需接受 I（构造）、III（可约轨迹）、IV（$A_{G,\\mathrm{irred}}$ 经典向量丛）已证结果"],
         ["式 (0.1)–(0.12)：照抄，不改写公式"], ["不证任何主定理；仅概述"], ["§2 起的所有编号与记号来源"]),
"ch02": ("Summary of the preceding results（§1）", "列出 GLC I–IV 将在本文用到的结果并给出 GLC 的等价形式。",
         ["GLC 的陈述：$\\BL_G$ 是等价（Conjecture 1.1.3）", "$\\BL_G$ 保守、有左伴随；GLC 等价于 $\\CO\\to\\CA_G$ 同构", "限制到可约轨迹已知同构，故只需证不可约轨迹上的单位映射"],
         ["$\\IndCoh_\\Nilp$", "$\\CA_G$", "$\\CA_{G,\\on{irred}}$", "$\\wh\\iota^!$", "proper"],
         ["$\\wh\\iota^!$ 是闭嵌入满子范畴的右伴随；$\\wh\\iota^!\\simeq\\Fib(\\mathrm{Id}\\to\\jmath_*\\jmath^*)$"],
         ["GLC I 的 §1.1–1.2、GLC III 定理 17.1.2、GLC IV 定理 3.1.8/推论 4.2.5/命题 4.2.8"],
         ["式 (1.1)–(1.4)：照抄"], ["不在这里证明引用结果"], ["ch03–ch08 反复引用本节的等价与记号"]),
"ch03": ("Reduction to almost simple simply-connected G（§2）", "把 GLC 从一般约化群归约到几乎单、单连通群。",
         ["命题 2.1.6：$\\phi^!$ 与 $\\BL$ 的交换方块", "定理 2.3.5：换群等价的复合；推论 2.3.7/2.3.9/2.3.11", "任意同态分解为型 A（单射）与型 B（满射、核连通）"],
         ["almost simple", "almost isogeny", "z-extension 相关换群", "型 A/型 B"],
         ["殆同源只要求导群之间同源；$\\phi^!$、$\\phi_!$ 的上下标严格按原式"],
         ["需接受 GLC IV 的 $\\Phi$ 相容性与 GLC I 的函子相容性；$\\cG$ 为 Langlands 对偶群"],
         ["式 (2.1)–(2.20)：照抄"], ["不展开型 A 的 $\\Gr$ 分解细节在别处的证明"], ["ch04/ch06 可 assume 几乎单单连通"]),
"ch04": ("Low genus cases（§3）", "处理 $g=0$ 与 $g=1$ 的 GLC。",
         ["$g=0$ 时 $\\LS^{\\irred}=\\varnothing$，GLC 平凡", "$g=1$ 且 $G=SL_n$ 由 [GLC4, Conjecture 4.5.7]/[BKS] 得", "命题 3.3.5：$G\\neq PGL_n$ 伴随且 $g=1$ 时 $\\LS_\\sG^{\\irred}=\\varnothing$"],
         ["generic oper structure", "almost simple", "Riemann–Hilbert 对应"],
         ["此处 $\\sG$ 为伴随群；$SL_n$ 的 $\\cG=PGL_n$"],
         ["依赖 §2 归约与 GLC4 的定理 4.5.5/猜想 4.5.7；[KS]、[BFM]"],
         ["公式与命题 3.3.5 的证明照抄"], ["不重证 [KS]/[BFM] 的群论分类"], ["此后正文一律可设 $g\\geq2$"]),
"ch05": ("Calculation of the fundamental group（§4）", "计算 $\\LS_\\cG^{\\irred}$ 的基本群，证明它是 $Z_G$ 控制的。",
         ["命题 4.1.6：$\\Bun_\\cG\\to\\on{Ge}_{\\pi_1(\\cG)}(X)$ 在 $\\tau_{\\leq1}$ 上同构", "引理 4.2.5：每个 $\\mu_\\infty$-torsor 来自 $\\CL_{\\CP_{Z_G}}$", "定理 4.3.2：在 $g\\geq2$ 且排除 $g=2,A_1$ 时 $\\LS_\\cG^{\\irred}\\to\\Bun_\\cG$ 在 $\\tau_{\\leq1}$ 上同构", "推论 4.3.3：étale 局部系统分裂为线局部系统"],
         ["$\\on{Ge}_\\Gamma$", "$\\pi_{1,\\on{alg}}$", "$\\CL_{\\CP_{Z_G}}$", "$\\Bun^{\\stbl}$", "稳定轨迹"],
         ["$\\pi_1(\\cG)\\simeq(Z_G)^\\vee(1)$；Tate 扭与 Verdier 对偶方向保留"],
         ["依赖 §2、§3 的假设；GLC4 的 $\\LS^{\\irred}$ 光滑与 [BD] 的 $\\pi_0(\\LS)=\\pi_0(\\Bun)$"],
         ["式 (4.1)–(4.8)：照抄"], ["不重证 [BD] 的命题 2.11.4 与 [NR] 的经典结果"], ["ch06 用推论 4.3.3 证 $A_{G,\\irred}$ 的形状；ch08 用 $\\CL$"]),
"ch06": ("The core of the proof（§5）", "在 §4–§5.3 的几何输入下给出 GLC 的核心证明，并陈述中心作用与真空 Poincaré 自同态。",
         ["定理 5.1.5/5.1.7：中心平移与谱作用吻合", "定理 5.2.3/5.2.4：真空 Poincaré 自同态为标量，$H^i=0$（$i\\neq0$）", "定理 5.3.2/推论 5.3.3/命题 5.3.5：$\\LS_\\cG$ 的 CM 性与可约轨迹余维", "命题 5.4.2：$A_{G,\\irred}$ 是线丛 $\\CL_{\\CP_{Z_G}}$ 的直和", "§5.5 第 0–4 步推出 GLC"],
         ["真空 Poincaré 层", "$n_{\\CP_{Z_G},\\alpha}$", "Cohen–Macaulay", "含幺结合代数"],
         ["$\\wh\\iota^!$ 是右伴随；$\\jmath:\\LS^{\\irred}\\hookrightarrow\\LS$；$\\CL_{\\CP_{Z_G}}$ 的上标 $-1$ 为对偶"],
         ["依赖 §4（推论 4.3.3、定理 4.3.2）、GLC I 的 $\\BL$ 构造、GLC IV 的 $A_{G,\\irred}$ 向量丛性；§5.2 证明在 §6，§5.3 的几何证明在 §7，§5.1 的证明在 §8"],
         ["式 (5.1)–(5.7)：照抄；第 0 步式 (5.2)、(5.3)，第 1 步 (5.4)，第 2 步 (5.5)，第 3 步 (5.6)(5.7)"], ["不在这里证明 §6–§8 的引理"], ["ch07/ch08 实现 §5 承诺的证明；全文核心结论"]),
"ch07": ("The vacuum Poincaré object（§6）", "计算真空 Poincaré 对象的自同态，证明定理 5.2.3/5.2.4/5.2.7/5.2.8。",
         ["$\\on{Poinc}^{\\on{Vac,glob}}_{G,!}$ 沿 $\\Bun_{N,\\rho(\\omega_X)}\\to\\Bun_G$ 的 !-直像", "将映射分解为 $\\Bun_{N,\\rho(\\omega_X)}\\to\\Bun_{N,\\rho(\\omega_X)}/T\\hookrightarrow\\Bun_B^{(g-1)\\cdot2\\rho}\\to\\Bun_G$", "化到 $\\BA^r/T$ 上的 Gauss 和 $\\on{C}^\\cdot_c(\\BG_m,\\on{exp}|_{\\BG_m}\\otimes\\Psi)$ 为一维"],
         ["contraction principle", "Kummer 层", "torsor tower", "Gauss 和"],
         ["$g\\geq2$ 保证 $(g-1)\\cdot2\\rho\\in\\Lambda_G^{++}$；$Z_G=\\ker(T\\to T_{\\on{ad}})$"],
         ["依赖 §5.2 的问题设定与 §5.1 的中心分解标记；[DG] 定理 7.4.3(1')；[GLC1] §1.3.6"],
         ["式 (6.1)–(6.5)：照抄"], ["不重证 contraction principle 与 Kummer/Fourier 变换的标准性质"], ["ch08 用定理 5.1.5/5.1.7 的证明（在 §8）反哺 §5.1"]),
"ch08": ("Geometry of Bun_G（§7）", "证明 §4–§5 所用的 $\\Bun_G$ 与 $\\LS_G$ 的几何性质。",
         ["命题 4.1.6 的证明（z-扩张与基本群）", "命题 4.3.5：不稳定轨迹余维 $\\geq2$", "命题 5.3.5：$\\LS_\\cG^{\\irred}$ 补集余维 $\\geq2$", "命题 4.3.8：$\\LS^{\\stbl}\\to\\Bun^{\\stbl}$ 光滑、满射、纤维仿射"],
         ["z-扩张", "稳定丛", "虚拟维数", "Atiyah 类", "准光滑"],
         ["$\\omega_X$ 在 $\\Bun_G$ 联络中指点典范线丛，而非对偶化层（正文警告）"],
         ["依赖附录 A 的稳定性定义、[AG] 的导出几何、[BMP] 等"],
         ["式 (7.1) 等照抄"], ["不重证 [BD]/[AG] 的已知结论；只给所需引理证明"], ["完成 §4、§5.3 的证明，使 ch06 核心证明成立"]),
"ch09": ("2-Fourier-Mukai transform（§8）", "用范畴层的 2-Fourier–Mukai 变换证明定理 5.1.5/5.1.7，并给出非纯内形式与算术变体。",
         ["2-FM 的定义与有限阿贝尔群例", "定理 8.3.3：Verdier 对偶给出的配对是 2-FM 型", "定理 8.6.8：两个自守范畴层在 2-FM 下对应", "推论 8.10.3/8.10.8：非纯内形式的 GLC", "§8.11：$\\mathbb F_p$ 上 $\\ell$-进算术变体"],
         ["2-FM", "1-仿射", "sheaf of categories", "gerbe", "非纯内形式", "metaplectic"],
         ["原文 §8.2.1 的 $\\bC_2$ 为笔误（应为 $\\ul\\bC_1$）；§8.2.3 的 $\\CA_2$ 应为 $\\CA$；照录并加注；$T$ 为 Tate 扭记号"],
         ["依赖 §5.1 待证定理、[Ga3] 的 1-affineness、[GLC4] 的定理 3.1.5、[BD] 的 $\\Op$ 理论、[AGKRRV1] 的算术猜想"],
         ["式 (8.1)–(8.48)：照抄；ch09 末的 \\appendix 必须保留，ch10 才是附录 A"], ["不把 §8.11 的未证算术结果当定理"], ["反哺 ch06 的定理 5.1.5/5.1.7；给出非纯内形式接口"]),
"ch10": ("Review of (semi-)stability（附录 A）", "回顾 $G$-丛（半）稳定性，为正文 §4/§7 提供记号与判别。",
         ["定义 A.1.3：$\\langle2\\check\\rho_P,\\deg(\\CP_P)\\rangle\\leq0$（稳定时 $<0$）", "命题 A.2.2：半稳定/稳定等价于对 Borel 约化的 $\\deg(\\CP_B)$ 条件 (A.1)", "配对解释为 $\\fn(P)_{\\CP_P}$ 的次数"],
         ["$2\\check\\rho_P$", "余权格/权格", "$\\pi_{1,\\on{alg}}(M)$", "半稳定/稳定"],
         ["$2\\check\\rho_P=2\\check\\rho_G-2\\check\\rho_M$；$\\deg(\\CP_P)\\in\\pi_{1,\\on{alg}}(M)$ 通过配对延拓到 $\\Lambda$；原文 A.2.3 的 $2\\check\\rho_P$ 按文意应为 $2\\check\\rho_{P_i}$"],
         ["前面正文已用到的稳定性定义（[Ra]）；本附录独立可读"],
         ["式 (A.1)、(A.2)：照抄"], ["不重证 [DG] 引理 7.3.2 与 [Ra] 的原始构造"], ["供 §7.2/§7.3 引用，无下游章节"]),
}
for cid, (scope, topic, asserts, defs, marks, deps, formulas, notdo, down) in items.items():
    lines = [
        f"# 译前契约 {cid}",
        "",
        f"- 块范围: {scope}",
        f"- 一句话主题: {topic}",
        "- 本块断言清单（可独立检查的结论，一条一行）:",
    ]
    lines += [f"  - {a}" for a in asserts]
    lines.append("- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:")
    lines += [f"  - {d}" for d in defs]
    lines.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
    lines += [f"  - {m}" for m in marks]
    lines.append("- 前提与依赖（上一块给了什么、本块必须接受的假设）:")
    lines += [f"  - {d}" for d in deps]
    lines.append("- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:")
    lines += [f"  - {f} → 照抄，不改写数学" for f in formulas]
    lines.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
    lines += [f"  - {x}" for x in notdo]
    lines.append("- 下游接口（下一块需要本块产出什么）:")
    lines += [f"  - {x}" for x in down]
    lines += ["- 状态: 已审", "- 审阅: 首轮校订 2026-12-14（依据通读笔记、底本与译文的逐块核对）"]
    open(os.path.join(C, cid + ".md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("contracts written:", len(items))
