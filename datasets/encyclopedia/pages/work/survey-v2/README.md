# survey-v2 接力状态板

## 目标
把仓库现有 `datasets/encyclopedia/pages/geometric-langlands.md`（v1.0.1，效果一般）重写为 **v2.0.2**（2026-11-28 两轮独立审稿后定稿）：
一篇**长篇中文综述 + 导航页面**，结构：罗塞塔石碑/历史 → 现代陈述（概念逐个定义、subtle 处辨析）→ 2024 五部曲证明轮廓 → 规范场论（物理侧）→ 现状与展望。
硬性要求：引用精确到定理/定义编号；四智能体**严格顺序接力**，每棒写完由 lead 审校后才放行下一棒；术语冻结；对标 nLab/香蕉空间。

## 最终结构（装配顺序）
| 节 | 文件 | 负责 | 字数 | 状态 |
|---|---|---|---|---|
| §0 导读：这块石碑怎么读 | s0-guide.md | lead | 3000–4000 | ✅ 定稿 |
| §1 罗塞塔石碑：三个世界与同一张密码表 | s1-rosetta.md | A1 | 7000–9000 | ✅ 定稿（7,154 字） |
| §2 现代陈述：谱定理、两个模空间与幂零支撑 | s2-statement.md | A1 | 10000–13000 | ✅ 定稿（10,412 字） |
| §3 2024 五部曲：证明的轮廓 | s3-proof.md | A2 | 11000–14000 | ✅ 定稿（11,189 字·155 引·15 卡） |
| §4 罗塞塔石碑的物理侧：规范场论与镜像对称 | s4-physics.md | A3 | 10000–13000 | ✅ 定稿（11,276 字·90 引·15 卡） |
| §5 现状与展望 | s5-outlook.md | A4 | 5000–7000 | ✅ 定稿（6,784 字·71 引·11 卡） |
| 附录 A 年表 / B 术语记号 / C 文献导航 / D 资料卡索引 / E 证明总图 | appendix-{a,b,c,d,e}-*.md | lead | ~3000 | ✅ 全部完成；D 由 `gen_cards_index.py`→`gen_appendix_d.py` 自动生成（60 卡，保留 LaTeX） |

装配目标：`datasets/encyclopedia/pages/geometric-langlands.md`（**v2.0.2**，front matter 由 lead 写）；旧 v1.0.1 已归档到 `pages/work/geometric-langlands-v1.0.1-2026-11-28.md`。

## 接力流程（不许并行写正文）
1. lead 写任务书 `briefs/A{n}.md`（已完成 A1–A4）。
2. lead 启动 A{n}（subagent）：只允许写自己的两/一个节文件，返回 ≤400 字自检。
3. lead 审校：跑 `check_survey.py`、grep 术语、抽查 10 处引用编号、检查与上一节接口；不通过 → 发修改清单让同一 agent 改。
4. 通过 → 启动 A{n+1}，把已定稿的节文件路径写进其任务书提示。
5. 全部通过后 lead 写 §0/附录/front matter、配图、装配、归档、最终校验。

## 文件清单
- `_BRIEF.md`：总规则（结构、引用体例、写作要求、9 条质量门槛、交接规范）。
- `glossary.md`：冻结术语表（6 节）。
- `_SOURCES.md`：源文本锚点地图（按节主源 + 关键编号速查 + 旧页批判）。
- `_cards_index.md`：306 张资料卡索引（`{{card:ID}}` 可用；按卡集/轨道分组；由 `gen_cards_index.py` 从卡片 JSON 生成，保留 LaTeX）。
- `gen_cards_index.py`、`gen_appendix_d.py`、`assemble.py`：附录 D 与正式页的装配脚本。
- `fix_review.py`：v2.0.1 审稿修复脚本（B2–B5、S1–S6、M1–M8 的定点替换；运行后 MISSES 0）。
- `briefs/A1.md` … `briefs/A4.md`：四棒任务书。
- `s0-guide.md` … `s5-outlook.md`、`appendices.md`：正文（逐步落盘）。
- 校验脚本：`../survey-v1/check_survey.py`（从本目录跑 `python ../survey-v1/check_survey.py <页面>`，REPO 自动定位到仓库根）。

## 审校命令（lead 用）
```bash
cd "C:/Users/admin/Desktop/数译发布/gitee_shuyi/datasets/encyclopedia/pages/work/survey-v2"
py="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
"$py" ../survey-v1/check_survey.py s1-rosetta.md
grep -n "本征值\|朗兰兹\|希钦\|韦伊" s1-rosetta.md s2-statement.md
grep -o "{{card:[^}]*}}" s1-rosetta.md | sort -u
```

## 引用体例速查（详见 `_BRIEF.md`）
- BZ26 = Ben-Zvi 2026，`08_source_code/SY02-10_几何朗兰兹对偶是什么？/工程文件/full.txt`，页锚 `===== PAGE n =====`。
- SCH26 = Scholze Bourbaki 1252，引用**原文印刷页 p.1–56**（中译注本 45 页，PDF 页≠原文页，对照见 `资料卡/03-条款索引.md`）；编号如「定理 2.11 p.18」。
- CL23 = 陈麟讲义，引用**原书页**（英文原版 `glc2023.pdf`，85 页，PDF 页 = 书页）；中译注本 110 页有自己的印刷页码（= PDF 页 − 5），与原书页不对应，按编号检索；编号如「定义 1.1.3 p.6」。
- GLC I–V = 2024 五部曲（I 2405.03599v3；II 2405.03648；III 2409.07051；IV 2409.08670；V 2409.09856v3；char p 2508.02237）。
- KW06 = Kapustin–Witten 2006 中译注本（§+印刷页）；W08 = Witten 2008 中译；F09 = Frenkel 2009（`ggl_文献库/txt/38/`，印刷页 1010–NN）；LAU02 = Laumon Bourbaki 906。
- 格式：`〔SCH26 定理 2.11 p.18〕`；多源分号；编号必须核过，禁止凭印象。

## 当前状态

- **2026-11-28 定稿 v2.0.2，status: reviewed，reviewed_by: ["lead"]。** 两轮独立审稿：第一轮 `_REVIEW-v2.md`（B1–B6、S1–S6、M1–M8）已全部修复并装配为 v2.0.1；第二轮 `_REVIEW-v2-round2.md` 通过 B1–B3、B5–B6、S1–S6、M1–M3、M5–M8，撤回 B4 编号指控（SCH26 定理 11.4 归属说明确有「Theorem 0.1.2」），并要求修 M4 页码 + 新问题 N1。本轮已修：
  - **M4 页码**：DP12 一般点等价句在 BZ26 `===== PAGE 18 =====` 段内（`full.txt` 第 1094–1097 行，PAGE 19 从第 1101 行起），故 `s3-proof.md:233`、`s5-outlook.md:25`、`s5-outlook.md:141` 的「§4.1 p.19」全部改为「p.18」；§6.0.4 p.27 保留。
  - **N1 例子统一**：`s0-guide.md` §0.2.1 的 `Y=Spec k[ε]/(ε²)` 改为与 §2.4 完全一致的 `Y=Spec k[ε]`、`deg ε = −1`（k∈Coh 但 k∉Perf，因为 k 作为 k[ε]-模没有有限长自由分解），并注明「与 §2.4 用同一个」。
- 终检数据（正式页 `datasets/encyclopedia/pages/geometric-langlands.md`）：version **2.0.2**、status **reviewed**、reviewed_by [lead]；301,481 B、1,866 行、CJK **54,942**、字符（去 front matter）162,732、〔 标记 **524**、mermaid 8、卡片 60 唯一/125 处引用、§0 CJK 3,062；`check_survey.py` 全 OK（cards missing 0、entries missing 0、local links 0）。
- 交付物：正式页 v2.0.2；工作目录 `survey-v2/`（briefs A1–A4、glossary、_SOURCES、_cards_index、脚本、两轮审稿文件）；旧 v1.0.1 已归档至 `pages/work/geometric-langlands-v1.0.1-2026-11-28.md`。下一步：终审。

- **终审通过（2026-11-28）**：审稿人复核 v2.0.2 全部通过（version 2.0.2、status reviewed、§0 在 3,000–4,000 区间、附录 D 公式完好、无残留 `§4.1 p.19`）。正式页定稿，不再改动正文；`_REVIEW-v2.md` 与 `_REVIEW-v2-round2.md` 原样留作审稿记录。
