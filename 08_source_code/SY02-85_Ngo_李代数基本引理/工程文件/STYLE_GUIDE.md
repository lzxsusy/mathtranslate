# STYLE_GUIDE —— SY02-85《Le lemme fondamental pour les algèbres de Lie》

> 配套 `BRIEF.md` 与 `work/glossary.tsv`。凡本文件与仓库总纲冲突，以「数学正确性 > 术语一致 > 文风」为序，并在 `work/reports/` 记录理由。

---

## 0. 不要自作主张

1. **不补证明、不补条件、不猜公式**。原文跳步只在译注里指明缺口，不代作者补论证。
2. **不改编号**。定理 1.11.1 就是 1.11.1，不写成 1.11.1′；公式 (1.13.2) 不合并、不重排。
3. **不升格定理词**。*lemme*→引理，*proposition*→命题，*corollaire*→推论，*théorème*→定理；7.1.18 原文是 *Corollaire*，译「推论 7.1.18」，即使 7.6.3/8.8.6 称它为 *théorème du support*。
4. **不美化原文**。Ngô 的长句、第一人称复数 *nous*、*cf.* 交叉引用都保留；只做中文语序调整。
5. **不译专名**：人名（Ngô Bảo Châu、Waldspurger、Laumon、Kazhdan、Lusztig、Goresky、Kottwitz、MacPherson、Donagi、Gaitsgory、Hitchin、Kostant、Chevalley、Tate、Nakayama、Shelstad、Langlands、Labesse、Rogawski、Hales、Schröder、Weissauer、Whitehouse、Clozel、Kazhdan）一律原文。

---

## 1. 文件与流程

| 文件 | 用途 |
|---|---|
| `工程文件/chNN.tex` | 译稿正文（每块一个文件；只写正文，不写导言区） |
| `工程文件/主文件.tex` | 汇总（`\input{chNN}`），导言区与宏在此 |
| `work/pages/pNNN.txt` | 逐页文本层，只作定位；公式不可信 |
| `work/contracts/chNN.md` | 施工合同（本块必须译出的编号、术语行号、陷阱） |
| `work/reports/chNN.md` | 交付报告（译注数、公式核对页、遗留疑点、衔接句） |
| `work/glossary.tsv` | 术语唯一权威；新增/改动词条须在同一次提交说明 |
| `work/疑点清单.tsv` | 疑点台账；状态只用「已解 / 待核」，未解必须清零才可交付 |

流程：读契约 → 整块读原文（公式回图像）→ 定术语 → 写正文 → 写 report → 回填契约。每块独立可编译（用 `standalone` 或临时导言），不靠「等全书写完再排」。

---

## 2. 语言与标点

- **语体**：学术书面语，克制、不口语化；允许「我们」承接 *nous*，但不滥用（一句内至多一次）。
- **句长**：以 60–70 汉字为目标；法文多重关系从句拆成 2–3 句时，逻辑连接词必须显式译出（*donc*→因此，*or*→而，*si bien que*→从而，*quitte à*→必要时可，*autrement dit*→换言之，*cf.*→参见）。
- **标点**：中文全角「，。；：？！（）」；数学模式内半角；范围用「–」（en dash），不用「-」；并列用「、」，不用「，」。
- **引号**：中文引号「」用于术语与引文；法文引号 « » 仅在直接引用原文句子时保留。
- **西文与数字**：中西文之间加空格（「G 的」「197 页」）；数学符号前后按 LaTeX 习惯，不手动加空格。
- **斜体**：原文用斜体强调的词（*a priori*、*cf.*、*quitte à*）译文中不保留斜体，改由语义承担；书名/刊名保留斜体。
- **否定与条件**：「il n'est pas exclu que」译「不排除」；「sous réserve que」译「在……的前提下」；假设句的「若/设/假定」三级要分清（*si* / *soit* / *supposons*）。

---

## 3. 宏

统一在导言区定义，正文只用宏，不写裸符号：

```latex
\newcommand{\g}{\mathfrak g}          % 李代数
\newcommand{\cc}{\mathfrak c}         % c = t/W
\newcommand{\A}{\mathcal A}           % Hitchin 底空间
\newcommand{\Ah}{\A^{\heartsuit}}     % A^♥（U+2665）
\newcommand{\Ad}{\A^{\diamondsuit}}   % A^♦（U+2666）
\newcommand{\Aani}{\A^{\mathrm{ani}}}
\newcommand{\At}{\widetilde{\A}}      % Ã
\newcommand{\Atani}{\widetilde{\A}^{\mathrm{ani}}}
\newcommand{\AtH}{\widetilde{\A}_H}
\newcommand{\Atbad}{\widetilde{\A}^{\mathrm{bad}}_H}
\newcommand{\cH}{\mathfrak c_H}
\newcommand{\D}{\mathbb D}            % 判别式除子记号按原文
\newcommand{\Ql}{\mathbb Q_\ell}
\newcommand{\Frob}{\mathrm{Frob}}
\newcommand{\Gr}{G_v}                 % 仿射 Grassmann 形：从原文 G_v
\newcommand{\Mv}{M_v(a)}
\newcommand{\Pv}{P_v(J_a)}
```

- 原文用 `\mathfrak` 的 g、c、t 保持；不要改成 `\mathcal`。
- 文本层丢失的 ♥/♦/♭/Ã 一律用宏补，不手打 Unicode（除术语表与笔记）。
- 新宏先在 `% NEEDMACRO: \foo` 注释里声明，再统一加入导言区。

---

## 4. 定理环境

```latex
\begin{thm}[1.11.1] … \end{thm}
\begin{prop}[7.1.18] … \end{prop}
\begin{lem}[7.1.9] … \end{lem}
\begin{cor}[7.1.14] … \end{cor}
\begin{defn}[1.7.1] … \end{defn}
\begin{rem} … \end{rem}          % 原文的 Remarque
\begin{proof} … \end{proof}      % 原文的 Démonstration
```

- 方括号里只写编号，不写页码；编号与原文逐字一致（含 1.12.5 这类四位编号）。
- 原文「Théorème 1」「Théorème 2」（引言，无章节号）写作 `\begin{thm}[1]`、`\begin{thm}[2]`，不改成 1.0.1。
- 证明结束用 `\qed`；原文用 □ 的地方保留。
- 交换图（6.3.8 等）用 `tikz-cd` 重画，重画后必须与页面图像逐箭头核对，并在 report 注明「已核对 p119」。

---

## 5. 公式

- **编号**：`\tag{1.13.2}` 手写，与原文一致；多行公式按原文对齐方式（`align`），不擅自合并。
- **上下标**：逐符号核。重点：`T^{\pi^\bullet_{\rho,a}(\Gamma_v)}`、`K^n_\kappa`、`[2r^G_H(D)](r^G_H(D))`、`q^{r^G_{H,v}(a_H)}`、`\xi_*\mathcal O_{Y_a^\flat}/\mathcal O_{Y_a}`。
- **文本层不可信**：所有公式回 PDF 页面图像核对（150 dpi 起，复杂上下标用 300 dpi）；核对页记入 report。
- **不改写**：原文写 `\dim(T_{\Ql}(A_s))=2\dim(A_s)` 就照写，不「顺手」改成上同调记号。
- **单位与函数**：`\operatorname{deg}`、`\operatorname{codim}`、`\operatorname{Inv}` 等用 `\operatorname`，不斜体。

---

## 6. 译注

四类，统一环境 `yizhu`，每条标注类型与来源等级：

```latex
\begin{yizhu}[Tutor]
… 解释性补充（概念背景、为什么这样构造）…
\end{yizhu}
\begin{yizhu}[原文疑误]
… 原文 p121 «quatres» 应为 «quatre»；按正确拼写排。…
\end{yizhu}
\begin{yizhu}[存疑]
… 此处「deg(D) 相对 δ 很大」原文未量化；核验路径：p101 证明段。…
\end{yizhu}
\begin{yizhu}[背景]
… cameral 覆盖的定义见 [19]；级别 B。…
\end{yizhu}
```

- **配额**：每千字 ≤3 条；超配额时优先删「背景」，保留「原文疑误」与「存疑」。
- **来源等级**：A = 原著/经典教材（如 [16] Deligne、[26] GKM）；B = nLab/Stacks Project/ProofWiki（单用标「待核」）；I = 本库既有译注（注明工程编号）。
- **无来源**：写「译者按（上下文推断，无外部依据）」，不得伪装成有据。
- **不复述原文**：译注只补原文没有的信息，或指出原文的问题。

---

## 7. 与底本对读

1. 每块开译前，用 `work/pages/pNNN.txt` 通读，标出所有公式与特殊符号的位置。
2. 对每个公式：打开 PDF 对应页（`pdftoppm -f N -l N -r 150` 或 `convert_file` 转 PNG），逐符号比对；复杂处 300 dpi。
3. 文本层与图像冲突时，**以图像为准**，并在 report 记「pNNN 文本层误，已按图像」。
4. 每块至少抽 3 处「文本层看似正常但可能错」的公式复核（上下标嵌套、♥/♦、♭、Ã）。

---

## 8. 环境

- 引擎：`xelatex` 或 `lualatex` + `ctex`（中文）；数学包 `amsmath, amssymb, mathtools, tikz-cd`。
- 字体：中文思源宋体/方正书宋（按仓库既有模板）；西文 Computer Modern 或 Latin Modern。
- 编译：每块可独立编译；全书 `latexmk -xelatex`。交叉引用用 `\label`/`\ref`，编号仍以原文为准（`\tag` 优先）。
- 不引入新宏包除非必要；需要时在 report 说明。

---

## 9. 本工程特殊约定

### 9.1 术语三层（法 → 英 → 中）

术语表 `work/glossary.tsv` 六列：`french / english / chinese / status / first_page / note`。status：

| 码 | 含义 | 处理 |
|---|---|---|
| **A** | 本项目采用（自定或核定） | 直接用，不再讨论 |
| **I** | 沿用库内既有译名（TERMS.tsv / SY02-37 / SY02-22 / SY01-07） | 直接用，note 里写来源 |
| **B** | 保留原文或双语 | 首次「中文（原文）」，之后原文 |
| **D** | 暂定，待全书统一 | 可用，但交付前必须复核；D 不是「未解决」 |

优先复用：`champ`→叠、`perverse sheaf`→反常层、`cameral`→cameral（保留）、`gerbe`→gerbe（保留）、`affine Grassmannian`→仿射 Grassmann 形、`Hitchin fibration`→Hitchin 纤维化、`Langlands dual group`→Langlands 对偶群、`torsor`→主丛、`root datum`→根数据、`pinning`→钉住、`quasi-split`→拟分裂、`Levi/Borel`→Levi/Borel 子群。

本工程新增（A/D）：`strate`→层片、`stratification`→分层、`amplitude`→幅度、`cap-produit`→帽积、`déploiement`→分裂化、`groupe apparié`→配对群、`valuation radicielle`→根赋值、`revêtement radiciel`→根覆盖、`co-faisceau`→余层、`torsion extérieure`→外扭转、`faisceau pervers géométriquement simple`→几何单反常层。

### 9.2 两个 κ

- §1.7–1.8 的 κ：内窥特征标（Ĝ 的半单元素 / 有限群特征标），出现在 `O^\kappa_a`、`\langle \mathrm{inv}(\gamma_0,\gamma),\kappa\rangle`。
- §6.2 起的 κ：π₀(P) 的特征标（取值 $\overline{\mathbb Q}_\ell^\times$），出现在 `K_\kappa`、`\At_\kappa`。
- 首次出现（1.7.1 与 6.2.1）各加一条译注，说明「与另一处的 κ 同名不同物」。

### 9.3 ♥ / ♦ / Ã / ♭

- `A^♥`（U+2665）与 `A^♦`（U+2666）是 Ngô 的两个开集：♥ 与 cameral 覆盖良好性相关（4.5），♦ 使 M 本质上是概形（4.6）。
- 首次出现加译注：「Ngô 记号；♥ 读作 cœur，♦ 读作 carreau，分别记两个特殊开集，无几何含义。」
- `Ã` 是 A 的 étale 开集（5.5），不是覆盖空间；`Y_a^♭` 的 ♭ 是正规化，不是 flat。
- 文本层常丢这些符号；排版时用宏，不用裸 Unicode。

### 9.4 ǫ_v / ε_v̄

原文混用（p26 起 ǫ_v，p53/p100/p101 作 ε_v̄）。本工程**统一 ǫ_v**（`\epsilon_v` 加 `\var` 风格按模板），首次出现加译注：「原文 ǫ_v 与 ε_v̄ 混用，指同一一致化子。」疑点清单第 100 页条已登记。

### 9.5 分层与层

- `faisceau`→层；`stratification`→分层；`strate`→层片。三者不混。
- `support`：层的支集→支集；7.1 的「支撑定理」用「支撑」；`Théorème du support` 固定译「支撑定理」。

### 9.6 原文笔误

已登记 17 处（p7 fibreation、p23 positifve、p31 «dont on en déduira»、p60 «un un»、p60 «que qu'il»、p111 faicseaux、p121 quatres、p125/p128 perfers、p149 changment、p149 hypoth‘èses/est/vérifiées、p149 agèbre、p150 Supponsons、p152 rne、p154 Waldspuger、p155 techiniques、p155 lla/stabilsation、p186 simplifications）。

处理：**按正确拼写排，不设译注**，只在 `work/reports/chNN.md` 与 `work/疑点清单.tsv` 登记。例外：7.1.9 的 S/Z 与 p186 的 simplifications/semi-simplifications 影响数学，须加「原文疑误」或「存疑」译注。

### 9.7 脚注与参考文献

- 原文脚注极少；有则译，编号用 `\footnote`，内容照译，不补充。
- 参考文献：标题「Références」译「参考文献」；条目原样保留（作者、刊名、卷、页、arXiv 号），法文标题不译。
- 正文引用 `[16]`、`[55]` 原样保留方括号与编号，不改上标格式。

### 9.8 交叉引用

- 原文 `cf. 7.1.13`、`voir 4.9`：译「参见 7.1.13」「见 4.9」。
- 不把「§」加到原文没有的地方；原文有 `§` 才译「§」。
- 前向引用（引言引 6.4.3）保留编号，不写「后文将证明」之类改写。

### 9.9 人名与机构

不译；`Ngô Bảo Châu` 保留声调符号；`IAS`、`Université Paris-Sud` 保留原文。

### 9.10 交付前必查

1. 本块所有编号在译稿中出现且未改。
2. 本块首现术语与 glossary 行号一致。
3. 译注 ≤3 条/千字，且每条有类型与来源。
4. 公式核对页已记入 report。
5. 与前后块衔接句已读。
6. `work/疑点清单.tsv` 中「未解」为 0。
