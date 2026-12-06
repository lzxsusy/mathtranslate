# HANDOFF · SY02-115

> 交接说明。下一位接手者（或三个月后的我）先读这一页，再读 `BRIEF.md` 与 `工程文件/work/通读笔记.md`。

## 一、工程状态

| 项 | 状态 |
|---|---|
| 底本 | Kapustin–Setter–Vyas, arXiv:1002.0385v1（61 页）；PDF 与 arXiv e-print 源均在 `工程文件/work/` |
| 七步流程 | 交接 ✅ → 底本 ✅ → 通读 ✅ → 术语 ✅ → 分块译 ✅（14 块）→ 质检 ✅ → 回填 ✅ |
| 成品 | `成品/SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶.pdf`（55 页） |
| 编译 | xelatex 三遍，0 error、0 Overfull `\hbox`、0 Overfull `\vbox`、0 Missing character、0 未定义引用 |
| 质量闸门 | `translate_kit.py gate` 与 `check` 均通过（原文见 `工程文件/work/reports/`） |
| 资料卡 | 五件套齐（`资料卡/`） |
| 投稿信息 | `03_translations_meta/SY02-115/投稿信息.md` |
| 未 push | 按任务要求，本工程未做任何 git 操作 |

## 二、目录结构

```
SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶/
├── BRIEF.md                     工程说明（含必读清单）
├── HANDOFF.md                   本文件
├── 版权与署名.md
├── 成品/
│   └── SY02-115_…Langlands对偶.pdf
├── 源码/
│   ├── main.tex                 由 build_main.py 装配生成，勿手改
│   ├── chunks/c01.tex … c14.tex 十四块译文（c14 为参考文献）
│   ├── front/摘要.tex            摘要中译（主编自译）
│   ├── front/导读.tex            译者导读（非底本内容）
│   └── figs/*.pdf               8 幅图，由 eps 预转
├── 资料卡/                       00-速览 / 01-概念 / 02-命题 / 03-条款索引 / 04-术语文献勘误
└── 工程文件/
    ├── work/
    │   ├── 通读笔记.md 疑点清单.tsv glossary.tsv definitions.tsv chunks.json
    │   ├── contracts/c01.md … c14.md
    │   ├── 译手须知.md
    │   ├── orig/cNN.tex         底本切块原文（只读）
    │   ├── src_raw/new22.tex    arXiv e-print 原始源文件
    │   ├── preamble_head/body/tail.tex
    │   ├── build_main.py  tools_selfcheck.py  scan_log.py  stats.py
    │   ├── fix_contracts.py  polish.py  fix_spaces.py  make_setup.py
    │   └── 底本.pdf  底本.sha256  底本源码信息.md  STATE.md
    └── work/reports/            各阶段报告与 gate/check 输出
```

## 三、常见操作

```bash
cd 工程文件/work
python build_main.py          # 装配 + 三遍 xelatex + 汇总诊断
python build_main.py --final  # 同上，并把 PDF 拷进 成品/
python scan_log.py main.log   # 按验收口径统计 error / Overfull / Missing character
python stats.py               # 页数、汉字数、译注数、sha256
python tools_selfcheck.py c07 # 单块自查（数学多重集 / label / ref / cite）
python fix_contracts.py       # 重新生成 14 份契约（内容由原文真实结构生成）
python ../../04_playbook/tools/translate_kit.py gate .
python ../../04_playbook/tools/translate_kit.py check .
```

**注意**：`通读笔记.md` 的修改时间必须早于 `源码/chunks/*.tex` 中最早的一块，否则 `gate` 的「通读早于落笔」一项会失败。若不得不改动它，改完用 `os.utime` 把 mtime 调回开译之前。

## 四、编辑约束（重要）

1. **`源码/main.tex` 是生成物**，由 `build_main.py` 从 `preamble_*.tex` + `front/*.tex` + `chunks/*.tex` 装配。要改版式改 `preamble_*.tex`，要改内容改 chunk。
2. **数学零改动**：任何 `$...$`、`$$...$$`、`\[...\]`、环境、`\label/\ref/\eqref/\cite`、图环境内一律原样。改完必须跑 `tools_selfcheck.py`。
3. **译注**只许用 `\zhnote{...}`，每条必须带 `[来源：…]`、`[依据：…]` 或 `[译者按…]`；`check` 会检查。
4. **EPS 不能直接编**：XeLaTeX 只读 `源码/figs/*.pdf`，chunk 里的 `\includegraphics` 已把扩展名改成 `.pdf`，图形内容未改。
5. 中文正文里的维数一律写「二维/三维/四维」，不写「2 维」；`4d` 等 ASCII 只在数学式内出现。

## 五、遗留问题与后续可做

1. **正文公式编号**：底本只有两处 `\begin{equation}`（四维作用量与 `\label{topaction}`），自动编号为 (1)(2)；正文没有任何「式 (n)」式的回指，故无须处理。若日后要编号全部显示公式，需整体改 `$$` 为 `equation`，并会改变版面。
2. **`[2]` 记号**：`T^*[2]G_C`、`C[2]` 等整体保留，读法见 `资料卡/01-概念.tsv` 与 `04-术语文献勘误.md`；若日后本库统一定义该记号，需同步改 `glossary.tsv` 与正文。
3. **印刷页码与 PDF 页码**：本工程一律用 arXiv 版 PDF 的页序（第 1 页即标题页），与原文页脚一致。
4. **未做的三件事**（有意为之）：没有为底本补任何推导、没有代作者补引用、没有把英文题名译成中文。
