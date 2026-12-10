# C-GEO-OPERS · Oper：B-约化、Hitchin torsor 与非分歧/一般位置变体

> 状态：**release_candidate（B2 29/30，0 HF；source_checked 5/5；KaTeX 99 公式 0 错；page_pdf 5/5 文本定位，未人工逐页核）**。第五条概念 thread；满足 gate 的候选，不是人工签收版。
> 机器可读：`thread.json`；任务：`tasks.jsonl`；候选：`candidates.jsonl`。

## 1. 概念卡

| 项 | 内容 |
|---|---|
| 概念 | $\check G$-oper（相对 $X$ 的 $D_X$-概形 $Y$） |
| 中文 | oper（带 B-约化与 transversality 的联络） |
| 一句话 | oper 是 $\check B$-挠子加诱导 $\check G$-挠子上的联络，第二基本形式落在开 $\check B$-轨道；oper 空间是 Hitchin 底空间的 torsor。 |
| 不是 | 不是局部系统；不是 Hitchin 底空间；不是单个典范 oper；不是 $A\cong A^{\mathrm{cl}}$。 |

## 2. 证据表

| ID | 源 | 类型 | 主张 | 缺口 |
|---|---|---|---|---|
| E1 | `源码/chapters/ch14.tex:12-18` | definition | 二元组 $(\mathcal F_{\check B},\nabla)$，$c(\nabla)$ 落在开 $\check B$-轨道（简单负根分量处处非零）；函子由 $D_X$-概形 $\Op^D_{\check G}$ 表示。 | 只给相对 $D_X$-概形的定义与可表性；未展开 oper 与局部系统的对应。 |
| E2 | `源码/chapters/ch14.tex:19-27` | mechanism | 命题 14.1.1：$\Op_{\check G}(X)$ 是 $\Hitch_{\check G}(X)$ 的 torsor；$\operatorname{gr}A\simeq A^{\mathrm{cl}}$。 | 预叠意义；transnote（22-24）引 nLab，是二手；没有具体平凡化。 |
| E3 | `源码/chapters/ch15.tex:23-33` | boundary | $\Op^{\mathrm{unr}}_{\check G}=\Op_{\check G}(D^\times)\times_{\LocSys(D^\times)}\LocSys(D)$：只要求底层局部系统延拓，不要求 oper 约化正则延拓；按 $\check\lambda$ 分层。 | 只给局部圆盘/形式片；整体曲线与分歧点未展开。 |
| E4 | `源码/chapters/ch16.tex:197-210` | application | $\mathcal B_{G,\mathrm{irr}}\simeq\pi_{\mathrm{dR},!}\omega$；对偶给出有限 étale 交换代数 $\mathcal A_{G,\mathrm{irr}}$（定理 16.9.1）。 | 证明是 sketch；16.9.1 只给有限 étale；平凡性由 BKS（A/B/C/D）与 16.10（n=1 良好情形）补足。 |
| E5 | `源码/chapters/ch14.tex:124-147` | application | Beilinson–Drinfeld 定理 14.5.1：$\Aut_\sigma$ 是 Hecke 特征层，$H_{V,x}(\Aut_\sigma)\simeq V_{\sigma,x}\otimes\Aut_\sigma$。 | 证明用 BD 局部化与 Hecke 作用/局部化相容；124-147 未直接引用定理 14.3.1。不覆盖一般自守表示。 |

### 2.1 成对关系

| 从 | 到 | 关系 | 说明 |
|---|---|---|---|
| E1 | E2 | **application** | 定义给出 oper 空间；命题说明它在 Hitchin 底空间上的 torsor 结构。 |
| E1 | E3 | **boundary** | 圆盘 $D$ 上的 oper 到非分歧变体；只放松约化的正则延拓。 |
| E2 | E4 | **analogue** | $\Op^{\mathrm{gen}}$ 以 $\LocSys^{\mathrm{irr}}$ 为基，$\mathcal B$ 是其 de Rham 直接像；与 Hitchin torsor 不同基，不是简单类比。 |
| E1 | E5 | **application** | oper 作为谱侧对象，通过 Hecke 作用连到自守侧 $\Aut_\sigma$。 |

## 3. 真正值得教给模型的差异

1. **oper ≠ 局部系统**：oper 带 $\check B$-约化与 transversality；局部系统只记底层 $\check G$-局部系统。oper 到 $\LocSys$ 有遗忘/单值映射，但一般局部系统推不出 oper。
2. **oper 空间 ≠ Hitchin 底空间**：命题 14.1.1 说它是 Hitchin 底空间的 torsor；transnote（22-24，二手）进一步解释为“没有典范 oper 作基点”，任取两个 oper 之差才给出 Hitchin 场。$\operatorname{gr}A\simeq A^{\mathrm{cl}}$ 是相伴分次，不是 $A\cong A^{\mathrm{cl}}$。
3. **圆盘 $D$ 上的 oper ≠ 非分歧 oper**：非分歧只要求底层局部系统延拓到 $D$，不要求 oper 的 $\check B$-约化在 $D$ 上正则延拓；$\Op_{\check G}(D)\to\Op^{\mathrm{unr}}_{\check G}$ 不是同构。
4. **非分歧形式片 ≠ 正则分层**：源文只写 $\Op^{\mathrm{reg},\check\lambda}_{\check G}\subset(\Op^{\mathrm{unr},\check\lambda}_{\check G})_{\mathrm{red}}$（未断言真包含），不能把正则分层当成整个形式片。
5. **一般位置 oper ≠ oper（模空间层面）**：$\Op^{\mathrm{gen}}_{\check G,\mathrm{irr}}$ 是 $\LocSys^{\mathrm{irr}}_{\check G}$ 上的叠，不是 $\Op_{\check G}(X)$ 的子叠；纤维是一般位置 $\check B$-约化，不是单个 oper，不能直接用“更大/更小”比较。
6. **$\Aut_\sigma$ ≠ oper**：oper 是谱侧对象，$\Aut_\sigma$ 是自守侧 D-模；定理断言 Hecke 作用等于张量 $V_{\sigma,x}$，不是把两者等同。

## 4. 任务

- T01 定义 oper（E1）
- T02 解释 oper 条件（E1）；不额外断言轨道唯一性或最大非退化性
- T03 比较 oper 空间与 Hitchin 底空间（E2）
- T04 解释 torsor 与“没有典范基点”（E2）
- T05 比较圆盘 D 上的 oper/非分歧 oper（E3）
- T06 边界：形式片与正则分层（E3）
- T07 比较一般位置 oper 与 oper（E4）
- T08 定理 16.9.1 与有限 étale 覆盖（E4）
- T09 定理 14.5.1 与 Hecke 函子（E5）
- T10 三层综合：oper / Hitchin torsor / 自守侧 Aut（E1,E2,E5）

## 5. 卡级候选

| 卡 | anchor | 证据 |
|---|---|---|
| `GL.C.glc.g-oper` | `ch14.tex:12-18` | E1 |
| `GL.C.glc.opers-hitchin-torsor` | `ch14.tex:19-27` | E2 |
| `GL.C.glc.unramified-oper` | `ch15.tex:23-33` | E3 |
| `GL.C.glc.generic-oper-coalgebra` | `ch16.tex:197-210` | E4 |
| `GL.C.glc.hecke-eigensheaf-oper` | `ch14.tex:124-147` | E5 |

## 6. 验收状态

- [x] 5 条源文逐条对到实际文件/行号；quote 逐字取自 TeX（B2 r3 独立复评 29/30，0 HF）。
- [x] 任务均绑定 evidence_id；expected 不超出证据范围。
- [~] PDF 页码：5/5 `pdftotext -layout` 文本定位；未人工逐页核。
- [x] KaTeX 渲染 99 个公式，0 错（`KATEX_REPORT.json`）。
- [x] E2 的 transnote（22-24）标 secondary；其余 primary。
- [x] AI 读者：B0 24/30（硬错/越界已修）；B2 r3 29/30，0 HF，可发布。
