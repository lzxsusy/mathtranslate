# VLN-014 · Andrew Neitzke · Introduction to wall-crossing, in physics and differential equations

> 2013-11-07，IHES，3e Séminaire Itzykson。两小时七分的穿墙报告：从 BPS 态与余维一墙，到二次微分特殊轨线、Kontsevich–Soibelman 公式、Higgs 丛／精确 WKB／阿贝尔化，再到高秩谱网络。
>
> **交付：** 17 页中文译讲本 [PDF](notes/VLN-014_穿墙现象导论_中译讲记_v1.pdf)（源 [main.tex](notes/main.tex)）＋ **227 块英中对照语料** [JSONL](source/VLN-014_en_zh.jsonl)／[可读版](source/VLN-014_en_zh.md)／[中文全译稿](source/VLN-014_zh_全译.md)＋[50 条术语](source/terms.tsv)／[47 段时间轴](source/timeline.jsonl)。**质量等级 B（待校）**。

## 元数据卡（规程 24 §4 的 14 字段）

| 字段 | 值 |
|---|---|
| `id` | VLN-014 |
| `题名` | Introduction to wall-crossing, in physics and differential equations（穿墙现象导论：物理与微分方程中的 BPS 不变量） |
| `讲者/机构` | Andrew Neitzke / University of Texas at Austin（开场画面与 TIB 档案） |
| `场合` | 3e Séminaire Itzykson: *Wall-crossing in Hitchin integrable systems*；IHÉS |
| `日期` | 2013-11-07（录像总标题卡“Jeudi 7 novembre 2013 à l'IHÉS”；CARMIN 录影日 07/11/2013，出版 2013-11-20） |
| `来源` | Bilibili `BV18Ka1eEEcN`，p1，cid 500001640831386，用户转载 2024-08-07；原始档案 TIB AV-Portal DOI [10.5446/17056](https://doi.org/10.5446/17056) |
| `时长` | 02:07:37.08（PyAV 视频流 7657.08 s；音频 7657.407 s；B 站/CARMIN 圆整 02:07:38） |
| `讲义规模` | 报告厅固定机位、投影＋黑板混合，**未获得与录像逐页对应的完整 deck**；作者官网只有 2011 年 19 页旧文字讲义（非本 deck）。回帧精读 18 处关键帧（见 [review_notes](source/review_notes.md)）；语料按句聚合为 **227 块** |
| `语言` | 投影与音轨均英语；讲解正文简体中文，公式保留讲者记法 |
| `提取日期` | 2026-12-18 |
| `工具链` | Bilibili DASH / PyAV 19.1 / faster-whisper large-v3 (CTranslate2 4.9, CUDA float16, beam 5) / TIB medium.en 仅内部互校 / PIL 联系表 / XeLaTeX+ctex / 人工读图与中译 |
| `质量等级` | **B（可用待校）**：全程 2744 段 large-v3 转写，20,164 词；全文中译；18 处关键帧核读；未逐句人工听校，未达 A 级 30 处系统公式核对 |
| `权利` | 原始档案页明示 **CC BY 3.0 Unported**，署名 Andrew Neitzke／IHÉS。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；原文公式与短句归原作者。`_local/` 内录像、音轨、帧、ASR 草稿、旧讲义 PDF 不入库 |
| `复核` | 2026-12-18，lead 自检：底本互证、关键帧 18 处、术语对齐仓内 TERMS；详见下文“校订与已知边界” |

## 这份讲记讲了什么

穿墙初看像一个恼人的技术例外：你本来在数一个以为不随参数改变的量，仔细看它却是分段常数，跨过余维一的墙会跳。Neitzke 的说法相反：跳变本身有极强结构。报告的具体路线是：

1. **物理动机**：稳定粒子→BPS 态→按电荷格分次的整数指标 \(\Omega(\gamma)\)。二维有 Cecotti–Vafa，四维有 Seiberg–Witten 纯 \(N=2\) 超 Yang–Mills；一般情形由广义 Donaldson–Thomas 不变量与 KS 公式把握。
2. **几何实现**：四维 \(A_1\) Hitchin 系统的底空间 = 带固定极点的二次微分 \(\varphi_2\)。相位 \(\vartheta\) 的叶状结构在单零点处三叉；零点发出的轨线组成**谱网络**。两端都落在零点的轨线是特殊轨线：连接不同零点的**鞍连接**计 \(+1\)，回到同零点的**闭轨**环带计 \(-2\)。
3. **计数与例子**：谱曲线二重覆叠 \(\Sigma(\lambda^2=\varphi_2)\)；电荷 \(\gamma\in H_1(\Sigma,\mathbb Z)\)；周期 \(Z_\gamma=\oint_\gamma\sqrt{\varphi_2}\) 决定临界相位。报告放了三段动画：\(z^2-1\) 的首次改接；\(z^3-z\to z^3-1\) 使 \(\Omega(\gamma_1+\gamma_2):0\to1\)；圆柱上加常数项，把两个 \(+1\) 变成无穷塔加中间 \(-2\)。
4. **普适代数公式**：\(T=\operatorname{Hom}(\Gamma,\mathbb C^\times)\)，\(\mathcal K_\gamma:X_{\gamma'}\mapsto X_{\gamma'}(1-\sigma(\gamma)X_\gamma)^{\langle\gamma,\gamma'\rangle}\)。沿 \((\varphi_2,\vartheta)\) 图中任意可缩闭路的有序乘积为恒等；等价地，墙两侧按中心荷相位排列的乘积相等。\(\langle\gamma_1,\gamma_2\rangle=1\) 给五边形恒等式；相交数 \(2\) 给两个无穷乘积夹 \(\mathcal K_{\gamma_1+\gamma_2}^{-2}\)。
5. **为何成立**：用 Higgs 丛 \((E,\phi)\)，\(\varphi_2=\operatorname{Tr}(\phi^2)\)；Hitchin 方程/Twistor 族的平坦联络 \(\nabla(\zeta)=\phi/\zeta+D+\phi^\dagger\zeta\)。朴素 WKB 形式级数因绕分支点会交换特征值而必发散；半平面内存在真正渐近解，但沿 Stokes 线跳跃；这些 Stokes 线正是谱网络。固定闭路的迹有精确展开 \(\operatorname{Tr}R_{\nabla(\zeta)}(\rho)=\sum_{\gamma\in\Gamma}\widetilde\Omega(\rho,\gamma)\mathcal X_\gamma(\zeta)\)，\(\mathcal X_\gamma\) 是谱曲线上阿贝尔联络的和乐。沿墙切开粘合→同一个 \(\mathrm{SL}_2\) 联络的不同阿贝尔化坐标相差 \(\mathcal K_\gamma\)；绕参数空间一圈原联络单值不变，于是得到 KS 公式。
6. **高秩与开放问题**：把 \(\varphi_2\) 换成秩 \(K\) 的 Higgs 特征值/\(K\) 重谱曲线；\(ij\)-轨线相撞必须生出 \(ik\)-轨线。有限退化子网络可有三叉树（贡献 \(+1\)）、更复杂的树/接环；SL\(_3\) 圆柱的奇异退化给出成倍数的快速增长序列 \(3,-6,18,-84,465,-2808,\dots\)，与相交数 \(3\) 的 KS 展开一致。讲者在问答中澄清：证明用到 Hitchin 族的 \(\zeta\leftrightarrow\zeta^{-1}\) 特殊对称；最典范的阿贝尔数据是绕分支点有 \(-1\) 扭转的平坦联络，消去它才出现 \(\sigma\) 符号；迹展开精确，但 \(\mathcal X_\gamma\) 在 \(\zeta=0\) 的级数仍发散。

完整论证、公式编号、三个例子的逐步说明、术语与逐段时间轴见 **中文译讲本 PDF**。PDF 是通顺自洽的中文重述与校注，不是逐字稿；若要核对讲者每句口语，请看全译语料并回原录像。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-014_穿墙现象导论_中译讲记_v1.pdf](notes/VLN-014_穿墙现象导论_中译讲记_v1.pdf) | **主交付**，17 页，XeLaTeX/ctex 成品；与 `main.tex` 同步 |
| [notes/main.tex](notes/main.tex) | 可独立编译的中文讲记源码：11 节、编号公式、时间锚点、47 行时间轴、50 条术语表 |
| [source/VLN-014_en_zh.jsonl](source/VLN-014_en_zh.jsonl) | **227 条**机器可读英中对照，每行 `id,t_start,t_end,frame,en,zh,source_tier`；`en` 是未校 ASR、`zh` 是校译 |
| [source/VLN-014_en_zh.md](source/VLN-014_en_zh.md) | 同一语料的人读版：每块时间范围、ASR 英文、中文译段 |
| [source/VLN-014_zh_全译.md](source/VLN-014_zh_全译.md) | 按时间顺序的连续中文全译稿，含现场口语与问答标记 |
| [source/terms.tsv](source/terms.tsv) | 50 条术语（英文／中文／仓内编号或状态／说明），含易混的穿墙、二次微分、Higgs 丛、WKB、Stokes、\(\mathcal K_\gamma\)、\(\widetilde\Omega\) |
| [source/timeline.jsonl](source/timeline.jsonl) | 47 段主题时间轴（`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`），覆盖 0–7657 s |
| [source/metadata.json](source/metadata.json) | 权威元数据、来源链、许可、ASR 统计、质量口径 |
| [source/review_notes.md](source/review_notes.md) | 底本互证、18 处关键帧核读表、校订台账与已知边界 |
| [tools/](tools/) | `fetch.py`、`grab.py`、`scan_slides.py`、`asr.py`、`paths.py`、`verify_delivery.py`；步骤见 [tools/README.md](tools/README.md) |
| `.gitignore` | 排除 `_local/`、LaTeX 中间文件、Python 缓存、模型权重 |

`_local/`（不入库）留有：两路 DASH 媒体、raw large-v3 `v3.json/.srt`、探测与核读抽帧、指纹 `scan_step2.npz`、TIB 公开自动字幕的本地副本、作者 2011 PDF 及渲染页。它们可由 `tools/` 重建或从原始档案重新取得。

## 校订与已知边界（请先读）

- **投影稿当场更正**：相交数 \(2\) 的无穷乘积，00:56:29 帧与作者 2011 PDF 第 5 页印 \(n=1\)；01:00:37 讲者接受听众纠错，明确说应从 \(0\) 到无穷。两套 ASR 均确认，本讲记式 (5.8) 用更正版并在脚注标原貌。其他按录像口述而非旧讲义处，正文用注说明。
- **ASR raw 不等于校译文**：`en` 保留 large-v3 错听（如 Davide Gatto、neurosymmetry/hypercaler 等）；`zh` 据第二听写、语境与画面校正后翻译。这是 B 级双语语料，不是经讲者审定的官方字幕。若干听众交叠插话无法辨清，标〔听不清〕，不猜成定理。
- **没拿到 2013 实际 deck**：官网 `ihes-wallcrossing.pdf` 是 2011-11-12 的 19 页旧文字稿，内容有不同（并非 2013 投影），只作公式与人名旁证。本讲记不声称逐页复制投影。
- **高秩部分是进行中工作**：讲者用 seems/we hope/so far don't know 等措辞；正文保留，未把猜测写成定理。\(3,-6,18,\dots\) 是画面原文摘录，非我们补算的新结果。
- **不是 A 级**：未逐句人工回听；18 处关键帧中并非每处都是公式；未做 30 处系统逐符号核对。元数据、PDF 页眉与 README 均统一 B。术语 T2148 的候选“穿墙”为本栏统一译名，旧仓库笔记的“墙穿越”在术语表注明。

## 权利与引用

原始档案 TIB AV-Portal DOI [10.5446/17056](https://doi.org/10.5446/17056) 标注 **CC Attribution 3.0 Unported**；署名 Andrew Neitzke／IHÉS。建议引用格式：

> Andrew Neitzke, *Introduction to wall-crossing, in physics and differential equations*, 3e Séminaire Itzykson, IHÉS, 2013-11-07. 中文译讲整理：数译仓库 VLN-014（v1.0, 2026-12-18）。

本条目与正式语料隔离，属 `13_lecture_notes` 视频语料实验。自产中文文本、术语、时间轴、脚本可按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0）使用；引用的英文原话、公式与幻灯片内容版权归原作者，均带时间锚点。原始录像/音轨/帧/未校 ASR 不发布。若权利人提出调整，按 `04_playbook/24` §9 处理。
