# BRIEF · SY02-132 非线性 Poisson 公式与 Langlands 函子性原理

## 一、书目

| 项 | 内容 |
|---|---|
| 原文 | *Formules de Poisson non linéaires et principe de fonctorialité de Langlands* |
| 作者 | Laurent Lafforgue（IHÉS） |
| 底本 | 作者自印讲稿 PDF，2013 年，29 页；2013-05-26/27 东京 Takagi 研讨会、2013-11-08 清华「Loo-Keng Hua Distinguished Lecture」报告底稿 |
| 中译 | 非线性 Poisson 公式与 Langlands 函子性原理·中译注本 |
| 篇幅 | 21 页（前置 2 页 + 正文 19 页）；中文 6,475 字（不含公式与英术语） |
| 结构 | 引言 + 10 节 + 参考文献；无附录、无索引、无图（0 幅图，纯公式） |
| 编号 | 命题 7、引理 7、定理 5、推论 1、定义 2、注 6（均按原文不编号） |

## 二、结构页表（原文页 → 译本页）

| 节 | 原文 | 译本 |
|---|---|---:|
| 封面 | 1 | 1 |
| 目录 | — | 2 |
| 引言 | 2 | 3 |
| §1 $M_r(\mathbb R)$ 上的傅里叶变换 | 6 | 5 |
| §2 $M_r(F_x)$ 上的傅里叶变换 | 7 | 6 |
| §3 $G(F_x)$ 的光滑容许不可约表示的空间 | 8 | 7 |
| §4 线性傅里叶变换的谱分解 | 10 | 8 |
| §5 $G(F_x)$ 上的傅里叶变换 | 14 | 10 |
| §6 $M_r(\mathbb R)$ 与 $M_r(\mathbb A)$ 上的 Poisson 公式 | 18 | 13 |
| §7 $GL_r(\mathbb A)$ 上 Poisson 公式的新表述 | 20 | 15 |
| §8 $G(\mathbb A)$ 上 Poisson 公式所寻求的形式 | 24 | 16 |
| §9 分裂环面的情形 | 27 | 18 |
| §10 分裂约化群的情形 | 27 | 19 |
| 参考文献 | 29 | 20 |

逐页平移非恒定；精确锚点见 `源码/chunks/*.tex` 中每一处 `\srcpage{原页}` 边注。

## 三、翻译决定（可复查）

1. **对原文存疑一律照译 + 批注**，不悄悄改。已知 11 条（`work/疑点清单.tsv` Q01–Q11），例：§2 命题 (ii) 的 $\overline\psi_x$ 在文字层丢失上划线、§6 定理用 $M_n$ 与 $M_r$ 混写、§7 的 $I^N_{x_0}(\pi,Z)$ 定义两处「逆」指代歧义。
2. **术语先冻结后落笔**：`caractère`＝特征（不译「角色」）、`corps local`＝局部域、`forme automorphe/cuspidale`＝自守/尖形式、`très ramifié`＝充分分歧、`fonction de Schwartz`＝Schwartz 函数。
3. **不译的专名**：Lanlands、Langlands、Tate、Godement、Jacquet、Satake、Poisson、Schwartz、Hecke、Plancherel、Lafforgue；「阿代尔」「幂等」「素位」三类本土化词照本库既有译法。
4. **公式不重排**：原文以 `$\psi_\infty$-transformation`、`$\rho$-fonction` 这类复合记法为主，中文用「$\psi_\infty$-傅里叶变换」保留记号位；显示式逐式与原页对过（重点：$|\det|^{-r}$ 与 $-r/2$ 两套指数、$I^N$ 的产品次序）。
5. **符号保留原文**：$|F|$（素位集）、$\mathrm{Im}\{\pi\}^r_{x,K}$（Plancherel 测度支撑）、$\hat G$、$\rho^\vee$、$S_r$、$\mathbb F_{q_x}((X))$。
6. **无图**，故无图注/图版规则适用；参考文献 5 条按原序、原文语言保留，中文题名括注。

## 四、状态勾选

- [x] 通读笔记（`work/通读笔记.md`，G0）
- [x] 疑点清单未解 = 0（G0）
- [x] 术语表与定义冻结（`work/glossary.tsv`、`work/definitions.tsv`）
- [x] 分块契约卡 9 张（`work/contracts/`，G1）
- [x] 9 块全译 + 单块自检 0 错（G2）
- [x] 全书装配 21 页、0 error / 0 Overfull / 0 缺字（G3，`reports/G3_装配报告.md`）
- [x] S3 三线验收（G4，`reports/G4_验收报告.md`）
- [x] 资料卡五件（`资料卡/`）
- [x] 统计与 MANIFEST 复算（`make_stats.py --write`；`check_manifest.py` 0/0/0）
- [ ] 独立审校轮次（公开发布前补，见 29 号）

## 五、复现

见 `工程文件/编译说明.md`；一键装配 `工程文件/tools/build_all.sh`。

## 六、底本细节（取自首页与文字层实测）

- 首页脚注：本稿为 2013-05-25/26 东京 Takagi 研讨会两次报告与 2013-11-08 北京清华大学「Loo-Keng Hua Distinguished Lecture」的共同底稿；打字 Cécile Gourgues。
- PDF 页序 = 印刷页码（offset 0），29 页；每页文字层中位 1,402 字符，重音以组合字符抽出、上下标顺序会乱，公式一律回 150 dpi 页面图核对（`work/pages/`）。
- 语言：法语（无英译本）；无图、无索引、无附录。

## 七、仓库对照结论（开工前查重）

- 本库既无该文全译，也无节译；仅 SY02-60（相对朗兰兹对偶）引用同一作者的后续论文（Japan J. Math. 9 (2014) 1–68），篇目不同。
- 术语与本库既有译法已查（`termbase`/`03_translations_meta`），冲突 0。
