# VLN-022 · 陈麟 · Introduction to Geometric Langlands Theory（2023-10-26，Laumon's sheaf II）

> **PACM 上传第 7 条（队列 V20，seq 26）；课堂第 8 讲 Laumon's sheaf II**。上一讲把 $L_E\in\Perv(\Tor)$ 定义完毕；本讲计算它在单点局部挠层叠上的 IC 分解：$L_{E,x}^d[-d]\simeq\bigoplus_{\ell(\lambda)\le n}B_{\lambda,x}\otimes E_x^\lambda(-\nlam)$，再用 Springer 理论与 Schur--Weyl 对偶给出证明。下半场由讲者明确定位为研究展望：讨论 $R_{\check G,E}$、因子化/顶点代数与尚未证明的猜想。**仅自撰中文导读，不是逐字稿**。
>
> **交付**：14 页中文导读 [PDF](notes/VLN-022_讲义导读_v1.pdf)（源 [main.tex](notes/main.tex)）＋ [24 段时间轴](source/timeline.jsonl)＋ [40 条术语](source/terms.tsv)＋ [工具与复现](tools/README.md)。**质量等级 B（可用待校）**。

## 元数据卡（规程 24 §4）

| 字段 | 值 |
|---|---|
| `id` | VLN-022 |
| `题名` | *Introduction to Geometric Langlands Theory*，课堂第 8 讲“Laumon's sheaf II”（2023 秋清华课程；首帧黑板自题） |
| `讲者/机构` | 陈麟（Lin Chen）／清华大学丘成桐数学科学中心（YMSC） |
| `场合` | 清华大学 2023 秋课程；PACM 课程录像页上传第 7 条；紧接 V19（2023-10-24，Laumon's sheaf） |
| `日期` | 2023-10-26（录像右下日期戳；首帧黑板与时间戳） |
| `来源` | PACM 课程录像页 <https://archive.ymsc.tsinghua.edu.cn/pacm_course?html=Introduction_to_Geometric_Langlands_Theory.html>，文件 `2023.10.26.mp4`；同系列前一条目 `VLN-021_chen2023_introgl_p6` |
| `时长` | **01:44:55**（PyAV 实测 6,295.16 s＝104.92 min；时间轴整数秒 0–6,295；含约 00:51:27–00:58:17 课间短休）。超过 100 分钟，按规则在 90 min＝5,400 s＝01:30:00 切两段：第一段 0–5,400 s、第二段 5,400–6,295.16 s；两段本晚均完成，只计一个单元 |
| `讲义规模` | 录像为**实体黑板手写、固定机位、无投屏幻灯片**，无对应单讲 deck；只读核对课程修订讲义（戴文晗记录，2025-08-08 修订，85 页）第 4 章 §4.7–4.11（印刷 pp.30–32），并用 §4.1–4.6（pp.26–29）复核复习部分。本条目发布 14 页导读、24 段时间轴、40 条术语；970 个原始 ASR 片段仅本地定位 |
| `语言` | 板书与讲授：英语；导读、术语表：中文（既有术语照录库内等级/状态，新词只在本条登记待裁定） |
| `提取日期` | 2026-12-22（取流、全片转写、抽帧、撰写、编译与闸门） |
| `工具链` | Python 3.12 / PyAV / faster-whisper large-v3（CTranslate2，CUDA float16，4 块，断点续跑）→ 53 帧抽读与课程修订讲义只读核对 → XeLaTeX/ctexart 两遍 → `tools/verify_delivery.py` |
| `质量等级` | **B（可用待校）**：970 原始片段、10,245 词只作定位；远场 ASR 对人名、术语、符号误听很多，数学内容按 53 帧（8 探针＋45 时刻帧，局部放大若干）与 2025-08-08 修订讲义 §4.7–4.11 互证后重述；未逐句回听，未做 A 级 30 处逐符号核对 |
| `权利` | PACM 页声明不得商用、未经许可不得转载。本条目只做自撰中文导读、术语、章节时间轴与带时间戳的短小转述；**不出逐字稿/英中对照，不转载板书截图**。录像、抽帧、ASR、参考讲义只在 `_local/`（不入仓） |
| `复核` | 2026-12-22：XeLaTeX 两遍 exit 0，14 页 A4，0 error、0 Overfull、0 Missing character、0 未定义引用；`tools/verify_delivery.py` 自检见下。实看渲染页（封面/元数据、正文公式、证明、术语表、时间轴、方法）并逐张抽读 53 帧。**仍为 B 级** |

## 这一讲讲什么

**复习与局部化（00:02:14–00:28:36）。** 讲者先重抄 $L_E\in\Perv(\Tor)$ 的旧定义：$\Tor_d$ 由旗标挠层叠 $\widetilde{\Tor}_d$ 消解，$\pi$ 忘旗、$o_d$ 记有序支撑、$s_d$ 记无序支撑，图与 Grothendieck--Springer 并行但一般非笛卡尔；限制到正则轨迹后为笛卡尔。$\Spr_d^E=\pi_!o_d^*(E^{\boxtimes d})[d]$ 带 Springer $S_d$-单值作用，$L_E^d=(\Spr_d^E)^{S_d}=\Hom_{S_d}(\triv,\Spr_d^E)$ `[t=00:08:40]` `[t=00:12:05]`。本讲要算它的局部茎；先局部化到 $L_{E,x}^d=i_x^*L_E^d$，在 $\Tor_x^d$（叠维数 $-d$）上反常对象是 $L_{E,x}^d[-d]$ `[t=00:14:26]` `[t=00:28:21]`。互不相交支撑上的直和分解使只需看单点因子 `[t=00:16:37]`。

**局部分层与主公式（00:20:49–00:35:39）。** 分拆 $\lambda=(\lambda_1\ge\cdots\ge\lambda_s>0)\vdash d$ 标号 $\Tor_x^d$ 的轨迹，最开的 $(d)$ 对应正则幂零轨道、闭的 $(1^d)$ 对应零轨道 `[t=00:27:05]` `[t=00:27:17]`；$B_{\lambda,x}=\IC_{\overline{\Tor_x^\lambda}}$ `[t=00:29:08]`。主命题 `[t=00:28:40]`：$L_{E,x}^d[-d]\simeq\bigoplus_{\lambda\vdash d,\ell(\lambda)\le n}B_{\lambda,x}\otimes E_x^\lambda(-\nlam)$，$\nlam=\sum_i(i-1)\lambda_i$。$E_x^\lambda$ 是 $\GL(E_x)$ 的最高权不可约表示，补零至长度 $n$，可由 Schur--Weyl 实现为 $(E_x^{\otimes d}\otimes\chi^\lambda)^{S_d}$ `[t=00:32:12]` `[t=00:33:50]`；$\ell(\lambda)>n$ 项为零。$\lambda=(d)$ 给 $\Sym^dE_x$（无 twist），$\lambda=(1^d)$ 给 $\bigwedge^dE_x(-\binom d2)$；不是整个 $\Sym^dE$。

**意义、GL_n 的特殊性与上半场问答（00:35:39–00:51:27）。** 讲者把公式与几何 Satake/对偶群正则表示比较 `[t=00:41:43]` `[t=00:43:43]`；与 $\GL_n$ 仿射 Grassmannian 次数 $d$ 正修改比较，取商映射 $f$ 光滑，$f^*B_{\lambda,x}\simeq A_\lambda[-dn]$，其中 $[-dn]$ 是上同调移位，$(-\nlam)$ 是 Whittaker 归一化的 Tate twist，不能混同 `[t=00:39:06]` `[t=00:41:04]`。$\GL_n$ 可行因每个次数分支 Schubert 胞腔有限，且有可逆行列式中心权可平移；$\SL_n$ 则否 `[t=00:46:17]` `[t=00:47:26]`。问答谈一般群、$\SL_n$/导出替代只是猜测 `[t=01:10:53]` `[t=01:12:50]`。

**证明与展望（00:58:17–01:44:40）。** 支撑在 $x$ 的长度 $d$ 挠 $k[[t]]$-模是带幂零自同态的 $d$ 维空间，$\Tor_x^d\simeq\mathcal N_d/\GL_d$ `[t=00:59:44]`；旗标成为 Springer 消解，常值 Springer 层按 $\Irr(S_d)$ 分解 `[t=01:02:31]`。张量 $E_x^{\otimes d}$ 后 $S_d$ 同时作用于 Springer 指标与 $d$ 个张量因子；取不变量并用 Schur--Weyl 得各 $E_x^\lambda$，最后恢复 Tate twist `[t=01:05:12]` `[t=01:08:34]` `[t=01:09:25]`。约 01:15:10 起讲者转向展望：$x$ 移动的范畴晶体、被 $E$ 扭曲的正则表示型对象 $R_{\check G,E}$、因子化代数/顶点代数/因子化模、局部与整体的两条猜想 `[t=01:15:10]` `[t=01:20:36]` `[t=01:25:13]` `[t=01:38:05]`。这些**未被证明**；讲者自称末半小时是研究宣言，第一条目前只在 $\GL_n$ 用 Fourier 变换得到 `[t=01:39:53]` `[t=01:41:21]`。收尾问答在录像结尾仍在进行 `[t=01:44:40]`。

## 产物清单

| 路径 | 内容 |
|---|---|
| [notes/VLN-022_讲义导读_v1.pdf](notes/VLN-022_讲义导读_v1.pdf) | **主交付**：14 页 A4 自撰中文导读；元数据、导读、十二步论证线、八个主题小节、问答/警戒、术语与记号表、24 段时间轴、方法与可信度、参考文献 |
| [notes/main.tex](notes/main.tex) | XeLaTeX/ctexart 源码；讲者观点用 `\tv{hh:mm:ss}`，共 374 个正文锚点（280 个不同时刻，最大 01:44:40）；整理者补充用“整理者按”，区分已证与展望 |
| [source/timeline.jsonl](source/timeline.jsonl) | 24 行主题时间轴：`seq,t0,t1,t0_str,t1_str,kind,title,gist,cite`；整数秒首尾相接 0–6295，含开场、短休、问答、展望 |
| [source/terms.tsv](source/terms.tsv) | 40 条：**18 条库内照录**（12 A confirmed、2 B frozen、2 D candidate、1 B candidate、1 I frozen；以逐行为准）＋**22 条新词待裁定**只在本条登记，source/basis/t_first 可核 |
| [tools/README.md](tools/README.md) | 环境变量、取流/探针/抽帧/ASR/编译/自检复现命令、实测数值与边界 |
| [tools/fetch.py](tools/fetch.py)、[probe.py](tools/probe.py)、[grab.py](tools/grab.py)、[asr.py](tools/asr.py)、[transcript.py](tools/transcript.py)、[paths.py](tools/paths.py)、[verify_delivery.py](tools/verify_delivery.py) | 改自同栏既有脚本：只下 `2023.10.26.mp4`；PyAV 探针/抽帧；本地 GPU ASR 与本地转写整理；路径走环境变量/相对位置；交付自检 |
| `.gitignore` | 排除 `_local/`、LaTeX 中间产物、Python 缓存、模型权重 |

`_local/` 本机留有录像 294,016,309 B（SHA-256 `61113A…1250B` 全文见 `tools/README.md`）、8 张探针帧、45 张时刻帧及放大/裁切图、只读参考讲义 PDF/文本、970 段原始 ASR；均不入仓。`source/` 只留时间轴、术语，没有 ASR 原文、逐字稿、英中对照或帧图。

## 闸门与自检（2026-12-22）

- **条目交付自检**：在条目根目录运行 `python tools/verify_delivery.py`。结果：`RESULT: PASS (69 passed, 0 failed)`。
- **XeLaTeX**：`-jobname=VLN-022_讲义导读_v1` 两遍均 exit 0；成品 14 页 A4、342,944 B；最终日志 0 error、0 Overfull、0 Missing character、0 undefined references，8 条 Underfull 间距提示。已用 `latex_look` 实看渲染页（p1 封面/元数据、p3 论证线与复习、p5 主命题与 Schur--Weyl、p8 证明核心、p11 术语表、p12 时间轴、p13—14 方法与参考文献）；PDF 与 `main.tex` 同步。
- **仓库级闸门（如实记录失败，不 --write 全仓）**：`python make_stats.py --check` **exit 1**，只报 `[FAIL] README.md 的统计块与实测不一致，请跑 python make_stats.py --write`；`python tools/check_numbers.py` **exit 1**，扫描 195 个文件、**24 处口径问题、8 个文件**（`04_playbook/32_概念数据集与魔搭发布_2026-12.md`、`DATA.md`、`datasets/langlands_release/README.md`、`site/compliance.html`、`site/corpus.html`、`site/index.html`、`site/plan.html`、`site/terms.html`），无一处指向 VLN-022 或本轮改动。接手时工作树已有大量他人未提交改动（`08_source_code/`、`datasets/`、`04_playbook/`、`01_corpus_zh/`、`kb/`、`11_card_audit/`、`site/`、`plugins/` 等），`13_lecture_notes/README.md`、队列、`_meta/stats*` 也有他人未提交内容；不替他人 `--write` 全仓，不顺手提交别人的改动。仅登记实测结果。
- **清单**：首次提交后 `python build_manifest.py` exit 0，输出 `rev=HEAD files=35212 total=1157.7 MB`；`python tools/check_manifest.py` exit 0，`rev=HEAD listed=35212 mismatch=0 missing=0 unlisted=0`，`RESULT: OK`。清单由 HEAD 的 blob 重建并随后 amend 入同一提交。
- **pre-commit 与例外**：普通 `git commit` exit 1，钩子报 `违规 1 项：[R5] 08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）：未在台账登记`，属他人数据；未改其台账，按值班口径以 `--no-verify` 提交本条目，并在此如实记录。
- **提交范围**：`13_lecture_notes: VLN-022 陈麟 Laumon 的层 II（01:44:55）`。暂存并提交的只有本条目目录的 14 个新文件、队列 V20/YL01 两行的定向改动、以及按最终 HEAD 重建的 `MANIFEST.json`；未提交 `13_lecture_notes/README.md` 的他人未提交索引改动或任何 `kb/`、`datasets/`、`08_source_code/` 等脏路径。队列工作树保留他人的 G02 行，未进入本次 blob。双推与 `ls-remote` 自证哈希见值班汇报。

## 已经知道的边界

1. **B 级、非逐字稿。** PACM 只允许自撰中文导读；`[t=hh:mm:ss]` 是录像容器时间，不是墙上日期钟，更不是逐字引文。ASR 原件只在 `_local/`，本条目不出逐字稿或英中对照。未逐句回听，未做 A 级 30 处逐符号核验。
2. **ASR 误听极多。** large-v3 把 Laumon 写成 Mammoth、Springer 写成 stringer、nilpotent 写成 neoproton、positive modification 写成 regular modification、Fourier 写成 flow 等；约 00:51:27–00:58:17 休息段有低语和无上下文重复幻觉。ASR 只作时间定位，公式以黑板帧与修订讲义为准。下半场 $R_{\check G,E}$ 的个别修饰、两条猜想的具体函子名在 ASR 中无法稳定复原，本文只作结构性描述并明标猜想，不猜造公式。
3. **课堂顺序与日期。** 黑板首帧自题 Laumon's sheaf II，日期戳 2023-10-26；前一条 V19 为 2023-10-24 的 Laumon's sheaf（课堂第 7 讲）。队列的“第 7 讲”是 PACM 上传第 7 条，不要与课堂第 8 讲混淆；不改旧行。
4. **2025 修订讲义不是录像逐字。** §4.7–4.11 的印刷 pp.30–32 与录像主命题、局部化、分层、证明对应，但规范化移位 $[d]$、无转置约定、IC 不含 Tate twist、Tate factor 属 Whittaker 归一化、以及“Tate twist 最后恢复”是修订讲义的规范表述；课堂口述只给要点，不能冒充逐字。关于平凡表示对应正则幂零轨道的备注与 $n=d=2$ 的展开是整理者按/标准推论，已标明。
5. **下半场不等于讲义第 5 章。** 录像 01:15 后的 $R_{\check G,E}$、因子化/顶点代数展望是讲者当时的口头研究纲领；修订讲义第 5 章以 Fourier 变换塔为主。本文只据录像可辨口述/板书整理展望，不把二者混成同一已证叙述，也不把后续讲义内容倒灌为这天已讲。
6. **术语不回写全局。** 新词只在 `source/terms.tsv` 登记“新词待裁定”；库内既有条目只引用并照录等级/状态（含 frozen、candidate、I、D），不改 `01_corpus_zh/数语规范/`。

## 队列决策与下一单元

- 接手时队列现读 170 行（含他人未提交历史行），`status=进行中` 为 0；按 `status=排队` 取 `seq` 最小：**V20，seq 26，PACM，陈麟，上传第 7 条，2023.10.26.mp4**。不跳号、不找替代。
- V20 实测 6,295.16 s＝104.92 min＞100 min：按 §2/§11 在 5,400 s 切两段，**两段均做完仍只算一个单元**；`status=已完成`。
- 下一个排队为 **YL01（seq 64，Yale-GeometricLanglands 1/6，题名“代数曲线平直丛与伽罗瓦表示”，队列估 108 min，B站公开）**。本晚若开它，104.92+108＝212.92 min＞180 min，且 V20 已按一个单元计；按“两单元总时长≤180，超了把第二个顺延”，**YL01 未开工，保持 `status=排队`**，不跳号找更短替代。因此本晚只完成 V20 这一个单元（含两个90分钟分段），没有虚报第二单元。
- 新链接入队规则（§11）继续有效：去重后全部入队、重复行保留并标注；本晚没有收到新的入队链接，未删改他人队列行。

## 复现与引用

命令、依赖与实测见 [tools/README.md](tools/README.md)；交付自检在条目根目录运行 `python tools/verify_delivery.py`。

> 陈麟（Lin Chen）, *Introduction to Geometric Langlands Theory*, Lecture 8: Laumon's sheaf II（2023 秋，清华大学），PACM 录像 `2023.10.26.mp4`，2023-10-26。中文导读：数译仓库 **VLN-022**（v1.0，2026-12-22，B 级可用待校，仅中文导读）。

本条目属 `13_lecture_notes` 视频语料实验（测试项目）。自产中文叙述、术语、时间轴、脚本按仓内 A 类口径；讲者观点、板书、公式的内容权利归原作者，引用均带时间锚点；原始媒体、帧图、ASR 原件与参考讲义不转载。
