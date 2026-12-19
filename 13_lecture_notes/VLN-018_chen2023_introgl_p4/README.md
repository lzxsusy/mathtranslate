# VLN-018 · 陈麟 · Introduction to Geometric Langlands Theory（2023-10-17，Lecture 5: Whittaker）

> **PACM 上传第 4 条（队列 V17，seq 23）；录像板书自题“Lecture 5: Whittaker”**。停课两周后的这一讲先复习第四讲，再把 FGKV 存在定理放进经典自守表示、Whittaker 函数、Casselman–Shalika 公式与局部--整体 Whittaker 范畴的图景中理解。**仅自撰中文导读，不是逐字稿**。
>
> **交付**：12 页中文导读 [PDF](notes/VLN-018_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [17 段时间轴](source/timeline.jsonl)＋ [36 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-018 |
| `题名` | *Introduction to Geometric Langlands Theory*，课堂第 5 讲“Whittaker”（2023 秋清华课程） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程；PACM 课程录像页上传第 4 条；黑板自题 Lecture 5: Whittaker |
| `日期` | 2023-10-17（录像画面日期戳；讲者开场说隔了两周，并说周二起换大教室；上一段为 2023-09-28） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.10.17.mp4`；课程主页 <https://windshower.github.io/linchen/teaching/f2023.html> |
| `时长` | 01:18:42（PyAV 实测 4722.24 s ≈ 78.70 min；ASR 有效语音止 4710.7 s，末为收尾；时间轴整数秒 0–4722） |
| `讲义规模` | 录像为**实体黑板手写、无投屏幻灯片**；无对应单讲 deck。只读核对课程讲义（戴文晗记录，2025-08-08 修订，85 页）第 3 章 §3.1–3.6（pp.19–22）；本条目发布 12 页导读、17 段时间轴、36 条术语；838 原始 ASR 段仅本地定位。几何部分讲者明说只给 big picture，§3.7 以后未展开 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（既有术语照库内定译，新词只在本条登记） |
| `提取日期` | 2026-12-19（取流、转写、抽帧、撰写、编译与闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2，CUDA float16，3×约 1800 s 分块，断点续跑）→ 关键帧与课程讲义只读核对（并渲染 pp.21–22 逐式复核）→ XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：838 个原始片段、约 7,492 词只作定位；远场 ASR 对人名、术语、公式误听极多，数学内容按关键帧与官方修订讲义互证后重述；未逐句回听，未做 A 级 30 处逐符号抽核。几何侧只按讲者给出的路线图记录，不冒充已证明 |
| `权利` | PACM 页声明不得商用、未经许可不得转载。本条目只做自撰中文导读、术语、章节时间轴、短小转述与带时间戳出处；**不出逐字稿/英中对照，不转载板书截图**。录像、抽帧、ASR、参考讲义只在 `_local/`（不入仓） |
| `复核` | 2026-12-19：XeLaTeX 两遍 0 error（12 页，0 Overfull/0 Missing character/未定义引用）；`tools/verify_delivery.py` 检查时间轴、术语、386 个时间锚点、隔离与 PDF；与官方修订讲义 §3.1–3.6 只读对照。**仍为 B 级** |

## 这一讲讲什么

这是停课两周后的第五讲，目标是最终证明 **FGKV 定理**：若 $E$ 是曲线上几何不可约局部系统，则存在尖点 Hecke 特征层 $\Aut_E$，且限制到 $\Bun_n$ 每个次数分支仍不可约。讲者先给出几何尖点性：对每个真抛物子群 $P\subsetneq G$，常项函子 $\CT_!=q_!p^*$ 作用为零。整讲分两半：

**经典前半。**把局部系统换成非分歧 Galois 表示 $\sigma$。在球面自守函数上用球面双陪集的特征函数作右卷积，定义经典 Hecke 算子 $T_x^d$；特征函数满足 $T_x^d f=q_x^{d(n-d)/2}\Tr(\wedge^d\sigma(\Frob_x))f$，正是几何 $H_d^n(\mathcal K)\simeq\wedge^dE\boxtimes\mathcal K$ 取迹后的影子。讲者解释几何 Tate 扭使算子纯权零、与 Verdier 对偶相容并保持反常性；数论家常改用 $\gamma_x$ 使 $d=1$ 指数为零，两套只差中心 Tate 平移。随后定义经典尖点积分、回顾 Lafforgue 型存在定理，并说明要固定球面向量的标量、给几何构造典范选择，需要 Whittaker 归一化。

**Whittaker 与 $\rho$-移位。**对极大幂幺子群 $N$ 取泛型特征 $\psi$，$W(ug)=\psi(u)W(g)$ 就是 Whittaker 变换律，即群 $N$ 上的 Fourier 系数。直接取 Laurent 系数 $t^{-1}$ 依赖坐标；讲者用微分形式 $K_x\Omega_x$ 的留数，把群作 $\rho$-移位：$\mathrm{GL}_n$ 的矩阵元 $a_{ij}\in K_x\otimes\Omega_x^{\otimes(j-i)}$，第一上对角线落在 $K_x\Omega_x$，从而可内蕴地取留数，得典范特征 $\Psi_x$。局部 Casselman–Shalika 定理说：对任意谱参数 $\gamma$，存在唯一归一化非分歧 Whittaker 特征函数 $W_{\gamma,x}$；在支配余权 $\lambda$ 上它显式为
\[
W_{\gamma,x}(t_x^\lambda)=q_x^{-\sum_i(i-1)\lambda_i}\Tr(\gamma,V^\lambda),
\]
非支配为零。其范畴化即局部几何 Whittaker–Satake 等价 $\Wh(\dot\Gr_{G,x})\simeq\Rep(\checkG)$。

**整体表示与 mirabolic Fourier 变换。**局部解的限制直积 $W_\sigma=\prod'_x W_{\gamma_x,x}$ 是整体 Whittaker 商上唯一归一化 Hecke 特征 Whittaker 函数。沿 mirabolic 子群 $Q_1=\left(\begin{smallmatrix}\mathrm{GL}_{n-1}&V\\0&1\end{smallmatrix}\right)$ 作左平均／Fourier 变换，给出 Whittaker 空间与 mirabolic 商上尖点函数的同构 $\phi$；Piatetski-Shapiro–Shalika 自守性定理保证 $\phi(W_\sigma)$ 实际左 $G(F)$-不变，于是得到尖点 Hecke 特征函数 $f_\sigma$。讲者强调只剩“从 $Q_1(F)$-不变升到完整 $G(F)$-不变”这一步，而它正是几何方法要接住的地方。

**几何后半（路线图）。**局部 Whittaker 范畴沿 $X$ 作手征同调/因子分解同调，左侧是整体 Whittaker 数据的层论替代，右侧对应谱侧 $\operatorname{QCoh}(\LocSys_{\checkG})$。$\mathrm{GL}_n$ 的几何 Whittaker 展开把整体 Whittaker 范畴送向 mirabolic 尖点层；把 $\Bun_G$ 上尖点层与此侧比较本质像，就是范畴化几何 Langlands 的图景（需适当处理可约/受限谱点）。从局部系统 $\sigma$ 的谱侧摩天层 $\delta_\sigma$ 出发，经 Whittaker 侧再下降到 $\Bun_G$，若成功便是 $\Aut_E$：这就是 FGKV 的现代解读。讲者坦言 FGKV 年代只能用以正则截面替代泛型截面的 ad hoc 有限型模型，现代同调方法才使原图景可被直接处理。几何部分只是 big picture，精确定义与证明留待后续课程。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-018_讲义导读_v1.pdf](notes/VLN-018_讲义导读_v1.pdf) | **主交付**：12 页 A4 自撰中文导读；元数据卡、导读、七步论证线、八个主题小节（每节设问）、伏笔/问答、术语表、17 段时间轴、方法与可信度、讲次与时长核验、参考文献 |
| [notes/main.tex](notes/main.tex) | XeLaTeX/ctexart 同步源；讲者观点用 `[t=hh:mm:ss]` 标注，超出录像的规范化记号/后续章节以“整理者按”区分 |
| [source/timeline.jsonl](source/timeline.jsonl) | 17 行主题时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`；整数秒首尾相接 0–4722，含问答与几何路线各阶段 |
| [source/terms.tsv](source/terms.tsv) | 36 条术语：`id,en,lang,zh,level,status,basis,t_first,source`；23 条引用库内 `TERMS.tsv` 既有行，13 条标“新词待裁定”仅本条登记，不改全局表 |
| [tools/README.md](tools/README.md)、`tools/*.py` | 探形态、抽帧、ASR（Windows CUDA DLL 注入）、转写整理、交付自检；路径走环境变量，无本机绝对路径 |
| `.gitignore` | 排除 `_local/`、LaTeX/Python 中间产物、模型权重 |

`_local/` 本机留有录像 203,896,782 B、原帧、只读讲义文本/渲染参考页、838 段 ASR；均不入仓。`source/` 只发布时间轴、术语，没有 ASR 原文或英中对照。

## 闸门与自检（2026-12-19）

- XeLaTeX 两遍（jobname `VLN-018_讲义导读_v1`）：0 error，输出 12 页 A4；无 Overfull、Missing character、undefined reference；已用 `latex_look` 实看渲染页。
- `python tools/verify_delivery.py`：检查时间轴连续 0–4722、17 个 cite 均落在段内且正文 386 个时间锚点合法；36 条术语 ID/来源/库内对齐/新词无重名；`_local/` 未跟踪且忽略；PDF 头、页数、日志一致。结果见该脚本输出。
- 仓库级 `make_stats.py --check`、`python tools/check_numbers.py`、`python build_manifest.py`、`python tools/check_manifest.py`：本轮收尾实测结果记录于提交与交接汇报；若因他人未提交改动或 HEAD 未同步失败，如实记录，不替他人 `--write` 全仓、不改 `kb/`、`08_source_code/`、`datasets/`、`site/`、`plugins/`。

## 已经知道的口径与边界

1. **B 级、非逐字稿。** PACM 权利口径只允许自撰中文导读；`[t=hh:mm:ss]` 是录像容器时间，不是右下墙上日期钟，也不是逐字引文。ASR 仅本地定位，不发布。未逐句回听，未做 A 级 30 处系统逐符号核验。
2. **ASR 误听极多。** large-v3 把 Whittaker 读成“V. Tucker/retiker/take-engine/typical”，cuspidal 读成“capital/hospital”，Casselman–Shalika 读成“Kashima-Schnakel”，mirabolic 读成“miraculous/mirror-phonic”，chiral homology 读成“trial homogeneity”，Frobenius 读成“flobbiness”，Tate 读成“take/tape/tip”，Lafforgue 读成“Laforgue/the book”等。导读以黑板关键帧与 2025-08-08 修订讲义 §3.1–3.6 互证重述，不用 ASR 字面充当公式、人名或逐字引文。
3. **经典前半可核，几何后半是图景。** Casselman–Shalika、整体 Whittaker 与 mirabolic 展开的精确公式按讲义 pp.20–22 核对；最后十分钟讲者反复说“只给 big picture/没有时间给精确定义”，$\delta_\sigma$ 的下降、手征同调、$\operatorname{QCoh}(\LocSys_{\checkG})$ 的导出/受限版本均未在课堂严格定义或证明。讲义 §3.7–3.10 的 generic reduction、退化特征、迭代 Fourier 变换、凝聚层紧化课堂未展开，本条目没有把它们写成已讲。
4. **讲次错位。** 队列 V17 的“第 4 讲”指上传第 4 条（2023-10-17）；录像自题 Lecture 5。上次课已于 2023-09-28 说明停课两周、10 月 17 日换入 Whittaker，见 [VLN-017](../VLN-017_chen2023_introgl_p3/)。
5. **术语不回写全局。** 新术语只在 `source/terms.tsv` 登记“新词待裁定”，库内既有术语只引用不改既有行。
6. **今晚两单元时长。** 第一单元 VLN-017 实测 5609.80 s ≈ 93.50 min；本单元 4722.24 s ≈ 78.70 min；合计 10332.04 s ≈ 172.20 min ≤180 min，均为实体黑板中文导读（B 级，无逐字稿）。

## 复现与引用

命令、依赖与环境变量见 [tools/README.md](tools/README.md)。交付自检在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*, Lecture 5: Whittaker（2023 秋，清华大学），PACM 录像 `2023.10.17.mp4`，2023-10-17。中文导读：数译仓库 **VLN-018**（v1.0，2026-12-19，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书与公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
