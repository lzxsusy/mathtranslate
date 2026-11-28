# 几何 Langlands 综述 v2 · 总任务书（所有人先读这一份）

版本：2026-11-28 · 总负责：lead · 状态：执行中

## 0. 任务

重写百科 topic 页面 `datasets/encyclopedia/pages/geometric-langlands.md`（现行 v1.0.1，86 KB，用户评「效果一般」）。新页面 v2.0.0，中文，长篇「综述 + 导航」，分五部分、严格按顺序接力写作：

| 节 | 文件 | 标题 | 目标字数 | 负责人 |
|---|---|---|---|---|
| §0 | `s0-guide.md` | 导读：这块石碑怎么读 | 3000–4000 | lead |
| §1 | `s1-rosetta.md` | 罗塞塔石碑：三个世界与同一张密码表 | 7000–9000 | 智能体一 |
| §2 | `s2-statement.md` | 现代陈述：谱定理、两个模空间与幂零支撑 | 10000–13000 | 智能体一 |
| §3 | `s3-proof.md` | 2024 五部曲：证明的轮廓 | 11000–14000 | 智能体二 |
| §4 | `s4-physics.md` | 罗塞塔石碑的物理侧：规范场论与镜像对称 | 10000–13000 | 智能体三 |
| §5 | `s5-outlook.md` | 现状与展望 | 5000–7000 | 智能体四 |
| 附录 | lead 装配 | A 年表 / B 术语记号 / C 文献导航 / D 资料卡索引 / E 证明总图 | 3000 | lead |

**接力铁律**：不是各写各的最后统稿。A1 写完 §1+§2 交 lead 审；lead 通过后才启动 A2；A2 通过后才启动 A3；依此类推。每棒动笔前必须读：本任务书、`glossary.md`、上一棒定稿的正文文件。

## 1. 写给谁、什么口气

- 读者：懂一点代数几何/表示论（知道层、导出范畴、约化群是什么）的研究生与青年研究者；数学物理背景的读者也要能读懂 §1–§3 并直接跳读 §4。
- 这是**综述与导航**，不是教材：要有观点、有判断、有地图、有入口；讲清「为什么是这样、微妙在哪里、想深入读哪几页」。
- 中文写作；人名一律拉丁字母（Langlands、Gaitsgory、Drinfeld、Beilinson、Kapustin、Witten、Frenkel、Scholze、Ben-Zvi、陈麟），不音译。
- 结论先行：每节开头 2–4 句说清本节回答什么问题；每小节第一句给结论，再展开。
- 密度高、少废话；允许比喻，但比喻后面必须跟一句「严格地说……」把边界钉住。
- 每节结尾固定一个 `> **易错点 / 常见误解**` 框：3–6 条，每条一句话。
- 公式用行内 LaTeX `$...$` 与独立公式 `$$...$$`；Markdown 页面，不用 HTML。

## 2. 引用体例（硬要求）

### 2.1 文献简称与页码基准

| 简称 | 文献 | 页码基准 | 仓库内位置（相对 `gitee_shuyi/`） |
|---|---|---|---|
| BZ26 | Ben-Zvi, *What is the Geometric Langlands Correspondence about?*, arXiv:2605.23167（2026，34 页） | 原文页 n；`full.txt` 中 `===== PAGE n =====` | `08_source_code/SY02-10_几何朗兰兹对偶是什么？/工程文件/full.txt`；卡集 `datasets/benzvi_glc/` |
| SCH26 | Scholze, *Geometric Langlands [after Gaitsgory, Raskin, …]*, Bourbaki 1252（2026，56 页） | 原文印刷页（与 `资料卡/03-条款索引.md` 一致） | `08_source_code/SY02-45_Scholze布尔巴基1252几何Langlands的证明/`（`资料卡/03-条款索引.md` 列全部 57 条编号） |
| CL23 | 陈麟, *Introduction to Geometric Langlands Theory*（2025 修订，原书 85 页） | 原书页（英文原版 PDF 页 = 书页；中译注本 110 页印刷页码不同，按编号查） | `08_source_code/SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版/`（`导读_证明思路.md`）；卡集 `datasets/glc/` |
| GLC I | Gaitsgory–Raskin, arXiv:2405.03599v3（2024，43 页） | 论文页 | 卡集 `datasets/glc1/`；中译见 `08_source_code/SY02-35_…` |
| GLC II–V | arXiv:2405.03648 / 2409.07051 / 2409.08670 / 2409.09856v3（2024） | 论文页（能核到才写） | 以 SCH26 §1–§2 的转述为准 |
| KW06 | Kapustin–Witten, *Electric–Magnetic Duality and the Geometric Langlands Program*, hep-th/0604151（2006，231 页） | 原文印刷页 | `08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）/`（`工程文件/SECTION-MAP.md` 给全部节页） |
| W08 | Witten, *Mirror Symmetry, Hitchin's Equations, and Langlands Duality*, arXiv:0802.0999（2008，15 页） | PDF 页 1–15 | 底本 `08_source_code/SY05-25_镜像对称、Hitchin 方程与朗兰兹对偶/`（中译源码 `源码/sections/sec1–6.tex`、`工程文件/精选片段.md`） |
| F09 | Frenkel, *Gauge Theory and Langlands Duality*, Bourbaki 1010（2009，32 页） | 印刷页 `1010–NN`，引用写 `p.NN` | `C:\Users\admin\Downloads\ggl_文献库\pdf\38_III_0906.2747.pdf`；已抽取文本 `ggl_文献库/txt/38/p001.txt–p032.txt` |
| LAU02 | Laumon, Bourbaki 906（2002） | 页边 `906–N` | `08_source_code/SY02-46_…` |
| RAS23 | Raskin 讲义（射影曲线上的几何 Langlands） | 书页 = PDF − 1 | `08_source_code/SY02-47_…` |

### 2.2 格式

- 每个实质断言后面紧跟 `〔简称 编号/节, 页码〕`，例如：`〔SCH26 定理 2.11, p.18〕`、`〔BZ26 §2.5, p.13〕`、`〔CL23 定义 1.1.3, p.6〕`、`〔KW06 §9, p.123–147〕`、`〔W08 式 (2.1), p.2〕`、`〔F09 §5.2, p.17〕`、`〔GLC I 定理 1.6.2〕`。
- 多来源用分号：`〔SCH26 定理 2.11, p.18；CL23 定理 1.3.2, p.9〕`。
- 综述（BZ26）没有编号定理，就引「§ + 页码」，不要硬造编号。
- **编号必须核过**：SCH26 的编号查 `资料卡/03-条款索引.md`；CL23 的查 `导读_证明思路.md` 与中译 PDF；GLC I 的查卡集/中译；KW06/W08/F09 引节+页即可。核不到编号的，只写节+页，或删掉该断言。**禁止**凭印象写「定理 X.Y」。
- 每个 "五篇论文" 级别的转述，至少给一处 SCH26 或 CL23 页码锚点。

### 2.3 资料卡

- 正文可用 `{{card:ID}}`（ID 见 `_cards_index.md`，共 307 张）。每节用 6–12 张**真正相关**的卡；不得编造 ID。
- 卡片放在断言附近，不要堆成索引（索引由附录 D 自动生成）。

## 3. 术语与记号

- 一律服从 `glossary.md`（冻结表）。首次出现给英文原文：`自守侧（automorphic side）`、`谱作用（spectral action）`、`幂零奇异支撑（nilpotent singular support）`、`Hecke 特征层（Hecke eigensheaf）`。
- 不译的记号：`Bun_G`、`LocSys_Ĝ`、`IndCoh`、`IndCoh_Nilp`、`D(Bun_G)`、`Gr_G`、`Op_Ĝ`、`Whit(G)`、`KL(G)`、`Hck`、`Sht`、`Ran`。对偶群统一写 `Ĝ`（或 `G^∨`，全页只选一种：**用 `Ĝ`**）。
- 禁用：`本征值`（用「特征值」）、`朗兰兹`（正文用 Langlands；仅 front-matter aliases 保留）、`希钦`（用 Hitchin）、`韦伊`（用 Weil）、`德林费尔德`（用 Drinfeld）。
- 易混：Hecke 特征**层** vs 特征值；`LocSys′` vs `LocSys`；`IndCoh` vs `QCoh`；de Rham / Betti / étale 三版本；`D(Bun_G)` 与 `D_Nilp(Bun_G)`。

## 4. 质量门槛（lead 逐项验收）

1. **结构**：标题层级与任务书一致（`## §n`、`### n.m`）；每节开头有「本节回答什么」，结尾有易错点框。
2. **引用**：抽查 10 处编号/页，必须与源文件一致；不允许裸引用（「见 [x]」「有文献指出」）。
3. **诚实**：编者综合、推测、未核内容用「编者按：……」「据 SCH26 转述，……（未核原文）」明确标出。宁可少写，不许编。
4. **术语**：`grep -n "本征值\|朗兰兹\|希钦\|韦伊"` 结果应为 0（alaises 除外）。
5. **具体**：每部分至少一处真正算出来的例子（GL₁ 的 Pic/Fourier、GL₂ 的 Hecke 修正、KW06 的 GNO 对偶、Hitchin 纤维化），不能只有形容词。
6. **衔接**：开头 1–2 句接上一节结论；结尾给下一节留接口。
7. **长度**：达到表中下限；未达标先补实质内容，不许注水。
8. **卡**：`{{card:}}` 均可解析；数量合理。
9. **图**：每节 1 张 mermaid 图（流程/依赖/词典任选），语法能渲染。图片文件由 lead 装配时插入，正文不要写 `![](...)`。

## 5. 交接与文件规范

- 每人只写自己的节文件（可以另写 `notes-A?.md` 草稿/核对记录）；**不改**别人的文件、`glossary.md`、`_BRIEF.md`。
- 写完后向 lead 返回（≤400 字）：文件路径、字数、引用条数、卡数、自查清单逐项结果、给下一棒的一句话接口、遗留待核项。
- lead 审校不通过时，会把「修改清单」发回；改完再交。通过后才启动下一棒。
- 装配由 lead 完成：front matter、§0、附录、卡片索引、`check_survey.py`、归档 v1。

## 6. 环境提示

- 仓库根：`C:\Users\admin\Desktop\数译发布\gitee_shuyi`；本目录：`datasets/encyclopedia/pages/work/survey-v2/`。
- 读大文件：`ops_bash` + `cat/sed/grep`，或 `ops_inspect_local_file`；写文件用 `write`/`edit`。个别环境 `read` 工具不可用，用 bash 替代。
- Python：`C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（含 pymupdf）。
- 路径含中文/顿号/空格：bash 里先用变量赋值再 `"$VAR"` 引用；不要把长中文路径直接塞进带空格的命令。
- 源文本里 $ 与反斜杠很多，grep 时注意转义；不要用 PowerShell。

## 7. 禁项

- 不编造定理编号、页码、作者、年份。
- 不复制译稿/范文整段（连续引用 ≤60 字）；综述用自己的话重写。
- 不写「综上所述」「众所周知」这类空话。
- 不把 BZ26 的直觉式叙述冒充严格定理；不把物理推导冒充数学证明。
- 不在页面里写站内绝对路径或本机路径（仓库相对路径可以）。
