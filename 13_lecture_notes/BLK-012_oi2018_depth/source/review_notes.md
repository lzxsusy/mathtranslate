# BLK-012 审阅与复核札记（B 级候选稿）

## 1. 来源链

- 条目：**BLK-012**，Masao Oi（University of Tokyo, Japan），*On depth in the local Langlands correspondence*，白板报告（BLK）。
- 公开存档：IMS–NUS 存档周表 `wk1.html` 给出日期 **2018-12-26**、排程 **15:30–16:30**；会议为 *Mini Courses on the Langlands Program: Endoscopy and Beyond*（2018-12-17 至 2019-01-04）。本任务所用摘要册文本 `_endo_wk1.txt` 第 7 页（"Updated as of 2 January 2019"）收有同一题名、讲者与单位。摘要只说明大语境：对 p 进域上的经典群，局部 Langlands 对应被认为（预期）保持表示与 L-参数的 depth，讲者在较大剩余特征下借 endoscopic character relation 给部分答案。
- 视频：Bilibili `BV1Dv411y76y` **p=2**，cid **232521769**；页面时长 3653 s = 01:00:53（视频流实测约 3652.15 s）。页面显示的上传日期 **2020-09-05 只是转载日，不是报告日**；报告日以存档周表为准（2018-12-26）。
- 本条目没有公开讲义、slides 或官方逐字稿。公开摘要只用于核对主题与少数术语，讲记一切具体内容（包括主定理的精确表述、作者名、证明步骤）均以录音的 large-v3 ASR 为底本，由整理者轻校与中译；摘要里没有的细节不冒充讲者原话。

## 2. 形态目检（只抽帧判形态，不逐页转写）

只读取了 `_local/frames/probe/` 已有的 8 张审阅帧，没有另抽帧，也没有用图像识别冒充数学底本：

| 帧 | 看到的内容（仅记清楚可辨者） |
|---|---|
| `p02_0001.jpg` | 开场，镜头只拍到白板左缘残缺字迹（"the" 等）与讲者，不能读成完整公式。 |
| `p02_0030.jpg` | 白板大字标题 "On depth in the local Langlands correspondence"，讲者站于左侧，无投影。 |
| `p02_0120.jpg` | 白板可辨 "Local Langlands corresp. for G"、"a natural map"、"Irr(G) → Φ(G) = {L-parameter…"；讲者手指处略有遮挡。 |
| `p02_0900.jpg` | 镜头移动/对焦失败，整块白板字迹很浅且模糊，不能可靠辨读，不能据以写公式。 |
| `p02_1800.jpg` | 清楚可辨 "(II) idea: transfer the radius of character expansions."，下方有 `r ∈ R_{≥0}`、`G_{r^+} := ⋃ G_{x,r^+}` 一类记号但部分被讲者手臂遮住；右栏公式在画面外。 |
| `p02_2700.jpg` | 左栏 "G is a twisted endoscopic gp for (GL_N, θ)"；右栏有 "endo. char." 及求和号、`π ∈ Π_φ`、dim 等片段，右侧被裁切，不能完整转录。 |
| `p02_3300.jpg` | 可辨 `Irr(G) ∋ π --LLC--> φ ∈ Φ(G)`，向下箭头标 `θ-lift` 到 `Irr(G^*) ∋ θ(π) --LLC-->`；左栏可辨 "preserves depth (Pan)"、"be described (Gan–Ichino), (Atobe–Gan)"。 |
| `p02_3600.jpg` | 可辨 "Ram: G = non-q-split unitary gp (LLC: Kaletha–Minguez–…)"、"G^* := q-split unitary gp. st. (size of G^*) = (size…"；右侧被画面裁掉，讲者遮挡下半。 |

结论：全程为单一机位拍摄的实体白板手写，无投影幻灯片；笔迹浅、镜头推拉/移动大、讲者遮挡常见，部分板书在画面外。因此本条目按 §1.1 走 BLK 路线：ASR 是主底本，白板只作形态判定与少量清楚关键词旁证。讲记中凡写白板字样均在正文标明"白板可辨"，不声称逐页转写，不补写看不清的公式；`G_{r^+}` 等公式的完整记号仅按录音口述整理，并在 uncertainty 标明不能由白板逐符号核验。

## 3. ASR 原始底本与质量观察

- 工具：faster-whisper large-v3，由主智能体队列完成；本条目只读 `D:\endo_work\asr\p02_v3.json/.srt/.jsonl`，在日志出现 `DONE p02` 后复制到 `_local/asr/`。最终 raw：**92 段、4484 原始词、首段 start=0.94、末段 end=3640.4**。在 `_local/asr/` 上运行 `python tools/segment.py 45 72` 得 **48 块**（`_local/work/blocks_raw.jsonl`，asr_segments 之和 92）。未改 `en_raw/t_start/t_end/frame/asr_segments`。
- 队列插曲：首轮 PowerShell `*>` 把 `asr_p01.log` 写成 UTF-16LE，Python 队列按 UTF-8 查 `DONE p01` 而挂起；由主智能体重启后 p02 正常完成。这是流水线日志编码事故，不影响 raw 内容。
- ASR 总体可读，但数学听写错误密集。实际看到并处理的高频类型：
  1. **希腊字母/记号混淆**：`phi` 与 `pi` 互串（b008 把表示 π 的深度说成 "depth of phi"，据固定向量定义与下一句 `d(π)` 轻校为 π）；`J`→`G`（b014）；`pi-phi`→`π_φ`（b031–b043）；`GXR+`→`G_{x,r^+}`、`GLNYR+`→`(GL_N)_{y,R^+}`、`SP2N, 2NC`→`Sp_{2n}(C)`；`D pi phi plus` 的精确写法无法确定，标 [?]。
  2. **术语音近误听**：`new potent orbital integrals`→nilpotent orbital integrals（b024）；`real algebra of G`→Lie algebra of G（b024）；`parahoric induction`→parabolic induction（b020，据数学语境）；`local zeta correspondence`→local theta correspondence（b040，据下文 theta lift 与所引作者）；`semisimple distance`→semisimple descent（b035–b036）；`non-cursive split`→non-quasi-split（b042）；`Re-algebras`→Lie algebras（b026）；`endoscopic rift`→endoscopic lift（b029）；`character identity` 多次出现，按公开摘要与通行术语统一作 endoscopic character relation（内视特征关系），`en_raw` 仍保留 identity。
  3. **人名/机构**：`Zhukan Yu`→Jiu-Kang Yu（余九刚）；`Arthur and Mock`→Arthur and Mok；`Witek Gan`/`Witek's talk`→Wee Teck Gan（[?]，未确认）；`Lei-Zhang`→Lei Zhang；`Ganapathy and Burma/Verma`→Ganapathy–Varma（拼写待核）；`Kaletha, Wingate, Shin, and White`→Kaletha、Mínguez、Shin、White（[?] Wingate 疑为 Mínguez）；`Adler and Coleman` 无法核对，保留原音并标 [?]。
  4. **残句/被裁问答**：b004、b005 是讲者与听众的短促互动，只留下 `Ah, yes, yes`、`There is a work of .` 等残片；b025 末 `You mean this property?` 是听者插问，讲者回答在 b026；b044–b048 全是只有讲者一侧被录清的问答，问题内容缺失，不能补写问题。
- 逐块 confidence：high 6、medium 34、low 8。**low 的块：b004、b005、b006、b027、b039、b044、b047、b048**。其中 b004/b005/b006 是听不清的问答与 GL_1 比喻用语（`a smooth dialog`、`Arberian value group`、`There is a work of .`）；b027 是扭曲特征展开的群/记号与 Adler–Coleman 人名；b039 是 SO_{2n} 情形的 θ 矩阵条目与 `sp_{2n}` 群名；b044–b048 是问答残片，尤其 **b047 的 `SUPQP` 反例群名完全不能辨认，原样标 [?]，绝不猜成具体群**。

## 4. 公开材料的使用

- 仅用 IMS–NUS 存档摘要册 `_endo_wk1.txt` 第 7 页核对：题名、讲者、单位与"经典群 / p 进域 / 深度保持 / 大剩余特征 / endoscopic character relation 给部分答案"这一层大语境；并据摘要把 `character identity` 归一为 `endoscopic character relation`。
- 本场没有官方讲稿或投影，不存在可逐页对照的 PDF；未从摘要引入任何讲者没有在录音里说过的具体定理、定理编号或精确假设。
- 其他条目的材料（如同会议 Tony Feng 的 notes、或任何综述）没有作为本场的逐字稿使用；讲者在 b020 口头提到 "Tony's talk"、在 b034 提到 Wee Teck Gan 的 talk，这只是录音里的话，本稿没有用他们的讲义补 BLK-012 的公式。

## 5. B 级边界与复核建议

- 本稿是 **B 级候选稿（可用待校，未达 A）**：完成了 large-v3 全量 raw → 逐块轻校英文 → 逐块中译 → 术语/时间轴/讲记的流水线，并做了自动结构闸门与 PDF 抽看；**没有逐句回听音频，也没有对白板公式逐符号核验，更没有核对讲者论文原文**。数学内容可能因 ASR 误听或整理者理解偏差而出错，译文可能有不准确处。
- 所有 `[?]`、`〔?〕`、低置信块与 `uncertainty` 字段都是显式存疑标记，不应被下游当作已核定陈述。讲记中的公式（如 d(π)、d(φ)、G_{r^+}、I_F^{r^+}、包中最大/最小深度与内视提升深度的比较方向）只是按录音口述整理，白板仅 1800 s、3300 s 等少数帧可辨局部关键词，不能逐符号对照。
- 引用前请回原录像（BV1Dv411y76y p=2）相应时间点回听，或查讲者相关论文核对作者名、主定理精确假设与扭曲特征展开的记号；尤其 b004–b006、b027、b039、b043、b047–b048。
