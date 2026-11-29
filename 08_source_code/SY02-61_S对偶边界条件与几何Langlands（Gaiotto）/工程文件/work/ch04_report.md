# ch04 报告（原书 p.24–31）

## 范围与结构

- §5.4 Hanany–Witten 移动（p.24；与 ch03 的 §5.3 相接，ch03 未含 §5.4，无重复）
- §6 正交辛例子（p.24–25）
- §7 tri-fundamental \(SU(2)\times SU(2)\times SU(2)\) 界面（p.25–28）
  - §7.1 tri-fundamental 的 BAA 分析（(7.1)–(7.10)）
  - §7.2 tri-fundamental 的 BBB 分析
  - §7.3 三透明界面的 BAA 分析（(7.11)(7.12)）
  - §7.4 三透明界面的 BBB 分析
- §8 带规范群约化的更多例子（p.29–31）
  - §8.1 \(SU(2)\) 与 \(U(1)\) 规范理论之间的阿贝尔化界面：(8.1) BAA、(8.2)(8.3) BBB
  - §8.2 \(SU(2)\) 的半基本表示：(8.4) BAA、BBB 秩 \(2^{2g-2}\)
  - §8.3 实形式

页数与 BRIEF 表的 p.25–32 差 1：本 PDF 页脚页码 = PDF 索引 − 2（已按页脚核对），实际覆盖 p.24–31；文件头注释按实际页码写。

## 公式

- (7.1)–(7.4)：矩映射方程、分量式、\(X_\alpha{}^{\beta'}\)/\(Y_\beta{}^{\alpha'}\) 与 \(\Phi,\Phi',\Phi''\) 的矩阵式。
- (7.5)–(7.10)：\(\det\Phi=\det\Phi'=\det\Phi''\)、交错关系 (7.6)、Hitchin 截面 (7.7)–(7.9)、基上的局部方程 (7.10)。
- (7.11)(7.12)：三透明界面的 \(E=E'=E''\)、\(\Phi+\Phi'+\Phi''=0\)。
- (8.1)–(8.3)：阿贝尔化界面的 \(\Phi_{SU(2)}=XY-\frac12Y\cdot X\)、\(\Tr\Phi^2_{SU(2)}=\frac14\Phi^2_{U(1)}\)、上三角形式与 \(UV\)。
- (8.4)：\(\Phi=X\,X\wedge\)（见下“疑点”，已加译注）。
- 多行公式统一用 \(\begin{gathered}\) 包在 equation 内，编号与原文逐式一致。

## 翻译决定（术语）

- `tri-fundamental` 保留英文，首见括注“三基本表示”；`tri-valent` → 三价界面；`tri-transparent` → “三透明”界面（引号保留）。
- `half-NS5 / half-D5 interface` → 半 NS5/半 D5 界面；`bi-fundamental` → 双基本；`half-hypermultiplet` → 半超多重态。
- `Nahm pole` → Nahm 极点；`maximal Nahm pole` → 最大 Nahm 极点；`discrete theta angle` → 离散 theta 角。
- `BAA / BBB twist` → BAA/BBB 扭化；`brane` → 膜；`sheaf` → 层；`co-kernel` → 余核；`Dirac–Higgs bundle` → Dirac–Higgs 丛；`Fock bundle` → Fock 丛。
- `Abelianization` → 阿贝尔化；`real form` → 实形式；`pseudo-real` → 伪实；`anomaly inflow` → 反常流入；`gerbe` 保留。
- `intertwining relations` → 交错关系（首见括注英文）。
- 原文 `[n]` 引用保留纯文本，不改 `\cite`。
- 期望/猜测语气保留：“期望 S-对偶于…”“应当”“我们期望”。

## 疑点与译注

1. **(8.4) \(\Phi=X\,X\wedge\)**：arXiv 源与 PDF 均如此排印，`X\wedge` 记号在原文中未定义。译文照排并加 `yizhu`，说明“按上下文应是半基本表示矩映射的简写，不宜按字面读作外积”，未引入外部依据。
2. **(7.6) 第二式 \(Y\Phi+\Phi'Y=0\)**：PDF 与源文一致；与 (7.4) 的 \(\Phi=XY-\frac12\Tr XY\)、\(\Phi'=-YX+\frac12\Tr XY\) 自洽（\(Y\Phi=(YX)Y-\frac12\Tr(XY)Y\)，\(\Phi'Y=-(YX)Y+\frac12\Tr(XY)Y\)），非笔误，未改动。
3. §7.1 源文 “at above a generic point”（衍字 at），译文按“在…的一般点之上”处理，未加注。
4. §5.4 源文 “in understand” 为笔误，译文按“在理解…”处理。
5. 附录 A 源文 “We refer to the reader”（应为 the reader），译文按正常语序处理（该句在 ch05）。
6. `CP bundle`（ch05 的 §B.1.3）含义不明，保留“CP 丛”，未强解。

## 编译校验

- 用临时 wrapper `C:/Users/admin/Downloads/sy61qa/qa.tex`（未改 main.tex/preamble.tex/ch01）：`ctexart` 选项照 main.tex，先 `\setcounter{section}{5}` + `\setcounter{subsection}{3}` 接 ch04，再 `\setcounter{section}{8}` 接 ch05。
- `xelatex` 两遍：ch04+ch05 合计 13 页，**0 error、0 overfull、0 underfull、0 undefined**。
- 目视核对：节号 5.4/6/7/8/9/10 正确；公式编号 (7.1)–(8.4) 与 aux 中 `newlabel` 全对；译注框正常。
- 标题里的数学已用 `\texorpdfstring` 包裹，hyperref 无 “Token not allowed” 警告。

## 遗留

- 附录编号：`preamble.tex:43-46` 的 `\ctexset` 把 subsection 编号硬编码为 `\arabic{section}.\arabic{subsection}`，`\appendix` 后会印成“1.1”而非“A.1”。ch05 因此改用星号标题 + 手工编号（与 ch07 一致）。若之后全局修 preamble（改用 `\thesection`），ch05 的星号标题需回退为普通标题；ch06/ch07 同样受影响。
- 本块只做到 §8.3，§9 起在 ch05（同一印刷页 p.32 上），拼接时注意 §8.3 末与 §9 标题之间无遗漏。
- 未编译整本；全书术语一致性待 glossary 定稿后统一回改。
