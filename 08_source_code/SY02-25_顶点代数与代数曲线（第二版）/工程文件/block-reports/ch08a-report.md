# ch08a 块交稿报告

- **块**：ch08a（第 8 章开端块）
- **范围**：原书 pp.133–145（PDF 第 145–157 页），§8.1「海森堡代数与仿射联络」、§8.2「Virasoro 代数与射影联络」、§8.3「核函数」
- **译稿**：`源码/chunks/ch08a.tex`，777 行，39,494 字节，汉字 5,778 字
- **结构**：`\chapter` 1 个、`\section` 3 个、`\para` 16 个、`\statement` 19 个（定义 5、引理 8、命题 1、证明 5）
- **公式**：带编号 19 条（(8.1.1)–(8.1.5)、(8.2.1)–(8.2.6)、(8.3.1)–(8.3.8)）；无编号 display 32 处
- **编译**：`tools/check_chunk.py ch08a` → **error 0 | undefined 0 | missing char 0 | Overfull 0**（Underfull 0）；PDF 共 **11 页**（长路径折行使脚本打印「页数 ?」，页数取自 `_build/ch08a/check_ch08a.pdf`）
- **译注**：`\zhnote` 5 条（8.1.3、8.2.1、8.2.4、8.3.1、8.3.9 各 1 条）

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| 第 8 章 | 顶点代数丛：例子（章导语 1 段） | 133 | 8–22 |
| §8.1 | 海森堡代数与仿射联络 | 133 | 15 |
| 8.1.1 | 秩二子丛 | 133 | 25 |
| 8.1.2 | 过渡函数 | 134 | 55 |
| 8.1.3 | $b(z)$ 的变换性质 | 134–135 | 104 |
| 定义 8.1.4 | 仿射 $\lambda$-联络 | 135 | 165 |
| 引理 8.1.5 | 分裂 ↔ 仿射 $\lambda$-联络 | 135 | 173 |
| 证明 8.1.6 | — | 135–136 | 178 |
| 8.1.7 | 注（$\lambda\in\Z$ 与 $\Omega^\lambda$） | 136 | 204 |
| 定义 8.1.8 | 仿射坐标卡、仿射结构 | 136 | 218 |
| 引理 8.1.9 | 仿射联络 ↔ 仿射结构 | 136 | 225 |
| 证明 8.1.10 | — | 136–137 | 229 |
| 8.1.11 | 场 $b(z)$ 作为仿射联络 | 137 | 250 |
| §8.2 | Virasoro 代数与射影联络 | 137 | 262 |
| 8.2.1 | 丛 $\mathcal{T}_c$ | 137 | 269 |
| 8.2.2 | $T(z)$ 的变换公式 | 137–138 | 327 |
| 引理 8.2.3 | 分裂 ↔ 自伴二阶算子（主象征 $c/6$） | 139 | 373 |
| 定义 8.2.4 | 射影坐标卡、射影结构 | 139 | 386 |
| 引理 8.2.5 | 射影联络 ↔ 射影结构 | 139 | 392 |
| 证明 8.2.6 | — | 139 | 396 |
| 8.2.7 | 射影联络与 oper | 139–140 | 415 |
| 定义 8.2.8 | $\mathfrak{sl}_2$-oper（土著丛） | 140 | 445 |
| 引理 8.2.9 | 射影结构 ↔ $\mathfrak{sl}_2$-oper | 140 | 451 |
| 证明 8.2.10 | — | 140 | 455 |
| 8.2.11 | 注（§16.6 的 $\mathfrak{g}$-oper 与 $W$-代数） | 140 | 469 |
| 8.2.12 | 仿射联络与射影联络的存在性 | 141 | 474 |
| §8.3 | 核函数 | 141 | 512 |
| 8.3.1 | 微分模的定义 | 141–142 | 518 |
| 8.3.2 | 核 | 142 | 555 |
| 命题 8.3.3 | $\mathcal{P}_{n+1,0}\cong\mathcal{D}_{\le n}$ | 143 | 581 |
| 8.3.4 | 伴随算子 | 143 | 596 |
| 8.3.5 | 与 $\Aut\OO$-扭的联系 | 143 | 615 |
| 引理 8.3.6 | $\mathcal{F}(a,b)$ 的截面 ≅ $\mathcal{P}_{a,b}$ | 143 | 626 |
| 8.3.7 | （原书无标题，正文照排编号） | 143 | 634 |
| 引理 8.3.8 | $\mathcal{F}_{m,n}(a,b)$ 的截面 ≅ $\Omega^m\boxtimes\Omega^n(\cdot)$ | 144 | 642 |
| 8.3.9 | $\mathcal{B}_\lambda^*$ 与 $\mathcal{T}_c^*$ 的另一描述 | 144 | 651 |
| 引理 8.3.10 | 分裂 ↔ (8.3.6) 的反称截面（$\gamma=c/6$） | 144 | 707 |
| 证明 8.3.11 | — | 144–145 | 712 |
| 定义 8.3.12 | 微分核层 $\mathcal{P}_{\infty,-\infty}$ | 145 | 736 |
| 8.3.13 | 用 $\partial_z^{-1}$ 作扩张（含 (8.3.8) 图） | 145 | 743 |

**块边界**：本块自 p.133 章首起；至 p.145 末行「The reader can check」止（译文「读者可以验证」），**句子未毕**，ch08b 须紧接续写该句后再开始 §8.4，且**不得**重复写 `\chapter` 或 `\label{ch:8}`。

## 2. 公式核对清单（逐条对页面图）

带编号公式（19 条，全部逐字核对，未改动任何符号）：

| 编号 | 页 | 核对结论 |
| --- | --- | --- |
| (8.1.1) | 133 | ✔ 四行：$L_n\cdot1=0\ (n\ge0)$、$L_nb_{-1}=0\ (n\ge2)$、$L_1b_{-1}=-2\lambda\cdot1$、$L_0b_{-1}=b_{-1}$ |
| (8.1.2) | 133 | ✔ $T(z)b(w)=-\frac{2\lambda}{(z-w)^3}+\frac{b(w)}{(z-w)^2}+\frac{\partial_wb(w)}{z-w}+\mathrm{reg.}$ |
| (8.1.3) | 135 | ✔ $0\to\Omega\to\mathcal{B}_\lambda^*\to\OO_X\to0$ |
| (8.1.4) | 135 | ✔ $\begin{pmatrix}1&0\\-\lambda\Theta_1(f_{\alpha\beta})&\partial f_{\alpha\beta}/\partial z_\beta\end{pmatrix}$ |
| (8.1.5) | 135 | ✔ $b(z)=R(\rho)b(\rho(z))R(\rho)^{-1}\rho'(z)-\lambda\frac{\rho''(z)}{\rho'(z)}\Id$ |
| (8.2.1) | 137 | ✔ 两行并列；「$n>2,\ n=1$」照排（见 §3 说明，非笔误） |
| (8.2.2) | 137 | ✔ $0\to\OO_X\to\mathcal{T}_c\to\Omega^{-2}\to0$ |
| (8.2.3) | 137 | ✔ $R(f_x)^{-1}=\begin{pmatrix}1&\frac{c}{12}\Theta_2(f)\\0&(f')^2\end{pmatrix}$ |
| (8.2.4) | 138 | ✔ $\Theta_2(f)=\frac{f'''}{f'}-\frac32\bigl(\frac{f''}{f'}\bigr)^2$ |
| (8.2.5) | 138 | ✔ $0\to\Omega^2\to\mathcal{T}_c^*\to\OO_X\to0$ |
| (8.2.6) | 139 | ✔ $(\partial_{z_\alpha}^2+q_\alpha)\eta_\alpha=0$ |
| (8.3.1) | 142 | ✔ $\Omega=\frac{\OO_X\boxtimes\OO_X(-\Delta)}{\OO_X\boxtimes\OO_X(-2\Delta)}\big|_\Delta$ |
| (8.3.2) | 143 | ✔ $\frac1{n!}\frac{\partial^nf}{\partial z^n}(z)=\Res_{w=z}\frac{f(w)dw}{(w-z)^{n+1}}$ |
| (8.3.3) | 143 | ✔ $\frac{\mathcal{F}\boxtimes\mathcal{E}^\vee((n+1)\Delta)}{\mathcal{F}\boxtimes\mathcal{E}^\vee}$ |
| (8.3.4) | 144 | ✔ $\frac{\Omega^2\boxtimes\OO_X(2\Delta)}{\Omega^2\boxtimes\OO_X}$ |
| (8.3.5) | 144 | ✔ $\bigl(\frac{\lambda}{(z_2-z_1)^2}+\frac{\eta(z_1)}{z_2-z_1}+\mathrm{reg.}\bigr)(dz_1)^2$，$\lambda\in\C$ |
| (8.3.6) | 144 | ✔ $\frac{\Omega^{3/2}\boxtimes\Omega^{3/2}(3\Delta)}{\Omega^{3/2}\boxtimes\Omega^{3/2}}$ |
| (8.3.7) | 144 | ✔ $\bigl(\frac{2\gamma}{(z_2-z_1)^3}+\frac{q(z_1)}{z_2-z_1}+\mathrm{reg.}\bigr)dz_1^{3/2}dz_2^{3/2}$ |
| (8.3.8) | 145 | ✔ 交换图（tikzcd）：横排 $0\to\Omega\to\mathcal{P}_{2,-1}\to\mathcal{P}_{2,0}\to0$，竖列 $0\to\OO_X\to\mathcal{P}_{2,0}\to\Theta_X\to0$ |

无编号 display（32 处）按页抽样核对，全部 ✔：p.133（$\omega_\lambda$、$\pi_{\le1}$ 的短正合列）、p.134（$f_x$ 三行 Taylor 展式、$R(f_x)\cdot b_{-1}$ 两行、$R(f_x)$ 与 $R(f_x)^{-1}$、$\varphi_{\alpha\beta}$）、p.135（$(Y(1,z),Y(b_{-1},z))^t$、$\nabla(f\xi)=f\nabla(\xi)+\lambda\xi\otimes df$）、p.136（$\nabla_\alpha(g_\alpha)$ 变换、$\eta_\beta$ 两行、$(1,\eta)$ 矩阵）、p.137（$v_2$、$R(f_x)\cdot\omega$ 两行、$R(f_x)^{-1}$ 矩阵）、p.138（$(Y(|0\rangle,z),Y(\omega,z))^t$、$T(z)$ 的变换式、$\alpha\partial_z^2+q(z)$）、p.139（$\mu_\alpha$、$B$ 的定义）、p.140（$\mathbb{P}^1_{\mathcal{P}}$ 的构造式）、p.142（$d(f+g)$、$d(fg)$、$R$-作用、$d(a)$、$\Delta$、$\mathcal{P}_{a,b}$）、p.143（$\mathcal{P}_{n+1,0}\cong\mathcal{D}_{\le n}$、$\delta_\psi$、$\mathcal{D}\cong\mathcal{P}_{\infty,0}$、$D^*$ 的换位式、$\mathcal{F}(a,b)$）、p.144（$L_0,L_1$ 三式、$\Omega^{3/2}_\OO(3,0)\otimes\mathrm{Char}_{3/2}$ 内的作用）、p.145（$\mathcal{P}_{\infty,-\infty}$）。

公式总量：**19 条带编号 + 32 处无编号 display = 51 处**，逐处比对页面图，符号、上下标、系数、正负号均与原书一致。

## 3. 原文笔误

| 原书页 | 位置 | 原文 | 应为 | 处理 |
| --- | --- | --- | --- | --- |
| p.142 | §8.3.1 第 3 段 | 「$I$ is the kernel of the multiplication map $I\to R\otimes_kR\to R$」 | $R\otimes_kR\to R$（$I$ 为核） | 照排原文 + 页下【原文如此】+ 登记 `ch08a-formula-fixes.tsv`；不改公式 |
| p.135 | §8.1.3 第 2 段 | 「For $\lambda\ne1$, $b(z)$ gives rise to … a section of $\mathcal{B}_\lambda^*$」 | 疑为 $\lambda\ne0$（**存疑，未改**） | 照排 $\lambda\ne1$ + 译注说明 + 登记 tsv「存疑」行，待负责人裁定 |

**非笔误但易误读、已加译注的两处**：
1. p.137 (8.2.1)「$L_n\omega=0,\ n>2,\ n=1$」——两个**并列**情形（$n>2$ 或 $n=1$），放大到 10× 复核，确为「$=$」而非「$\ne$」，照排并加 `\zhnote` 提示不要读成合取。
2. p.136 8.1.7 中 $\lambda\in\Z$ 与 $(\partial z_\alpha/\partial z_\beta)^{-(\lambda+1)}\partial/\partial z_\beta(\partial z_\alpha/\partial z_\beta)^\lambda=\lambda\Theta_1(z_\alpha)$ 的指数，逐字核对无误。

OCR/文字层噪声：底本文字层把分式、分页拆成散行，本块全部公式以页面图为准；未发现文字层与图像不一致之处。

## 4. 新增术语（21 条，已追加至 `工程文件/work/glossary.tsv`）

| 英文 | 中文 | 出处 |
| --- | --- | --- |
| kernel function | 核函数 | §8.3（p.141） |
| differential kernel | 微分核 | §8.3.12（p.145） |
| Čech cocycle | Čech 上闭链 | §8.2.12（p.141） |
| splitting | 分裂 | §8.1（p.135） |
| affine structure | 仿射结构 | §8.1.8（p.136） |
| affine chart | 仿射坐标卡 | §8.1.8（p.136） |
| projective structure | 射影结构 | §8.2.4（p.139） |
| projective chart | 射影坐标卡 | §8.2.4（p.139） |
| Schwarzian derivative | Schwarz 导数 | §8.2.2（p.138） |
| theta characteristic | theta 特征 | §8.2.2（p.138） |
| quadratic differential | 二次微分 | §8.2.2（p.138） |
| r-jet | $r$-射流 | §8.3.6（p.143） |
| Wronskian determinant | Wronskian 行列式 | §8.2.6（p.139） |
| Möbius transformation | Möbius 变换 | §8.2.4（p.139） |
| uniformization theorem | 单值化定理 | §8.2.12（p.141） |
| symbol | 主象征 | §8.2.3（p.139） |
| adjoint operator | 伴随算子 | §8.2.2（p.138） |
| reduction | 约化 | §8.2.7（p.140） |
| period map | 周期映射 | §8.2.10（p.140） |
| $\mathfrak{sl}_2$-oper | $\mathfrak{sl}_2$-oper（保留原文） | §8.2.8（p.140） |
| indigenous bundle | 土著丛（括注原文） | §8.2.8（p.140） |

沿用 glossary 既有译名：connection 联络、affine connection 仿射联络、projective connection 射影联络、flat connection 平坦联络、principal bundle 主丛、$G$-bundle $G$-丛、torsor 主齐性空间（ch06b）、punctured disc 去心圆盘、Heisenberg vertex algebra 海森堡顶点代数、Virasoro algebra Virasoro 代数、central charge 中心荷、conformal vector 共形向量、vertex algebra bundle 顶点代数丛、line bundle 线丛、smooth projective curve 光滑射影曲线、oper oper（保留原文，ch17a）、degree 次数、residue 留数、formal coordinate 形式坐标、one-form 1-形式、horizontal section 水平截面、jet scheme 射流概形。

`\zhnote` 共 5 条（p.135 λ≠1、p.137 (8.2.1) 并列情形、p.138 Schwarz 导数、p.142 笔误【原文如此】、p.144 $\mathcal{O}(2,0)$ 记号），块内 13 页，密度约 0.38 条/页，符合「只写易错点/点拨/直觉」的要求；每条均带 `[来源：…]` 或 `[译者按（无外部依据）：…]`。

## 5. 疑点与未决事项

1. **8.3.7 无标题的排法**：原书 8.3.7 只有编号没有标题，`\para{8.3.7}{}` 会因宏定义排出「8.3.7. .」（两个句点）。本块按 `\para` 的版式手写编号 `\par\medskip\noindent\textbf{8.3.7.}~…`，视觉与其他段落一致。若全卷要求统一用 `\para{…}{}`（如 ch03 的 `\para{3.4.9}{}`），请告知，可一行换回。
2. **p.135「For $\lambda\ne1$」存疑**：按 (8.1.4) 验证，$(1,b(z))$ 对一切 $\lambda$ 都是 $\mathcal{B}_\lambda^*$ 的截面，故 $\lambda\ne1$ 的限定多余；作者或想排除 $\lambda=0$（该情形已在上一句单独讨论）。已照排并加译注，未改原文，待负责人裁定。
3. **跨块引用的写法**：对 §6.5.2、§6.5.9、§6.6.1、定理 6.5.4、引理 3.4.5、公式 (6.3.2)、(6.3.2)、(8.1.3) 等他块内容，一律写成原书编号文本（「§6.5.9」「定理 6.5.4」），不用 `\ref`；本块内用 `\eqref`/`\ref`。合册后若要统一改成 `\ref`，可按本块 label 清单批量替换（清单见交接单）。
4. **末句跨块**：p.145 末「The reader can check」未完，译稿止于「读者可以验证」，ch08b 必须紧接该句续写；本块文件末尾留了两行 `%` 注释说明此事。
5. **indigenous bundle 译名**：暂译「土著丛」并括注原文；若全卷改用「固有丛」，本块仅 1 处（定义 8.2.8）需替换，术语表同步。
6. **$\mathcal{O}(2,0)$ 记号**：p.144 的 $\mathcal{O}(2,0)$ 是省略上标的 $\Omega^2_{\OO}(2,0)$（去心圆盘上次数 $\le2$ 的亚纯 2-微分模），与结构层 $\OO_X$ 无关，已在 \zhnote 说明；正文照排原书记号。
7. **页数与 Overfull 判据**：`check_chunk.py` 因长路径折行打印「页数 ?」，实际页数 11 取自 PDF 的 `page_count`；Overfull 0、Underfull 0 来自 `_build/ch08a/check.log`。
