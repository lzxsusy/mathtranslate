# KIT-009 · Aspinwall 2008 · D-Branes, I（P1 骨架）

KITP miniprogram *Gauge Theory and Langlands Duality*（2008 夏）第 1 讲。
讲者 Paul Aspinwall，2008-07-21，时长 **01:08:19**。
形态：**纯手写讲义**（8 页扫描，无文字层），板书写在黑板上、讲义是讲者自备手稿。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `notes/main.tex` | 中文骨架笔记（P1：每页 5–8 条要点，不写衔接语） |
| `notes/KIT-009_讲义笔记_v1.pdf` | 编译产物，xelatex 两遍，0 error / 0 Overfull |
| `source/KIT-009_timeline.jsonl` | 7 节时间轴（节起点由转写定位） |
| `source/terms.tsv` | 中英术语 12 条 |
| `source/KIT-009_cards.jsonl` | 知识卡 6 张 |

## 内容主线

1. TQFT 里的 D-膜：A-膜（Fukaya 范畴）↔ B-膜（导出范畴），由镜像对称互换。
2. B-模型的 BRS 算子形如 $\bar\partial$；边界条件 $\partial_{\bar z}\phi^I=R^I{}_J\bar\partial_z\phi^J$，
   $R$ 的 $\pm1$ 本征值给出 Neumann / Dirichlet。
3. $RJ+JR=0$：A 侧 $J$ 交换 $R$ 本征值 → Lagrange 子流形；B 侧 $J$ 保持 → 全纯子流形，
   加 Chern–Paton 因子后成为全纯矢丛。
4. ghost 数与 $\mu(E)$；D-膜范畴与 $[n]$ 平移。
5. 态射复合 = 关联函数 + Serre 对偶；完美配对 $V_{ab}\sim V_{ba}^\vee$。
6. 快子凝聚合并 D-膜 → $\Ext^1(F,E)$；三膜结合性 → 八面体公理 → 三角范畴。
7. 凝聚层复形 + 拟同构 = 有界导出范畴 $D(X)$。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（由转写定位到句）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人，只发中文笔记/时间轴/术语/卡。
- `_local/`（原页、音频、抽帧、转写中间件）与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py aspinwall1      # 拉讲义 PDF 与音频（需网络）
python pages.py 200                           # 渲染讲义页
python asr.py                                 # 内部定位用，产物不入库
cd ../notes && xelatex main.tex && xelatex main.tex
```
