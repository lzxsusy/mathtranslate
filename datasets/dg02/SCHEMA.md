# dg02 · 卡片字段规范

本集卡片遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集的补充口径。

## 底本与集内结构

- 底本：R. Y. Donagi, D. Gaitsgory, *The Gerbe of Higgs Bundles*, arXiv:math/0005132v3 [math.AG]，2002-04-04，48 PDF 页，印刷页 1–48（**无封面偏移**）。
- 中译注本：`08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/`，成品 46 页（前置 9 页 + 正文 37 页）。
- 单篇论文，`track` 直接用原文节号 `§0` … `§18`，与 `README.md` 的轨道表一一对应。

| track | 原文节 | 印刷页 |
|---|---|---|
| `§0` | 引言 | 2 |
| `§1`–`§2` | 正则中心化子；Higgs 丛与 cameral 覆盖 | 9–12 |
| `§3`–`§4` | Gerbe；$\Higgs_{\wt X}$ 是一个 gerbe | 13–16 |
| `§5`–`§6` | 分歧；主结果 | 16–19 |
| `§7`–`§9` | 普遍例子；简单情形；$GL(n)$ 的谱—cameral 对应 | 20–24 |
| `§10`–`§13` | $G/N$ 的结构；中心化子的群概形；两个结构定理的证明 | 24–35 |
| `§14`–`§16` | 定理 4.4、7.3、6.4 的证明 | 35–40 |
| `§17`–`§18` | $K$ 值 Higgs 丛；椭圆纤维化 | 41–46 |

（印刷页 1 是标题页、47–48 是参考文献，不立卡。）

## 文件与命名

- 路径：`cards/concepts/<slug>.json` 或 `cards/derivations/<slug>.json`。
- `id`：`dg02/concept/<slug>` 或 `dg02/deriv/<slug>`，与路径一致（derivation 的短名是 `deriv`）。
- 文件名 = slug，小写 kebab-case；编码 UTF-8（无 BOM），`indent=1`，单卡 ≤ 12 KB。
- 卡片由 `tools/gen_cards.py` 从 `tools/data_concepts.py`、`tools/data_concepts2.py`、`tools/data_derivs.py` 生成；**改卡片要改数据表**，手改 JSON 会在下次生成时被覆盖。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | `dg02/concept/<slug>` 或 `dg02/deriv/<slug>` |
| `type` | 是 | `concept` 或 `derivation` |
| `track` | 是 | `§0` … `§18` |
| `title` | 是 | 中文短标题 |
| `aliases` | 是（本集一律给） | 别名/英文原词，≤ 8 条，供检索 |
| `summary` | 是 | 1–3 句；derivation 卡最后一句说明是否有缺口 |
| `question` | 是 | 这张卡回答的问题 |
| `definition` | concept 必填 | `{text, notation}`；derivation 不写 |
| `key_points` | concept 必填 | ≥ 3 条 |
| `formulas` | 推荐（本集一律给） | 字符串列表，`$` 成对、花括号配对、单条 ≤ 800 字符 |
| `theorems` | 按需 | `{name, statement, proof{status, steps, gap_note}, source}` |
| `pitfalls` | 推荐（本集一律给） | ≥ 1 条，写「容易读错的地方」 |
| `goal`/`setup`/`steps`/`result`/`gaps` | derivation 必填 | `steps[].no/text/why`，≥ 2 步；`gaps` 非空（无缺口也要写出假设强度） |
| `related` | 是 | 完整 id，≤ 8 条，目标必须存在 |
| `sources` | 是 | ≥ 1 条，见下 |
| `rights` | 是 | 全集 `rewritten` |
| `status` | 是 | 全集 `dev` |
| `provenance_note` | 是（本集一律给） | 说明据底本哪一段改写、术语依 `工程文件/work/术语表.tsv` 冻结 |

## sources 口径

| 字段 | 必填 | 本集写法 |
|---|---|---|
| `book` | 是 | 全串统一：`Donagi–Gaitsgory, The Gerbe of Higgs Bundles (arXiv:math/0005132v3)` |
| `section` | 是 | 如 `§6（主结果）`、`§11.4（定理 11.6）` |
| `pages` | 是 | **整数列表**，且恰为单页（校验器对多页给 warn）：`[16]` |
| `pdf_pages` | 是 | 与 `pages` 相同（无封面偏移） |
| `page_note` | 是 | 全集统一：`印刷页 = PDF 页（底本共 48 页）` |
| `quote` | 是 | 英文逐字、单行、12–200 字符；空白归一化与连字折叠后必须是该页文本的子串 |
| `anchor` | 是 | `08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/源码/chunks/ch-0N.tex:L起-L止（说明）`，行号区间须完整落在该印刷页的 `\ysrc{p}` 页界内 |

## 本集特有口径

1. **文字层缺陷**：底本 PDF 把 $\wt X$ 的波浪号抽成字母 `e`、把 $\ol{\cdot}$ 的上划线整段丢掉。`quote` 必须按文字层的实际字符取（`Higgs e X`、`G/N`、`TorsT e X`），否则 `check_quotes.py` 会失败；译文按 PNG 视觉复原。含上划线记号的句子在 `quote` 中通常只能取其无上划线的部分，必要时换一句。
2. **一页多段**：底本很多页被切成 3–5 段（如 p2 有 Higgs gerbe、spectral cover、abstract Higgs bundle 三个题目）。卡片的 `anchor` 由 `gen_cards.py` 指向「该页最长的一段」的前 15 行，因此同一页的多张卡可能指向同一行号区间——这是有意为之（该页译文整体在此），说明文字里写清是哪一段。
3. **定理卡与证明卡分离**：本文的编号定理（4.4、6.4、7.3、11.6、11.8、17.5、18.5）各立一张 `concept` 卡陈述内容，其证明另立 `deriv` 卡（`proof-thm-*`）。`proof.status` 在概念卡里一律 `cited`（原文把证明后置），在推导卡里按实际写作 `complete` 或 `sketch`。
4. **`§14`、`§15` 无概念卡**：这两节整体是证明（定理 4.4、7.3 的证明），只有推导卡。
5. **原编号即标题**：`title` 用「定理 4.4」式的原编号，而不是自造的编号；原文没有编号的段落（如 §16.1 的自然函子）用描述性标题并注明节号。

## 校验

```bash
cd C:/Users/admin/Desktop/数译发布/gitee_shuyi
python tools/card_spec_check.py --set dg02 --strict            # 当前 cards=62 hard_cards=0 warn_cards=0
python datasets/dg02/tools/check_quotes.py --pdf-text "08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/工程文件/work/底本_full.txt"
python datasets/dg02/tools/gen_index.py --check                # index.jsonl OK：62 张卡
```
