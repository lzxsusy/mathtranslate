# -*- coding: utf-8 -*-
import json, os
ROOT = r"D:/数译发布/gitee_shuyi/datasets/glc1/cards/concepts"
BOOK = "Gaitsgory–Raskin, GLC I (arXiv:2405.03599v3)"
def src(section, pages, anchor):
    return {"book": BOOK, "section": section, "pages": pages, "pdf_pages": list(pages), "anchor": anchor}
def ver(checks):
    return {"status": "source-only", "checked_on": "2026-12-09",
            "checks": [{"source": "原文", "entry": e, "asserts": a, "verdict": "match"} for e, a in checks]}
D = []

D.append({
 "id": "glc1/concept/vacuum-poincare-sheaf", "type": "concept", "track": "C",
 "title": "真空 Poincaré 层 $\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}$",
 "aliases": ["vacuum Poincaré sheaf", "Poinc^{Vac,glob}", "真空 Poincaré 层", "§1.3.7"],
 "summary": "自守侧的基本对象：由指数 D 模沿 $\\chi:\\operatorname{Bun}_{N,\\rho(\\omega_X)}\\to\\mathbb{G}_a$ 拉回再下推得到，用来定义粗化 Langlands 函子。",
 "question": "真空 Poincaré 层到底怎么造？为什么用指数 D 模的拉回再下推，而不是直接取某个常值层？",
 "definition": {"text": "§1.3.7 定义$$\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}:=\\mathbf{p}_{!}\\circ\\chi^{*}(\\exp)\\in\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G),$$其中 $\\exp\\in\\operatorname{D\\!-\\!mod}(\\mathbb{G}_a)$ 是指数 D 模，归一化使 $\\operatorname{add}^{*}(\\exp)\\simeq\\exp\\boxtimes\\exp$，即 $\\exp\\in\\operatorname{D\\!-\\!mod}(\\mathbb{G}_a)^{\\heartsuit}[-1]$；$\\chi$ 是 §1.3.6 定义的映射 $\\operatorname{Bun}_{N,\\rho(\\omega_X)}\\to\\mathbb{G}_a$，对每个 Dynkin 顶点 $i$ 用对应的次极小 Levi 子群读出扩张类 $\\chi_i$，再求和；$\\mathbf{p}:\\operatorname{Bun}_{N,\\rho(\\omega_X)}\\to\\operatorname{Bun}_G$ 是投影。因 $\\chi^{*}(\\exp)$ 完整（holonomic），$\\mathbf{p}_{!}$ 有定义。", "notation": "$\\operatorname{Bun}_{N,\\rho(\\omega_X)}$ 是 $N$-丛被 $\\rho(\\omega_X)$ 扭过的版本（$\\rho$ 是增根群 $\\mathbb{G}_m\\to N$ 的余特征）；$N\\subset B$ 是幂零根。上标 Vac 指“真空”（vacuum），不是“真空态”的物理意义。原文写 $\\check G$，本卡统一写 ${}^LG$。"},
 "key_points": [
  "指数 D 模的归一化是 $\\operatorname{add}^{*}(\\exp)\\simeq\\exp\\boxtimes\\exp$ 且 $\\exp\\in\\operatorname{D\\!-\\!mod}(\\mathbb{G}_a)^{\\heartsuit}[-1]$；这一步固定了后面所有平移量，换归一化会整体差一个平移。",
  "$\\chi$ 不是单个映射：对每个 Dynkin 顶点 $i$ 取次极小 Levi 的扩张类 $\\chi_i:\\operatorname{Bun}_{N_i,\\rho_i(\\omega_X)}\\to\\mathbb{G}_a$，再经乘积与求和合成（§1.3.6）。",
  "§1.3.8 用 $\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}$ 余表示出 $\\operatorname{coeff}^{\\mathrm{Vac,glob}}$，显式为 $C^{\\cdot}(\\operatorname{Bun}_{N,\\rho(\\omega_X)},\\mathbf{p}^{!}(-)\\otimes^{*}\\exp_{\\chi})$；原文脚注说明 $\\chi$ 严格说应换成 $-\\chi$，但因 $T$-等变而不影响。",
  "该对象是紧的，而 $\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})$ 紧生成且刚性，故对应的函子 $L^L_{G,\\mathrm{temp}}$ 保持紧性（§1.4.2）。",
  "§5.1.4 断言它属于缓增子范畴，证明方式是用局部 Whittaker 范畴 $\\operatorname{Whit}(G)_x$ 的局部—整体解释，细节留给续篇。"
 ],
 "formulas": ["\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}=\\mathbf{p}_{!}\\circ\\chi^{*}(\\exp)", "\\operatorname{coeff}^{\\mathrm{Vac,glob}}\\simeq C^{\\cdot}(\\operatorname{Bun}_{N,\\rho(\\omega_X)},\\mathbf{p}^{!}(-)\\otimes^{*}\\exp_{\\chi})"],
 "theorems": [],
 "pitfalls": [
  "把 $\\exp$ 当成函数 $e^{x}$：它是 $\\mathbb{G}_a$ 上的一个 D 模，满足加性卷积性质，住在上同调次数 $-1$。",
  "把 $\\operatorname{Poinc}^{\\mathrm{Vac,glob}}$ 与 Poincaré 线丛 $\\mathcal{L}_{\\mathrm{Poinc}}\\in\\operatorname{QCoh}(\\operatorname{Bun}_T\\times\\operatorname{Bun}_{{}^LT})$（§1.5 的几何 Satake 用）混为一谈：两者同名但住在不同范畴。",
  "漏掉 $\\chi$ 的“求和”步骤：单个 $\\chi_i$ 只读一个顶点，$\\chi$ 是把所有顶点加起来。",
  "忘记半步 twist：$\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}$ 住在 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$，不是未扭曲的 D 模范畴。"
 ],
 "related": ["glc1/concept/coarse-langlands-functor", "glc1/concept/hecke-action", "glc1/concept/langlands-functor", "glc1/concept/tempered-subcategory"],
 "sources": [src("§1.3.6–1.3.8", [12], "work/pages/p012.txt（真空 Poincaré 层的定义与 coeff 的显式）"), src("§1.4.2", [13], "work/pages/p013.txt（紧性）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("§1.3.7", "定义为 $\\mathbf{p}_{!}\\circ\\chi^{*}(\\exp)$"), ("§1.3.8", "coeff 的显式公式"), ("§1.4.2", "对象紧、函子保持紧性")])
})

D.append({
 "id": "glc1/concept/amplitude-bound", "type": "concept", "track": "D",
 "title": "振幅界：定理 2.1.2 与 $d$",
 "aliases": ["amplitude bound", "左振幅界", "Theorem 2.1.2", "§2.1"],
 "summary": "把主定理归约为“粗化函子有有界左振幅”，$d=\\dim(\\operatorname{LS}_{{}^LG})+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})-\\dim(\\operatorname{Bun}_G)$。",
 "question": "为什么“$L_{G,\\mathrm{coarse}}$ 有有界左振幅”能推出 $L_G$ 存在？这个界 $d$ 由什么决定，为什么不能对 $L_G$ 本身也期望有界？",
 "definition": {"text": "§2.1 把定理 1.6.2 拆成两条：命题 2.1.1（$\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$ 的紧对象下有界，即最终余连通）与定理 2.1.2（存在整数 $d$，使 $L_{G,\\mathrm{coarse}}[-d]$ 左 $t$-正合）。注 2.1.3 给出可取$$d=\\dim(\\operatorname{LS}_{{}^LG})+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})-\\dim(\\operatorname{Bun}_G),$$其中 $\\dim(\\operatorname{LS}_{{}^LG})$ 指底层经典代数叠的维数；$g>1$、$G$ 半单时 $\\operatorname{LS}_{{}^LG}$ 是经典 l.c.i.，该维数为 $(2g-2)\\dim G$；$G$ 有连通中心时经典预叠维数为 $(2g-2)\\dim(G)+\\dim(Z_G)$。", "notation": "$[-d]$ 是上同调平移；左 $t$-正合指把 $\\le 0$ 部分送到 $\\le -d$ 部分。$d$ 不是 $L_G$ 的振幅。"},
 "key_points": [
  "命题 2.1.1 与定理 2.1.2 合起来给出定理 1.6.2：紧对象上有界 + 粗化函子有左振幅界，就能把 $L_{G,\\mathrm{coarse}}$ 提升为取值在 $\\operatorname{IndCoh}_{\\operatorname{Nilp}}$ 的 $L_G$。",
  "定理 2.1.2 的证明走 §2.3：先用 Cousin 型论证归约到受限版本（定理 2.3.8，来自 [FR]），再用命题 2.3.2 把逐点的 $i^!_y$ 条件转成整体下界。",
  "§2.3.4 把左振幅具体写成 $d-\\dim(\\operatorname{Bun}_G)+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})$；§2.3.7 中与 [FR] 的 $t$-正合性配套的平移量 $[\\dim(\\operatorname{Bun}_G)-\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})]$ 也由它定出。",
  "注 2.1.6：定理 2.1.2 不蕴含 $L_G$ 有有界左振幅；除环面外 $L_G$ 的振幅无界，例如“常值层” $k_{\\operatorname{Bun}_G}$ 被送到无穷连通的对象。",
  "§2.1.4 提出问 2.1.5：$L_{G,\\mathrm{coarse}}$ 左振幅的实际最佳界是什么？原文只给充分界。"
 ],
 "formulas": ["L_{G,\\mathrm{coarse}}[-d]\\ \\text{左 }t\\text{-正合}", "d=\\dim(\\operatorname{LS}_{{}^LG})+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})-\\dim(\\operatorname{Bun}_G)"],
 "theorems": [{"name": "定理 2.1.2", "statement": "存在整数 $d$，使 $L_{G,\\mathrm{coarse}}[-d]$ 是左 $t$-正合的。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "把断言归约到受限版本（定理 2.3.8，来自 [FR]）。", "why": "受限版本的 $t$-正合性由 [FR] 证明，本篇只引用。"}, {"no": 2, "text": "用命题 2.3.2 把逐点条件转成整体下界。", "why": "命题 2.3.2 是 Cousin 型引理，对最终余连通的叠成立。"}], "gap_note": "关键是 [FR] 的定理 2.3.8，本篇未复述其证明。"}, "source": "§2.1–2.3 / p.17"}],
 "pitfalls": ["把 $d$ 当成 $L_G$ 的振幅界：注 2.1.6 明确说 $L_G$ 的振幅通常无界。", "把 $\\dim(\\operatorname{LS}_{{}^LG})$ 当成光滑维数：$\\operatorname{LS}_{{}^LG}$ 一般奇异，只有 $g>1$、$G$ 半单时才是 l.c.i.。", "忽略 $\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})$ 的贡献：界里三项缺一不可。"],
 "related": ["glc1/concept/langlands-functor", "glc1/concept/coarse-langlands-functor", "glc1/concept/restricted-langlands", "glc1/concept/tempered-subcategory"],
 "sources": [src("§2.1–2.3", [17], "work/pages/p017.txt（命题 2.1.1、定理 2.1.2、注 2.1.3）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("定理 2.1.2", "存在 $d$ 使 $L_{G,\\mathrm{coarse}}[-d]$ 左 $t$-正合"), ("注 2.1.3", "$d$ 的显式公式"), ("注 2.1.6", "$L_G$ 的振幅通常无界")])
})

D.append({
 "id": "glc1/concept/version-equivalence", "type": "concept", "track": "E",
 "title": "四版本等价（定理 3.5.6）",
 "aliases": ["Theorem 3.5.6", "version equivalence", "四版本等价", "§3.5.5"],
 "summary": "de Rham/Betti 与受限/全体四个 GLC 陈述两两逻辑等价，本篇把“证 GLC”归约成“证受限 Betti GLC”。",
 "question": "为什么只需证明受限 Betti 版本的 GLC？四个版本之间的箭头各由什么提供，哪些是形式推论、哪些需要真正的定理？",
 "definition": {"text": "定理 3.5.6 断言以下四条互相逻辑等价：(i) $L_G$ 是等价；(i$'$) $L^{\\mathrm{restr}}_G$ 是等价；(ii) $L^{\\mathrm{Betti}}_G$ 是等价；(ii$'$) $L^{\\mathrm{Betti,restr}}_G$ 是等价。其中 $L^{\\mathrm{restr}}_G:\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}_{\\operatorname{Bun}}(\\operatorname{Bun}_G)\\to\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}^{\\mathrm{restr}}_{{}^LG})$ 由 (2.1) 与 (3.7) 诱导，$L^{\\mathrm{Betti,restr}}_G$ 由 (3.6) 诱导。", "notation": "带撇的 (i$'$)、(ii$'$) 是“受限”版本：把 $\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})$ 换成 $\\operatorname{QCoh}(\\operatorname{LS}^{\\mathrm{restr}}_{{}^LG})$ 的张量积分解。$\\operatorname{LS}^{\\mathrm{restr}}$ 是受限变形（restricted deformation），不是“限制在紧子集上”。"},
 "key_points": [
  "(i)$\\Rightarrow$(i$'$) 与 (ii)$\\Rightarrow$(ii$'$) 是形式推论：分别由基变换等价 (3.7) 与 (3.6) 直接搬运。",
  "(i$'$)$\\Leftrightarrow$(ii$'$) 是 de Rham 与 Betti 两个受限版本之间的桥，由 §4.2.4 借 Riemann–Hilbert 对应搭起。",
  "(i$'$)$\\Rightarrow$(i) 与 (ii$'$)$\\Rightarrow$(ii) 是“受限 $\\Rightarrow$ 全体”的回升，由 §5 用缓增子范畴处理：全体 GLC $\\Leftrightarrow$ 全体缓增 GLC $\\Leftrightarrow$ 受限缓增 GLC $\\Leftrightarrow$ 受限 GLC。",
  "因此实际施工顺序是：先证受限 Betti 版本（§4），再沿等价链走到全体 de Rham 版本；这也是本系列后续各篇的分工依据。"
 ],
 "formulas": ["\\text{(i)}\\Leftrightarrow\\text{(i$'$)}\\Leftrightarrow\\text{(ii$'$)}\\Leftrightarrow\\text{(ii)}", "\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}_{{}^LG})\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})}\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})_{\\mathrm{restr}}\\simeq\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}^{\\mathrm{restr}}_{{}^LG})\\quad\\text{(3.7)}"],
 "theorems": [{"name": "定理 3.5.6", "statement": "上述 (i)、(i$'$)、(ii)、(ii$'$) 互相逻辑等价。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "由 (3.6)、(3.7) 得两条竖直箭头。", "why": "基变换等价把全体范畴分解成受限范畴的张量积。"}, {"no": 2, "text": "用 Riemann–Hilbert 证两条受限横边等价。", "why": "§4.2.4 把 de Rham 与 Betti 的受限范畴联系起来。"}, {"no": 3, "text": "用缓增子范畴证两条回升箭头。", "why": "§5 证明受限版与全体版只差缓增部分，而缓增部分由奇迹函子与 Eisenstein 分解控制。"}], "gap_note": "四条箭头分散在 §4 与 §5，本篇只给出归约与关键命题，完整证明依赖 [FR] 与 [AGKRRV]。"}, "source": "§3.5.5 / p.27"}],
 "pitfalls": ["把“互相逻辑等价”读成“其中一条蕴含其余”的单向链：箭头方向是 (i)$\\to$(i$'$)$\\to$(ii$'$)$\\to$(ii)，反向由另一组箭头补齐。", "忘记受限版的分母是 $\\operatorname{QCoh}(\\operatorname{LS}^{\\mathrm{restr}})$，不是 $\\operatorname{QCoh}(\\operatorname{LS})$。", "把 (ii$'$) 的定义域写成 $\\operatorname{Shv}^{\\mathrm{Betti}}_{1/2,\\operatorname{Nilp}}$：受限版用的是构造性层 $\\operatorname{Shv}^{\\mathrm{Betti,constr}}$。"],
 "related": ["glc1/conjecture/glc-conjecture", "glc1/concept/restricted-langlands", "glc1/concept/langlands-functor", "glc1/concept/betti-automorphic-category"],
 "sources": [src("§3.5.3–3.5.5", [27], "work/pages/p027.txt（定理 3.5.6 与四条陈述）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("定理 3.5.6", "四条陈述互相逻辑等价"), ("§3.5.5", "(i)$\\Rightarrow$(i$'$) 与 (ii)$\\Rightarrow$(ii$'$) 由 (3.6)、(3.7) 得出")])
})

D.append({
 "id": "glc1/concept/restricted-langlands", "type": "concept", "track": "D",
 "title": "受限 GLC 与受限变形 $\\operatorname{LS}^{\\mathrm{restr}}_{{}^LG}$",
 "aliases": ["restricted GLC", "restricted deformation", "受限 GLC", "§4.1"],
 "summary": "把局部系统叠换成它的受限变形，得到 GLC 的“受限”版本；它是四版本等价链的中转站，也是唯一能直接用 [FR] 的版本。",
 "question": "受限变形 $\\operatorname{LS}^{\\mathrm{restr}}$ 到底限制了什么？为什么 GLC 要先在受限版本上证，再回升到全体版本？",
 "definition": {"text": "§4.1 用受限变形把 Betti 侧的问题归约：令 $\\iota^{\\mathrm{Betti,spec}}:\\operatorname{QCoh}(\\operatorname{LS}^{\\mathrm{Betti}}_{{}^LG})_{\\mathrm{restr}}\\rightleftarrows\\operatorname{QCoh}(\\operatorname{LS}^{\\mathrm{Betti}}_{{}^LG})$ 为伴随对，$\\iota^{\\mathrm{Betti}}:\\operatorname{Shv}^{\\mathrm{Betti,constr}}_{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)\\hookrightarrow\\operatorname{Shv}^{\\mathrm{Betti}}_{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)$ 为构造性层的嵌入。于是 $L^{\\mathrm{Betti}}_{G,\\mathrm{coarse}}$ 诱导出受限函子 $L^{\\mathrm{Betti,restr}}_{G,\\mathrm{coarse}}$，并满足 $(\\iota^{\\mathrm{Betti,spec}})^R\\circ L^{\\mathrm{Betti}}_{G,\\mathrm{coarse}}\\simeq L^{\\mathrm{Betti,restr}}_{G,\\mathrm{coarse}}\\circ(\\iota^{\\mathrm{Betti}})^R$（§4.1.4）。", "notation": "$\\operatorname{LS}^{\\mathrm{restr}}$ 是 $\\operatorname{LS}$ 沿“形式幂零”方向的受限变形（[AG, §2]）；$\\operatorname{Shv}^{\\mathrm{Betti,constr}}$ 是构造性层（constructible sheaves）子范畴。上标 restr 与“限制在紧子集”无关。"},
 "key_points": [
  "受限变形的用处：$\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}_{{}^LG})\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})}\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})_{\\mathrm{restr}}\\simeq\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}^{\\mathrm{restr}}_{{}^LG})$（3.7），Betti 侧同理有 (3.6)。",
  "de Rham 与 Betti 的受限版本由 Riemann–Hilbert 对应连接（§4.2.4），这是定理 3.5.6 中下排横边的来源。",
  "受限 GLC 的自守侧是 $\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)=\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)\\otimes_{\\operatorname{QCoh}(\\operatorname{LS})}\\operatorname{QCoh}(\\operatorname{LS})_{\\mathrm{restr}}$（2.1），即只保留幂零支撑的部分。",
  "本篇只证到“受限 $\\Rightarrow$ 全体”的回升（§5），受限版本身的证明依赖 [FR]；后续第 II 篇把它接进 Kac–Moody 局部化。"
 ],
 "formulas": ["\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)\\simeq\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})}\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})_{\\mathrm{restr}}\\quad\\text{(2.1)}", "L^{\\mathrm{Betti,restr}}_G:\\operatorname{Shv}^{\\mathrm{Betti,constr}}_{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)\\to\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}^{\\mathrm{Betti,restr}}_{{}^LG})"],
 "theorems": [],
 "pitfalls": ["把 $\\operatorname{LS}^{\\mathrm{restr}}$ 理解为“紧支撑的局部系统”或“某个开子栈”：它是沿幂零方向的受限变形，参数化的是形式邻域信息。", "混淆 $\\iota^{\\mathrm{Betti,spec}}$ 与 $\\iota^{\\mathrm{Betti}}$：前者在 $\\operatorname{QCoh}$ 层面，后者在层范畴层面。", "忘记受限版仍需幂零支撑：$\\operatorname{IndCoh}_{\\operatorname{Nilp}}$ 的下标不能省。"],
 "related": ["glc1/concept/version-equivalence", "glc1/concept/indcoherent-nilpotent-support", "glc1/concept/betti-automorphic-category", "glc1/concept/langlands-functor"],
 "sources": [src("§4.1", [28], "work/pages/p028.txt（受限版本的归约与 (4.1.4)）"), src("§3.5.3–3.5.4", [26, 27], "work/pages/p026.txt–p027.txt（(3.6)、(3.7)）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("§3.5.3", "受限 Betti 函子的定义"), ("§4.1.4", "两个比较函子的交换关系"), ("(3.7)", "受限分解等价")])
})

D.append({
 "id": "glc1/concept/tempered-subcategory", "type": "concept", "track": "E",
 "title": "缓增子范畴 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}$",
 "aliases": ["tempered subcategory", "缓增子范畴", "tempered GLC", "§5.1"],
 "summary": "由 [AG, §17.8.4] 定义的子范畴，是“受限 GLC 回升到全体 GLC”的关键；其与点的无关性曾只是猜想。",
 "question": "缓增子范畴是什么，为什么“受限 GLC”与“全体 GLC”之间只差它？它和“有界”“尖点”子范畴是什么关系？",
 "definition": {"text": "§5.1.2 引入 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}\\hookrightarrow\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$，定义如 [AG, §17.8.4]，并记 $u\\dashv u^R$ 为嵌入与其右伴随。由 $\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}\\in\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}$（§5.1.4）与 Hecke 作用保持缓增性，$L_{G,\\mathrm{coarse}}$ 分解为 $u^R$ 后接 $L_{G,\\mathrm{temp}}$，得到交换图 (5.1)。§5.1.5 再置 $\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)_{\\mathrm{temp}}:=\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)\\cap\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}$，并得受限交换图 (5.2)。", "notation": "“缓增”（tempered）借自表示论的 tempered representation 译法，此处专指 [AG, §17.8.4] 的子范畴，不是“有界”或“尖点”的同义词。$u^R$ 是“取缓增部分”的函子。"},
 "key_points": [
  "定义依赖点 $x\\in X$ 的选取；与点无关起初只是猜想，由 Beraldo（未发表）与 Faergeman–Raskin（[FR, §2.6.2]）分别证明（注 5.1.3）。",
  "缓增子范畴是局部化：$u:\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}\\rightleftarrows\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G):u^R$，实际用起来把全范畴视作缓增范畴的局部化更方便。",
  "§5.1.4：真空 Poincaré 层是缓增的，故 $L^L_{G,\\mathrm{temp}}$ 的像落在缓增子范畴，$L_{G,\\mathrm{coarse}}$ 因此穿过 $u^R$。",
  "§5.2–5.4 证明：全体缓增 GLC $\\Leftrightarrow$ 受限缓增 GLC $\\Leftrightarrow$ 受限 GLC，于是“受限 $\\Rightarrow$ 全体”成立。",
  "缓增版 GLC 本身也是 GLC 的一个等价版本，不是额外假设；但它以 $L_G$ 的左伴随存在性为前置（注 5.1.1 提到 [AGKRRV, §21.4] 的另一证明）。"
 ],
 "formulas": ["u:\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}\\rightleftarrows\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G):u^R", "\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}(\\operatorname{Bun}_G)_{\\mathrm{temp}}=\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})}\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})_{\\mathrm{restr}}"],
 "theorems": [{"name": "缓增 GLC 的等价链（§5 总述）", "statement": "全体 GLC $\\Leftrightarrow$ 全体缓增 GLC $\\Leftrightarrow$ 受限缓增 GLC $\\Leftrightarrow$ 受限 GLC。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "$u^R$ 把 $L_{G,\\mathrm{coarse}}$ 分解，得到 $L_{G,\\mathrm{temp}}$。", "why": "真空层缓增，Hecke 作用保持缓增。"}, {"no": 2, "text": "对 (5.1) 张量 $\\operatorname{QCoh}(\\operatorname{LS})_{\\mathrm{restr}}$ 得受限图 (5.2)。", "why": "受限分解 (2.1) 与 $u^R$ 相容。"}, {"no": 3, "text": "用奇迹函子与 Eisenstein/尖点分解证两个关键命题 5.2.3、5.2.4。", "why": "它们把 $L_{G,\\mathrm{temp}}$ 的全忠实性化归为紧对象上的计算。"}], "gap_note": "完整证明分散在 §5.2–5.4，且用到 [FR] 与 [Be1] 的外部结果。"}, "source": "§5.1–5.4 / p.33"}],
 "pitfalls": ["把“缓增”与“有界”“尖点”混同：注 5.1.3 明确它们不同。", "把 $u$ 与 $u^R$ 的方向读反：$u$ 是嵌入，$u^R$ 取缓增部分。", "认为缓增 GLC 是无条件定理：它仍是 GLC 的等价版本，且注 5.1.1 说 $L_G$ 左伴随的存在性在当时尚未证。", "忘记 $\\operatorname{D\\!-\\!mod}^{1/2,\\operatorname{Nilp}}_{\\mathrm{temp}}$ 还要再交幂零支撑。"],
 "related": ["glc1/concept/langlands-functor", "glc1/concept/version-equivalence", "glc1/concept/restricted-langlands", "glc1/concept/miraculous-functor"],
 "sources": [src("§5.1", [33], "work/pages/p033.txt（缓增子范畴的定义与 (5.1)）"), src("§5.1.5", [34], "work/pages/p034.txt（(5.2) 与受限缓增范畴）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("§5.1.2", "缓增子范畴与 $u\\dashv u^R$"), ("注 5.1.3", "与点无关性由 Beraldo、Faergeman–Raskin 证明"), ("§5.1.4", "真空层缓增、$L_{G,\\mathrm{coarse}}$ 分解")])
})

D.append({
 "id": "glc1/concept/miraculous-functor", "type": "concept", "track": "E",
 "title": "奇迹函子 $\\operatorname{Mir}_{\\operatorname{Bun}_G}$",
 "aliases": ["miraculous functor", "Mir functor", "奇迹函子", "§5.3.2"],
 "summary": "把余可截断子范畴与全范畴等同起来的等价，是命题 5.2.3 证明的第一步；名字里的“奇迹”指它把两个看似不同的范畴等同。",
 "question": "奇迹函子是什么，为什么它是等价？它在命题 5.2.3 的证明里替换掉了哪一步困难？",
 "definition": {"text": "§5.3.2 使用 [Ga1, Sect. 3.1.1] 的函子$$\\operatorname{Mir}_{\\operatorname{Bun}_G}:\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{co}}\\to\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G),$$并由 [Ga1, Theorem 3.1.5] 知它是等价。这里下标 $\\mathrm{co}$ 表示余可截断（co-truncative）子范畴。证明命题 5.2.3 时，利用 $\\operatorname{Mir}^{-1}_{\\operatorname{Bun}_G}\\circ(j_U)_!\\simeq(j_U)_{*,\\mathrm{co}}\\circ\\operatorname{Mir}^{-1}_U$ 与 $(j_U)^*_{\\mathrm{co}}\\simeq(j_U)^*\\circ\\mathrm{Id}^{\\mathrm{nv}}$，把“反缓增对象被湮灭”化归为“$\\mathrm{Id}^{\\mathrm{nv}}$ 的像落在缓增子范畴”。", "notation": "$\\mathrm{co}$ 是 co-truncative（余可截断），不是“余集”；$\\mathrm{Id}^{\\mathrm{nv}}$ 是朴素函子（naive functor），与奇迹函子不同：前者把余可截断对象忘回全范畴。"},
 "key_points": [
  "奇迹函子是等价（[Ga1, Theorem 3.1.5]），因此可以自由地在其两侧搬运对象，这正是 §5.3.3 能假设 $U$ 余可截断的原因。",
  "关键交换式：$\\operatorname{Mir}^{-1}_{\\operatorname{Bun}_G}\\circ(j_U)_!\\simeq(j_U)_{*,\\mathrm{co}}\\circ\\operatorname{Mir}^{-1}_U$，其中 $(j_U)_{*,\\mathrm{co}}$ 是重言函子（[DG1, Lemma 4.4.12]）。",
  "第二个关键式：$(j_U)^*_{\\mathrm{co}}\\simeq(j_U)^*\\circ\\mathrm{Id}^{\\mathrm{nv}}$（[Ga1, Corollary 2.1.5]），把对偶问题转成朴素函子的像的问题。",
  "最后一步用 [Be1, Theorem B]：$\\mathrm{Id}^{\\mathrm{nv}}$ 的本质像含于缓增子范畴，故反缓增部分被湮灭，命题 5.2.3 得证。",
  "名字的来源：它把“紧对象的 $!$-扩张”这一侧与“重言函子”这一侧互换，使一个关于 $\\operatorname{Hom}$ 的消没问题变成关于像的包含问题。"
 ],
 "formulas": ["\\operatorname{Mir}_{\\operatorname{Bun}_G}:\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{co}}\\xrightarrow{\\sim}\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)", "\\operatorname{Mir}^{-1}_{\\operatorname{Bun}_G}\\circ(j_U)_!\\simeq(j_U)_{*,\\mathrm{co}}\\circ\\operatorname{Mir}^{-1}_U"],
 "theorems": [{"name": "奇迹函子是等价（[Ga1, Theorem 3.1.5]）", "statement": "$\\operatorname{Mir}_{\\operatorname{Bun}_G}$ 是范畴等价。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "引用 [Ga1, Theorem 3.1.5]。", "why": "这是 [Ga1] 关于奇迹函子的主定理，本篇不重复证明。"}], "gap_note": "整条引用 [Ga1]，本篇未给证明。"}, "source": "§5.3.2 / p.36"}],
 "pitfalls": ["把 $\\mathrm{co}$ 读成“余集”或“对偶”：它是余可截断（co-truncative）子范畴。", "把奇迹函子与 $\\mathrm{Id}^{\\mathrm{nv}}$ 混同：前者是等价，后者只是遗忘函子，两者的像不同。", "以为奇迹函子只对 $\\operatorname{Bun}_G$ 存在：它对每个余可截断开子叠 $U$ 都有版本 $\\operatorname{Mir}_U$，交换式里两者同时出现。"],
 "related": ["glc1/concept/tempered-subcategory", "glc1/concept/langlands-functor", "glc1/concept/eisenstein-subcategory", "glc1/concept/automorphic-category"],
 "sources": [src("§5.3.2–5.3.4", [36], "work/pages/p036.txt（奇迹函子与命题 5.2.3 的证明）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("§5.3.2", "奇迹函子定义为 $\\operatorname{D\\!-\\!mod}^{1/2}_{\\mathrm{co}}\\to\\operatorname{D\\!-\\!mod}^{1/2}$ 且为等价"), ("§5.3.3", "交换式 $\\operatorname{Mir}^{-1}\\circ(j_U)_!\\simeq(j_U)_{*,\\mathrm{co}}\\circ\\operatorname{Mir}^{-1}_U$"), ("§5.3.4", "$(j_U)^*_{\\mathrm{co}}\\simeq(j_U)^*\\circ\\mathrm{Id}^{\\mathrm{nv}}$")])
})

D.append({
 "id": "glc1/concept/eisenstein-subcategory", "type": "concept", "track": "E",
 "title": "Eisenstein 子范畴与尖点子范畴",
 "aliases": ["Eisenstein subcategory", "cusp subcategory", "Eisenstein 子范畴", "§5.4"],
 "summary": "用真抛物子群的 Eisenstein 函子生成的全子范畴，与其右正交补（尖点）一起把 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$ 拆成可控的两块。",
 "question": "为什么 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$ 的紧对象可以由缓增紧对象与 Eisenstein 级数拼出来？尖点子范畴在其中扮演什么角色？",
 "definition": {"text": "§5.4.1 定义 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Eis}}\\subset\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$ 为由 Eisenstein 函子 $\\operatorname{Eis}_!:\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_M)\\to\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$（$P$ 取遍 $G$ 的真抛物子群）生成的全子范畴。§5.4.2 令其右正交补为尖点子范畴 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{cusp}}:=(\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Eis}})^{\\perp}$，并断言引理 5.4.3：$\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}^c$ 与 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Eis}}^c$ 中的对象生成全范畴。", "notation": "$\\perp$ 是右正交补（Hom 消没），不是“对偶”。$\\operatorname{Eis}_!$ 是 $!$-推进版本的 Eisenstein 函子；谱侧对应物是 $\\operatorname{Eis}^{\\mathrm{spec}}$。"},
 "key_points": [
  "引理 5.4.3 的证明：令 $\\mathbf{e}$ 为尖点子范畴的嵌入、$\\mathbf{e}^L$ 为其左伴随（原文误作右伴随，见译注），把 $\\mathbf{e}^L\\circ\\mathbf{u}$ 说成局部化，其右伴随为 $\\mathbf{u}^R\\circ\\mathbf{e}$。",
  "关键输入是 [Be1, Theorem A]：$\\mathbf{e}$ 的本质像含于缓增子范畴，故 $\\mathbf{e}$ 分解为 $\\mathbf{u}\\circ\\mathbf{e}_{\\mathrm{temp}}$，于是 $\\mathbf{u}^R\\circ\\mathbf{u}\\circ\\mathbf{e}_{\\mathrm{temp}}\\simeq\\mathbf{e}_{\\mathrm{temp}}$，右伴随全忠实。",
  "谱侧对应：$\\operatorname{IndCoh}_{\\operatorname{Nilp}}(\\operatorname{LS}_{{}^LG})$ 由 $\\operatorname{QCoh}(\\operatorname{LS})^c$ 与谱 Eisenstein 像的紧对象生成（[AG, Theorem 13.3.6]），这给出命题 5.2.4 的两条待证断言。",
  "引理 5.4.6（$L_{G,\\mathrm{coarse}}\\circ\\operatorname{Eis}_!\\simeq\\operatorname{Eis}^{\\mathrm{spec}}_{\\mathrm{coarse}}\\circ L_{M,\\mathrm{coarse}}$）只陈述、证明推给本系列后续论文（第 III 篇把它补全）。",
  "归纳结构：命题 5.2.4 对半单秩归纳，用 $L_{G,\\mathrm{temp}}$ 全忠实与引理 5.4.6 把 Eisenstein 部分从 Levi 子群搬上来。"
 ],
 "formulas": ["\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{cusp}}:=(\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Eis}})^{\\perp}", "L_{G,\\mathrm{coarse}}\\circ\\operatorname{Eis}_!\\simeq\\operatorname{Eis}^{\\mathrm{spec}}_{\\mathrm{coarse}}\\circ L_{M,\\mathrm{coarse}}\\quad\\text{(引理 5.4.6)}"],
 "theorems": [{"name": "引理 5.4.3", "statement": "$\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{temp}}^c$ 与 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Eis}}^c$ 生成 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "取尖点子范畴的嵌入 $\\mathbf{e}$ 与其左伴随 $\\mathbf{e}^L$。", "why": "尖点是 Eisenstein 子范畴的右正交补，故有伴随三元组。"}, {"no": 2, "text": "证 $\\mathbf{e}^L\\circ\\mathbf{u}$ 是局部化。", "why": "其右伴随为 $\\mathbf{u}^R\\circ\\mathbf{e}$，若能证它全忠实即可。"}, {"no": 3, "text": "用 [Be1, Theorem A] 把 $\\mathbf{e}$ 分解为 $\\mathbf{u}\\circ\\mathbf{e}_{\\mathrm{temp}}$。", "why": "尖点子范畴含于缓增子范畴，故可穿过 $\\mathbf{u}$。"}], "gap_note": "关键输入 [Be1, Theorem A] 未在本篇证明。"}, "source": "§5.4.2–5.4.3 / p.37"}],
 "pitfalls": ["把尖点子范畴当成“尖点表示的子范畴”的简单类比：这里的 cusp 是由 Eisenstein 像的右正交补定义的。", "把 $\\mathbf{e}^L$ 读成右伴随：原文如此印，但按用法与伴随三元组应为左伴随。", "以为引理 5.4.6 已证：原文明确说将在后续论文详细讨论。"],
 "related": ["glc1/concept/tempered-subcategory", "glc1/concept/miraculous-functor", "glc1/concept/langlands-functor", "glc1/concept/coarse-langlands-functor"],
 "sources": [src("§5.4.1–5.4.6", [37, 38], "work/pages/p037.txt–p038.txt（Eisenstein/尖点子范畴与引理 5.4.3、5.4.6）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("§5.4.1", "Eisenstein 子范畴的定义"), ("§5.4.2", "尖点为右正交补"), ("引理 5.4.3", "两组紧对象生成全范畴")])
})

D.append({
 "id": "glc1/concept/hecke-eigensheaf-family", "type": "concept", "track": "F",
 "title": "Hecke 特征层 $\\mathcal{F}_\\sigma$ 与结构定理 6.1.3",
 "aliases": ["Hecke eigensheaf", "Hecke 特征层", "$F_\\sigma$", "§6.1"],
 "summary": "在不可约谱参数 $\\sigma$ 下，Hecke 特征层范畴等价于向量空间，$\\mathcal{F}_\\sigma$ 是其唯一对象；结构定理给出半单性与特征闭链。",
 "question": "为什么对不可约 $\\sigma$，Hecke 特征层范畴会退化成 $\\operatorname{Vect}$？$\\mathcal{F}_\\sigma$ 的平移量 $[-\\dim(\\operatorname{Bun}_G)+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})]$ 从哪里来？",
 "definition": {"text": "§6.1.1 定义 $\\sigma$ 处的 Hecke 特征层范畴$$\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Hecke},\\sigma}:=\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})}\\operatorname{Vect},$$其中 $\\operatorname{QCoh}(\\operatorname{LS})$ 沿 $\\sigma:\\operatorname{Spec}(k)\\to\\operatorname{LS}$ 作用在 $\\operatorname{Vect}$ 上。沿 $\\sigma_*$ 得到遗忘函子 $\\mathrm{oblv}_{\\mathrm{Hecke},\\sigma}$。若 $\\sigma$ 不可约（不能约化到真抛物 ${}^LP\\subsetneq{}^LG$），则 $L_G$ 诱导等价 $L_{G,\\sigma}:\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Hecke},\\sigma}\\simeq\\operatorname{Vect}$。令 $\\widetilde{\\mathcal{F}}_\\sigma$ 为满足 $L_{G,\\sigma}(\\widetilde{\\mathcal{F}}_\\sigma)=k[-\\dim(\\operatorname{Bun}_G)+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})]$ 的唯一对象，$\\mathcal{F}_\\sigma:=\\mathrm{oblv}_{\\mathrm{Hecke},\\sigma}(\\widetilde{\\mathcal{F}}_\\sigma)$。", "notation": "$\\mathrm{oblv}$ 是 forgetful（遗忘）函子，把特征层忘回普通 D 模；$\\sigma$ 的不可约性排除了抛物约化，这保证 $L_{G,\\sigma}$ 是等价（[AG, Prop. 13.3.3]）。"},
 "key_points": [
  "Hecke 特征层范畴是 $\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)$ 与 $\\operatorname{Vect}$ 沿 $\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})$-作用的张量积，故其对象带“特征值 $\\sigma$”的数据。",
  "对不可约 $\\sigma$，$L_{G,\\sigma}$ 是等价（在 GLC 假设下），于是特征层范畴只有一个不可约对象（up to shift），$\\mathcal{F}_\\sigma$ 由平移量唯一确定。",
  "定理 6.1.3 的结构：(1) $\\mathcal{F}_\\sigma$ 完整且正则奇点；(2) 奇异支撑落在幂零锥；(3) 住在 $t$-结构的心；(4) 按 $S_\\sigma$ 的不可约表示分解、半单；(5) 特征闭链 $\\mathrm{CC}(\\mathcal{F}_\\sigma)=[\\operatorname{Nilp}]$（$g\\ge 2$、$G$ 中心连通）。",
  "(1)(2) 归 [AGKRRV]，(3)(4) 归 [FR]，(5) 是本文新结果；原文说 (5) 对一般 $G$ 也预期成立。",
  "平移量的动机是定理 2.3.8：$L_{G,\\mathrm{coarse}}$ 的 $t$-正合性平移与 $\\dim(\\operatorname{Bun}_G)-\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})$ 相消，使 $\\mathcal{F}_\\sigma$ 落在心上。"
 ],
 "formulas": ["\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)_{\\mathrm{Hecke},\\sigma}:=\\operatorname{D\\!-\\!mod}^{1/2}(\\operatorname{Bun}_G)\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^LG})}\\operatorname{Vect}", "L_{G,\\sigma}(\\widetilde{\\mathcal{F}}_\\sigma)=k[-\\dim(\\operatorname{Bun}_G)+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})]"],
 "theorems": [{"name": "定理 6.1.3", "statement": "在 GLC 假设下，对不可约 $\\sigma$，$\\mathcal{F}_\\sigma$ 完整、正则奇点、奇异支撑落于幂零锥、住在心上、按 $S_\\sigma$ 半单分解，且（$g\\ge 2$、中心连通时）$\\mathrm{CC}(\\mathcal{F}_\\sigma)=[\\operatorname{Nilp}]$。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "(1)(2) 引用 [AGKRRV, Cor. 14.4.10, 16.5.7]。", "why": "完整性与正则奇点由 [AGKRRV] 的微局部理论给出。"}, {"no": 2, "text": "(3) 引用 [FR, Thm. 11.2.1.2]。", "why": "住在心上等价于 $t$-正合性，由 [FR] 的定理保证。"}, {"no": 3, "text": "(4) 用 $S_\\sigma$ 的正则表示分解。", "why": "Hecke 特征层范畴退化为 $\\operatorname{Rep}(S_\\sigma)$，正则表示按不可约表示分解。"}, {"no": 4, "text": "(5) 用定理 6.2.2 与 [BD, Prop. 5.1.2] 的比较。", "why": "同一不可约分支内特征闭链不变，而中性分支上存在 $\\sigma$ 使其等于 $[\\operatorname{Nilp}]$。"}], "gap_note": "(5) 的完整证明在 §6.2–6.3，依赖 [BD] 的微局部理论；本篇只给归约。"}, "source": "§6.1–6.3 / p.39–43"}],
 "pitfalls": ["把 $\\mathcal{F}_\\sigma$ 当成“$\\sigma$ 的 Hecke 特征函数”：它是 $\\operatorname{Bun}_G$ 上的 D 模，不是函数。", "忘记平移量：不取 $[-\\dim(\\operatorname{Bun}_G)+\\dim(\\operatorname{Bun}_{N,\\rho(\\omega_X)})]$ 时对象不在 $t$-结构的心上。", "把不可约性条件省掉：$\\sigma$ 可约化到抛物时 $L_{G,\\sigma}$ 不再是等价。", "把 (5) 当成无条件定理：它要求 $g\\ge 2$ 且 $G$ 中心连通。"],
 "related": ["glc1/concept/hecke-action", "glc1/concept/characteristic-cycle", "glc1/concept/spectral-action", "glc1/concept/langlands-functor"],
 "sources": [src("§6.1.1–6.1.3", [39, 40], "work/pages/p039.txt–p040.txt（Hecke 特征层范畴与 $\\mathcal{F}_\\sigma$ 的定义、定理 6.1.3）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("§6.1.1", "Hecke 特征层范畴与 $\\mathcal{F}_\\sigma$ 的定义"), ("定理 6.1.3", "(1)–(5) 的归属与新结果标注"), ("§6.3", "半单性用 $S_\\sigma$ 的正则表示")])
})

D.append({
 "id": "glc1/concept/characteristic-cycle", "type": "concept", "track": "F",
 "title": "特征闭链 $\\mathrm{CC}(\\mathcal{F}_\\sigma)$ 与 $[\\operatorname{Nilp}]$",
 "aliases": ["characteristic cycle", "特征闭链", "CC", "§6.2"],
 "summary": "Hecke 特征层的微局部不变量：同一不可约分支内不变，中性分支上可等于整个幂零锥 $[\\operatorname{Nilp}]$。",
 "question": "特征闭链 $\\mathrm{CC}(\\mathcal{F}_\\sigma)$ 为什么在同一不可约分支内不变？为什么中性分支上它能等于整个幂零锥？",
 "definition": {"text": "§6.1.3 (5) 断言（$g\\ge 2$、$G$ 中心连通）$\\mathrm{CC}(\\mathcal{F}_\\sigma)=[\\operatorname{Nilp}]$，其中 $[\\operatorname{Nilp}]$ 是把幂零锥 $\\operatorname{Nilp}\\subset T^*\\operatorname{Bun}_G$ 的每个不可约分支取重数 $1$ 所得的拉格朗日闭链。§6.2 把它拆成两条：定理 6.2.2（同一不可约分支内任意两个不可约 $\\sigma_1,\\sigma_2$ 有 $\\mathrm{CC}(\\mathcal{F}_{\\sigma_1})=\\mathrm{CC}(\\mathcal{F}_{\\sigma_2})$）与定理 6.2.3（[BD, Prop. 5.1.2]：中性分支 $\\operatorname{LS}_{{}^LG,\\mathrm{neut}}$ 中存在 $\\sigma$ 使 $\\mathrm{CC}(\\mathcal{F}_\\sigma)=[\\operatorname{Nilp}]$）。当 ${}^LG$ 的导出群单连通时 $\\operatorname{LS}_{{}^LG}$ 不可约，两条合起来即得 (5)。", "notation": "$\\mathrm{CC}$ 是特征闭链（characteristic cycle），取值在 $T^*\\operatorname{Bun}_G$ 的拉格朗日闭链群；$[\\operatorname{Nilp}]$ 的方括号是“取该闭链”，不是“取同调类”。"},
 "key_points": [
  "定理 6.2.2 用 Betti 方法证：同一不可约分支内的局部系统可以通过 Hecke 特征层的连续变形互相连接，特征闭链在变形下不变。",
  "定理 6.2.3 用 de Rham 方法证（[BD, Prop. 5.1.2]）：中性分支含平凡局部系统，其 Hecke 特征层可取到 $\\mathcal{F}_\\sigma$，使得特征闭链恰为整个幂零锥。",
  "[BD, Prop. 2.11.4]：当 ${}^LG$ 的导出群单连通（且 $g\\ge 2$）时 $\\operatorname{LS}_{{}^LG}$ 不可约，于是“同一分支”覆盖全空间，定理 6.1.3 (5) 成立。",
  "$[\\operatorname{Nilp}]$ 的重数全为 1；特征闭链相等比“支撑落在幂零锥内”强得多，后者只是定理 6.1.3 (2)。",
  "注 6.1.4 给出零截面的重数 $\\prod_{d_i\\ge 2} d_i^{\\dim\\Gamma(\\Omega_X^{1,\\otimes d_i})}=\\prod_i d_i^{(2d_i-1)(g-1)}$（$d_i$ 取遍 $G$ 的指数），它等于 $\\mathcal{F}_\\sigma$ 在 $\\operatorname{Bun}_G$ 一般点的秩。"
 ],
 "formulas": ["\\mathrm{CC}(\\mathcal{F}_{\\sigma_1})=\\mathrm{CC}(\\mathcal{F}_{\\sigma_2})\\quad\\text{(同一不可约分支)}", "\\mathrm{CC}(\\mathcal{F}_\\sigma)=[\\operatorname{Nilp}]\\quad\\text{(中性分支，[BD])}"],
 "theorems": [{"name": "定理 6.2.2 与 6.2.3", "statement": "同一不可约分支内特征闭链不变；中性分支上存在 $\\sigma$ 使其等于 $[\\operatorname{Nilp}]$。", "proof": {"status": "sketch", "steps": [{"no": 1, "text": "6.2.2：用 Betti 侧的连续变形证明不变性。", "why": "Hecke 特征层在分支内可连续变形，特征闭链是离散不变量。"}, {"no": 2, "text": "6.2.3：引用 [BD, Prop. 5.1.2]。", "why": "Beilinson–Drinfeld 的构造给出中性分支上的具体 $\\sigma$。"}], "gap_note": "两定理分别用 Betti 与 de Rham 方法，完整论证在 §6.3 与 [BD]。"}, "source": "§6.2 / p.41–42"}],
 "pitfalls": ["把 $[\\operatorname{Nilp}]$ 当成“幂零锥的上同调类”：它是重数全 1 的拉格朗日闭链。", "把定理 6.1.3 (2)（支撑落在幂零锥）与 (5)（特征闭链等于幂零锥）混同：(5) 强得多。", "忽略 $g\\ge 2$ 与 $G$ 中心连通的条件：定理 6.1.3 (5) 的陈述带这两个假设。", "把不可约分支当成连通分支：这里指 $\\operatorname{LS}_{{}^LG}$ 的不可约分支（irreducible component），不是连通分支。"],
 "related": ["glc1/concept/hecke-eigensheaf-family", "glc1/concept/nilpotent-cone", "glc1/concept/spectral-stack", "glc1/concept/hecke-action"],
 "sources": [src("§6.1.3–6.2.3", [41, 42], "work/pages/p041.txt–p042.txt（特征闭链与定理 6.2.2、6.2.3）")],
 "rights": "rewritten", "status": "reviewed",
 "verification": ver([("定理 6.2.2", "同一不可约分支内特征闭链相等"), ("定理 6.2.3", "[BD] 给出中性分支上 $\\mathrm{CC}=[\\operatorname{Nilp}]$ 的例子"), ("注 6.1.4", "零截面重数公式")])
})

os.makedirs(ROOT, exist_ok=True)
for c in D:
    p = os.path.join(ROOT, c["id"].split("/")[-1] + ".json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)
    print("wrote", p, len(json.dumps(c, ensure_ascii=False)))
