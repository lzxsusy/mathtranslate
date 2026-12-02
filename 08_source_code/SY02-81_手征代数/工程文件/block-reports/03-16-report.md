# 块 03-16 翻译报告

## 1. 基本信息

| 项 | 值 |
| --- | --- |
| 原书 | Beilinson–Drinfeld, *Chiral Algebras* |
| 块号 | 03-16 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\03-16.txt`（UTF-8，502 行） |
| 原书页范围 | 印刷页 **p.263–p.270**（PDF 页 265–272） |
| 块首 | p.263 中部，`3.10.8. From θ-data to lattice algebras.` |
| 块尾 | p.270 中部，命题证明末的 □（p.270 该行以下属于 03-17 的 3.10.14） |
| 所属节 | 3.10 格手征代数与手征幺半群（续块，无 \chapter/\section） |
| 交付 | `源码/chapters/03-16.tex`（199 行） |
| 自检工具 | `grep`、Python 配对检查、XeLaTeX 两遍编译 |

## 2. 编号段落数：任务书 5 段 vs 源文 6 段

任务书写"编号段落数 5（首 3.10.8. / 末 3.10.13.）"，**源文实为 6 个编号段落**：

1. `3.10.8.` From θ-data to lattice algebras.（p.263）
2. `3.10.9` The Heisenberg Lie* subalgebra.（p.264）
3. `3.10.10.` The boson-fermion correspondence.（p.266）
4. `3.10.11.` REMARK（[Ro] 重构）（p.266）
5. `3.10.12.` Group ind-scheme basics.（p.267）
6. `3.10.13.` The Heisenberg groups.（p.269）

**原因**：原书 3.10.9 的编号后**没有句点**（只印作 "3.10.9"），任务书统计脚本大约按 `\d+\.\d+\.\d+\.` 计数，于是漏掉 3.10.9，得到 5。逐页核对 PDF p.265–272 确认 3.10.9 确为独立编号段落（小型大写标题 + 独立起始段），译文仍按项目体例写作 `\srcnum{3.10.9.}`（编号数字与源文一致，只补体例要求的句点）。

## 3. 交付统计与自检结果

| 检查项 | 结果 |
| --- | --- |
| `grep -c '\srcnum'` | **6**（= 源文编号段落数） |
| `grep -c '% \[p\.'` | **8**（p.263–p.270，逐页无缺无重） |
| 带号公式 | 6 个 `\tag`：(3.10.8.1)(3.10.8.2)(3.10.9.1)(3.10.10.1)(3.10.13.1)(3.10.13.2) |
| 花括号 / 方括号 | 平衡（`{`−`}` = 0，`[`−`]` = 0） |
| `\begin`/`\end` | 6 对，全部为 `equation*`，无未配对 |
| 脚注 | 9 条（原书 101–109，编号随章自动重排） |
| 中文字数 | **3590** 个汉字（全文；本块无纯注释行中的汉字） |
| 反斜杠 | 无双反斜杠；无 Markdown 围栏；无 `\documentclass`、`\label`、`\ref`、`\cite`、`\newcommand` |
| 编译 | `xelatex` 两遍，**0 error、0 over/underfull box**，6 页 |

页标记落点（`% [p.N]` 均独占一行）：

- `% [p.263]` 文件首行（块首）
- `% [p.264]` 在 λ_{S,Z}=lim← 公式前
- `% [p.265]` 在 3.10.9 首段中"；由于／左端经由 c^{γ,−γ}…"之间（该页从句子中间开始）
- `% [p.266]` 在 μ 展开式（`aligned`）第一行之后
- `% [p.267]` 在 c̃−ι̃c 公式前
- `% [p.268]` 在"注. 在上述定义中…"前
- `% [p.269]` 在"相应的群样元素 δ_g…"前
- `% [p.270]` 在"有中心 G_m-扩张 Z♭⊂T(K_x)♭…"前

## 4. 版式处理

- 续块，**无** `\chapter`/`\section`；块首即 `\srcnum{3.10.8.}`。
- 编号段落的标题行（From θ-data…、The Heisenberg Lie* subalgebra 等）**写在 `\srcnum` 之后并加粗**（`\textbf{…}`），不另起 `\srcnum`；"3.10.11. REMARK" 写作 `\srcnum{3.10.11.} \textbf{注.}`。
- 定义/引理/命题/注/例/证明用 `\bdhead{…}`；段内 (i)(ii)… 首项随标题同行（"(i)" 正体），其余用 `\bditem{ii}` 等；□ 一律 `\hfill$\square$`。
- 页首注释独占一行，公式跨页时把页标记放在公式内部（p.266、p.267 两处），保证 8 个页标记对应 8 页。

## 5. 术语与译名

按冻结术语表：手征代数、因子化代数、格（手征）代数、θ-数据（θ-datum）、归纳概形、群归纳概形、形式概形、形式光滑、紧合态射、平坦、局部自由、中心扩张、超扩张（super extension）、主齐性空间 / 余主齐性空间（cotorsor）、泛包络代数、对称代数、Clifford 代数、Baer 和、符号配对（symbol pairing）、算子乘积展开（ope，正文保留 ope）。
固定不译：Picard、Cartier、Contou-Carrère、Taylor、Laurent、Hopf、profinite、tame、Lie\*、Spf/Spec、SGA、[Ro]/[CC]/[BBE]/[Dem]/[D2]、Grothendieck 记号。
沿前块：`\DD iv`＝Div、`\mathcal{P}^\theta(X,\Gamma)`＝θ-数据的 Picard 群胚、`\mathcal{T}^\vee_X`＝T^∨-主齐性空间的群胚。
本块首现并统一：海森堡（Heisenberg）κ-扩张 / 海森堡群 / 海森堡 Lie\* 子代数、玻色–费米对应（boson-fermion correspondence）、超扩张、奇偶同态、余主齐性空间、符号配对、tame 符号。

## 6. 公式重建与逐字核对

全部公式均对照页面图（`bd_src/pages/p265–p272.png`，PDF 页＝印刷页+2）重建，并对源文 OCR 折行处逐条校验。要点：

- (3.10.8.1) 右端是**大并集** `\bigcup_{R_\alpha}`（OCR 易误作直和），内层 `\lambda_{R_\alpha}\otimes_{R_\alpha}\mathcal{H}om_{\OO_Z}(R_\alpha,\OO_Z)`。
- (3.10.8.2) 配对左端 `\DD iv(X,\Gamma)_{\Delta,X}\times\mathcal{T}^\vee_X\to\mathbb{G}_{mX}`；第二行 `\operatorname{Nm}_{D/Z}(f)\langle\gamma,\gamma^\vee\rangle`。
- 3.10.9 起全用**上标** `\lambda^\gamma,\lambda^\eta,\lambda^{\pm\gamma}`（3.10.10 用 `\lambda^{\pm1}`，3.10.11 用 `\lambda^\gamma,\tilde\iota^\gamma,\tilde c^{\gamma_1,\gamma_2}`），3.10.8 内的 `c_{\gamma,-\gamma}` 一类保留下标——与原书一致。
- `A/\omega 1_A`（不是 `A/\omega^1A`）：A 模去单位截面生成的 ω-倍数；(iii) 中为 `A/\omega\lambda^\eta`。
- (3.10.9.1) 右端目标空间原书印作 `F^\ell\otimes A/\omega 1_{F\otimes A}`（1 的下标是 `F\otimes A`，放大核对确认），照录。
- 命题 (v)：`\mathcal{T}^\vee(\OO_X)=\OO_X^\times\otimes\Gamma^\vee\to\Aut t^\theta_{\DD}=t^*\otimes\omega`，`f\otimes\gamma^\vee\mapsto\gamma^\vee\otimes df/f`。
- 3.10.10：`\lambda_\pm:=\lambda^{\pm1}\otimes\omega`；`(\lambda_{+\DD}\oplus\lambda_{-\DD})^\flat=\lambda_{+\DD}\oplus\lambda_{-\DD}\oplus\omega`；配对落在 `P^*_2(\{\lambda_{+\DD},\lambda_{-\DD}\},\omega)`（正体 P，非花体）。
- 3.10.11：`P=\sum\lambda^{\gamma_1}\boxtimes\lambda^{\gamma_2}(\kappa(\gamma_1,\gamma_2)\Delta)\subset j_*j^*N\boxtimes N`；理想生成元为 `\tilde\iota^0(1)-1_{\tilde A}` 与 `\tilde c^{\gamma_1,\gamma_2}-\tilde\iota^{\gamma_1+\gamma_2}c^{\gamma_1,\gamma_2}`。
- 3.10.12：`G=\operatorname{Spf}P:=\bigcup\operatorname{Spec}P_\alpha`、`P^*=\bigcup P^*_\alpha`、`(\lambda^{-\flat}_P)^*=\bigcup(\lambda^{-\flat}_{P_\alpha})^*`、`Q_1\otimes^{k[G]}Q_2\subset Q_1\hat\otimes Q_2`。
- 3.10.13：tame 符号 `(-1)^{v(f)v(g)}(f^{v(g)}/g^{v(f)})(x)`；`\{f,g\}_x=\operatorname{Nm}_{\operatorname{div}g/R}f`；`\epsilon^\kappa(f\otimes\gamma)=v(f)\kappa(\gamma,\gamma)\bmod 2`；`\{\ \}^\kappa_x` 与 `\mathrm{Heis}` 群胚记号。
- 长公式（μ 展开、(3.10.9.1) 前的复合、3.10.9 (i) 的 ope）用 `aligned`/断行，编译后无 overfull。

## 7. 存疑与需上游确认

1. **编号段落数**：任务书 5 段，实际 6 段（见第 2 节），已按源文 6 段交付。
2. **块首／块尾切分**：源 chunk 从 p.263 页面中部开始（前一页 3.10.7 证明的收尾未含），结尾止于 p.270 中间；p.270 余下内容（3.10.14 起）已在 `03-17.tex` 出现（其首行同为 `% [p.270]`），两文件在 p.270 处首尾相接、无重复无缺漏。
3. **脚注 100**：源 chunk 末尾带有脚注 100（`Nm_{D/Z}` 的定义）的文字，但其锚点在 p.263 之前、属 03-15 的 3.10.7 证明；本块**未译**该脚注，如需保留请由 03-15 处理。
4. **原书印刷疑似笔误，均照录未改**：
   - p.267 `\tilde c^{\gamma_1,\gamma_2}-\tilde\iota^{\gamma_1+\gamma_2}c^{\gamma_1,\gamma_2}\in A^\ell_X\otimes\cdots` 中的 `A^\ell_X` **无波浪号**（同页上文 `\tilde A^\ell_X` 有），按原书照录；
   - p.268 注中 `k[H(K)_x]=k`（应是 `H(K_x)` 之意），照录；
   - p.268 末 `\lambda_g` 与紧接的 `\lambda^\flat_{g_1}` 记号不一致，照录。
5. **3.10.9 标题**：原书编号无句点（"3.10.9 The Heisenberg Lie* subalgebra."），译文按体例补为 `\srcnum{3.10.9.}`，数字未改。
6. **"图景"类措辞**：3.10.12 (b) "The above picture has a twisted version" 译作"上述图景有一个扭曲的版本"，如全书有统一说法可替换。
7. 3.10.11 标题原文为 REMARK（非"注"体例段），本块按编号段落处理为 `\srcnum{3.10.11.} \textbf{注.}`，与 01-02/03-01 中 `\srcnum{1.2.7.} 注意…` 的处理一致。
