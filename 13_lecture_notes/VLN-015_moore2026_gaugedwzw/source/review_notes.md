# VLN-015 复核记录（幻灯片、ASR 与配套论文）

> 2026-12-18。所有抽帧、扫描指纹、原始 ASR、官方 PDF 均只在 `_local/`（gitignore），不入库。本文件留复核路径、读屏摘要与已知边界，供引用前回原视频核对。

## 1. 来源与形态

- 短链 `https://b23.tv/SYhHf6F` → `https://www.bilibili.com/video/BV1z9kozDE2T?...p=1`。view API：标题 *Topological Sector of the Gauged WZW Model - Gregory Moore*，UP 主「热爱数学的小渣渣」（mid 436609612），`pubdate=1796693541`（2026-12-08 09:32:21 Asia/Shanghai），单 P，cid `44266816959`，页面时长 3563 s。简介给 `https://www.youtube.com/@videosfromIAS/videos`。
- 标题幻灯片（t=00:00:15）写 **Topological Sector Of The Gauged WZW Model / Gregory Moore / Rutgers / IAS / November 30, 2026**。IAS 视频页题名一致（`ias.edu/video/topological-sector-gauged-wzw-model`）。
- 公开 playurl（fnval=4048，无 cookie）返回 1920×1080 AVC（id80，166194 bps）与 AAC 44.1 kHz；PyAV 实测视频流 3562.497 s（29.97 fps），音频流 3562.892 s。
- 画面 = 白色投影幻灯片（投屏区 x=240..1679、y=0..1079，1440×1080）＋右上角小窗（x≥1680，讲者）。**不是黑板**，按幻灯片类 VLN 编号；本讲无公开对应 deck PDF，只有 arXiv:2608.11308v2 论文。

## 2. 幻灯片扫描与读屏摘要

`python tools/scan_slides.py` 每 1 s 取投屏区缩小的 360×270 灰度指纹（平均绝对差阈值 2.0），共 3563 个采样点、**284 个变化候选**（`_local/frames/slides/scan.json`，候选帧只在本地）。候选中包含**逐步显示（build）**：一页会在数秒内多次改变（例如 t=00:00:05–15 标题淡入、t=00:02:10–36 逐条加字、t=00:25:45–26:24 对切幻灯片）。因此 284 不是幻灯片页数；本报告不声称逐页转写，只人工读联系表并提取稳定主题态的要点。

下表为人工读到的代表态（候选号 sNNN 可在 `_local/frames/slides/` 复现；时刻为扫描取样秒）：

| 候选/时刻 | 屏幕稳定态要点（整理者读屏，非逐字抄录） |
|---|---|
| s005 00:00:15 | 标题页：Gregory Moore, Rutgers；IAS, November 30, 2026 |
| s006 00:01:03 | 提纲七项：Introduction; GKO Theory; Gauged WZW Model; Hilbert Space on S¹; Theorem for Z-Regular Case; Conjecture for General Compact Pairs (H,G); Onwards |
| s008 00:01:32 | 与 Eliezer Rabinovici 和 Ranveer Singh 的合作；arXiv:2608.11308 与更长手稿在准备 |
| s012–s014 00:02:10–22 | 先陈述两个主问题与猜想性普遍答案；细节与例子随后 |
| s016 00:02:36 | G 紧李群正维数；k∈H⁴(BG;ℤ) level；WZW(G,k) 为 2d RCFT |
| s020 00:03:17 | H⊂G 紧李子群；非反常 H 对称性，H 通过共轭作用 WZW 场；规范且无 H-规范场动能项 → WZW(G,H;k) |
| s022 00:03:30 | 任意幺正 2d QFT 共形对称；共形维数 0 场构成交换 Frobenius 代数 ↔ 2d TFT |
| s024–s026 00:03:55–04:21 | Q1：描述 WZW(G,H;k) 的 2d TFT。H={1} 唯一真空无拓扑扇区；H=G 为 2d TFT，Frobenius 代数为 Verlinde 代数 (G,k) |
| s028–s032 00:04:40–05:34 | 手征代数=全纯场 OPE 代数；V(G,k)=有理 VOA；H⊂G 给 V(H,k̃)⊂V(G,k)，GKO VOA=commutant；GKO 理论=对角模不变 |
| s034–s042 00:06:12–06:59 | 工作假设 V_GKO 有理（已证许多情形）；按本定义 GKO 理论唯一真空；Q2：WZW(G,H;k) 与 GKO(G,H,k) 的精确关系 |
| s043–s053 00:07:09–09:20 | 两理论同 central charge、共形权相同；V=有理 VOA，MTC(V)=最高权模范畴是模张量范畴；MTC(G,k), MTC(H,k̃), MTC(G,H,k) |
| s054–s058 00:09:33–10:17 | 引用 FFRS/Kapustin–Saulina；存在交换 special symmetric haploid Frobenius 代数对象 B∈MTC(G,k)⊠_D MTC(H,k̃)^rev，局部 B-模 ≅ MTC(G,H,k)；B=⊕ n_ab L_a⊠_D L_b^rev |
| s060–s064 00:10:44–12:09 | 讲者：End(B) 有交换 Frobenius 代数结构，定义 2d TFT；图：乘法、单位、余乘法、余单位、迹；定理：H<G 连通单连通半单、Z-regular ⇒ End(B) 是所求 2d TFT |
| s066–s068 00:12:57–13:13 | Z-regular 粗略：MTC(G,H,k) 等于 Chern–Simons–Witten 理论 (G_k×H_{−k̃})/Z 的 MTC；等价于 MTC(G,H,k)≅ MTC((G_k×H_{−k̃})/Z) |
| s070–s072 00:13:29–13:37 | 猜想：此答案适用于更一般紧群对；已在超假设例子检验 |
| s074–s084 00:13:49–14:50 | 五类例子：parafermion G=SU(2)₂,H=U(1)；酉极小模型 G=Spin(4n)₁,H=[Sp(n−1)₁×SU(2)₁×SU(2)ₙ]/Γ；Maverick G=SU(3)₂,H=SO(3)₈；共形嵌入 (G₂)₁/SU(2)₁×SU(2)₃；2d QCD G=Spin(N²−1)₁,H=SU(N)/Γ_N |
| s085–s088 00:14:54–15:31 | 回答 Q2：WZW(G,H;k) ≅ GKO(G,H,k) ⊗~ End(B)；不是普通张量积，而是带扭乘积（twisting） |
| s089–s104 00:15:48–18:19 | 回顾 VOA：应力张量 T、顶点算子 Y(ψ,z)、子 VOA U、commutant C_V(U)；T_{V/U}=T_V−T_U 中心荷 c_V−c_U；共形嵌入 c_V=c_U 时 commutant 平凡；回到 V(H,k̃)⊂V(G,k) 的 V_GKO；G 连通半单取单连通覆盖 G̃，V(G,k) 由仿射李代数生成 |
| s113–s120 00:19:30–21:15 | 商去中心子群给 VOA 的 simple current 扩张（旧称整数维扩张；现代说规范 π₁(G) 一形式对称/凝聚阿贝尔任意子）；G 半单、优势整权 k 可积表示；等型分解 L_g(k,λ)=⊕_μ L_{g/h}(λ,μ)⊗L_h(k,μ)；分支空间；特征标；不采用只看环面配分函数 Z_GKO=Σ|χ_λμ|² 的定义 |
| s121–s128 00:21:28–22:14 | V_GKO 的模/分支空间重要且 nontrivial；GKO 定义澄清：有理 VOA 的对角模不变 |
| s129–s133 00:22:23–22:53 | 四问：Selection Rule（何时 L(λ,μ)≠0？）；Field Identification（何时同构？）；Fixed Point Resolution（何时可约、如何分解？）；Completeness（子表示是否生成整个 MTC？） |
| s136–s139 00:23:22–23:50 | Z-regular 特例答案：选择定则 L(λ,μ)≠0 ⇔ Z 在 L_g(λ), L_h(μ) 上按同一特征标；场识别：Wilson 线 W_G(λ)⊗W_H(μ)^rev ≅ W_G(λ′)⊗W_H(μ′)^rev 当且仅当由闭合到 Z 的奇异规范变换联系 |
| s140–s144 00:23:55–24:47 | simple current：量子维数 d_j=S_{j1}/S_{11}=1；Verlinde 定理 ⇒ 融合下阿贝尔群；取共形维数差整数的对 (J,J′)，融合成群 G^s_id；场识别 L(λ,μ)≅L(Jλ,J′μ)；Z-regular 时这些是全部场识别 |
| s145–s153 00:24:56–26:24 | Z-regular 五条件：①所有 L(λ,μ) 不可约；②所有选择定则来自 G^s_id 作用（simple current 对绕 (λ,μ) 得原 Wilson 线）；③所有场识别来自 G^s_id；④G^s_id 在 ℰ 上无不动点；⑤G_k,H_k̃ 均非 (E₈)₂。注：Out(g)×Out(h) 子群 G⁰_id ≅ Z=Z(G)∩Z(H)，除 (E₈)₂ 情形外 ≅G^s_id；两作用一致 |
| s154–s163 00:26:33–27:46 | 进入 Gauged WZW Model：H 通过共轭左作用；世界面 Σ 定向＋度规、主 H-丛 P 与联络 ∇；H-作用是共轭，相伴 G-丛截面 = WZW 场 g；对 (P,∇,g) 同构类求和；作用量 ∫(1/e²)||F||²+S_top+S_WZW(g;∇)；S_top 含 θ∫c₁(P)+⟨α,w²(P)⟩+… |
| s164–s170 00:28:10–29:23 | 文献显式规范 WZW 公式只对平凡主 H-丛（g:Σ→G）：动能项+k WZ(g)+规范附加项；一般须微分上同调（Freed）；U(1) 高斯模型：普通 WZ 项=0，但规范项=微分上同调乘积 Ĥ¹(Σ)×Ĥ²(Σ)→Ĥ¹(pt)=ℝ/ℤ |
| s171–s176 00:29:50–30:51 | 定义规范 WZW：S_top=0 并耦合规范场；研究圆上 Hilbert 空间；规范变换群=H 环路群 LH，嵌入 G 环路群 level k 中心扩张；Gauss 律：取 LH-不变态；e²→∞ 极限：规范不变有限能量态 = WZW Hilbert 空间的 LH-不变量 |
| s177–s186 00:31:00–32:59 | 一般 (V₁⊗V₂)^G≠V₁^G⊗V₂^G；取 H 连通单连通，LH 由 Lie(H) 生成；正交基 A^a；作用 J_n^a+\tilde J_{-n}^a；再取 G 连通单连通，WZW 圆上 Hilbert 空间按 G 环路群酉不可约表示分解，分支到 H；核只当 μ=μ̃ 非零，一维 Ishibashi 态 |μ⟩⟩ |
| s187–s193 00:33:00–35:00 | 得出式 (*)：ℋ^WZW(S¹)≅⊕_{(λ,μ)∈ℰ}|L(λ,μ)|²⊗ℂ|μ⟩⟩；问 Ishibashi 态；rigged Hilbert 空间、平面波、q^{L₀}；讲者承认略过泛函分析细节 |
| s194–s203 00:36:09–37:55 | 证明 Z-regular 定理：GKO 不可约表示 W_r 对应 G^s_id 在 ℰ 上轨道；重写 (*) 为 ⊕_r |W_r|²⊗(⊕_{(J,J′)∈G^s_id}ℂ|J′μ⟩)；固定轨道 R 取代表 μ_*；简并空间 |
| s204–s212 00:37:57–39:44 | 简并空间 ≅ 稳定子群代数 ≅ ℂ[G^s_id]=ℂ[Z]；ℂ[Z] 交换 Frobenius 代数→2d TFT；所有 r：M_r≅End(B)（向量空间）；r=1：M₁=End(B) 作为交换 Frobenius 代数；r≠1：M_r 秩1自由 End(B)-模；故写 WZW(G,H;k)=GKO(G,H,k)⊗~End(B)，非直积；定理完成 |
| s213–s216 00:39:57–40:31 | 例子 k=1 Ising c=1/2：G=SU(2)₁×SU(2)₁,H=SU(2)₂；ℋ^WZW ≅ |Vir(h=0)|²⊗End(B) ⊕ |Vir(h=1/2)|²⊗End(B) ⊕ 自旋场(1/16)非平凡模；End(B)二维由 Ishibashi 态张成 |
| s217–s220 00:41:02–41:53 | Q2 猜想：End(B) 总给拓扑扇区；利用 B 的交换特殊对称 haploid Frobenius 性质得交换代数；图示乘法/余乘法/迹 |
| s221–s230 00:42:00–44:30 | 推广：G 连通单连通，H 连通非单连通（H=H̃/Z_H）；分阶段 Gauss 律：先 LH̃ 单位连通分支，再 π₀(LH)=Z_H；作用只在 Ishibashi 态上；公式仅在 Z_H 对优势整权无不动点时成立；有不动点很乱但知精确答案 |
| s231–s240 00:44:44–46:05 | 不继续的原因：需处理选择定则、场识别、不动点分解；猜想想已检多个非平凡例；Maverick SU(3)₂/SO(3)₈：六个 GKO 不可约表示，MTC(SO(3),8) 四个单对象 I,X,Y^±；B 显式；真空模乘 End(B)，其余模乘秩1自由模，显式 |
| s241–s248 00:46:24–47:29 | Summary 4 条：ℋ^WZW 的 2d Frobenius 代数 End(B)；适当定义 GKO 后 WZW≅GKO⊗~End(B)；Z-regular 已证、一般紧群对猜想；已检多个例子。Onwards：一般性？0,1-form symmetries；2d YM+fermions |
| s251–s257 00:48:06–49:15 | KORS 论文：Yang–Mills＋Majorana 费米子（实向量空间、双线性型 ⇒ O(R)）；规范群 H×O(R)；用 Witten 非阿贝尔玻色化积掉 ψ 得 level1 WZW 耦合 H；取 IR 极限得 Spin(R) 规范 H level1；很多微妙处；用 quiche/sandwich 图像理解 End(B) |
| s258 00:49:39 | Eliezer 的问题：弦论/弦宇宙学应用需非紧群；如 Witten 二维弦黑洞 SL(2,ℝ)/U(1) 陪集 |
| s259–s264 00:50:18–51:05 | 提问 large k 是否半经典；讲者“有点怀疑”，想起 KORS 反例；画面切到 PowerPoint 编辑/幻灯片浏览界面（寻找补充幻灯片） |
| s275 00:51:29 | Supplemental Slides 2: Spin(N²−1)₁/(SU(N)/Γ_N)_N；展示至约 58:08 |
| s276–s283 00:58:08–58:16 | 回到 SU(3)₂/SO(3)₈ 的 ℋ^WZW 分解式（论文 (5.18)）；讲述拓扑扇区为 End(B) 而其他扇区为各自由模；续问答至 00:59:23 |

## 3. ASR

- 工具：`tools/asr.py`（faster-whisper 1.2.1 / large-v3 / CTranslate2 4.9.3 / CUDA float16 / beam 5 / VAD 关 / 1800 s 块；初始提示只含专名表）。两块 0–1800 s、1800–3563 s 分别 659 s、619 s 墙钟；得到 `_local/asr/v3.json/.srt` 共 822 段（408＋414），7956 个词。
- `tools/segment.py` 保持每个 ASR 段完整，按“≥45 s 且句末标点，或 ≥72 s 硬切”得 **69 块**（`t_start`为块首段 start，`t_end`为块末段 end，frame为中点；t=0 到 3558.86，最大空档5.52 s）。
- 中译与英文轻校在 `tools` 之外由编辑流程完成；发布层 JSONL 同时保留 `en_raw`、`en`、`zh`。不把校正后的英文冒充未改 ASR。

## 4. 关键公式/主结果的跨源核对

| 录像/屏幕 | 论文核对点 | 结论 |
|---|---|---|
| s058–s064 的 B 与 End(B) | §2.31；§4.34–(4.36)，定理4.1 | 公式与定理一致；本讲记标 [p 无论文页码] 而引 arXiv v2 式号 |
| s070–s072 猜想 | 摘要；引论末；§5 式(5.1) | 对任意紧群对 H<G 的猜想一致；G 正维数 |
| s085–s088 带扭张量积 | (1.6) 附近/摘要，定理4.1及4.36后说明 | 非普通QFT张量积；真空扇区张量 End(B)，其他扇区为 rank-1 free End(B)-module |
| s136–s153 Z-正则 | §4.1、定义与定理4.1附近 | 五条件与讲者投屏一致；例外(E8)₂ |
| s186–s193 (*) | 式(4.26)附近 | 与论文状态空间公式一致；讲者的 Ishibashi 态版本 |
| s194–s212 证明 | §4.1 (4.29)--(4.36) | 群代数 C[Z]；M_r 的模结构一致 |
| s213–s216 Ising | 例1，式(4.38)--(4.40) | c_k=1−6/((k+2)(k+3))；k=1 c=1/2；End(B)≅C[Z₂]；U(1) 的2与 Ising 的2 |
| s231–s240 Maverick | §5.4 | G=SU(3)₂,H=SO(3)₈；GKO VOA 6不可约；MTC四个单对象；End(B)二维；定理/模结构一致 |
| s251–s257 KORS应用 | §6.1–6.2 | YM+adjoint Majorana fermions；非阿贝尔玻色化与IR极限的对应一致；非紧弦论展望以论文为参照 |

## 5. 已知边界（引用前必读）

1. **B级，不是A级**：未逐句人工回听；未对30处公式逐符号回帧核验；ASR错听与口语重复可能造成个别误译。
2. **问答段最弱**：约00:50:18–00:59:23 多重ASR误听（`quiche`↔`Kish`、`trans-Simons`/`Turaev–Simons`、`GMO-G`/`G/G`、`TKL`/`GKO` 等）。讲记对该段用概括与〔ASR多处不清，待核〕，没有把猜测当定理；引文只保留清楚的。
3. **幻灯片数不是284页**：284是1s采样的变化候选，含build。报告只对稳定主题态读屏摘要，不声称逐页完整转写；原幻灯片图像/视频不入库。
4. **论文与录像非同一文本**：论文标题为 *A Comment On Topological Degeneracy in Gauged WZW Models*，是讲者所说“去年八月论文”（v2已修订）；长手稿尚未公开。讲记的公式/定理以录像与屏幕为主，方括号式号与个别完整分解（如 Ising (4.39)、Maverick (5.18)）是整理者据论文补的校注，已标明。
5. **颜色/字体**：幻灯片白底黑/紫/红/绿字，小字人名与参考文献仅部分清晰（如 Cordova–Garcia-Sepulveda、Komargodski–Ohmori–Roumpedakis–Seifnashri、Cordova/García 等按论文英文名校正）；ASR中“Nadia/Zyberg/Ostrich/Frohlich...”为误识，正确为 Nadia? 不补；已知名字按论文/公开文献修正为 Ostrik、Kirillov、Fröhlich、Fuchs、Runkel、Schweigert、Kapustin、Saulina、Seiberg、Moore、Verlinde。
6. **元数据日期**：录制日2026-11-30来自标题页与IAS页题名；B站上传2026-12-08。arXiv v1 Aug11 2026、v2 Oct6 2026；不是同一日期。
7. **许可**：B站公开转载可访问不等于开放许可；原录像/幻灯片版权 IAS 与讲者，论文 CC BY4.0。原始PDF、视频、音频、帧、未校 ASR 不入库；引用请署名并链接原页。
