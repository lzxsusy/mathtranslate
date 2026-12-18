# BLK-014 复核记录 · Jonathan Wang, *The Drinfeld–Gaitsgory Operator on Automorphic Functions*

整理：blk014-wang（子智能体），2026-12-18。本文件记录来源核对、形态目检、ASR 质量观察、公开材料的使用与 B 级边界；它是工作记录，不是讲者审定文本。

## ① 来源链

- **会议与日期**：IMS–NUS “Mini Courses on the Langlands Program: Endoscopy and Beyond”，2018-12-17 至 2019-01-04。主智能体核对的 IMS–NUS 存档周表（`wk1.html`）把 Jonathan Wang 的 *The Drinfeld–Gaitsgory operator on automorphic functions* 排在 **2019-01-02，11:30–12:30**。存档摘要册 `wk1.pdf` 页脚为 “Updated as of 2 January 2019”，目录第 8 页列题名/讲者，第 8 页正文署名 **Jonathan Wang, Massachusetts Institute of Technology, USA** 并给出摘要。
- **摘要原文要点（公开材料，仅用于主题与术语核对）**：$F$ 为函数域、$G$ 为 $F$ 上连通分裂约化群；在不同自守函数空间之间定义 “strange” 算子，并说明在几何 Langlands 中经 functions–sheaves 字典它是自然的；讨论如何在数域上通过把它与 pseudo-Eisenstein series 以及 standard intertwining operator 的反演联系起来而定义它；该算子还与 Deligne–Lusztig duality 和局部域表示的 cohomological duality 有关。**摘要不是讲义**：其中没有给出 $L=\mathrm{id}-\mathrm{Eis}_{B^-}R_B^{-1}\mathrm{CT}_B$ 等具体公式，本讲记的公式只来自板书读图或录音转写，不来自摘要。
- **视频来源**：Bilibili 公开转载 **BV1Dv411y76y，第 5 P**（cid 232524604；aid 244378214）；页面时长 3847 s = 01:04:07，播放流实测 3846.896 s。**上传日 2020-09-05 是转载日，不是报告日；报告日为 2019-01-02。** 未绕登录/付费；原录像版权归 IMS–NUS／讲者。
- **公开讲义**：没有。与 VLN-016（官方 34 页 PDF）或 BLK-011（同题作者 notes `tony.pdf`）不同，本讲没有官方 PDF、作者笔记或投影幻灯片可作逐条对照；本条目也**没有**用任何同题外部笔记来补写。所有公式/口播陈述最终只能以录像与 ASR 为限。

## ② 形态目检（整理者亲看探针帧）

**结论：全程实体白板手写，无投影幻灯片，1920×1080 报告厅单机位；镜头随讲者左右移动，部分时刻只拍到半块白板，讲者常挡住正在写的内容；字迹偏浅。** 按规程 §1.1，只使用主智能体现成的 **10 张**探针帧判形态并核读少量清楚板书，没有逐格抽帧，也不把探针时刻当“页”。

所看帧（`_local/frames/probe/p05_*.jpg`）：`0002`（00:00:02）、`0030`（00:00:30）、`0150`（00:02:30）、`0600`（00:10:00）、`1200`（00:20:00）、`1800`（00:30:00）、`2400`（00:40:00）、`3000`（00:50:00）、`3600`（01:00:00）、`3800`（01:03:20）。另用 Pillow 把其中若干帧的局部放大并增强对比度（只读已有帧，输出在 `_local/crops/`，不入库）；未新增时间点、未抽更多帧。

逐帧要点（`≈` 表示字迹浅/有遮挡；`[裁切]` 是整理者对读图方式的说明）：

| 探针 | 画面 | 可辨的白板内容（读图，不是口播转写） |
|---|---|---|
| 00:00:02 / 00:00:30 | 空板；讲者在讲台后翻纸，随后走向白板 | 无字、无投影，确认白板报告形态 |
| 00:02:30 | 镜头左移，两框 | 左 “automorphic forms over number field”；下 “functions on $[G]=G(A)/G(F)$”；右框 “automorphic forms on $F=\mathbb F_q(X)$”，下 $X/\mathbb F_q$、$[G]/\prod_{v\in|X|}G(\mathcal O_v)$ |
| 00:10:00 | 全景，内容最完整 | 两框 + “Grothendieck functions–sheaves” 双向箭头 + 右框 “l-adic sheaves on $\mathrm{Bun}_G$”；下 $[G]/\prod_{v\in|X|}G(\mathcal O_v)\cong_{\mathrm{Weil}}\mathrm{Bun}_G(\mathbb F_q)$，$\mathrm{Bun}_G$ = moduli stack of $G$-bundles on $X$；右栏 “Overview: Drinfeld–Gaitsgory”“$D^{\mathrm{ren}}:D(\mathrm{Bun}_G)^\vee\leadsto D(\mathrm{Bun}_G)$”“fundamental equivalence”，下写 “functions/sheaves” 与 $C_c^\infty([G])^K\to C^\infty([G])^K$，再向下到 “$L:S([G])\to\mathcal A([G])$ over any global F” |
| 00:20:00 | 镜头靠左，讲者在右写标题 | 左侧可见 “smooth K-finite functions w/ uniform moderate growth on $[G]$” 与 “smooth K-finite functions w/ all derivatives rapidly decreasing at cusp”；下方 “$\to\mathcal A([G])$ (modify by boundary terms)”；右侧正在写 “(1) Review of constant terms and pseu…” |
| 00:30:00 | 正面近景，左半清楚 | “Fact $\mathrm{CT}_B:S([G])\to\mathcal C_{B,-}$ = moderate growth functions in $\mathcal C_B$ rapidly decreasing in $y\to\infty$”；“Adjoint operator ([MW] pseudo-Eis)”；$\mathrm{Eis}_B:\mathcal C_{B,c}\to\mathcal A([G])$，$\mathrm{Eis}_B(\varphi)(g)=\sum_{B(F)\backslash G(F)}\varphi(\gamma g)$（求和域清楚，$\gamma$ 手写体近 r）；“Fact $\mathrm{Eis}_B:\mathcal C_{B,+}\to\mathcal A([G])$” 下注 “fns rapidly decreasing as $y\to0$”；右半链 $S([G])\xrightarrow{\mathrm{CT}_B}\mathcal C_{B,-}\dashrightarrow\mathcal C_{B,+}\xrightarrow{\mathrm{Eis}_B}\mathcal A([G])$ |
| 00:40:00 | 讲者背身站右侧写 | “(1) Review of constant terms and pseudo-Eisenstein series”；$B=TU$；$\mathrm{CT}_B:\mathcal A([G])\to\mathcal C_B$ = smooth $K$-finite functions on $T(F)U(A)\backslash G(A)$；$\mathrm{CT}_B(f)(g)=\int_{[U]}f(ug)\,du$；Weyl 室示意；“Note: $\mathrm{CT}_B$ sends compactly supported … to function in $\mathcal C_B$ supported in …” 右端被裁切，不补；左 “· K-finiteness important”“Rmk $F_v$ Archimedean: Mellin inversion and formulas (Wallach, Goro…)” 第二人名未写全 |
| 00:50:00 | 镜头偏左，右半被裁切 | “(2) Standard Intertwining …”；“Fact $R_B:\mathcal C_{B,-}\to\cdots$”，“$R_B(\varphi)=\int_{U(A)}\cdots$”，“$R_B\,\text{``}=\text{''}\,\bigotimes_v R_{B,v}$”，“$R_{B,v}:\mathcal C_+([U_v\backslash G\cdots)$”；被裁处不补 |
| 01:00:00 | 左右两栏 | 右上 “$S([G])\to\mathcal A([G])\quad G(A)$-equivariant”；“Def $L:=\mathrm{id}-\mathrm{Eis}_{B^-}R_B^{-1}\mathrm{CT}_B$”；“$Lf=f$，$f$ cusp”；“$L\circ\mathrm{Eis}_B(\varphi)=-(\mathrm{Eis}_{B^-}\circ R_B^{-1})(\varphi)$，$\varphi$ compactly supported”；弯箭头注 “these operators have same Mellin transform”；左中 “Note $\Delta_!\overline{\mathbb Q}_\ell\overset{\text{Grothendieck Lefschetz}}{==>}\mathrm{id}:S([G])\to\mathcal A([G])$”“Why $\Delta_*\overline{\mathbb Q}_\ell$?”“Drinfeld–Gaitsgory proved” 竖式 $D(\mathrm{Bun}_G)^\vee\xrightarrow{D^{\mathrm{ren}}}D(\mathrm{Bun}_G)$；“Rmk $\Delta_!\overline{\mathbb Q}_\ell\leftrightarrow D^{\mathrm{Verd}}$ …” 尾部被手遮住 |
| 01:03:20 | 末段近景，讲者略低头 | 左上 “Thm (Drinfeld–W. $G=SL_2$ / w. $G$ split)”“$b$ is trace of geom. Frob. of $\Delta_*\overline{\mathbb Q}_\ell\in D(\mathrm{Bun}_G\times\mathrm{Bun}_G)$”“$\Delta:\mathrm{Bun}_G\to\mathrm{Bun}_G\times\mathrm{Bun}_G$”；左缘 “$\cdots\to\mathcal A([G])^K$”“$\cdots\cong_{\mathrm{Weil}}C^\infty(\mathrm{Bun}_G(\mathbb F_q)\times\mathrm{Bun}_G(\mathbb F_q))$”；右 “Rmk $\Delta_!\overline{\mathbb Q}_\ell\leftrightarrow D^{\mathrm{Verd}}$ is NOT an equivalence”；下方 GLC 图（左列 $D(\mathrm{Bun}_G)^\vee\to D(\mathrm{Bun}_G)$ 旁标 $D^{\mathrm{ren}}$，右列 $\mathrm{QCoh}(\mathrm{Loc})$ 一侧旁标 $D^{\mathrm{Serre}}$，中间弯箭头） |

**读图纪律**：上表只是 10 个时刻的快照；同一块板会被擦写，同一帧有遮挡。看不清或被切掉的公式只记可见部分（如 $R_B$ 的积分右端、Note 的右端、$D^{\mathrm{Serre}}$ 的下标是否带对偶上标），不凭领域常识补全，也不写成“讲者说”。局部放大只用于辨认小字，不改变上述边界。

## ③ ASR 质量观察

本次语音底本由主智能体制定的 faster-whisper **large-v3**（CUDA float16，batch 8，VAD，initial prompt 含本讲术语）生成；p05 独占 GPU 后日志显示 4 块：0--1200 s +29 段、1200--2400 s +25 段、2400--3600 s +25 段、3600--3847 s +6 段，共 **85 段、5087 词**；首段 start 0.0 s，末段 end 3813.94 s（媒体 3846.90 s，片尾约 33 s 没有语音转写）。原始 `_local/asr/p05_v3.json/.srt/.jsonl` 未改动；`python tools/segment.py 45 72` 把它按长度/句末标点合并为 **45 块**（16.8--128.6 s/块，含一个 128.6 s 的块 b018，其余均在 45--120 s 左右），没有重写任何 raw 字词。`tools/verify_delivery.py` 的逐字拼接检查可复核 `en_raw` 就是原始段的顺序拼接。

**整体质量。** large-v3 对一般英语口语、句间停顿、数字（`SL2`、`Δ_*`、`pseudo-Eisenstein` 等）总体不错，但数学同音词/专名误听很多，且讲者边写边想，转写中有大量破碎句、重复词和疑似对听众插话的应答（`Yeah`、`Right`）。`en` 层只做最小必要轻校：已知标准术语/人名按上下文改正（见下），破碎处保留破碎，猜不到的保留原词并记入 `uncertainty`；没有任何一处把下一句或上一句搬到别的块，也无整段润色。45 块中 41 块 `en != en_raw`，4 块原样（仅空白规范）；差异全在 `source/corrections.tsv`。

**实际见到的高频误听与处理。**
| ASR 原词（例） | 上下文校为 | 处理与位置 |
|---|---|---|
| `short space` / `shorts functions` / `Schwarz` | Schwartz space / Schwartz functions | 上下文与白板 `S([G])` 明确；b008、b014、b018、b019、b036、b040 |
| `k-finite` / `k-type` | K-finite / K-type | $K$ 为极大紧子群；b013、b014、b016、b028、b029；`K-finiteness is very important` |
| `elatic` / `ellatic` / `adele-adic` | l-adic | b003、b004、b006、b007、b039；白板作 l-adic sheaves |
| `Rovenius` / `Verdié` / `Vertier` / `Verde` | Frobenius / Verdier | b003、b006、b041--b043；白板拼写可对 |
| `Mellon` / `radon` / `adjoining` | Mellin / Radon / adjoint | b020、b024、b035、b025；均为上下文明确 |
| `levy` / `close points` | Levi / closed points | b002、b032；M 为 P 的 Levi |
| `Gendrikin-Karpelovitch` / `Harish Chandra` | Gindikin–Karpelevich / Harish-Chandra | b030；标准公式/变换名称 |
| `Bezirkovnikov`、`Kazhdans` / `Saklaridis` | Bezrukavnikov、Kazhdan / Sakellaridis | b032；按标准人名拼写，未核具体文献 |
| `Peterson` / `Aubert evolution` | Petersson / Aubert involution | b044 / b037；前者标准内积名，后者按局部域表示论术语，均未回听 |
| `delta lower streak` / `delta lower star` | delta lower shriek ($\Delta_!$) / $\Delta_*$ | b040、b041；依据白板 $\Delta_!$、$\Delta_*$ 与文中“通常 Verdier / 重整化”对应 |
| `Kyo bar` | $Q$-bar（$\overline{\mathbb Q}_\ell$） | b040；白板 $\Delta_*\overline{\mathbb Q}_\ell$ 支持，但 ASR 原词保留在 uncertainty |
| `Lamont` / `Verdi` | Langlands / Verdier | b005、b042 |
| `q-co` / `Luxus` | QCoh / LocSys | b042；由白板 GLC 图与上下文辨 |
| `bracket G`、`C sub B`、`C minus/plus`、`SL2` | $[G]$、$C_B$、$C_\mp$、$SL_2$ 的口述 | 属口述记号，不算误听；en 保留口述或仅大小写/下标规范化，译文用数学记号 |

**被有意保留的疑点（详见 JSONL `uncertainty`）。** `check`（b006、b009、b010、b040 等）疑为对偶上标 $ee$ 的口述，未改成确定记号；b009 整块口语极碎（“generated by different, have different generators”“it's hardest”）给 low；b013 的 “SL2 times SLO for all the places” 无法可靠还原极大紧群，给 low 并保留原词；b019 的 “Moglen-Walsperge” 疑为文献/人名简称（白板仅见 “[MW] pseudo-Eis”），未猜；b022–b024 的交织空间 “G of A mod U minus of A mod T of F”/“g mod u minus of f” 只有口述，未补全公式；b027 整块夹有多处应答且 “quotation/quote” 疑为 equality 被误听，给 low；b031 的 “everything is proof” 语义不明且末句截断，给 low；b032 “This is F.” 指代不明；b036 “So somehow A is this subspace” 的 A 指代不明；b039 “again by they” 疑为 by the dictionary（en 用方括号补意）；b042 的 “the prime means...” 语义不清；b043 ASR 作 “Serre duality on the automorphic side”，与上一块（Serre 对偶在谱侧）及白板 $D^{\mathrm{Serre}}$ 位置矛盾，保留原词并在 uncertainty/正文标疑。b035、b037、b039、b044 等处的夹入 “Yeah/对” 疑为对听众插话的回应，ASR 未转出提问，不能补问句。

**confidence 分布。** high 10、medium 31、low 4。low 为 b009、b013、b027、b031；b001、b002 因开头“数域/函数域”或极大紧群的听写不清给 medium；其余即使轻校后语义清楚仍以 medium 为主，不把未回听的文本标 high。

**关键词检索与摘要差异。** 对完整 85 段原始转写检索 `deligne`、`lusztig`、`cohomolog`、`whittaker`、`bernstein`、`tempered`、`orbital`、`stable` 均为 0 次；因此公开摘要最后一句“也与 Deligne–Lusztig 对偶及局部域表示的上同调对偶有关”在本次录音转写中没有对应的明确展开。术语表仅把这两个词标为“仅见公开摘要”，讲记正文不把它们写成讲者口述的具体命题。

**分块与对齐。** `en_raw/t_start/t_end/frame/asr_segments` 一字未改；`en` 只对本块 `en_raw` 轻校，`zh` 只译本块 `en`。例如 b016 以 “G of A mod T of F.” 结束、b017 以 “U of A.” 开头，是原始 ASR 分段恰好切在同一句中间；译文分别止于/起于同一处，没有为可读而相互挪句。所有块的 token 相似度实测 0.95–1.00（脚本 `_local/assemble_corpus.py` 自检），长度比接近 1.00；公开闸门门槛（≥0.68、0.70–1.30）远低于实际。


## ④ 对公开材料的使用

- **实际使用**：只用了 IMS–NUS 存档摘要册（2019-01-02 更新）第 8 页的题名、讲者、机构和摘要要点，以及周表的日期/时段；它们用于核对“函数域/数域、pseudo-Eisenstein、intertwining、Deligne–Lusztig、cohomological duality”等术语的主题，不用于补写任何具体公式、定理编号或证明。
- **没有使用的**：本讲没有公开讲义或作者 notes。VLN-016 有官方 `sun.pdf`、BLK-011 有同题 `tony.pdf`，但那是别的报告；本条目没有此类材料可对照，也没有引用别的条目正文。摘要册中 “we define/show” 的口径不能升级为对一般 $G$ 的已核定定理——讲记中关于 $SL_2$ 与 “$G$ split” 的陈述只按白板读图 / 录音所见记录，并保留不确定标注。

## ⑤ B 级边界

本条目是 **B 级（可用待校，未达 A）**：

1. **没有逐句回听原始音频。** 主底本是 faster-whisper large-v3 自动转写；英文层只在明显标点、大小写和上下文确定的专名/术语误听处做最小轻校，中文层逐块以轻校英文为底翻译。任何没有把握的词保留疑点（`uncertainty`）或〔?〕，不为通顺而改写、不把相邻块的句子搬来补句。
2. **没有系统逐符号核验板书，也没有官方讲义可对。** 白板是连续书写、模糊、被遮挡的；本条目没有做 A 级要求的 30 处逐符号抽核。公式（尤其 $R_B$ 的局部因子、$y\to0/\infty$ 的精确增长条件、$D^{\mathrm{ren}}$ 的上标）只按可读帧摘录并注明“整理者读图”，可能有读错/漏记。
3. **翻译可能错。** 口语中的指代、省略、残句与 math slang 可能被译得不精确；专名（Drinfeld–Gaitsgory、Deligne–Lusztig、Bernstein、Whittaker 等）保留拉丁写法，不把人名音译当核定译名。术语表里标 `本条目新增` 的是仓内暂无对应词条者，其译法可再议。
4. **引用前回录像。** 引用具体公式、定理或讲者原话前，请到 `BV1Dv411y76y` 第 5 P 的相应 `[t=hh:mm:ss]` 回看并核对原录像；本讲记只宜作线索。自动闸门 `verify_delivery.py` 只检查结构、原文对齐与版式，不证明数学或翻译正确。


## ⑥ 最终自动闸门状态（主智能体集成后）

- `source/metadata.json` 已由主智能体生成并写入（`id BLK-014`、B 级、v1.0）；其 `statistics` 与本条目实测一致：**blocks 45、asr_segments 85、raw_words 5087、timeline 14、terms 56、pdf_pages 13、anchors 49、changed_blocks 41、low_confidence_blocks 4、zh_chars_pdf 9645**。
- `python tools/export_corpus.py`：`exported 45 blocks; 14 timeline themes`，退出 0。
- `python tools/verify_delivery.py --write-report`：**PASS（680 checks）**，退出 0；原样报告见 `source/verification.txt`。
- 关于页尾：原始 large-v3 共 85 段、最后一段 end 为 **3813.94 s**，页面时长 3847 s，差 **33.06 s 为片尾静默**，不是漏块或丢段；raw 与各行 `t_end` 未改。主智能体仅把“最后语音块距页尾”的校验容差从 30 s 调到 45 s（只此一处并加注释）；最终报告为 PASS（680 checks），raw 与 `t_end` 未动。
- 整理者没有修改共享 `tools/` 的校验逻辑、没有伪造尾段，也没有为通过而改 `en_raw/t_start/t_end/frame/asr_segments`。B 级边界（未回听、未逐符号核公式、ASR 仍有不确定处）不因自动闸门 PASS 而消失；引用前回原录像。
