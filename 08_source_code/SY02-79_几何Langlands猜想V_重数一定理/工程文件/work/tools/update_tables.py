# -*- coding: utf-8 -*-
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
W = os.path.join(ROOT, "工程文件", "work")

# glossary: 追加本轮关键术语（保持四列：英文/中文/状态/依据）
extra_gl = [
    ("almost simple", "几乎单", "本库统一", "原文 §2 首段（simple modulo a finite center）；SY02-36、SY02-82 既有译法"),
    ("almost isogeny", "殆同源", "新拟", "原文 §2.1.1；本稿译注说明：诱导导群之间同源的态射"),
    ("unit associative algebra", "单位结合代数", "新拟", "原文 §0.2.1；指结合代数对象范畴的单位对象（不是任意含幺代数）"),
    ("unital associative algebra", "含幺结合代数", "本库沿用", "原文 §5.5.1；与 unit associative algebra 区分"),
    ("ind-coherent sheaves", "归纳凝聚层", "本库沿用", "nLab \"ind-coherent sheaves\"；本库 SY02-124"),
    ("nilpotent singular support", "幂零奇异支撑", "本库沿用", "TERMS.tsv T1332；原文 §1.1 与 [AG]"),
    ("spectral action", "谱作用", "本库沿用", "原文 §0.1.2；Hecke 作用给出的 QCoh(LS) 作用"),
    ("2-Fourier-Mukai transform", "2-Fourier-Mukai 变换", "新拟", "原文 §8.1；范畴层之间的 2-函子"),
    ("1-affine", "1-仿射", "本库沿用", "原文 Remark 8.1.5；[Ga3] 的 1-affineness"),
    ("gerbe", "gerbe", "本库沿用", "TERMS.tsv T0811；nLab \"gerbe\""),
    ("z-extension", "z-扩张", "新拟", "原文 §7.1.1 脚注；Kottwitz 的 z-extension"),
    ("stable vector bundle", "稳定丛", "本库沿用", "原文附录 A；[Ra]"),
    ("Kummer sheaf", "Kummer 层", "本库沿用", "原文 §6.2；TERMS.tsv「Kummer local system」"),
    ("Gauss sum", "Gauss 和", "本库沿用", "原文 §6.2 的 C_c^·(G_m, exp⊗Ψ) 计算"),
    ("virtual dimension", "虚拟维数", "本库沿用", "原文 §7.3.9；T^*_y(Y) 的 H^0-H^1 维数差"),
]
p = os.path.join(W, "glossary.tsv")
s = open(p, encoding="utf-8").read()
if not s.endswith("\n"):
    s += "\n"
have = {ln.split("\t")[0].strip() for ln in s.splitlines() if ln.strip() and not ln.startswith("#")}
for en, zh, st, why in extra_gl:
    if en not in have:
        s += f"{en}\t{zh}\t{st}\t{why}\n"
open(p, "w", encoding="utf-8", newline="\n").write(s)

# definitions.tsv: 定义先行，至少 5 条；含来源列
defs = [
    ("几何 Langlands 猜想（GLC）", "geometric Langlands conjecture",
     r"$\BL_G:\Dmod_{\frac12}(\Bun_G)\to\IndCoh_\Nilp(\LS_\cG)$ 是范畴等价",
     "A：原文定义", "§1.1（Conjecture 1.1.3，p.9）", "arXiv:2409.09856 §1.1；arXiv:2405.03599（GLC I）§1"),
    (r"$\CA_G$", "A_G",
     r"单子 $\BL_G\circ\BL_G^L$ 对应的结合代数对象，落在 $\QCoh(\LS_\cG)$",
     "A：原文定义", "§0.1.2、§1.2（p.3、9）", "arXiv:2409.09856 §0.1.2；GLC III Theorem 16.4.2"),
    (r"$\CA_{G,\on{irred}}$", "A_{G,irred}",
     r"$\CA_G$ 限制到不可约局部系统开子叠 $\LS_\cG^{\on{irred}}$ 所得；本文证明它同构于 $\CO$",
     "A：原文定义", "§1.3.4（p.10）", "arXiv:2409.09856 §1.3.4；arXiv:2409.08670（GLC IV）§4"),
    ("几乎单群", "almost simple group",
     "模去有限中心后为单群的约化群；本文把 GLC 归约到几乎单且单连通的 G",
     "A：原文定义", "§2 首段（p.11）", "arXiv:2409.09856 §2；本库 SY02-36/82 术语"),
    ("殆同源", "almost isogeny",
     "诱导导群之间同源的态射 $\phi:G_1\to G_2$，自身不必是同源",
     "A：原文定义", "§2.1.1（p.11）", "arXiv:2409.09856 §2.1.1；本稿译注"),
    ("真空 Poincaré 层", "vacuum Poincaré object",
     r"$\on{Poinc}^{\on{Vac,glob}}_{G,!}\in\Dmod_{\frac12}(\Bun_G)$，由 GLC I 中真空 Whittaker 对象沿 $\fp$ 的 !-直像给出",
     "A：原文引用", "§5.2.1、§6.1.1（p.26、31）", "arXiv:2409.09856 §6.1.1；arXiv:2405.03599（GLC I）§1.3.6"),
    ("Jordan–Hölder 型计数中的 $n_{\CP_{Z_G},\alpha}$", "multiplicity coefficients",
     r"分解 $A_{G,\on{irred}}|_{\LS_{\cG,\alpha}^{\on{irred}}}\simeq\bigoplus \CL_{\CP_{Z_G}}^{\oplus n_{\CP_{Z_G},\alpha}}$ 中的整数系数；本文证明平凡点为 1、其余为 0",
     "A：原文定义", "§5.5.1（p.28）", "arXiv:2409.09856 §5.5.1 式 (5.2)"),
    ("稳定 $G$-丛", "stable G-bundle",
     "对所有极大抛物子群 P 及约化 $\CP_P$ 有 $\langle2\check\rho_P,\deg(\CP_P)\rangle<0$",
     "A：原文定义", "附录 A（Definition A.1.3，p.60）", "arXiv:2409.09856 附录 A；[Ra]"),
    ("2-Fourier–Mukai 变换", "2-Fourier–Mukai transform",
     "预叠对上范畴层 2-范畴之间的 2-函子，由 gerbe 配对与推拉构造",
     "A：原文定义", "§8.1（p.40–41）", "arXiv:2409.09856 §8.1"),
    ("1-仿射", "1-affine",
     r"预叠 $\CY$ 使增强整体截面函子 $\on{ShvCat}(\CY)\to\QCoh(\CY)\mmod$ 为等价的性質",
     "A：原文引用", "Remark 8.1.5（p.41）", "arXiv:2409.09856 Remark 8.1.5；[Ga3]"),
    ("非纯内形式", "non-pure inner form",
     r"由 $Z_G$-gerbe（而非来自 $G_{\on{ad}}$-torsor 的纯内形式）扭常群概形所得的形式",
     "A：原文定义", "§8.6.5、§8.10（p.49、58）", "arXiv:2409.09856 §8.6.5、§8.10"),
    ("重数一定理", "multiplicity one theorem",
     "每个不可约谱参数对应唯一的 Hecke 特征层（至多差张量一个向量空间）",
     "A：原文标题与 §0.2", "标题；§0.2.1（p.3）", "arXiv:2409.09856 标题、摘要、§0.2.1"),
]
p = os.path.join(W, "definitions.tsv")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    f.write("术语\t英文\t定义要点\t依据等级\t首现\t来源\n")
    for row in defs:
        f.write("\t".join(row) + "\n")
print("tables updated:", len(extra_gl), "glossary,", len(defs), "definitions")
