# KIT-010 · Ben-Zvi 2008 · Representation Theory and TFT, I（P1 骨架）

KITP miniprogram *Gauge Theory and Langlands Duality*（2008 夏）第 1 讲。
讲者 David Ben-Zvi，2008-07-21，时长 **01:03:06**。
形态：**纯手写讲义**（7 页扫描，无文字层）。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `notes/main.tex` | 中文骨架笔记（P1：每页 5–8 条要点，不写衔接语） |
| `notes/KIT-010_讲义笔记_v1.pdf` | 编译产物，xelatex 两遍，0 error / 0 Overfull |
| `source/KIT-010_timeline.jsonl` | 7 节时间轴（节起点由转写定位） |
| `source/terms.tsv` | 中英术语 12 条 |
| `source/KIT-010_cards.jsonl` | 知识卡 7 张 |

## 内容主线

1. 1 层 TFT：$Z(M)=\int\mathcal D\varphi\,e^{-S}$，公理化 + cut & paste。
2. 2 层 TFT：$(n-1)$ 维流形 ↦ 向量空间，带边界的 $M$ ↦ 映射 $Z(N_1)\to Z(N_3)$；
   柱体给恒等，$Z(N)$ 是 Hilbert 空间。
3. 推–拉算子实现演化；$\Fun(X)$ 与核的积分变换。
4. 卷积、群代数 $\C G$；二维有限群规范论：主 $G$-丛 ⇔ $\{\pi_1(M)\to G\}/_{\text{conj}}$。
5. $Z(\Sigma)$ 计数、$Z(S')=\Fun(G/G)$、二维 TFT ⇔ 交换 Frobenius 代数。
6. 谱分解：$\operatorname{Spec}\C G^{G}=\widehat G$，"$\Hil$ 上的量子力学完全可积"。
7. $Z(\Sigma)=\sum_x(|G|/\dim x)^{2g-2}$；共轭类插入与局部算子代数。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py benzvi1
python pages.py 200
python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
