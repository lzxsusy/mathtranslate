# SY02-226《半经典框架 BPS 态》ch08–ch14 独立语义审校报告

审校范围：`工程文件/work/excerpts/ch08.tex`–`ch14.tex` 对 `源码/chunks/ch08.tex`–`ch14.tex`，并参读 `BRIEF.md`、`术语冻结.md`、`glossary.tsv` 及七份 handoff。只读审校；除本报告外未写任何文件，未改动译文或共享表，未执行 git，未联网。

## 一、总览

| 等级 | 数量 | 含义 |
|---|---:|---|
| S | 0 | 未发现数学/内容错误、整段漏译、截断或公式实质改动 |
| G | 2 | 两处影响理解的指代或术语问题，建议回改 |
| A | 5 | 非阻断的文字、清晰度或跨块统一建议 |

总体判断：七块均逐段完成翻译，推导链、限定语和作者语气保留良好；公式、编号与引用保真。最需要处理的是 **G-01（ch14:1 度量归属误指）** 和 **G-02（centered 的译名在 ch12/13 与 ch14 之间冲突）**。

## 二、问题清单

### G-01　ch14:1：相对从句的度量主体被误指为分解因子

- **定位**：`ch14:1`（源 `excerpts/ch14.tex:1`；目标 `源码/chunks/ch14.tex:1`）。
- **原文证据**：`how $\phi_\gi$ acts on the $\mathbb{R}_{X_\infty} \times \MM_0$ factor of $\widetilde{\MM}$, which carries the same metric as $\MM$, \eqref{metC}.`
- **译文证据**：`精确确定 $\phi_\gi$ 如何作用在 $\widetilde{\MM}$ 的 $\mathbb{R}_{X_\infty} \times \MM_0$ 因子上是很有意义的，该因子带有与 $\MM$ 相同的度量 \eqref{metC}。`
- **问题类型**：G，误译/指代错位（非阻断于公式，但会误导对度量定义域的理解）。
- **说明与建议**：非限定从句 `which carries the same metric as M` 承接的是万有覆叠 $\widetilde{\MM}$（它带有 $\MM$ 的拉回度量），不是单独的 $\mathbb{R}_{X_\infty}\times\MM_0$ 因子。后者只承载乘积度量的相应部分；同块式 \eqref{productmetric}（ch14:16）明确还有 $(\gm,X_\infty)\,\ed\vec{x}_{\rm cm}\cdot\ed\vec{x}_{\rm cm}$ 与 $\ed s_{\MM_0}^2$，整个 $\MM$ 的度量并不等于该因子自身的度量。可改为：“……如何作用在 $\widetilde{\MM}$ 的 $\mathbb{R}_{X_\infty}\times\MM_0$ 因子上是很有意义的；$\widetilde{\MM}$ 带有与 $\MM$ 相同的度量 \eqref{metC}。” 公式与后文无需改。

### G-02　ch12/13 与 ch14：`centered` 的“中心化／中心模空间”译名冲突

- **定位**：`ch12:7`、`ch13:55` 对 `ch14:84`（源 `excerpts/ch12.tex:8`、`excerpts/ch13.tex:55`、`excerpts/ch14.tex:84`；目标 `源码/chunks/ch14.tex:84`）。
- **原文证据**：`excerpts/ch13.tex:55` 的脚注明确区分两个空间：`a different space---the ``centered'' monopole moduli space---was defined and denoted $\MM_0$ in \cite{Atiyah:1988jp}`，并说强中心空间是它的 $k$ 重覆叠；`excerpts/ch14.tex:84` 结尾再次用 `the centered moduli space` 指 $\MM_0/\sim_{\phi_0}$。
- **译文证据**：`ch12:7` 作“一个‘相对’或‘中心化’的模空间 $\MM_0$”；`ch13:55` 脚注作“‘中心化’单极子模空间”“强中心模空间是中心化模空间的 $k$ 重覆叠”；但 `ch14:84` 作“强中心模空间 $\MM_0$ 是另一个空间 $\MM_0/\sim_{\phi_0}$ 的 $L$ 重覆叠，后者……被称为中心模空间”。七份 handoff 也分别提出“中心化”（ch13）与“中心模空间”（ch14）。
- **问题类型**：G，同一原文术语跨块两译，且正落在作者特意辨析“强中心／中心（化）”的脚注与回指处，读者会误以为是第三种空间。
- **建议改法**：由 Lead 冻结一个译名并统一。若沿用 ch12、ch13 及 ch13 脚注已建立的对比，建议把 `ch14:84` 的“中心模空间”改为“中心化模空间”（或“中心化单极子模空间”）；若定“中心模空间”为正式名，则同步统一 ch12:7、ch13:55 的三处“中心化”。`strongly centered=强中心` 按冻结表不动。

### A-01　ch12：七处“度规”与全书及术语表的“度量”不统一

- **定位**：`ch12:59、65、73（该行三处）、118、158`，共 7 处。
- **原文证据**：各处对应 `metric`，如 `excerpts/ch12.tex:60` 的 `the metric and Kähler forms`、`:66` 的 `the metric`。
- **译文证据**：如 `ch12:59`“对度规和凯勒形式 \eqref{metC} 与 \eqref{comtripple} 都成立”、`ch12:73`“度规和凯勒形式是用……积分定义的”。其余块用“度量”（如 `ch11:51`“这一度量”、`ch11:125`“黎曼度量”、`ch13:104`“不保度量”）；`glossary.tsv` 的 `hyperkähler metric＝超凯勒度量`、`Taub–NUT metric＝Taub–NUT 度量` 也用“度量”。
- **问题类型**：A，术语统一建议；“度规”是物理学常见同义词，不造成实质误解，故不列 G。
- **建议改法**：仅在 ch12 将 7 处“度规”统一为“度量”，不涉及任何公式。

### A-02　ch12:128 与 ch13/14：`generic` 的译法宜随术语表统一

- **定位**：`ch12:128`；对照 `ch13:55、63`、`ch14:54`（源 `excerpts/ch12.tex:131`、`excerpts/ch13.tex:55、63`、`excerpts/ch14.tex:54`）。
- **原文证据**：`excerpts/ch12.tex:131`：`generic charges ... includes non-generic cases ... a non-generic relative magnetic charge ... can be generic`；`excerpts/ch13.tex:55、63` 与 `excerpts/ch14.tex:54`：`generic Higgs vevs/vev(s)`。
- **译文证据**：`ch12:128` 连续作“处于一般位置的电荷”“非一般位置情形”“处于非一般位置”“处于一般位置”；`ch13:55`、`ch13:63`、`ch14:54` 作“一般的 Higgs 真空期望值”。ch14 handoff 拟将 `generic` 定为“一般的”。
- **问题类型**：A，跨块译名统一建议；“一般位置”是汉语数学惯用语，不碍理解。
- **建议改法**：Lead 入表时明确 `generic＝一般的`（`in general position` 才作“处于一般位置”），或将“处于一般位置”也认可为本书固定译法，并在 ch13/14 采用同一口径。属可选统一，不影响任何推导。

### A-03　ch10:106：同句“有问题／出问题”重复，属明显病句

- **定位**：`ch10:106`（源 `excerpts/ch10.tex:106`）。
- **原文证据**：`Naively, though, there could still be a problem when the leading divergence of one field ... multiplies the first subleading divergence of another field ...`
- **译文证据**：“不过，朴素地看仍可能有问题：当一个场的领头发散，比如 $X\sim O(\varepsilon_n^{-1})$，乘以另一个场的首个次领头发散，比如 $\delta E_i\sim O(\varepsilon_n^{-3/2})$ 时，仍可能出问题。”
- **问题类型**：A，非阻断重复/病句，逻辑仍可读。
- **建议改法**：删去冒号后的“仍可能出问题”，或改为“不过，朴素地看，当一个场的领头发散……乘以另一个场的首个次领头发散……时，仍可能出现问题。” 不改公式及原意。

### A-04　ch13:118：“平凡地限制为”易被读成零限制

- **定位**：`ch13:118`（源 `excerpts/ch13.tex:118`）。
- **原文证据**：`Then the $d-1$ triholomorphic Killing vectors ... restrict trivially to triholomorphic Killing vectors on $\MM_0$, where they generate $2\pi$-periodic isometries.`
- **译文证据**：“于是，$d-1$ 个三全纯 Killing 向量场……在 $\MM_0$ 上平凡地限制为三全纯 Killing 向量场，并在其上生成 $2\pi$-周期的等距。”
- **问题类型**：A，非阻断歧义/生硬措辞。数学上“平凡地”常指零映射或恒等映射；若限制为零向量场，便不可能再生成非平凡等距，虽然后半句已能帮助读者排除此解。
- **建议改法**：改为“可直接限制为 $\MM_0$ 上的三全纯 Killing 向量场，并在那里生成 $2\pi$-周期的等距”或“限制到 $\MM_0$ 后成为……”。

### A-05　ch11:87：“Weyl 元”宜明确为“Weyl 向量”

- **定位**：`ch11:87`（源 `excerpts/ch11.tex:87`）。
- **原文证据**：`where $\varrho := \half \sum_{\alpha \in \Delta^+} \alpha$ is the Weyl element.`
- **译文证据**：“其中 $\varrho := \half \sum_{\alpha \in \Delta^+} \alpha$ 是 Weyl 元。”
- **问题类型**：A，术语清晰度建议。该量由正根之和定义，是通常的 Weyl 向量；“Weyl 元”易被读成 Weyl 群元素。源文措辞也不够标准，译文本身未改公式，故只列非阻断建议。
- **建议改法**：改为“是 Weyl 向量”，无需加译注；若 Lead 要求严格贴源，保留现译也不影响后文 $\dim=4\langle\varrho,\tilde\gamma_{\rm m}\rangle$ 的理解。

## 三、通过项简记（不计 S/G/A）

- **ch08**：核心–halo 图像、探测粒子能量取极小值与 $r_{\rm bnd}$ 推导、Denef 公式重粒子极限、Fock 空间描述及带框穿墙共轭式均与源一致；“和／或”、`原味` 引号、不可见墙脚注与“commute leaving invariant”等限定齐全，无漏译或增义。
- **ch09**：弱耦合展开的一圈计算、ABJ 反常与手征旋转、重整化方案、动力学标度、预势/对偶坐标、电荷格纤维化及局部平凡化均准确；一般 $u$ 下 $\theta_\alpha$ 增 $\pi$ 回到同一点等逻辑保留，无错位。
- **ch10**：经典 BPS 界与饱和条件、$X,Y$ 分解、边界项与 $\YY$ 恒等式、广义时间规范、Dirac 量子化约束、瞬子延拓及自对偶/Laplace 对应均忠实；除 A-03 外无实质问题。
- **ch11**：局域/整体规范变换、Callias 指标与维数公式、超凯勒结构与零模、万有丛恒等式、单极子冒泡与“单极子抽取”的区分均保留；新增术语在块内自洽。
- **ch12**：平移/整体规范/旋转对称性、度规与凯勒形式的变分、角动量作用、三全纯 $G$-映射及低秩嵌入均忠实；只有 A-01、A-02 两项非阻断统一建议。
- **ch13**：协变常值性证明、de Rham 分解、$\mu$ 的配对公式、$\im(\mu)$ 与覆叠子群、$\ker\mu$ 环面方向等推导关系全部正确；除 G-02、A-04 外无问题。
- **ch14**：$h_{\rm cm}$ 归一化、乘积度量、$\phi_\gi$ 的平移与商群分解、$d=1$/$\mathfrak{su}(2)$ 情形、结式相位及 $\phi_0^L$ 说明均忠实；除 G-01、G-02 外无问题。

### 独立保真核对的简证

- 逐式抽取并比对：七块共 **127 个行间数学环境、894 个行内数学式**。仅将 `\textrm{...}` 内自然语言说明按可译处理归一后，127 个行间块全部与源一致；894 个行内数学式作为多重集逐块完全相同（译文中因中文语序导致的相邻公式次序调整，已回读语境确认绑定未变）。
- `\textrm` 的差异仅是可译说明文字：`susy completion`→“超对称补全”、`vanilla case`→“原味情形”、`as`→“当……时”、`primary/secondary`→“主/次级”、`and`/`with`/`such that`→“以及/其中/使得”、`only`→“仅此情形”等，无数值、指标或符号被改。`ch10:109` 将一个 `\textrm{as }` 扩展为 `\textrm{当 }...\textrm{ 时}`，虽多一个排版用的 `\textrm`，不改变数学内容。
- 环境起止及 `\label`、`\ref`、`\eqref`、`\cite`、`\footnote` 的键/次数逐块与源相同，脚注正文均已译出；未发现标签错挂到别的公式或引用键被改。此仅作辅助，未以计数代替语义判断。
- **源文自身存疑，均非译文过错，不计入 S/G/A**：ch08 脚注 `\gamma_h` 与 `\gamma_{\rm h}` 写法不一；ch09 `\Delta_+` 与 `\Delta^+` 混用；ch10 `\zeta_{\rm v}^{\rm cl}` 与 `\zeta_{\rm van}^{\rm cl}` 不一；ch11 `\tilde{n}_{\rm }^I` 下标疑漏 `m`，以及 “Jacobi identify/and and” 等笔误；ch12 `Liezm` 首项疑漏 $\delta_n\hat A_a$；ch13 `\{h_0^{I_A}\}` 与前文 `\{h_0^A\}` 记号不一。译文均照录可疑数学记号（明显英文拼写错误按本义顺译），处理得当；建议仍由 Lead 在总装阶段统一裁定，不要求译手擅改。

## 四、建议处理顺序

1. 先改 G-01（ch14:1，一处指代）；可与 G-02 的 ch14:84 一并在同一块回改。
2. 再统一 G-02 的 centered 译名（至少 ch14:84；或全组统一，以 Lead 裁定为准）。
3. A-01/A-02 为低风险术语统一，可随回改顺手处理；A-03/A-04/A-05 属可读性润色，不回改也不阻断交付。
