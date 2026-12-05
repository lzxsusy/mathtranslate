# dg02 · 通读与核验笔记

## 0 底本与页码

| 项 | 内容 |
| --- | --- |
| 中文题名 | Higgs 丛的 Gerbe |
| 英文题名 | The Gerbe of Higgs Bundles |
| 作者 | Ron Y. Donagi（University of Pennsylvania）、Dennis Gaitsgory（University of Chicago） |
| 出处 | arXiv:math/0005132v3 [math.AG]，2002-04-04（v1 为 2000-05-15） |
| 规模 | 48 页，5 个分部（Part I–V），§0–§18，4 幅交换图，参考文献 26 条 |
| 分类 | 代数几何 / 几何 Langlands（Higgs 丛、cameral 覆盖、gerbe） |
| 数据集前缀 | `dg02/` |
| 交付 | 概念卡 52、推导卡 10、terms 155 条 |

**页码约定**：本 PDF 无封面偏移，页眉页码 = PDF 页序 = 印刷页 1–48，故 `pages` 与 `pdf_pages` 相同。中译注本 PDF 共 46 页（前置 9 页 + 正文 37 页），页序与底本不同，卡片一律以印刷页为准。

**公式约定**：底本全篇只有一处带编号的展示公式，即 §5 的式 (1)；另有带星号的条件 $(\ast)$（§4）与 $(\ast\ast)$（§11），§6 的条件 (1)(2)(3)(1$'$) 是对象相容条件而非公式编号。卡片引用公式时直接写式子，仅 (1)、(∗)、(∗∗) 带标号。

## 1 一句话

固定 cameral 覆盖 $\wt X\to X$ 后，以它为不变量的 Higgs 丛范畴是一个 $T_{\wt X}$-gerbe（定理 4.4），其类由三元组 $(\mathcal L,\gamma,\beta_i)$ 精确描述（定理 6.4）：$R$-扭曲管分歧、$N$-移位管正规化子扩张类、$\beta$ 管非本原余根——这三项正好是「给定 cameral 覆盖的 Higgs 丛同构类」这个 $H^1(X,T_{\wt X})$-torsor 的三个独立障碍。

## 2 与 BRIEF 的口径差异（重要）

| 维度 | BRIEF §二 的写法 | 底本实际 | 本集/本译本的处理 |
| --- | --- | --- | --- |
| 分部 | 「三部分（Part I §1–6、II §7–9、III §10–16）+ §17–18」 | **五个** Part：I §1–6（p9）、II §7–9（p20）、III §10–13（p24）、IV §14–16（p35）、V §17–18（p41） | 照底本排五个 `\ypart`，目录与正文均体现；本笔记与 README 记录此偏差 |
| 公式编号 | 「按 (1.1) 式编号，逐节」 | 只有 (1)、(∗)、(∗∗) | 照底本；译者说明 §四 记录 |
| 卡片数 | ≥30 | — | 62（52 概念 + 10 推导） |

## 3 底本的结构性观察

1. **编号是「节.序号」的混合序列**：同一节里，定义、段落、命题共用编号（2.1 是段落、2.2 是定义、2.3 是范畴、2.4 是段落、2.5/2.6 是定义、2.7 是段落、2.8 是范畴、2.9 是命题、2.10 是段落）。因此「命题 2.9」的编号在原文里与「2.8」这类段落号混排，翻译时保留原编号但不把段落也排成定理环境。
2. **证明全部后置**：定理 4.4（§14）、6.4（§16）、7.3（§15）、11.6（§12）、11.8（§13）。正文里以「证明见第 N 节」交叉引用约 20 处；卡片把「陈述」与「证明」分成 concept / deriv 两类。
3. **文字层严重失真**：$\wt X$ 的波浪号被抽成字母 `e`，$\ol{G/N}$、$\ol X$、$\ol T$ 的上划线整段丢失，连字 ﬁ/ﬂ 拆开。凡是引用英文原句的（卡片 `quote`、译文的术语对照），都必须以 PDF 渲染页为准；卡片 `quote` 反而要按文字层的实际字符写，否则逐字校验不过。
4. **没有脚注**：用文字层扫描与「PDF 字号 < 8.6pt 且位于页面下方」的块扫描双重核对，48 页无一条脚注。译文因此没有「原注」，只有 5 条译者注。
5. **图只有交换图**：4 幅，分别在 §6（短正合列 $1\to T\to N\to W\to1$ 与 $1\to\Hom(\wt X,T)\to\Aut_R\to W\to1$）、§11.9、§11.10、§12.6。译文全部用 TikZ 重画，不设图号（底本也没有）。
6. **Part II 的「普遍对象」是技术基石**：定理 7.3 给出的除子 $-\check\alpha_i(D^{\alpha_i})$ 是 §16 证明里唯一需要真正计算的地方（§15），也是 §17–18 里 $v$ 的构造所依赖的。

## 4 与相邻数据集的关系

- 本集是该论文的**第一个**资料卡集：在 `datasets/` 下检索 arXiv 号 0005132 与题名，除本集外没有同篇旧集（`datasets/_audit/third_party_2026-11-26/tmp/` 里的命中是别的论文参考文献中的引用，不是卡片集）。因此不存在「旧集 vs 新集」的口径对照。
- 主题上相邻的集：`datasets/sy02-29`、`sy02-31`、`sy02-32`、`sy0238`、`sy0246`、`sy0530`（同一 SY02 几何 Langlands 系列）与 `datasets/ngo08`（Ngô 基本引理，cameral 覆盖的另一条线）。本集**不**与它们互链，`related` 只在集内闭合。

## 5 核验记录

| 检查 | 命令 | 结果 |
| --- | --- | --- |
| 规范 | `python tools/card_spec_check.py --set dg02 --strict` | `cards=62 hard_cards=0 warn_cards=0 strict=True` |
| 引文 | `python datasets/dg02/tools/check_quotes.py --pdf-text "…/底本_full.txt"` | `checked 62 sources, failures=0` |
| 索引 | `python datasets/dg02/tools/gen_index.py --check` | `index.jsonl OK：62 张卡` |
| 页锚 | `python "…/工程文件/lint.py"` | `0 issues, 48 ysrc anchors, 0 missing pages` |

卡片页号与 quote 都是逐页核对后回写到数据表的（`tools/data_concepts.py`、`data_concepts2.py`、`data_derivs.py`），不是从 JSON 手改的——这样重跑 `gen_cards.py` 不会丢修正。
