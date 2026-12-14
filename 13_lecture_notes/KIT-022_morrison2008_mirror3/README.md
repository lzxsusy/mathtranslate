# KIT-022 · Morrison 2008 · Mirror Symmetry and Langlands Duality, III（P1 骨架）

KITP miniprogram *Gauge Theory and Langlands Duality*（2008 夏）系列第 3 讲。
讲者 Dave Morrison，2008-07-25，时长 **00:57:38**。
形态：**纯手写讲义**（7 页扫描，无文字层）。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `notes/main.tex` | 中文骨架笔记（P1：每页 5–8 条要点，不写衔接语） |
| `notes/KIT-022_讲义笔记_v1.pdf` | 编译产物，xelatex 两遍，0 error |
| `source/KIT-022_timeline.jsonl` | 7 节时间轴（节起点由转写定位） |
| `source/terms.tsv` | 中英术语 12 条 |
| `source/KIT-022_cards.jsonl` | 知识卡 9 张 |

## 内容主线

1. 超 Kähler 流形的度量模空间 $O(3,k-3)/(O(3)\times O(k-3))$ 与度规 $+B$-场模空间
   $O(4,k-2)/(O(4)\times O(k-2))$；Kronheimer 超 Kähler 商与三元组 / 四元组坐标。
2. 模空间上的镜像映射、$S$-对偶的 $\tau\mapsto -1/n\tau$、同调镜像对称与扭化理论。
3. 扭化 $(4,4)$ 理论的两个复结构、$I,J,K$、Kähler 形式与 Hodge 结构变分。
4. 复化 Kähler 锥、全纯循环的正性条件、Mukai 向量与特殊 Lagrangian 循环。
5. 代数型 K3 的格论：$H^2$ 偶幺模格、$\Lambda^{1,\rho-1}$ 及其正交补、Arnold 奇异对偶。
6. SYZ：$T^n\to X\to B$ 环面纤维化、逐纤维 $T$-对偶、奇异纤维与换复结构检验。
7. Hitchin 模空间 $\mathcal M_{HH}(C,G)$ 与 $\mathcal M_{HH}(C,{}^LG)$ 的 SYZ 侧面；
   Hausel–Thaddeus 对偶环面、离散 $B$-场与 $S$-对偶 / $T$-对偶之别。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（由转写定位到句）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人，只发中文笔记/时间轴/术语/卡。
- `_local/`（原页、音频、抽帧、转写中间件）与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py morrison3     # 拉讲义 PDF 与音频（需网络）
python pages.py 200                        # 渲染讲义页
python asr.py                              # 内部定位用，产物不入库
cd ../notes && xelatex main.tex && xelatex main.tex
```
