# KIT-014 · Kapustin 2008 · Gauge Theory and Geometric Langlands, III

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Anton Kapustin 三讲的第三讲。
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Anton Kapustin（Caltech） |
| 日期 | 2008-07-25 |
| 时长 | 01:07:42 |
| 形态 | 黑板 / 讲者手写讲义（10 页扫描，无文字层） |
| 等级 | P0（中文重述 + 公式重排 + 页/节时间锚点） |

## 产物

- `notes/KIT-014_讲义笔记_v1.pdf`：8 节，公式 LaTeX 重排；每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-014_timeline.jsonl`（8 节）。
- `source/terms.tsv`（13 条）。
- `source/KIT-014_cards.jsonl`（8 张卡）。

## 讲什么

1. 镜像对 $\Mhit(\Lgroup,C)_J\leftrightarrow\Mhit(G,C)_K$；D0 ↔ Lagrangian A-膜；
   $GL(N)$ 上由 $\Tr\phi^k\leftrightarrow\Tr{}^L\!\phi^k$ 给出，$G_2,F_4$ 时非平凡；
   Hitchin 纤维化 $(A,\phi)\mapsto\Tr\phi^\ell$。
2. 点 ↔ 平坦联络：$\Jac(F_P)\cong\Lgroup F_P$；带分歧 $\mathbb{P}^1$ 上 Arinkin 的 Hitchin 系统。
3. $t=i$ 的 Wilson 圈 $W_{\gamma,R}=\Tr_R\Hol(A+i\phi)$ 修改 Hilbert 空间（预权函数）。
4. 二维场论的线算子：复合边界条件 $F(\alpha)$；边界条件构成范畴；B-模型线算子范畴为
   $\Db(\Coh(X\times X))$。
5. B-模型线算子 $W_{\Lmathcal,p}$（万有丛）与离散 $B$-场；合并规则；$S$-对偶把它换成
   't Hooft 线 $H_R$。
6. $G=PSU(2)$ 的量子化：Bogomolny 方程 $F=*d\phi$、加倍技巧、$T^*\mathbb{P}^1$ 双单极、
   $L^2$ 上同调、$2\times2=1+3$、$\mathbb{WP}^2_{1,1,2}$、相交上同调与 Nahm 变换。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py kapustin3
python pages.py 200
python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
