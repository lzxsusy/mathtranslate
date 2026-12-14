# KIT-011 · Kapustin 2008 · Gauge Theory and Geometric Langlands, I

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Anton Kapustin 三讲的第一讲。
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Anton Kapustin（Caltech） |
| 日期 | 2008-07-22 |
| 时长 | 01:06:55 |
| 形态 | 黑板 / 讲者手写讲义（7 页扫描，无文字层） |
| 等级 | P0（中文重述 + 公式重排 + 页/节时间锚点） |

## 产物

- `notes/KIT-011_讲义笔记_v1.pdf`：7 节，公式 LaTeX 重排；每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-011_timeline.jsonl`（7 节）。
- `source/terms.tsv`（12 条）。
- `source/KIT-011_cards.jsonl`（7 张卡）。

## 讲什么

1. **Yang–Mills 与 $\tau$**：作用量 + $\theta$ 项，$\tau=\theta/2\pi+4\pi i/e^2$；$\tau\mapsto\tau+1$
   是精确对称性；$\tau\mapsto-1/\tau$ 的"但愿"与电/磁探针。
2. **权格与对偶群**：$\Lambda_{\text{weight}}(G)=\Lambda_{\text{weight}}(\Lgroup)$、
   $\Lambda_{\text{coweight}}(G)=\Lambda_{\text{weight}}(\Lgroup)$；$SU(N)\leftrightarrow SU(N)/\Z_N$、
   $SO(2n)\leftrightarrow USp(n)$。
3. **$\mathcal{N}=4$ SYM 与 $S$-对偶**：$\tau\mapsto-1/(n\tau)$、$G\mapsto\Lgroup$、$(ST)^3=-1$；
   超荷相位、中心荷 $Z\sim n+m\tau$ 的变换。
4. **拓扑 twist**：$Q^2=0$、可观测量 $=Q$-上同调；$S=\{Q,V\}+$ 拓扑项 ⇒ 一圈精确。
5. **$Spin(4)\to Spin(6)$**：$Q=uQ_l+vQ_r$，$t=v/u\in\C\cup\{\infty\}$；玻色/费米场清单。
6. **SUSY 变换与局域化**：$t=\pm i$ 时复化联络（$A\pm i\phi$）$Q$-闭，Wilson 圈相应闭；
   路径积分局域化到三条 BPS 方程。
7. **$t$ 平面**：$\pm i$ 两个 B-模型点，实轴 $0,1,\infty$。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py kapustin1
python pages.py 200
python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
