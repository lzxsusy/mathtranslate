# 《导出代数几何》第一卷中译 — 终期报告

- 工程：`C:/Users/admin/Downloads/DAG-数译`
- 成品：`build/vol1.pdf`（477 页，2.0 MB）
- 编译：XeLaTeX（MiKTeX 26.5），3 遍，exit 0

## 1. 完成度

| 项目 | 数量 |
|---|---|
| 章 | 12（ch1–ch9 正文 + ch10–ch12 附录） |
| 单元 | 77 / 77 done |
| 原书页 | 568（卷首 p8–43，正文 p44–559，书末 p560–568） |
| 译文文件 | 99 个 `.tex`，30,552 行，约 93 万字符 |
| 编号段 `\pnum` | 1,357 |
| 定理类环境 | theorem 30、proposition 106、lemma 119、corollary 84、definition 17（另有 remark/example/construction 等） |
| 交换图 | tikzcd 280 幅、tikzpicture 14 幅 |

卷首（Preface、Acknowledgements、Introduction、三篇 Part 导言、Appendix 导言）与书末（参考文献、记号索引、索引）均已完成；索引词条保留英文，条目后页码为原书页码。

## 2. 编译与质量门

- `xelatex` 3 遍：**0 error，0 missing character，0 LaTeX Warning**。
- 仅余 4 处 overfull hbox，均小于 4pt（preamble 2 处、ch07 1 处、ch11 1 处），不影响阅读。
- `tools/term_check.py --strict`：扫描 99 个 `.tex`，**0 处可疑写法**。
- `tools/check_all.py --strict`：86 个正文文件，**0 问题**（编号连续、页范围、禁用命令、占位符、绝对路径均通过）。
- 目录 4 页；PDF 书签已修（∞、QCoh/IndCoh、1-Cat 等不再乱码）；部分页不排页码。
- 术语表于 2026-11-26 按香蕉空间对齐修订 29 条（详见 §5）；表外新词仍写入 `reports/term-proposals-*.md`（17 份）。

## 3. 勘误（errata）

- **165 条**，全部在 `reports/errata-vol1.tsv`（8 列：vol/section/pdf_page/line_hint/type/original/problem/suggestion）。
- 分类汇总见 `reports/errata-summary.md`：笔误 85、数学错误 10、存疑 9、拼写 7、记号笔误 4、重词 4 等。
- 其中 26 条属数学/记号/方向类，已在正文加译者注或登记待复核；原文错误一律照译 + 注，未静默修正。

## 4. 缺口与 nLab 资料卡

- 缺口 **29 条**：`C:/Users/admin/Downloads/无穷范畴参考资料/gaps.tsv`（G-001…G-022、L-001…L-007），含 half-grid、bivariant extension、Gray 张量积的 (∞,2) 构造、Sq_{●,●} 全忠实性、universal adjointable functor 等。
- nLab 卡 **68 张**（其中 67 张 `used_in` 含 vol1，已导出到发布仓库），`tools/nlab_card.py check --strict`：**error 0 / todo 0**；`index` 已生成 `index.jsonl`、`INDEX.md`。
- 每张卡含 definition_zh、key_points、英文 references、our_term、used_in。

## 5. 香蕉空间术语对齐

2026-11-26 按香蕉空间（banana-space/banana 源码，`content/wiki/*/index.md` 的 `terms.en`）完成术语对齐，详见 `reports/term-alignment-applied.md`。

- 术语表修订 29 条：stack→叠、prestack→预叠、proper morphism→紧合态射、operad→算畴、six-functor formalism→六函子理论、Kan extension→Kan 扩张、twisted arrow category→扭箭头范畴、Čech nerve→Čech 脉、ind-completion→归纳完备化、abelian variety→Abel 簇；open/closed embedding 统一为开/闭浸入。
- 正文替换 12 类共约 716 处（预栈 172、栈 344、真态射 40、Kan 延拓 85、Čech 神经 17、ind-完备化 14、开嵌入 29 等）。
- 保留：李代数、簇、t-结构（理由见 `TERMINOLOGY.md` §9 与对齐报告）。
- 对齐后重编：477 页，0 error / 0 missing / 4 overfull（<4pt）；`term_check` 与 `check_all` 仍为 0。

## 6. 已知局限

1. 4 处 overfull < 4pt，未再强行压缩（避免过度挤压公式）。
2. PDF 书签对少数含 `\mathsf`/上下标的节标题采用纯文本近似（如 `1-Cat(St,cocmpl,cont)`），正文与目录不受影响。
3. 165 条 errata 中 26 条数学/记号类建议人工复核；术语提案 17 份待定夺。
4. 原书 p559 为空白页，ch12 正文止于 p558；p560 起为参考文献。
5. 索引页码为原书页码，不是译本页码（按“不译索引词条”的要求处理）。

## 7. 下一轮建议

1. 人工复核数学最密的第 2、4、7、10、12 章，优先处理 26 条数学/记号类 errata。
2. 逐条裁决定 `reports/term-proposals-*.md`，把确认的新词补入 TERMINOLOGY.md §9。
3. 对 29 条 gaps 补读 nLab/原始文献，能补译的补译，不能补的保留英文并说明。
4. 统一风格润色（长句、术语一致性、公式断行），再跑一遍三遍编译与 term_check。
5. 第二卷（69 单元，467 页）尚未开工，可按同一流水线启动。
