# workflow：本篇的执行流水账

## 0. 入场

- 读 `out/41_ggl41/TASK.md`、`XREF.md`、`BRIEF.md` §9/§10、`cards/SCHEMA.md`；确认本篇 = arXiv 1302.7053v1《Elliptic Springer Theory》，13 页，交付目录 `out/41_ggl41/`，id 前缀 `ggl41/`。
- 确认页码口径：PDF 页 = 印刷页（p002 页眉 2 … p013 页眉 13），`sources.pages` 用 1..13。
- 读工具源码：`tools/lint_cards.py`（id 正则、轨迹、必填字段、quote 长度、包级 notes/errata 检查）、`tools/verify_pages.py`（A 类引文的 norm 匹配）、`tools/term_index.py`（撞名）、`audit_locators.py`（locator 里式号必须在该页出现）。**这一步决定了后面所有格式**：anchor 只能写 `A p.N §x.y`、impact 列空着不写 `-`、related 只能指向本包。

## 1. 通读底本

- 逐页读 `txt/41/p001–p013`，记下节结构（§1 p1–6、§2 p7–8、§3 p9–10、§4 p10–11、§5 p11、References p11–13）与全部编号陈述。
- 发现 txt 的矩阵/交换图是乱码（含控制符）、`p̄` 被抽成 `p`、`G̃` 折行；决定「公式一律回作者 TeX 源码核」。
- 元数据：`XREF.md` 的 arXiv 抓取失败，改用 `web_fetch` 直连 arXiv abs 页与 INSPIRE API（recid 1221792），人工核标题、作者、日期、期刊卷页、页数、参考文献数。
- 下载两份 TeX 源到 `external/`（`paper.tex` 来自 arXiv e-print 1302.7053；`bg02.tex` 来自 arXiv e-print math/9912097），用 Python `gzip` 解开——只为核对原文，不改动 `pdf/`、`txt/`、`tools/`。

## 2. 引文库与勘误

- 从 `txt/41` 抽 candidate 句，写 `external/qcheck.py`：连字展开（ﬁ→fi 等）+ 小写 + 去非字母数字，逐条在 1..13 页里找，输出 `OK pNNN len=.. :: quote` 或 `MISS`。
- 结果：34 条 OK、2 条 MISS（一条 122 字超限、一条页内找不到）；`external/qcheck.txt` 留档，卡片引文只从 OK 行里挑。
- 勘误：p10 的 $\bar p:\overline{\Bun}_B\to\Bun_H$ 与同段首句、§2 的 Eisenstein 图矛盾；回 `paper.tex` 第 1089 行确认是作者笔误，再用 BG02 §1 命题 `reprpince`（$\overline{\Bun}_B\to\Bun_G$ 可表 proper）作第二处独立依据，登记 E1（high）。p9 的 $\check\Lambda_G$ 未定义记为 E2（low，仅存疑）。
- 外部依据另取三处库内旧卡（`satake17/concept/semismall`、`ags/concept/global-nilpotent-cone`、`gaits04/concept/character-sheaf`），其中最后一条用来判「特征层」撞名。

## 3. 卡片

- 规划 12 张：9 概念（消解、小映射、椭圆 Weyl 群、GS 层、椭圆特征层、整体幂零锥、广义 B-结构、Eisenstein、正则半单轨迹）+ 3 推导（$\mu_E$ 小性、$\End\to$ 全忠实、奇异支撑）。
- 卡片 JSON 用 `external/gen_cards.py` 生成：Python 字符串里写单反斜杠 LaTeX，`json.dump(ensure_ascii=False, indent=2)` 自动转义，避免手写 JSON 的反斜杠翻倍错误。
- 首轮 lint：22 个错误。其中跨包 `related`（lint 只认本包 id）改成包内互链、外部接口写进 D 类 `sources.section` 与 `provenance_note`；推导卡 id 的大写 `E` 不合正则，改 `smallness-of-mu-e`；一条 122 字引文换成 72 字的子串。
- 二轮 lint：只剩包级检查（缺 `notes.md`）。

## 4. 文字交付

- `notes.md`：骨架表、主定理表（Theorem 1.6/1.11、Def 1.10、Thm 2.2、Cor 2.4、Lemma 4.2/4.5/4.6）、与 01/02/06/11/16/23/28/36 的八条接口（按 MANIFEST.tsv 的题名映射到数据集工程）、**§4 核对与勘误**（6 行外部来源表 + E1/E2）、§5 不懂（7 条）。
- `terms.tsv` 29 行（英文/中文/首见页/备注），「特征层」撞名在备注里点名旧卡。
- `errata.tsv` 2 行（E1 high、E2 low），影响卡片列只给 E1 填 id，E2 留空。
- `excerpts.md` 3 段（p1 纲领、p8 主定理、p11 证明策略），每段 150–400 汉字并标 `[p.N]`。
- `trace.md` 14 条判断点，其中真弯路 4 条（p̄ 笔误判性、特征层撞名、引文截取错位、跨包 related）。

## 5. 自检

- `PY tools/lint_cards.py out/41_ggl41 --max-pages 13 --strict`：卡数 12（概念 9 / 推导 3），错误 0。
- `PY tools/verify_pages.py out/41_ggl41 --strict`：A 类引文全部命中指定页。
- `PY tools/term_index.py check out/41_ggl41/cards`：撞名 0（「特征层」只做别名、标题不同）。
- `PY audit_locators.py out/41_ggl41 41 13`：0 mismatch（本篇无编号公式，locator 不含括号式号）。
- 状态字段：全部卡片 `status` 由 `draft` 改 `dev` 放在 lint 通过之后。
