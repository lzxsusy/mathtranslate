# KIT-013 · Morrison 2008 · Mirror Symmetry and Langlands Duality, I

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Dave Morrison 三讲的第一讲。
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Dave Morrison（UC Santa Barbara / Duke） |
| 日期 | 2008-07-21 |
| 时长 | 00:58:14 |
| 形态 | 黑板 / 讲者手写讲义（5 页扫描，无文字层） |
| 等级 | P0（中文重述 + 公式重排 + 页/节时间锚点） |

## 产物

- `notes/KIT-013_讲义笔记_v1.pdf`：5 节，公式 LaTeX 重排；每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-013_timeline.jsonl`（5 节）。
- `source/terms.tsv`（12 条）。
- `source/KIT-013_cards.jsonl`（8 张卡）。

## 讲什么

1. 三讲大纲；$N=(2,2)$ 世界面 SCFT、多重态、Gepner 模型与 $\sigma$-模型。
2. $(\otimes^5 D_5)^{\Z_5}\leftrightarrow$ $\CP^4$ 中的 Fermat 五次超曲面；$U(1)$ R-对称与
   Greene--Plesser 构造；Hodge 数 $h^{11},h^{21}$ 互换（$1,101\leftrightarrow101,1$）。
3. A-twist 数有理曲线（Candelas 等），B-twist 算 Hodge 结构变分；Batyrev 的 toric 构造；
   Witten 的 GLSM；$(2,2)$ SQFT 里的推广。
4. Kontsevich 的**同调镜像对称**：$\Db(\Coh X)\cong\Fuk(X^{\text{mir}})$；
   Type II 弦论里 A↔B 互换，D-膜形状为全纯子流形加稳定丛或 special Lagrangian。
5. SYZ 图像：D0-膜 $\leftrightarrow$ 某类 D3-膜；一般形式是 Lagrangian $n$-环面纤维化，
   去掉奇异纤维后底空间相同，但物理在奇异纤维上。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py morrison1
python pages.py 200
python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
