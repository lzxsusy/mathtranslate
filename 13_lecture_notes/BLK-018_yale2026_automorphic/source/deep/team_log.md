# BLK-018 / YL03 · 精读 v1 团队与闸门记录

> 这是内部审校附录，不是读者版正文。仅用仓库相对路径；原帧/原媒体只在 `_local/`。本班实际时间 2026-12-25 22:30 起（Asia/Shanghai）。

## 0. 本班范围与额度（Lead）

- 班前现场读取 `13_lecture_notes/queue/视频语料队列.tsv`：无 `进行中`；`排队` 最小 seq 为 YL03（seq 66，127 名义分钟）。按 seq 连续装入：YL03 127 + YL04 120 = **247 min / 2 单元**；下一行 YL05 134 min 会使总名义 381>360，按规程留到下晚，不跳号。故本班**额度上限按现场为 2 单元/247 min**，实际开工 2 项（YL03、YL04）；不是四篇完成承诺，也不把未开工的 YL05/06 算入。
- YL03 = `BLK-018_yale2026_automorphic`；源 B 站公开 `BV1CpQPByE9d p=3` cid 37396418298。Lead 先 `git rev-parse --show-toplevel` 确认位于预期仓库根的 master（发布记录一律用相对路径）；树原有大量他班改动，未 `add -A`/未 reset/stash。
- Lead 预建隔离区：条目内 `_local/media`、`_local/asr`、`_local/frames/probe` 与原帧私有区；列级 `13_lecture_notes/_local/deep/work/roles/R{1,2,3,4}_yl03`、同 YL04、`lead`。最终账本只由各角色写各自文件；任一角色未递归删共享目录/别人的文件。

## 1. 开工核源（Lead 预检，再交 R1/R2 独立确认）

- 匿名 view/playurl 元数据：title “Yale《几何对应理论》| Geometric Langlands”，p3 part “自守侧几何化与赫克特征层”，上传者 science中英课程资源；上传 2026-04-10（不当授课日）；讲者未署名，未预设。
- 下载原流到 `_local/media/{video.m4s,audio.m4s}`（约375 MB/86.5 MB），PyAV Lead 探针：video容器 7618.933 s、audio 7618.946 s、1280×720、30 fps、h264；视频流 149,360 bps（强压缩 720p，不称高清）。`lead_probe_av.json` 只作线索，R2 自探针重新确认。
- Lead 抽16张探针帧目检：实体绿板手写、底部英中烧录字幕、左上水印、讲者频繁遮挡。**形态/语言/像素不靠标题或旧摘要假设**；R2 报告实测全量解码 228,568 帧，R1 自动检测 5/5 en（最低 0.99707）。
- `tools/asr.py`：faster-whisper large-v3、language=None（自动检测）、initial_prompt=None（无讲者/术语提示）、VAD、beam 5、batch 2、1800s 分块。Lead 首跑因写 `.detection.json` 前未 mkdir `_local/asr` 报 `FileNotFoundError`（未落盘即退出）；补 `os.makedirs` 后重跑成功，第一次计算未留半截证据，无数据丢失。209 个 raw 块（0.94–7612.91 s，11987 words）写 `_local/asr/p01_v3.json`；raw 源自带3处约1s chunk 边界重叠，保留不改。

## 2. 角色、真实派工与交付

子代理运行标识（真实 subagent 名称）：`r1-yl03`、`r2-yl03`、`r3-yl03`、`r4-yl03`。均为独立上下文；R4 未参加 R1–R3；R1/R2 与 R3/R4 串并行按证据门。

### R1 文字校读/听读（代理 `r1-yl03`）
- 派工：只给路径、任务、证据标准与风险；明确无真实听觉回路，不得假装听写。读 raw ASR/detection/元数据/规程。**仅文本校读，未回听**，语言只是 ASR 自动检测。
- 产出（共享最终）`source/deep/transcript_audit.tsv`：209 行、9 列 `block_id,t_start,t_end,raw,corrected,confidence,basis,status,notes`；SHA-256 `ec2ef2dc1640e12f76e45e0764456da5ccefb49988f2f59cd860a0ea60c54915`。status corrected154/retained36/uncertain19；confidence high127/medium63/low19；corrected!=raw 168；basis 每行“仅文本校读，未回听”。保留 raw 209/209 原 token/文本；3处边界重叠源继承（0.99/1.00/0.85s），记 basis/notes；两处>10s gap（1797.17–1834.58 37.41s；7473.39–7483.41 10.02s）不补内容。
- 自检 `R1_selfcheck.txt` PASS with 3 source-inherited overlaps；具名 `named_corrections.tsv` 28 组；报告 `R1_report.md`。私有草稿实际落在 `BLK-018.../_local/deep/work/roles/R1_yl03/`（条目内层同名私有区），Lead 已原样复制到列级 `_local/deep/work/roles/R1_yl03/`；无他文件受影响。
- Lead 合验 `check_evidence.py YL03 --write`：R1 0 error，仅记上述 source-inherited warning；核 raw 已终稿后冻结。

### R2 板书/画面核读（代理 `r2-yl03`）
- 派工：只给原视频/元数据路径与证据字段要求；原帧自抽私有区，ASR 只定位不补板书。R2 自做技术探针并全量解码：1280×720/30 fps/228,568帧/首0末7618.9s；形态绿板无投屏、烧录字幕/水印、遮挡。
- 方法：每10s全讲扫描762张（320×180联系表16张定位），57个证据时点存原分辨率PNG，约30处无损裁剪放大助读；未逐帧核读全部帧，未回听。
- 产出（共享最终）`source/deep/board_evidence.jsonl`：57条，0–7618.9s，13主题每主题≥2条；high3（B008@160 setting、B013@510 Eis!定义、B023@1650 TFDC方块）/medium27/low27；read_latex非空37；SHA-256 `7aa2d235f5ffc3eee2d9a4d20af8357432609d6548d144f6a0745cde541d0c12`。每条 `t` 为实际解码帧PTS，`frame_local_or_page` 指列级私有区；自检逐条PyAV seek+decode最大偏差0.0000s；报告 `R2_report.md` 列13主题覆盖、关键低/中/高与缺口。
- Lead 合验 0 error；R4 首轮回看其10张zoom、7原帧及邻帧，确认主要读数与限定；未改账本。

### 证据冻结与 R3 蓝图快检（Lead）
- Lead 在 `_local/deep/work/lead/evidence_freeze_YL03.md` 写冻结记录：R1/R2 字段/行数/覆盖/异常通过后，才允许 `r3-yl03` 动笔。原始帧只在本地；最终账本不放绝对路径。
- `r3-yl03` 先交 `_local/deep/work/roles/R3_yl03/blueprint_v1.md`（≤一页章节蓝图/E1–E5/风险）与 `sample_v1.md`（正文约849汉字：形式伴随+GL2 RR/谱侧扩张）。Lead 读后写 `_local/.../lead/blueprint_review_YL03.md` **附条件同意**：E2 补全局生成/一般截面无处零；谱侧可约只限GL2；统一 a_G（述 A_G vs 板读 a_G）；p_! 只作讲者 deRham语境；条件链/未核不补；防注水；reader版不放审稿材料。R3 均吸收后再扩写。

### R3 主笔/数学展开（代理 `r3-yl03`）
- v1（退修首稿，保留）：`notes/BLK-018_精读笔记_v1.tex` SHA `5ff0eb16ca32490ecb95694c03c7b03469c43b6dd34df5384d2e1780be550369`、PDF 23页 SHA `5ae9eafa9e37a7f07819418f72e3976baa5707dedcaeb71c04ed6fcff819fd55`、`claim_evidence.tsv` 100行 SHA `6dc9d0b85e87e5edbd4e654bee8e93f912153d652822f767928c7665579869d9`；冻结副本在 `source/deep/round1/`，不再覆盖。
- R4 首轮退修后，R3 逐项改 v2（私有 `_local/deep/work/roles/R3_yl03/draft_v2.tex`）：claim 100→112（补R4指出的全部缺号），§6.5条件链与自测3重写，L01–L09全修；L07压重复从 CJK15057→13786、\ev147→117、页23→20。Lead 机检：112 claim、provenance单枚举、claim confidence=source_min、\ev117/109个全对账本且被claim覆盖；round1四件hash不变。
- R4 二轮复测 PASS 后，R4 又发现低排版项 N1（删\ev后19个孤立标点）。R3 只清排版：孤立标点并回/给 \ev 加第5尾标点参（前4参117/117不变），重编并保留 `draft_v2_pre_n1.*`；最终 `notes/...tex` SHA `865abb1561d2a9bfeac03e33a0a7c20635fffbb86be9ec1320a605dfa0d55bfa`；PDF 20页 SHA（Lead D6 重编最终）`666dd94e317eb9bdd957aa0d67731f95e1f338d8982f78b49d5bb8e123588225`；claim `123329f7681fbaee61ae4a3380b72b00ce9e3e9d90e544e4bffae2d3d5fec2d4` 未变；claim字段说明 `source/deep/claim_evidence_README.md`。v1→v2→排版清理全过程首轮报告/复测追加均在 `review_report.md`。
- 读者版未采用讲者身份实名/A等级/已证GLC；未把低/medium升格； \ev 时间对冻结账本0错；无原帧/媒体/长段英文/角色码/审稿轮次入正文。

### R4 独立红队（代理 `r4-yl03`，未参加R1–R3）
- 首轮（~23:33）读 v1 全文、手算/复算 GL2、P1、GL2谱侧扩张、G=T、RΓ=End、PGL2、条件链；亲看 R2 10 zoom+7原帧+3邻帧，亲自对 raw ASR 与 R1 raw 209/209；写 `source/deep/review_report.md` 首轮。结论 **REVISE：高0/中2/低9**：M01 claim 缺14个\ev证据号；M02 §6.5把conservative+有左伴随误作等价（且称函子为对象）；L01–L09（左右伴随/两列作用/b009出处/重数疑词/confidence口径/RR虚列/复写/范数错字/CT_*伴随方向）。全部真实。
- 二轮（~23:48）原人对 v2逐项复测：**PASS（可作精读v1候选/B；D6由Lead）**；M01/M02/L01–L09全部已销；新低 **R4-N1**（删宏留下19处孤立标点）不阻断但D6前必须清。
- D6前排版清理复核（~23:58）：对清理后的 tex/PDF，与 pre-N1 diff 仅 \ev宏/标点排版无内容变化；源纯标点行19→0；渲染 p6/8/11/14无孤标；确认 R4-N1 关闭，原PASS适用于新版本，无未决 R4 项。Lead D6 用 latex_look 重编后 PDF hash 变时间戳，R4再核文本等同并更新最终hash（本文件末 D6 段记）。
- 独立审查未回听音频、原帧抽样；不宣称外部论文核过；讲者身份未核。

## 3. 事故、纠偏与闭环统计

- **无破坏性事故**：没有任何角色递归删除共享 `_work`/别人临时区或覆盖别人交付。Lead 明确禁止并各角色自报遵守。
- **小流程偏差已留痕**：① Lead ASR wrapper 首跑在落盘前因目录未建 FileNotFoundError，修正后重跑；② R1-yl03/R2-yl04 私有草稿落在各条目内层同名 `_local/.../roles/`，不是列级 canonical（Lead已复制/引用其路径），无共享冲突；③ 删重复 \ev 产生孤立标点（R4-N1）已由R3清理、R4确认。
- **证据纠偏**：R1 抓到3处源继承时间重叠，不静默改 raw；R4 误把 v2 PDF 重编译 hash 更新、Lead D6重编后报告 hash 另行钉住；正文全部以最终 hash 与 `review_report.md` 为准。
- **分类统计**：开工 2 项（YL03、YL04）；本文件 YL03 单独：编稿成稿1（含退修后 v2），R4首轮退回1项（YL03），原R4复测通过1项（内容PASS；D6由Lead），D6完成见 `d6_check.txt`/queue。首稿不是成品。
- **Lead D6 动作**：`tools/check_deep.py` 生成 `source/deep/d6_check.txt`；`latex_look` 目视 p1/11/14/20；`mathlocal.cmd lint`退出0；README/metadata/队列note写 `加工版本=精读v1；质量等级=B；独立复核=通过`；只提交本班相关路径，fetch/merge/push与ls-remote证据见当班总报（不伪造远程成功）。

*本文件记录到 2026-12-25 夜班；最终是否 `已完成` 以队列行、`d6_check.txt`、`metadata.json` 为准。*
