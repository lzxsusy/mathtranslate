# -*- coding: utf-8 -*-
"""生成 verify-d（子代理 D）5 张卡的 records 草稿 -> notes/agentD.json。只写 notes/ 下文件。"""
import io, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "11_card_audit", "daily_verify", "tools"))

def norm(s):
    return re.sub(r"\s+", "", s or "")

def read(p):
    with io.open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()

# ---------- 源码 ----------
L09 = "08_source_code/SY99-04_上同调类域论（Raskin 讲义）/源码/chunks/lecture09.tex"
L18 = "08_source_code/SY99-04_上同调类域论（Raskin 讲义）/源码/chunks/lecture18.tex"
CH02C = "08_source_code/SY07-03_量子力学与几何/源码/chunks/ch02c.tex"
CH02 = "08_source_code/SY01-17_同调镜像对称性浅入门/源码/chapters/ch02.tex"
REP02 = "08_source_code/SY01-17_同调镜像对称性浅入门/工程文件/reports/ch02.md"
LEAN_GNO = "datasets/leanstmt/lean/ShuyiFormal/GNO1977/Statements.lean"
LEAN_W15 = "datasets/leanstmt/lean/ShuyiFormal/Witten2015/Statements.lean"

t09, t18, t02c, t02, rep02 = read(L09), read(L18), read(CH02C), read(CH02), read(REP02)
gno, w15 = read(LEAN_GNO), read(LEAN_W15)

CARD2 = "datasets/raskin_lcft/cards/concepts/hilbert-theorem-90.json"
raw2 = read(CARD2)
s = raw2.index(r"由 $\\sum_i")
e = raw2.index("。", s) + 1
card2_says = raw2[s:e]

# ---------- 校验引文逐字 ----------
def need(text, sub, name):
    assert sub in text, "NOT FOUND (%s): %r" % (name, sub)

need(t09, r"H_x:L\to L,\qquad y\mapsto x\cdot\sigma(y)", "L09 引理9.5 H_x 定义")
need(t09, r"取 $x\in L$ 并设 $N(x)=1$。则 $H_x$ 的特征多项式为 $t^n-1$", "L09 9.5=>9.2 证明")
need(t09, r"若 $L/K$ 是循环扩张，$x\in L^\times$ 且 $N(x)=1$，则存在 $y\in L^\times$ 使得 $x=y/\sigma y$", "L09 推论9.3")
need(t18, r"\textbf{命题 18.13.} 若 $L/K$ 是（可能无限的）$G$-Galois 扩张", "L18 命题18.13")
need(t02c, r"\begin{example}{2.8.2}", "CH02C 例2.8.2 起")
need(t02c, r"=\hs^2\Bigl[(Q^{-1})^{ij}(Q^{-1})^{kl}", "CH02C 公式")
need(t02, r"(x_0,\ldots,x_{i-1},0,x_i,\ldots,x_{n-1})", "CH02 面映射改后式")
need(rep02, r"| 234 | 数学 | 面映射", "REP02 勘误表行")
need(gno, "theorem dirac_quantization (z : ℂ) :", "GNO Lean 定理")
need(gno, "Complex.exp (4 * (Real.pi : ℂ) * Complex.I * z) = 1 ↔ ∃ n : ℤ, 2 * z = (n : ℂ)", "GNO 语句")
need(w15, "theorem mem_rootsOfUnity_iff (n : ℕ) (z : ℂˣ) : z ∈ rootsOfUnity n ℂ ↔ (z : ℂ) ^ n = 1", "W15 语句")
need(w15, "mem_rootsOfUnity' n z", "W15 依赖用法")

RECORDS = [
 {
  "n": 1,
  "date": "2026-11-28",
  "set": "pathintegral",
  "id": "pi/example/four-point-function",
  "path": "datasets/pathintegral/cards/examples/four-point-function.json",
  "verdict": "pass",
  "confidence": "high",
  "checks": [
   {"aspect": "example", "verdict": "ok",
    "detail": "逐字对读 ch02c.tex:224-234（整段恰为 \\begin{example}{2.8.2}…\\end{example}）：源码给出 ⟨x^ix^jx^kx^l⟩_x = \\wickfour{0/1,2/3}+\\wickfour{0/2,1/3}+\\wickfour{0/3,1/2} = \\hs^2[(Q^{-1})^{ij}(Q^{-1})^{kl}+(Q^{-1})^{ik}(Q^{-1})^{jl}+(Q^{-1})^{il}(Q^{-1})^{jk}]，与卡 result 逐项一致（\\hs 即 ℏ）；三种完全配对 (12)(34)、(13)(24)、(14)(23) 与卡 computation 所列三种配对一致，3=(4-1)!! 正确。"},
   {"aspect": "formula", "verdict": "ok",
    "detail": "卡内自检复核：n=1、Q_{11}=ω² 时三项相等，⟨x⁴⟩=3(ℏ/ω²)²=3ℏ²/ω⁴；用 ∫e^{-ax²/2}x⁴dx=3√(2π)a^{-5/2}（a=ω²/ℏ）除以 ∫e^{-ax²/2}dx=√(2π/a) 得 3/a²=3ℏ²/ω⁴，与公式一致。ℏ 的幂取配对数 m=2，与源码 ch02c.tex:196-202 的威克展开（m 个配对提 ℏ^m）一致；pitfalls 关于漏配对丢 1/3、ℏ⁴ 与两项混合指标不可合并的说法均成立。"},
   {"aspect": "sources", "verdict": "ok",
    "detail": "页覆盖与偏移相符：ch02c.tex:1-4 声明本 chunk 页段「PDF 139–161（原书 p.138–160）」，即 PDF = 印刷 + 1；:209 有 % [原文 p.141] 页标记，例 2.8.2 紧接其后（:224-234），故 pages 141 为印刷页、pdf_pages 142 正确。节号：:81 \\subsection{威克定理} = §2.8.1，下一小节「费曼图展开」在 :274，故例 2.8.2 确在 §2.8.1 内；例编号 2.8.1/2.8.2 即 §2.8 的第 1/2 个 example，与卡 sources[0].section「§2.8.1 例 2.8.2」相符。"},
   {"aspect": "internal", "verdict": "ok",
    "detail": "summary/question/computation/result/pitfalls 互相一致（三项之和、ℏ²、三种配对缺一不可），无 C1 矛盾；related 的 4 个 id（pi/concept/wick-theorem、pi/example/two-point-function、pi/example/wick-shift、pi/concept/feynman-diagrams）在 datasets/pathintegral/cards/ 下均存在（C3）；concept_refs 与 related 首项重复但非矛盾；status=draft 与 verification 无冲突。"}
  ],
  "issues": [],
  "unverifiable_aspects": [],
  "notes": "页码口径：ch02c.tex:1-4 明确「PDF 页 = 印刷页 + 1」（PDF 139–161 ↔ 原书 p.138–160）；卡 pages=[141] 记印刷页、pdf_pages=[142]，相符。例子编号属 §2.8 的 example 计数，故「§2.8.1 例 2.8.2」指 §2.8.1 节内的第 2 个例子（源码 example 环境自增），不矛盾。源码用 \\hs 表示 ℏ。"
 },
 {
  "n": 2,
  "date": "2026-11-28",
  "set": "raskin_lcft",
  "id": "raskin_lcft/concept/hilbert-theorem-90",
  "path": "datasets/raskin_lcft/cards/concepts/hilbert-theorem-90.json",
  "verdict": "issue",
  "confidence": "medium",
  "checks": [
   {"aspect": "theorem", "verdict": "ok",
    "detail": "定理编号与陈述成立：lecture09.tex:9「定理 9.2（希尔伯特定理 90）. Ĥ¹(G,L^×)=0」，:17 推论 9.3「若 L/K 是循环扩张，x∈L^× 且 N(x)=1，则存在 y∈L^× 使得 x=y/σy」；setup（G=Z/nZ、L/K 局部域 Galois）见 :3。卡 statement「循环局部扩张、Ĥ¹(G,L^×)=0」与之一致；Ĥ 记号见 preamble.tex:27 \\newcommand{\\HH}{\\widehat{H}}。theorems[1] 命题 18.13（任意可能无限 Galois 扩张 H¹(G,L^×)=0）见 lecture18.tex:143-146，亦相符。"},
   {"aspect": "sources", "verdict": "ok",
    "detail": "两处 sources 的节/页与 MAP.md 一致（第 9 讲=印刷 p.38–41，第 18 讲=p.76–80）；anchor「原书 p.38」「原书 p.76」与卡内 theorems[].source 的 p.38/p.79 落在各自区间内；datasets/raskin_lcft/README.md:7 说明「原书 p.N」指印刷页（物理页 = 印刷页 + 4），卡未混用。原文英文 PDF 未入库，页码只能以中译源码与 MAP 为据，故整体 confidence 记 medium；sources 结构（book/section/pages/anchor）与本集其他卡（brauer-group、herbrand-quotient）一致，非缺陷。"},
   {"aspect": "theorem", "verdict": "issue",
    "detail": "proof.steps[1] 与源码证明不相容：卡把范数条件写成「∑_i σ_i(x)=1」（和），并据此「取 y 使 ∑_i σ_i(xy)≠0」推出 x=y/σy；但假设是 N(x)=∏_i σ_i(x)=1（积）。源码的证明走引理 9.5（H_x(y)=x·σ(y)，特征多项式 t^n−N(x)）：N(x)=1 时 1 是特征值，故存在 y∈L^× 使 xσ(y)=y；卡中的「∑」构造既不成立也未被源码使用，且 proof.status 标为 complete。"},
   {"aspect": "internal", "verdict": "ok",
    "detail": "除上述证明步骤外，卡内其余字段自洽：definition/notation/formulas 均围绕 Ĥ¹=0 与 N(x)=1 ⇔ x=y/σy；key_points 的「χ(L^×)=n（定理 9.1）+ Ĥ¹=0 ⇒ #Ĥ⁰=n」与 lecture09.tex:5/:9/:11 一致；theorems[1].gap_note 提到的原文把变元误印成 K_i^× 与 lecture18.tex:153 的订正注「原文作 H^1(G_i,K_i^×)…应为 L_i^×；已订正」相符；related 的 3 个 id（herbrand-quotient、tate-cohomology、lcft-main-theorem）均存在。"}
  ],
  "issues": [
   {"severity": "major",
    "aspect": "theorem",
    "field": "theorems[0].proof.steps[1].text",
    "card_says": card2_says,
    "problem": "范数条件写错成活/积混淆：Hilbert 90 的假设是 N(x)=∏_i σ_i(x)=1，卡却写「∑_i σ_i(x)=1（n 个共轭的和除以 n）」；由它出发「取 y 使 ∑_i σ_i(xy)≠0」并不能推出 step 3 的 x=y/σy（x=y/σy 等价于 xσ(y)=y，与迹/和式无逻辑通道）。源码 lecture09 的证明不用这个构造，而用引理 9.5（H_x(y)=x·σ(y) 的特征多项式 t^n−N(x)，N(x)=1 时 1 为特征值）。卡把 proof.status 标为 complete，等于宣称已给出完整证明，实际第 2、3 步是无效推理。",
    "should_be": "第 2 步改为「设 N(x)=∏_i σ_i(x)=1；考虑 K-线性映射 H_x(y)=x·σ(y)（引理 9.5），其特征多项式为 t^n−N(x)=t^n−1，故 1 是 H_x 的特征值，存在 y∈L^× 使 xσ(y)=y」，并删去「∑σ_i(x)=1」与「∑σ_i(xy)≠0」；若保留原三步，则 proof.status 应改为 sketch。",
    "evidence": [
     {"kind": "tex", "ref": "lecture09.tex:32-34（引理 9.5，H_x 定义，特征多项式 t^n−N(x)）",
      "quote": "H_x:L\\to L,\\qquad y\\mapsto x\\cdot\\sigma(y)"},
     {"kind": "tex", "ref": "lecture09.tex:37-38（由 9.5 推出 9.2 的证明）",
      "quote": "取 $x\\in L$ 并设 $N(x)=1$。则 $H_x$ 的特征多项式为 $t^n-1$"},
     {"kind": "tex", "ref": "lecture09.tex:17（推论 9.3，N(x)=1 的显式形式）",
      "quote": "若 $L/K$ 是循环扩张，$x\\in L^\\times$ 且 $N(x)=1$，则存在 $y\\in L^\\times$ 使得 $x=y/\\sigma y$"}
    ]}
  ],
  "unverifiable_aspects": [],
  "notes": "原文英文 PDF 未入库；定理编号、页码与证明细节均以中译源码 08_source_code/SY99-04_上同调类域论（Raskin 讲义）/源码/chunks/lecture09.tex、lecture18.tex 及 datasets/raskin_lcft/MAP.md 为据，故 confidence 至多 medium。页码口径：卡中「原书 p.N」= 印刷页（README.md:7；物理页 = 印刷页 + 4）。另：gap_note「第 9 讲用上链复形+范数的写法重做一遍」与 lecture09.tex:30「现在我们转向希尔伯特定理 90 的一般情形。主要引理如下」及随后的复形语言（定义 9.6–9.11）相符，未计为问题。"
 },
 {
  "n": 3,
  "date": "2026-11-28",
  "set": "sy0117",
  "id": "sy0117/correction/face-map-x0",
  "path": "datasets/sy0117/cards/corrections/face-map-x0.json",
  "verdict": "pass",
  "confidence": "high",
  "checks": [
   {"aspect": "formula", "verdict": "ok",
    "detail": "改后式与当前源码逐字一致：ch02.tex:232-234「\\delta_i\\colon\\operatorname{Simp}_{n-1}\\to\\operatorname{Simp}_n, (x_0,\\ldots,x_{n-1})\\longmapsto (x_0,\\ldots,x_{i-1},0,x_i,\\ldots,x_{n-1})」。数学核对：Simp_m := {(x_0,…,x_m)∈[0,1]^{m+1} | Σx_i=1}（:220-221）；改后右端共 (i)+(n−i)+1 = n+1 个坐标，第 i 位为 0，坐标和仍为 1，故确为 Simp_n 的元素；δ_i 把第 i 个面嵌入，符合面映射的定义。"},
   {"aspect": "sources", "verdict": "concern",
    "detail": "锚点与节号正确：location「§2.2，ch02.tex:234」——§2.2 自 :192 \\section{拓扑中的上同调} 起，:234 位于 §2.2.1「粘合单形」（:194）内，正是 δ_i 公式所在行；anchor「ch02.tex:232-236」覆盖 δ_i 定义与紧随的「几何严格单形范畴…」一句，行号对得上。但 pages/pdf_pages 均为空（卡在 page_note 明说页码从略），按 §5 B1 无法核印刷页覆盖；且 page_note 称「正文已对照 CUP 2021 英文原书核验」而 note 称「未逐页核对英文原书」，两处口径不完全一致（一为公式已核、一为未逐页核，非硬矛盾）。"},
   {"aspect": "internal", "verdict": "ok",
    "detail": "「初版」错式在工程报告里有据：08_source_code/SY01-17_同调镜像对称性浅入门/工程文件/reports/ch02.md:12 的 before/after 表逐字记「面映射 $(x_0,\\ldots,x_{n-1})\\mapsto(x_1,\\ldots,x_{i-1},0,x_i,\\ldots,x_{n-1})$ → $(x_0,\\ldots,x_{i-1},0,x_i,\\ldots,x_{n-1})$」，并注「靶为 Simp_n，应有 n+1 个坐标且保留 x_0」；工程文件/审校报告.md:27 亦记「ch02：面映射的几何实现补回 x_0（原式只有 n 个坐标）」。卡 original/corrected/why 与这两处一致；related 的 sy0117/concept/chain-complex、sy0117/concept/quiver-representation 均存在。verification.checked_on=2026-11-21 与当前 tex 无冲突（C4）。"}
  ],
  "issues": [],
  "unverifiable_aspects": [],
  "notes": "勘误卡：当前 tex（:232-234）已是改后式，「初版」错式不在 tex 里，而以工程文件/reports/ch02.md:12 的修复记录为据（另见审校报告.md:27、工程文件/README.md 的修复清单）。卡未给印刷页（page_note 已说明从略），本轮只按中译校定本的源码行号核，未逐页对照 CUP 2021 英文原书。"
 },
 {
  "n": 4,
  "date": "2026-11-28",
  "set": "leanstmt",
  "id": "leanstmt/gno1977-s02",
  "path": "datasets/leanstmt/cards/statements/gno1977-s02.json",
  "verdict": "unverifiable",
  "confidence": "medium",
  "checks": [
   {"aspect": "theorem", "verdict": "ok",
    "detail": "A 类纯数学自检成立：exp(w)=1 ⇔ w∈2πiℤ（Complex.exp_eq_one_iff）；取 w=4πiz 得 4πiz=2πin ⇔ 2z=n（n∈ℤ），对一切 z∈ℂ（含 z=0：exp0=1、2z=0）成立，无需非零/实/正性假设。Lean 语句 (z : ℂ) … = 1 ↔ ∃ n : ℤ, 2 * z = (n : ℂ) 与自然语言「对任意复数 z，exp(4πiz)=1 当且仅当 2z 是整数」量词与类型一致，2z∈ℤ 的强制转换写法无歧义；「eG 取半整数」即 z=eG 时 2z∈ℤ，与 U(1) 狄拉克量子化的半整数量化一致。"},
   {"aspect": "sources", "verdict": "concern",
    "detail": "卡没有 sources[] 数组，只有单条 source{paper: Goddard–Nuyts–Olive, Gauge Theories and Magnetic Charge; arxiv: Nucl. Phys. B125 (1977) 1-28（CERN-TH-2255 预印本影印本）; section: 2; pages: [3,3]; anchor: §2 式 (1.3)（量子化条件）及其后对 H=U(1) 的说明}。仓库内查不到该文（datasets/leanstmt 下无 pdf/ 或 external/，datasets/_audit/third_party_2026-11-26/tmp/sources/ 亦无 GNO 1977），因此式 (1.3) 的 4π 归一化、p.3 与「其后对 H=U(1) 的说明」均无法逐字核对。"},
   {"aspect": "internal", "verdict": "ok",
    "detail": "Lean 侧对读通过：datasets/leanstmt/lean/ShuyiFormal/GNO1977/Statements.lean 的 S02 段有 theorem dirac_quantization (z : ℂ) : Complex.exp (4 * (Real.pi : ℂ) * Complex.I * z) = 1 ↔ ∃ n : ℤ, 2 * z = (n : ℂ)，与卡 lean.statement 逐字一致；namespace GNO1977 + 该定理名 = 卡 lean.name「GNO1977.dirac_quantization」；hypotheses「无」与语句无额外 binder 相符；dependencies Complex.exp_eq_one_iff 与该定理证明的首行 rw [Complex.exp_eq_one_iff] 相符；gaps=[] 与 verification.status=certified / sorry_count=0 不矛盾。"}
  ],
  "issues": [],
  "unverifiable_aspects": [
   "卡无 sources[] 数组（n_sources=0），只有单条 source，按手册 §3/§6 直接判 unverifiable（缺来源本身就是报告项）",
   "source 引用的 GNO 1977 原文（Nucl. Phys. B125, §2 式 (1.3), p.3）在仓库内不可得，无法逐字核对式 (1.3) 的系数 4π 与「其后对 H=U(1) 的说明」",
   "source.pages [3,3] 无法与任何可访问的 PDF/影印本对照，页码本身不可核"
  ],
  "notes": "缺来源本身即报告项：卡只有单条 source（非 sources[]），且原书未入库。A 类只做纯数学自检（exp(4πiz)=1 ⇔ 2z∈ℤ 成立、量词与类型清楚），C 类只做卡↔Lean 文件对读；未做网页检索。A/C 两类均为一手对读，但源文献不可得，整体 confidence 记 medium。"
 },
 {
  "n": 5,
  "date": "2026-11-28",
  "set": "leanstmt",
  "id": "leanstmt/witten2015-s04",
  "path": "datasets/leanstmt/cards/statements/witten2015-s04.json",
  "verdict": "unverifiable",
  "confidence": "medium",
  "checks": [
   {"aspect": "definition", "verdict": "ok",
    "detail": "A 类自检：按定义，z 是 N 次单位根 ⇔ z^N=1，故卡的中文陈述（作为刻画）为真；Lean 把它写成 z ∈ rootsOfUnity n ℂ ↔ (z : ℂ)^n = 1（z : ℂˣ），即 Mathlib 的 mem_rootsOfUnity'，对 n≥1 与 z∈ℂ 上真值相同（0^n=0≠1，0 不是解），对 n=0 亦真（rootOfUnity 0=⊤）。变量类型与量词清楚，n 取 ℕ、z 取单位群，无需额外假设。唯一的措辞小疵：hypotheses 称用 ℂˣ「避免零元的平凡解」，而 n≥1 时 0 本就不是解，n=0 时才需 ℂˣ 排除 0——不影响语句真值。"},
   {"aspect": "sources", "verdict": "concern",
    "detail": "卡无 sources[] 数组，只有单条 source{arXiv:1506.04293v3; section 7.1; pages [66,67]; anchor「§7.1（'t Hooft 算符本征值的讨论）」}。该文 PDF 在审计源仓库可查（datasets/_audit/third_party_2026-11-26/tmp/sources/gtgl15.pdf，v3，79 页）：其 TOC 与正文页脚一致地给出 §7「Computing The Hecke Eigenvalue」/§7.1「The Abelian Case」始于印刷 p.68（PDF p.70，页脚「– 68 –」），而卡记 [66,67] 落在 §6 后半（determinant line bundle / 特征标讨论），与 §7.1 不符；卡内无 quote，无法定位到逐字句。"},
   {"aspect": "internal", "verdict": "ok",
    "detail": "Lean 侧对读通过：datasets/leanstmt/lean/ShuyiFormal/Witten2015/Statements.lean:38 有 theorem mem_rootsOfUnity_iff (n : ℕ) (z : ℂˣ) : z ∈ rootsOfUnity n ℂ ↔ (z : ℂ) ^ n = 1 := mem_rootsOfUnity' n z，与卡 lean.statement 逐字一致（含 namespace Witten2015），dependencies「mem_rootsOfUnity'」正是证明体所用；hypotheses 与 ℂˣ 写法一致；gaps=[] 与 certified/sorry_count=0 不矛盾；backtranslation「非零复数 z」与 Lean 的 ℂˣ 一致，而 natural_language.zh 写「复数 z」，属同义放宽，不构成实质矛盾。"}
  ],
  "issues": [],
  "unverifiable_aspects": [
   "卡无 sources[] 数组（n_sources=0），只有单条 source，按手册 §3/§6 判 unverifiable",
   "source 无 quote，§7.1 中与「't Hooft 算符本征值」相关的逐字原文句无法在卡内锚定",
   "source.pages [66,67] 与 arXiv:1506.04293v3 的 §7.1 实际印刷页 p.68（PDF p.70）不符（[66,67] 属 §6 后半），该页码不可核，疑为旧版或误记"
  ],
  "notes": "页码口径：gtgl15.pdf（arXiv:1506.04293v3，79 页）印刷页 = PDF 页 − 2（TOC 与页脚一致；例如 PDF p.66 页脚「– 64 –」），该集 README.md:22 记「PDF 页 − 1」，实际差 1，核页时以页脚为准。卡缺 sources[]，按 §3 判 unverifiable；B check 已记下 source.pages 与 §7.1 实际页不符（若按 issue 口径，属 minor / field=source.pages）。"
 }
]

# 说明性文字里的 TeX 命令只要一个反斜杠（card_says 是原文切片，保持逐字，不动）
def unescape_prose(s):
    prev = None
    while prev != s:
        prev, s = s, s.replace("\\\\", "\\")
    return s

for _r in RECORDS:
    for _c in _r["checks"]:
        _c["detail"] = unescape_prose(_c["detail"])
    _r["notes"] = unescape_prose(_r["notes"])
    _r["unverifiable_aspects"] = [unescape_prose(_x) for _x in _r["unverifiable_aspects"]]
    for _i in _r["issues"]:
        _i["problem"] = unescape_prose(_i["problem"])
        _i["should_be"] = unescape_prose(_i["should_be"])

# ---------- 自检 ----------
A = {"definition","theorem","formula","example","math","mathematical"}
B = {"sources","source","anchor","quotation"}
C = {"internal","consistency","related"}
for r in RECORDS:
    assert set(r) == {"n","date","set","id","path","verdict","confidence","checks","issues","unverifiable_aspects","notes"}, r["id"]
    assert r["verdict"] in {"pass","issue","unverifiable"}
    assert len(r["checks"]) >= 3
    cats = {("A" if c["aspect"] in A else "B" if c["aspect"] in B else "C" if c["aspect"] in C else "?") for c in r["checks"]}
    assert cats >= {"A","B","C"}, (r["id"], cats)
    if r["verdict"] == "issue":
        assert r["issues"]
    else:
        assert not r["issues"]
    raw = read(r["path"])
    nr = norm(raw)
    for iss in r["issues"]:
        assert norm(iss["card_says"]) in nr, ("card_says not verbatim", r["id"])
        for k in ("severity","aspect","field","card_says","problem","should_be","evidence"):
            assert iss.get(k), (r["id"], k)

out = os.path.join(ROOT, "11_card_audit", "daily_verify", "2026-11-28", "notes", "agentD.json")
with io.open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(RECORDS, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("wrote", os.path.relpath(out, ROOT), "rows=", len(RECORDS))
print("card2 card_says =", card2_says)
