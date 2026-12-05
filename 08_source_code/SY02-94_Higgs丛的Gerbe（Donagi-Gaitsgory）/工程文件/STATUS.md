# SY02-94 状态

更新：2026-12-05

## 一、完成度

| 交付项 | 状态 | 说明 |
| --- | --- | --- |
| 译注本 PDF | 完成 | `deliverable/SY02-94_Higgs丛的Gerbe_译注本.pdf`，46 页（底本 48 页，差 2，在 ±5 内） |
| 源码 chunks | 完成 | `源码/chunks/ch-01.tex` … `ch-20.tex`，按 § / Part 切块 |
| 页锚 | 完成 | 48 个 `\ysrc`，印刷页 1–48 全覆盖、严格递增、无重复 |
| 编译 | 完成 | xelatex 三遍，0 error / 0 Overfull / 0 缺字 / 0 undefined |
| 通读笔记 | 完成 | `工程文件/work/通读笔记.md` |
| 疑点清单 | 完成 | `工程文件/work/疑点清单.tsv`，30 条，未解 0 |
| 术语表 | 完成 | `工程文件/work/术语表.tsv`，155 条 |
| 资料卡 | 完成 | `datasets/dg02/`，62 张（52 概念 + 10 推导） |
| 报告 | 完成 | `工程文件/reports/编译报告.md`、`工程文件/reports/lint.md` |
| 自检 | 全绿 | 见 §三 |

## 二、与 BRIEF 的偏差（逐条）

| BRIEF 的写法 | 实际做法 | 理由 |
| --- | --- | --- |
| 「三部分（Part I §1–6、II §7–9、III §10–16）+ §17–18」 | 照底本排**五个** Part（p9/20/24/35/41） | 底本有五个 Part 标题；验收要求分部标题进正文与目录。已记录于 `通读笔记.md` §五与 `README.md` §三 |
| 「公式按 (1.1) 式编号，逐节」 | 只有式 (1) 与条件 $(\ast)$、$(\ast\ast)$ 带编号，照底本 | 底本全篇只有一处编号公式与两处带星号条件；§6 的 (1)(2)(3)(1$'$) 是对象相容条件。已记录于 `源码/front/translator.tex` §四 |
| 卡片 ≥30 | 62 张 | 用户要求 ≥42，实际做到 62（覆盖 §0–§18 每节） |
| 术语 ≥80 | 155 条 | 用户要求 ≥140 |
| 底本 48 页，成品页数相符（±5） | 46 页 | 中文更紧凑；页锚保证对位，页数差 2 在容差内 |

## 三、自检结果（可复跑）

```bash
cd C:/Users/admin/Desktop/数译发布/gitee_shuyi
python tools/card_spec_check.py --set dg02 --strict
python datasets/dg02/tools/check_quotes.py --pdf-text "08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/工程文件/work/底本_full.txt"
python datasets/dg02/tools/gen_index.py --check
python "08_source_code/SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/工程文件/lint.py"
```

| 命令 | 结果 |
| --- | --- |
| `card_spec_check --strict` | `cards=62 hard_cards=0 warn_cards=0 strict=True` |
| `check_quotes.py` | `checked 62 sources, failures=0` |
| `gen_index.py --check` | `index.jsonl OK：62 张卡` |
| `lint.py` | `lint: 0 issues, 48 ysrc anchors, 0 missing pages` |

## 四、遗留问题

1. **图片核对**：底本只有 4 幅交换图，已用 `tikzcd` 重画；图内箭头标签（如「自然映射」「id」）按原文补排，但没有逐像素比对底本排版位置。若要求版式逐像素一致，需要再对照 p19、p30、p31、p33 四页微调。
2. **Underfull**：日志剩 3 条 Underfull \hbox（长行断行），不影响版面与验收，未强行调整。
3. **原注 0 条**：底本确实没有脚注（文字层 + 字号双重核对），不是漏译；`\yz` 宏保留备用。
4. **资料卡人工核验**：`status: dev`，AI 自检全绿但未经人类逐卡复核。
5. **RELEASE_REGISTER.csv** 未改（按任务要求由主控统一登记）；未执行任何 `git add/commit`。

## 五、文件清单（交付相关）

```
deliverable/SY02-94_Higgs丛的Gerbe_译注本.pdf
源码/main.tex, preamble.tex, front/*.tex, chunks/ch-01…ch-20.tex
工程文件/{BRIEF.md, STATUS.md, build.bat, lint.py}
工程文件/reports/{编译报告.md, lint.md}
工程文件/work/{通读笔记.md, 疑点清单.tsv, 术语表.tsv}
datasets/dg02/{README.md, NOTES.md, SCHEMA.md, MAP.md, terms.tsv, index.jsonl, cards/, tools/}
```

底本 PDF、`底本_full.txt`、`work/png/` 属 L4，**不进 deliverable**，仍留在 `工程文件/work/` 供复核。

## 六、Lead 验收修订（2026-12-05）

1. **扉页作者单位删去**：`源码/main.tex:16` 原有一行 `University of Pennsylvania \quad University of Chicago`。底本（arXiv:math/0005132v3）经文本层与尾页双重检索均无作者单位，该行属无源添加，已整行删除；扉页保留题名、英文题名、作者、版本行。
2. **导读两处措辞改为有据表述**：`源码/front/preface.tex`
   - 「1999 年写成，2002 年定稿」→「2000 年 5 月首版，2002 年 4 月 v3 定稿」（依据 arXiv 编号与底本首行 `arXiv:math/0005132v3 [math.AG] 4 Apr 2002`）；
   - 「本文第 §7--§9 与第 §17--§18」→「本文 §7--§9 与 §17--§18」（原写法「第 §」不成词）。
3. **复验**：改后连跑三遍 xelatex，退出码 0/0/0，`^!` 0、`Overfull` 0、`Missing character` 0，仍为 **46 页**；`lint.py` = 0 issues、48 个页锚、0 缺页；成品已覆盖，sha256 前 16 位 `a6eed5ebce53d8c6`，531,318 字节。
