## 附录 B　术语与记号速查

本表只收本页正文实际使用的条目；更完整的冻结术语表在工作目录 `glossary.md`，术语汉译以 `01_corpus_zh/数语规范/TERMS.tsv` 为准。

### B.1 几何与群

| 记号 | 读法 | 一句话定义 |
|---|---|---|
| $k$ | 底域 | 本页默认 $k=\mathbb{C}$（char 0），或 $k=\overline{\mathbb{F}}_q$（正特征），两者会明确区分 |
| $X$ | 曲线 | $k$ 上光滑、紧合、几何连通的曲线；函数域情形 $X/\mathbb{F}_q$ |
| $G$ | 约化群 | $k$ 上连通约化群；函数域设定常取分裂半单、单连通 |
| $\check G$ | Langlands 对偶群 | 由 $G$ 的根数据对偶得到；几何侧它从 Hecke 作用的 Tannaka 重建中「长出来」 |
| $\mathrm{Bun}_G$ | 丛模空间 | $G$-丛在 $X$ 上的模叠；不拟紧、非有限型，故自守侧必须用层范畴而非函数空间 |
| $\mathrm{LocSys}_{\check G}$ | 局部系统叠 | $\check G$-局部系统的导出叠；Betti/de Rham/étale 三个版本，正文分别记 $\mathrm{LocSys}^{\mathrm{B}}/\mathrm{LocSys}^{\mathrm{dR}}/\mathrm{LocSys}^{\mathrm{ét}}$ |
| $\mathrm{LocSys}'$ | 开闭子叠 | 正特征定理 2.12 中出现的开闭子叠；预期它等于 $\mathrm{LocSys}$，目前仅 $\mathrm{SL}_n$ 已知 |
| $\mathrm{Gr}_G$ | 仿射 Grassmann 簇 | $G(\mathcal{O})\backslash G(\mathcal{K})$；几何 Satake 的几何侧 |
| $\mathrm{Op}_{\check G}$ | oper 空间 | 带 oper 结构的平坦 $\check G$-联络；Kac–Moody 局部化的谱侧 |

### B.2 范畴与层

| 记号 | 读法 | 一句话定义 |
|---|---|---|
| $D(\mathrm{Bun}_G)$ | 自守侧范畴 | $\mathrm{Bun}_G$ 上 $D$-模（de Rham 设定）的有界导出范畴；本页简写 $D$ |
| $D_{\mathcal{N}}(\mathrm{Bun}_G)$ | 幂零自守侧 | 带幂零奇异支撑的子范畴，五部曲的等价以它为自守侧 |
| $\mathrm{IndCoh}(\mathcal{X})$ | 归纳凝聚层 | 导出叠上的「正确」凝聚层范畴；对奇异叠与 $\mathrm{QCoh}$ 不同 |
| $\mathrm{IndCoh}_{\mathcal{N}}(\mathcal{X})$ | 幂零归纳凝聚层 | 奇异支撑落在整体幂零锥 $\mathcal{N}$ 内的子范畴；谱侧的正确范畴 |
| $\mathrm{QCoh}$ / $\mathrm{Coh}$ / $\mathrm{Perf}$ | 拟凝聚 / 凝聚 / 完美 | 例：$Y=\mathrm{Spec}\,k[\varepsilon]$ 上 $\mathrm{Perf}\subsetneq \mathrm{Coh}$，可见三者不能混 |
| $D_{\mathrm{qc}}(\mathrm{LocSys}_{\check G})$ | 拟凝聚谱侧 | 作用在自守侧上的谱范畴；猜想 2.10 的「线性」指的就是它 |
| $\mathrm{Rep}(\check G)$ | 对偶群表示 | 几何 Satake 的表示侧；$\mathrm{Rep}(\check G)\cong\mathrm{Perv}_{G(\mathcal{O})}(\mathrm{Gr}_G)$ |
| $\mathrm{Perv}_{\mathrm{Gr}}$ | 反常层 | 几何 Satake 中的球 Hecke 范畴 |

### B.3 证明机器

| 术语 | 含义 |
|---|---|
| Hecke 特征层 | 满足 $\mathrm{add}^* \mathcal{F}\cong \sigma\boxtimes\mathcal{F}$ 的层 $\mathcal{F}$；定义 1.1.3（CL23 p.6） |
| 几何 Satake | $\mathrm{Rep}(\check G)\cong\mathrm{Perv}_{G(\mathcal{O})}(\mathrm{Gr}_G)$（定理 2.4，SCH26 p.14） |
| 谱作用 | $D_{\mathrm{qc}}(\mathrm{LocSys}_{\check G})$ 在 $D(\mathrm{Bun}_G)$ 上的作用（定理 2.7，SCH26 p.16） |
| 粗 Langlands 函子 | 五部曲 I 构造的 $L_G$；其右伴随为「粗」版本（定义 9.2，SCH26 p.42） |
| Whittaker 层 | 最尖的测试对象；归一化中「结构层 ↦ Whittaker 层」的右端 |
| 保守性 | 若函子在 Whittaker 侧不杀死对象则本身不杀死对象；尖点收口的关键（Færgeman–Raskin 2025） |
| Kac–Moody 局部化 | 从 opers 造自守对象的机器，只在 $D$-模设定存在；追溯到 Beilinson–Drinfeld 1996 |
| Beilinson 谱投影子 | 把 $D(\mathrm{Bun}_G)$ 投到 $D_{\mathcal{N}}(\mathrm{Bun}_G)$ 的投影子（注 7.1，SCH26 p.36） |
| shtuka | 带 Frobenius 结构的丛；用于计算 $\mathrm{tr}(\mathrm{Fr})$ 与正特征推广 |
| 因子化 | Hecke 算子交换性的来源；对偶群由此诞生（BZ26 §3.2–3.3） |

### B.4 物理侧

| 记号 / 术语 | 含义 |
|---|---|
| 4d $\mathcal{N}=4$ SYM | 四维 $\mathcal{N}=4$ 超对称 Yang–Mills；电磁对偶 $G\leftrightarrow\check G$，$\tau\mapsto-1/\tau$ |
| 扭化（twist） | 把超对称代数扭成拓扑场论的一族操作；依赖典范参数 $\Psi$ |
| 典范参数 $\Psi$ | 扭化族的参数；**不是**耦合常数，而是「理论身份」的标签 |
| Hitchin 模空间 $M_H$ | 紧化到曲线 $C$ 后二维 $\sigma$ 模型的目标；超凯勒，带 Hitchin 纤维化 |
| 镜像对称 | 在二维把 $S$-对偶翻译成 $B(J)\cong A(K)$；两套复结构 $I,J,K$ 互换 |
| A-膜 / B-膜 | 分别对应 $D$-模与凝聚层；几何 Langlands 两侧的物理影子 |
| 本征膜（eigenbrane） | 线算子作用下的本征对象；数学上就是 Hecke 特征层 |
| 't Hooft 算子 | 拓扑线算子，对应 Hecke 函子；Wilson 算子对应「张量 $E_V$」 |
| GNO 对偶 | 电荷格与磁荷格的交换；物理侧的 Langlands 对偶 |
| 单极子冒泡 | 用 Bogomolny 方程的解实现 Hecke 修改的物理机制 |

### B.5 易混五条

1. **特征值 ≠ 本征值**：本页统一写「特征值」。
2. **$\mathrm{IndCoh}\neq\mathrm{QCoh}$**：对奇异叠两者不同；谱侧必须用 $\mathrm{IndCoh}_{\mathcal{N}}$。
3. **$\mathrm{LocSys}$ 是叠**：不是概形，也不是「局部系的空间」的朴素意义。
4. **Hecke 特征层 ≠ Hecke 特征向量**：前者是层，后者是其在每点的纤维（或函数域类比中的特征函数）。
5. **「五部曲」是编者用语**：文献里没有这个正式名称，指 2024 年 I–V 五篇 arXiv 论文。

