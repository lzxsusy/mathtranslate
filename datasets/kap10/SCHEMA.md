# kap10 · 卡片字段规范

本集卡片遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集的补充口径。

## 底本与集内结构

- 底本：A. Kapustin, *Topological Field Theory, Higher Categories, and Their Applications*, arXiv:1004.2307v2 [hep-th]，2010-04，22 PDF 页，印刷页 1–22（**无封面偏移**）。
- 中译注本：`08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/`。
- 单篇论文，`track` 直接用原文节号，与 `README.md` 的轨道表一一对应。

| track | 原文节 | 印刷页 |
|---|---|---|
| `§1` | 引言 | 1–3 |
| `§2.1` | 二维中的扩展 TFT | 3–5 |
| `§2.2` | 三维中的扩展 TFT | 5–9 |
| `§2.3` | $n$ 维中的扩展 TFT | 9–10 |
| `§3.1` | 定义与基本性质（RW 模型） | 10–13 |
| `§3.2` | 凝聚层导出范畴的幺半形变 | 13–16 |
| `§4.1` | 电磁对偶与拓扑规范理论 | 16–17 |
| `§4.2` | 从拓扑规范理论到几何 Langlands 对偶 | 17–18 |
| `§5` | 开放问题 | 18–20 |

（§6 是致谢与参考文献，不立卡。）

## 文件与命名

- 路径：`cards/concepts/<slug>.json` 或 `cards/derivations/<slug>.json`。
- `id`：`kap10/concept/<slug>` 或 `kap10/deriv/<slug>`，与路径一致。
- 文件名 = slug，小写 kebab-case；编码 UTF-8（无 BOM），2 空格缩进，单卡 ≤ 12 KB。
- 卡片由 `tools/_gen_concepts_*.py`、`tools/_gen_derivs.py` 初写（生成脚本保留在集内，便于按同一体例补卡）；手改后**不要**重跑生成脚本，避免覆盖。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | `kap10/concept/<slug>` 或 `kap10/deriv/<slug>` |
| `type` | 是 | `concept` 或 `derivation` |
| `track` | 是 | `§1` … `§5`（含子节） |
| `title` | 是 | 中文短标题 |
| `aliases` | 是（本集一律给） | 别名/英文原词，≤ 8 条，供检索 |
| `summary` | 是 | 1–3 句；derivation 卡最后一句说明是否有缺口 |
| `question` | 是 | 这张卡回答的问题 |
| `definition` | concept 必填 | `{text, notation}`；derivation 不写 |
| `key_points` | concept 必填 | ≥ 3 条 |
| `formulas` | 推荐（本集一律给） | 字符串列表，`$` 成对、花括号配对、单条 ≤ 800 字符 |
| `theorems` | 按需 | `{name, statement, proof{status, steps, gap_note}, source}` |
| `pitfalls` | 推荐（本集一律给） | ≥ 1 条，写「容易读错的地方」 |
| `goal`/`setup`/`steps`/`result`/`gaps` | derivation 必填 | `steps[].no/text/why`，≥ 2 步；`gaps` 必须非空（无缺口也要写出假设强度） |
| `related` | 是 | 完整 id，≤ 8 条，目标必须存在 |
| `sources` | 是 | ≥ 1 条，见下 |
| `rights` | 是 | 全集 `rewritten` |
| `status` | 是 | 全集 `dev` |
| `provenance_note` | 是（本集一律给） | 说明据底本哪一段、与 ggl20 哪张卡对应 |

## sources 口径

| 字段 | 必填 | 本集写法 |
|---|---|---|
| `book` | 是 | 全串统一：`A. Kapustin, Topological Field Theory, Higher Categories, and Their Applications, arXiv:1004.2307v2 [hep-th], 2010, 22 pp.` |
| `section` | 是 | 如 `§2.2（五边形与 2-范畴）` |
| `pages` | 是 | 印刷页整数列表；底本页眉 1–22 |
| `pdf_pages` | 是（本集一律写） | `pdf_pages = pages`（无偏移，便于与旧集 ggl20 的 PDF 页序对照） |
| `page_note` | 是 | 统一 `印刷页 = PDF 页（底本无封面偏移，共 22 页）` |
| `quote` | 是 | 英文逐字，12–200 字符，**单行、不跨行**；空白归一化 + 连字折叠后须是所声明印刷页文本的子串 |
| `anchor` | 是 | `08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/源码/chunks/ch-0N.tex:L起-L止（说明）`，行号区间须完整落在该印刷页的 `\ysrc{p}` 页界内（页界可跨文件，见下） |

## 页界可跨文件

SY02-91 的中译本按 §1–§5 分块，一节未必起于印刷页首：例如印刷页 3 从 `ch-01.tex` 的 `\ysrc{3}` 开始，到 `ch-02.tex` 的 `\ysrc{4}` 之前结束。故 `tools/check_quotes.py` 按 **chunk 文件名的自然顺序**扫描所有 `\ysrc{p}`，建立「印刷页 → (文件, 起始行, 结束行)」的全局有序表，再按文件边界切成若干段；`anchor` 只要完整落在其中任一段即可。修改换页位置后必须重跑该工具。

## 定理与证明

- 底本**没有编号定理**；§3.2 的 *Conjecture* 是唯一的正式陈述，且原文未编号。`theorems[].name` 用描述性中文小标题（如「幺半形变由 MC 方程的解参数化」），不冒充「定理 3.1」。
- `proof.status`：`complete`（原文给了完整论证）/ `sketch`（原文只给思路或本卡补了步骤，必须带 `gap_note`）/ `cited`（引外部文献）/ `none`。
- `proof.steps` 每步 `{no, text, why}`；`why` 写这一步为什么成立或为什么需要，不写空话。

## 校验

```bash
python tools/card_spec_check.py --set kap10 --strict          # hard=0 legacy=0 warn=0
python datasets/kap10/tools/gen_index.py --check              # 34 行
python datasets/kap10/tools/gen_map.py --check
python datasets/kap10/tools/check_quotes.py --pdf-text <底本 full.txt>   # 0 failures
```

`check_quotes.py` 的两条规则：① `quote` 归一化后是所声明 `pages` 的文本子串；② `anchor` 的行号区间完整落在对应印刷页的 `\ysrc{p}` 页界内。
