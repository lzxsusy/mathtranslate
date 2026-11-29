# gw08 集口径（SCHEMA 补充）

本文件只写**本集**相对 [`04_playbook/23_资料卡制作规范_v1.md`](../../04_playbook/23_资料卡制作规范_v1.md) 的补充与落地约定；通用字段语义以规范 v1.0 为准，不重复。

## 1. 路径与命名

- 概念卡：`cards/concepts/<slug>.json`；推导卡：`cards/derivations/<slug>.json`。
- `id = gw08/concept/<slug>` 或 `gw08/deriv/<slug>`；文件名 = id 末段。
- UTF-8、2 空格缩进、中文直写（`ensure_ascii=False`）；单卡 ≤ 12 KB。

## 2. track

- 用原文节号：`§1`、`§2.1`、`§2.1.1`、`§3.4.2`、`§4.4`……
- 一张卡只归一个 track（取它主要论证所在的节）；跨节内容在 `related` 与 `key_points` 里指路，不拆卡。

## 3. sources（本集最易错处）

```json
{
  "book": "D. Gaiotto, E. Witten, Supersymmetric Boundary Conditions in N=4 Super Yang-Mills Theory, arXiv:0804.2902v2 (2008); J. Stat. Phys. 135 (2009) 789",
  "section": "§2.1",
  "pages": [8],
  "pdf_pages": [9],
  "page_note": "底本 PDF 页 = 印刷页 + 1",
  "quote": "…12–200 字符英文逐字…",
  "anchor": "08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/源码/chunks/ch-a2-01.tex:L120-L127"
}
```

- `pages` 用**印刷页**；`pdf_pages` 必须等于 `pages + 1`；两者不一致又缺 `page_note` 会触发 warn。
- `quote` 从 `C:/Users/admin/Downloads/gw08_work/pages/pNNN.txt`（NNN = 印刷页）复制；跨行断词拼回；不要含公式碎片（文本层公式已乱）。
- `anchor` 的行号区间必须落在该 chunk 内该印刷页的 `\ysrc{N}` 与下一个 `\ysrc{N+1}` 之间，区间长度 3–15 行。
- 一卡可有多条 source（不同页/不同节）；每条都要 quote + anchor。

## 4. theorems 与 derivation

- theorem 的 `kind` 用原文层级：原文写 Theorem 用 `theorem`，写 Proposition/Statement 用 `proposition`/`claim`，引述已知结果用 `lemma`。
- `proof.status`：
  - `complete`：卡片里给出完整步骤（少见，只有原文证明很短时才用）；
  - `sketch`：给出骨架，必须写 `gap_note` 说明缺哪一步；
  - `cited`：原文只引文献，不重证；
  - `none`：原文只陈述、无证明。
- 推导卡用 `goal / setup / steps / result / gaps`，`steps` 每步带 `why`（依据的式号或恒等式），`gaps` 至少 1 项，无缺口写「无」。

## 5. related

- 2–4 条为宜，上限 8；只能连本集真实存在的 id。
- 不连 `ggl21/*`、`sy02-31/*`；跨集关系写在 `provenance_note` 或本集 `NOTES.md`。

## 6. 状态与权利

- `rights = "rewritten"`（中文重写，不复制原文段落）；`status = "dev"`。
- `provenance_note` 写：依据的印刷页范围 + 中译 chunk + 与 ggl21 旧卡的关系（若有）。

## 7. 生成物

- `index.jsonl`、`MAP.md` 由 `tools/gen_index.py`、`tools/gen_map.py` 生成，带 `--check` 供 CI 比对，不手改。
- `NOTES.md` 人工维护：页码归属、术语取舍、原文笔误、待二次复核的卡。

## 8. 校验

```bash
python tools/card_spec_check.py --set gw08 --strict   # 要求 hard=0 legacy=0 warn=0
python datasets/gw08/tools/check_quotes.py            # 要求失败 0 条
```
