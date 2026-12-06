# SY02-55 工程说明（BRIEF）

## 一、底本与规模

- Dennis Gaitsgory, *Outline of the proof of the geometric Langlands conjecture for GL(2)*,
  Astérisque **370** (2015), 1–112；arXiv:1302.2506v3。
- 共 **96 页**（PDF 页序与印刷页码一致），12 个顶层节：引言（不编号）+ 第 1–11 节 + 参考文献。
- 原文用 LaTeX 排版，条目环境（定理/引理/命题/…）共享 `subsubsection` 计数器，
  因此编号是三级号（如「引理 3.1.4」「拟定理 7.2.3」）；译文完全照此复现。

## 二、交付物

1. `源码/main.tex`（组稿文件）+ `源码/chunks/s01.tex … s12.tex`（每节译稿）+ `chunks/refs.tex`（参考文献）。
2. `工程文件/reports/s01.md … s12.md`：每节的翻译说明（术语选择、存疑、译注清单）。
3. `工程文件/deliverable/SY02-55_几何Langlands猜想GL2证明纲要_中译注本_v1.0.pdf`。
4. 资料卡（另一组人做，见 `资料卡/`）。

## 三、文件分工

| 文件 | 内容 |
| --- | --- |
| `源码/preamble.tex` | 版式、条目环境、`\srcpage` 页锚、`\yizhu` 译注；**不要改** |
| `源码/macros.tex` | 从底本 preamble 自动抽取的 400 个数学宏；**不要改** |
| `源码/chunks/sNN.tex` | 第 N 节译稿（已含英文原文骨架与 `\srcpage` 页锚，译者逐段改写成中文） |
| `工程文件/work/src/sNN.tex` | 译者拿到的英文骨架（只读参考，**不要改**） |
| `工程文件/work/pages/pNNN.png` | 底本页面图（核对用） |
| `工程文件/work/pdfpage/pNNN.txt` | 底本页面文本（核对用） |
| `工程文件/work/glossary.tsv` | 术语表（冻结，必须逐条采用） |
| `工程文件/work/条目总表.tsv` | 98 个编号条目的清单（类型/编号/页码/源行号） |
| `工程文件/work/sections.json` | 各节页范围、条目序列（体检脚本的数据源） |

## 四、硬性要求（体检脚本会查）

1. **12 节全译，不节译、不删段**。原文每一句话都要有中译；图表/公式原样保留。
2. **公式零改动**：`$...$`、`\[...\]`、`equation` 等环境内的一切照抄（含宏、空格、下标）。
3. **结构零增删**：`\section*`、`\ssec`、`\sssec`、`\begin{条目环境}` 的数量与顺序必须与英文骨架完全一致；
   条目环境里**不许**手写编号（编号由计数器生成）。
4. **页锚 `\srcpage{N}` 原样保留**：位置不动、数量不增不减（每节覆盖其全部页码）。
5. **禁用** `\ref \eqref \label \cite \pageref \autoref \nocite \bibliography`：
   骨架里已把交叉引用替换成文字编号（如「定理 3.1.4」「第 2.7.2 节」「[AG, 第 2 节]」），照抄即可。
6. **一句 ≤ 70 汉字**；长句按语义切分，不许为了凑短句而改变逻辑。
7. 中拉之间加半角空格（`几何 Langlands 猜想`、`Hecke 特征层`、`DG 概式`）。
8. 标点用全角（，。；：、？！“”‘’（）），数学式内用西文标点。
9. 术语按 `glossary.tsv`；首次出现的专名保留原文并给中文，如「Whittaker 模型」。
10. `\yizhu{...}` 只许三类：`术语背景：`、`原文省略：`、`原文笔误：`；不确定的写 `\yizhu{存疑：…}`。
11. 编译 0 error：`python 工程文件/tools/compile_section.py sNN`（在工程根运行）。
12. 体检全绿：`python 工程文件/tools/check_sections.py sNN`。

## 五、语言风格

- 学术书面语，不用口语；「我们」照原文的 "we" 保留。
- 原文第二人称/祈使（"let us"、"we shall"）译「让我们」「我们将」。
- 原文的 `\medskip`、`\noindent(1)`、`\smallskip` 等排版命令原样保留。
- 不添加原文没有的解释性内容；解释只能进译注（脚注）。
- 原文的笔误/明显口误（如重复词、缺字）照译并在译注里说明「原文笔误」。

## 六、验收闸门（总执行跑）

```
python make_stats.py --check
python tools/check_numbers.py
python tools/build_norm.py --check
python 工程文件/tools/check_sections.py
python 工程文件/tools/check_terms.py
python tools/card_spec_check.py --set sy0255 --strict
python datasets/sy0255/tools/gen_index.py --check
xelatex 三遍 0 error
```
