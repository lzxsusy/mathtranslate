# 块 02-03 校订报告

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 源文：`bd_src/chunks_v2/02-03.txt`（印刷页 p.68–p.76 / PDF p.70–p.78，799 行）
- 校订对象：`源码/chapters/02-03.tex`（230 行，34223 字节）
- 页面图：`bd_src/pages/p070.png … p078.png`（9 页逐页比对；关键行裁切放大 2–3 倍）
- 体例/术语依据：`工程文件/STYLE_GUIDE.md`、`工程文件/术语表.tsv`

## 一、结论

| 级别 | 数量 | 说明 |
|---|---|---|
| **P1**（数学/公式/编号错误） | **修 2 处** | ① p.73 证明 (v) 的 $\bar\varphi$ 下标错位（$i^{-1}$ → $i-1$）；② p.75 (2.2.13.1) 右端 $\mathcal B^*_I$ 漏 tilde（应为 $\mathcal B^*_{\tilde I}$） |
| P2（源码/排印笔误） | 修 1 类 6 处 | 4 行内 6 处 `X_{\text{\text{\text{é}t}}}` 嵌套残留，统一为 `X_{\text{ét}}` |
| 遗留（源文自身问题，译文照录或已作数学更正） | 3 条 | 见第六节 |

- 未改 `\srcnum` 编号体系，未加 `\label/\ref`，未动 `preamble.tex`/`main.tex`，未新增宏。
- 编译验证：`\input{preamble} + \input{chapters/02-03}`，xelatex 一遍通过，**7 页、0 错误、0 Overfull**（日志 `^! ` 计数 0、`Overfull` 计数 0）。

## 二、结构与硬指标（机械核对）

| 项 | 期望 | 实测 | 结论 |
|---|---|---|---|
| `\srcnum` | 12（2.2.3–2.2.14） | 12，连续无缺无重 | ✓ |
| 页标记 `% [p.N]` | 9（p.68–p.76 各一次） | 9，顺序与源文页首对齐 | ✓ |
| `\bdhead` 无编号小节 | 12 | 12（注 4、例 2、练习 1、命题 1、证明 2、引理 1、注 1） | ✓ |
| 带号公式 `\tag` | 16 | 16（2.2.3.1/.2、2.2.4.1、2.2.6.1、2.2.7.1–.3、2.2.9.1/.2、2.2.10.1、2.2.11.1、2.2.12.1/.2、2.2.13.1/.2、2.2.14.1） | ✓ |
| 脚注 | 8（27–34） | 8，锚点一致（33/34 属 p.76 页脚，源文落在 `02-04.txt:38-40`，`02-04.tex` 未重复收录） | ✓ |
| 花括号 / `$` / 环境 | 配平 | `{}` 1136/1136，`$` 1102（偶），`equation*` 16/16，`aligned` 1/1，`\[ \]` 6/6 | ✓ |
| 块首 / 块尾 | 2.2.3 起、(2.2.14.1) 止 | 一致，未越入 2.2.15（下一块） | ✓ |

## 三、逐页核对（页码为印刷页）

- **p.68**：2.2.3 定义与 (2.2.3.1)(2.2.3.2)、复合链（$\boxtimes_JK_j\to\boxtimes_I\Delta^{(J_i)}_*L_i=\Delta^{(\pi)}_*(\boxtimes_IL_i)\to\cdots$）、注 (i)(ii)(iii)（$\Delta^{(\tilde I)}_*G$ 的展开、诱导/限制函子 $\rightleftarrows$）。$\boxtimes$ 与 $\otimes$ 逐处区分正确。
- **p.69**：2.2.4 例 (i)（$\operatorname{Diff}_I$、$\mathcal D\mathrm{iff}(X)$、(2.2.4.1)）；(ii) lisse 消失；(iii) de Rham DG 代数；练习（锥 $\to j_!\omega_U[-2\dim X+1]$）；2.2.5（$H^0i_*$、$H^0i^!$ 的伪张量函子性与右伴随方向）。
- **p.70**：2.2.6 (2.2.6.1) 与四行 aligned 计算（$\alpha=k[-\dim X]$、$(\alpha^{-1})^{\otimes T}$、$\Delta^{(\pi_T)!}$、$\Delta^{(T)}_*$ 的 S/T 角色未颠倒）；2.2.7 的 $h_{I,i_0}$、(2.2.7.2) 迹映射、(2.2.7.3)、闭嵌入的增广相容性。
- **p.71**：2.2.8 命题（非退化、可靠）；证明：$\alpha$ 单射（$m=\sum_a\varphi_{\bar l^a_{i_0}}(\boxtimes_{i\neq i_0}l^a_i)$）、$\tilde h$、$\kappa$ 的构造（$A^\ell=\operatorname{Sym}(\bigoplus_I\mathcal D_X\cdot a_i)=\operatorname{Sym}(D^{\ell I})$、$\operatorname{End}A^\ell\supset\operatorname{End}(D^{\ell I})=\operatorname{Mat}_I(\mathcal D_X^{opp})\supset\mathcal D_X^{opp I}$）、$\kappa$ 单射。
- **p.72**：2.2.9（作用 $\otimes:\mathcal M(X)^!\times\mathcal M(X)^*\to\mathcal M(X)^*$、(2.2.9.1)(2.2.9.2)）；2.2.10 增强 de Rham 复形、$\epsilon_{\mathcal P}$、例（$\mathcal P^0=\operatorname{Sym}^{>0}\mathcal D_X$、$\mathcal P^{-1}:=\operatorname{Ker}\epsilon_{\mathcal P}$）、注（$\operatorname{Sym}^{>0}T$）、(2.2.10.1)。
- **p.73**：引理及其证明 (i)–(iv)（$\nu_{\mathcal P}$、$\pi'_{\mathcal P}=\pi_{\mathcal P}\sigma$、$\mathcal P:=\bigotimes\mathcal P_\alpha$）。**(v) 为本块 P1-1。**
- **p.74**：2.2.10 两条注；2.2.11（$\dim X=1$、(2.2.11.1)、$\bar{\mathcal E}=\mathcal E/\tau_{\le-1}\mathcal E$、$c_{ii'}\in\bar{\mathcal E}^{-1}_I$、$d c_{ii'}=e_i-e_{i'}$、$\pi^{(I)}_M$ 的构造与唯一性）。
- **p.75**：2.2.12（$\mathcal B^{*!}$ 的严格复合结构、$\langle\ \rangle^I_{S,T}$ 与 $\beta$、$\mathcal B^*_I=\mathcal O_X\otimes_{\mathcal O_X^{\otimes I}}\mathcal D_X^{\otimes I}$、$\mathcal B^!_I=\mathcal D_X^{\otimes I}\otimes_{\mathcal O_X^{\otimes I}}\omega_X^{(1-|I|)}$、(2.2.12.1)(2.2.12.2)）；2.2.13 开头。**(2.2.13.1) 为本块 P1-2。**
- **p.76**：2.2.13 注（$\tilde I=\{\cdot\}\sqcup I$、$M\otimes_{\mathcal O_X}\mathcal B^*_I=M\otimes_{\mathcal D_X}\mathcal B^*_{\tilde I}$、(2.2.13.2)）；2.2.14（$\operatorname{Diff}_I(\{F_i\},G)_{\mathcal D}\cong\mathcal P^*_I(\{F_{i\mathcal D}\},G_{\mathcal D})$、脚注 33/34）。

## 四、P1 清单（含页码、原文、原译、改后）

| # | 页（PDF） | 原文 | 原译（改前） | 改后 |
|---|---|---|---|---|
| 1 | p.73（PDF 75），2.2.10 证明 (v) | "Since $\bar\chi_i\bar\varphi_{i-1}=\bar\psi_i\bar\varphi_i$ by (iii), our composition equals $\bar\varphi_n\bar\varphi_0^{-1}$." | `由 (iii) 有 $\bar\chi_i\bar\varphi_i^{-1}=\bar\psi_i\bar\varphi_i$` | `由 (iii) 有 $\bar\chi_i\bar\varphi_{i-1}=\bar\psi_i\bar\varphi_i$` |
| 2 | p.75（PDF 77），(2.2.13.1) | $\mathcal P_I(\{L_i\},M)=\underline{\operatorname{Hom}}_{\mathcal D_X^{\otimes I}}(\bigotimes_kL_i,\ M\otimes_{\mathcal D_X}\mathcal B^*_{\tilde I})$ | `M\otimes_{\mathcal D_X}\mathcal{B}^*_I` | `M\otimes_{\mathcal D_X}\mathcal{B}^*_{\tilde I}` |

- P1-1 依据：(iii) 应施于 $\zeta=\chi_i\varphi_{i-1}$、$\eta=\psi_i\varphi_i$（两者都是 $\mathcal P\to\mathcal P_i$），故得 $\bar\chi_i\bar\varphi_{i-1}=\bar\psi_i\bar\varphi_i$；且只有 $i-1$ 才能使相邻两项相消、化为 $\bar\varphi_n\bar\varphi_0^{-1}$。`p075.png` 放大确认原文为 $i-1$。
- P1-2 依据：紧接的态射 $\mathcal B^*_I\to\mathcal B^*_{\tilde I}$、等式 $M\otimes_{\mathcal O_X}\mathcal B^*_I=M\otimes_{\mathcal D_X}\mathcal B^*_{\tilde I}$ 及 (2.2.13.2) 均含 $\tilde I$；`p077.png` 放大确认 (2.2.13.1) 右端为 $\mathcal B^*_{\tilde I}$。

## 五、P2（已修）

| 位置（行号） | 改前 | 改后 | 理由 |
|---|---|---|---|
| 14、74（3 处）、76、225 | `X_{\text{\text{\text{é}t}}}`（共 6 处） | `X_{\text{ét}}` | 同一嵌套 `\text` 的源码残留；渲染虽正常，但属笔误，统一清理 |

## 六、遗留问题（源文自身，须 Lead 知悉）

1. **p.69 / 2.2.5**：原文作 "**If $Y$** is a closed subscheme, then $H^0i^!$ is right adjoint to $i_*=H^0i_*$"；按 $i:X\hookrightarrow Y$，闭子概形应为 $X$，疑原书笔误。译文已作「若 **$X$** 是闭子概形」（数学更正），本次保留未改回；是否加译注请 Lead 定夺。
2. **p.70 / 2.2.6**：原文作 $\det((k^I/k)^T[-\dim X])$；对照同段 $\det((k^S/k)[-\dim X])$，$T$ 疑应为 $k$ 的指数（$(k^I/k^T)$ 或 $(k^I/k)^{\otimes T}$）。但 `p072.png` 确为右括号后再上标 $T$，属原书排版，译文照录 `(k^I/k)^T`。
3. **p.75 / 2.2.13 首句**：原文作 "The operad $\mathcal B^*_I$ from 2.2.12"；该 operad 在 2.2.12 中记作 $\mathcal B^{*!}$，此处应为 $\mathcal B^{*!}$。`p077.png` 放大确认印作 $\mathcal B^*_I$，译文照录。

## 七、明确核过、确认不需改的"可疑点"（附证据）

| 位置 | 疑点 | 结论 |
|---|---|---|
| p.70 2.2.7 的 $h_I(\varphi)(\otimes\bar l_i)=\overline{\varphi(\boxtimes l_i)}$ | 上划线范围（整条还是仅 $\varphi$） | `p072.png` 裁切放大：整条上划线覆盖 $\varphi(\boxtimes l_i)$，译文 `\overline{...}` 正确 |
| p.69/p.73/p.74 的 $\mathcal D\mathrm{iff}(X)$ | 花体 $\mathcal D$ 与直立 iff 是否笔误 | 原书排版即如此（$\mathcal D$ 花体 + `iff` 直立），照录，非笔误 |
| p.70 2.2.6 aligned 各式 | $\alpha^{-1}$、$\alpha^{\otimes S}$、$\alpha^{\otimes I}$、$(\alpha^{-1})^{\otimes T}$ 的指数与位置 | 与图逐字一致；$H^{(|I|-|T|)\dim X}\Delta^{(\pi_T)!}$ 亦一致 |
| p.74 2.2.11 (2.2.11.1) | $DR:\ C\mathcal M(X)^*\otimes\bar{\mathcal E}\to C\mathcal D\mathrm{iff}(X)^*$ 的上标 $*$ | 与图一致；$c_{ii'}\in\bar{\mathcal E}^{-1}_I$、$dc_{ii'}=e_i-e_{i'}$ 无误 |
| p.74–75 2.2.12 | $(\mathcal D_X\omega_X^{-1})^{\otimes I}$、$\omega_X^{(1-|I|)}$、$\omega_X^{-|S|+1}$ | 与图一致；$\mathcal B^!_I$ 用 $\omega_X^{(1-|I|)}$、$\mathcal B^*_I$ 用 $\mathcal O_X\otimes_{\mathcal O_X^{\otimes I}}\mathcal D_X^{\otimes I}$，左右模角色正确 |
| p.75 2.2.12 | $(\bigotimes_S\mathcal B^*_{I_s})\otimes_{\mathcal D_X^{\otimes I}}(\bigotimes_T\mathcal B^!_{I_t})$ 的 $S/T$ 是否颠倒 | 与图一致，未颠倒 |
| p.75 (2.2.13.2) | $\underline{\operatorname{Hom}}$ 的下划线、$M\otimes_{\mathcal O_X}\mathcal B^*_I$ | 与图一致；与改后的 (2.2.13.1) 互相印证 |
| p.76 2.2.14 | $\operatorname{Diff}_I(\{F_i\},G)_{\mathcal D}\cong\mathcal P^*_I(\{F_{i\mathcal D}\},G_{\mathcal D})$ | 与图一致；脚注 34 归约 $F_i=\mathcal O_X$ 的位置正确 |
| $\boxtimes$ / $\otimes$ 全块 | 是否混用 | $\boxtimes$ 只用于 2.2.3.1、2.2.3 复合链、2.2.3(iii)、2.2.4、2.2.6、2.2.12、2.2.13；逐处对应原文，无混用 |
| 交叉引用 | 编号错位 | 1.1.4(ii)、1.1.6(vi)、1.2.3、1.2.5、1.2.7、1.2.8、1.2.11、1.2.12(i)、1.3.2(i)、1.3.10、1.3.12、1.3.14–1.3.19、1.4.7、2.1.1、2.1.6–2.1.10、2.2.2、2.2.4(ii)、2.2.15、2.3.1、4.1.1(ii) 与源文逐条一致 |
| 术语 | 首现括注/表 | 伪张量结构、增广函子、群胚、holonomic、operad（首现"operad（运算元）"）均在本块首现括注一次；lisse 按全书惯例不译；"完整（holonomic）"与 02-02 一致 |
| 英文残留 | 整段英文 | 去掉公式与命令后无整段英文；仅存 lisse / de Rham / DG / Hom 等惯用缩写 |

## 八、覆盖率

- 编号段落 **12/12**（2.2.3、2.2.4、2.2.5、2.2.6、2.2.7、2.2.8、2.2.9、2.2.10、2.2.11、2.2.12、2.2.13、2.2.14）。
- 无编号小节 **12/12**（2.2.3 注；2.2.4 例+练习；2.2.7 注；2.2.8 命题+证明；2.2.10 例+注+引理+证明+注；2.2.13 注）。
- 页 **9/9**（p.68–p.76）。
- 带号公式 **16/16**；脚注 **8/8**（27–34）。
- 术语按表抽核 20 余处，未见表外擅自改译；英文残留 0 段。
- 编译：0 error、0 Overfull。

## 九、产物

- `源码/chapters/02-03.tex`（P1 改 2 处：第 159、215 行；P2 改 1 类 6 处：第 14、74、76、225 行）
- 本报告
