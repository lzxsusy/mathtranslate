# ch20b 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch20b（第 20 章 §20.4–§20.6，全书正文最后一个块） |
| 原书范围 | pp.363–374（底本 PDF p-375–p-386） |
| 译稿 | `源码/chunks/ch20b.tex`（290 行，汉字 6 942 个，40.5 KB） |
| 编译 | `tools/check_chunk.py ch20b`：error 0 / undefined 0 / missing char 0 / Overfull 0 / Underfull 0；9 页 |
| 交稿时间 | 2026-11-23 |

## 0. 范围说明（与任务书的差异）

任务书写「原书 pp.363–374，§20.5–§20.6」。但 pp.363 的正文第一行就是节标题
「20.4. Examples of factorization algebras」，契约 `工程文件/work/contracts/ch20b.md`
的覆盖节也写作「§20.4（p.363）、§20.5（p.369）、§20.6（p.374）」，
`tools/check_chunk.py` 的 `SECTION_OF["ch20b"]` 亦为 4。故本块按原书编号全译
**§20.4–§20.6**（20 个编号项，20.4.1–20.5.7 齐全）。合册时请勿按任务书的「§20.5」核缺。

## 0.1 块首承接（合册必读）

ch20a 收于 p.362 末行被页边界截断的句子「……等同起来——更确切地说，」（该块末行为
`% 块末：句子未完，ch20b 从此处接续（原书 p.362）。`）。本块首段即该句的补完，
**前面没有 `\chapter`、也没有重复章题**：

> 族 $\mathcal Gr_{X,1}\to X$ 到 $x$ 的任意无穷小邻域 $U$ 的限制，都典范地等同于 $U$ 上的平凡族，其纤维为 $\mathcal Gr_x$。

合册时把本块首段直接接在 ch20a 末行之后（`—更确切地说，` 之后），再接本节
`\section{因子化代数的例子}`。译稿第 1–7 行是块头注释，第 9 行是该承接句。

## 1. 结构对照

| 原书编号 | 中文标题 / 内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 块首承接 | ch20a 末句补完：$\mathcal Gr_{X,1}\to X$ 限制到无穷小邻域 $U$ | 362–363 | 9 |
| §20.4 | 因子化代数的例子 | 363 | 11–14 |
| 20.4.1 | 因子化空间的线性化；$(\mathbf 1_I)_!\omega_{X^I}$、$\mathcal V_I=\mathcal V_I^r\otimes\omega_{X^I}^{-1}$、Lie* 代数与万有包络手征代数 | 363–364 | 16–41 |
| 20.4.2 | Kac–Moody 因子化代数；$\widehat G(\mathcal K)/G(\OO)$、$\mathcal L_G$、$V_k(\fg)$ | 364 | 43–58 |
| 命题 20.4.3 | 级别 $k$ 的线性化所得的因子化代数，其手征代数 $\cong V_k(\fg)^r$ | 365 | 60 |
| 20.4.4 | Heisenberg 代数与格顶点代数：$\mathrm{GL}_1$、$\Theta^{\otimes N}$、$\mathbf 1^{(n)}$、$\mathcal V^{(n)}$ | 365 | 62–72 |
| 引理 20.4.5 | $\Theta^{\otimes N}$ 沿 $\mathcal L(n\cdot x)$ 的典范同构 | 366 | 74–79 |
| 证明 20.4.6 | 伴随短正合列与行列式线丛计算 | 366 | 81–99 |
| 20.4.7 | 记号称（无标题）：$\mathcal L\|_x^{\otimes Nn}$、$\Omega\|_x^{\otimes(-Nn^2/2)}$、$[\sqrt N b_n,\sqrt N b_m]=n\delta_{n,-m}N$ | 366 | 101–110 |
| 命题 20.4.8 | $\mathcal V^{(n)}\cong\pi_{\sqrt N n}$ 的 $\Aut_X$-扭 $\Pi_{\sqrt N n}$ | 366 | 112–123 |
| 定理 20.4.9 | $\mathcal V_{\sqrt N\Z}$ 的因子化（超）代数结构 ↔ $V_{\sqrt N\Z}$ | 367 | 125–127 |
| 定理 20.4.10 | 任意偶整格 $\Lambda$：$\mathcal V_\Lambda$ ↔ $V_\Lambda$ | 367 | 129 |
| 20.4.11 | 射流空间与手征 de Rham 复形：$JZ$、$JZ_X$、$JZ_{X,I}$、$LZ_{X,I}$ | 367–368 | 131–135 |
| 命题 20.4.12 | $\{JZ_{X,I}\}$ 构成因子化空间，坐标环 ↔ 交换顶点代数 $A_\infty$ | 368 | 137–139 |
| 20.4.13 | 其他因子化空间：Virasoro 单值化、Wilson adélic Grassmann 簇、$W_{1+\infty}$ | 368–369 | 141–151 |
| §20.5 | 因子化与手征 Hecke 代数 | 369 | 153–158 |
| 20.5.1 | Hecke 对应：$\mathcal Hecke$、$h^{\leftarrow}/h^{\rightarrow}$、$\mathcal Gr_x^{\mathcal P'}$、$H_\lambda$ | 369–370 | 160–187 |
| 20.5.2 | 几何朗兰兹猜想：$V_\lambda^E$、(20.5.1)、Hecke 本征层 | 370–371 | 189–205 |
| 20.5.3 | 几何 Satake 对应：ind-概形、$i^{\lambda,\lambda'}_!$、$\mathrm{IC}_\lambda$ | 371 | 207–211 |
| 定理 20.5.4 | $\mathcal H\simeq\mathrm{Rep}({}^LG)$，$\mathrm{IC}_\lambda\mapsto V_\lambda$ | 371 | 213 |
| 20.5.5 | 卷积张量积与因子化结构：Tannakian、$\mathcal D_k$、环对象、$\mathrm{IC}_0$ | 371–372 | 215–231 |
| 20.5.6 | 手征 Hecke 代数：$R({}^LG)$、$\mathcal R({}^LG)$、$A_k(\fg)$、(20.5.2)、$L_{\lambda,k}$ | 372–373 | 233–264 |
| 20.5.7 | 扭与局部化：$A_k(\fg)_{X,E}^r$、$\widetilde\Delta$、$V\otimes R({}^LG)$ | 373–374 | 266–285 |
| §20.6 | 文献注记 | 374 | 287–290 |

**编号统计**：原书编号项 20 个，译稿一一对应——`\statement` 7 个
（20.4.3、20.4.5、20.4.8、20.4.9、20.4.10、20.4.12、20.5.4）＋「证明 20.4.6」1 个
`\statement{证明}{20.4.6}{}`（同 ch01.tex 先例）＋`\para` 12 个（20.4.7 无标题，作
`\para{20.4.7}{}`，同 ch03.tex/ch09.tex 先例）。带 `\tag` 的编号公式 2 条
（(20.5.1)、(20.5.2)），无编号显示式 25 条，tikzcd 图 1 个（Hecke 对应）。
`\stmtlabel` 7 个：`thm:20.4.3`、`thm:20.4.5`、`thm:20.4.8`、`thm:20.4.9`、
`thm:20.4.10`、`thm:20.4.12`、`thm:20.5.4`；公式标签 `eq:20.5.1`、`eq:20.5.2`；
节标签 `sec:20.4`、`sec:20.5`、`sec:20.6`（§20.5 按要求写作 `\label{sec:20.5}`）。

## 2. 公式核对清单

编号公式逐字核对页面图：

| 编号 | 原书页 | 页面图 | 内容 | 结果 |
| --- | --- | --- | --- | --- |
| (20.5.1) | 371 | p-383 | $H_\lambda(\mathcal F)\simeq V_\lambda^E\boxtimes\mathcal F$ | 通过（$\boxtimes$、上标 $E$） |
| (20.5.2) | 373 | p-385 | $A_k(\fg)=\bigoplus_{\lambda\in P^\vee_+}M_{\lambda,k}\otimes V_\lambda^*$ | 通过（系数照排 $M_{\lambda,k}$，见 §4） |

无编号式逐条回页面图核对（重点如下，均通过）：

- p-375（p.363）：$1\to\C^\times\to\widehat G\to G\to1$；$U(\hat\fg)$ 对 $K-1$ 的商。
- p-376（p.364）：$\mathcal V_I=\mathcal V_I^r\otimes\omega_{X^I}^{-1}$；$j^*_{J/I}\mathcal L_J\simeq j^*_{J/I}(\bigotimes_{i\in I}\mathcal L_{p^{-1}(i)})$；$U\fg\otimes_{U\mathfrak k}\C=U\fg/U\fg\cdot U\mathfrak k$；$\widehat G(\mathcal K)/G(\OO)\to G(\mathcal K)/G(\OO)$。
- p-377（p.365）：$\Theta^{\otimes N}|_L\simeq(\det H^\bullet(L\otimes\Omega^{1/2}))^{\otimes N}$。
- p-378（p.366）：引理 20.4.5 式 $\Theta^{\otimes N}|_{\mathcal L(n\cdot x)}=\Theta^{\otimes N}|_{\mathcal L}\otimes\mathcal L|_x^{\otimes Nn}\otimes\Omega|_x^{\otimes(-Nn^2/2)}$；$0\to\mathcal L\to\mathcal L(x)\to\mathcal L|_x\otimes T_xX\to0$；$\det H^\bullet(\mathcal L(x))=\det H^\bullet(\mathcal L)\otimes\mathcal L|_x\otimes\Omega|_x^{-1}$；$\mathcal L(n\cdot x)|_x=\mathcal L|_x\otimes\Omega|_x^{\otimes-n}$；$\det H^\bullet(\mathcal L\otimes\Omega^{1/2}(n\cdot x))=\det H^\bullet(\mathcal L\otimes\Omega^{1/2})\otimes\mathcal L|_x^{\otimes n}\otimes\Omega|_x^{\otimes(-n^2/2)}$；$[\sqrt N b_n,\sqrt N b_m]=n\delta_{n,-m}N$。
- p-379（p.367）：$\mathcal V_{\sqrt N\Z}=\bigoplus_{n\in\Z}\mathcal V^{(n)}=\bigoplus_{n\in\Z}\pi_{\sqrt N n}$；$H=\Lambda\otimes_\Z\C^\times$；$JZ=\Spec A_\infty$、$JZ_X=\Aut_X\times_{\Aut\OO}JZ$。
- p-381（p.369）：$\mathcal Hecke=\{(\mathcal P,\mathcal P',x,\phi)\}$；$\Aut\OO\ltimes G(\OO)$、$\widehat{\mathcal P}'_x$。
- p-382（p.370）：$h^{\leftarrow}(\mathcal P,\mathcal P',x,\phi)=\mathcal P$、$h^{\rightarrow}(\mathcal P,\mathcal P',x,\phi)=(x,\mathcal P')$；$\Pic X\times\mathcal K^\times_x/\OO^\times_x$；$H_\lambda(\mathcal F)=h^{\rightarrow}_!(h^{\leftarrow*}(\mathcal F)\otimes\mathrm{IC}_\lambda)$。
- p-383（p.371）：$V_\lambda^E=E\times_G V_\lambda$（照排）；$i^{\lambda,\lambda'}:\overline{\mathcal Gr}_\lambda\hookrightarrow\overline{\mathcal Gr}_{\lambda'}$；$\mathcal M_{\lambda'}\simeq i^{\lambda,\lambda'}_!\mathcal M_\lambda$。
- p-384（p.372）：$m:\mathcal R\otimes\mathcal R\to\mathcal R$；$\mathrm{IC}_0\otimes\mathrm{IC}_0\simeq\mathrm{IC}_0$；$\mathcal D_k$ 与中心元 $K\mapsto k$。
- p-385（p.373）：$R({}^LG)=\Fun{}^LG=\bigoplus_{\lambda\in P^\vee_+}V_\lambda\otimes V_\lambda^*$；$\mathcal R({}^LG)=\bigoplus_{\lambda\in P_+}\mathrm{IC}_\lambda\otimes V_\lambda^*$（照排，见 §4）；$A_k(\fg)=\Gamma(\mathcal Gr,\mathcal R({}^LG)\otimes\mathcal L^{\otimes k})$；$L_{\lambda,k}=\Gamma(\mathcal Gr,\mathrm{IC}_\lambda\otimes\mathcal L^{\otimes k})$。
- p-386（p.374）：$A_k(\fg)_{X,E}^r=E\times_{{}^{L}G}A_k(\fg)_X^r\simeq\bigoplus\mathcal M^r_{\lambda,k}\otimes(V_\lambda^E)^*$；$V\otimes R({}^LG)\simeq\underline{V}\otimes R({}^LG)$。

## 3. 译注清单（4 条，均 ≤4 行）

| 译稿行 | 位置 | 类型 | 内容摘要 | 标注 |
| --- | --- | --- | --- | --- |
| 108 | 20.4.7（p.366） | 易错点 | 中心元以 $N$ 倍恒等作用，须把 $b_n$ 按 $\sqrt N$ 重标度，对易关系才回到 $n\delta_{n,-m}$ | [来源：原书 p.366] |
| 195 | 20.5.2（p.371） | 原文照排 | $V_\lambda^E=E\times_G V_\lambda$ 与 $E$ 为 ${}^LG$-丛不合，p.374 同一构造作 $\times_{{}^{L}G}$ | [来源：原书 p.374] |
| 209 | 20.5.3（p.371） | 易错点 | 此处是下叹号 $i^{\lambda,\lambda'}_!$，不是 $i_*$；右 $\mathcal D$-模沿闭嵌入的相容延拓用 $!$-前推 | [来源：原书 p.371] |
| 253 | 20.5.6（pp.373–374） | 原文照排 | 三处记号不一致：直和指标 $P_+$（应为 $P^\vee_+$）、系数 $M_{\lambda,k}$ 对定义 $L_{\lambda,k}$、p.374 又作 $\mathcal M^r_{\lambda,k}$ | [来源：原书 pp.373–374]＋【原文如此】 |

## 4. 原文笔误与记号疑点

详见 `工程文件/block-reports/ch20b-formula-fixes.tsv`（7 条）。其中影响数学内容、已在正文
加【原文如此】并加译注的是 2 条：p.371 的 $E\times_G V_\lambda$、pp.373–374 的
$P_+$/$M_{\lambda,k}$/$L_{\lambda,k}$ 三处不一致。其余（p.370 图中箭头标签、「arbitary」、
「this this」、「i.e,」）属英文散文或图的标注，译文按正确含义处理并登记备查，正文不搬
拼写错误。

## 5. 新增术语（16 条，候补 glossary）

本块写作范围限四文件，**未改动** `工程文件/work/glossary.tsv`（同 ch20a 先例），以下按
glossary 的五列格式列出，待合册时追加：

| english | 中文 | 等级 | 依据/备注 | 首现 |
| --- | --- | --- | --- | --- |
| factorization space | 因子化空间 | B | 原书 §20.4.1（p.363）；ch20a 已多次用作词组，本块确立为术语 | ch20b |
| linearization | 线性化 | B | 原书 §20.4.1（p.363）；"linearization of factorization spaces" | ch20b |
| Hecke correspondence | Hecke 对应 | B | 原书 §20.5.1（p.369）；Hecke 保留原文 | ch20b |
| Hecke eigensheaf | Hecke 本征层 | B | 原书 §20.5.2（p.370）；"Hecke eigensheaf with eigenvalue E" | ch20b |
| geometric Satake correspondence | 几何 Satake 对应 | B | 原书 §20.5.3（p.371） | ch20b |
| convolution tensor product | 卷积张量积 | B | 原书 §20.5.5（p.372）；与 ch19"外张量积"配套 | ch20b |
| coweight | 余权 | B | 原书 §20.5.1（p.369）；整余权格 $P^\vee$ | ch20b |
| dominant integral coweight | 支配整余权 | B | 原书 §20.5.1（p.369）；$P^\vee_+$ | ch20b |
| universal enveloping chiral algebra | 万有包络手征代数 | B | 原书 §20.4.1（p.363）；"universal enveloping chiral algebra" | ch20b |
| parabolic subgroup | 抛物子群 | A | 原书 §20.5.2（p.370） | ch20b |
| adélic Grassmannian | adélic Grassmann 簇 | C | 原书 §20.4.13（p.368）；adélic 不译，与全书 adèle 用法一致 | ch20b |
| jet space | 射流空间 | B | 原书 §20.4.11（p.368）；与已有"射流概形"（ch06b）区分 | ch20b |
| loop space | loop 空间 | B | 原书 §20.4.11（p.368）；loop 不译，与全书一致 | ch20b |
| ring object | 环对象 | B | 原书 §20.5.5（p.372）；范畴中的环对象 | ch20b |
| Tannakian formalism | Tannakian 形式体系 | C | 原书 §20.5.5（p.372） | ch20b |
| Goresky–MacPherson extension | Goresky–MacPherson 延拓 | B | 原书 §20.5.3（p.371）；人名保留 | ch20b |

引理/定理沿用既有译名，未计入：`factorization algebra`、`chiral algebra`、
`chiral Hecke algebra`、`theta line bundle`、`external tensor product`、`modification`、
`semisimple`、`quasi-conformal vertex algebra` 均在 glossary 中已有条目。

## 6. 排版与检查记录

```
tools/check_chunk.py ch20b        （cwd = 源码/）
通过 | error 0 | undefined 0 | missing char 0 | Overfull 0
check_ch20b.pdf: 9 pages（Underfull 0）
```

- 页数取自 `_build/ch20b/check_ch20b.pdf`（pymupdf 读页数）；脚本自身的页数正则被超长
  路径折行破坏，显示「页数 ?」，与 ch20a/ch15b 同，不是错误。
- 单块编译时 `\section` 显示为 19.4/19.5/19.6：check 脚本对本块 `\setcounter{chapter}{19}`
  且 b 块不写 `\chapter`，合册时接在 ch20a 的 `\chapter{20}` 之后即为 20.4/20.5/20.6。
- 渲染校验一律用 pymupdf 转 PNG 后目视；本机 poppler 缺 Adobe-GB1 语言包，
  `pdftoppm`/`convert_file` 会把中文整页丢字且日志不报 missing char。
- 本 preamble 下多字母 `\mathcal` 会渲染成乱码（如 `\mathcal{Gr}` 显示为「H|||」），全块
  统一写作 `\mathcal Gr`、`\mathcal Hecke`（单字母＋罗马字母），已核查 0 处多字母写法。
- 已逐页目视 1–9 页；修掉的问题：两处 $\Omega$ 指数里的 `\big(` 过大、20.5.7 首句的
  「单连通、单的」语序、「几何 Langlands 纲领」改「几何朗兰兹纲领」、20.5.5 漏译整节
  （初稿缺 20.5.5 全部正文与标题，已补）、L253 译注的脚注标记曾单独成行（已把 `\zhnote`
  移到「其中」之后）。

## 7. 未决事项

1. **holonomic 译名**：本块 §20.5.2 把 "irreducible holonomic $\mathcal D$-module" 译作
   「不可约完整 $\mathcal D$-模」；glossary 中 ch18b 记作「holonomic（不译）」（等级 C）。
   建议主审统一，倾向「完整 D-模」。
2. **glossary 追加**：§5 的 16 条待并入 `工程文件/work/glossary.tsv`（本块未改该文件）。
3. **合册接排**：本块首段须紧接 ch20a 末行（见 §0.1），中间不得补句号或分段。
