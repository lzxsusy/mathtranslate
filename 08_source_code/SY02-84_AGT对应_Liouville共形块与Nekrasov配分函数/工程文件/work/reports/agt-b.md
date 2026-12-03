# ch03 译校报告（AGT §3 Instanton sums and conformal blocks）

- 译稿：`源码/chunks/ch03.tex`（首行 `% block: ch03 | source lines 302-638 | pages 6-11`）
- 源切片：`工程文件/work/source_sections/ch03.tex`，302–638 行，对应原 PDF 第 7–12 页（印刷页 6–11，PDF 页码 = 印刷页 + 1）
- 结构：`\section{瞬子求和与共形块}\label{sec:blocks}` + 3.1 Nekrasov 配分函数、3.2 带四个 puncture 的球面、3.3 带一个 puncture 的环面、3.4 带多个 puncture 的球面、3.5 带多个 puncture 的环面，外加 Figure（源 `\label{block}`）

## 公式数量

源切片的编号环境共 **21 个**（`equation` 15、`align` 3、`multline` 3），编译后编号为 **(3.1)–(3.22) 共 22 个编号**——因为源里 (3.12)/(3.13) 出自同一个两行 `align`：

| 编号 | 内容 | 环境 |
|---|---|---|
| 3.1 | Z_full = Z_classical Z_1-loop Z_instanton | equation |
| 3.2 | F = lim_{ℏ→0} ℏ² log Z_full(…;ℏ,−ℏ) | equation |
| 3.3 | Z_inst^{U(2),N_f=1} = Σ_{\vec Y} q^{\|\vec Y\|} z_vector z_fund | equation（\label{nf=1}） |
| 3.4 | z_R(m) = z_{R*}(ε₁+ε₂−m) | equation |
| 3.5 | ε₁=b, ε₂=1/b | equation |
| 3.6 | Q = ε₁+ε₂ = b+1/b | equation |
| 3.7 | Z_inst^{U(2),N_f=4} 两行 | multline（\label{U(2)Nek}） |
| 3.8 | μ₁…μ₄ 四组 | align（1 行 4 组） |
| 3.9 | Z_inst = (1−q)^{2m₀(Q−m₁)} F | equation |
| 3.10 | α, α₀, α₁ | align（1 行） |
| 3.11 | 三个翻转 | equation |
| 3.12 | Δ, Δ₁, Δ₂ | align 第 1 行 |
| 3.13 | Δ₃, Δ₄ | align 第 2 行（以 `&&` 开头） |
| 3.14 | Z_inst^{N=2*,U(2)} | equation |
| 3.15 | [∏(1−q^i)]^{−1+2m(Q−m)} F | equation |
| 3.16 | μ 的四组（线性箭图，μ₃=m_n+m̃₁） | equation |
| 3.17 | Z_inst^{U(2) linear quiver} 两行 | multline |
| 3.18 | α₀, α_i, α_{n+1} | equation |
| 3.19 | puncture 位置 ∞,1,q₁,q₁q₂,…,0 | equation |
| 3.20 | 各 puncture 维数表 | equation |
| 3.21 | Z_inst^{U(2) necklace quiver} 两行 | multline |
| 3.22 | 环面 puncture 位置 1,q₁,…,q₁…q_{n−1} | equation |

编号顺序、上下标、系数均逐式与原文 PDF 核对；`\FF` 五参数宏原样保留（(3.9)、(3.15)），`q=e^{2\pi i\tau}`/`\Lambda`/`\mu_i`/`\epsilon_{1,2}` 未译。

## cite key

- `Nekrasov:2002qd`
- `Nekrasov:2003rj`

（仅 §3.1 首段一处 `\cite{Nekrasov:2002qd,Nekrasov:2003rj}`，与源文一致；refs.tex 中两条均存在。）

## 交叉引用（编译后实际解析值）

- `\eqref{nf=1}` → (3.3)；`\eqref{U(2)Nek}` → (3.7)
- `\ref{app:nekrasov}` → 附录 B（原文 "Appendix B"，一致）
- `\ref{app:u1}` → 附录 C（原文 "App. C"，一致）
- `\ref{sec:review}` → 第 2 节；`\ref{block}` → 图 3（原文 Figure 3：§1 用掉 1、§2 用掉 2）

## 拿不准的 3 处

1. **§3.1 末句语序**。原文 "It is rather non-trivial, we find, that this decoupling can be made in a self-consistent way." 我译作"我们发现，这种解耦居然能够自洽地实现，是相当不平凡的。"插入语提到了句首，"居然"略带惊讶语气，可能比原文重；若按字面可改为"这种解耦能够以自洽的方式实现，我们认为，是很不平凡的"。
2. **§3.2 "the flip of α_i, m_i as the action of the four SU(2) flavor symmetries"**。我译作"把 α_i、m_i 的翻转理解为四个 SU(2) 味对称性的作用"。数词写作"四个"还是"4 个"（glossary/全文体例）未统一确认。
3. **§3.3 从句序**。原文 "we may then hope that decoupling the U(1) vector multiplet contribution by taking ā=(a₁,a₂)=(a,−a) one obtains a conformal block"，我按中文习惯把"取 ā=(a,−a)"前置为条件，写成"取 … 并分离出 U(1) 矢量多重态的贡献，就能得到一个共形块"。语义等价，但与原文的信息顺序不同。

另有一处语域选择（非疑点，记录备查）："Suffice it to say that" 译作"闲言少叙"，若全书偏书面可改"只需说明"。

## 源文笔误 / 可疑处

1. **(3.19)、(3.20) 行尾用单个 `\`（控制空格）而非 `\\`**。原文靠它把位置表与维数表续成一行，PDF 上确实渲染为一行；但这是易错写法（换行位置一变就会吞空格）。译文改用 `,\ ` 明确分隔，视觉效果与原文一致，未沿用单反斜杠。
2. **记法不一致（原作者写法，非排版错误）**：(3.2) 前的正文说"在极限 $\epsilon_{1,2}\to0$ 下"，而 (3.2) 本身写的是 $\lim_{\hbar\to0}$ 与 $(\hbar,-\hbar)$。照译未统一，若全书要统一记法需 lead 定。
3. **(3.17)、(3.21) 上标 `\text{ $U(2)$ linear quiver}` 内含前导空格**，致该上标与随后的 `(q_i;a_i;m_i;…)` 在 PDF 中挤在一起（见图）；属源文写法，未改动。
4. 未发现影响数学内容的系数、上下标笔误。

## 编译情况

- 在隔离副本 `/tmp/agt/B`（整仓 `源码/`+`source/` 快照）跑 3 遍 `xelatex main.tex`：**exit 0**，无 `!` 错误、无 Undefined control sequence、无 Missing character；仅剩 1 条无害警告 `Font shape 'TU/FandolSong-Regular(0)/m/sc' undefined`（CJK 小型大写，字体替换）。
- ch03 在合成本中占第 5–8 页（§3 起于第 5 页，Figure 3 在第 7 页），22 个编号全部按 (3.x) 正确生成，`\FF` 与四个 \includegraphics（`../source/block1..4`）均正常渲染。
- 注：验证时 `源码/main.pdf` 正被其他 chunk 的编译覆盖（captured 时只有 49 KB），故改用隔离副本，避免读到半写的 PDF。
- 备注：早前 `preamble.tex` 缺 `\cF` 定义、且 `\Im/\Re` 与 amsmath 冲突；现 preamble 已由 lead 补 `\cF`（第 28 行）并改为 `\renewcommand`（42、43 行），故 ch03 中原先的 `\providecommand{\cF}` 兜底已删除。
