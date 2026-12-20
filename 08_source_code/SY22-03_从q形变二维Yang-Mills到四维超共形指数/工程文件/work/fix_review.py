# -*- coding: utf-8 -*-
"""按独立审校 review03 报告修订译文（R-01 至 R-06）。只改译注文字与一处等价花括号，不改任何数学内容。"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CH = os.path.join(ROOT, "源码", "chunks")

REPL = {
    "ch02": [
        # note 6 (R-05)
        (r"""[来源：原文 §1 p2；所引 [4] Gadde–Pomoni–Rastelli–Razamat, JHEP 1003 (2010) 032, arXiv:0910.2225；[6] Gadde–Rastelli–Razamat–Yan, JHEP 1008 (2010) 107, arXiv:1003.4244] 原文由 S-对偶推出度规与结构常数满足结合律，即形成一个结合代数；$SU(2)$、$SU(3)$ 情形的结合性已在原文所引 [4] 与 [6] 中直接验证。括号内关于无穷维态空间须放宽 TQFT 公理的说明为原文所有。""",
         r"""[来源：原文 §1 p2；[4] arXiv:0910.2225、[6] arXiv:1003.4244] 原文由 S-对偶推出度规与结构常数构成结合代数；$SU(2)$、$SU(3)$ 情形已在 [4,6] 直接验证。括号内 TQFT 公理说明为原文所有。"""),
    ],
    "ch03": [
        # note 7 (R-04 + R-05)
        (r"""[来源：原文 §2 p2 式 (12) 及其后的等式] 这里的 $[x]_q$ 是原文所定义的 $q$-形变数；分子分母同乘 $-1$ 即得常见的对称 $q$-数。原文取这一负号写法，是为了直接得到后文的 $[n]_q=\chi_n(q^{1/2})$；$\chi_n$ 表示 $SU(2)$ 的 $n$ 维不可约表示的特征标。""",
         r"""[来源：原文 §2 p2 式 (12) 及其后] $[x]_q$ 是原文定义的 $q$-形变数；分子分母同乘 $-1$ 即常见对称 $q$-数。按此定义可直接核对后文 $[n]_q=\chi_n(q^{1/2})$，$\chi_n$ 为 $SU(2)$ 的 $n$ 维不可约表示特征标。"""),
        # note 9 (R-05)
        (r"""[来源：原文 §2 p2] 取一个逸度为 $q^{1/2}$ 后，由 $[n]_q=\chi_n(q^{1/2})$ 可知 $\chi_{\mathcal R}(q^{1/2})=[|{\mathcal R}|]_q$，它恰好消去 $\hat{\mathcal I}_{222}$ 求和中的分母 $[|{\mathcal R}|]_q$，于是得到 $\hat{\mathcal I}_{222}(a,b,q^{1/2})=\mathcal N_{222}(q)\hat\eta_2(a,b)$。原文把这一操作称为「封闭」穿刺点。""",
         r"""[来源：原文 §2 p2] 取逸度为 $q^{1/2}$ 时，由 $[n]_q=\chi_n(q^{1/2})$ 得 $\chi_{\mathcal R}(q^{1/2})=[|{\mathcal R}|]_q$，恰消去求和的分母，所得即下一式；原文称此操作为「封闭」穿刺点。"""),
    ],
    "ch04": [
        # note 10 (R-05)
        (r"""[来源：原文 §3 p3 式 (14)(15)] ${\rm dim}_q{\mathcal R}_{\underline{\lambda}}$ 是表示的 $q$-形变维数，可看作把 $SU(N)$ 维数公式中的整数 $[m]$ 换成 $q$-形变数 $[m]_q$；$\chi_{\underline{\lambda}}(\mathbf x)$ 则由 Schur 多项式的行列式公式给出，即 $SU(N)$ 的特征标。原文把两式作为已知公式直接引用，未在此证明。""",
         r"""[来源：原文 §3 p3 式 (14)(15)] 式 (14) 是表示的 $q$-形变维数（把维数公式中的整数换成 $q$-形变数）；式 (15) 是 Schur 行列式给出的 $SU(N)$ 特征标。原文作为已知公式引用，未在此证明。"""),
        # note 12 (R-05)
        (r"""[来源：原文 §3 p3；所引 [6] Gadde–Rastelli–Razamat–Yan, JHEP 1008 (2010) 107, arXiv:1003.4244 与 [9] Argyres–Seiberg, JHEP 0712 (2007) 088] 原文明确这是猜想（we conjecture）：$E_6$ SCFT 的指数正比于 $q$-形变 $SU(3)$ Yang–Mills 的结构常数 $C_{SU(3)_q}$。该指数本身由 [6] 借助 Argyres–Seiberg 对偶 [9] 间接算出，并非直接由拉格朗日量计算；比例中的归一化因子 ${\cal N}_{333}(q)$ 由与 [6] 的 $q$ 展开逐阶比对定出。""",
         r"""[来源：原文 §3 p3；[6] arXiv:1003.4244、[9] arXiv:0711.0054] 原文明确此处是猜想（we conjecture）：$E_6$ 的指数正比于 $q$-形变 $SU(3)$ 结构常数。指数由 [6] 借 Argyres–Seiberg 对偶 [9] 间接算出；归一化由与 [6] 的 $q$ 展开定出。"""),
    ],
    "ch05": [
        # note 14 (R-05)
        (r"""[来源：原文 §3 p3 式 (19)(20)] 原文只说这一等式可由 $q$ 的级数展开验证，并未给出证明。这里的 $C_{SU(3)_q}(\mathbf{x_1},\mathbf{x_2};a)$ 与上一小节三个极大穿刺点的 $C_{SU(3)_q}(\mathbf{x_i})$ 用了同一记号，但后者是三个 $SU(3)$ 逸度的函数，此处多了一个 $U(1)$ 逸度 $a$；读者应据自变量区分二者。""",
         r"""[来源：原文 §3 p3 式 (19)(20)] 原文只说 (19) 可由 $q$ 级数展开验证，未给证明。此处的 $C$ 与 §3.1 同记号，但多一个 $U(1)$ 逸度 $a$，读者应据自变量区分。"""),
        # note 15 (R-05)
        (r"""[来源：原文 §3 p3] 「部分封闭」指把结构常数中的一个 $SU(3)$ 逸度向量取成 $SU(2)$ 的特殊组合；具体到这里，第三个特征标的味逸度取为 $(a\,q^{1/2},aq^{-1/2},a^{-2})$，于是三极大穿刺点的结构常数化为两极大穿刺点加一个 $U(1)$ 穿刺点的 $C_{SU(3)_q}(\mathbf{x_1},\mathbf{x_2};a)$。""",
         r"""[来源：原文 §3 p3] 「部分封闭」指把 $SU(2)$ 逸度 $(q^{1/2},q^{-1/2})$ 嵌入 $SU(3)$ 逸度。这里第三个特征标的逸度取 $(a\,q^{1/2},aq^{-1/2},a^{-2})$，三极大结构常数便化为 $331$ 的 $C$。"""),
    ],
    "ch06": [
        # note 16 (R-05)
        (r"""[来源：原文 §4 p4；Gaiotto, arXiv:0904.2715 [hep-th]（原文引 [5]）] 这里的 $T_{N}$ 理论指 Gaiotto 构造的、由带三个极大穿刺点的球面给出的四维 $\mathcal N=2$ 超共形理论。原文明确这是猜想（we conjecture），随后只用 $q$ 展开与 S-对偶、算符谱作检验，并未给出证明。""",
         r"""[来源：原文 §4 p4；[5] arXiv:0904.2715] $T_N$ 指带三个极大穿刺点的球面对应的四维 $\mathcal N=2$ 超共形理论。原文明确这是猜想（we conjecture），只作 $q$ 展开等检验，未证明。"""),
        # note 17 (R-05)
        (r"""[来源：原文 §4 p4] 原文把这两族 Higgs 分支算符与猜想中的因子逐项对应：第一族来自 $\eta(\mathbf{x})^{-\half}$ 因子，第二族来自 $C_{SU(N)_q}$ 中基本表示与反基本表示特征标的三重乘积项 $\chi_{\square}(\mathbf{x}_1)\chi_{\square}(\mathbf{x}_2)\chi_{\square}(\mathbf{x}_3)$ 与 $\chi_{\overline\square}(\mathbf{x}_1)\chi_{\overline\square}(\mathbf{x}_2)\chi_{\overline\square}(\mathbf{x}_3)$。这是支持猜想的物理检验，而不是证明。""",
         r"""[来源：原文 §4 p4] 原文将两族 Higgs 分支算符分别对应到猜想中的 $\eta^{-1/2}$ 因子与 $C_{SU(N)_q}$ 中含基本、反基本特征标的三重乘积项；这是支持猜想的物理检验，而非证明。"""),
        # note 18 (R-05)
        (r"""[来源：原文 §4 p4 图 1 及图注] 图 1 给出非极大穿刺点的味逸度分配规则示例：Young 图的每一列高度记录嵌入 $SU(2)\subset SU(N)$ 的一个表示维数，图注末句的 $S(\dots)$ 约束即乘积 $(ab)^5(cde)^4f^2gh=1$。底本用 EPS 矢量图，译文只将其转为等价 PDF，图形与标签未重画。""",
         r"""[来源：原文 §4 p4 图 1 及图注] 图 1 示非极大穿刺点的味逸度分配：列高为嵌入的 $SU(2)$ 表示维数，$S(\dots)$ 约束即 $(ab)^5(cde)^4f^2gh=1$。底本 EPS 只转为等价 PDF，未重画。"""),
    ],
    "ch07": [
        # note 19 (R-05)
        (r"""[来源：原文 §4 p4] 对嵌入 $SU(2)\subset SU(N)$，原文把 $SU(N)$ 的基本表示按 $SU(2)$ 的不可约表示分解，并把所得 Young 图的列高记录为该表示的维数；该嵌入在 $SU(N)$ 中的中心化子（commutant）就是穿刺点的味对称性。原文说明它采用的是 [11] 的术语，只讨论正则穿刺点。""",
         r"""[来源：原文 §4 p4] 嵌入 $SU(2)\subset SU(N)$ 由基本表示按 $SU(2)$ 不可约表示分解指定；Young 图列高记表示维数，中心化子（commutant）即味对称性。原文依 [11] 只论正则穿刺点。"""),
        # note 20 (R-03 + R-05)
        (r"""[来源：原文 §4 p4] 原文对一般穿刺点只写出带因子 ${\mathcal N}_{\lambda_1,\lambda_2,\lambda_3}(q)$ 与 ${\mathcal A}_{\lambda_i}(\Lambda_i)$ 的猜想形式，并说明这些因子原则上可由箭图的不同 S-对偶确定，但没有给出显式公式；文中只对极大穿刺点与后面的 $E_7$ 例子写出了显式归一化。""",
         r"""[来源：原文 §4 p4] 一般（generic）穿刺点只有带未知因子 $\mathcal N_\lambda$、$\mathcal A_{\lambda_i}$ 的猜想形式，原文未给归一化通式，只以 $E_7$ 为例；$U(1)$ 穿刺点的 $331$ 与 $NN1$ 公式则显式给出了前因子。"""),
        # R-01: restore redundant braces
        (r"""\frac{q^{n}(1+q^n)}{1-q^n}""",
         r"""\frac{q^{n}(1+q^n)}{1-q^{n}}"""),
    ],
    "ch08": [
        # note 22 (R-02)
        (r"""[来源：原文 §5 p5] 原文用 compelling evidence（令人信服的证据）而不断言已经证明；摘要与正文多处明确写 conjecture，证据来自 $q$ 展开、S-对偶与 Higgs 分支算符谱的吻合。译文保留这一语气：这一 $4d/2d$ 对偶仍是猜想。""",
         r"""[来源：原文 §5 p5] 原文用 compelling evidence（令人信服的证据）而未断言已证；正文多处写 conjecture，讨论用此措辞，摘要则沿用较强的 identify/evaluate。译文照原文保留各自语气。"""),
    ],
}


def notes(t):
    out = []
    for m in re.finditer(r"\\zhnote\s*\{", t):
        i = m.end(); depth = 1; j = i
        while j < len(t) and depth > 0:
            c = t[j]
            if c == "\\":
                j += 2; continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        out.append(t[i:j - 1])
    return out


def main():
    for cid, pairs in REPL.items():
        p = os.path.join(CH, cid + ".tex")
        t = open(p, encoding="utf-8").read()
        for old, new in pairs:
            n = t.count(old)
            if n != 1:
                raise SystemExit("replacement count %d for %s: %r" % (n, cid, old[:60]))
            t = t.replace(old, new)
        open(p, "w", encoding="utf-8", newline="\n").write(t)
    bad = 0
    for i in range(1, 9):
        cid = "ch%02d" % i
        t = open(os.path.join(CH, cid + ".tex"), encoding="utf-8").read()
        for k, b in enumerate(notes(t), 1):
            flag = "" if len(b) <= 160 else "  <-- OVER 160"
            if len(b) > 160:
                bad += 1
            print(cid, k, len(b), flag)
    print("over160:", bad)


if __name__ == "__main__":
    main()
