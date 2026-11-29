# kp08 · 卡片字段规范

本集卡片遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集的补充口径。

## 底本与集内结构

- 底本：A. Kapustin, *A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections*, arXiv:0811.3264v1 [hep-th], 2008-11-20，18 PDF 页，印刷页 0–17。
- 中译注本：`08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）/`。
- 单篇论文，`track` 直接用原文节号 `§1`、`§2`、…、`§6.1`、`§6.2`、`§6.3`，与 `README.md` 的轨道表一一对应。

| track | 原文节 | 印刷页 |
|---|---|---|
| `§1` | Introduction | 1–3 |
| `§2` | GL-twisted theory at $t=0$ | 4–5 |
| `§3` | Reduction to two dimensions | 5–6 |
| `§4` | From A-branes to noncommutative B-branes | 6–9 |
| `§5` | From noncommutative B-branes to twisted D-modules | 10–12 |
| `§6.1` | Line operators | 13 |
| `§6.2` | Surface operators | 14 |
| `§6.3` | Ramified quantum geometric Langlands | 14–16 |

## 文件与命名

- 路径：`cards/concepts/<slug>.json` 或 `cards/derivations/<slug>.json`。
- `id`：`kp08/concept/<slug>` 或 `kp08/deriv/<slug>`，与路径一致。
- 文件名 = slug，小写 kebab-case；编码 UTF-8（无 BOM），2 空格缩进，单卡 ≤ 12 KB。
- 卡片由本机 `C:\Users\admin\Downloads\kp0811\` 下的生成脚本初写，之后手改；手改后不再重跑生成脚本，避免覆盖。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | `kp08/concept/<slug>` 或 `kp08/deriv/<slug>` |
| `type` | 是 | `concept` 或 `derivation` |
| `track` | 是 | `§1` … `§6.3` |
| `title` | 是 | 中文短标题 |
| `aliases` | 是（本集一律给） | 别名/英文原词，≤ 8 条，供检索 |
| `summary` | 是 | 1–3 句；derivation 卡最后一句说明是否有缺口 |
| `question` | 是 | 这张卡回答的问题 |
| `definition` | concept 必填 | `{text, notation}`；derivation 不写 |
| `key_points` | concept 必填 | ≥ 3 条 |
| `formulas` | 推荐 | 字符串列表，`$` 成对、花括号配对、单条 ≤ 800 字符 |
| `theorems` | 按需 | `{name, statement, proof{status, steps, gap_note}, source}` |
| `pitfalls` | 推荐（本集一律给） | ≥ 1 条，写「容易读错的地方」 |
| `goal`/`setup`/`steps`/`result`/`gaps` | derivation 必填 | `steps[].no/text/why`，≥ 2 步；`gaps` 必须非空（无缺口也要写出假设强度） |
| `related` | 是 | 完整 id，≤ 8 条，目标必须存在 |
| `sources` | 是 | ≥ 1 条，见下 |
| `rights` | 是 | 全集 `rewritten` |
| `status` | 是 | 全集 `dev` |
| `provenance_note` | 是（本集一律给） | 说明据底本哪一段、与 ggl19 哪张卡对应 |

## sources 口径

| 字段 | 必填 | 本集写法 |
|---|---|---|
| `book` | 是 | 全串统一：`A. Kapustin, A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections, arXiv:0811.3264v1 [hep-th], 2008, 18 pp.` |
| `section` | 是 | 如 `§4 From A-branes to noncommutative B-branes（边界可观测代数）` |
| `pages` | 是 | 印刷页整数列表；底本页眉 1–17，封面为 0 |
| `pdf_pages` | 有偏移才写 | 本集一律写 `pages + 1` |
| `page_note` | 有偏移必须 | 统一 `PDF 页 = 印刷页 + 1（封面为印刷页 0）` |
| `quote` | 是 | 英文逐字，12–200 字符，**单行、不跨行**；空格归一化后须是所声明印刷页文本的子串 |
| `anchor` | 是 | `08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）/源码/chunks/ch-aN-MM.tex:L起-L止（说明）`，行号区间须落在该印刷页的 `\ysrc{p}` 页界内 |

## 定理与证明

- 底本**没有编号定理**；`theorems[].name` 用描述性中文小标题，格式如「MO 对偶蕴涵导出 Morita 等价」，不冒充「定理 3.1」。
- `proof.status`：`complete`（原文给了完整论证）/ `sketch`（原文只给思路或本卡补了步骤，必须带 `gap_note`）/ `cited`（引外部文献）/ `none`。
- `proof.steps` 每步 `{no, text, why}`；`why` 写这一步为什么成立或为什么需要，不写空话。

## 校验

```bash
python tools/card_spec_check.py --set kp08 --strict          # hard=0 legacy=0 warn=0
python datasets/kp08/tools/gen_index.py --check
python datasets/kp08/tools/gen_map.py --check
python datasets/kp08/tools/check_quotes.py --pdf-text <full.txt>   # 0 failures
```

`check_quotes.py` 的两条规则：① `quote` 归一化后是所声明 `pages` 的文本子串；② `anchor` 的行号区间完整落在对应印刷页的 `\ysrc{p}` 页界内。
