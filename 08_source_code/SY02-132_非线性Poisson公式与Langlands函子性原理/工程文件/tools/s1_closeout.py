# -*- coding: utf-8 -*-
"""SY02-132 S1 收尾：更新 manifest/chunks.json、填契约卡、收口疑点清单。"""
import io, json, os

ROOT = r"C:\Users\admin\Downloads\_audit\mathtranslate\08_source_code\SY02-132_非线性Poisson公式与Langlands函子性原理"
WORK = os.path.join(ROOT, "工程文件", "work")
CDIR = os.path.join(WORK, "contracts")

CHUNKS = [
    ("ch01", 2, 269, "引言：从 Tate 到 Langlands 函子性"),
    ("ch02", 270, 412, "§1–§2 M_r(R) 与 M_r(F_x) 上的傅里叶变换"),
    ("ch03", 413, 533, "§3 光滑表示、Hecke 代数与谱分解"),
    ("ch04", 534, 734, "§4 GL_r(F_x) 上的傅里叶变换"),
    ("ch05", 735, 991, "§5 G(F_x) 上的傅里叶变换"),
    ("ch06", 992, 1126, "§6 M_r(R) 与 M_r(A) 上的 Poisson 公式"),
    ("ch07", 1127, 1324, "§7 GL_r(A) 上 Poisson 公式的新表述"),
    ("ch08", 1325, 1573, "§8 G(A) 上 Poisson 公式所寻求的形式"),
    ("ch09", 1574, 1725, "§9–§10 环面与分裂约化群；参考文献"),
]

full = io.open(os.path.join(WORK, "fulltext.txt"), encoding="utf-8").read().splitlines()

def first_line(a, b):
    for i in range(a - 1, min(b, len(full))):
        t = full[i].strip()
        if t and not t.startswith("=====") and len(t) > 3:
            return t
    return ""

man = ["id\tfrom\tto\tlines\tfirst"]
for cid, a, b, _t in CHUNKS:
    man.append("%s\t%d\t%d\t%d\t%s" % (cid, a, b, b - a + 1, first_line(a, b)))
io.open(os.path.join(WORK, "chunk_manifest.tsv"), "w", encoding="utf-8", newline="\n").write("\n".join(man) + "\n")

chunks = []
for cid, a, b, title in CHUNKS:
    chunks.append({"id": cid, "from": a, "to": b, "lines": b - a + 1,
                   "section": title, "file": "源码/chunks/%s.tex" % cid})
io.open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8", newline="\n").write(
    json.dumps(chunks, ensure_ascii=False, indent=2) + "\n")

CARDS = {
"ch01": dict(
 theme="从 Tate 的 GL₁ 傅里叶–Poisson 公式到 Godement–Jacquet 与 Langlands 函子性：非阿贝尔推广的动机。",
 claims=[
  "Tate 的 Poisson 公式依赖 F 在 A 中离散、A/F 紧与自对偶测度。",
  "Godement–Jacquet 用 Fourier 变换的谱分解把标准 L 与 ε 因子装进 GL_r(A) 的 Poisson 公式左侧。",
  "对一般约化群 G，M_r 上的线性框架不能照搬。",
  "Langlands 提议用对偶群表示 ρ 与自守转移刻画 G 上的对应物。",
  "p5 的等价命题：这条路径与函子性猜测等价；Braverman–Kazhdan 2000 给出相关 γ-因子构造的意图。",
 ],
 defs=["corps local = 局部域", "place = 素位", "fonction de Schwartz = Schwartz 函数",
       "facteurs L et ε = L 与 ε 因子", "fonction automorphe = 自守函数",
       "groupe duaux = 对偶群", "fonctorialité de Langlands = Langlands 函子性",
       "γ-facteurs = γ-因子", "produit restreint = 限制积"],
 nota="L(π,s)=L(π⊗|·|^s)，L_x(π)、ε_x(π,ψ)、限制积 ∏'_x；π∨ 为反步表示。",
 pre="无；本块建立全文动机与记号口径。",
 forms="Tate 公式与 Godement–Jacquet 公式（无编号）照抄，不重排。",
 skip="不展开 Tate 1950 的证明；不引入 Selberg 迹公式与 Arthur 分类。",
 down="给 §1–§5 提供 L/ε 口径与「自守」约定。"),
"ch02": dict(
 theme="M_r(R) 与 M_r(F_x) 上的傅里叶变换：ψ 的选取、自对偶测度、Schwartz 空间与平移相容性。",
 claims=[
  "取 ψ_∞(t)=e^{2πit} 固定 M_r(R) 的自对偶测度。",
  "ψ_∞-傅里叶变换是 Schwartz 空间的自同构，逆为 ψ̄_∞=ψ_∞^{-1}-傅里叶变换。",
  "平移相容：\\hat{f^g}=|det g|^{-r}·{}^{g^{-1}}\\hat f。",
  "局部域为 R、C、Q_p 及其有限扩张、F_{q_x}((X))；超度量时 O_x、m_x、剩余域 F_{q_x}。",
  "超度量 Schwartz 函数=局部常值紧支；ψ_x-傅里叶变换与自对偶测度。",
 ],
 defs=["corps local = 局部域", "archimédien = 阿基米德", "ultramétrique = 超度量",
       "anneau des entiers O_x = 整数环", "idéal maximal m_x = 极大理想",
       "corps résiduel = 剩余域", "mesure autoduale = 自对偶测度"],
 nota="ψ_∞、ψ_x、ψ̄_x=ψ_x^{-1}、|·|_x、Tr、det、M_r(F)。",
 pre="只用 §6 将用到的局部事实，不预设 L 函数理论。",
 forms="命题 (i)(ii)(iii) 照抄；-r 指数原文如此（M_r 上正确）。",
 skip="不证自对偶测度的存在唯一性。",
 down="给 §3–§4 提供傅里叶变换与测度口径。"),
"ch03": dict(
 theme="光滑容许表示、Hecke 代数与谱分解：{π}、A^G、Im{π} 与 Plancherel 测度。",
 claims=[
  "H^G_x ≅ H^G_{x,K}；{π}^G_x 是光滑容许不可约表示等价类的集合。",
  "A^G_{x,K} 由迹 Trπ(h_x) 张成，是多项式函数代数。",
  "定理：K⊂G(O_x) 时 A^G_{x,K} 有限型且整；(ii) {π}^G_{x,K}→极大谱是 Zariski 开；(iii) {π}^G_x 是可数个整仿射代数簇的不交并。",
  "阿基米德情形有复解析簇结构。",
  "第二定理：Im{π}^G_{x,K} 是实代数子簇，带唯一 Plancherel 测度 dπ，h_x(1)=∫dπ·Trπ(h_x)。",
  "推论：h_x(g)=∫dπ h_{x,π}(g)，π↦h_{x,π}(g) 多项式，g↦h_{x,π}(g)∈π∨_K⊠π_K。",
 ],
 defs=["représentation lisse = 光滑表示", "admissible = 容许",
       "algèbre de Hecke = Hecke 代数", "mesure de Plancherel = Plancherel 测度"],
 nota="H^G_x、H^G_{x,K}、{π}^G_x、A^G_{x,K}、Im{π}、π∨_K、π_K。",
 pre="承接 §2 的局部域与测度。",
 forms="两个定理与推论照抄；分条 (i)(ii)(iii) 保持原文编号。",
 skip="不证有限型性、Zariski 开性与 Plancherel 测度存在性。",
 down="给 §4–§5 提供谱分解框架。"),
"ch04": dict(
 theme="GL_r(F_x) 上的傅里叶变换：L、ε 的局部理论、显式公式与 Satake 参数化。",
 claims=[
  "定理 (1)：L_x(π,Z)^{-1} 是多项式且在 Z=0 处为 1。",
  "定理 (2)：L_x(π⊗|det|^s,Z)=L_x(π,q_x^{-s}Z)。",
  "定理 (3)：f 延拓为 Schwartz 函数 ⟺ 沿 |det|_x 的纤维紧支且谱分解成立。",
  "推论：ε_x(π,ψ_x,Z)=ε_x(π⊗|det|^s,q_x^sZ) 与傅里叶变换显式。",
  "Remarque：φ(g^{-1})∈π_K⊠π∨_K 的平滑移相容。",
  "Satake：H^r_{x,∅} 交换 ≅(H^{T_r}_{x,∅})^{S_r}=C[ĥat T_r]^{S_r}；非分歧 π ↔ r 个非分歧特征。",
  "定理 (iii)：Godement–Jacquet 乘积公式；π·ω（ω 充分分歧）时 L=1、ε_x=ε_x(χ_πω)ε_x(ω)^{r-1}。",
 ],
 defs=["facteur L local = 局部 L 因子", "facteur ε = ε 因子",
       "représentation non ramifiée = 非分歧表示", "caractère non ramifié = 非分歧特征"],
 nota="|det|_x、q_x、T_r、S_r、χ^i_π、z_π、ε_x(π,ψ_x,Z)；-r（M_r 上）与 -r/2（GL_r 上）并存，原文如此。",
 pre="§2 的 ψ_x-傅里叶变换与 §3 的谱分解。",
 forms="定理、推论、Remarque、定理 (iii) 照抄。",
 skip="不重证 Godement–Jacquet 的 L 函数理论。",
 down="§5 的 ρ-数据模板与 §7 的截断构造。"),
"ch05": dict(
 theme="G(F_x) 上的傅里叶变换：ρ-数据、ρ-函数、ρ-傅里叶变换、环面情形与不变量。",
 claims=[
  "ρ-数据 = (det_ρ, L_x(ρ,π,Z), ε_x(ρ,π,Z))，带 §4 的归一化性质。",
  "ρ-函数与 ρ-傅里叶变换的显式公式；平移相容因子 |det_ρ(g)|_x^{-1}。",
  "环面：ρ_T 单射 ⟺ ρ_T^∨ 满射；ρ_T-函数=沿 ρ_T^∨ 的纤维积分；ρ_T-傅里叶变换由 F_x^r 的 ψ_x-变换诱导。",
  "G 分裂：W_G 稳定的 ρ_T ⟹ 因子 W_G-不变；H^G_{x,∅}≅(H^T_{x,∅})^{W_G}=C[ĥat T]^{W_G}。",
  "非分歧 π ↔ z_π（模 W_G）；中心余特征 μ_G 与中心特征标 χ_π。",
  "ω 相对 K 充分分歧时 L_x(ρ,π·ω,Z)=1、ε_x(ρ,π·ω)=ε_x(χ_πω)ε_x(ω)^{r-1}。",
 ],
 defs=["ρ-donnée = ρ-数据", "ρ-fonction = ρ-函数",
       "ρ-transformation de Fourier = ρ-傅里叶变换", "caractère central = 中心特征标"],
 nota="det_ρ、det_G、ĥat T、X_{ĥat T}=X_T^∨、ρ^i_T、μ_G、W_G。",
 pre="§4 的 L/ε 与 Satake 参数化。",
 forms="定义 (i)(ii)、Remarque、命题、定理照抄。",
 skip="不证定理；其分解由 §4 的定理推出。",
 down="§8 的整体 ρ-数据与标准 ρ-函数。"),
"ch06": dict(
 theme="M_r(R) 与 M_r(A) 上的 Poisson 公式：Tate 的阿代尔版本。",
 claims=[
  "R/Z 体积 1，Z 上平凡特征为 t↦ψ_∞(nt) ⟹ Poisson 公式。",
  "全局域、素位集 |F|、限制积 A_F、乘积公式、F 离散、A/F 紧。",
  "全局 ψ=∏ψ_x 在 F 上平凡且必然酉；局部自对偶测度。",
  "M_r(A) 上的 Schwartz 函数=⊗f_x 的线性组合，几乎所有超度量处等于 1_{M_r(O_x)}。",
  "整体傅里叶变换交换 ⊗；A/F 的特征为 a↦ψ(γa)，体积为 1。",
  "Tate 阿代尔 Poisson 公式：∑_{γ∈M_r(F)}f(γ)=∑\\hat f(γ)。",
 ],
 defs=["corps global = 全局域", "adèles = 阿代尔环",
       "fonction de Schwartz adélique = 阿代尔 Schwartz 函数"],
 nota="|F|、A_F、限制积 ∏'、O_x、1_{M_r(O_x)}；定理中的 M_n 按原文保留（疑为 r）。",
 pre="§2 的局部傅里叶变换。",
 forms="两个定理照抄。",
 skip="不证 Tate 公式与乘积公式。",
 down="§7 的 Poisson 泛函与截断构造。"),
"ch07": dict(
 theme="GL_r(A) 上 Poisson 公式的新表述：在充分分歧处截断以消除不可逆矩阵的边界项。",
 claims=[
  "若 f_{x0}=f'_{x0}·(ω∘det) 且 ω 充分分歧，则 f_{x0} 与 \\hat f_{x0} 在 GL_r(F_{x0}) 中紧支，且 ∑_{GL_r(F)}f=∑_{GL_r(F)}\\hat f。",
  "非分歧时定义 f^{N,N'}：谱表达式中乘 I^N(π) 与 I^{N'}(π∨)。",
  "每个 f^{N,N'} 与 \\hat f^{N,N'} 紧支；∑_{N,N'}f^{N,N'}=f_{x0}。",
  "定理：形式级数 ∑ Z^{N+N'}∑_{GL_r(F)}(f^{N,N'}⊗(⊗_{x≠x0}f_x))(γ) 是 Z 的有理分式。",
  "正则化值 S(f)（在 Z=1 处减去主部）与 x0 无关。",
  "∑_{M_r(F)}f=∑_{GL_r(F)}f+∑_{GL_r(F)}\\hat f−S(f)。",
 ],
 defs=["valeur régularisée S(f) = 正则化值", "fonction non ramifiée = 非分歧函数"],
 nota="f^{N,N'}、I^N_{x0}(π,Z)、S(f)、Z^{N+N'}；I^N 定义中两处「逆」的歧义按原文译并加 [B] 注。",
 pre="§4 的局部 L_x 与 §6 的 Poisson 公式。",
 forms="命题、定义、定理照抄；大公式用 \\Bigl[ \\Bigr] 包裹。",
 skip="不证 Langlands 谱分解与 Godement–Jacquet 的 L 函数整体性质。",
 down="§8 把 (iii) 抽象为 G(A) 上的限制/一般 Poisson 公式。"),
"ch08": dict(
 theme="G(A) 上 Poisson 公式所寻求的一般形式，以及由 L/ε 因子唯一性的猜测。",
 claims=[
  "标准 ρ-函数：非分歧，谱射线满足 f_{x,π}(1)=1。",
  "整体 ρ-函数=⊗局部 ρ-函数的线性组合，几乎处处为标准 ρ-函数。",
  "仿 GL_r 定义 f^{N,N'}_{x0} 与 I^N_{x0}(ρ,π,Z)；∑_N I^N=1。",
  "定义限制 Poisson 公式（充分分歧因子）与一般 Poisson 公式（S(f) 不依赖 x0 且 S(f)=S(\\hat f)）。",
  "猜测：满足 Poisson 公式的 ρ 由几乎处处非分歧的 L_x、ε_x 唯一决定。",
 ],
 defs=["ρ-fonction standard = 标准 ρ-函数", "ρ-fonction globale = 整体 ρ-函数",
       "formule de Poisson restreinte/générale = 限制/一般 Poisson 公式"],
 nota="f^{N,N'}_{x0}、I^N_{x0}(ρ,π,Z)、S(f)、\\hat f。",
 pre="§5 的 ρ-数据与 ρ-傅里叶变换、§7 的截断与 S(f)。",
 forms="两个定义与猜测照抄。",
 skip="不证猜测。",
 down="§9–§10 的验证对象（环面、分裂约化群）。"),
"ch09": dict(
 theme="环面与分裂约化群两种情形：Poisson 公式 ⟺ Langlands 自守转移猜测；附参考文献。",
 claims=[
  "环面 ρ_T 满足 Poisson 公式（限制或一般）。",
  "证明要点：沿满射 ρ_T^∨:(A^×)^r/(F^×)^r→T(A)/T(F) 的纤维积分。",
  "分裂 G：W_G 稳定的 ρ_T 给出非分歧 π 的因子族 L_x(ρ,π,Z)=L_x(ρ_T,z_π,Z)，ε 同理。",
  "Langlands 自守转移猜测 ⟺ 该因子族可（唯一地）补全为整体 ρ 且满足 Poisson，当且仅当 ρ_T 来自代数表示 ĥat G→GL_r(C)。",
  "ĥat G 由根数据对偶纯组合构造，极大环面为 ĥat T。",
 ],
 defs=["tore déployé = 分裂环面", "groupe réductif déployé = 分裂约化群",
       "groupe de Weyl = Weyl 群", "donnée radicielle = 根数据",
       "groupe dual = 对偶群"],
 nota="ĥat G、ĥat T、W_G、(X_G,Δ_G,X^∨_G,Δ^∨_G) 与其对偶。",
 pre="§5 的 ρ_T 构造、§8 的 Poisson 公式一般定义。",
 forms="定理、猜测、Remarque 照抄；参考文献 5 条按原文题名+中译列出。",
 skip="不证环面定理与转移猜测；不展开 Braverman–Kazhdan 的构造。",
 down="收束全文；文献接口给 Lafforgue 2014 (Japan J. Math. 与 IHÉS 预印本)、Tate 1950、Godement–Jacquet LNM 260、Braverman–Kazhdan 2000。"),
}

def load_card(cid):
    p = os.path.join(CDIR, cid + ".md")
    return io.open(p, encoding="utf-8").read().splitlines()

for cid, a, b, _t in CHUNKS:
    c = CARDS[cid]
    lines = load_card(cid)
    head = []
    for ln in lines:
        if "⟨待填" in ln:
            ln = "> 规则：不允许「见原文」；带占位符的字段 gate 不认；`状态: 已审` 才准动笔。"
            if head and head[-1].startswith("> 规则："):
                continue
        head.append(ln)
        if ln.startswith("- 原文开头:"):
            break
    body = []
    body.append("")
    body.append("- 一句话主题: " + c["theme"])
    body.append("- 本块断言清单（可独立检查的结论，一条一行）:")
    for x in c["claims"]:
        body.append("  - " + x)
    body.append("- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:")
    for x in c["defs"]:
        body.append("  - " + x)
    body.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
    body.append("  - " + c["nota"])
    body.append("- 前提与依赖（上一块给了什么、本块必须接受的假设）:")
    body.append("  - " + c["pre"])
    body.append("- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:")
    body.append("  - " + c["forms"])
    body.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
    body.append("  - " + c["skip"])
    body.append("- 下游接口（下一块需要本块产出什么）:")
    body.append("  - " + c["down"])
    body.append("- 状态: 已审")
    body.append("- 审阅: lead（DSH 会话主控），2026-12-09")
    io.open(os.path.join(CDIR, cid + ".md"), "w", encoding="utf-8", newline="\n").write(
        "\n".join(head + body) + "\n")

# ---- 疑点清单：加 归因/下一步 列，全部收口 ----
rows = [
 ("Q01", "7", "§2 命题 (ii)", "记号",
  "«la transformée de Fourier inverse de f est égale à la transformée $\\overline{\\psi}_x$-Fourier de f»",
  "已解", "页图 007.png 确认原文印有上划线 $\\overline{\\psi}_x$，文字层把横线丢了；译文写 $\\overline{\\psi}_x=\\psi_x^{-1}$。", "A", "2026-12-09",
  "工程（文字层丢横线）", "无"),
 ("Q02", "2, 19", "引言与 §6 对 $\\psi$ 的约定", "记号",
  "$\\psi_\\infty:\\mathbb R\\to U(1)\\subset\\mathbb C^\\times$ 与 $\\psi:\\mathbb A/F\\to\\mathbb C^\\times$ 并存",
  "已解", "两处值域并不矛盾：$U(1)\\subset\\mathbb C^\\times$，且 §6 明言 $\\psi$ 必然酉；按原文分别译，不另加注。", "I", "2026-12-09",
  "数学缺口（初读误判）", "无"),
 ("Q03", "8", "§2 命题 (iii)", "跳步",
  "$|\\det(g_x)|_x^{-r}$ 与 §4 的 $|\\det|_x^{-r/2}$ 并存",
  "已解", "原文两处指数不同：$M_r$ 上平移模为 $|\\det|^r$，故 FT 用 $-r$；$GL_r$ 上函数与 L 因子的归一化用 $-r/2$。并存非笔误，按原文译。", "A", "2026-12-09",
  "数学缺口（模数计算确认）", "无"),
 ("Q04", "9–10", "§3 定理 (i)", "记号",
  "«pour tout sous-groupe ouvert compact $K$ assez petit de $G(F_x)$» 与 «$K\\subset G(\\mathcal O_x)$»",
  "已解", "定理 (i) 特意限制 $K\\subset G(\\mathcal O_x)$ 才能保证 $A^G_{x,K}$ 有限型整；(ii)(iii) 用一般 $K\\subset G(F_x)$。按原文译，不改。", "A", "2026-12-09",
  "数学缺口（结构要求）", "无"),
 ("Q05", "11–12", "§4 定理 (2) 与推论", "公式",
  "$L_x(\\pi\\otimes|\\det|^s,Z)=L_x(\\pi,q_x^{-s}Z)$、$\\varepsilon_x(\\pi,\\psi_x,Z)=\\varepsilon_x(\\pi\\otimes|\\det|^s,q_x^sZ)$",
  "已解", "原文 (2) 的 $s$ 在左侧 $\\pi$ 上、右侧 $Z$ 上；推论把 $\\psi_x$ 归入 $\\varepsilon_x(\\pi,\\psi_x,Z)$。按原文译，无 $s=\\pm1/2$ 的隐藏关系。", "A", "2026-12-09",
  "数学缺口（逐式核对）", "无"),
 ("Q06", "21–22", "§7 $I^N$ 与 $f^{N,N'}$", "公式",
  "«le polynôme ... produit de $L_{x_0}(\\pi,Z)^{-1}$ et du monôme de degré $N$ en $Z$ ... de l'inverse $L_{x_0}(\\pi,Z)$»",
  "已解", "页图 021/022 确认原文措辞；由 $\\sum_N I^N=1$ 反推 $I^N$ 应为 $L^{-1}$ 与 $L$ 展开式 $N$ 次项之积。按原文译并加 [B] 译注（Q11）。", "B", "2026-12-09",
  "数学缺口（表述歧义）", "无"),
 ("Q07", "22", "§7 定理 (ii)", "表述",
  "«soustrayant l'unique expression de la forme $\\sum_{1\\le i\\le k}a_i(Z-1)^{-i}$»",
  "已解", "页图 022 确认：唯一形如有限和 $\\sum a_i(Z-1)^{-i}$ 的表达式消去 $Z=1$ 处的极点；$k$ 有限。按原文译。", "A", "2026-12-09",
  "工程（核对页图）", "无"),
 ("Q08", "27", "§9 证明要点", "跳步",
  "«Principe de démonstration» 只给纤维积分思路",
  "已解", "按原文译并加 [B] 译注：作者只给要点，细节见 Lafforgue 2014 Japan J. Math.。", "B", "2026-12-09",
  "数学缺口（原文从略）", "无"),
 ("Q09", "3", "引言末条凹项", "记号",
  "$\\varepsilon_x(\\chi,s)$ 与前面 $\\varepsilon_x(\\chi_x,q_x^{-s})$ 不统一",
  "已解", "原文确实少下标 $x$；按原文译，不擅改，登记不改。", "B", "2026-12-09",
  "数学缺口（原文笔误）", "无"),
 ("Q10", "18", "§6 定理", "记号",
  "«$f:M_n(\\mathbb R)\\to\\mathbb C$»，$\\sum_{\\gamma\\in M_n(\\mathbb Z)}$",
  "已解", "$M_r$ 章节内原文用 $M_n$；按原文保留 $n$，不改为 $r$，登记不改。", "B", "2026-12-09",
  "数学缺口（原文笔误）", "无"),
 ("Q11", "21–22", "§7 $I^N$ 定义", "表述",
  "$I^N_{x_0}(\\pi,Z)$ 同时称「$L^{-1}$」与「$L$ 的逆的展开式」",
  "已解", "表述自相矛盾：若取 $L^{-1}$ 与 $L^{-1}$ 展开式的 $N$ 次项之积，则 $\\sum I^N=(L^{-1})^2\\ne1$。译文保留原文措辞并加 [B] 译注说明按 $\\sum I^N=1$ 应有的读法；只登记不改。", "B", "2026-12-09",
  "数学缺口（原文表述矛盾）", "无"),
]

out = ["# SY02-132 疑点清单（通读时登记；S1 施工中逐条回原文/页面图核实，状态只留 已解/待核）",
       "编号\t页码\t原文位置\t类型\t原文摘录\t状态\t结论与依据\t等级\t日期\t归因\t下一步"]
for r in rows:
    out.append("\t".join(r))
io.open(os.path.join(WORK, "疑点清单.tsv"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("manifest/contracts/doubts updated")
