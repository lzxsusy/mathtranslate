# KIT-018 · Ben-Zvi 2008 · TFT and Representation Theory, III

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 David Ben-Zvi 三讲的第三讲。
**P0 中文重述笔记**。（讲义首页标题手写为 `... Field Theory, I`，按讲次与索引实为第三讲。）

| 项 | 值 |
|---|---|
| 讲者 | David Ben-Zvi（UT Austin） |
| 日期 | 2008-07-24 |
| 时长 | 01:05:33 |
| 形态 | 黑板 / 讲者手写讲义（7 页扫描，无文字层） |
| 等级 | P0（中文重述 + 公式重排 + 页/节时间锚点） |

## 产物

- `notes/KIT-018_讲义笔记_v1.pdf`：7 节，公式 LaTeX 重排；每条带 `[p=N]` 与节级 `[t=]`。
- `source/KIT-018_timeline.jsonl`（7 节）。
- `source/terms.tsv`（22 条）。
- `source/KIT-018_cards.jsonl`（9 张卡）。

## 讲什么

1. **4d TFT 降维到曲面**：固定曲面 $\Sigma$ 得二维 TFT $Z_\Sigma(Y)=Z(Y\times\Sigma)$，
   $Z(\Sigma)=Z_\Sigma(\bullet)$ 是 Calabi--Yau 范畴；$Z(S^2)$ 是对称幺半张量范畴，
   各点处的作用两两交换。
2. **平坦联络**：沿路径 $x\to y$ 得 $Z(S^2)$-作用的同构，形变路径不变，给出平坦联络；
   有限群规范论例子：$\mathrm{Fields}(\Sigma)=\mathcal M_G(\Sigma)$，
   $Z(\Sigma)=\bigoplus_i\Rep P_i$，$Z(S^2)=\Rep G$，局域算子 $W_{x,V}$。
3. **Wilson 线与函子-层**：$W_{x,V}$ 由 $P$ 的关联向量丛纤维构造；在 $\Sigma\times S^1$ 上
   变成 holonomy 的迹；$Z(\Sigma\times S^1)=K(Z(\Sigma))$，对应 Grothendieck 群 /
   表示环，类比维数约化与 decategorification。
4. **“求解” TFT**：同时对角化 $\mathcal H(\Sigma)=\{Z(S^2)\}_{x\in\Sigma}$ 的作用；
   交换环 $R$ 的 $\Spec R$ 与特征空间局部化，模块变成 $\Spec R$ 上的层。
5. **张量范畴的 “Spec” 与 Tannakian**：$"\Spec"E=\Fun_\otimes(E,\Vect)$；
   $\Rep G^\vee\leftrightarrow BG^\vee$，分次向量空间 $\leftrightarrow\C^*$。
6. **Hecke 代数与 GLC 猜想**：平坦向量丛的谱是 $\pi_1(X)$；$Z(S^2)=\Rep G^\vee$
   为 Tannakian，故 $"\Spec"\mathcal H(\Sigma)=\Loc_{G^\vee}(\Sigma)$；希望
   $Z(\Sigma)\simeq\Coh(\Loc_{G^\vee}\Sigma)$（multiplicity one）。
7. **几何 Langlands**：$Z_G$ 来自 $\mathcal N=4$ SYM 的 GL twist（$\psi=0$）；
   $Z_G(\Sigma)$ 是 $T^*\Bun_G\Sigma$ 上的 A-膜，经 Kapustin--Witten / Nadler--Zaslow
   对应 $\Bun_G\Sigma$ 上的 $D$-模；几何 Satake 给出
   $Z(S^2)=\Shv(\Bun_G S^2)\cong\Rep G^\vee$，最终
   $Z(\Sigma)\simeq\Db_{\mathrm{coh}}(\Loc_{G^\vee}\Sigma)$，$Z_\Sigma\simeq$ B-模型。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人。
- `_local/` 与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py benzvi3
python pages.py 200
KIT_MODEL=<local large-v3> python asr.py
cd ../notes && xelatex main.tex && xelatex main.tex
```
