# KIT-008 · Gukov 2008 · Surface Operators and Ramification, III

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Sergei Gukov 三讲的第三讲，
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Sergei Gukov（Caltech） |
| 日期 | 2008-07-25 |
| 时长 | 01:07:06 |
| 形态 | 黑板/手写讲稿 |
| 讲义 | 6 页，纯扫描手写，无文字层 |
| 等级 | P0（中文重述 + 公式重排 + 页/时间锚点） |

## 产物

- `notes/KIT-008_讲义笔记_v1.pdf`：6 节，公式 LaTeX 重排，每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-008_timeline.jsonl`（6 节）。
- `source/terms.tsv`（10 条）。
- `source/KIT-008_cards.jsonl`（6 张卡）。

## 讲什么

1. **分歧即曲面算子**：BPS（Hitchin）方程的局部解由 $\mathfrak{su}(2)$ 三元组给出，
   于是按 SU(2) 嵌入分类；Jacobson--Morozov 把嵌入换成幂零共轭类
   $\mathcal{O}\subset G_{\mathbb{C}}$，$G=SU(2)$ 时即 $xy-z^2=0$（$\C^2/\Z_2$）。
2. **经典群**：SU(2) 嵌入由 $N$ 的分拆标号；$SO(7)$ 与 $Sp(6)$ 的分拆表由 $S$-对偶配对
   （$[6,1]\leftrightarrow[5,1,1]$ 等），两个 Hitchin 模空间之间用 $B$ 相连。
3. **三个复结构**：$I,J,K$ 下复参数与 Kähler 参数的表（如 $I$: $\beta+i\gamma$ vs $\alpha+i\eta$），
   左侧 Wilson 型算子、右侧 Hecke/'t Hooft 型算子。
4. **代数层**：仿射 Weyl 群 $W_{\text{aff}}=W\ltimes\Lambda_{\text{coder}}$ 由单反射生成；
   把 $T_i^2=1$ 换成 $(T_i-1)(T_i+q)=0$ 得 Hecke 代数，丢掉它只留辫关系得辫群。
5. **拓扑**：$K(\M_H)\leftrightarrow H^*(\M_H)$；参数空间
   $(\alpha,\beta,\gamma)\in(\mathfrak{t}^3)/W_{\text{aff}}$，判别式补集上的
   $\pi_1$ 给出 $W_{\text{aff}}$ 与 $B_{\text{aff}}$ 的互换。
6. **例子**：$\C^2/\Z_2$ 上的三个特殊点（trivial / unipotent / 大权极限）。

## 时间锚点口径

`[t=hh:mm:ss]` 是该节在录像里的**起点**（用转写定位到句），不是逐句时间；
节内各条共用该起点。`[p=N]` 指讲义 PDF 页。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。**不发布逐字稿**；
`_local/`（音视频、讲义原页、ASR 产物）全部 gitignore。

## 闸门记录

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error，0 Overfull |
| `build_manifest.py` + `tools/check_manifest.py` | 见本批提交信息 |
