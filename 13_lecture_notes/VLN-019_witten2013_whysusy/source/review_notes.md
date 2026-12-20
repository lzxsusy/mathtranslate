# VLN-019 校订与边界笔记

日期：2026-12-20。对象：Edward Witten, *Why Supersymmetry is Different*, Strings 2013, Seoul。质量等级 **B（可用待校，不是 A）**。

## 1. 来源与身份：一件一件对上的事实

| 项目 | 核到的值 | 依据 |
|---|---|---|
| Bilibili 合集 | `BV1TV41167Gf`，aid 413667598，64 P，UP 主“尼古丁真博士”（mid 85609159），合集题名“【M/超弦】爱德华威腾讲座全集” | `_local/ref/bilibili_view.json`（2026-12-20 公开 view API 原始响应） |
| 对应分 P | **p10**，cid **208822841**，页面 duration 2287 s，分 P 题名 `Edward Witten - How supersymmetry is different` | 同上 `pages[]`；注意 UP 主拼作 How，讲者 PDF 题为 Why |
| 合集上传日 | 2020-07-04 22:58:27 +08:00（pubdate 1593874707）；是转载日，不是报告日 | 同上；时间戳换算 |
| 取流 | DASH，视频 id 64：1280×720 H.264 avc1.64001F，API bandwidth 1277108；音频 AAC，bandwidth 127141 | `_local/ref/playurl_p10.json`；PyAV 读取本地 `.m4s` |
| 本地实测 | 视频容器 2285.978 s、364930147 B；音频容器 2286.0968 s、36332312 B；页面 timelength 2286096 ms | PyAV / 文件系统；原始文件只在 `_local/media/` |
| 来件 PDF | 96 页，Beamer pdfTeX，Info title=Why Supersymmetry is Different、author=Edward Witten、creationDate=2013-06-27 22:21:19 +09:00、modDate=2013-06-28 14:56:26 +09:00 | PyMuPDF 元数据/页数 |
| 公开 PDF 镜像 | <https://member.ipmu.jp/yuji.tachikawa/stringsmirrors/2013/Witten.pdf>，1942896 B，与来件 SHA-256 **完全相同** | 两边 SHA-256 = `0f08d0652cfdcf2418dcae002664c7314ee9f410f7cec670a20e5c9c1b6a5d85` |
| 会议 | Strings 2013, Sogang University, Seoul, Korea, 24–29 June 2013 | 录像画面左下角会标/页脚；PDF p1 题头 Strings 2013, Seoul；p96 Strings 2014 邀请页列 Princeton June 23–27 |
| 报告日 | 只确定在 2013-06-24 至 06-29 会期内；**未独立核实到具体哪一天/时段** | 没有把 PDF 创建时间当作日程；镜像页只列题名，无报告日 |

身份互证不是只看文件名：视频 00:01:00 左侧讲者、右侧幻灯片正文与 PDF p3 逐句一致；00:05:00 的模空间/反鬼场公式与 PDF p24 一致；幻灯片首页 PDF p1 与录像第一个静态投屏状态自动匹配相关最高；后续 94 个不同页面按口述主题顺序出现（见 `slides_shown.tsv`）。B 站合集 description 写“IAS July 19, 2010 的讲座合集”并不适用于每个分 P（合集含 1995–2023 多场）；本讲以画面 Strings 2013 会标、PDF 题头与讲者内容为准，不采用该概述作日期证据。

## 2. 视频 → PDF 页：方法、数值与未做的人工签字

- `tools/scan_slide_changes.py 0.2`：PyAV 顺序解码，1280×720 整帧；取右侧投影窗 `(x0,y0,x1,y1)=(486,60,1263,659)`，灰度每 4 像素采样，记录与前一采样帧的灰度绝对均差 `diff_right`、左侧讲者窗运动和右窗均值/方差。共 11430 行（0.0–2285.8 s，5 Hz；最后采样间隔完整）。
- 开场 `t<~15.6 s` 是全屏讲者/淡入，右窗非静态白底；约 `t=15.82 s` 起第一次稳定幻灯片。约 `t=2046.0 s` 导播把讲者画面放大到全屏，右窗均值由约253降到140左右，此后不再有幻灯片。最终口述区间用 `frame=null`。
- 在 15.82–2046.0 s 内以 `diff_right>0.45` 得 **100 个候选变化组**；用稳定区间代表帧（中点）与全部 96 页 PDF 渲染作比较。PDF 用 PyMuPDF matrix 拉伸到面板 777×599，两边转灰度，下采样 263×200，去均值后算归一化相关系数。最佳页从 p1 顺序到 p94；相关系数最佳值约 0.54–0.70，不是很高（重编码、投影亮度/色彩、抗锯齿差异），但最佳页序列、相邻第二候选差距、开局回翻与主题顺序一致。
- **误候选**：两个候选（约 1473.6、1623.6 s）匹配页未变（p59、p66 保持），只是投影屏幕上的鼠标/光标移动或编码微变；不是换页，已从显示状态表剔除。开局 `p1→2→3→4→5→6→5→4→5→6→7` 是讲者早期回翻/重看真换页，全部保留。最终实际投屏 **98 个显示状态、94 个不同页**；**PDF p95–96 未在录像中出现**（`t=2045.8` 还是署谢过渡页 p94，`2046.4` 引导已在切镜头，`2047.2` 全屏讲者；主持/致谢继续到约 2281 s）。
- `frame` 是每个发布块按其时间中点落在的显示状态所对应的 PDF 页号，用于导航。它**不是逐句精确放映时刻**：一句话跨换页只在边界时间准确，块中点只归一侧；匹配为自动图像相似度加顺序/主题抽检，未人工逐页签字，所以引用公式必须回 PDF，不把 `frame` 当公式证明。
- 本地分析图 `_local/frames/states/state_*.png`、`_local/analysis/deck_render/page_*.png`、`_local/analysis/frame_trace.tsv`、`slide_matches.tsv`、`slide_timeline.json` 均不发布。

## 3. 公式/幻灯片关键页人工读图记录

PDF 抽取文字层有连字与数学符号丢失；以下页面放大渲染或直接读嵌入位图后人工校读，讲记按此转写：

- p14：$V=(L_{-2}+\tfrac32 L_{-1}^2)W$（不是 $L_{-1}$ 全导数型）。
- p18：未积分顶点 $\mathcal V=\tilde c\,c\,V$；鬼数 $(1,1)$，维数 $(0,0)$。
- p20、p23：反鬼场插入数 $6g-6+2n$；$\langle V_1\cdots V_n\rangle_g=\int_{\mathcal M_{g,n}}F_{V_1,\dots,V_n}$；Stokes 式 (1) 三连等。
- p32：$\mathcal W=\bar c\,\epsilon\cdot\partial X\,e^{ik\cdot X}$；$k=0$ 时反全纯，$\{Q,\mathcal W\}=0$。ASR 的 “d tilde / d bar” 口述不能完全确定符号的归一化；英文层按 ∂̃/∂̄ 的读音转写，B0077 标 medium。正文物理含义（$\bar\partial X$ 生成动量+绕数线性组合的守恒流）由上下文与幻灯片确定。
- p40、p42：保守流 Ward 恒等式与荷 $\oint_{\gamma_i}W\cdot V_i=2\pi i q_iV_i$、$\sum_iq_i=0$。**原页记号瑕疵保留**：p40/p42 求和写 $\sum_{j=2}^n$ 而圈写 $\gamma_i$；p42 关联函数写 $\langle V_2\cdots V_n\rangle$。不是我们改错，讲记脚注已说明。
- p68、p74、p78（位图页）：超模空间 $\mathfrak M_{g,n}$ 版 Stokes；引力微子生成元 $\mathcal W=\exp(ik\cdot X)\zeta^\alpha S_\alpha$，$k\cdot\Gamma\zeta=0$，$k=0$ 取 $S_\alpha$，$V_1=\{Q,S_\alpha\}=0$；$0=\sum_i\int_{D_i}\langle S_\alpha\cdot V_1\cdots V_n\rangle$。
- p76–p79、p81–p82、p88–p89：嵌入位图（部分页只有位图，无文字层；部分页文字层只到冒号）。已看渲染原页：p77 两个退化环面的典型边界示意；p78–p79 Ward 恒等式、多数 $D_i$ 不贡献、在壳动量必要条件；p81–p82 一侧含 $S_\alpha$ 与一个 $V$ 的图；p88 一侧只含 $S_\alpha$ 的 Goldstone 费米子图；p89 小字文献 Dine–Ichinose–Seiberg、Atick–Dixon–Sen 与 SO(32) heterotic on Calabi–Yau、一圈。讲记只用文字描述，不复制页图。
- p89 原文 Goldstone **fermion**；p93 文字层是 “Goldston boson contribution”（少 e，且 boson）。ASR 在相应末句也像 Boson。不能判定是讲者口误、笔误或玩笑；B0191 英文/中文保留 boson 并标 medium，讲记正文脚注两边都列，不静默纠正。前文 B0188 的 Goldstone **fermion**、SO(32) 杂化弦/异弦是一圈贡献叙述，按口述/ p89。
- 讲者的保留/自嘲与更正：B0049 “gauge invariance—sorry, … decoupling”保留自我更正；p70 幻灯片字体没改全的自嘲保留；B0173 口述把 $S_\alpha$ 叫 “supersymmetry generator”而 p82 写 supercurrent，英文保留转写原词、medium；这不是把 $S_\alpha$ 与超荷 $Q_\alpha$ 混同的授权。

## 4. ASR 原始层与校订层

**模型/设置。** faster-whisper large-v3（CTranslate2 本机已有权重，不随仓发）；CUDA float16，language=en，beam_size=5，condition_on_previous_text=False，vad_filter=False，unconditional 两段 1200 s，greedy 温度回退走库默认。原始输出 `_local/asr/v3.json` 与 `.srt`：**535 段、5534 词、首段 0.00 s、末段 2281.06 s**；已包含主持最后一句，不是只到致谢（致谢约2054 s）。模型时间戳是转写时间，未逐句回听校准；跨1200 s边界或静音处可能有小重叠/回波（B0113 即一例）。

**原始不改。** 发布 JSONL 的 `en_raw` 是同一块内原始段的空格拼接，不修标点/拼写；`en` 是轻校可读口语英文，保留犹豫、破折、自我更正与保留语气（只在明显口吃/无意义重复时清理）；`zh` 是完整逐块全译。`corrections.tsv` 列出 140 个 `en_raw != en` 的块（其余85块文本字面一致）；它只作审计，不替代逐块 `en_raw/en` 对照。

**常见误听 → 校正（已写入 `en`，原词可在 `en_raw` 查）：**

| ASR 原样（示例） | 校正 | 证据 |
|---|---|---|
| Riemold / Raman / Riemann sector or vertex（上下文为 R 扇区） | Ramond | 幻灯片 p47–p61 全写 Ramond；B0108 真正 Riemann surface 保留 |
| Never Schwarz / universal Ward sector | Neveu–Schwarz | p46；T1323 |
| Gravitino / gravity-no-null / gravity nodes | gravitino null | p48、p74 |
| barest T operator | BRST operator | p22、B0049 自纠 |
| antigos / anti-ghost | antighost | 反鬼场插入，p20 |
| Rothschild path integral / world sheet sigma / world shape | worldsheet path integral / worldsheet Σ | 上下文 |
| warded entity / word identity / supersymmetric ordered entity | Ward identity | p78、p85；B0191 medium 另见下 |
| Goldstein-Fremion / Goldstein-Boson | Goldstone fermion / boson | p89 vs p93 字面差异见上 |
| SO32 heterotic on a club yell | SO(32) heterotic string on a Calabi–Yau | p89 小字与旧文献名 |
| not-inelpitant object | non-nilpotent object（推测校订） | 超几何/picture-changing 术语；B0220 medium |
| deformalism becomes complicated | the formalism becomes complicated | B0203 上下文 |
| vibration（forgetful fibration 段） | fibration | p60–61 |

**问答复核。** 前两问 ASR 可读；第三问起单路音轨说话人重叠。负责 B0181–B0225 的校译者对末尾疑点做过额外 beam 复核（如 B0222 的 a problem / it），仍未把推测当定论；主控保留所有 medium 标记。问答译名：twist field 扭转场（讲记亦写 twist 场/扭曲场），spin field 自旋场，heterotic string 杂化弦（讲记简称异弦），picture changing 变图（讲记亦用图像变换）；`terms.tsv` 记主译并括注同义变体。

## 5. 置信度明细（225 块：high 215、medium 9、low 1）

`confidence` 只评“这块的英文轻校与中文口译是否忠实可读”，high 不等于数学已核，更不等于 A 级逐符号审校。

| id | 时间 | 等级 | 理由 |
|---|---|---|---|
| B0113 | 00:20:00–00:20:07 | **low** | ASR 在 B0112 尾语时间重叠重复输出碎片“All the Ward identity.”；复听该窗仅前句尾音+静音，无独立第二句。`en/zh` 明确标成 ASR echo/非独立言语，不充当译文；`en_raw` 保留原碎片。 |
| B0077 | 00:13:48–00:14:07 | medium | 主控所加：口述 “d tilde … d bar” 的符号/归一化不确定；上下文 $\bar\partial X$ 为守恒流明确。 |
| B0164 | 00:29:42–00:30:14 | medium | 感谢工作人员救场插话 ASR 句法断裂，“rescuing the fact that…”具体措辞存疑；语义（图片之前不显示）可辨。 |
| B0173 | 00:31:02–00:31:16 | medium | 转写作 supersymmetry generator $S_\alpha$，p82 文字写 supercurrent；保留原词并标注，不改写成更顺口但无据的术语。 |
| B0175 | 00:31:26–00:31:34 | medium | “you can replace…”后直接转条件句，替换宾语悬置；保留片段，不补写。 |
| B0191 | 00:33:43–00:33:54 | medium | ASR Goldstein-Boson；p93 原文 Goldston boson，但 p89 与同页场论点明费米子；保留 boson 并记录歧异。 |
| B0198 | 00:34:54–00:35:04 | medium | 开头 “They don't.” 无宾语、指代/否定内容不明；一次复核漏此句，听写不完全稳定。照录悬置，不补 cause problems。 |
| B0220 | 00:37:25–00:37:34 | medium | not-inelpitant→non-nilpotent 为按术语推测校订；句子复数/单数破裂，说话人按语义推定为提问者。 |
| B0222 | 00:37:43–00:37:46 | medium | 句尾 ASR 在 “discuss a problem” 与 “discuss it” 间摆动；取 it 为较通顺的推测，After all 归下一块亦是推测断句。 |
| B0224 | 00:37:55–00:37:59 | medium | “Because—okay.” 与 “I think you can discuss later, please.” 的说话归属（Witten 收尾/主持人）未分离，discuss later 后无宾语；照录。 |

其余 high 块未逐条列，完整 uncertainty 在 `source/VLN-019_en_zh.jsonl`。主控抽读五个 part 的起止、公式密集块与全部问答；发现并修正的局部层问题：B0113 空串→显式非言语标记；B0077 自评 high→medium；B0198 final 修订保留 medium。没有对全部 225 块做第二人独立复核。

## 6. 质量等级与权利

- **B，不到 A。** 完成全量机器转写、逐块轻校/全译、页面时间锚、术语库对齐、讲记 XeLaTeX 编译与结构验证；没有逐句人工回听、没有第二母语者逐块审校、没有30处以上独立符号核对。正式论文/教材引用前回原录像与讲者原始论文，不引本笔记当定理来源。
- 原始视频、音频、幻灯片 PDF/位图、帧、渲染页、ASR 草稿与模型权重不入仓，只在 gitignored `_local/`（模型不在条目内；用本机已有的外部缓存）。本栏为视频语料实验项目，与正式 `08_source_code/`、`datasets/` 隔离。
- 若权利人要求调整/撤下，按 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §9 与仓内合规条款处理；引用建议见条目 README。
