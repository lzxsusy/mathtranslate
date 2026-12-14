# -*- coding: utf-8 -*-
import re, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
D = os.path.join(ROOT, "工程文件", "work", "pdftext")
OUT = os.path.join(ROOT, "资料卡", "03-条款索引.md")

content = {
"0.2.6": "概要所用维数计数依赖 de Rham 设置特有的整体函数代数现象",
"1.1.3": "GLC：$\\mathrm{L}_G$ 是等价（猜想）",
"2.1.6": "殆同源下 $\\phi^!$ 与 $\\mathrm{L}_G$ 的函子图交换且与谱作用相容",
"2.2.10": "$\\phi^{\\prime !}$ 不是 $\\phi^{\\prime}_!$ 的左伴随（说明换群论证的细节）",
"2.3.3": "$\\operatorname{QCoh}(\\operatorname{LS}_{{}^L G_2})\\otimes_{\\operatorname{QCoh}(\\operatorname{LS}_{{}^L G_1})}\\operatorname{IndCoh}_{\\mathrm{Nilp}}\\simeq\\operatorname{IndCoh}_{\\mathrm{Nilp}}$",
"2.3.5": "换群：$\\operatorname{QCoh}\\otimes_{\\operatorname{QCoh}}\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_{G_1})\\simeq\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_{G_2})$",
"2.3.7": "若 $\\mathrm{L}_{G_1}$ 是等价，则 $\\mathrm{L}_{G_2}$ 是等价",
"2.3.9": "若 GLC 对 $G_{sc}$ 成立，则对 $G$ 成立",
"2.3.11": "若 GLC 对所有几乎单、单连通 $G$ 成立，则对任意约化群成立",
"2.4.5": "换群证明中的子范畴分解（按 $Z_{G_1}$ 的特征标）",
"2.4.7": "满子范畴 $\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_{G_1})'$ 由 $\\operatorname{LS}'_{{}^L G_1}$ 上的层给出",
"3.3.5": "伴随群 $\\check G\\neq PGL_n$ 在 $g=1$ 时 $\\operatorname{LS}_{\\check G}^{\\mathrm{irred}}=\\varnothing$",
"4.1.3": "映射 (4.1) 给每个 $\\check G$-丛典范附上 étale $\\pi_1(\\check G)$-gerbe",
"4.1.6": "$\\operatorname{Bun}_{\\check G}\\to\\operatorname{Ge}_{\\pi_1(\\check G)}(X)$ 在 $\\tau_{\\leq1}$ 截断上是同构",
"4.2.5": "$\\operatorname{Ge}_{\\pi_1(\\check G)}(X)$ 每分支上的每个 $\\mu_\\infty$-torsor 来自某个 $\\mathcal L_{\\mathcal P_{Z_G}}$",
"4.3.2": "在 $g\\geq2$ 且排除 $g=2,A_1$ 时，$\\operatorname{LS}_{\\check G}^{\\mathrm{irred}}\\to\\operatorname{Bun}_{\\check G}$ 在 $\\tau_{\\leq1}$ 上同构",
"4.3.3": "$\\operatorname{LS}_{\\check G}^{\\mathrm{irred}}$ 上每个 étale 局部系统分裂为一维局部系统直和",
"4.3.5": "$\\operatorname{Bun}_{\\check G}^{\\mathrm{stbl}}$ 在 $\\operatorname{Bun}_{\\check G}$ 中的补集余维 $\\geq2$",
"4.3.6": "关于 $\\operatorname{Bun}_G$ 稳定轨迹补集的经典文献说明（[NR] 起）",
"4.3.8": "$\\operatorname{LS}_{\\check G}^{\\mathrm{stbl}}\\to\\operatorname{Bun}_{\\check G}^{\\mathrm{stbl}}$ 光滑、满射，纤维为仿射空间",
"5.1.5": "$\\mathcal O_{\\operatorname{LS}_{\\check G,\\alpha}}\\otimes(-)$ 与幂等元 $\\mathcal P_\\alpha$ 典范等同",
"5.1.7": "$\\mathcal L_{\\mathcal P_{Z_G}}^{\\otimes-1}\\otimes(-)$ 与中心平移 $\\mathcal P_{Z_G}\\cdot(-)$ 典范等同",
"5.2.3": "$k\\to H^0(\\operatorname{End}(\\operatorname{Poinc}^{\\mathrm{Vac}}_{G,!,\\alpha}))$ 是同构",
"5.2.4": "$H^i(\\operatorname{End}(\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}))=0$（$i\\neq0$）",
"5.2.5": "$\\dim H^0(\\operatorname{End}(\\operatorname{Poinc}^{\\mathrm{Vac,glob}}_{G,!}))=|Z_G|$",
"5.2.7": "非平凡 $\\mathcal P_{Z_G}$ 平移后，$H^0\\operatorname{Hom}(\\operatorname{Poinc},\\mathcal P_{Z_G}\\cdot\\operatorname{Poinc})=0$",
"5.2.8": "非平凡 $\\mathcal P_{Z_G}$ 平移后，$\\operatorname{Hom}(\\operatorname{Poinc},\\mathcal P_{Z_G}\\cdot\\operatorname{Poinc})=0$",
"5.3.2": "$\\operatorname{LS}_{\\check G}$ 是维数 $\\dim(\\mathfrak g)\\cdot2(g-1)$ 的经典局部完全交",
"5.3.3": "$\\operatorname{LS}_{\\check G}$ 是 Cohen–Macaulay，维数 $\\dim(\\mathfrak g)\\cdot2(g-1)$",
"5.3.5": "排除 $g=2$ 且根系数含 $A_1$ 时，$\\operatorname{LS}_{\\check G}^{\\mathrm{irred}}$ 补集余维 $\\geq2$",
"5.3.7": "$\\operatorname{LS}_{\\check G}^{\\mathrm{irred}}\\hookrightarrow\\operatorname{LS}_{\\check G}$ 在连通分支集合上双射",
"5.4.2": "$A_{G,\\mathrm{irred}}$ 在每个连通分支上是若干 $\\mathcal L_{\\mathcal P_{Z_G}}$ 的直和",
"5.5.3": "$\\mathcal O\\to\\jmath_*(\\mathcal O)$ 在 $H^0(\\Gamma(\\operatorname{LS}_{\\check G},-))$ 上诱导同构",
"5.6.3": "$g\\geq2$ 时对每个连通分支 $\\alpha$，$k\\to\\Gamma(\\operatorname{LS}_{\\check G,\\alpha},\\mathcal O)$ 同构",
"5.6.4": "可用 [FT, Theorem 4.2] 的形变论证直接证明推论 5.6.3",
"5.6.5": "推论 5.6.3 是 de Rham 情形的特殊现象，Betti 模叠有更多整体函数",
"5.6.7": "$g\\geq2$ 与非平凡 $\\mathcal P_{Z_G}$ 时，$\\Gamma(\\operatorname{LS}_{\\check G},\\mathcal L_{\\mathcal P_{Z_G}})=0$",
"7.2.3": "命题 4.3.5 在 $G=SL_2,g=2$ 时失效：半稳定但非稳定轨迹维数 2（按脚注 unstable=非稳定）",
"7.3.3": "纤维维数估计与 $\\mathfrak q$ 在稠密开子叠上光滑",
"7.3.4": "$\\dim(\\operatorname{LS}_P)\\leq\\dim(\\operatorname{LS}_M)+\\dim(\\mathfrak n(P))(2g-1)-1$",
"7.3.7": "命题 5.3.5 在 $G=SL_2,g=2$ 时失效：可约轨迹维数 5",
"7.3.10": "拟光滑概形的虚拟维数/纤维的 $H^{-1}$ 估计引理",
"7.3.11": "上述引理的拟光滑代数叠版本",
"7.4.6": "稳定 $G$-丛容许联络的判别（A. Weil）：每个 Levi 约化度数 0",
"8.1.5": "1-仿射预叠的定义；$\\operatorname{Ge}_\\Gamma(\\operatorname{pt})$ 不是 1-仿射的",
"8.1.8": "若 $\\operatorname{2-FM}_{Y_1\\to Y_2}$ 是等价，则反向也是等价且复合为恒等",
"8.2.4": "在 (8.11) 下，$a$ 对 $C_2|_{\\mathbf 0_{H_2}}$ 的作用对应 $C_1$ 上张量 $\\mathcal L_a$",
"8.2.6": "直和项 $C_{1,\\omega}$ 对应 $(C_2|_{\\mathbf 1_{H_2}})_\\omega$",
"8.2.8": "整体截面与求值的交换图（绝对情形）",
"8.3.3": "Verdier 对偶给出的配对是 2-Fourier–Mukai 型的",
"8.3.6": "2-FM 复合是 $\\operatorname{ShvCat}(\\operatorname{Ge}_\\Gamma(X))$ 上由 $\\Gamma$ 的反演给出的对合",
"8.4.4": "$\\operatorname{ShvCat}$ 上的典范等价（相容性）",
"8.4.7": "$\\mathcal O_{\\operatorname{Ge}_\\Gamma(X),\\alpha}$ 的作用对应 $C_\\Gamma$ 的直和分解",
"8.4.9": "$\\mathcal L_{\\mathcal P_{Z_G}}^{\\otimes-1}$ 的作用对应平移",
"8.4.13": "相对情形的交换图",
"8.5.4": "通常 Fourier–Mukai 例子中的对象对应",
"8.6.5": "$\\operatorname{Bun}_{G,\\mathcal G_{Z_G}}$ 可看作非纯内形式 $G_{P_{G_{\\mathrm{ad}}}}$ 的丛叠",
"8.6.8": "$\\operatorname{2-FM}(\\operatorname{D-mod}^{Z_G}_{1/2}(\\operatorname{Bun}_{G_{\\mathrm{ad}}}))\\simeq\\operatorname{D-mod}^{\\pi_1(\\check G)}_{1/2}(\\operatorname{Bun}_G)$（差反演）",
"8.6.9": "反向 2-FM 的对应（配合推论 8.3.6）",
"8.7.7": "存在 $\\operatorname{Rep}(\\check G_{sc})_{\\operatorname{Ran},G}^{\\otimes-1}$ 的典范作用",
"8.7.10": "局部化函子与整体化的比较（引理）",
"8.8.2": "空间 $\\operatorname{Ge}_\\Gamma(D_x)$、$\\operatorname{Ge}_\\Gamma(D_x^\\times)$、$\\operatorname{Ge}_\\Gamma(D_x)_x$ 的显式描述",
"8.8.4": "局部 Verdier 配对也是 Fourier–Mukai 型",
"8.8.7": "映射 (8.39) 在连通分支集合上双射",
"8.8.10": "存在一个幺半函子（$\\operatorname{Rep}$ 作用的比较）",
"8.9.8": "$\\operatorname{Op}^{\\mathrm{mon-free}}_{\\check G,x}$ 映入扭仿射 Grassmann 形的理由",
"8.10.2": "$\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_{G,\\mathcal G_{Z_G}^{-1}})$ 用通常范畴与谱作用表达",
"8.10.3": "非纯内形式的 GLC：$\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_{G,\\mathcal G_{Z_G}^{-1}})\\simeq\\operatorname{IndCoh}_{\\mathrm{Nilp}}(\\operatorname{LS}_{\\check G})\\otimes\\cdots$",
"8.10.7": "$Z_{\\check G}$-gerbe 扭的自守范畴用 $\\operatorname{Bun}_{G_{sc}}$ 与 $\\operatorname{LS}_{\\check G,\\mathcal G_{Z_{\\check G}}}$ 表达",
"8.10.8": "非纯内形式 GLC 的另一侧：$\\operatorname{D-mod}_{1/2}(\\operatorname{Bun}_G)_{\\mathcal G_{Z_{\\check G}}}\\simeq\\operatorname{IndCoh}_{\\mathrm{Nilp}}(\\operatorname{LS}_{\\check G,\\mathcal G_{Z_{\\check G}}})$",
"8.10.9": "预期平行的等价在 Fargues–Scholze 理论中也成立",
"8.11.1": "算术变体设定：$k=\\mathbb F_p$，$\\ell$-进层；引用 [AGKRRV1, Conjecture 21.2.7]",
"8.11.2": "对 $Z_{\\check G}$-gerbe 的 $\\ell$-进层版本 (8.46)",
"8.11.3": "Frobenius 作用与紧支撑函数空间 (8.47)",
"8.11.4": "迹公式与 metaplectic（球面）自守范畴表达式 (8.48)",
"A.1.3": "$G$-丛半稳定/稳定定义：对极大抛物约化 $\\langle2\\check\\rho_P,\\deg(\\mathcal P_P)\\rangle\\leq0$（$<0$）",
"A.1.4": "对 $G=GL_n$ 还原通常斜率定义（子丛 $\\mathcal E_0\\subset\\mathcal E$ 计算）",
"A.2.2": "半稳定/稳定等价于对 Borel 约化的度数条件 (A.1)",
}
# scan items
items = {}
pat = re.compile(r'^(Theorem|Proposition|Lemma|Corollary|Conjecture|Remark|Definition|Example)\s+([A-Z]?\d+(?:\.\d+){0,2})\.')
for f in sorted(glob.glob(os.path.join(D, "p*.txt"))):
    pg = int(os.path.basename(f)[1:4])
    for line in open(f, encoding="utf-8"):
        m = pat.match(line.strip())
        if m:
            typ, num = m.group(1), m.group(2)
            if num in ("3.1.8", "5.3.5") and pg in (4, 10):
                continue
            if num not in items:
                items[num] = (pg, typ)
# definitions/examples appendix lines missed
items["A.1.3"] = (60, "Definition")
items["A.1.4"] = (60, "Example")
for k in ("5.3", "3.1", "3.3"):
    items.pop(k, None)
# extra numbered items that appear as paragraph numbers? skip; only theorem-like
rows = []
for num, (pg, typ) in sorted(items.items(), key=lambda kv: (kv[1][0], kv[0])):
    desc = content.get(num)
    if desc is None:
        desc = "见原文陈述（未单独摘要）"
    rows.append(f"| {num} | {typ} | {pg} | {desc} |")
head = ("# 资料卡 03 · 条款索引\n\n"
        "> 用途：给一个编号，30 秒内定位到原文页与一句话内容。口径：编号与类型照原文；页为底本印刷页（= PDF 页 = `工程文件/work/pdftext/pNNN.txt`）。"
        f"本表覆盖原文全部带编号的定理/命题/引理/推论/猜想/注/定义/例共 {len(rows)} 条；正文的编号段落（如 5.5.1、8.6.1 等）与公式编号 (0.1)–(8.48) 不在此表，可在 PDF 中按编号检索。\n\n"
        "| 编号 | 类型 | 页 | 一句话内容 |\n|---|---|---|---|\n")
tail = """
## 公式索引（关键式子）

| 式子 | 内容 | 页 |
|---|---|---|
| (0.1)/(0.2) | GLC 的 Langlands 函子 $\mathrm{L}_G$ | 2 |
| (0.3) | 单位映射 $\mathcal O_{\operatorname{LS}_{{}^L G}}\to A_G$ | 3 |
| (0.4) | $\mathcal O_{\operatorname{LS}_{{}^L G}^{\mathrm{irred}}}\to A_{G,\mathrm{irred}}$ | 3 |
| (1.3) | $\mathcal O\to A_G$ 的同构等价 | 9 |
| (1.4) | 不可约轨迹上的单位映射 | 10 |
| (2.12) | 换群函子等价的交换图 | 16 |
| (4.1) | $\operatorname{Bun}_{\check G}\to\operatorname{Ge}_{\pi_1(\check G)}(X)$ | 22 |
| (4.5) | gerbe 配对 $\operatorname{Ge}_{Z_G}(X)\times\operatorname{Ge}_{\pi_1(\check G)}(X)\to\operatorname{Ge}_{\mu_\infty}(\mathrm{pt})$ | 26 |
| (5.2) | $A_{G,\mathrm{irred}}$ 的直和分解（系数 $n_{\mathcal P_{Z_G},\alpha}$） | 28 |
| (5.5) | 第 2 步把 $\Gamma$ 化为 $\operatorname{Hom}(\operatorname{Poinc},\mathcal P_{Z_G}\cdot\operatorname{Poinc})$ | 29 |
| (5.7) | $\Gamma(\operatorname{LS}_{\check G},A_G)\simeq\operatorname{End}(\operatorname{Poinc}_{G,!}^{\mathrm{Vac,glob}})$ | 30 |
| (8.12) | Verdier 对偶配对（2-FM 型，定理 8.3.3） | 43 |
| (8.20)–(8.22) | $\operatorname{D-mod}^{Z_G}_{1/2}$ 的整体截面与纤维 | 48 |
| (8.23) | $\operatorname{D-mod}^{\check G}_{1/2}(\operatorname{Bun}_G)\in\operatorname{ShvCat}(\operatorname{LS}_{\check G})$ | 49 |
| (8.44) | 算术变体的 $\ell$-进 GLC 假设 | 59 |
| (8.48) | metaplectic 自守范畴的表达式 | 60 |
| (A.1) | Borel 约化的度数条件 | 61 |

## 未编号但关键的结果

- **§5.5 主结论**（p.28–30）：第 0–4 步证明 $\mathcal O\to A_{G,\mathrm{irred}}$ 是同构，以 `\qed[GLC]` 收束；没有单独的 Theorem 环境。
- **§8.11 算术变体**（p.59–60）：原文自述为 informal remarks，依赖 [AGKRRV1] 的猜想，引用时须注明。
- **§4.2.7 线丛构造**（p.27）：$\mathcal L_{\mathcal P_{Z_G}}$ 的三重身份（étale 局部系统、de Rham 局部系统、凝聚线丛），是 §5 全部公式的记号基础。
"""
md = head + "\n".join(rows) + "\n" + tail
open(OUT, "w", encoding="utf-8", newline="\n").write(md)
print("rows", len(rows), "missing desc", [r for r in items if r not in content])
