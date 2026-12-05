# BRIEF · SY02-101

## 一句话

Geometric Langlands for Irregular Theta Connections and Epipelagic Representations
（2407.20593v3，29 页，Tsao-Hsien Chen（陈子祥）、Lingfei Yi（易凌飞））的中文全译，几何 Langlands 系列「数译」之一。

## 为什么译

这是几何 Langlands 在**不规则**（irregular）奇点一侧的最新进展：一侧是 Hecke 特征层的 de Rham 实现（θ-联络），一侧是 Shtukas 上特殊闭链与范畴迹的计算。译本是给做几何 Langlands、表示论与算术几何的读者做逐行精读用的，**数学一字未改**，只译人话。

## 底本

- `2407.20593v3`，29 页；PDF 存 `source/paper.pdf`，原始 LaTeX 存 `源码/源文/`。
- 译文 35 页（11pt + SimSun，比底本页数多，属正常）。

## 铁律

1. 只写本工程目录，禁止任何 git 操作。
2. 数学零改动：`$...$`、`$$...$$`、`\[...\]`、环境、`\label/\ref/\eqref/\cite`、图环境一律原样；只译标题、环境可选参数与 `\text{}/\mbox{}/\emph{}` 里的人话英文。
3. 每块自查：行数、环境配对、label/ref/cite 序列、数学片段多重集（`python tools_check_chunk.py <id>`）。
4. 中文书面语，人名首现附英文，汉字之间用全角标点。
5. `\zhnote{}` 只能写散文，**不许写数学**（否则破坏多重集校验）。

## 版式

`ctex[fontset=windows]`（SimSun/SimHei/KaiTi）、`\emergencystretch=6em`、`\allowdisplaybreaks[2]`、`\vfuzz=3pt`；中文定理名、`\contentsname/\abstractname/\refname` 等全在 `\AtBeginDocument` 里改；`\uppercasenonmath` 置空必须放在 `\makeatletter … \makeatother` 之内。

## 自检

```bash
cd SY02-101_...
python tools_check_chunk.py all          # 逐块数学/结构/译注校验，须全 PASS
python tools_build_main.py trans         # 生成 源码/main.tex
cd 源码 && export PATH="/c/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64:$PATH"
xelatex main.tex && xelatex main.tex && xelatex main.tex
python ../../04_playbook/tools/translate_kit.py gate .
python ../../04_playbook/tools/translate_kit.py check .
```

验收：0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用。
