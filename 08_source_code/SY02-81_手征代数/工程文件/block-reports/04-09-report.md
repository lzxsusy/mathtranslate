# 块报告 · 04-09

## 一、页范围与规模

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-09.txt`（UTF-8，409 行）
- 输出：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\04-09.tex`（163 行，33 245 字节）
- 原书印刷页 **p.330–p.337**（PDF p.332–p.339），共 **8 页**
- 块首：节标题 `4.5. Rigidity and flat projective connections` → `\section{刚性与平坦射影联络}`（节标题不写 `\srcnum`）
- 块尾：4.5.7 (ii) 末句 “…(4.3.5.1) is compatible with the (twisted) $\mathcal{L}$-actions.”
- 编号段落 **7 个**：`4.5.1.`、`4.5.2.`、`4.5.3.`、`4.5.4.`、`4.5.5.`、`4.5.6.`、`4.5.7.`
- 页标记 **8 个**（p.330…p.337）
- 带号公式 **1 个**：(4.5.7.1)　$\mathcal{L}^\flat\xrightarrow{\sim}H^0R\pi_\cdot\mathcal{N}$
- 脚注 **14 条**（原书 51–64；脚注 60 跨 p.334/p.335，合并为一条）
- 中文字数（汉字计）：**4105**
- 编译：`test_0409.tex`（`\input{preamble}` + `\input{chapters/04-09}`），xelatex 2 遍，**6 页，0 error，0 Overfull**，3 条 Underfull（lines 93–94、139–140，长行断行的正常提示）

## 二、编号段落数与任务书的差异（须 Lead 留意）

任务书写“编号段落 **8** 个，首 `4.5.1.`，末 `4.5.7.`”，与源文实际的 **7** 个不符。原因是机械计数把**换行残片**也算成了编号段落：源文 p.335（4.5.5 证明后的 Remark）有一句

> The construction of the Lie algebroid $\tilde{\mathcal{L}}$ used only data (a)–(c) of
> 4.5.4.

其中 `4.5.4.` 恰在**行首**，正则 `^4\.5\.\d+\.` 便多计 1 个；若改用“节标题也算”的口径，则 `4.5.` 标题行同样会多计 1 个，两种口径都能得到 8。逐页核对实际编号段落：

`4.5.1.`(p.331)、`4.5.2.`(p.332)、`4.5.3.`(p.332)、`4.5.4.`(p.333)、`4.5.5.`(p.334)、`4.5.6.`(p.335)、`4.5.7.`(p.336)，无多无少。

本块按用户指令“编号必须与源文完全一致，不多不少”，写 **7 个 `\srcnum`**，未为凑数虚构第 8 个。（04-08 也出现同类“差一”，方向相反：任务书 9、实为 10，原因是 `4.4.1` 编号后无句点。）

## 三、编号段落清单

| 编号 | 页 | 内容一句话 |
|---|---|---|
| 4.5.1. | 331 | $DR(L)$ 与 $R\Gamma_{DR}(X,L)$ 的同伦李代数结构：经 $L\leftarrow L_{\mathcal{P}}\to L_{\mathcal{P}\mathcal{Q}}$ 与 $h(L_{\mathcal{P}})\to h(L_{\mathcal{P}\mathcal{Q}})$；$\Gamma(X,h(L_{\mathcal{P}\mathcal{Q}}))$ 经导子作用，与 BV 结构相容 |
| 4.5.2. | 332 | **刚性**：引理（$R\Gamma_{DR}(X,L)$ 在 $C^{ch}(X,A)$ 上的作用被典范同伦平凡化）与证明（用 $\Gamma(X,h(L_{\mathcal{P}\mathcal{Q}}))_\dagger$ 与 BV 结构） |
| 4.5.3. | 332–333 | **变体**：(i) 同伦平凡化的显式构造（$\mathcal{P}^+,\mathcal{I},\mathcal{I}^\pm,\tilde{\mathcal{P}},\tilde{\mathcal{P}}^+,\tilde{\mathcal{P}}^+_\ddagger$）；(ii) 含幺 $A$、$\bar\iota:L\to A^{Lie}/\omega^1A$、$\omega$-扩张 $L^\flat$、$L^\diamond_{\tilde{\mathcal{P}}^+_\ddagger\mathcal{Q}}$、按位似作用；注：$H^0_{DR}(X,L)$ 按特征作用 |
| 4.5.4. | 333–334 | **构造联络**：$Z$-族 $\pi:X\to Z$、$h_{/Z}(L)=L/(L\Theta_{X/Z})$、$\pi^\sharp\mathcal{L}$；数据包 (a)–(d) 与性质 (i)–(iii)；$\mathcal{K}_0=h_{/Z}(L)\times\Theta_{X/Z}$ |
| 4.5.5. | 334–335 | **命题**（同伦拟诱导 ⇒ 同伦左 $\mathcal{L}$-模结构）与证明 (i)(a)(b)(c)(ii)(iii)(iv)：$\mathcal{P}^0=\mathrm{Sym}^{>0}U(\pi^\dagger\mathcal{L})$、$\mathcal{K}_{\mathcal{Q}0}$、$\bar{\mathcal{K}}_\mathcal{Q}$、推出 $\tilde{\mathcal{L}}$；注 |
| 4.5.6. | 335–336 | **扭曲版本**：$(\bar d)$、$\bar\iota$、$L^\flat$、扭曲 $\mathcal{L}$-作用；命题（同伦 $\mathcal{O}_Z$-扩张 $\mathcal{L}^\flat$ 与左含幺同伦作用）、注、证明；注（$\bar{\mathcal{K}}^\diamond_\ddagger$、$\mathcal{N}_\mathcal{Q}$） |
| 4.5.7. | 336–337 | **注** (i) $H^{\neq0}\tilde{\mathcal{L}}^\flat=0$、$\bar{\mathcal{K}}=\mathcal{K}/\Theta_{X/Z}$、$\mathcal{N}=\mathrm{Cone}(h_{/Z}(L^\flat)\to\bar{\mathcal{K}})$、公式 (4.5.7.1) 及其证明；(ii) $\otimes A_\alpha$ 上的扭曲作用、Baer 和、$L=\prod L_\alpha$、$\pi^\sharp\mathcal{L}/\pi^\natural\mathcal{L}$ 的纤维积 |

## 四、新术语（术语表未收，建议 Lead 合并）

| english | 本块中译 | 备注 |
|---|---|---|
| rigidity | 刚性 | 节标题 |
| flat projective connection | 平坦射影联络 | 术语表已有 |
| package（input package） | 数据包 | 4.5.4 起反复出现 |
| Concocting a connection | 构造联络 | 4.5.4 小标题 |
| homothety / acts by homotheties | 位似 / 按位似作用 | 4.5.3 (ii) |
| trace morphism | 迹态射 | 4.5.7 (i) 证明 |
| Jouanolou map | Jouanolou 映射 | 人名保留 |
| Dolbeault algebra | Dolbeault 代数 | 保留 Dolbeault |
| semi-free | 半自由的 | 4.5.5 (i)(a) |
| homotopically quasi-induced | 同伦拟诱导 | — |
| homotopy unit algebra | 同伦单位代数 | 4.5.6 证明 |
| Baer sum | Baer 和 | 4.5.7 (ii) |
| $\omega$-extension | $\omega$-扩张 | 4.5.3 (ii) |
| twisted version | 扭曲版本 | 4.5.6 小标题 |
| character | 特征 | “乘以一个特征” |
| fibre product / push-out | 纤维积 / 推出 | — |
| central extension | 中心扩张 | — |
| contractible / acyclic | 可缩 / 无环 | 同前块 |
| horizontal vector fields | 水平向量场 | 引言 |
| Ran's space | Ran 空间 | 保留 |

## 五、存疑公式与记号决定

1. **$\mathcal{L}$ vs $L$**：4.5.4 起源文本层把李代数胚与 Lie$^*$ 代数都打成 `L`；按 p.334–p.339 页面图逐一核对，李代数胚一律排作花体 $\mathcal{L}$（以及 $\mathcal{K},\mathcal{P},\mathcal{Q},\mathcal{N}$），Lie$^*$ 代数排作斜体 $L$，本块严格照此区分（$\mathcal{L}$-作用、$\mathcal{L}^\flat$、$\tilde{\mathcal{L}}$ vs $L$、$L^\flat$、$\tilde{\mathcal{P}}^+_\ddagger\mathcal{Q}$ 等）。
2. **p.335，$\Theta_{X/Z}\subset\pi^\dagger\mathcal{L}_Z$**：放大图确认 $\mathcal{L}$ 带下标 $Z$，照录 `\pi^\dagger\mathcal{L}_Z`（该段后文只用 $\pi^\dagger\mathcal{L}$，未改）。
3. **p.336，“见 4.5.3 的 (II)”**：源文作大写罗马数字 (II)，疑为 (ii) 之误；按“编号与源文完全一致”照录。
4. **p.336 注**：“$\pi_\cdot\bar{\mathcal{K}}_\mathcal{Q}$ 是 $\tilde{\mathcal{L}}$ 被 $\pi_\cdot h_{/Z}(\omega_{\tilde{\mathcal{P}}\mathcal{Q}})[1]$ 的扩张”照录；与前文 $\tilde{\mathcal{L}}$ 由 $\pi_\cdot\bar{\mathcal{K}}_\mathcal{Q}$ 推出沿 $h_{/Z}(L_\mathcal{Q})\hookrightarrow h_{/Z}(L_{\tilde{\mathcal{P}}^+\mathcal{Q}})_\ddagger$ 的构造似有龃龉，未改，供复核。
5. **p.337，(ii)**：“$\mathcal{L}$ 的相应 $\mathcal{O}_X$-扩张”——源文作 $\mathcal{O}_X$（非 $\mathcal{O}_Z$），照录。
6. **p.334，(i)(c)**：$\mathcal{P}^0:=\mathrm{Sym}^{>0}U(\pi^\dagger\mathcal{L})$ 的上标 $>0$ 照录；$\mathcal{P}^{-1}:=\mathrm{Ker}\,\epsilon_{\mathcal{P}}$、$a\neq0,-1$ 时 $\mathcal{P}^a=0$ 照录。
7. **脚注 60（跨页）**：p.334 末起，续文在 p.335 顶（“…isomorphic to $\mathrm{Sym}\,V$ … $\mathrm{Sym}(U(\pi^\dagger\mathcal{L})\otimes V)$”），已合并为一条 `\footnote`，置于 4.5.5 (i)(b) 末，编号只出现一次。
8. **4.5.4 (d)** 作 $\iota:L\to A^{Lie}$；**4.5.6 $(\bar d)$** 作 $\bar\iota:L\to A^{Lie}/\omega^1A$（页面图上标明确为 $A^{Lie}$）。
9. **$L^\flat$ 与 $\mathcal{L}^\flat$**：前者是 $X$ 上的 Lie$^*$ 代数 $\omega$-扩张，后者是 $\mathcal{O}_Z$-代数胚扩张，源文排印几乎相同，本块按上下文区分（4.5.6 命题、注）。
10. **p.333 脚注 53**：“$L_\mathcal{Q}$-作用不能直接实现为 4.5.2 中所用 $L_{\mathcal{P}\mathcal{Q}}$-作用的一部分”照译，未作解释性增补。

## 六、与源文不一致处

- 无省略、无合并、无概括；无编号的 Lemma./Proposition./Remark./Proof. 全部译出并保留引用编号。
- 14 条脚注（51–64）全部译出，用 `\footnote`，编号由 LaTeX 自动（独立编译时为 1–14）。
- 页眉（running head “4.5. RIGIDITY AND FLAT PROJECTIVE CONNECTIONS”/“4. GLOBAL THEORY: CHIRAL HOMOLOGY”）与页码未抄入正文。
- 页界落在句中时，页标记以注释行插在句中（`%` 不产生空格，不影响中文连排）：p.330/331（“Virasoro / 向量产生”）、p.333/334（“稍更一般的 / 情形”）、p.336/337（“中心 / 扩张”）三处。
- p.330 的节标题按任务书标准中译写成 `\section{刚性与平坦射影联络}`；正文中 “4.5.x” 引用原样保留。
- 块尾严格止于 4.5.7 (ii) 末句；p.337 该句之后还有 4.5.8、4.5.9 与一条引理（页面图 p.339 可见），属下一块，未译。
- 4.5.5 与 4.5.7 的“命题./注.”改为与 `\srcnum` 同行的 `\textbf{...}`（`\bdhead` 自带 `\par` 会另起一行，破坏“4.5.5. 命题.”同行的版式）。

## 七、自检结果

- `grep -c '\srcnum'` = **7** ✓（与源文实际编号段落数一致；任务书作 8，差异见第二节）
- `grep -c '% \[p\.'` = **8** ✓（p.330–p.337）
- `grep -c '\tag{'` = **1** ✓（(4.5.7.1)）
- 花括号 `{`/`}` = **1151/1151** ✓；`\begin{...}`/`\end{...}` 各 1 个（唯一 `equation*`）✓；`$` 成对 ✓
- 无 `\documentclass`/`\usepackage`/`\newcommand`/`\label`/`\ref`/`\cite`/Markdown 围栏 ✓
- 全文无反斜杠双写（最长连续反斜杠数为 1）✓
- `xelatex test_0409.tex`：**6 页，0 error，0 Overfull**，3 条 Underfull（lines 93–94、139–140）✓
- 视觉抽查（`latex_look` 渲染 p.4/p.5/p.6）：`\srcnum` 与 `\textbf{命题./注.}` 同行、编号公式 (4.5.7.1) 居中且编号右对齐、嵌套上标 $L_{\tilde{\mathcal{P}}^+_\ddagger\mathcal{Q}}$、$\mathcal{K}_{\mathcal{Q}0}$、$\bar{\mathcal{K}}_\mathcal{Q}$ 均无重叠 ✓
- 通读检查：无整句英文残留（保留 de Rham、Dolbeault、Jouanolou、BV、Baer、Ran、Gauss-Manin、Kac-Moody、Sugawara、Knizhnik-Zamolodchikov、Virasoro、Bun$_G$、[FBZ] 等固定不译词与人名/文献标签）
