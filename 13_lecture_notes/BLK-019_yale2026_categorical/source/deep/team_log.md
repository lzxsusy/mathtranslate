# BLK-019 / YL04 · 精读 v1 团队与闸门记录

> 内部审校附录，不是读者版。全部仓库相对路径；原媒体/帧只在 `_local/`。本班实际时间 2026-12-25 22:30 起，复审落盘 2026-12-26 凌晨（Asia/Shanghai）。

## 0. 本班范围与额度（Lead）

- 班前现场读取 `13_lecture_notes/queue/视频语料队列.tsv`：无 `进行中`，最小排队 seq=66 YL03（127 名义分钟）。按 §10 不跳号连续装入：YL03 127 + YL04 120 = **247 min / 2 单元**；下一行 YL05 134 会使总名义 381>360，按规程留至下晚。**额度上限按现场为 2 单元/247 min**；实际开工 2 项（YL03、YL04）。四单元/360 是投入目标，不写成四篇完成；YL05/YL06 本班未开工、未改状态。
- YL04/p4 = `BLK-019_yale2026_categorical`，源 B 站公开 `BV1CpQPByE9d p=4` cid 37446881084；与 YL03 同班但独立取证/写作/审校。Lead 先确认为预期仓库根的 master；树有他班大量存量改动，未 `add -A`、未 reset/stash、未替人提交。
- 隔离区：条目内 `_local/media`、`_local/asr`、`_local/frames`；角色实际工作区见下（R1/R4 用列级 `_local/deep/work/roles/<name>`，R2 在其条目内层 `_local/deep/work/roles/R2_yl04`，R3 列级 `R3_yl04`；Lead `.../lead` 与条目 `_local`）。每人只写自己的账本，未递归删共享或他人文件；round1 冻结副本不覆盖。

## 1. 开工核源（Lead 预设只给路径，R1/R2 独立再证）

- Lead 匿名 view/playurl：上传者分 P “几何朗兰兹对应的范畴表述”；页面未署讲者、不知道授课日；不把上传日2026-04-10当报告日/不预填讲者。
- `tools/fetch.py` 下载到 `_local/media/{video.m4s,audio.m4s}`（约393.7 MB/118.7 MB）。Lead 探针：video容器7221.366 s、audio7221.373 s、1280×720/30 fps/h264；R2 自证全量解码216,641帧、末帧PTS7221.333s，流码率约900.7 kbps——原生720p低码率、字缘软，不称高清。
- Lead 16张探针帧目检：实体绿板、无投屏、烧录中英字幕/水印、讲者粉衣频繁遮挡。语言/形态/像素不靠旧摘要或别的讲次；R1自动检测5/5 en（最低 .99707）。
- `tools/asr.py`：faster-whisper large-v3，自动语言，无讲者/术语提示，VAD，beam5，1800s×5 chunks；产出 `_local/asr/p01_v3.json`196块（0–7213.07s、11780 words）。raw 源继承4处边界重叠约1s，未改；尾约8s无文本，不补。
- 源元数据/Lead探针存 `_local/media/playurl_summary.json`、`lead_probe_av.json`；R1/R2账本只写相对本地路径。

## 2. 角色、真实派工与交付

真实 subagent 标识：`r1-yl04`、`r2-yl04`、`r3-yl04`、`r4-yl04`。R4 独立未参加前三角色；各角色的原始报告/脚本在各自私有区，最终账本才进 `source/deep/`。

### R1 文字校读（代理 `r1-yl04`）
- 派工只给路径/标准；声明无真实听觉回路、仅文本校读。读 raw ASR、自动检测、元数据；未沿用旧转写/试点。
- 共享 `source/deep/transcript_audit.tsv`：196行、9列，SHA-256 `379d5e350ea5d6d07e7c7b0998196581f97a34a5d9c75dde4b85f43630c46e58`。覆盖0–7213.07s；corrected140/retained33/uncertain23；confidence high161/medium21/low14；corrected!=raw156；每行basis“仅文本校读，未回听”。raw逐字等于源；4处源边界重叠保留并注（b052/53、b099/100、b146/147、b195/196）；3处>10s gap不补（1600.46–1612.53 12.07s；5026.35–5040.78 14.43s；6357.33–6376.05 18.72s）。
- 私有 `_local/deep/work/roles/R1_yl04/`：`R1_report.md`、`R1_selfcheck.txt`（PASS with source-inherited warnings）、`named_corrections.tsv` 44行（41组确认/3组风险）。Lead `check_evidence.py YL04 --write` R1 0 error。关键校订例：Krull dimension（crawl等24处）、Kac–Moody（20）、de Rham（18）、Hecke eigensheaf、QCoh/LocSys、Beilinson–Drinfeld、Opers、Cohen–Macaulay、Dynkin；人名只作拼写校订，讲者待核。

### R2 板书/画面核读（代理 `r2-yl04`）
- 派工：原视频路径与字段标准；原帧自抽私有区；ASR只定位不补公式。R2 自探针完整解码216,641帧、音频310,998帧；绿板书/照实字幕/遮挡；未回听。
- 抽帧：15s全程482张（41联系表导航）+多段1.5–3s dense（inputs/warmup/reductive/claim1/stable 共899帧/裁剪 manifest），对关键式回原帧/无损Lanczos放大（只助读不增信息）。每条实际 t/PTS、路径、read_latex、confidence、note；自检30/30→32/32（含errata）；45唯一PTS逐条PyAV回解。
- 最终共享 `source/deep/board_evidence.jsonl` 共 **47 行**，SHA-256 `f0046c855251a24126bedb0f04ef5610de530ecf21685d4bd5a81ae938378061`。总 high19/medium27/low1（含被取代早期态）；final-use 46条 high19/medium26/low1，10主题覆盖0–7221.333s、每主题≥2条；报告 `_local/deep/work/roles/R2_yl04/R2_report.md`、`R2_selfcheck.txt`。
- **勘误 E001（符号）**：R3 蓝图快检发现 R2 B036 @5824 的 `+` 与同板后续矛盾。Lead 独立做5824–5870每2s右板联系表：5824–5858为`+`，5862起`−`。R2 原人回看并保留B036为早期态 `status=early_state_superseded`,`superseded_by=YL04-B047`；新增 **B047 @5870 high**：`v.dim=k.dim−|Z_H|`, `v.dim=(2g−2)|H|`，5862/64/72/74同符号互证。最终式只用B047。
- **勘误 E002（板书笔误/口述更正）**：R3 扩写发现 B041 @6780 原板第一行 `Kdim L_P≤Kdim L_M+|N_P|(2g−1)−1` 与第二行 `=...+\dim Z_M+|N_P|(2g−2)−1` 并存矛盾。R2 原人回看原帧/放大确认两行照录；R1 b185 @6894.02 high retained 明说“Wait, I'm off by. Sorry, this was 2g minus 1…”；b186 high、B043 medium按(2g−1)。处理：B041 `read_latex`原样保留/置信high，加 `erratum_id=YL04-E002`, structured erratum/note/status `board_typo_retained_with_oral_correction`；最终代数用更正后的(2g−1)。未伪造“已改好”的板书，不新增假证据行。
- Lead `check_evidence.py YL04 --write` R1/R2 0 error，仅源边界 warning；R4 首轮/二轮都回看原帧确认两勘误及采用正确。

### 证据冻结与 R3 蓝图快检（Lead）
- `_local/deep/work/lead/evidence_freeze_YL04.md` 及 E001/E002 勘误段；仅在 R1/R2 字段/行数/覆盖/异常合验后授权R3。
- `r3-yl04` 交 `_local/deep/work/roles/R3_yl04/blueprint_v1.md`（≤一页六章/E1–E8/风险）与 `sample_v1.md`（正文约860汉字：b)维数收尾、−1、PGL3/g=2例）。Lead 写 `_local/.../lead/blueprint_review_YL04.md` **附条件同意**：最终符号只用 B047 的−；B041 E002 按原板+口述更正分源；统一 `A_G`；三输入/几何a)c)/RH只引用不写成已证GLC；E1–E8标准连接/小例写假设；T8 medium不造精确式；读者版不放 R1/R2；防注水并保证 claim-min 口径。R3 吸收后扩写。

### R3 主笔/数学展开（代理 `r3-yl04`）
- v1 首稿：`notes/BLK-019_精读笔记_v1.tex` 28页、CJK15237、claim128、SHA `75cc03cb…`；PDF SHA `4660cd35…`；claim SHA `1b7fbc33…`；保留 `source/deep/round1/`（tex/pdf/claim + hashes）。
- R4 首轮退修（高0/中4/低5）后，R3 在私有 `draft_v2/` 逐项改 v2：M01 14行 confidence/source_min high→medium，128/128重新机算；M02 §6回谱侧 `L_{\check G},Bun_{\check G}`、B044板写G说明、§5.7 A1/PGL2型；M03 E5改局部环极小自由复形；M04删“连通⇒Γ(O)=k”、改引B029 medium并写 L05 两种H0Γ读法；L01–L05同步；L03删重复证据状态/旧附录D、合并证据附录、\ev168→62；L04共享 claim README。v2 tex SHA `2149f5bd…`，PDF25页 `af1049f4…`，claim `164598d3…`，R4复测 PASS，无新高/中，但留低项 L02(6旧节号)+N01(压缩残迹)+N02(前言)。
- R3 再做低项清理：6条 locator 改（C036–C039→§2.3；C056→§3.2；C057→§3.8）；恢复 B009/B012 两个短证据（\ev62→64、distinct→58，有真实账本条目与claim覆盖）；清两处孤立dash/空格；前言补§6回谱侧；术语附录“上次化约命题”；共享claim README删自指并更新64/58。编辑/编译已落盘后 R3 子代理遇 `ACCOUNT_QUOTA` 失败；Lead 核验并继续 `mathlocal lint`/`latex_look` 重编，原 R4 做局部 diff 复核确认。
- **最终公开**：`notes/BLK-019_精读笔记_v1.tex` 94,030B，CJK **14,595**，SHA `8c6e3eaf0215c06be3f62f231a42e5ade1d414fb85b4cde14afe874d854bf4ae`；最终 PDF **25页** 422,052B，SHA `e297f6c04dabe83b4f577e5884e85ed5a5dcafd197970ca1595bffb597058ad3`（Lead latex_look重编最终）；claim 128行、SHA `a70ac7c8f05acbdbba90958a4b956a8f63ce2e40414767a81ff888102396e497`；claim README 3822B SHA `4e95509bff957b2070ecaba954fd871205abba80864fc5e6c2d983ef52d03246`；原R2账本/round1未改。R3 私有保留 draft_v1/v2/preclean/v3报告。
- 正文最终统计：tex CJK14595（PDF抽15,227）；行间展示65组（含2 align*），\ev64/58ids（board42/36ids、口述22；high39/medium24/low1），claim128、provenance board47/speaker65/editor10/external6、claim confidence high75/medium52/low1。所有读者层无讲者实名、无原帧、无长段英文、无绝对路径/角色码/审稿轮次。

### R4 独立红队（代理 `r4-yl04`，未参加R1–R3）
- 首轮（~23:55）审 v1全文、复算§5维数账/PGL2/PGL3、toy、CM例、E4方向、RH条件；亲看14张R2原帧/放大（B036+B047、B041两行、B043、B038、B040、B029等），亲读raw ASR196/196一致及关键块。写共享 `review_report.md` 首轮；结论 **REVISE 高0/中4/低5**：M01 14行claim confidence升格；M02 G/checkG换号混用（G adjoint不能称单连通）；M03 E5错证；M04连通⇒Γ(O)=k错误；L01–L05。全部 OPEN，首稿不准D6。
- 二轮（~00:14）对 v2逐项复测：**PASS（可作精读v1候选/B；D6由Lead）**；中4全销、低4/5销（L02部分残留6条），无新高/中；新低 N01压缩残留（孤立dash/丢low指针/空格）、N02前言记号；L02旧节号、N01、N02低均非阻断但D6前清。R4私有重编25页0 error/0 Overfull/0 hyperref；回查B015/B018新原帧等。
- v3收尾（2026-12-26 凌晨，R3 清理失败后 Lead 接手、原 R4 复核）：共享最终 tex 8c6e…与 pre-clean diff仅7行；两新恢复的\ev为真实 B009 medium/B012 low；6locator正确；两dash清；前言补§6；**全部首轮+二轮 finding 11/11销项、无未决高/中/低；PASS仍适用最终tex/PDF hash**。追加“D6前低项清理复核（v3）”到共享报告，报告总52,783B SHA `791d6a70cbcae0822f203128c5124d91ef5dd584caa31a033ebaa848759a9ee6`，首轮/二轮前缀保留；私有 checklist v3。
- R4范围限制：未回听、原帧抽样、未查外部论文原文；不把“内容候选/B”写成已登记完成或A。D6由Lead。

## 3. 事故、纠偏、闭环

- **无破坏性事故**：没有角色递归删共享/他人目录，未覆盖别人文件；未改他班旧稿/全局规范。
- **流程偏差留痕**：R2_yl04 私有草稿/帧放条目内层 `_local/deep/work/roles/R2_yl04`（同条目私有、无冲突），其他角色用列级区；Lead以实际相对路径核账本。R3低项清理中 `ACCOUNT_QUOTA` 失败已留痕，已落盘变更由Lead完成编译并交原R4复核。R1原ASR缺词不静默补；`corrected` 非逐字稿，本班明确未回听。
- **重要科学纠错**：B036→B047改号、B041笔误口述更正均由账本/原帧/口述三方互证并保留历史；E5错误证明由R4发现、R3改为极小自由复形；G/checkG假设由R4抓出并全节统一。首稿被退修证明过程闸门有效。
- **分类统计（本条目）**：编稿/成稿1项；R4首轮退回1项；原R4复测通过1项（内容PASS/B候选；D6由Lead）；最终D6见 d6_check/metadata/queue。无虚报4篇。
- **Lead D6**：`tools/check_deep.py` 写 `source/deep/d6_check.txt`/`verification.txt`；`mathlocal.cmd lint`退出0；`latex_look` 实看最终 p1/16/17 并重编；README/metadata/队列写 `加工版本=精读v1；质量等级=B；独立复核=通过`；最终git提交/push证据见当班总报/提交输出。
