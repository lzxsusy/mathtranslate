# KIT-006 · Gukov 2008 · Surface Operators and Ramification, I

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Sergei Gukov 三讲的第一讲，
**P1 骨架条目**（每页要点，不是完整笔记）。

| 项 | 值 |
|---|---|
| 讲者 | Sergei Gukov（Caltech） |
| 日期 | 2008-07-23 |
| 时长 | 01:03:08 |
| 形态 | 黑板/手写讲稿 |
| 讲义 | 4 页，纯扫描手写，无文字层 |
| 等级 | P1 骨架（时间轴 + 术语 + 每页 5–8 条要点） |

## 产物

- `notes/main.tex` / `notes/KIT-006_骨架笔记_v1.pdf`
- `source/KIT-006_timeline.jsonl`（4 节）
- `source/terms.tsv`（12 条）

## 讲什么

1. **框架**：把表示论范畴化到几何（如 $D^b(\coh(M))$），几何取自（拓扑）规范场论；
   舞台是扭化 $\mathcal{N}=4$ SYM 在 $M^4=C\times\Sigma$ 上，$C$ 带分歧点 $x_1,\dots,x_n$。
2. **分歧的对象**：4 维理论中余维 2 的算子，支撑在 $D=\{x\}\times\Sigma$ 上。
3. **一维原型**：点上的 Donaldson 多项式、曲线上的 Wilson 圈 $W_{\gamma,R}=\Tr_R\Hol_\gamma(A)$，
   以及 $G=U(1)$ 时 $W_{\gamma,q}=\exp(q\int_{\partial D}F)$。
4. **禁闭**：$\langle W\rangle=\exp(-TV(L))$，禁闭即 $V(L)\sim(\text{const})L$（面积律），
   要求理论里有端点在 Wilson 圈上的弦。
5. **对偶**：'t Hooft 算子由规范联络在 $M\setminus\gamma$ 上的奇异行为定义，
   标号由 ${}^L G$ 的表示给出——Wilson 由 $G$，'t Hooft 由 ${}^L G$。
6. **曲面算子**：两种等价构造（模仿 Wilson/'t Hooft；或 4 维规范论 + 2 维 $D$ 上的 $\sigma$-模型），
   好算子需 BRST 不变。三个问题：分类（离散+连续）、其上可挂的线算子、
   以及 2 维里线算子非交换 → **仿射 Hecke 代数**。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。不发布逐字稿；`_local/` 全部 gitignore。

## 闸门记录

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error，0 Overfull |
| `build_manifest.py` + `tools/check_manifest.py` | `RESULT: OK` |
