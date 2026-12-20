# 证据复核记录（lead，2026-12-20）

`records.jsonl` 共 20 行、43 条 issue、95 条 `evidence`。每条 issue 的 `card_says` 已由 `notes/build_records.py` 在写出前硬断言：把解码后的 `card_says` 与原始卡 JSON 文本都去空白后，前者是后者的子串；随即由仓库 `check_daily.py` 再次验证，结果 0 error / 0 warning。

95 条 `evidence[].quote` 均逐条做了如下比对（脚本为本会话临时 Python，核心步骤）：

```python
import fitz, subprocess, unicodedata, re
def norm(s):
    s = unicodedata.normalize("NFKC", s)  # ﬁ→fi、ﬂ→fl 等
    s = s.replace("\u00ad", "").replace("\u200b", "").replace("\ufeff", "")
    return re.sub(r"\s+", "", s)

# 作者 TeX / 中译TeX / OCR：直接读 UTF-8；PDF：同时取 PyMuPDF 逐页文本与
# pdftotext -enc UTF-8 -layout 全文，任一种抽取能归一命中即可。
assert norm(quote) in norm(primary_text)
```

结果：首轮 93 条（当时 42 issue）中 90 条直接命中；3 条属 `sy32` 的 FLN 引文，经检查是本脚本加载多份临时 `main.tex` 时字典键重名，以及一条 `\psi(A(...))}` 的花括号多写。修正该条 hand transcription 后，对显式路径 `%TEMP%\verify-d\fln_src\main.tex` 重新比对三条均 `True`。随后给 dmod 新增的 2 条中译 PDF 引文分别在所引 `校订批注本.pdf` p.17、p.18 的 `fitz` 文本归一命中。最终 **95/95** 均可定位。

引用的主要一手文本：

- PDF：`datasets/_audit/third_party_2026-11-26/tmp/sources/kshms.pdf`、`kw06.pdf`、`dmod.pdf`、`anschuetz2020.pdf`；Desktop 原藏 Frenkel 0906.2747 PDF；`D:/moved/归档/01_镜像对称与同调镜像对称/Seidel_Fukaya_修订版01_中文译注/原文_Seidel_FukayaCategoriesAndPLT.pdf`；`_dv_work/2026-12-13/src/fargues_1602.00999.pdf`、`whittaker_1811.02468v6.pdf`、`fln_1003.4578v2.pdf`；SY03-63 底本 1312.5746；SY02-82 `zh.pdf`；SY05-29 正式 ICM PDF；SY02-94 `工程文件/work/底本.pdf`；SY02-62 `工程文件/work/source.pdf`；SY07-10 中文校订成品 PDF。
- 作者 TeX/e-print：`arxiv.org/e-print/math/0011041v2`（本地解包 `%TEMP%\dv1220_kshms_src\mirror-final-2.tex`）；`%TEMP%\vb_src\1602.00999\Geometrization_review.tex`；`%TEMP%\vb_src\0902.0948\TNsx.tex`；`%TEMP%\verify-d\fln_src\main.tex`、`gaits_src\main.tex`、`witten_src\main.tex`；仓库 SY03-63 `源码_原文/onezeroFINALv3.tex`、SY05-29 `源码/original/HauselICM-arxiv.tex`、SY02-52 `工程文件/work/原文/paper.tex`。
- 中译源码/原书 OCR：SY07-03 `ch05a.tex`、SY07-10 `chap1.tex`、SY01-25 `ch04.tex`、SY02-24 `ch07.tex` 与 `工程文件/work/en/ch07_raw.txt`、SY02-52 `04a_global.tex`、SY02-32 `s02-sec1.tex`；`lbook04` 内部被误引的卡 JSON 仅用于证明该来源不是一手且元数据不符，不用作数学证据。

原 PDF 的 `fitz` 抽取有时把上标/下标拍平，TeX 引文保留宏；`evidence.quote` 是可见来源文本，非模型记忆、非其他 daily_verify 轮结论、非卡自带 verification。论文原文自身错误（Fargues v1 的 ξ/π；Kontsevich–Soibelman e-print 的范围）在卡内已如实列出证据并另给正确形式，不因“原文也错”而放过。
