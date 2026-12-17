# VLN-014 · 底本、读图与校订记录

> 复核日期：2026-12-18。结论：**B 级（可用待校）**，不是 A 级系统逐符号校对本。

## 1. 来源链与元数据

- 用户短链 `https://b23.tv/0x5Dq4J` → `https://www.bilibili.com/video/BV18Ka1eEEcN/`（p1）。
- Bilibili `x/web-interface/view`：`bvid=BV18Ka1eEEcN`，`aid=112917844329624`，`cid=500001640831386`；上传者“热爱数学的小渣渣”，`pubdate=1722990230`（2024-08-07，Asia/Shanghai）；页面时长 7658 s，尺寸 1920×1080。
- 原档案：TIB AV-Portal `https://av.tib.eu/media/17056`，DOI `10.5446/17056`；题名一致，作者 Andrew Neitzke，出版者 IHÉS，系列 *3e séminaire Itzykson: Wall-crossing in Hitchin integrable systems*，**License: CC Attribution 3.0 Unported**。
- CARMIN 原始页 `https://www.carmin.tv/en/video/introduction-to-wall-crossing-in-physics-and-differential-equations`：Date of recording **07/11/2013**，publication 20/11/2013，总时长 02:07:38，嵌 YouTube id `w1oFnntig3Q`。
- 录像 0:00:16 出现 IHÉS 总标题卡：*Wall-crossing in Hitchin integrable systems — Jeudi 7 novembre 2013 à l'IHÉS*；讲者 Andrew NEITZKE，affiliation **University of Texas at Austin**。因此年份取 2013，不取作者网站列出的 2011 IHES 旧条目年份。

## 2. 本机媒体实测

| 项 | 实测 |
|---|---|
| 视频 DASH 轨 | `_local/media/video.m4s`，H.264 1920×1080，25 fps，432,602,753 B，PyAV duration 7657.08 s |
| 音频 DASH 轨 | `_local/media/audio.m4s`，AAC 44.1 kHz，68,314,824 B，duration 7657.407 s |
| 形态 | 固定机位全景：投影幕在左上，黑板在右，讲者移动并会遮挡投影下方；有动画页与听众插话 |
| 投影指纹扫描 | `scan_slides.py` 每 2 s 取样，3829 个 160×90 灰度指纹，0–7656 s；仅用于定位换页，受讲者遮挡/动画影响，未据此自动断言页数 |
| large-v3 转写 | 5×1800 s，float16 CUDA，beam 5；**2744 段，20,164 英文词**；最后句子结束 7643.92 s；raw 在 `_local/asr/v3.json/.srt`，不入库 |
| TIB 公开自动字幕（仅内部互校） | faster-whisper medium.en，1941 条；用于难听段对照，未作为底本出版，也未入库 |

`_local/ref/ihes-wallcrossing-alt.pdf` 是作者官方站 `https://neitzke.github.io/website/talks/ihes-wallcrossing.pdf` 下载的公开文件，192,188 B，19 页，CreationDate 2011-11-12，SHA-256 `5a19dc8e0f0f0328062e33c217a5b2acc35b0a02e1b7453a731bc5c5a9314b24`。它是 2011 年的文字版讲义摘要，**不是 2013 录像中的投影 deck**（例如开头的 Preface、THE PROBLEM、动画幻灯片都不在该 PDF）。只作公式、术语与另一条路径提升证明的旁证。

## 3. 回帧核读清单

所有路径相对 `_local/frames/`；图片只在本机，不入库。

| 录像位置 | 本机帧 | 读到的内容／用途 |
|---|---|---|
| 00:00:16 | `probe/t0018.jpg` | IHÉS 总标题卡；核实日期、讲者单位、会议名 |
| 00:04:58 | `probe/t0300.jpg` | “THE PROBLEM”：稳定/不稳定两侧、参数空间中的墙示意 |
| 00:42:59 | `grab/t004259.jpg` | `T=Hom(Γ,C×)`；坐标 `Xγ`；`Kγ:Xγ′↦Xγ′(1−σ(γ)Xγ)^⟨γ,γ′⟩` |
| 00:56:29 | `grab/t005629.jpg` | 相交数 2 的无穷乘积；投影下限仍作 n=1（随后口头更正） |
| 01:00:34 | `grab/t010034.jpg` | 更正时刻；讲者遮挡大部分公式，以音频+medium互证：“from 0 to infinity, not from 1” |
| 01:03:59 | `grab/t010359.jpg` | Higgs：`Tr(φ²)=φ₂`；谱曲线是 φ 的特征值方程 |
| 01:09:39 | `grab/t010939.jpg` | 非阿贝尔 Hodge：“miraculous fact”，`∇(ζ)=φ/ζ+D+φ†ζ`，酉 D 与 Hitchin 方程 |
| 01:16:29 | `grab/t011629.jpg` | WKB 形式解：`φe^(i)=λ^(i)e^(i)`，按 ζ 展开的指数级数 |
| 01:13:43 | `grab/t011459.jpg` | 讲者在黑板书写，无新投影断言；不计作公式核读 |
| 01:24:59 | `grab/t012459.jpg` | “THE WKB APPROXIMATION”：`Tr R=∑ Ω̃(ρ,γ) Xγ(ζ)`，`Xγ∼exp(ζ⁻¹Zγ)` |
| 01:30:29 | `grab/t013029.jpg` | Xγ 是 Σ 上平坦 C× 联络和乐；沿 W(φ₂,θ) 切开粘合；Fock–Goncharov 簇坐标 |
| 01:34:29 | `grab/t013429.jpg` | 讲者遮挡大部分，只见到 `Kγ^{Ω(γ)}` 局部；公式细节以逐词 ASR 与定义校正，不靠此帧补字 |
| 01:38:29 | `grab/t013829.jpg` | “HIGHER RANK”总结页：K=2 的墙穿越公式与高秩问题 |
| 01:40:14 | `grab/t014014.jpg` | “Spectral networks”预告：整个 WKB 故事推广，但 K>2 结构更复杂 |
| 01:44:49 | `grab/t014449.jpg` | SL₃、CP¹ 三标记点、六分歧点的谱网络动画一帧 |
| 01:48:29 | `grab/t014829.jpg` | 高秩的阿贝尔化、整数 Xγ、跳跃仍为 Kγ^{Ω(γ)}；复杂度在可能的退化拓扑 |
| 01:51:49 | `grab/t015149.jpg` | “DEGENERATIONS OF SPECTRAL NETWORKS”：三叉树最简单退化，贡献不变量 +1 |
| 01:55:29 | `grab/t015529.jpg` | “ANOTHER DEGENERATION”：`{Ω(nγ)}=3,−6,18,−84,465,−2808,…`，内积 3 的穿墙 |

此外把 20 张等距 probe 帧与 16 张定向 grab 帧拼成联系表，用于辨认各时段是幻灯片、动画、黑板书写或问答。联系表只看版式主题，只有上表中、以及正文明确标注的公式做了逐字核读。

## 4. 校订台账（重要）

1. **相交数 2 的公式下限（投影稿笔误／讲者当场更正）。**  
   00:56:29 帧与作者 2011 PDF 第 5 页都印 `n=1..∞`；01:00:25 听众指出右端看不到最外层的 `Kγ₂,Kγ₁`，01:00:37 讲者答“The product should be from 0 to infinity, not from 1 to infinity. Thank you.” large-v3 与 TIB medium 两套转写在此一致，且从代数检查 n=0 才给回两端因子。故本书式 (5.8) 采用 n=0，并在脚注保留投影稿原貌。这是报告内可定位的一处 sources 内部不一致，不静默改历史。
2. **ASR 英文原稿保留错听。** 发布语料 JSONL 的 `en` 字段是未人工校订的 large-v3 自动听写；如 `Davide Gatto`（应为 Davide Gaiotto）、`neurosymmetry/hypercaler`（上下文为 mirror symmetry/hyperkähler）等仍留在 raw `en`。`zh` 是按上下文与幻灯片译出的可读文本，已改正明显错听；两者不是互逆的严格逐词对齐，B 级待校。
3. **开头清单。** large-v3 把 mirror symmetry/hyperkähler/integrable 误听成 neurosymmetry/hypercaler/theory；依 medium 第二听写与上下文，中译取“镜像对称、超 Kähler 几何、可积系统、簇代数”。`Donaldson theory` 是两套 ASR 相符的内容，指 Donaldson 理论中的另一种墙穿越，不是 Donaldson–Thomas 不变量；讲者说不知两者联系。
4. **人名。** 2D 早期结果两套 ASR 分别作 `Shkody/Chakotay and Vafa`；据二维超对称穿墙史与 Vafa 可辨，正文取 **Cecotti–Vafa**，英文 raw 不改。`Kinsevich-Seibelman`→Kontsevich–Soibelman；`Gatto`→Gaiotto；`Steinberg and Witten`→Seiberg–Witten（medium 误听，large-v3 已对）。带奇点 Hitchin 对应的人名以 01:09:39 画面原始名单（Hitchin, Donaldson, Corlette, Simpson, Biquard–Boalch）为准；large-v3 此处 `Corlett/Decor/Bolch` 是错听，中译语料相应处校作 Biquard–Boalch。
5. **问答。** 原录像无说话人分离。medium 有大量串话/同音误识，large-v3 较连贯但仍会把听众提问并入讲者段落。`source/zh` 中可辨归属以〔听众〕标注，听不清的音节标〔听不清〕，不把猜测的问句当成数学定理。正式中文讲记第 8.2 节按主题摘译，不冒充逐字记录。
6. **高秩数字与公式。** 3,−6,18,−84,465,−2808,… 是 01:55:29 投影上直接读到的数字，不是 ASR 猜测；`⟨γ1,γ2⟩=3` 来自同页及逐词 ASR。报告高秩部分多为进行中工作，正文明确保留“似乎/猜测/当时不知道”。
7. **术语。** 仓内 `TERMS.tsv` 的 T2148 把 wall crossing 列为“穿墙”候选；正文统一“穿墙”。Higgs bundle→Higgs 丛(T0914/0917)、quadratic differential→二次微分(T1553)、flat connection→平坦联络(T0684)、monodromy→单值性(T1278)、spectral curve→谱曲线(T1826)、cluster coordinate→簇坐标(T0289) 均对齐。旧讲义/旧笔记有“墙穿越/跨墙”等异体，在术语表脚注记明而不混用。

## 5. 自检

`python tools/verify_delivery.py` 应输出 `RESULT: PASS`；核验记录数、起止与连续性、字段、术语/时间轴行数、PDF 页数与可移植性。尚未做够 A 级要求的 30 处系统逐符号核对，故所有页眉与元数据一律标 **B 级待校**。
