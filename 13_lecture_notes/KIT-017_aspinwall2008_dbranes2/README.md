# KIT-017 · Aspinwall 2008 · D-Branes, II

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Paul Aspinwall 三讲的第二讲。
**P0 中文重述笔记**。

| 项 | 值 |
|---|---|
| 讲者 | Paul Aspinwall（Duke） |
| 日期 | 2008-07-22 |
| 时长 | 01:05:54 |
| 形态 | 黑板 / 讲者手写讲义（7 页扫描，无文字层） |
| 等级 | P0（中文重述 + 公式重排 + 页/节时间锚点） |

## 产物

- `notes/KIT-017_讲义笔记_v1.pdf`：7 节，公式 LaTeX 重排；每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-017_timeline.jsonl`（7 节）。
- `source/terms.tsv`（15 条）。
- `source/KIT-017_cards.jsonl`（8 张卡）。

## 讲什么

1. **toric 例子**：非紧 CY $X=\OO_{\PP^2}(-3)$（$\C^3/\Z_3$ 的 blow-up）；齐次坐标
   $p,x,y,z$，$S=k[p,x,y,z]$，分次模描述凝聚层，去掉支撑在 $x=y=z=0$ 的模；
   $\Hom(\OO,\OO(1))$ 无穷维。
2. **三个生成元**：$\Db(X)$ 由 $\OO,\OO(1),\OO(2)$ 生成（Beilinson 型 Koszul 长正合列）；
   $M=\OO\oplus\OO(1)\oplus\OO(2)$，$A=\End(M)$ 是非交换无穷维代数。
3. **quiver 路代数**：$A$ 用三顶点 quiver 与关系 $a_i b_j=a_j b_i$ 表示；
   $D(\mod\text{-}A)$ 的对象是 quiver 表示（顶点给向量空间、箭头给矩阵）。
4. **倾斜对象**：伴随函子 $\Hom_X(M,-)$ 与 $-\otimes_A M$ 在 $M$ 生成 $D(X)$ 且
   $\Hom(M,M[n])=0\ (n\neq0)$ 时给出等价；紧光滑 CY 上不可能存在，非紧例子可行。
5. **投射/单模**：$P_j=e_jA$；$L_0$ 拟同构于 $\OO(3)\xrightarrow{p}\OO$，即 $\OO_D$
   （$D=\PP^2$）；同调地 $L_1=\OO_D(1)[1]$、$L_2=\OO_D(2)[2]$（分数膜）。
6. **点与 quiver gauge theory**：点 $\OO_x$ 对应 dimension vector $(1,1,1)$ 的表示；
   一般 $\Ext^1(L_i,L_j)$ 等于从 $j$ 到 $i$ 的箭头数；toric 例 conifold 给出
   $M=\OO\oplus\OO(1)$ 与三次关系（如 $xzy=yzx$）。
7. **相位**：去掉 $(0,x,y,z)$ 后用 $\C^*$ 固定 $p=1$，得 $\C^3/\Z_3$；
   两相位由同一个 quiver / 倾斜模联系起来（B-模型不依赖复化 Kähler 参数）。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py aspinwall2
python pages.py 200
KIT_MODEL=<local large-v3> python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
