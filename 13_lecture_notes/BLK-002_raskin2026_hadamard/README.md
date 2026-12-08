# BLK-002 · Raskin 2026-03 Hadamard 讲座 · 几何 Langlands 的若干方面（六讲）

> 黑板讲座（无讲义页、无官方字幕）→ 英中对照语料，与 `08_source_code/SY02-47_...讲义` 的章节逐块对齐。
> 与 `BLK-001` 同一作者、同一主线；六讲共 12.4 小时，按分讲（`source/p1..p6`）落地，本 README 是系列级总卡。

## 元数据卡（§4，系列级）

| 字段 | 值 |
| --- | --- |
| `id` | `BLK-002` |
| 题名 | Some aspects of the geometric Langlands program（Hadamard Lectures 2026，共 6 讲） |
| 讲者/机构 | Sam Raskin / Yale University（Faculty of Arts and Sciences） |
| 场合 | Hadamard Lectures，2026-03-11 至 03-18 |
| 来源 | Bilibili `BV1pKwNzrEKK`（6 P，UP 主「筑桥者Hagi」；无官方字幕） |
| 总时长 | 12 小时 22 分 44 秒（44564 s） |
| 分讲 | 1/6 7301 s ｜ 2/6 6466 s ｜ 3/6 7619 s ｜ 4/6 7233 s ｜ 5/6 8044 s ｜ 6/6 7901 s |
| 语言 | 音轨 en；语料 en + zh |
| 提取日期 | 2026-11-29 起（每日一单元，见 `13_lecture_notes/视频语料排队_2026-11.md`） |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper 1.2.1 `large-v3`（CUDA, float16）/ 人工纠错表 + 逐块锚点判定 / 子代理分批翻译 |
| 质量等级 | **B（未核）** |
| 权利 | 转写、对齐、译文：CC BY 4.0；原视频音轨与画面**不入仓**（`_local/` 已 gitignore） |

## 分讲进度

| 分讲 | 时长 | 视频 cid | 状态 | 产物 |
| --- | ---: | --- | --- | --- |
| 1/6 | 02:01:41 | 36633380661 | **完成**（B 级，115 块） | `source/p1/` |
| 2/6 | 01:47:46 | 36656514640 | **完成**（B 级，100 块） | `source/p2/` |
| 3/6 | 02:06:59 | 36678993563 | **完成**（B 级，124 块，跨两日） | `source/p3/` |
| 4/6 | 02:00:33 | 36751150012 | **完成**（B 级，118 块，跨两日） | `source/p4/` |
| 5/6 | 02:14:04 | 36776249857 | **完成**（B 级，128 块，跨两日） | `source/p5/` |
| 6/6 | 02:11:41 | 36844864971 | **完成**（B 级，128 块，跨两日） | `source/p6/` |

## p1 规模与质量（2026-11-29）

| 指标 | 值 |
| --- | --- |
| 时长 / 覆盖 | 02:01:44（0.0–7295.4 s，121.6 分钟成块） |
| ASR | 206 段 / 12542 词（原始，未清洗） |
| 纠错表 | 67 条规则，命中 50 条、131 处替换 |
| 块 | 115 块，均 62 s |
| 英文 / 中文 | 12539 词 / 66844 字符；中文 22570 字符 |
| 锚点 | 12 个（100% 可在讲义 tex 里 grep 到），70 块锚住，45 块 `aside` |
| 置信度 | high 68 / medium 44 / low 3 |
| 页码分布 | p3: 40 · p4: 5 · p12: 20 · p13: 4 · p15: 17 · p18: 29 |
| 小节分布 | §1.1: 45 · §4.1: 24 · §4.2: 14 · §4.3: 3 · §5.2: 29（§1.2/1.3/2.x/3.x 本讲未讲） |
| 资料卡 | 6 张（`categorical-geometric-langlands`、`correction/perverse-lisse-swap`、`correction/holonomic-vs-holomorphic`、`correction/rep-g-vs-rep-gdual`、`concept/geometric-satake`、`concept/hecke-eigensheaf`） |
| 听不清 | 20 处 `〔?〕` |
| 自检 | `tools/check_all.py` 6/6 |

**页码口径**：`page` 取讲义 tex 里 `\srcpage{N}` 的页码 +1（与 BLK-001 同一口径）。§1.1 → p3、§4.1 → p12、§4.2/§4.3 → p15、§5.2 → p18。

**p1 已知问题**（写进每块的 `confidence`）：

1. ASR 术语错得厉害，靠 67 条纠错规则压到可用；残留（`chiral`、`unmarked` 一类）多为讲者口语与数学混说，未强改。
2. §5.2 页码按 `\srcpage{17}`+1 = p18 记，讲义正文该节实际跨 p17–18；块级只记起始页。
3. 45 块 `aside` 多为观众提问、镜子对称类比、场论闲谈；其中 3 块 `confidence=low`（D-module 与无限秩局部系统的混淆讲者自己也没说清）。
4. 观众提问的应答里人名（Maxime、Andre 一类）照音记，未核。
5. 第 1 讲是六讲导论，讲了他的个人路线，与讲义 §1.1 只是「同题不同版」——锚点标到最近的小节，不改写讲义。

## p2 规模与质量（2026-11-29 起，全讲跨两日）

| 指标 | 值 |
| --- | --- |
| 时长 / 覆盖 | 01:47:46（0.0–6457.7 s，107.6 分钟成块；5400 s 处按完整句切两段：11-29 做 0–01:31:15 的 83 块，11-30 续完余下 17 块） |
| ASR | 168 段 / 9926 词（原始，未清洗） |
| 纠错表 | 115 条规则，命中 52 条、163 处替换 |
| 块 | 100 块，均 65 s |
| 英文 / 中文 | 9929 词 / 53534 字符；中文 19274 字 |
| 锚点 | 15 个（100% 可在讲义 tex 里 grep 到），93 块锚住，7 块 `aside` |
| 置信度 | high 51 / medium 49 / low 0 |
| 页码分布 | p18: 71 · p16: 25 · p3: 2 · p12: 2 |
| 小节分布 | §5.2: 71 · §5.1: 25 · §1.1: 2 · §4.1: 2（§2、§3 本讲未讲） |
| 资料卡 | 5 张（`categorical-geometric-langlands`、`coefficient-functor`、`whittaker-coefficient`、`hecke-eigensheaf`、`fourier-deligne-transform`） |
| 听不清 | 22 处 `〔?〕` |
| 自检 | `tools/check_all.py` 6/6（全量） |

**p2 已知问题**：

1. 全讲 01:47:46，超过 100 分钟单元上限，按 90 分钟切两段：11-29 做 0–01:31:15（83 块），11-30 续完 01:31:15–01:47:46（17 块）；两段合起来才是完整一讲。
2. 讲者本讲没有讲 §2、§3；实际内容是 §1.1/§4.1 的回顾 + §5.2 范畴化 Langlands + §5.1 Whittaker 系数。`notes_map` 表里的「讲次」是**讲义自身**的讲次编号，不是 Hadamard 系列第几讲。
3. ASR 对 `G∨`、`Shv`、`LocSys`、`QCoh` 一类记号错得较散，115 条纠错规则压到可用；残留 22 处 `〔?〕` 集中在观众提问和讲者自我打断处。
4. §5.1 页码按 `\srcpage{15}`+1 = p16，§5.2 按 `\srcpage{17}`+1 = p18；块级只记起始页。
5. 翻译子代理对 `spun-in omega`、`GM`、`LG_coarse`、`Xi-fun-loxis` 等按上下文归一（`Bun_N^Ω`、`G_m`、`LG_coarse`、`X^I`/`LocSys`），未逐字保留 ASR 原样；ASR 把人名念错处（`Kesselman-Schlake`/`Kesselman-Schleicher`）按上下文还原为 Casselman–Shalika 并加一次 `〔?〕`。


## p3 规模与质量（2026-12-01 起，全讲跨两日）

| 指标 | 值 |
| --- | --- |
| 时长 / 覆盖 | 02:06:59（0.0–7612.9 s，126.7 分钟成块）；12-01 做 0–5424.2 s 的 91 块，12-02 续 5424.2–7612.9 s 的 33 块，共 124 块 |
| ASR | 207 段（原始，未清洗） |
| 纠错表 | 159 条规则，命中 76 条、210 处替换 |
| 块 | 124 块，均 60 s |
| 英文 / 中文 | 12586 词 / 21900 字 |
| 锚点 | 10 个（100% 可在讲义 tex 里 grep 到），116 块锚住，8 块 `aside` |
| 置信度 | high 37 / medium 86 / low 1 |
| 页码分布 | p18: 67 · p7: 45 · p16: 12 |
| 小节分布 | §5.2: 67 · §2.1: 45 · §5.1: 12（§1、§3、§4 本讲未讲） |
| 资料卡 | 4 张（`categorical-geometric-langlands`、`coefficient-functor`、`whittaker-coefficient`、`cuspidal-sheaf`） |
| 听不清 | 23 处 `〔?〕` |
| 自检 | `tools/check_all.py` 6/6（全量） |

**p3 已知问题**：

1. 全讲 02:06:59 超过 100 分钟单元上限，也超过 90 分钟切分线：12-01 做 0–5400 s（末块跨到 5424.2 s，91 块），12-02 续 5424.2–7612.9 s（33 块）；两段合起来才是完整一讲。
2. 本讲不按讲义顺序：前半是 Eisenstein 级数（常数项函子的左伴随）＋ Drinfeld–Gaitsgory 第二伴随的证明 outline，中段是 Zastava/除子/紧化 Eisenstein，后段是 Raskin–Joachim 紧生成、AG 代数与 tempered 子范畴；12-02 的尾段又接上 Casselman–Shalika 公式、Karoubi 生成、Beraldo 的 tempered 等价与「AG 整体截面只是标量」的示范计算。讲义 §2.1 只有常数项/尖点，§5.2 没有 tempered/AG 的条目，故锚点只钉到最近的定理（`thm:second-adjoint` 35 块、`thm:action-factors` 19 块、`thm:categorical-ultimate` 18 块、`rem:proof` 17 块、`def:whittaker0` 11 块、`thm:LG` 7 块），新内容一律 `confidence=medium`，不改写讲义。
3. ASR 把 "P lower shriek and Q upper star" 听反成 "P upper shriek and Q lower star"（块 2），已加纠错规则第 159 条；`Betty`、`Etal-Shieves`、`sheath` 4 处残留未强改（不损语义，英文列可见）。
4. §5.1 的 2 块只是讲者顺带提 Whittaker 系数（GL_n 特征周期、Taylor 的改进），不是 §5.1 正文；`notes_map` 按最近条目挂 `def:whittaker0`。
5. 翻译子代理对 `spun-in omega`、`LG_coarse`、`O-loxus B∨` 一类按上下文归一（`Bun_N^Ω`、`LG_coarse`、`O_{LocSys_{B∨}}`），ASR 残缺处保留 `〔?〕`；ASR 把人名念错处按上下文还原为 Beraldo、Vilonen、Arinkin、Gaitsgory，`bar back`/`Barbeck` 两处即 Beraldo。

## p4 规模与质量（2026-12-03 至 12-04，全讲跨两日）

| 指标 | 值 |
| --- | --- |
| 时长 / 覆盖 | 02:00:33（0.0–7223.3 s，120.4 分钟成块）；12-03 做 0–5375.2 s 的 88 块（id 0–87），12-04 续 5375.2–7223.3 s 的 30 块（id 88–117），共 118 块 |
| ASR | 193 段 / 11764 词（原始，未清洗；分 4 个 1800 s chunk 跑完，chunk 内 wall 201/199/156/175/2 s） |
| 纠错表 | 205 条规则，命中 59 条、173 处替换 |
| 块 | 118 块，均 61 s |
| 英文 / 中文 | 11764 词 / 22466 字 |
| 锚点 | 7 个（100% 可在讲义 tex 里 grep 到），95 块锚住，23 块 `aside` |
| 置信度 | high 69 / medium 49 / low 0 |
| 页码分布 | p18: 110 · p16: 8 |
| 小节分布 | §5.2: 110 · §5.1: 8 |
| 资料卡 | 4 张（`categorical-geometric-langlands`、`whittaker-coefficient`、`coefficient-functor`、`cuspidal-sheaf`） |
| 听不清 | 6 处 `〔?〕` |
| 自检 | `tools/check_all.py` 6/6（全量） |

**p4 已知问题**：

1. 全讲 02:00:33 超过 100 分钟单元上限：12-03 做 0–5375.2 s（块 0–87），12-04 续 5375.2–7223.3 s（块 88–117，seg 144–192）；两段合起来才是完整一讲。
2. 开场板书即写明 "Goal: outline the proof of dR GLC, uses some input from the theory of KM localization"，整场是 §5.2 `rem:proof` 的证明 outline，不是 §2.2/§3.1 系数函子正文；8 块 Whittaker 系数（`thm:coeff-ff`、`def:whittaker0`）钉在 §5.1。
3. 末段转一般 derived 代数几何（quasi-smooth、Lefschetz 数、Krull 维与 virtual dimension）：讲者用 Beilinson–Drinfeld 的虚拟维数估计把 dR 几何 Langlands 的余维界收尾；讲义无对应条目，锚点挂 `rem:concrete`、`confidence=medium`。
4. ASR 错在 `G∨`、`LocSys`、`Bun_G`、Whittaker 语汇与人名；205 条规则压到可用。讲者口语用 `locus` 指 `LocSys`，只在 `locus G-check` 一类固定搭配上归一，不全局替换（英文列保留原话）。第二段人名崩得更散：`Balanson-Drinfeld`/`Bales and Drinfeld` 即 Beilinson–Drinfeld，`Dillon-Mumford` 即 Deligne–Mumford，`Nitu`/`Nieto` 照音保留。
5. 翻译子代理把 ASR 崩坏处按上下文归一（`QCoh(LocSys)`、`de Rham`、`Bun_N^Ω`、`Frenkel–Gaitsgory–Vilonen`），不确定处 6 处保留 `〔?〕`（第二段新增 id 102 `after this flowing`）；`IndCoh nilp`、`locus irreducible` 一类记号照原文保留。

## p5 规模与质量（2026-12-05 起，全讲跨两日）

| 指标 | 值 |
| --- | --- |
| 时长 / 覆盖 | 全讲 02:14:04（0.0–8038.2 s，134.0 分钟成块；5444.2 s 处按完整句切两段：12-05 做 0–5444.2 s 的 85 块，12-06 续完 5444.2–8038.2 s 的 43 块） |
| ASR | 214 段 / 12259 词（原始，未清洗；分 5 个 1800 s chunk 跑完，chunk 内 wall 176/136/126/122/76 s） |
| 纠错表 | 143 条规则，命中 112 条、266 处替换 |
| 块 | 128 块，均 63 s |
| 英文 / 中文 | 12227 词 / 23990 字符（其中汉字 16640 字） |
| 锚点 | 5 个（100% 可在讲义 tex 里 grep 到），87 块锚住，41 块 `aside` |
| 置信度 | high 59 / medium 69 / low 0 |
| 页码分布 | p18: 128 |
| 小节分布 | §5.2: 128（§1.1–§5.1 本讲未讲） |
| 资料卡 | 3 张（`categorical-geometric-langlands`、`hecke-eigensheaf`、`geometric-satake`），26 处挂卡 |
| 听不清 | 18 处 `〔?〕`（中文侧；英文 ASR 未加标记） |
| 自检 | `tools/check_all.py` 6/6（全量） |

**p5 已知问题**：

1. 全讲 02:14:04 超过 100 分钟单元上限：按 90 分钟切两段，12-05 做 0–5444.2 s（块 0–84），12-06 续 5444.2–8038.2 s（块 85–127，seg 145–213）；两段合起来才是完整一讲。
2. 本讲**不在讲义正文的几何 GLC 谱系里**：整场是正特征 p 与算术一侧（Q̄ℓ 层的 DG 大类与对偶性 / trace、AGK–RRV 的 self-duality、Frobenius trace ≅ G(F_q) 上紧支撑函数、`LocSys_arith` 与 Beraldo–Lin–Reeves、与 Gaitsgory 合作的正特征 GLC）。讲义无对应条目，锚点只挂 §5.2 的 5 个 entry；新内容 `confidence` 多为 medium（128 块中 high 59 / medium 69），不改写讲义。
3. 本讲 Q&A 极密：41 块 `aside`（约 1/3 篇幅），含开场 derived Satake、混合特征下的 nearby cycles / 野分歧、`LocSys_arith` 的几何（ω 与 O、余切复形、准光滑）与收尾致谢；这些不挂锚点。主定理与证明纲要分别钉 `thm:categorical-ultimate`（32 块）与 `rem:proof`（27 块），118、121 的形式推论钉 `thm:LG`（全讲 9 块）。
4. ASR 错在 `Bun_G`、`LocSys`、`G∨`、`Q̄ℓ`、`ℓ-adic`、`Shtuka`、`Witt` 与人名：讲者念的 "Kang–Zhui"、"Simon Sheeter"、"von Söldner-Forg"/"Vinson" 照音保留或按上下文归一为 V. Lafforgue 一系；143 条规则压到可用，`Etal`、`locus`、`least sheaves` 一类只在固定搭配上归一。
5. 翻译子代理把 ASR 崩坏处按上下文归一，不确定处中文侧共 18 处 `〔?〕`（第一段 11 处，第二段 id 85/92/97/99/126/127 新增 7 处）；`IndCoh nilp`、`locus irreducible`、`Beilinson projector` 一类记号照原文保留。英文列保留原话，不加标记。

## p6 规模与质量（2026-12-07 至 12-08，全讲跨两日）

| 指标 | 值 |
| --- | --- |
| 时长 / 覆盖 | 全讲 02:11:41（0.0–7893.8 s，131.6 分钟成块）；5400 s 处按完整句切两段：12-07 做 0–5400 s 的 84 块（id 0–83），12-08 续完 5400–7893.8 s 的 44 块（id 84–127），共 128 块 |
| ASR | 218 段 / 12442 词（原始，未清洗；5 个 1800 s chunk，wall 157/136/127/134/66 s） |
| 纠错表 | 134 条规则（`mk_fixes_p6.py` 生成），fix_asr 命中 114 条、264 处替换 |
| 块 | 128 块，均 64 s（`make_blocks 340` 切 128 块；第二段沿用 `align.py` 的 id 84–127） |
| 英文 / 中文 | 12302 词 / 中文 24111 字符（其中汉字 16670 字） |
| 锚点 | 4 个（`thm:categorical-ultimate` 19 / `rem:concrete` 44 / `thm:LG` 7 / `rem:proof` 23，100% 可在讲义 tex 里 grep 到），93 块锚住，35 块 `aside` |
| 置信度 | high 69 / medium 59 / low 0 |
| 页码分布 | p18: 128 |
| 小节分布 | §5.2: 128 |
| 资料卡 | 3 张（`categorical-geometric-langlands`、`hecke-eigensheaf`、`whittaker-coefficient`） |
| 听不清 | 17 处 `〔?〕`（中文侧；`GUR`、`YI` 一类照音保留） |
| 自检 | `tools/check_all.py` 6/6（全量：结尾、时间码、锚点、术语、卡片、统计） |

**p6 已知问题**：

1. 全讲 02:11:41 超过 100 分钟单元上限：按 90 分钟切两段，12-07 做 0–5400 s（块 0–83，seg 0–147），12-08 续 5400–7893.8 s（块 84–127，seg 148–217）；两段合起来才是完整一讲。
2. 本讲**同样不在讲义正文的几何 GLC 谱系里**（讲义只到 §5），整场讲 `IndCoh_Nilp(LocSys)` 的过滤、Arthur SL_2 与 excursion 代数、fake automorphic forms、L_E 线束与 `Γ(LocSys_{H_E}, L_E)` 定理（与 Dennis Gaitsgory、Vincent Lafforgue 合作）；锚点只挂 §5.2 的 4 个 entry，新内容 `confidence` 多为 medium（128 块中 high 69 / medium 59），不改写讲义。
3. 本讲 Q&A 与插话占 35 块 `aside`，含第二段末尾的 Eisenstein 级数与常数项、`L_E` 构造细节（`Ger_E`、正交丛、Heisenberg 扩张）、与 Ben-Zvi–Venkatesh 的谱相对 Langlands 问答，以及 Lusztig–Spaltenstein 对偶、特殊幂零与 chromatic 类比的收尾；这些不挂锚点。主定理与证明纲要分别钉 `thm:categorical-ultimate`（19 块）与 `rem:proof`（23 块），`rem:concrete`（44 块）承载具体化与例子，`thm:LG`（7 块）是 `Γ(LocSys_{H_E}, L_E)` 的形式推论。
4. ASR 错在 `LocSys`（"locus"）、`Bun_G`（"bungee"）、`G∨`（"G-check"）、`Ger_E`（"gerb"）、`Fil^0`、`Q̄ℓ`（"QL bar"）、`Hecke`（"hecky/henkey"）与 "honest"→"hospital" 一类：134 条规则压到可用；仍存 `GUR`（id 47）、`YI`（id 54）两处不明记号与 17 处 `〔?〕`，未臆造。
5. 讲者口语与数学混说、"so/right/yeah" 密度很高，译文保留了自我纠正痕迹；`LocSys_{H_E^±}`、`μ_2`-twist、`Sp_4` 反例（Saito–Kurokawa）一类按冻结术语表处理。
6. 全讲覆盖 theorem 1（约 8:52 起）、过滤与 SL_2 例、`Γ(LocSys_{H_E}, L_E)` 同构、fake forms 与 Arthur 参数、Ramanujan 的推出（约 80:41）、Whittaker 与第 0 层（约 91:26）、L_E 的构造（约 98:28 起）；第二段 5400 s 后接 Eisenstein/常数项、`L_E` 的几何实现与 Ben-Zvi–Venkatesh 合作方向的问答。每块时间码（`**[hh:mm:ss–hh:mm:ss]**`）见 `source/p6/BLK-002_p6_corpus_en_zh.md`。

## 目录

| 路径 | 内容 |
| --- | --- |
| `source/p<N>/BLK-002_p<N>_asr.jsonl` | 原始 ASR 段（**不做修正**；p1 沿用旧名 `.jsonl`，p2 起为 `.json`） |
| `source/p<N>/BLK-002_p<N>_asr.srt` | 同上，SRT 字幕（原始） |
| `source/p<N>/BLK-002_p<N>_fixes.tsv` | 人工纠错表（真制表符，`wrong<TAB>right`） |
| `source/p<N>/BLK-002_p<N>_asr_fixed.json` | 纠错后的段（派生，可重跑） |
| `source/p<N>/BLK-002_p<N>_blocks.jsonl` | 按长度/静音切块（t0/t1/segs/en） |
| `source/p<N>/BLK-002_p<N>_alignment.jsonl` | **主产物**：块 × {id,t0,t1,page,section,anchor,kind,en,zh,cards,confidence} |
| `source/p<N>/BLK-002_p<N>_corpus_en.md` | 人读版（英文，带时间戳与锚点） |
| `source/p<N>/BLK-002_p<N>_corpus_en_zh.md` | 人读版（英中对照，带时间戳与锚点） |
| `source/p<N>/BLK-002_p<N>_notes_map.md` | 讲义各小节 ↔ 视频块 / 卡片 |
| `source/p<N>/BLK-002_p<N>_cards_hits.jsonl` | 语料里被讲到的 `datasets/raskin_glc` 资料卡 |
| `tools/` | 流水线脚本（见 `tools/README.md`，无本机绝对路径；`BLK_PART=p1` 选分讲） |
| `_local/` | gitignore：视频、音频、抽帧、ASR 模型、翻译批次 |

## 复现（以 p1 为例）

```bash
export BLK_WORK=$PWD/_local BLK_PART=p1 BLK_MODEL=.../models/large-v3
BLK_BATCH=4 python tools/asr.py $BLK_WORK/had/audio/p1.m4s $BLK_WORK/had/asr/p1 1800   # 6G 显存只够 batch=4
python tools/fix_asr.py $BLK_WORK/had/asr/p1.json source/p1/BLK-002_p1_asr_fixed.json
python tools/make_blocks.py source/p1/BLK-002_p1_asr_fixed.json source/p1/BLK-002_p1_blocks.jsonl 340
python tools/align.py && python tools/translate_batches.py --per 15
python tools/collect_zh.py && python tools/build_deliverables.py && python tools/check_all.py
```

p2 的锚点表在 `tools/spec_p2.py`，分批用 `--per 14`；全讲（100 块）跨两日续做时，第一段可加 `--until 5400` 只取前 83 块，次日去掉 `--until` 全量重跑（`align.py` 按 id 保留已译 `zh`）：

```bash
BLK_PART=p2 python tools/align.py --spec tools/spec_p2.py
BLK_PART=p2 python tools/translate_batches.py --per 14
BLK_PART=p2 python tools/collect_zh.py && BLK_PART=p2 python tools/build_deliverables.py
BLK_PART=p2 python tools/gen_notes_map.py && BLK_PART=p2 python tools/check_all.py
```

p3 的锚点表在 `tools/spec_p3.py`；全讲 02:06:59 跨两日，第一段加 `--until 5400`：

```bash
BLK_PART=p3 python tools/align.py --spec tools/spec_p3.py --until 5400
BLK_PART=p3 python tools/translate_batches.py --per 14 --until 5400
BLK_PART=p3 python tools/collect_zh.py && BLK_PART=p3 python tools/build_deliverables.py
BLK_PART=p3 python tools/gen_notes_map.py && BLK_PART=p3 python tools/check_all.py --partial
```

次日续做：去掉 `--until` 与 `--partial`，`align.py` 按 id 保留已译 `zh`。p3 已于 12-02 按此续完（`spec_p3.py` 尾部补了 seg 149–206 的 32 条范围，块 91–123），全量 124 块 6/6：

```bash
BLK_PART=p3 python tools/align.py --spec tools/spec_p3.py
BLK_PART=p3 python tools/collect_zh.py && BLK_PART=p3 python tools/build_deliverables.py
BLK_PART=p3 python tools/gen_notes_map.py && BLK_PART=p3 python tools/check_all.py
```

p5 的锚点表在 `tools/spec_p5.py`（全讲 128 块，覆盖 seg 0–213）；全讲 02:14:04，12-05 只做 0–5444.2 s（块 0–84），12-06 续完：

```bash
BLK_PART=p5 python tools/align.py --spec tools/spec_p5.py
# 第二段 43 块（85–127）的翻译批次在 _local/had/trans/p5/batch_07..09（--per 15）
BLK_PART=p5 python tools/collect_zh.py && BLK_PART=p5 python tools/build_deliverables.py
BLK_PART=p5 python tools/gen_notes_map.py && BLK_PART=p5 python tools/check_all.py
```

`spec_p5.py` 尾部 43 条范围（seg 145–213）是 12-06 补的：89–97、108–117、119–120、122–127 记 `aside`，98–107 钉 `rem:proof`，85–88 钉 `thm:categorical-ultimate`。
