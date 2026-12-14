# KIT-021 · Ben-Zvi 2008 · Representation Theory and Topological Field Theory, IV（P1 骨架）

KITP miniprogram *Gauge Theory and Langlands Duality*（2008 夏）系列第 4 讲。
讲者 David Ben-Zvi，2008-07-25，时长 **01:04:24**。
形态：**纯手写讲义**（7 页扫描，无文字层）。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `notes/main.tex` | 中文骨架笔记（P1：每页 5–8 条要点，不写衔接语） |
| `notes/KIT-021_讲义笔记_v1.pdf` | 编译产物，xelatex 两遍，0 error |
| `source/KIT-021_timeline.jsonl` | 7 节时间轴（节起点由转写定位） |
| `source/terms.tsv` | 中英术语 14 条 |
| `source/KIT-021_cards.jsonl` | 知识卡 9 张 |

## 内容主线

1. 物理侧的 SUSY 拓扑扭化给出带 $Q^2=0$ 的 dg 态空间；开弦态来自复形上同调，
   因而 D-膜范畴是 dg 范畴。数学侧把函数论从有限集推到 de Rham 上同调与积分核。
2. 几何函数论：用 sheaf 替换函数、用 dg 范畴替换态空间（余维 1 → 余维 2）。
3. 导出范畴的各种变体；Fourier–Mukai 变换作为 $T$-对偶与 Fourier 变换的范畴化。
4. 导出范畴检测形变、恢复 de Rham / Hodge / K-理论；Schwartz 核定理。
5. Künneth–Poincaré、导出张量积与 $\operatorname{Spec}$、范畴谱分解。
6. dg 拓扑场论 $\Ch(n\Cob)\to\dg\Vect$；配边空间与模空间 $\mathcal M_{g,n}\simeq B\Diff(\Sigma_{g,n})$。
7. 三层结构与 Costello–Kontsevich–Soibelman 分类：2d TFT ↔ Calabi–Yau 范畴。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（由转写定位到句）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人，只发中文笔记/时间轴/术语/卡。
- `_local/`（原页、音频、抽帧、转写中间件）与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py benzvi4      # 拉讲义 PDF 与音频（需网络）
python pages.py 200                       # 渲染讲义页
python asr.py                             # 内部定位用，产物不入库
cd ../notes && xelatex main.tex && xelatex main.tex
```
