# dg02 ·《Higgs 丛的 Gerbe》资料卡集

底本：R. Y. Donagi, D. Gaitsgory, *The Gerbe of Higgs Bundles*, arXiv:math/0005132v3 [math.AG]，2002-04-04，**48 页**，印刷页 1–48（本 PDF 无封面偏移：第 1 页就是印刷页 1，页眉页码与 PDF 页序一致）。

中译注本：`08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/`（XeLaTeX；源码切片 `源码/chunks/ch-01.tex` … `ch-20.tex`；成品 `deliverable/SY02-94_Higgs丛的Gerbe_译注本.pdf`，46 页）。

本集是**单篇论文**的系统资料卡集，按 v1.0 规范（`04_playbook/23_资料卡制作规范_v1.md`）从零制作，共 **62 张卡**（52 张 `concept` + 10 张 `derivation`）。

## 30 秒入口

1. 想知道「这篇论文到底证了什么」→ `dg02/concept/higgs-gerbe`、`dg02/concept/main-theorem-6-4`、`dg02/concept/three-obstructions`。
2. 想知道「为什么是 gerbe 而不是模空间」→ `dg02/concept/thm-4-4` + `dg02/deriv/proof-thm-4-4`。
3. 想知道「三元组 $(\mathcal L,\gamma,\beta_i)$ 各管什么」→ `dg02/concept/higgs-prime`、`dg02/concept/r-twist`、`dg02/concept/non-primitive-coroot`。
4. 想知道「$T_{\wt X}$ 是怎么定义的、为什么带 $(\ast)$ 条件」→ `dg02/concept/tilde-t-sheaf`、`dg02/concept/cameral-cover`。
5. 想知道「机器在哪」→ `dg02/concept/thm-11-6`（$\chi:\mathcal C\to\mathbf T$ 同构）、`dg02/concept/thm-11-8`（$\xi$ 光滑满），证明见 `dg02/deriv/proof-thm-11-6`、`dg02/deriv/proof-thm-11-8`。
6. 想知道「例子对不对」→ `dg02/concept/spectral-vs-cameral`、`dg02/concept/sl2-case`、`dg02/concept/pgl2`、`dg02/deriv/proof-prop-9-5`。
7. 想知道「有什么用」→ `dg02/concept/thm-17-5`、`dg02/concept/cor-17-8`、`dg02/concept/thm-18-5`、`dg02/concept/cor-18-7`。

## 轨道表

| track | 原文节 | 印刷页 | 卡片 |
|---|---|---|---|
| `§0` | 引言 | 2 | 6 概念 |
| `§1` | 正则中心化子 | 9–10 | 2 概念 |
| `§2` | Higgs 丛与 cameral 覆盖 | 11–12 | 3 概念 |
| `§3` | Gerbe | 13–15 | 3 概念 |
| `§4` | $\Higgs_{\wt X}$ 是一个 gerbe | 15–16 | 4 概念 |
| `§5` | 分歧 | 16–18 | 4 概念 |
| `§6` | 主结果 | 18–19 | 3 概念 |
| `§7` | 普遍例子 $G/N$ | 20 | 2 概念 |
| `§8` | 几个简单情形 | 21–22 | 3 概念 |
| `§9` | $GL(n)$ 的谱覆盖与 cameral 覆盖 | 22–24 | 3 概念 + 1 推导 |
| `§10` | $G/N$ 的结构 | 24–27 | 3 概念 + 2 推导 |
| `§11` | 中心化子的群概形 | 27–30 | 5 概念 |
| `§12` | 定理 11.6 的证明 | 31 | 1 概念 + 1 推导 |
| `§13` | 定理 11.8 的证明 | 34 | 1 概念 + 1 推导 |
| `§14` | 定理 4.4 的证明 | 35 | 1 推导 |
| `§15` | 定理 7.3 的证明 | 36 | 1 推导 |
| `§16` | 定理 6.4 的证明 | 37–39 | 1 概念 + 1 推导 |
| `§17` | $K$ 值 Higgs 丛 | 41–42 | 4 概念 + 1 推导 |
| `§18` | 椭圆纤维化 | 43–46 | 4 概念 + 1 推导 |

（`§14`、`§15` 只有推导卡：这两节整体是证明，无可独立成概念卡的新定义。`§9` 的 `prop-9-3` 立概念卡、`proof-prop-9-5` 立推导卡，因为前者是等价定理、后者是技术引理的证明。）

## 口径

- **页码**：`pages` 取底本页眉的印刷页 1–48；本集 `pdf_pages = pages`（无封面偏移），每张卡的 `sources[]` 都带 `page_note`。中译注本 PDF 共 46 页且前置部分占 9 页，页序与底本**不同**，勿混用。
- **引文**：`quote` 是英文底本逐字文本，12–200 字符，只取**单行、不跨行**的散文片段。底本 PDF 的文字层把 $\wt X$ 的波浪号抽成字母 `e`、把上划线整段丢失，因此凡是含 $\wt X$、$\ol{G/N}$ 的句子，`quote` 一律按文字层的实际字符取（例如 `Higgs e X`、`G/N`），以保证 `check_quotes.py` 能逐字匹配；译文则按 PDF 视觉复原。全部 62 条引文过 `tools/check_quotes.py`：空白归一化、连字（ﬁ/ﬂ/ﬀ/ﬃ/ﬄ）折叠后，必须是所声明印刷页文本的子串，当前 **0 failures**。
- **锚点**：`anchor` 指向中译注本 `源码/chunks/ch-0N.tex` 的行号区间（`L起-L止`），括注说明该段讲什么。本篇的页锚会**跨文件**（例如印刷页 3 起于 `ch-01.tex`、延伸到 `ch-02.tex`），故校验器按 chunk 文件顺序建全局页界表再切段，要求锚点区间完整落在其中一段内。`tools/gen_cards.py` 的 `anchor(page)` 自动取该页最长的一段的前 15 行。
- **编号**：底本每个带编号的段落与陈述共用一个「节号.序号」序列（如 2.2 是定义、2.3 是范畴、2.9 是命题），卡片标题用陈述类型 + 原编号（`thm-4-4`、`prop-10-6`、`cor-18-7`），`theorems[].name` 保留原文措辞的意译。
- **层级**：`theorems[].proof.status` 为 `complete` 表示原文给了完整证明、`sketch` 表示原文只给思路（带 `gap_note` 说明缺口）、`cited` 表示原文只引文献、`none` 表示无证明。
- **状态**：全部 `status: dev`（AI 自检通过、待人类核验）；`rights: rewritten`，中文重写、公式照录、英文短引 ≤200 字符，不收原文段落。

## 生成与校验

```bash
cd C:/Users/admin/Desktop/数译发布/gitee_shuyi
python tools/card_spec_check.py --set dg02 --strict
python datasets/dg02/tools/check_quotes.py --pdf-text "08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/工程文件/work/底本_full.txt"
python datasets/dg02/tools/gen_index.py --check
```

卡片由 `tools/gen_cards.py` 从 `tools/data_concepts.py`、`tools/data_concepts2.py`、`tools/data_derivs.py` 生成——**改卡片要改数据表**，直接改 JSON 会在下次生成时被覆盖。`tools/gen_map.py` 重新生成 `MAP.md`，`tools/gen_terms.py` 重新生成 `terms.tsv`。
