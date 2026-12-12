# 交出去：SY02-145《D-模在 Bun_G 上的紧生成》——开新会话，翻译 + 出卡

> 给**新会话主代理**的完整交接。你不需要读上一轮的对话；这份文件 + 仓库里的 playbook 足够开工。
> 一句话：**先把 78 页底本译成中译注本，再把「资料卡」当成真正的交付物做到位。卡是重中之重，翻译只是原料。**

---

## 0. 任务与交付定义

**底本**：V. Drinfeld, D. Gaitsgory, *Compact generation of the category of D-modules on the stack of G-bundles on a curve*, arXiv:1112.2402v8（2015-05-01），**78 页**。

**交付物（按重要性排序）**：

1. **`datasets/sy0145/` 结构化卡集**（重中之重）：≥ 25 张，`concept` ≥ 20、`derivation` ≥ 3、`correction` ≥ 2；`card_spec_check --set sy0145 --strict` hard=0。
2. **资料卡五件套**：`资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md`。
3. **中译注本 PDF**：`成品/SY02-145_D模在Bun_G上的紧生成_中译注本.pdf`，0 error / 0 Overfull / 0 Missing character / 0 未定义引用。
4. 台账与交接：`RELEASE_REGISTER.csv` 一行、`03_translations_meta/SY02-145/投稿信息.md`、10 行 HANDOFF、git commit + push + tag。

> 门禁一句话：**翻译可以有人复核；卡必须每条都能回到原文页与逐字引文，回到不了就不算完成。**

---

## 1. 已经替你预置好的东西

工程根（已建好目录，不要另起编号）：

```
08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）/
  工程文件/work/source/DG.tex        # arXiv v8 原始 TeX（7,285 行，单文件）
  工程文件/work/pages/p001–p078.txt  # 投喂 PDF 的逐页文本（页号=印刷页，偏移 0）
  工程文件/work/{contracts,reports,源文}
  源码/chunks/  成品/  资料卡/  tools/
```

- 源包来源：`https://arxiv.org/e-print/1112.2402`（gzip 单文件，解压即 `DG.tex`）。
- 投喂 PDF：`Drinfeld-Gaitsgory_Compact_generation_Dmod_BunG.pdf`（78 页）。
- 注意：`work/pages/` 被 `.gitignore` 排除（底本页文本不入库）。若你拿到的是干净 clone，按下面重建：
  ```bash
  for i in $(seq 1 78); do pdftotext -f $i -l $i -layout "<投喂PDF>" - > 工程文件/work/pages/p$(printf %03d $i).txt; done
  ```
- **编号避让**：`SY02-134`–`143` 已被姊妹仓（gitee）的 Witten/Lafforgue 队列占用，`144` 是刚做完的 Raskin；本工程取 **`145`**。

---

## 2. 必读（按序，别跳）

| # | 文件 | 为什么读 |
|---|---|---|
| 1 | `04_playbook/48_流水线三段式_施工装配验收_v1.md` | S1 分块施工 / S2 装配 / S3 验收的规矩 |
| 2 | `04_playbook/50_通读代理_读书笔记与结构图_v1.md` | 通读产出三件套（笔记/结构图/译手须知）的格式 |
| 3 | `04_playbook/01_数学文献翻译纪律.md` | 五条公理、十三条铁律、术语与来源纪律 |
| 4 | `04_playbook/23_资料卡制作规范_v1.md` | **卡的唯一标准**（字段、出处、反模式、lint） |
| 5 | `08_source_code/SY02-144_W代数与Whittaker范畴（Raskin）/` | 刚跑通的同款样板：`tools/` 可整目录抄，`工程文件/work/` 是成品格式 |

---

## 3. 底本结构（先记住这三件事）

1. **单文件**：`DG.tex` 7,285 行；`\begin{document}` 在 569 行；正文 = `\section*{Introduction}`（594）+ 12 个 `\section` + `\appendix`（6276）后的 3 个 `\section`。
2. **定理编号绑在 `\sssec` 上**：`\newtheorem{thm}[subsubsection]{Theorem}`，全文 233 个 `\sssec`。编号形如 `0.1.2`、`9.1.2`。**删/并/增一个 `\sssec`，后面全错位**——只译标题文字，命令一个不动。
3. **`\ssec`=subsection（78 个）、`\sssec`=subsubsection（233 个）**，别当成普通命令删掉。

节级地图（行号）：

| 行 | 内容 |
|---:|---|
| 594 | Introduction（含主定理 Theorem 0.1.2） |
| 1136 | §1 DG categories |
| 1854 | §2 D-modules on algebraic stacks（预备） |
| 2298 | §3 Truncativeness / co-truncativeness |
| 3182 | §4 Truncatable stacks |
| 3757 | §5 Contractive substacks |
| 4093 | §6 The case of $SL_2$ |
| 4207 | §7 Recollections from reduction theory |
| 4761 | §8 Complements：$P$-admissible sets |
| 5103 | §9 Proof of the main theorem |
| 5430 | §10 The estimates |
| 5800 | §11 Constructing the contraction |
| 6148 | §12 Counterexamples |
| 6276 | 附录 A Preordered sets as topological spaces |
| 6319 | 附录 B Langlands retraction 与 HN 分层加粗 |
| 6542 | 附录 C A stacky contraction principle |

---

## 4. 流水线（七步；每步都有验收，不过不许进下一步）

### S0 通读（1 个会话，Lead 亲自或派 1 个 max 读者）

- 读法：78 页属「40–150 页」档——全文速读 1 遍，译每块前该块再细读。
- 产出（缺一不许开译）：
  - `工程文件/work/通读笔记.md`：主旨（问题/方法/结论三句话）、节级论证地图、体裁清单（原创 vs 引用）、阅读顺序；
  - `工程文件/work/读书笔记.md`：给读者的**导读**（五部分论证地图、定理依赖图、三档读法、十处易错）；
  - `工程文件/work/结构图.tsv`：`id / 类型 / 编号 / 页 / 依赖 / 一句话`，**每个定理/命题/引理/定义都要有节点**，页取 `pages/pNNN.txt` 的印刷页；
  - `工程文件/work/疑点清单.tsv`：列 `位置/原文表述/类型/初步猜测/查证动作/结论/依据/状态`，`未解` 必须清零。
- 工具：抄 `SY02-144/tools/build_struct.py`（从页文本抽编号+页），改 `PAGES` 范围即可。

### S0.5 术语冻结（同会话或 1 个小会话）

- `工程文件/work/glossary.tsv`（≥80 条，三列：英文 / 中文 / 依据与备注）+ `definitions.tsv`（≥15 条：概念/记号/定义/首次出现/说明）。
- 本底本高频术语起点：DG category、D-module、stack、co-truncative / truncatable / contractive、quasi-compact、cohomologically smooth、universally closed、reduction theory、Harder–Narasimhan–Shatz stratification、Langlands retraction、$P$-admissible、ind-scheme、compact generation。
- 纪律：库里已有译法优先（`01_corpus_zh/数语规范/TERMS.tsv`）；没有稳定中译就保留英文并登记。

### S1 分块施工（14 块，1 块 1 子代理）

建议分块（在 `\sssec` 边界微调，别切在证明中间）：

| 块 | 行范围 | 块 | 行范围 |
|---|---|---|---|
| c01 | 569–1049 | c08 | 3913–4404 |
| c02 | 1050–1528 | c09 | 4405–4884 |
| c03 | 1529–2017 | c10 | 4885–5370 |
| c04 | 2018–2492 | c11 | 5371–5831 |
| c05 | 2493–2984 | c12 | 5832–6318 |
| c06 | 2985–3443 | c13 | 6319–6828 |
| c07 | 3444–3912 | c14 | 6829–7286 |

每块三件套：
1. `工程文件/work/源文/cNN.tex`（按行切出，带 `% 块 cNN | 行 a–b` 头）；
2. `工程文件/work/contracts/cNN.md`（译前契约：块范围/一句话主题/断言清单/关键定义/记号/依赖/明确不做/下游接口/`状态: 已审`）；
3. 子代理产出 `源码/chunks/cNN.tex` + `work/reports/cNN.md` 5 行。

**子代理纪律**（照 144 的实做）：
- 只给它：契约卡 + 本块源文 + `glossary.tsv` + `译手须知.md` 对应节 + 样板块路径；
- 只许写自己那一块；**不许改** main.tex / refs / 别人的 chunk / 契约；
- 只译散文；数学、`\label/\ref/\eqref/\cite`、环境名、`\[...\]`、`xy` 图原样保留；
- 译注用 `\zhnote{...}`，必须带 `[来源：…]` 或 `[译者按（无外部依据）：…]`，每块 1–3 条；
- 交付前必须 `bash tools/check_chunk.sh cNN` → `exit=0 / latex_errors=0`；
- 思考强度按难度给：引言/主定理/附录技术块用 `max`，其余 `high`。

先由 Lead 亲译 c01 作样板（文风、译注体例、公式间距），其余照抄。

### S2 装配（脚本，0 token）

1. `源码/main.tex`：把 `DG.tex` 前 568 行（导言区）原样保留 + 数译注入块，正文改为 `\input{chunks/c01}` … `\input{chunks/c14}`。
2. 注入块必须包含（**这是本底本实测的坑，逐条照做**）：

```latex
\usepackage{xcolor}
\usepackage[UTF8,fontset=windows,scheme=chinese,linespread=1.0]{ctex}
\tolerance=5000
\raggedbottom
% amsart 的 abstract + ctex 会报 \textfont 6 is undefined（数学里的括号）
% 必须换掉 amsart 的 abstract 环境：
\renewenvironment{abstract}{%
  \par\medskip\begin{center}\bfseries 摘要\end{center}
  \begin{quote}
}{\end{quote}\medskip}
\makeatletter
\AtBeginDocument{%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\refname}{参考文献}%
  \renewcommand{\appendixname}{附录}%
  \renewcommand{\proofname}{证明}%   % babel 会在 \begin{document} 覆盖，必须放这里
}
\makeatother
\hypersetup{hidelinks}   % 若用 hyperref
```

3. 定理环境名汉化：把导言区 `\newtheorem{...}{Theorem}` 等逐个改成 `{定理}`/`{命题}`/`{引理}`/`{推论}`/`{定义}`/`{注}`/`{例}`/`{猜想}`/`{公理}`（**只改显示名，不动计数器**）。
4. `tools/build.sh`：三遍 xelatex → `verify_all.py` → 归档 `成品/`。
5. `tools/verify_all.py`：统计 `^!`、Overfull、Missing character、未定义引用，并逐块比对源/译 `\begin{...}` 环境数（必须相等；`gathered/multline` 等纯排版换行可白名单）。

### S3 校对（独立读者，8 组）

- 按块分 8 组（c01–02 / c03–04 / c05–06 / c07 / c08–09 / c10–11 / c12–13 / c14），每组一个独立读者，**只读不改**。
- 每个读者交 `work/reports/校对_rN.tsv`：`file / line / old / new / type / why`；`old` 必须在译文里**恰好命中一次**、≥12 字符、原样复制。
- Lead 裁定（否决纯风格、改写不准确的建议），然后 `python tools/apply_errata.py --apply`（会先备份到 `work/backup_chunks_校对/`）。
- 重跑 S2，确保仍是 0/0/0/0。
- 校对的六类：漏译 / 误译 / 术语 / 数学 / 语病 / 译注（无来源或自相矛盾）。

### S4 资料卡（**重中之重**）

#### 4.1 五件套（`资料卡/`）

| 文件 | 内容 | 生成方式 |
|---|---|---|
| `00-速览.md` | 一句话 + 三句话主旨 + 结构表 + 五件套导航 + 三档读法 | 手写（Lead） |
| `01-概念.tsv` | 概念 / 中文 / 底本页 / 首次出现 / 说明（≥25 行） | 手写，逐条对页 |
| `02-命题.tsv` | 编号 / 类型 / 底本页 / 陈述要点（中文）/ 证明状态 / label | 抄 `make_5sets.py`：从结构图 + 译稿按 `\label` 抽中文陈述 |
| `03-条款索引.md` | 按节列出全部编号条目（编号/类型/页/要点） | 同上脚本生成 |
| `04-术语文献勘误.md` | 术语冻结点 + 文献表 + 底本笔误（照录加注原则） | 手写 + 脚本 |

#### 4.2 结构化卡（`datasets/sy0145/`）

抄 `SY02-144` 的整套骨架，只改路径与内容：

```
datasets/sy0145/
  README.md  SCHEMA.md  MAP.md
  cards/concepts/*.json  cards/derivations/*.json  cards/corrections/*.json
  tools/make_cards.py    # 唯一真源：数据在这里，JSON 由它生成，手改会被覆盖
  tools/gen_index.py     # 生成 index.jsonl / verification.jsonl
  tools/make_map.py      # 生成 MAP.md
  index.jsonl  verification.jsonl
```

卡片硬要求（`04_playbook/23` + `card_spec_check --strict`）：
- `id = sy0145/<type>/<slug>`，与路径一致；`type ∈ {concept, derivation, correction}`；
- `sources[]` 至少 1 条：`book / section / pages`（印刷页整数数组）/ `quote`（**英文逐字，不许转述**）/ `anchor`（`源码/chunks/cNN.tex:Lx-Ly`，用 `\label` 定位）；
- `concept`：`definition{text,notation}`、`key_points ≥3`、`pitfalls ≥1`、`related ≥1`（存在的卡 id）、`formulas`；
- `derivation`：`goal/setup/steps(≥2，每步 why)/result/gaps`；
- `correction`：`location/original/corrected/why/note`，`original` 与 `corrected` 都要能 grep 到底本或译文；
- `rights: rewritten`；`status: dev`（未做第二轮人工复核）或 `reviewed`（已逐条对过 E1）；
- `verification`：`{status,checked_on,checks[{entry,url,asserts,verdict}]}`，只是线索，不是证据。

**卡的选题（从主定理链挑，别撒胡椒面）**：
1. 主定理 0.1.2（D-mod(Bun_G) 紧生成）与它的证明策略（`j_!` 在 co-truncative 开子叠上有定义 → 写出成并 → 紧对象）；
2. co-truncative / truncatable / contractive 三个递进概念（各一张，含反例 $SL_2$）；
3. reduction theory 的两条支柱（HN 分层、Langlands retraction）；
4. $P$-admissible 集与估计（§8/§10）；
5. 附录 A/B/C 各 1–2 张（预序集拓扑化、Langlands retraction 的加粗、stacky contraction principle）；
6. 推导卡：主定理证明的三段（写成并 / 每块紧 / 并的紧性）、$SL_2$ 反例的计算、附录 C 的 contraction 构造；
7. 勘误卡：源文里明显的 typo / 记号不一致（**照录 + 注**，不改正文）。

#### 4.3 卡的验收

```bash
python tools/card_spec_check.py --set sy0145 --strict     # hard=0
python datasets/sy0145/tools/gen_index.py --check
python datasets/sy0145/tools/make_map.py --check
```
另做一次**人眼抽检**：随机 5 张卡，按 `sources[].pages` 翻到底本 PDF 对应页，核对 `quote` 逐字存在。

### S5 登记、提交、上传

1. `RELEASE_REGISTER.csv` 追加一行（16 列，照 SY02-144 那行）。
2. `03_translations_meta/SY02-145/投稿信息.md`（底本/成品/结构/卡/权利/复现命令）。
3. `git add` 只加本工程 + `datasets/sy0145` + 台账；**不要**把工作区里别人的改动一起提交。
4. commit message 写清：页数、0/0/0/0、卡数、术语/疑点数。
5. 推送（origin 已配好 SSH）：

```bash
export GIT_SSH_COMMAND="ssh -i $HOME/.ssh/id_ed25519_shuyi -o StrictHostKeyChecking=no -o BatchMode=yes"
git push origin main
git tag -a sy02-145-v1.0 -m "SY02-145 中译注本 v1.0（N 页；卡 M 张）" && git push origin refs/tags/sy02-145-v1.0
```

---

## 5. 技术坑清单（144 + 本底本实测，逐条照做）

| 坑 | 现象 | 处理 |
|---|---|---|
| `fontset=fandol` | 本机 PDF 里**中文全空白**（poppler 报 Adobe-GB1） | 用 `fontset=windows`；**验收必须把 PDF 渲染成图看** |
| amsart abstract + ctex | `! \textfont 6 is undefined (character ()` | 换掉 `abstract` 环境（见 S2 注入块） |
| `\proofname` | 成品里仍排「Proof.」 | 放进 `AtBeginDocument`（babel 会覆盖） |
| `\normalsize` 在 `\author{}` | `\@xsetfontsize` 的 `\def` 错误 | 作者行不写字号命令 |
| `\dot` 被 ctex 重置 | `\mathaccentV` 报错 | 若底本把 `\dot` 重定义（如 144），在 `AtBeginDocument` 里再定义一次 |
| `accents` 包 | `^{\dot}` 之类直接报错 | 不加载；`\o`/`\ol` 用 `\overset/\overline` |
| 定理编号 | 删/并 `\sssec` 会全错位 | 只改标题文字，命令一个不动；编号差异用 `main.aux` 的 `\newlabel` 核对 |
| 空 `\sssec{}` | 4 处 `lmsans` 缺字（`^^V`） | 可在空标题里加 `\mbox{}` 或忽略（不影响数学） |
| 页面文本层 | 公式上下标会被压平 | `quote` 只取纯文字句段；公式从 `DG.tex` 抄 |
| 远端仓库 | main 历史上带过未解冲突标记 | 合并前 `git grep -l '^<<<<<<<'`；有就先用 `tools/resolve_markers.py` 清 |

---

## 6. 预算与排期（经验值）

| 阶段 | 会话数 | 墙钟 | 说明 |
|---|---|---|---|
| S0 通读 + 术语 | 1–2 | 1–2 h | 78 页，可一遍读完 |
| S1 施工 | 14（并行 ≤6） | 2–3 h | 每块 ~480 行源文 |
| S2 装配 | 0（脚本） | 10 min | 三遍 xelatex |
| S3 校对 | 8（并行） | 1–2 h | 只读不改，产出 TSV |
| S4 资料卡 | 2–3 | 2–3 h | **卡是大头，别赶** |
| S5 登记上传 | 1 | 20 min | |
| **合计** | | **1–2 天** | 成本按 144 实测约 ¥2–4 量级 |

---

## 7. 验收清单（逐项打勾才算完成）

**翻译**
- [ ] 14 块全交，`源码/chunks/cNN.tex` 无残留英文散文（专名/文献条目除外）
- [ ] `verify_all.py`：0 error / 0 Overfull / 0 Missing character / 0 未定义引用
- [ ] 源/译环境数逐块相等；`\label` 集合未变；编号奇偶核对无漂移
- [ ] `term_check.py` 禁用译法 0 命中；`\zhnote` 100% 带来源标记

**卡（重点）**
- [ ] 五件套齐全，`01/02/03` 每条都有底本页
- [ ] `datasets/sy0145` ≥25 卡（concept ≥20 / derivation ≥3 / correction ≥2）
- [ ] `card_spec_check --set sy0145 --strict` hard=0
- [ ] 随机 5 张卡人工回查：`quote` 在底本页逐字存在，`anchor` 指向译稿真实行
- [ ] `MAP.md` 页序与章节推进一致（无倒序）

**台账**
- [ ] `RELEASE_REGISTER.csv` 一行；`03_translations_meta/SY02-145/投稿信息.md`
- [ ] commit + push + tag；HANDOFF 10 行

---

## 8. 开工第一条命令

```bash
cd "D:/C-Offload/Users/admin/Downloads/_audit/mathtranslate/08_source_code/SY02-145_D模在Bun_G上的紧生成（Drinfeld–Gaitsgory）"
wc -l 工程文件/work/source/DG.tex && ls 工程文件/work/pages | wc -l
sed -n '569,600p' 工程文件/work/source/DG.tex     # 看文档头
```

然后：先出《通读笔记》+《结构图》+《疑点清单》，再谈翻译；**卡从第一天就按最终格式攒，不要等译完再补**。

---

## 9. 回报格式（每个里程碑一次，≤150 字）

```
[M1 通读] 主旨/地图/体裁已落盘；疑点 N 条（未解 0）；术语 M 条冻结
[M2 施工] cNN–cMM 完成；check_chunk 全 0；环境数对齐
[M3 装配] PDF N 页；0/0/0/0
[M4 校对] 采纳 X/Y 条；重编译 0/0/0/0
[M5 卡] 五件套齐；sy0145 N 张（概念/推导/勘误）；lint hard=0
[M6 交付] commit <sha> / tag / push 结果
```
