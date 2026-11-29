## 附录 F 勘误与正负对照（v2.0.6）

2026-11-29，本综述收到一份针对 v2.0.4/v2.0.5 的独立盲审（审稿记录见 `datasets/encyclopedia/pages/work/survey-v2/_REVIEW-v3.md` 一并归档的清单 B；审稿人给出的行号对应旧版，本页按**内容**定位）。我们逐条回原文核对：成立的就改，并在此留下「旧说法—为何错—新说法—依据」四列对照；不成立或无法判定的单列说明。v2.0.6 的全部实质改动都出自这张表。

### F.1 正负对照表

| 编号 | 旧说法（v2.0.5） | 判定 | 新说法（v2.0.6） | 依据 |
| --- | --- | --- | --- | --- |
| B1 | §3 多处笼统说「主定理只对 $D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ 成立」「全 $D(\mathrm{Bun}_G)$ 太大，几何 Langlands 对全范畴并不成立」 | 成立 | de Rham 情形自守侧是**完整**的 $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$，不取 (ind-)holonomic 子范畴；需要取 $D_{\mathrm{Nilp}}$ 的是 Betti/étale 情形 | GLC I §0.1.2–0.1.4（$L_G$ 与 $L_{G,\mathrm{coarse}}$ 定义域均为 $D$-$\mathrm{mod}^{1/2}(\mathrm{Bun}_G)$）；SCH26 §3 p.23（de Rham 取完整导出范畴）；SCH26 §2 p.17、§3 p.22（Betti 的 $D_{\mathrm{Nilp}}$） |
| B2a | 「$\mathrm{Jac}(X)$ 是 $2g$ 维复环面」 | 成立 | 「复维 $g$ 的阿贝尔簇；作为实拓扑群是 $2g$ 维环面 $(S^1)^{2g}$」 | BZ26 §2.2.1 p.9：torus of dimension $g$，$\mathrm{Jac}(C)\cong(S^1)^{2g}$ |
| B2b | 「$\sigma$ 在 $x$ 处的局部单值」「特征值 = 局部单值」 | 成立 | 「$\sigma$ 在点 $x$ 处的**纤维（求值）**」「特征值 = 纤维求值」 | BZ26 §3.2 p.15–16 脚注 7：谱作用把表示 $V$ 送到局部常值族，其在局部系统 $E$ 处的纤维由 $x$ 处求值给出；SCH26 定理 2.7 p.16 |
| B2c | 「$\mathrm{Bun}_{\mathbb{G}_m}=\mathrm{Pic}(X)\cong\mathbb{Z}\times\mathrm{Jac}(X)$」未提自同构 | 部分成立 | 补一句：作为叠还带 $\mathbb{G}_m$ 自同构，$\mathbb{Z}\times\mathrm{Jac}$ 是粗化/刚性化层面；BZ26 指出 Jacobian 情形忽略这同一个 $\mathbb{C}^\times$ 无害 | BZ26 §2.2.2 p.9–10；§2.4 p.12 脚注 5 |
| B2d | 「$\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 是 $\mathbb{Z}^{2g}$-分次的向量空间范畴」 | 成立 | 「$\mathrm{Rep}(\mathbb{Z}^{2g})$（即 $\mathbb{Z}^{2g}$-分次向量空间范畴）经 Fourier–Mukai 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 等价」 | BZ26 §2.4 p.12：$\mathrm{Loc}(\mathrm{Jac}(X))=\mathrm{Rep}(\mathbb{Z}^{2g})$ 与 $\mathrm{QCoh}((\mathbb{C}^\times)^{2g})$ 的等价 |
| B2e | 同一段里把 de Rham 自守侧接到 Betti 谱侧 $(\mathbb{C}^\times)^2$ | 成立 | 明确 de Rham 谱侧为 $\mathrm{LocSys}^{\mathrm{dR}}_{\mathbb{G}_m}(X)$（$g=1$ 时是椭圆曲线上的 $\mathbb{C}$-丛/Szpiro 曲面），Betti 谱侧才是 $(\mathbb{C}^\times)^2$，并标明切换点 | BZ26 §2.3 p.11、§2.4.1 p.12–13 |
| B3 | 「可约局部系统对应非摩天层、纤维维数大于一」 | 部分成立（措辞过强） | 删去「非摩天层、纤维维数大于一」，改为「可约局部系统仍是 $\mathrm{LocSys}$ 中的参数点，对应更一般的对象；可约性与尖点/非尖点的关系需更细的局部–整体分析」；最终措辞列为本页的专家邮件素材（见 F.3） | SCH26 猜想 2.10 p.17–18（覆盖所有对象）；SCH26 注 12.1 p.53 |
| B4 | 把 Hitchin 纤维化/零纤维写在 $\mathrm{LocSys}_{\hat G}$ 上 | 成立 | Hitchin 映射定义在 $\mathrm{Higgs}_{\hat G}=T^*\mathrm{Bun}_{\hat G}$ 上，$\mathrm{Nilp}=\mathrm{Hitch}^{-1}(0)$ 在 Higgs 侧；$\mathrm{LocSys}^{\mathrm{dR}}_{\hat G}$ 经 $\mathbb{C}^\times$-退化极限落入 $\mathrm{Higgs}_{\hat G}$ | BZ26 §4.1 p.18–19 |
| 附注 1 | 「$\mathrm{Bun}_{GL_n}$ 每个分支是有限型叠」 | 成立 | 「每个分支局部有限型但**不**拟紧（有无穷尾巴）」 | BZ26 §2.2.2 p.9–10：connected components are not (quasi)compact |
| 附注 2 | 手算只写 $G=SU(2)$ 与 $\hat g=4\pi/g$，未点明对偶群 | 成立 | 补「$SU(2)$ 的 Langlands 对偶群是 $SO(3)=PSU(2)$，故 $G$ 与 $\hat G$ Lie 代数相同、整体形式不同」 | KW06 §1 p.2–5、§2 p.6–15；GNO=Langlands 对偶群 |
| 附注 3 | 「$L_G$ 的右伴随……叫粗 Langlands 函子的导出版本」 | 成立 | 粗函子 $L_G^{\mathrm{coarse}}=\Psi_{\mathrm{Nilp},\{0\}}\circ L_G$，同时是谱作用温度化函子 $L^L_{G,\mathrm{temp}}$ 的右伴随；$L_G$ 自己的右伴随是 $L_G^R$（ambidexterity 中出现） | GLC I §0.1.4（关系式）、§1.4.5（右伴随）；SCH26 定义 9.2 p.42、定理 10.1 p.47 |

### F.2 函子与伴随关系（改对后的版本）

| 函子 | 定义域 → 靶 | 角色 |
| --- | --- | --- |
| $L_G$ | $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)\to\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})$ | Langlands 函子；de Rham 主定理断言它是等价 |
| $L_G^{\mathrm{coarse}}$ | $D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)\to\mathrm{QCoh}(\mathrm{LocSys}_{\hat G})$ | $\Psi_{\mathrm{Nilp},\{0\}}\circ L_G$；也是 $L^L_{G,\mathrm{temp}}$ 的右伴随 |
| $L_G^R$ | $\mathrm{IndCoh}_{\mathrm{Nilp}}(\mathrm{LocSys}_{\hat G})\to D\mathrm{Mod}^{1/2}(\mathrm{Bun}_G)$ | $L_G$ 的右伴随（ambidexterity 语境） |
| $\mathrm{Eis}^P_!$ | $M$ 侧层范畴 → $\mathrm{Bun}_G$ | Eisenstein；与常数项 $\mathrm{CT}^{P^-}_!$ 构成第二组伴随 |
| $P$ | $D(\mathrm{Bun}_G)\to D_{\mathrm{Nilp}}(\mathrm{Bun}_G)$ | Beilinson 谱投影子；保紧对象但非伴随 |

### F.3 未决与专家邮件素材

- **B3 的可约情形措辞**：可约局部系统对应的谱侧对象「一般长什么样」需要局部–整体分析（Eisenstein/尖点对应、$L$-包），本页只做了保守陈述。合适的提问：*For a reducible $\hat G$-local system $\sigma$ in the de Rham setting, what is the precise shape of the spectral-side object (e.g. as an object of $\mathrm{IndCoh}_{\mathrm{Nilp}}$ supported at $\sigma$), and how does it decompose according to the Eisenstein/parabolic structure?*
- **Bun_{G_m} 的叠结构**：忽略 $\mathbb{G}_m$ 自同构的「粗化」在 $\mathrm{GL}_1$ 主定理的归一化中是否需要额外 twist，可由专家确认；本页按 BZ26 的处理（Jacobian 情形无害）保守写出。
- 审稿意见中标注「第四版不要按这三条改」的三条具体内容未附原文，本页未处理；若后续拿到清单会并入下一次勘误。
- 数据源与公式排版：附录 D 的卡片摘要来自资料卡 JSON；卡片 `bzg/concept/picard-jacobian` 的 summary 曾写「2g 维复环面」，本版已同步改为「复维 g（实维 2g）」。

### F.4 插图来源与致谢

- 图 1-1（Mellin 变换）、图 2-1（$\mathrm{Bun}_G$ 分层）、图 2-2（Hitchin 纤维化与 Whittaker 层）三幅 Ben-Zvi 综述插图，绘者为 **Elliot Kienzle**，出自其 Langlands 画廊：<https://chessapig.github.io/art/langlands>；原图随 David Ben-Zvi, *What is the Geometric Langlands Correspondence about?*, AMS Current Events Bulletin（arXiv:2605.23167v1, 2026）发表，版权归原作者与绘者，本页按引用与教学用途使用，权利人通知即撤。
- 绘者对三幅图的官方图说标题分别是 **The Mellin transform on Sheaves**（`#slide=1mellin`：层上 Mellin 变换是 $\mathrm{Loc}(\mathbb{C}^\times)$ 与 $\mathrm{QCoh}(\mathbb{C}^\times)$ 的范畴等价；绘者画成字面「谱分解」，局部系统拆成各光谱、覆叠局部系统送单点、摩天层=「白光」）、**Moduli space of $G$-bundles**（`#slide=3bun-g`：强调分层，每一层的边界由上一层构成）、**The Hitchin fibration and the Whittaker sheaf**（`#slide=2hitchin`：$\mathrm{Bun}_G$ 出现在 Hitchin 模空间内部、住在幂零锥里但不等于整个锥、附近纤维是环面、Whittaker 层支撑在 Hitchin 截面上且与 $\mathrm{Bun}_G$ 不相交、它在谱分解中扮演「白色」故画成白色麦田）。本版已把这三段官方图说译入正文图注（图 1-1、2-1、2-2），并在图注给出画廊锚点。
- 图 4-x（F09 三角与对偶奇异纤维）出自 Frenkel, *Gauge theory and Langlands duality*（Bourbaki n° 1010, arXiv:0906.2747）的示意图，版权归原作者。
- 站点渲染版（`site/gl/geometric-langlands.html`）由 `tools/build_topics.py` 生成，图片从 `datasets/encyclopedia/assets/` 复制到 `site/gl/assets/`；仓库内 Markdown 预览时图片路径相对 `site/gl/` 解析。

### F.5 审稿记录

- 第一轮结论 `_REVIEW-v2.md`、第二轮 `_REVIEW-v2-round2.md`、本次盲审清单 B（截图与要点）与三份审稿记录一并留档；回复按 B1–B6、S1–S6、M1–M8 与原编号逐条给出。
