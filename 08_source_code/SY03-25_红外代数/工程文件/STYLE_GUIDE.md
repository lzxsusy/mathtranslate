# GMW2 译文风格与格式规范（STYLE_GUIDE）

> 适用：GMW2《红外代数：二维大质量 N=(2,2) 场论中的弦场论结构》全部 **172 块**译文（含摘要 1 块、正文 §1–§18、
> 附录 A–F）。本文件沿用 GMW1《基于 Web 的形式化导论》的规范基底（§二 术语硬表原样保留），
> 追加 GMW2 术语（§2.6）与长文特有事项（§八）。施工手写作前通读一遍；写完按 §七 自检。

## 一、文件与编译

1. 每块译文写在 `源码/chunks/<块号>.tex`（如 `R7-21.tex`），**首行**保留块头注释
   （由 `原文切片/<块号>_原文.tex` 首行给出，含原文行/页/式/图统计，照抄即可）。
2. 块内不得 `\documentclass`、不得重定义宏；只写正文。用 `源码/preamble.tex` + `源码/gmw2macros.tex`
   已提供的宏（原文自定义宏已改名并 `\providecommand` 兜底）。
3. 编译：`bash 工程文件/build_chunk.sh R7-21`（xelatex ×2，只在 `work/build_<块>/` 副本里编，不抢公共 aux）。
   接缝检查：`bash 工程文件/build_chunk2.sh R7-21`（本块+下一块）。**硬指标：0 error、0 overfull >3pt、无 `??`/未定义引用**。
4. 独立可编：`main.tex` 已 `\input` 全部 172 块（其余仍是 `% 占位`）。自己块写完必须让单块与接缝都编过。
5. 字体：ctexart + fandol；A4；边距 2.6cm；行距 1.18；公式按节编号（如 `(7.181)`、附录 `(A.3)`）；
   不要手动改版式。
6. 附录 A–F 在正文后（§A–§F），**照译**；致谢 `\section*` 不编号。参考文献 `源码/refs_bbl.tex`
   由 `main.tex` 末尾 `\input`，**本译稿不译**（原文 Ref. 全英文，二期再议）；正文引用照抄 `\cite{...}`。

## 二、术语硬表

> 状态：**定** = 必须沿用；**候选** = 本块首次出现时确认后升「定」；**待议** = 本工程先按所给译法，
> 交 Lead 终审；**不译** = 保留拉丁字母。
> 完整机器可读表：GMW1 的 `工程文件/术语总表.tsv`（只读引用；GMW2 增补见 §2.6，本表为 GMW2 施工口径）。

### 2.1 核心框架词
| English | 中文 | 状态 | 依据/备注 |
|---|---|---|---|
| web | web（不译） | 定 | 本库 GMW1 既有定法 |
| web-based formalism | **web 形式化** | 定 | Lead 2026-12-09 裁决：全库 grep「web 形式」21 处 >「网络形式」9 处；标题译《基于 Web 的形式化导论》。旧译「网络形式」本译本不用 |
| the web formalism | web 形式化 | 定 | 与上面统一，指整套形式化框架 |
| plane web / half-plane web / strip web | 平面 web / 半平面 web / 条带 web | 定 | |
| taut web | 紧绷 web | 定 | `taut element`=紧绷元（INF 定，保持一致） |
| ζ-web | ζ-web | 定 | ζ 是符号 zeta，不是字母 z |
| physical web | 物理 web | 定 | |
| boosted soliton | 助推孤子 | 定 | GMW1 冻结；boosted=助推（能量/动量助推），不作「提升/加速」 |
| soliton | 孤子 | 定 | |
| soliton charge | 孤子荷 | 定 | |
| domain wall | 畴壁 | 定 | 本文语境也指 LG 模型的 wall；`wall`=墙/壁垒，见 §2.4 |
| wall-crossing | 穿墙 | 定 | 全库 83 处；`wall-crossing formula`=穿墙公式 |
| wall of marginal stability | 边缘稳定墙 | 定 | |
| interface | 界面 | 定 | |
| composite web | 复合 web | 定 | |
| interface web | 界面 web | 定 | |
| flat parallel transport | 平坦平行移动 | 定 | |
| categorification | 范畴化 | 定 | `categorified`=范畴化（的） |
| 2-category / A∞ 2-category | 2-范畴 / A∞ 2-范畴 | 定 | |
| A∞-category | A∞-范畴 | 定 | |
| brane | 膜（brane） | 定 | 首现「膜（brane）」，此后「膜」（GMW1 已冻结） |
| Chan-Paton factor | Chan-Paton 因子 | 定 | 人名保留拉丁 |
| tensor algebra | 张量代数 | 定 | |
| path algebra | 路径代数 | 定 | |

### 2.2 几何/代数对象
| English | 中文 | 状态 |
|---|---|---|
| fan / cone / sector / chamber | 扇 / 锥 / 扇区 / 房间（chamber） | 定（`cyclic fan`=循环扇，INF 定） |
| cyclic order | 循环序 | 定 |
| ray | 射线 | 定 |
| edge / face | 边 / 面 | 定 |
| vertex / junction / binding point | 顶点 / 接合点 / 结合点 | 定 | junction=**接合点**（界面/畴壁在某点相接，GMW2 10 处）；binding point=**结合点**（GMW1 §3.4 已冻结 15 处，GMW2 66 处照此，勿混）；joint=连接点（web 三度顶点）；「junction of domain walls」=畴壁接合点 |
| weight | 权（weight vector=权向量） | 定 |
| taut element | 紧绷元 | 定 |
| Lefschetz thimble | Lefschetz 顶针（Lefschetz thimble） | 定 | **2026-12-10 主人定**：用「顶针」，「厚片」作废；首现写「Lefschetz 顶针（thimble）」 |
| stable manifold / unstable manifold | 稳定流形 / 不稳定流形 | 定 |
| critical point | 临界点 | 定 |
| gradient flow | 梯度流 | 定 |
| Morse theory | Morse 理论（保留拉丁；人名一律拉丁，GMW1 冻结） | 定 |
| vanishing cycle | 消没圈 | 定 |
| Lefschetz fibration | Lefschetz 纤维化 | 定 |
| Kähler / hyperkähler | 凯勒 / 超凯勒 | 定 |
| superpotential | 超势 | 定 |
| twisted mass | 扭转质量 | 定 |
| vacuum / vacuum expectation value (vev) | 真空 / 真空期望值（vev） | 定 |
| moduli space | 模空间 | 定 |
| central charge | 中心荷 | 定 |
| spectral network | 谱网络 | 定 |
| Stokes line / Stokes graph | 斯托克斯线 / 斯托克斯图 | 定 |
| instanton | 瞬子 | 定 |
| ζ-instanton | ζ-瞬子 | 定 |
| half-plane / strip / boundary condition | 半平面 / 条带 / 边界条件 | 定 |
| turning point | 转折点 | 定 |
| local operator / OPE | 局部算子 / OPE | 定 |
| knot homology | 纽结同调 | 定 |
| Khovanov homology / HOMFLY | Khovanov 同调 / HOMFLY | 定 |
| quantum cohomology | 量子上同调 | 定 |
| mirror symmetry | 镜像对称 | 定 |

### 2.3 范畴/同调
| English | 中文 | 状态 |
|---|---|---|
| A∞-structure / A∞-functor / morphism | A∞ 结构 / A∞ 函子 / 态射 | 定 |
| functor / natural transformation | 函子 / 自然变换 | 定 |
| derived category | 导出范畴 | 定 |
| quasi-isomorphism | 拟同构 | 定 |
| triangulated category | 三角范畴 | 定 |
| convolution / gluing | 卷积 / 粘合 | 定 |
| co-orientation | 余定向 | 定 |
| rigid / taut / sliding | 刚性 / 紧绷 / 滑动（web 三分类） | 定 | 原文 §7 明言 rigid 与 taut 要区分（L695、L1273 rigid web: d(W)=2、L1522）；仅 §7.4.1 弯曲 web 定义处 d(z)=1 两者同义，可在该处加 \zy 说明 |
| line principle | 直线原理（首现括注 (line principle)） | 定 | 证明平面 web 有限性的手法：不过顶点的有向直线上真空序列不重复 |
| T_κ-class brane | T_κ 类膜（首现括注 branes of class T_κ） | 定 | §15 起 |
| W-dominated | W-支配（正/负 W-支配） | 定 | brane 分类用，保留 W 不译 |
| hybrid ζ-web | 混合 ζ-web | 定 | §15.2 新词 |
| abstract vertex | 抽象顶点 | 定 | §15.2 |
| local observable / local operator | 局部可观测量 / 局部算子 | 定 | 两者严格区分（§16 标题 vs §9） |
 直线原理（首现括注 (line principle)） | 定 | 证明平面 web 有限性的论证手法：任取不过顶点的有向直线，其上真空序列不重复；Lead 2026-12-10 定 |
| framing / framing line | 标架 / 标架线（标架化） | 定 |
| oper / skein | oper / skein（不译） | 不译 |
| BPS state | BPS 态 | 定 |
| WKB | WKB（不译） | 不译 |
| halo / traffic rule / juggle / flip / pop / motivic | 保留拉丁 | 不译 |
| FS category（Fukaya–Seidel） | FS 范畴（Fukaya–Seidel 范畴） | 定 |
| Landau–Ginzburg (LG) | Landau–Ginzburg（LG）模型 | 定 |
| SQM | SQM（超对称量子力学） | 定 |

### 2.4 GMW 语境易滑向 GMN 语义的词（逐块核对）
| 英文 | 本文 | 易错 |
|---|---|---|
| wall | LG 里的墙/壁垒；wall-crossing=穿墙 | 不是 GMN 的「网络边 edge」 |
| thimble | Lefschetz 顶针 | 首现写「Lefschetz 顶针（thimble）」；thimble brane=顶针膜；勿与 GMN 的 Stokes 线混 |
| brane | 膜 | GMN 里 brane=膜/边界条件，注意本文 brane 是三角范畴对象 |
| joint | 连接点（web 三度顶点） | 不是 GMN 的 joint=拼接点 |
| interface | 界面 | 不是 GMN 的 interface=界面/接口（同词同译，但本文特指 brane 范畴间的函子） |
| ζ | 符号 zeta（author's zeta） | 不是复变量 z |

### 2.5 人名与专名
- **人名一律保留拉丁**：Gaiotto、Moore、Witten、Fukaya、Seidel、Lefschetz、Morse、Khovanov、Kontsevich、Soibelman、Stokes、WKB 等。只有黎曼、希尔伯特、切比雪夫、伽罗瓦等已固定汉字才用汉字。
- 参考文献条目、arXiv 编号、图内英文标注：保留原文。
- 定理/命题/定义/猜想：照译名称（本文没有独立编号的 theorem 环境，只有定义式陈述）。

## 三、中文文风

1. **一句一意**：英文长句拆成中文短句，用「因此/但/而/即/因此」显式连接逻辑。
2. **语气保真**：`we expect`→我们预期；`it would be interesting`→……将会很有意思；
   `we do not understand`→我们尚不理解；`roughly speaking`→粗略地说；`in fact`→事实上；
   **不得升格**（把"可能/也许"译成断言）、**不得降格**（把断言译成"可能"）。
3. **数学模式保留**：所有行内/行间公式、符号（$G$, $\mathbb{C}$, $\mathcal{M}$ 等）原样照抄，不改成中文。
4. **标点**：破折号用「——」；引号用「」；省略号用「……」；英文括号 `()` 保留，中文行文内用全角（）。
5. **脚注**：照译；译者补充用 `\zy{...}`（生成脚注「译者注：……」）或 `\begin{yizhu}...\end{yizhu}`。
6. **章节标题**：照译；`\section`/`\subsection` 层级照抄原文；不新增、不合并小标题。
7. **不做"润色式"改写**：作者重复、啰嗦、括号插入语都保留；只做中文可读性调整。

## 四、公式、图、表

1. **逐字符对照**：每个公式的符号、上下标、括号、编号顺序与原文一一对应；不改写、不化简、不合并、不新增。
2. **公式环境**：源码 `\be … \ee` = equation 环境，照抄；`\bar e` 是字母 e 上横线（见 BRIEF §6 陷阱）。
3. **块内引用**用 `\eqref{eq:...}`；引用别的块时写原文编号（如「式 (2.13)」）+ 行尾 `% TODO 合稿改 \eqref`。
4. **图**：`\insfig[0.6\textwidth]{fig165}{图注}` → `figures/fig165.pdf`（**宽度必须带单位**：
   `0.6\textwidth`，不得裸写 `0.6`；短名不带 `.pdf`，宏会补；自动生成 `\label{fig:fig165}`，
   正文引用写 `图~\ref{fig:fig165}`）。原文长名 `THEORYINTERFACE-1-eps-converted-to.pdf` → `figNNN`
   的对照见 `work/fig_map.tsv`，契约卡 §4 已给本块每幅图的短名。**不重画、不裁切、不改图内英文**；图注照原文译。
5. **表**：用 booktabs（`\toprule/\midrule/\bottomrule`）；列内容照原文。
6. 公式编号由 LaTeX 自动生成（`\numberwithin{equation}{section}`），**不要手写编号**。

## 五、译注门槛（不要滥用）

只在以下情况加译注：
1. 同一术语有多个常见译法、本文选用一种且可能引起误解；
2. 记号与读者习惯不同（如 ζ、$A_\ell$、$\mathbb{I}\mathbb{Z}$ 等），首次出现说明；
3. 原文明显笔误/排版错（照译后注「原文如此」+ 说明）；
4. 前文线索依赖（"见 §2.1" 但中文版位置不同）。
**禁止**：加个人理解、加教材式补充、加"笔者认为"、加背景介绍。译注配额：每块 ≥1 条（20 页以下块不需要凑数）。

## 六、块与块的衔接

1. 块首若承接上文（"As we saw in §2.1…"），照译，不要加"如前所述"式重复。
2. 块内的 `\section`/`\subsection` 从本块第一个标题开始；上一块已写的标题不重复。
3. 块尾若在段落中间切断（源码行区间切断），**保持句子完整**：把切断处的整句译完（允许超出几行源码）。

## 七、提交前自检（七条）

1. `bash 工程文件/build_chunk.sh <块号>` → ok=1、0 error、0 overfull>3pt；再跑
   `bash 工程文件/build_chunk2.sh <块号>` 确认与下一块接缝无误。
2. 块内公式编号序列连续、与原文式号区间一致（跑 `python 工程文件/work/verify_chunks.py --chunk <块号>`
   看式数/图数；全稿体检去掉 `--chunk`）。
3. 术语命中 §二 硬表（抽查 5 处），「不译」词保留拉丁。
4. 块首块尾与原文衔接处无重复、无缺句。
5. 图的文件名/图注/数量与契约卡一致。
6. `进度.md` 与本文件 §二（BRIEF §7 状态表）已更新。
7. 在 `工程文件/进度.md`（若已建）登记本块完成；疑难记入块文件末尾 `% TODO` 注释，不写进正文。

### 2.6 GMW2 术语增补（本文专有；施工中逐条落实，状态待 Lead 终审后升「定」）

| English | 中文 | 状态 | 备注 |
|---|---|---|---|
| categorified wall-crossing | 范畴化穿墙 | 定 | GMW2 标题级术语；categorified=范畴化的，categorification=范畴化 |
| categorical transport / categorified transport | 范畴化传输 | 定 | §7–§9 主线；动词 transport=传输 |
| spectral network | 谱网络 | 定 | 沿用 GMW1；复数 networks=谱网络 |
| 2d TQFT | 二维拓扑场论 | 定 | Lead 2026-12-10 终审：首现「二维拓扑场论（2d TQFT）」，此后可 2d TQFT |
| brane | 膜（brane） | 定 | 首现「膜（brane）」；本文 brane 多为范畴对象 |
| interface | 界面 | 定 | 特指 brane 范畴间函子；interface web=界面 web |
| transport | 传输 | 定 | 与「平行移动 parallel transport」区分：后者固定译「平行移动」 |
| halo | 光晕 | 定 | Lead 2026-12-10 终审：首现「光晕（halo）」；本文 halo 指带框 BPS 态的晕环 |
| conformal block | 共形块 | 定 | Liouville CFT 语境 |
| Liouville | 刘维尔 | 定 | 学说名用汉字；Liouville CFT=刘维尔 CFT |
| WKB | WKB（不译） | 定 | 保留拉丁；WKB approximation=WKB 近似 |
| ζ-coordinate | ζ 坐标 | 定 | ζ 是符号 zeta，不是字母 z；ζ-plane=ζ 平面 |
| S-wall | S-墙 | 定 | Lead 2026-12-10 终审：首现「S-墙（S-wall）」 |
| strip web | 条带 web | 定 | plane/half-plane/strip web = 平面/半平面/条带 web |
| Fukaya–Seidel category | Fukaya–Seidel 范畴 | 定 | 人名保留拉丁；FS category=FS 范畴 |
| Landau–Ginzburg (LG) model | Landau–Ginzburg（LG）模型 | 定 | 保留拉丁；缩写 LG 直接用 |
| Morse theory / Morse function | Morse 理论 / Morse 函数 | 定 | 保留拉丁（同 GMW1） |
| soliton / instanton | 孤子 / 瞬子 | 定 | ζ-instanton=ζ-瞬子 |
| MSW | MSW（不译） | 定 | Moore–Seiberg–Witten 缩写 |
| fan / cone / chamber | 扇 / 锥 / 房间 | 定 | chamber 在本文指穿墙房间，不用「腔」 |
| mutation / exceptional pair | 突变 / 例外对 | 定 | Lead 2026-12-10 终审：附录 B 语境；mutation=突变（不译「变换」） |
| taut web / taut element | 紧绷 web / 紧绷元 | 定 | 沿用 GMW1 |
| web formalism | web 形式化 | 定 | 与 GMW1 一致（不译「网络形式化」） |
| Work in progress | 工作稿（Work in progress） | 定 | 首页与摘要按原文标注；正文自指口吻照译「本文/我们」 |

| MSW complex | MSW 复形 | 定 | Moore–Seiberg–Witten；GMW1 §1.3–§1.4 已用「MSW 复形」，长文 §12–§13 沿用 |
| bounded face / unbounded face | 有界区域 / 无界区域 | 定 | GMW1 考古：有界区域 44 / 无界区域 513；不写「有界面」 |
| S-matrix | 散射矩阵 | 定 | 全库 21 vs S-矩阵 10；首现「散射矩阵（S-matrix）」 |
| spectral network / Stokes graph | 谱网络 / 斯托克斯图 | 定 | GMW1 已用；Stokes line=斯托克斯线 |
| wall of marginal stability | 边缘稳定墙 | 定 | 沿用 GMW1 |
| domain wall | 畴壁 | 定 | 本文 LG 语境的 wall 也可指「墙/壁垒」，见 §2.4 |
| centaur / half-plane web | 半平面 web | 定 | 与 plane/strip web 并列 |

## 八、GMW2 长文特有事项

1. **续块（同一 § 被切成多块）**：契约卡标题带「（续）」。续块**不要**重复写上一块的 `\section`/`\subsection`；
   只有本块源码区间内确实出现标题时才写标题命令（切片文件里 `\section` 出现处就是该写处）。
2. **Work in progress 口吻**：原文多处「in this paper we will…」「we hope to…」「it would be interesting…」，
   按 §三.2 保真译，不改成完成时断言；不删作者的自我保留。
3. **原文单文件 25,644 行、183 图、1172 式**：块边界由脚本按安全切点给出，**不要**为凑页数改动边界；
   若发现切片首尾断在半句，按 §六.3 把整句译完（允许多译一两行），并在块头注释记 `% 边界：多译至 L…`。
4. **无 theorem/lemma 环境**：原文定理以 `\textbf{Theorem}:` 等散文形式内嵌（约十几处），照译成
   「**定理**：……」或保留 `\textbf{定理}` 形式；不要自造 `\begin{theorem}`（preamble 未提供）。
5. **大量 T 对偶 / ζ 坐标 / 谱网络图**：符号与图注一律逐字核对；`\xymatrix`、`tikzpicture` 原样保留，
   不重排、不改坐标；如编译报错先查是否漏了 `&`/`\\`，不要改写图。
6. **摘要单独成块（R1-01）**：摘要在 `\begin{quote}` 环境里手写；R1-01 施工手译完后由 Lead 统一回填
   `main.tex` 摘要占位（块文件本身仍是 `chunks/R1-01.tex`）。
7. **附录编号 A–F**：`\appendix` 之后 LaTeX 自动编号，块文件里**不要**手写节号；引用写 `\ref{...}` 或原文式号。
