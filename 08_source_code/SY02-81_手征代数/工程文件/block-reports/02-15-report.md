# 块报告 · 02-15

## 1. 基本信息

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\02-15.txt`（131 行，7 119 字节）
- 原书印刷页：**p.154–p.156**（PDF 156–158），页标记 3 个
- 块首：`2.9.10. C-stacks.`（编号段落，非节首，未补 `\section`）
- 块尾：`←G∖Y →BG.`
- 交付：`源码/chapters/02-15.tex`（66 行）
- 中文字数（汉字计）：1297

## 2. 编号段落清单（共 3 个）

| 编号 | 页码 | 内容 |
|---|---|---|
| 2.9.10. | p.154–155 | **c-栈**：以“词典”方式给出空间/叠、空间态射、概形态射与 fpqc 局部类，形式概形“在秩 n 的形式方向上光滑”，定义 c-态射、c-覆盖与 c-栈；附注 131（类对右复合的稳定性）；p.155 续以商叠刻画、Remarks (i)(ii)、Examples (o)(i)(ii) |
| 2.9.11. | p.155 | 代数叠 $\mathcal Y$ 上的李代数胚 $\mathcal L$（$\operatorname{Ker}\phi=0$、$\operatorname{Coker}\phi$ 秩 $n$）给出 c-秩 $n$ 的 c-栈 $\mathcal Q=\mathcal Y/\mathcal L$；命题与证明（用光滑覆盖 $Z\to\mathcal Y$、群胚 $\mathcal K=Z\times_{\mathcal Y}Z$、形式群胚 $\hat{\mathcal G}$、$\mathcal G^\ell/\mathcal G^r$ 与粘合同构 $\nu$ 造出 $\mathcal G$） |
| 2.9.12. | p.155–156 | 叠 $\mathcal Q$ 上的 $\mathcal O$-模的定义与张量范畴 $\mathcal M_{\mathcal O}(\mathcal Q)$；p.156 例（$\mathcal M_{\mathcal O}(\mathcal Y/\mathcal L)=\mathcal M^\ell(\mathcal Y,\mathcal L)$、$(\mathfrak g,K)$-模）、命题（c-栈上的 $\mathcal M(\mathcal Q)$ 是阿贝尔增广复合伪张量范畴）、Remark（(2.9.8.1) 作为 c-态射函子性的特例） |

无编号但已译出的段落：`We need a dictionary.`、(a)(b)(c) 三段、`Definition.`、`Remarks.`、`Examples.`、`Proposition.`（两处）、`Proof.`、`Remark.`。

## 3. 编号段落数核对（任务书 vs 源文）

任务书标“编号段落 3 个，首 2.9.10.，末 2.9.12.”。源文逐字核对：**确为 3 个**（2.9.10.、2.9.11.、2.9.12.），无行首交叉引用被误计为编号（`2.9.4`、`2.9.7`、`2.9.3`、`2.9.5`、`2.9.6.1`、`2.9.8.1` 等均出现在句中，非段首）。故 `\srcnum` 数 = 3，与源文一致。

## 4. 新术语（术语表未收，建议入库）

| english | 建议中译 | 依据 |
|---|---|---|
| c-stack / c-morphism / c-covering / c-rank | c-栈 / c-态射 / c-覆盖 / c-秩 | 术语表已有 c-栈，其余按同一构词 |
| space morphism | 空间态射 | 原文斜体定义词 |
| schematic morphism | 概形态射 | 原文斜体定义词 |
| fpqc covering | fpqc 覆盖 | fpqc 保留 |
| algebraic stack | 代数叠 | 与 moduli stack 模叠 一致 |
| quotient stack / classifying stack | 商叠 / 分类叠 | |
| smooth covering | 光滑覆盖 | |
| groupoid / smooth groupoid / formal groupoid | 群胚 / 光滑群胚 / 形式群胚 | |
| formal completion | 形式完备化 | |
| formal direction | 形式方向 | “smooth in formal directions of rank n” |
| adic topology | 进拓扑（$\mathcal J$-adic） | |
| augmented compound pseudo-tensor category | 增广复合伪张量范畴 | 组合术语表 pseudo-tensor / compound |
| augmented pseudo-tensor functor | 增广伪张量函子 | 同上 |
| functoriality | 函子性 | |

## 5. 公式与源文不一致处（均已回看页面图 p156–p158）

1. **p.155，证明第 2 段**：原文 `a larger formal groupoid G on Y`，其中 $Y$ 为罗马体，与上文“$\mathcal K=Z\times_{\mathcal Y}Z$、群胚作用于 $Z$”不合，疑为 $Z$ 之误。**照录译作“在 $Y$ 上”**，未擅改。
2. **p.155，$\mathcal H$ 上的点**：两处并列写法均为 $\hat{\mathcal G}$ 在 $(p_1(k),p_1(k'))$ 上的点（$g^\ell$ 与 $g^r$），第二处按文意应为 $(p_2(k),p_2(k'))$。**照录 $p_1$**，未擅改。
3. **p.154，(c)**：$\operatorname{Sym}_{\mathcal O_F/\mathcal J}(\mathcal J/\mathcal J^2)\xrightarrow{\sim}\Sigma\,\mathcal J^a/\mathcal J^{a+1}$，原书 $\Sigma$ 未显式标出求和指标 $a$，按原样重建为 `\Sigma\,\mathcal J^a/\mathcal J^{a+1}`。
4. **文本层重建**：`p†1LZ` 重建为 $p_1^\dagger\mathcal L_Z$；`Gℓ/Gr/gℓ/gr/k′` 重建为 $\mathcal G^\ell,\mathcal G^r,g^\ell,g^r,k'$；`f ∗N` 重建为 $f^*N$；`O_F /J` 重建为 $\mathcal O_F/\mathcal J$；`P × Q S` 重建为 $\mathcal P\times_{\mathcal Q}S$。均据页面图确认。
5. **p.154 顶部**：(2.9.9.2) 与 Exercises 属上一块（02-14），本块未重复收录。

## 6. 图表

本块无交换图、无图表；无 `% DIAGRAM-MISSING`、无 `% DIAGRAM-CHECK`。

## 7. 自检结果

| 项目 | 结果 |
|---|---|
| `grep -c '\\srcnum'` | **3**（= 源文编号段落数） |
| 页标记 `% [p.NNN]` | **3**（p.154、p.155、p.156） |
| Markdown 围栏 ` ``` ` | 0 |
| `\begin`/`\end` | 0 对环境（本块无环境） |
| 花括号 | 52 / 52 平衡 |
| `$` | 372，成对 |
| 双反斜杠 | 0 |
| 英文整段残留 | 无（仅人名/术语/文献标签保留原文） |

## 8. 跳过内容

无。
