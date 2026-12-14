# KIT-012 · Kapustin 2008 · Gauge Theory and Geometric Langlands, II

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Anton Kapustin 三讲的第二讲。
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Anton Kapustin（Caltech） |
| 日期 | 2008-07-24 |
| 时长 | 01:01:05 |
| 形态 | 黑板 / 讲者手写讲义（5 页扫描，无文字层） |
| 等级 | P0（中文重述 + 公式重排 + 页/节时间锚点） |

## 产物

- `notes/KIT-012_讲义笔记_v1.pdf`：5 节，公式 LaTeX 重排；每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-012_timeline.jsonl`（5 节）。
- `source/terms.tsv`（12 条）。
- `source/KIT-012_cards.jsonl`（7 张卡）。

## 讲什么

1. **场与 BPS 方程**：$(A_\mu,\phi_\mu,\sigma)$、参数 $t=\psi/\chi$；
   $(F-\phi\wedge\phi\pm t^{\pm1}d_A\phi)^\pm=0$、$d_A{*}\phi=0$；$Q$-精确作用量与
   $\psi=\theta/2\pi+\frac{4\pi i}{e^2}\frac{t^2-1}{t^2+1}$；$t=\infty,0,\pm1,\pm i$ 的特殊点。
2. **$S$-对偶与约化**：$\tau\mapsto-1/(n\tau)$、$t\mapsto-\tau t/|c|$；$M_4=C\times\Sigma$，
   Hitchin 真空与 $\Sigma$ 上靶为 $\Mhit(G,C)$ 的拓扑 $\sigma$-模型。
3. **超 Kähler 结构**：$IJ=K$，三个 Kähler 形式 $\omega_I,\omega_J,\omega_K$；实 $t$ 在 A-模型一侧。
4. **三种读法**：$t=\pm i$ 是复结构 $J$ 下的 B-模型（$\mathcal{A}=A+i\phi$、$\mathcal{F}=0$）；
   $t=1$ 是 $K=IJ$ 下的 A-模型；$S$-对偶给出
   $\text{B-model}(\Mst)\cong\text{A-model}(\Mhit(\Lgroup)_K)$ 与
   $\text{A-model}(\MHiggs(G))\cong\text{A-model}(\MHiggs(\Lgroup))$。
5. **几何 Langlands**：平坦 $\Lgroup$-联络 → A-膜 → $\Bun_{\Lgroup}(C)$ 上的 $D$-模。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py kapustin2
python pages.py 200
python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
