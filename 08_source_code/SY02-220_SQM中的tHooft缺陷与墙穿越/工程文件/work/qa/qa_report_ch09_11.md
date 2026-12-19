# SY02-220 独立质检报告（ch09–ch11 全量复核与人工精查）

- 审校对象：译文 `源码/chunks/ch09.tex`、`ch10.tex`、`ch11.tex`，对照原文 `工程文件/work/excerpts/ch09.tex`–`ch11.tex`（附录 B 前半/后半、附录 C/D/E）。
- 审校方式：只读核对，独立编写临时脚本（位于系统临时目录，未进入仓库）做去注释后的全量字符串比对；逐段人工对读。未运行 git、xelatex，未修改任何译文或其他工程文件，只新建本报告。
- 口径：与 `工程文件/work/qa/qa_report.md` 一致。`%` 注释内英文、数学环境内 `{\rm ...}` 标签、纯人名/专名/缩写与首现英文括注不计漏译；只列真实可证问题。

## 0. 结论速览

- **严重问题 0 项，一般问题 0 项，建议 0 项。** 三块未发现可证的漏译、误译反义、英文整句/连接词残留、术语不一致，也未发现公式、环境名或注释被改动。最严重项：**无**。
- 全量自动复核：三块共 **95 个显示公式**（底本/译文 95/95）、**194 个行内数学段**（194/194）、`\label` 10、`\ref` 3、`\eqref` 10、`\cite` 0、环境 `\begin`/`\end` 各 111 个、注释行 147 条，全部与底本一致，问题计数 0。
- 人工精查：ch09 抽查 14 式、5 段；ch10 抽查 14 式、7 段；ch11 抽查 13 式、6 段散文（该块几乎全为公式，散文均较短，已取篇幅最长的完整段落逐句核对）。合计 41 式、18 段。
- `\rmk` 宏：`源码/main.tex` 第 410 行已改为显示粗体「注记」；活动调用后的中文注记正文不在宏参数内，会正常排出，不会被吞。详见第 5 节。

## 1. 全量自动复核（独立脚本，机器逐项，不计入人工抽样数）

| 块 | 显示公式（底本/译文） | 其中 `\be..\ee` / `align` | 行内数学段（底本/译文） | label | ref | eqref | cite | 环境 `\begin` / `\end`（个） | 注释行（条） | 结果 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| ch09 | 40 / 40 | 15 / 25 | 115 / 115 | 4 | 2 | 4 | 0 | 57 / 57 | 41 | 全一致 |
| ch10 | 39 / 39 | 23 / 16 | 57 / 57 | 3 | 1 | 6 | 0 | 40 / 40 | 14 | 全一致 |
| ch11 | 16 / 16 | 12 / 4 | 22 / 22 | 3 | 0 | 0 | 0 | 14 / 14 | 92 | 全一致 |
| **合计** | **95 / 95** | **50 / 45** | **194 / 194** | **10** | **3** | **10** | **0** | **111 / 111** | **147** | **0 问题** |

说明：

- 去注释：逐个 `%` 看其前连续反斜杠数，偶数个才起注释（`\%`、`\\\%` 为字面百分号；`\\%` 为换行后注释）；注释还原为空格以保留行号。显示公式取 `\be...\ee` 与 `align`（含内层 `split`/`cases`/`array`）整块，共 95 块，按出现顺序将空白归一化后逐字符比较：95/95 完全相同，连外层环境与边界标记也相同。
- 行内数学：先遮蔽显示公式，再按未转义 `$...$` 提取成对片段，无未配对项。空白归一化后按多重集合比较：ch09 115/115、ch10 57/57、ch11 22/22 完全一致，顺序也一致。**唯一顺序差异**：ch11 译文把「超共形 $\CN=2$ 箭图规范理论 with $G=...$」按中文语序写成「具有基本物质的 $G=...$ 超共形 $\CN=2$ 箭图规范理论」，仅两个行内段次序对调（原第 15/16 段），多重集合仍完全相同，不是数学改动。
- `label/ref/eqref/cite`：按命令种类分别比较键序列，全部相同；`\cite` 在本三块未出现。`\label` 键 ch09 4、ch10 3、ch11 3（含 `app:B`、`HFermiNf`、`HFermiN2star`、`AuxL21`、`sec:BGS`、`app:mixed`、`app:C`、`eq:2`、`app:E` 等），`\eqref` 无悬空键差异。
- 环境名：提取全部 `\begin{...}`/`\end{...}` 的 begin/end 名序列，三块逐项完全相同（ch09：center 2、tikzpicture 2、tabular 1、align 25、split 25、cases 2；ch10：array 6、cases 2、align 16、split 16；ch11：split 5、cases 1、center 2、tikzpicture 2、align 4；数字为 `\begin` 次数）。begin 与 end 各 111 个，配对与嵌套一致。
- 注释：按行提取首个未转义 `%` 至行尾的全部注释文本，逐条比较：ch09 41/41、ch10 14/14、ch11 92/92 完全相同，且每条注释的源行号与译行号也逐条相同。ch11 中大量被注释掉的备选公式行、ch10 第 296 行的英文注释段均原样保留；它们不参与排版，不是英文残留。
- 附：三块内容行号（正文行）与底本一致（ch09 1–431、ch10 1–297、ch11 1–246）；仅 ch10 文末空行数少 1，不影响内容。

### 1.1 散文层英文残留扫描（辅助人工，不是公式比对）

遮蔽显示公式、行内数学、`tikzpicture` 绘图代码与 `tabular` 排版代码并去除 LaTeX 命令后，对译文剩余可见文本抽取全部拉丁字母词，逐个人工分类：

- ch09 仅见：SQM、SYM、BPS、Fermi、Gauss，以及第 9 行首现括注内的 `monopole bubbling`、`vector multiplet`、`fundamental hypermultiplet`。无其他英文词、连接词或整句。
- ch10 仅见：Born-Oppenheimer、Clifford、Dirac、Hermitian、Weyl、Witten、Yukawa、SQM、BPS，以及表示 D 项/F 项方程的字母 D、F。无其他英文词、连接词或整句。
- ch11 仅见：Jeffrey-Kirwan、Weyl、SQM、SCFT，以及第 144 行首现括注 `bubbling sector` 内的 bubbling、sector。无其他英文词、连接词或整句。
- 三块可见散文均未见 `and / or / the / of / where / which / that / is / are / for / with / we / now / where / so / or` 等虚词或整句残留（以上词表只出现在上述豁免项、数学环境或注释中）。

## 2. 逐块人工精查

> 每块列出人工逐项看过的公式（原行→译行；三块抽查行的源行号与译行号均相同，故合并记为同一行或同一行段）与散文段对照。自动全量复核已另行覆盖其余公式。

### ch09（人工精查公式 14 项、长段落 5 段）

**公式抽查（14）**

| # | 原行→译行 | 核对的式／记号 | 结论 |
|---:|---|---|---|
| 1 | 48–50→48–50 | `L=L_{univ}+L_{theory}` | 一致 |
| 2 | 52–54→52–54 | `L_{univ}=L_{vec}+L_{hyp}+L_{bf}+L_{FI}` | 一致 |
| 3 | 115–137→115–137 | `L_{vec}+L_{FI}`、`e^2L_{hyp}`、`e^2L_{bf}` 整组：`1/(2e^2)`、`2i\bar\lambda_{i,2}(\partial_t-4i\epsilon)\lambda_i^2`、`-2e^2\xi_iM_{i,3}`、各 `+i/\sqrt2` Yukawa 项、双基本项中 `\tilde\upsi` 与 `\upsi` 的混合 | 一致（符号、系数、指标均未动） |
| 4 | 139–141→139–141 | `(D_{t,ij}\pm i\sigma_{ij})=\partial_t+2i(v_{i,t}-v_{j,t})\pm i(\sigma_i-\sigma_j)`，`\lambda^A_{ij}=\lambda^A_i-\lambda^A_j` | 一致 |
| 5 | 145–147→145–147 | `L_{theory}=L_{Fermi}+L_{adj\,hyp}` | 一致 |
| 6 | 149–153→149–153 | `e^2L_{Fermi}`、`L_{adj\,hyp}`：`({\rm m}+\epsilon)` 与 `({\rm m}-\epsilon)^2`、`-{\rm m}/2` 反对易项 | 一致 |
| 7 | 164–166→164–166 | `\{\bar\psi_i,\psi_j\}=\delta_{ij}`，`\{\bar\eta_i,\eta_j\}=\delta_{ij}` | 一致 |
| 8 | 172–180→172–180 | `H_{vm}`、`H_{matter}`：`e_1^2,e_2^2,e_3^2`、`-4\epsilon\sum_i\bar\lambda_{i,2}\lambda_i^2`、频率平方项、`(\sigma_3+a+\epsilon)` 的符号、`+H_{Fermi}` | 一致 |
| 9 | 182–186→182–186 | `\omega_1,\tilde\omega_1,\omega_2,\tilde\omega_2`、`\underline\omega_1,\tilde{\underline{\omega}}_1,\underline\omega_2,\tilde{\underline{\omega}}_2` 的定义式（含 `{\rm for}~ a,\epsilon>0`） | 一致（`\tilde\omega_{i+2}` 后缺等号系底本如此，照录） |
| 10 | 188–190→188–190 | `H_{Fermi}=\frac12\sum_{j=1}^{{\rm N}_f}(\sigma_2-2{\rm m}_f)[\bar\eta_j,\eta_j]`（`HFermiNf`） | 一致 |
| 11 | 192–195→192–195 | `H_{Fermi}=(\sigma_1-a+m))[\bar\eta_1,\eta_1]-(\sigma_1-a-m))[\bar{\tilde{\eta}}_1,\tilde\eta_1]+\cdots`（`HFermiN2star`；双右括号底本已有） | 一致 |
| 12 | 197–199→197–199 | `H_{adj\,hyp}=\sum_{i=1}^3[e^2\vert\pi_{i+2}\vert^2+e^2\vert\tilde\pi_{i+2}\vert^2+\omega_{i+2}^2/e^2\vert\rho_i\vert^2+\tilde\omega_{i+2}^2/e^2\vert\tilde\rho_i\vert^2+{\rm m}/2\sum_I[\bar\chi_{i,I},\chi_{i,I}]]` | 一致 |
| 13 | 214–221→214–221 | 振子 `a_i,\bar a_i,\tilde a_i,\bar{\tilde a}_i`、`\underline a_i,\bar{\underline a}_i,\tilde{\underline a}_i,\bar{\tilde{\underline a}}_i`：`1/(\sqrt2 e)`、`i e^2\bar\pi_i/\omega_i`、`\bar{\tilde{\pi}}_i` 与分母 `\omega_i`、`\tilde{\underline{\omega}}_i` 等 | 一致（含底本 `\tilde{\underline{\omega}}_i` 分子/分母写法） |
| 14 | 241–248→241–248 | `Q_{\rm Gauge}^{(1,2,3)}`：各产生/湮灭算符的正负号与 `\tilde a`、`\underline a`、`\tilde{\underline a}` 的区分，费米子数项，`+Q_{theory}^{(i)}` | 一致 |

另通读核对：`H_I`（201–212）、`Q_{theory}^{(2,1,3)}`（250–257）、两套希尔伯特空间态基与真空定义（261–280）、量子数约束（282–284）、`Z=-aQ_\fa-\epsilon Q_\epsilon-{\rm m}F_{\rm m}-\sum_j{\rm m}_jF_j`（291–293）、`S_\pm` 区域与量子数（298–309）、`Q_A,Q_{{\rm vec},A},Q_{{\rm eff},A}` 与辅助场 `F_i,D_i`（325–341）、`Z=4\epsilon\sum_i\bar\lambda_{i,2}\lambda_i^2-6\epsilon-\sum_f{\rm m}_f[\bar\eta_f,\eta_f]`（351–353）、`H_{\rm eff}`（355–358）、`\langle D_i\rangle` 分段（366–371）、`i\langle p_{\sigma i}\rangle` 分段（384–391）、`S_+`/`S_-` 的有效超荷（393–429），均与底本逐字符一致。

**长段落对照（5）**

| 段 | 原行→译行 | 原文要点、译文摘录与核对 | 结论 |
|---:|---|---|---|
| 1 | 9→9 | 开篇设定：`N=(0,4) SQM`、规范群 `U(1)_1\times U(1)_2\times U(1)_3`、对应单极子冒泡项 `Z_{mono}(\cdots;2,1)`；场内容为三个向量多重态、两个基本超多重态、两个双基本超多重态、至多 4 个基本（短）Fermi 多重态、3 个取伴随值超多重态。译文「单极子冒泡（monopole bubbling）项」「三个 U(1) 向量多重态（vector multiplet）」「两个基本超多重态（fundamental hypermultiplet）」「两个双基本超多重态」「至多 4 个基本（短）Fermi 多重态」「3 个取伴随值的超多重态」 | 数量、名称、修饰关系正确；英文仅为首现括注，合规 |
| 2 | 51–55→51–55 | 普适项与理论项分解、`L_{univ}` 描述 4D SYM 场内容、`L_{theory}` 依赖物质内容；译文「其中 `L_{univ}` 是描述四维 SYM 场内容的普适项，而 `L_{theory}` 依赖于四维理论的物质内容」「引入与附录 `\ref{app:A}` 类似的记号后，该理论的场内容及其荷如下所示」。另核对第 57–113 行表头与行名：Universal→普适、Vector-→向量多重态、Fund. Hyper-→基本超多重态、Bifund. Hyper-→双基本超多重态、Fund. Fermi-→基本 Fermi 多重态、Twisted Chiral→扭曲手征、`N_f` Fund. Hyper-→`N_f` 基本超多重态 | 无漏译；表内散文标签已译，行名/列头数学与数字原样 |
| 3 | 324→324 | 与附录 A 步骤类似，通过积掉基本超多重态与 Fermi 多重态物质计算有效哈密顿量，并给出 SQM 超荷 `Q_A=Q_{{\rm matter},A}-Q_{{\rm vec},A}`。译文「与附录 `\ref{app:A}` 中的步骤类似，我们可以通过积掉基本超多重态与 Fermi 多重态物质来计算有效哈密顿量。在这个 SQM 中，超荷具有如下形式：」 | 无漏译；「Fermi 多重态」合冻结表 |
| 4 | 343→343 | `\langle F_i\rangle=\langle\bar F_i\rangle=0`；因 `\epsilon,a` 非零，超对称破缺至 `N=(0,2)`，保留超荷 `Q_{\rm eff\,1},\bar Q^1_{\rm eff}`。译文「同样，由于 `\epsilon,a` 非零，我们已将超对称破缺至 `N=(0,2)`，并保留了超荷 `Q_{\rm eff 1},\bar Q^1_{\rm eff}`」 | 破缺方向与保留超荷正确，未反义 |
| 5 | 350–353→350–353 | Gauss 定律施加 `Q_{\rm Gauge}^{(i)}=0`，只有味荷对中心荷有贡献；给出 `Z=4\epsilon\sum_i\bar\lambda_{i,2}\lambda_i^2-6\epsilon-\sum_{f=1}^4{\rm m}_f[\bar\eta_f,\eta_f]`。译文「由 Gauss 定律施加 `Q_{\rm Gauge}^{(i)}=0`（`\forall i`）这一约束可知，只有味荷对中心荷有贡献。由此得到中心荷：」 | 「只有味荷」限定正确；无漏译 |

**本块问题**：未发现严重、一般或建议项。术语使用见第 3 节。

---

### ch10（人工精查公式 14 项、长段落 7 段）

**公式抽查（14）**

| # | 原行→译行 | 核对的式／记号 | 结论 |
|---:|---|---|---|
| 1 | 9–11→9–11 | `\epsilon/\sigma_1,\epsilon/\sigma_3,\epsilon/\sigma_{21},\epsilon/\sigma_{32}<<1` | 一致 |
| 2 | 15–21→15–21 | Clifford 代数基 `(f_1,\dots,f_8)_\pm` 展开：`f_2\bar\lambda_{1,1}`、`f_4\bar\lambda_{1,1}\bar\lambda_{2,1}`、`f_7\bar\lambda_{2,1}\bar\lambda_{3,1}`、`f_8\bar\lambda_{1,1}\bar\lambda_{2,1}\bar\lambda_{3,1}` 各项及系数 | 一致 |
| 3 | 23–34→23–34 | `\CQ_1=Q_{\rm eff,1}+\bar Q_{\rm eff}^1` 的 8×8 矩阵：`-\CD_i+D_i` 与 `\CD_i+D_i` 的分布、零元位置第 4/8 行等 | 一致 |
| 4 | 40–42→40–42 | `\vert\psi\rangle=\prod_i\omega_i\tilde\omega_i\underline\omega_i\tilde{\underline{\omega}}_i\vert\chi\rangle` | 一致 |
| 5 | 44–55→44–55 | 化简后的 `\hat\CQ_1` 矩阵：`-\partial_i+D_i` 全部换成 `-\partial_i+D_i`/`\partial_i+D_i` 的对应位置，系数 1 | 一致 |
| 6 | 63–66→63–66 | `\vert\chi\rangle` 前置因子：`(\sigma_1-a+\epsilon)(\sigma_3+a+\epsilon)(\sigma_{21}-\epsilon)(\sigma_{32}+\epsilon)` 除以 `(\sigma_1-a-\epsilon)(\sigma_3+a-\epsilon)(\sigma_{21}+\epsilon)(\sigma_{32}-\epsilon)`，指数 `e^{-\xi_1\sigma_1-\xi_2\sigma_2-\xi_3\sigma_3}` | 一致（因式与指数符号均未动） |
| 7 | 68–79→68–79 | `\tilde\CQ_1` 的上三角 8×8 矩阵：`2D_3,2D_2,2D_1` 的非零位置及末行全零 | 一致 |
| 8 | 83–89→83–89 | `D_i=2\times` 分段：`1/\omega_1-1/\tilde\omega_1-1/\umega_1+1/\tilde\umega_1+\xi_1/2` 等三支，`\xi_i/2` 系数 | 一致 |
| 9 | 91–93→91–93 | `1/\omega_i-1/\tilde\omega_i\sim O(\epsilon/\sigma^2)\sim 0` | 一致 |
| 10 | 98–101→98–101 | `{\rm span}_{\IC}\{\vert v^{(+)}_1\rangle,\vert v^{(+)}_2\rangle,\vert v^{(+)}_3\rangle\}` 及向量 `(1,0,0,0,0,0,0,0)^{\rm tr}`、`(0,1,-1,0,0,0,0,0)^{\rm tr}`、`(0,1,0,0,-1,0,0,0)^{\rm tr}` | 一致（分量顺序与正负号未动） |
| 11 | 106–110→106–110 | `S_-` 中 `\vert\chi\rangle` 的前置因子上、下括号互换，指数改为 `e^{+\xi_1\sigma_1+\xi_2\sigma_2+\xi_3\sigma_3}` | 一致（与 `S_+` 的差别方向正确） |
| 12 | 112–123→112–123 | 负楔形的 `\hat\CQ_1` 矩阵：`2D_3,2D_2,2D_1` 位于次对角下方各位置、首行全零 | 一致 |
| 13 | 142–145→142–145 | `\vert\psi_1^{(+)}\rangle=(\sum_i\bar\lambda_{i,2})\vert v_1^{(+)}\rangle`、`\vert\psi_2^{(+)}\rangle=\vert v_2^{(+)}\rangle+\vert v_3^{(+)}\rangle`、`\vert\psi_1^{(-)}\rangle=\prod_i\bar\lambda_{i,2}\vert v_1^{(-)}\rangle`、`\bar\lambda_{1,2}\bar\lambda_{2,2}\vert v_2^{(-)}\rangle+\bar\lambda_{2,2}\bar\lambda_{3,2}\vert v_3^{(-)}\rangle` | 一致 |
| 14 | 147–149→147–149 | 超对称基态集合：`\psi_{1,2}^{(\pm)}` 与 `\tilde\psi_{1,2}^{(\pm)}` 的 `S_+` 与 `S_-` 并集，`\cup` 两侧顺序 | 一致 |

另通读核对：`\tilde\CQ_1` 负楔形近似 BPS 向量（126–133）、`\tilde\psi_i^{(\pm)}=\tilde P\vert\psi_i^{(\pm)}\rangle` 与 `\tilde P=\prod_{i,A}(\lambda^A_i+\bar\lambda_{A,i})`（151–153）、`\psi^{(\pm)}` 与 `\tilde\psi^{(\pm)}` 分支（156–161）、质量方程、F 项、D 项方程（168–184）、混合分支 `I_\pm`–`V_\pm`（189–203）、`I_{asymp}(\xi_i>0)=2\cosh(\sum_fm_f+6\epsilon_+)+2\cosh(\sum_fm_f+2\epsilon_+)` 与 `\xi_i<0` 支（211–219）、`\vert Z_{vec}\vert` 的 `e^{4\tau\rho^{(i)}\cdot\uu}` 与求和形式（245–248、258–261）、`\vert Z_{hyper;bf}\vert`（263–266）、`\vert Z_{hyper;f}\vert` 与 `\vert Z_{Fermi;f}\vert`（268–273）、`\vert Z_{int}\vert` 乘积式（275–280）、上界及化简式（282–292）、`O(\tau^{-3k^{(i)}})` 与测度 `\tau^{2k^{(i)}-1}`（296–297），均与底本逐字符一致。

**长段落对照（7）**

| 段 | 原行→译行 | 原文要点、译文摘录与核对 | 结论 |
|---:|---|---|---|
| 1 | 6→6 | 求解基态比上一节复杂：须权衡未知边界条件、Born-Oppenheimer 近似、解偏微分方程组。译文「遗憾的是，求解该系统的基态比上一节要复杂得多。我们必须同时权衡边界条件的选择（尚属未知）、Born-Oppenheimer 近似以及一组偏微分方程的求解。」 | 三个并列要素齐全；「尚属未知」修饰边界条件选择正确 |
| 2 | 8–12→8–12 | Born-Oppenheimer 中只在远离边界时物理清晰；工作极限 `\epsilon/\sigma_1,\epsilon/\sigma_3,\epsilon/\sigma_{21},\epsilon/\sigma_{32}<<1`；解到这些参数的一阶。译文「我们只有在远离边界时才能真正理解量子物理」「因此，我们将求解基态，精确到这些参数的一阶」 | 远离边界的限定、一阶近似的意图未反；无漏句 |
| 3 | 97→97 | `(1,0,0,0,0,0,0,0)` 是零本征向量、可归一化 SUSY 基态；将本征向量基按 `\xi_i` 因子重标度可见额外近似零本征向量；完整基态空间由所示 span 给出。译文「通过将本征向量基按 `\xi_i` 的因子重新标度，我们可以看到还存在额外的近似零本征向量，使得基态的完整空间由下式给出」 | 「零本征向量／近似零本征向量」「重标度」均准确；无漏译 |
| 4 | 166→166 | 该理论无混合分支态；原因是局部化原理：只有 `e^2\to0` 极限仍存活的有限能量态才贡献 Witten 指标；由势 `\eqref{massdefvac}` 须同时解质量方程等。译文「事实证明，该理论中不存在混合分支态。原因如下。局部化原理指出，只有那些在极限 `e^2\to0` 下仍然存活的有限能量态才对 Witten 指标有贡献。」 | 存在性否定正确；`localization principal`（原文拼写）按「局部化原理」译，`Witten index`→「Witten 指标」合表；无漏译 |
| 5 | 187–188→187–188 | `\xi_i>0` 或 `<0`（`\forall i`）；因双基本超多重态场反复出现，只有存在非零期望值的轻基本超多重态场时 D 项方程才有解。译文「由于双基本超多重态场的反复出现，这里只有当存在具有非零期望值的轻基本超多重态场时，D 项方程才有解。」 | 「只有……才……」必要条件与原文 only…when 一致；轻/非零期望值/双基本超多重态限定未丢；因果分句虽前置但语义完整 |
| 6 | 204→204 | 猜想：这些真空分支上不存在定域 BPS 态；脚注见第一作者即将完成的学位论文。译文「我们猜测，不存在局域在这些真空分支上的 BPS 态。」脚注「更多细节请参见第一作者即将完成的学位论文。」 | 猜想语气保留（未说成已证）；定域对象是真空分支上的 BPS 态，正确；脚注完整 |
| 7 | 296–297→296–297 | 单圈行列式在无穷远被超多重态场 Yukawa 项多项式压低至 `O(\prod_i\tau^{-3k^{(i)}})`；测度按 `\prod_i\tau^{2k^{(i)}-1}` 增长；乘积按 `O(\prod_i\tau^{-k^{(i)}-1})` 消失，积分收敛。译文「单圈行列式在无穷远处的行为将被超多重态场的 Yukawa 项以多项式方式压低至…… `O(\prod_i\tau^{-3k^{(i)}})`。因此，由于测度按 `\prod_i\tau^{2k^{(i)}-1}` 增长，被积函数与测度之积将按 `O(\prod_i\tau^{-k^{(i)}-1})` 消失，从而积分收敛。」 | 压低方向、三个指数、测度与乘积的因果关系全部正确；第 296 行 `%` 后的英文是底本注释，不参与排版（见第 4 节） |

**本块问题**：未发现严重、一般或建议项。术语使用见第 3 节。

---

### ch11（人工精查公式 13 项、散文段 6 段）

**公式抽查（13）**

| # | 原行→译行 | 核对的式／记号 | 结论 |
|---:|---|---|---|
| 1 | 7–10→7–10 | `F(a,b,\eta)=\int_{\IR+\I\eta}\frac{dD}{D}e^{-aD^2+ibD}`（指数负号、`dD/D`、积分回路） | 一致 |
| 2 | 14–16→14–16 | `a>0`、`b\in\IC`、`\eta\in\IR^*`（`\label{eq:2}` 保留） | 一致 |
| 3 | 20–22→20–22 | `F(a,b,\eta)=+\I\pi\,{\rm erf}(b/(2\sqrt a))-\pi\I\,{\rm sign}(\eta)`（首项正 `+`、次项负 `-`、`\sqrt a`） | 一致（正负号未反） |
| 4 | 33–35→33–35 | `{\rm erf}(x)=\frac{2}{\sqrt\pi}\int_0^xdy\,e^{-y^2}` | 一致 |
| 5 | 42–44→42–44 | `\frac{\partial F}{\partial b}=\I\sqrt{\frac{\pi}{a}}\exp[-\frac{b^2}{4a}]` | 一致 |
| 6 | 48–54→48–54 | `F(a,b,\eta)=\int_0^b\I\sqrt{\pi/a}\exp[-s^2/(4a)]ds+F(a,0,\eta)=F(a,0,\eta)+\I\pi\,{\rm erf}(b/(2\sqrt a))`；含第 51 行行内 `%\I\pi -` 注释分割与第 52 行续行 | 一致（注释分割处拼接正确，系数与符号一致） |
| 7 | 69–71→69–71 | `1/(D+\I\eta)\to P(1/D)-\I\pi\delta(D)`（`D` 实、主值；符号 `-`） | 一致 |
| 8 | 75–78→75–78 | `P\int\frac{dD}{D}e^{-D^2}:=\lim_{\epsilon\to0^+}[\int_{-\infty}^{-\epsilon}+\int_\epsilon^\infty]\frac{dD}{D}e^{-D^2}=0` | 一致（上下限、`\epsilon`、零值） |
| 9 | 82–84→82–84 | `H(\eta)=` 分段：`\eta>0` 取 `-\I\pi`，`\eta<0` 取 `+\I\pi` | 一致（两支符号与条件配对正确） |
| 10 | 169–178→169–178 | `Z_{mono}^{(Loc)}` 围道积分：`\sinh^2(2\epsilon_+)`、`JK(\xi_i,\xi_2)`、`d\varphi_1d\varphi_2/(2\pi i)^2`、分子 `\prod_{f=1}^2\sinh(\varphi_1-m_f)\sinh(\varphi_2-m_{f+2})`、分母双重 `\prod_i\prod_\pm`、第二分式分母 `4\sinh(\varphi_2-\varphi_1)\sinh(\varphi_1-\varphi_2+2\epsilon_+)` | 一致（含底本 `\xi_2` 下标与 `\fa_1,\fa_2` 写法） |
| 11 | 180–189→180–189 | 八个极点 I–VIII：四组 `\pm\fa_1-\epsilon_+,\pm\fa_2-\epsilon_+`、V/VI 的 `\pm\fa_1-\epsilon_+`、VII/VIII 的 `\pm\fa_2-3\epsilon_+` 与 `\pm\fa_2-\epsilon` | 一致（VIII 的 `\epsilon` 未带 `+`，VII/VIII 等底本原样照录） |
| 12 | 192–234→192–234 | 局部化结果整组：前四项主分式符号 `-、-、-、+`，各自分子 `\prod_{f=1}^2\sinh(\fa_1\pm m_f\pm\epsilon_+)\sinh(\fa_2\pm m_{f+2}\pm\epsilon_+)`、分母四个 `\sinh(2\fa_1)\sinh(2\fa_1\pm2\epsilon_+)\sinh(2\fa_2)\sinh(2\fa_2\pm2\epsilon_+)`、第三层分子六个双曲正弦之积；随后四项 `\sinh(m)`、`\sinh(m)`、`\sinh(m+4\epsilon_+)`、`\sinh(m+4\epsilon_+)` 的 `\sinh(2\fa_1\pm m)`、`\sinh(2\fa_2\pm m\pm4\epsilon_+)` 系数与正负号；行内大量 `%\sinh...` 备选被注释掉 | 一致（符号、系数、±、`\mp` 未动；注释内容未参与排版） |
| 13 | 240–245→240–245 | 味对称 Weyl 群生成元作用：`a_1:(m_1,m_2,m_3,m_4)\mapsto(m_2,m_1,m_3,m_4)`；`a_2` 交换后两个；`b_1:(-m_2,-m_1,m_3,m_4)`；`b_2:(m_1,m_2,-m_4,-m_3)` | 一致（置换与负号成对正确） |

另通读核对：`F(a,0,\eta)=H(\eta/\sqrt a)`（56–58）、`H` 的定义积分（60–62）、`P` 对称主值积分（75–78）、`H_-^*=H_+`（80）、`P`、`v`、`(P_i,v_i)=({\rm diag}(1,-1),{\rm diag}(0,0))`（145–147）、以及 `Z_{mono}^{(Loc)}` 的四组分母与六个分子因子逐项。全部一致。

**散文段对照（6；本块几乎全为公式，以下为篇幅最长的完整散文段）**

| 段 | 原行→译行 | 原文要点、译文摘录与核对 | 结论 |
|---:|---|---|---|
| 1 | 6→6 | 正文常用非标准积分恒等式，此处精确推导。译文「在正文中，我们经常使用一个非标准的积分恒等式，现在我们将精确地推导它。考虑积分」 | 无漏译；precision「精确地」保留 |
| 2 | 38–40→38–40 | 「Proof: `F(a,b,\eta)` is an entire function of `b`. Moreover, it satisfies the differential equation」。译文「证明：`F(a,b,\eta)` 是 `b` 的整函数。此外，它满足微分方程」 | 「整函数」正确；两处数学不变；无连接词残留 |
| 3 | 65–67→65–67 | 由围道积分论证 `H(\eta)` 仅依赖 `\eta` 符号；`H_+` 为 `\eta>0` 的值、`H_-` 为 `\eta<0` 的值；取 `\eta\to0^+` 极限并用下一式。译文「现在，由围道积分论证可知，`H(\eta)` 仅依赖于 `\eta` 的符号。令 `H_+` 为 `\eta>0` 时的取值，`H_-` 为 `\eta<0` 时的取值。我们可以取 `\eta\to0^+` 的极限并利用」 | 正负支与极限方向正确；无漏译 |
| 4 | 131→131 | 具有基本物质、`G=SU(2)_1\times SU(2)_2` 的超共形 `N=2` 箭图规范理论。译文「考虑具有基本物质的 `G=SU(2)_1\times SU(2)_2` 超共形 `N=2` 箭图规范理论：」 | 忠实；仅按中文语序调整两个行内数学段位置（多重集合仍相等，非改数学） |
| 5 | 190→190 | 用按 Jeffrey-Kirwan 留数规定定义的极点集，得到 `Z_{mono}^{(Loc)}((1,0)\oplus(1,0))` 的局部化计算。译文「利用按 Jeffrey-Kirwan 留数规定定义的这组极点，我们发现 `Z_{mono}^{(Loc)}((1,0)\oplus(1,0))` 的局部化计算由下式给出：」 | 「留数规定」与全书 JK 规定用语可通；局部化贡献→局部化，术语一致；无漏译 |
| 6 | 239→239 | 由这些极点留数得到的 `Z_{mono}((1,0)\oplus(1,0))` 局部化结果在味对称群 Weyl 群下并非不变；群由 `W=\langle a_1,a_2,b_1,b_2\rangle` 生成，对上一公式质量的作用如后。译文「可以检验，由与这些极点相关联的留数所得到的 `Z_{mono}((1,0)\oplus(1,0))` 的局部化结果，在味对称群的 Weyl 群作用下并非不变；该 Weyl 群由元素 `W=\langle a_1,a_2,b_1,b_2\rangle` 生成，而这些元素对上一个公式中的质量的作用为」 | `not invariant`→「并非不变」方向正确，未译反；否定、生成元、作用对象齐全；「局部化结果」正确 |

**本块问题**：未发现严重、一般或建议项。术语使用见第 3 节。

## 3. 冻结术语核对（ch09–ch11）

| 术语 | 底本出现情况 | 译文现状 | 结论 |
|---|---|---|---|
| wall crossing＝穿墙 | 三块底本均未出现（大小写不敏感计数 0） | 无对应译文，也无误译或英文残留 | 本范围不涉及 |
| Witten index＝Witten 指标 | ch10 L166「Witten index」、L206 标题「Witten Index」；其余两块 0 | ch10 L166「Witten 指标」、L206「对 Witten 指标的贡献」；「指标」均保留，无「Witten 索引」等 | 一致（2/2） |
| localization＝局部化 | ch10 术语 3 处：L166（localization principle）、L221（Localized…）、L225（localized path integral）；ch11 3 处：L168、L190、L239；ch09 0 | ch10 L166「局部化原理」、L221「局部化路径积分」、L225「局部化路径积分」；ch11 L168「局部化贡献」、L190「局部化计算」、L239「局部化结果」；均用「局部化」 | 一致（技术术语 6/6）；另 ch10 L204 `localized on branches` 是「定域在分支上」，译「局域在……真空分支上」正确，不属 localization 技术术语 |
| Fermi multiplet＝Fermi 多重态 | ch09 散文 L9「Fermi-multiplets」「(short)」、L93/L108 表格「Fund. Fermi-」、L324「Fermi-multiplet matter」；ch10/11 散文无此术语 | ch09 统一「Fermi 多重态」：L9「基本（短）Fermi 多重态」、L93/L108「基本 Fermi 多重态」、L324「Fermi 多重态物质」；「费米多重态」计数 0；未写成「费米子多重态」 | 一致；人名保留拉丁合口径 |
| world-volume＝世界体 | 三块底本均未出现（world-volume/worldsheet 计数 0） | 无对应译文，无「世界体积/世界面」残留 | 本范围不涉及 |
| simply laced＝单链 | 三块底本均未出现（计数 0） | 无对应译文，无「单边」残留 | 本范围不涉及 |
| 't Hooft | 三块底本均未出现（Hooft 计数 0） | 无对应译文 | 本范围不涉及 |

其他术语核对：`Coulomb branch`→「库仑分支」（ch09 L9、ch10 L155、L208 等）；`monopole bubbling`→「单极子冒泡」/「冒泡」；`quiver`→「箭图」；`fundamental hypermultiplet`→「基本超多重态」；`bifundamental hypermultiplet`→「双基本超多重态」（表头亦用「双基本」）；`adjoint valued hypermultiplets`→「取伴随值的超多重态」；`vector multiplet`→「向量多重态」；`superconformal`→「超共形」；`Hermitian` 保留拉丁（与既有 QA 对 ch08 标题的约定一致）；`Born-Oppenheimer`、`Clifford`、`Dirac`、`Gauss`、`Weyl`、`Yukawa`、`Jeffrey-Kirwan`、`BPS`、`SQM`、`SYM`、`SCFT` 均为人名/缩写原样保留。未发现同一术语前后不一致或误译反义。

## 4. 按口径不计的边界项与底本既有现象（均非译文问题）

- **数学环境内 `{\rm ...}` 标签**：ch09 L185 `{\rm for}~a,\epsilon>0`；ch10 L152 `{\rm replace}~\xi_i\leftrightarrow-\xi_i`、L227 `{\rm where}`、L235–238 `{\rm bifundamental~hyper:}`、`{\rm fundamental ~hyper:}`、`{\rm fundamental~Fermi:}`、`{\rm k}^{(i)}`、`{\rm N}_f` 等；ch11 L21/L34 `{\rm erf}`、`{\rm sign}`、`{\rm diag}`。均在数学环境内，属冻结纪律「原文数学内英文保持原样」，不计漏译；全量显示公式比对已含这些标签（95/95 一致）。
- **首现英文括注/缩写**：ch09 L9「单极子冒泡（monopole bubbling）」「向量多重态（vector multiplet）」「基本超多重态（fundamental hypermultiplet）」、ch09 L9「超对称量子力学（SQM）」；ch11 L144「冒泡扇区（bubbling sector）」、L127 标题「超共形场论（SCFT）」；L190「Jeffrey-Kirwan」等纯人名。均为允许项。纯人名/缩写 `Fermi`、`Witten`、`Weyl`、`Clifford`、`Dirac`、`Gauss`、`Yukawa`、`Born-Oppenheimer`、`Hermitian` 等不计英文残留。
- **注释内英文**：ch10 L296 `%` 后的 `From \eqref{hypermultIntegrand} we can see ...` 整段英文、ch11 L86–125 被注释掉的推导、L172–177/L194–234 注释掉的备选分子/符号、ch09 L236/L245 注释等，均为 `%` 注释，且逐条与底本相同（147/147），不显示，不计漏译。特别地，ch10 L296 的可见正文在「压低至」后由注释换行接 L297 的 `$O(\prod_i\tau^{-3k^{(i)}})$`，中文句子完整，非截断。
- **底本既有笔误/不齐，译文照录，非译文新引入**：例如 ch09 L185 `\tilde\omega_{i+2}\vert{\rm m}-\epsilon\vert` 缺等号、L193–194 `m))` 双括号；ch10 L202 `\xi_i<0` 分支仍写 `{\rm V_+~:~}`、L233 `e_a^{(i)}=\delta_{a,a}`、L166 底本 `principal`/`enegy` 拼写；ch11 L187–188 VII/VIII 第二个极点用 `\epsilon` 而非 `\epsilon_+`。译文公式逐字符未改，属原文已有，不计译文错误。ch10 L166 的 `localization principal` 译文按语义作「局部化原理」，未把原文拼写错误带入，也不改变数学。

## 5. `\rmk` 宏核查（`源码/main.tex` 已改）

- 当前定义（`源码/main.tex` L410）：`\def\rmk#1{\bigskip\noindent{\bf 注记} }`。宏体已不含英文 `Remark`，改为输出中文粗体「注记」；宏仍接收一个参数 `#1`，但替换文本不再调用 `#1`。
- 三块范围内 `\rmk` 出现 **0 次**（ch09–ch11 无注记）。全仓活动调用均为 `\rmk.` 或 `\rmk.~` 形式，句点即宏的唯一参数 `#1`；后面的中文注记正文不在花括号参数内，仍作为普通输入文本排在「注记」之后，**不会被吞掉**：ch03 L448–449（`\rmk.` 后下一行整段中文注记）、ch04 L139、L252–253、L318–319、ch06 L267。故活动注记会显示粗体「注记」+ 原有中文正文，已不再是英文 `Remark`。
- 另有 ch04 L70、ch05 L358 两处 `%\rmk.` 在注释内，不排版。本次只作源码静态核对，未重新运行 xelatex，也未改动 main 或其他文件。

## 6. 问题计数汇总

| 块 | 人工精查公式（项） | 人工对照长段落/散文段 | 严重 | 一般 | 建议 |
|---|---:|---:|---:|---:|---:|
| ch09 | 14 | 5 | 0 | 0 | 0 |
| ch10 | 14 | 7 | 0 | 0 | 0 |
| ch11 | 13 | 6（散文偏短，已取最长完整段） | 0 | 0 | 0 |
| **合计** | **41** | **18** | **0** | **0** | **0** |

- **严重 0 项**：未发现整句/分句漏译、公式改动、误译反义或关键限定丢失。
- **一般 0 项**：未发现英文连接词/虚词残留、子节标题未译、术语前后冲突；「Fermi 多重态」「Witten 指标」「局部化」等均合冻结表。
- **建议 0 项**：未发现需提请裁定的新术语；`Hermitian` 保留拉丁沿用既有约定，`留数规定` 与全书 JK 约定可通，均不列为问题。
- 全量自动复核问题计数 0：95 显示公式、194 行内数学、`label/ref/eqref/cite` 23 个键命令、222 个环境 begin/end 事件、147 条注释全部一致。**最严重项：无。本三块无需修改项，可按既定口径交付。**

（报告完。独立审校代理：qa220b；仅写入本文件。）
