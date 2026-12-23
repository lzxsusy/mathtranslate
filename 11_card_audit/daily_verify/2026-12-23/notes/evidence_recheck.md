# 2026-12-23 证据复核记录

本文件记录 lead 在合并子代理初核后，对 `records.jsonl` 所做的人工复核与机器复核。`datasets/**` 未改动。

## 1. 仓库校验器

在仓库根运行：

```powershell
python 11_card_audit/daily_verify/tools/check_daily.py --file 11_card_audit/daily_verify/2026-12-23/records.jsonl --sample 11_card_audit/daily_verify/2026-12-23/sample.json --append-ledger
```

结果：`checked 20 row(s): 0 error(s), 0 warning(s)`，`ledger appended: 20 row(s)`。

## 2. `card_says` 逐字 raw-substring 复核

对最终 49 条 issue，读取卡文件原始文本，并逐条验证：

```python
import json, re
norm = lambda s: re.sub(r"\s+", "", s or "")
for line in open("11_card_audit/daily_verify/2026-12-23/records.jsonl", encoding="utf-8"):
    rec = json.loads(line)
    raw = open(rec["path"], encoding="utf-8").read()
    for iss in rec["issues"]:
        assert norm(iss["card_says"]) in norm(raw), (rec["id"], iss["field"])
```

实测：49/49 命中。注意 `sy02-31` 的数学字段原始 JSON 含四重反斜杠；其 `card_says` 按 raw JSON 原样保留，未擅自改成解析后的字形。

## 3. 一手证据 `evidence[].quote` 复核

原始 PDF 一律 `pdftotext` 取文本层（大部分用 `-layout`，VL18 用 `-raw`）；原始 TeX 来自作者 arXiv e-print。先仅做空白归一（并统一提取时的 Unicode 复合形式），再查所选原文/页文本的子串：

```python
import json, re, unicodedata
norm = lambda s: re.sub(r"\s+", "", unicodedata.normalize("NFC", s or ""))
# for each evidence: assert norm(quote) in norm(declared primary extraction)
```

最终 49 条 issue 的所有证据引文均命中。主要一手文件及核对位置：

- `glc3`：`08_source_code/SY02-77_几何Langlands猜想III_抛物诱导相容性/源码/original.tex` L10936、L10942、L10983–10984；另下载 arXiv:2409.07051v1 实 PDF 核对 p.121–122 页脚。
- `vl18`：`datasets/vl18/source/VL_ICM2018_beamer.pdf` p.17–18（原始英文 beamer；`pdftotext -raw -f 17 -l 18`）。
- `sy0156`：arXiv:2003.08909v3 e-print `QuiverYangianV3-minimal.tex` L3082–3089、L3121、L3396、L4541–4542、L6371；原 PDF 物理 p.72/131 核对页脚 –69–/–128–。中文成品只用来核 `pages` 页脚口径并对照锚行。
- `gtgl15`：arXiv:1506.04293v3 e-print `glalareal.tex` L3107–3116（另核全篇 §3.4、p.70 脚注 24、p.22–25）；原件 PDF 实测物理=印刷+2。两张 gtgl15 卡中所有引文均以印刷页脚确认真实位置。
- `sy0255`：arXiv:1302.2506v3 官方 PDF p.28、37–38 与 e-print `1302.tex` L2527–2529、L3201–3213、L3240–3242。
- `sy02-31`：`datasets/sy02-31/cards/concepts/cohomology-shtuka-moduli.json` 自身 raw JSON（转义缺陷）；作者 arXiv:2008.02998v3 终稿 e-print `Xinwen_Zhu.tex` L3219、L3245–3246、L3256、L3306–3312、L3346、L3552–3556，PDF pp.72–79；工程中译 `ch-a2-06.tex` L253/L263 交叉核对（译文也写 Q_l；数学缺陷以英文原文为准）。
- `whittaker`：arXiv:1811.02468v6 官方 PDF p.10、68、75 与 e-print；repo 译稿 `11_appD.tex` L63/L67–86/L78 用于锚点行号缺陷。
- `hit06`：arXiv:math/0611524v1 e-print `main.tex` L77、L100、L125 与原 PDF p.2–4；p.3 只断言 theta polarization 下同构，未给“degree g−1/χ=1”那段错误解释。
- `ngo08`：arXiv:0801.0446v3 原 PDF pp.104–105、111–113、122–125、152–153 与 e-print `LF.tex` L5502–5510、L5532–5535、L5856–5858、L5882–5899；本地 `工程文件/work/pages/p111.txt` 等是同一原 PDF 的按页抽取。
- `ggl45`：arXiv:1004.5323v2 官方 PDF pp.29–30、32–33、35；`pdftotext -layout` 文本（上下标文本层压平，只做空白归一后命中）。
- `pathintegral`：李思作者主页的 `Quantum_Mechanics_and_Geometry.pdf`（preliminary draft, Dec 2025）物理 pp.86–88（页脚 85–87），一阶近似原文“Keeping the first order in δt, we have approximately”；收敛性判断是首阶 Trotter 误差的标准一步推导，标 confidence medium。
- `be19`：工程中译 `源码/chapters/ch07_04.tex` L187–191、`ch07_01.tex` L50/L118 为译文内证；另下载官方 Berkeley 作者讲座笔记（Zhiluo Luo；Tony Feng 记录）`https://math.berkeley.edu/~fengt/Braverman-Kazhdan_Luo.pdf`，§3.3 p.17 原文“convolution against a stable distribution Φρ,ψ on G”。已出版英文原章不可得，故 card 级置信度 medium。

## 4. lead 的裁定调整

- `sy02-31` 初核列出的 `sources[0].pages` 可能后移一页属定位线索：AMS 原书 PDF 未直取，不计入 49 条确认 issue；只在 `notes`/`unverifiable_aspects` 留痕。其余 9 条确认保留。
- `pathintegral` 的 `pitfalls[1]` 非原文逐字矛盾，而是首阶近似/Trotter 收敛的数学反例；保留为 issue，整卡置信度降为 medium，并在 problem 明确说明推导。
- `be19` 初核仅引工程译文；lead 另找到并核对作者讲座笔记的同义原文，作为支持性一手 exposition 加入 evidence[0]。因出版英文原章不可读，不把该条升为 high。
- `sy0156` 的“flat CP = flat Spin^c”是 Witten 对不同描述的关系；印刷 p.56 脚注明确说 F 的正规丛平凡、没有 §2.6.4 的 g_C−1 移位，故仅作 formalization caveat，不算 issue。
- `card_says` 全部通过 raw-substring 后保留 subagent 的精确文本；本日最终为 49 issue（major 30 / minor 19，critical 0）。
