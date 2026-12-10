# GMW1 译文风格与格式规范（STYLE_GUIDE）

> 适用：GMW1《基于 Web 的形式化导论》全部 11 块译文。凝练自 GMN3 工程规范 + 本库 339 行术语总表
> + GMW2 长文术语一致性需要（GMW2 二期会沿用本文件 §二 术语表，只追加不改）。
> 施工手写作前通读一遍；写完按 §七 自检。

## 一、文件与编译

1. 每块译文写在 `源码/chunks/chNN.tex`，**首行**加块头注释：
   `% chNN｜原文 WebIntroRevisedB.tex 行 a-b｜页 pX-pY｜式 N 条｜图 M 幅`
2. 块内不得 `\documentclass`、不得重定义宏；只写正文（section 起）。用 `源码/preamble.tex` 已提供的宏。
3. 编译：`bash 工程文件/build.sh`（xelatex ×3）。**硬指标：0 error、0 overfull >3pt、无 `??`/未定义引用**。
4. 独立可编：`main.tex` 只 `\input` 已完成的块。自己块写完必须让 `main.tex` 编过。
5. 字体：ctexart + fandol；A4；边距 2.6cm；行距 1.18；公式按节编号 `(2.13)`；不要手动改版式。
6. 附录：本文无附录。参考文献 `源码/refs_bbl.tex` 由 `main.tex` 末尾 `\input`，**不译**；正文引用写 `\cite{...}`。

## 二、术语硬表

> 状态：**定** = 必须沿用；**候选** = 本块首次出现时确认后升「定」；**不译** = 保留拉丁字母。
> 完整机器可读表：`工程文件/术语总表.tsv`（本表为其人读版，两者必须同步）。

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
| boosted soliton | 助推孤子 | 定 | `boosted`=助推（能量/动量助推），不是"提升" |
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
| brane | 膜（brane） | 候选 | 本库无定条；首次出现「膜（brane）」，此后「膜」 |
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
| vertex / junction | 顶点 / 连接点 | 定 |
| weight | 权（weight vector=权向量） | 定 |
| taut element | 紧绷元 | 定 |
| Lefschetz thimble | Lefschetz 顶针（Lefschetz thimble） | 定 | **2026-12-10 主人定**：用「顶针」，「厚片」作废；首现写「Lefschetz 顶针（thimble）」 |
| stable manifold / unstable manifold | 稳定流形 / 不稳定流形 | 定 |
| critical point | 临界点 | 定 |
| gradient flow | 梯度流 | 定 |
| Morse theory | Morse 理论 | 定 |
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
| framing | 标架化 | 定 |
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
4. **图**：`\insfig[0.6]{ZetaWeb}{图注}` → `figures/ZetaWeb-crop.pdf`；两栏/三栏图用 `\instwofigs`/`\insthreefigs`。
   **不重画、不裁切、不改图内英文**；图注照原文译。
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

1. `bash 工程文件/build.sh` → 0 error、0 overfull>3pt、main.pdf 页数合理。
2. 块内公式编号序列连续、与原文式号区间一致（用 `qa.py` 逐块体检看"式数"）。
3. 术语命中 §二 硬表（抽查 5 处），「不译」词保留拉丁。
4. 块首块尾与原文衔接处无重复、无缺句。
5. 图的文件名/图注/数量与契约卡一致。
6. `进度.md` 与本文件 §二（BRIEF §7 状态表）已更新。
7. `工程文件/reports/chNN.md` 已写（≤15 行：三个"也许"、新术语、疑点）。
