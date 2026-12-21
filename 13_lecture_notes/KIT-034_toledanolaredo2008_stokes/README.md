# KIT-034 · Toledano Laredo 2008 · Stability conditions and Stokes matrices

KITP 2008 迷你项目《Gauge Theory and Langlands Duality》讲次（P1 骨架），与 Tom Bridgeland 合作。

| 项 | 值 |
|---|---|
| 讲者 | Valerio Toledano Laredo |
| 日期 | 2008-08-05 |
| 时长 | 01:21:20 |
| 形态 | 黑板 / 讲者手写讲义（13 页扫描，无文字层） |
| 产物 | `notes/main.tex` + `notes/KIT-034_讲义笔记_v1.pdf`、`source/KIT-034_timeline.jsonl`、`source/terms.tsv`（12 条）、`source/KIT-034_cards.jsonl`（9 张） |

## 内容

Bridgeland 稳定性条件 $(Z,\mathcal P)$（公理、HN 性质、$\operatorname{Stab}(\mathcal D)$ 与定理）；
Hall 代数与 Reineke 的 HN 观察；irregular 联络 $\nabla=d-(z/t^2+f/t)dt$、Stokes 射线与 Stokes 因子；
Stokes 矩阵 $S_+$ 与三个等价条件；Stab/Hall/ODE 对照词典；Joyce 生成函数与 Stokes 矩阵的主定理；
变 $Z$ 给出的 wall-crossing 方程（Jimbo–Miwa–Ueno、Boalch、Gaiotto–Moore–Neitzke）。

## 口径

`[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（节内各条共用）。
不发布逐字稿；`_local/` 与 `source/asr.*` 不入库。页面渲染用 `tools/pages_pdftoppm.py`
（当夜环境缺 `fitz`）。另对 `tools/asr.py` 的 CUDA DLL 路径做了最小修补（加入 user site-packages，
因 cublas64_12.dll 在 user site 下未被 glob 到），仅影响本地转写。
