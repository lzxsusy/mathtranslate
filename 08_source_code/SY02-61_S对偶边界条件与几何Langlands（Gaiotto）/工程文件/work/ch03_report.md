# ch03 报告（原书 p.16–24）

## 范围与结构

- §3 一个丰富的例子：\(U(1)\) 规范理论中的粒子–涡旋对偶（p.16 页底起，含 p.16 页底那段 “拓扑 \(U(1)_t\) 因子”）
  - §3.1 BAA 分析（p.17–19）
  - §3.2 BBB 分析（p.19）
- §4 双基本界面与基本界面（p.19–22）
  - §4.1 D5 界面的 BAA 分析
  - §4.2 D5 界面的 BBB 分析
  - §4.3 NS5 界面的 BAA 分析
  - §4.4 NS5 界面的 BBB 分析
- §5 酉群的一般 NS5 界面与 D5 界面（p.23–24）
  - §5.1 NS5 界面的 BBB 扭化
  - §5.2 D5 界面的 BAA 扭化，\(M=N-1\)
  - §5.3 D5 界面的 BAA 扭化，一般的 \(N-M\)
- 产物：`源码/chunks/ch03.tex`，263 行；无 `\documentclass`/`\begin{document}`/`\input`，只含正文。
- **切块说明**：本章从 p.16 页底“在 Neumann 边界条件下……”一段开始（该段属 §3 正文，接 p.17 页顶），到 p.24 末 “然后像以前那样，把 \(\lambda'-\lambda\) 的零点与右端两个因子的零点相匹配。” 结束；与 BRIEF 的 ch02/ch03 页界不同，原因见 `ch02_report.md` 的“切块说明”。

## 公式（编号与顺序照原文）

- (3.1) `\mathbf H^1(E,\Phi)=\oplus_{i=1}^{2g-2}(E\otimes K)_{z_i}`
- (3.2) `F\mathbf H^1(E,\Phi)=\otimes_{i=1}^{2g-2}\big((E\otimes K)_{z_i}^{1/2}\oplus(E\otimes K)_{z_i}^{-1/2}\big)`
- (4.1) `\Phi'=\Phi+XY`
- (4.2) `(\lambda'-\lambda)(v',v)=(v',X)(Y,v)`
- (4.3) `\left(\otimes_i(L\otimes K_C)_{x_i}^{1/2}\right)\otimes\left(\otimes_j(L\otimes K_C)_{y_j}^{-1/2}\right)`
- (4.4) `\Phi'=XY,\quad \Phi=YX`
- (4.5) 两行：`K_C^{1/2}\otimes L'=L\otimes(\otimes_i\mathcal O(x_i))`、`K_C^{1/2}\otimes L=L'\otimes(\otimes_j\mathcal O(y_j))`（`aligned`，一个编号）
- (4.6) `\Phi'X=X\Phi,\quad Y\Phi'=\Phi Y`
- (5.1) `\Phi'=XY,\quad \Phi=YX`
- (5.2) `\Phi'X=X\Phi,\quad Y\Phi'=\Phi Y`
- (5.3) `E=E'\oplus L`
- (5.4) `\Phi|_{\operatorname{End}(E')}=\Phi'`
- (5.5) `(\lambda'-\lambda)(v_{E'},v')=v_L\left(\Phi|_{\operatorname{Hom}(E',L)}v'\right)`
- (5.6) `E=E'\oplus(L\otimes K^{(N-M-1)/2})\oplus\cdots\oplus(L\otimes K^{(-N+M+1)/2})`
- (5.7) `(\lambda'-\lambda)(v_{E'},v')=v_{L\otimes K^{(N-M-1)/2}}\left(\Phi|_{\operatorname{Hom}(E',L\otimes K^{(N-M-1)/2})}v'\right)`

记号说明：原文 (3.1) 的 \(\oplus\) 上下标排在右侧（inline 风格），故用 `\oplus_{i=1}^{2g-2}` 而非 `\bigoplus`；(3.2) 外层是普通大小括号，故用 `\big(`…`\big)` 且**不**用 `\left(`…`\right)`（已按原图核对，见 `gaiotto_tmp/crops/eq31.png`、`eq32.png`）。\(\mathbf H^1\) 为粗体直立 H，与原文一致。

## 译注

- 译注 2（p.18，§3.1）：除子 \(\frac{\sum_i x_i-\sum_j y_j}{2}\) 的次数为 \(d\)，且零点总数之差 \(2d\) 为偶数，故实际是整除子、不涉半整数。原文写法“粗略表示”易让人误以为有半整数次数。`[译者按（无外部依据）：…]`
- 译注 3（p.24，§5.2）：原文 \(n=N(N-1)(2g-2)\) 与本小节 \(M=N-1\) 一致，即 \(NM(2g-2)\)；对一般 \(N-M\) 应为 \(NM(2g-2)\)（§5.1 的写法）。`[来源：原文 p.22 §5.1 与 p.23 本段对照]`
- 全文约 7 千汉字 2 条，符合 BRIEF“每千字 ≤3 条”。

## 翻译决定

- `resultant` → “结式”，p.20 首次出现括注英文（原文即以斜体 *resultant* 强调该词）。
- `spectral curve` → “谱曲线”；`theta divisor` → “theta 除子”（保留 theta 拉丁字母）；`Slodowy slice` → “Slodowy 切片”；`Nahm pole` → “Nahm 极点”；`Hecke modification` → “Hecke 修正”；`oper/shtuka` 未出现。
- `intertwiner` 保留英文（物理文献常用；译作“缠绕算子”反而生僻）；ch03 出现 2 次（§4.3 `intertwining 关系`、§5.1 `intertwiner`），ch02 未出现。**若 lead 要求全中文，只需替换这 2 处。**
- `particle-vortex duality` → “粒子–涡旋对偶”（全角连接号“–”，与 ch01 的“S-对偶”“Chan--Paton”用法一致：中文连接用“–”，英文人名连接用 `--`）。
- p.24 的 `su(2)` 原文为斜体小写，按李代数惯例排 `\(\mathfrak{su}(2)\)`（preamble 有 `\frsu`，此处直接写 `\mathfrak{su}` 以免与宏名混淆）。
- `Hamiltonian` 保留英文（“Hamilton 流”“Hamiltonian 流”按原文分别处理：原文 "Hamiltonian flow" 统一译“Hamilton 流”，"a pair of Hamiltonians" 译“一对 Hamiltonian”）。
- `unitary groups` → “酉群”（§5 标题）。
- 原文 `\({}^\vee G\)`（p.16，上标 ∨ 在 G 前）保留为 `\({}^\vee G\)`，未改成 ch01 的 `\LG`；与 ch02 口径一致。

## 原文笔误（按正常拼写译，未加译注；因涉及正文重复，单列）

- p.19 “bi-fundalental” → 应为 “bifundamental”，译“双基本”。
- p.21 “a polynomial the Higgs field” 缺介词 in，译“正比于 Higgs 场多项式的量”。
- p.18 “the zeroes of \(\Phi\). and the summands…” 句中多一句点，译“其中 \(z_i\) 是 \(\Phi\) 的零点，右端的各项……”（标点按中文习惯处理）。
- p.22 末句 “This agrees with the prediction of S-duality between NS5 and D5 interfaces.” 在 §4.3 末与 §4.4 末各出现一次（原文重复）。译文照原文保留两处，未删。**lead 若决定删一处，删 §4.4 末那句即可。**
- p.23 “a trivial solution in of the \(U(N-M)\) Hitchin system” 多一个 “in”，译“乘以 \(U(N-M)\) Hitchin 系统的一个平凡解”。
- p.24 “straigthforward” → “straightforward”，译“再多做一点工作，就应当能直接完全验证……”。

## 全局排版建议（未改 preamble）

- 中文段内的英文词会被按英文断字规则断开：test.pdf 第 11 页 “Langlands” 断成 “Lang-lands”，第 8 页 “Grassmann” 断成 “Grass-mann”。建议 lead 在 `preamble.tex` 加一行
  `\hyphenation{Langlands Grassmann Hitchin Rozansky Witten Slodowy Kostello Chan-Paton}`（`Chan-Paton` 带连字符，需另测），或对英文词统一加 `\hyphenpenalty=10000` 的局部组。ch01 暂未出现同类断字，但全书编译后可能出现。

## 核对与编译

- 底本：`工程文件/work/pages/p016.txt`–`p024.txt`；并用本地 PDF `C:/Users/admin/Downloads/g1609.pdf` 逐页渲染核对（`gaiotto_tmp/pages/b016.png`–`b024.png`；book page N = PDF 第 N+2 页）。注意 book p.18 的 PDF 索引是 `d[19]`。所有公式与上下标以图像为准（文本层丢上下标，例如 \(K^{1/2}\)、\({}^\vee G\)、\((N-M-1)/2\)）。
- 试编译：`C:/Users/admin/Downloads/gaiotto_tmp/texcheck/`（preamble + ch01–ch03 + test.tex），`xelatex -interaction=nonstopmode -halt-on-error`，exit=0；18 页，无 Missing character、无 Undefined control sequence；全书唯一一条 Underfull hbox 出现在 ch02（`ch02.tex` 156–157 行），ch03 无 over/underfull box。ch03 占 test.pdf 第 11–18 页。
- 已渲染检查：§3 标题与两条 bullet、(3.1)(3.2)、(4.3)–(4.6)、§4.4、(5.1)–(5.7)、译注 2/3，未见溢出。

## 遗留

- 原文 p.22 的重复句按“不改写”原则保留（见上）。
- 断字与 `\({}^\vee G\)` 记号两项属全书口径问题，等 lead 决定；本章内容无未解决疑点。
- 原文附录 A–D 的交叉引用（“见附录 B/D”）保留为中文正文，未加 `\ref`；若全书附录编号与此不同，需统一。
