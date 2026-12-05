# STATUS —— SY02-92《G2 谱曲线与 Langlands 对偶》译注工程

最后更新：2026-12-05
当前状态：**完成**（正文、前置、工程文件、交付 PDF、资料卡集全部产出并通过校验）

## 一、产物清单

| 产物 | 路径 | 状态 |
|---|---|---|
| 交付 PDF | `deliverable/SY02-92_G2谱曲线与Langlands对偶_译注本.pdf`（30 页，377,047 字节（Lead 复编译后）） | ✅ |
| 正文 | `源码/chunks/ch-1…ch-6.tex`（7 个文件，§1–§6） | ✅ |
| 前置 | `源码/front/preface.tex`（导读）、`源码/front/translator.tex`（译者说明） | ✅ |
| 排版 | `源码/main.tex`、`源码/preamble.tex` | ✅ |
| 工程文件 | `README.md`、`版权与署名.md`、`工程文件/STATUS.md`、`build.bat`、`lint.py` | ✅ |
| 报告 | `工程文件/reports/编译报告.md`、`工程文件/reports/lint.md` | ✅ |
| 工作底稿 | `工程文件/work/通读笔记.md`、`疑点清单.tsv`（24 条，未解 0）、`术语表.tsv`（136 条） | ✅ |
| 资料卡 | `datasets/hit06/`（30 张：24 概念 + 6 推导；README/NOTES/SCHEMA/MAP/terms.tsv/index.jsonl/tools） | ✅ |

## 二、校验记录（全部通过）

| 项目 | 命令 | 结果 |
|---|---|---|
| 编译 | 三遍 `xelatex -interaction=nonstopmode main.tex` | **0 error / 0 undefined / 0 缺字 / 0 Overfull / 0 Underfull / 30 页** |
| 页锚 | `python 工程文件/lint.py` | **0 issues，33 个 `\ysrc`，1…33 各一次且递增** |
| 卡规范 | `python tools/card_spec_check.py --set hit06 --strict` | **cards=30，hard=0，warn=0** |
| 引文与锚点 | `python datasets/hit06/tools/check_quotes.py --pdf-text …/底本_full.txt` | **checked 30 sources，failures=0** |
| 索引 | `python datasets/hit06/tools/gen_index.py --check` | **index.jsonl OK（30 行）** |
| 页表 | `python datasets/hit06/tools/gen_map.py --check` | **MAP.md OK** |
| 疑点清单 | 人工复核 | 24 条，状态「未解」= 0（23 已解 + Q24 已解） |

## 三、与 BRIEF 的偏差（都已在正文/报告中说明，非遗漏）

1. **示意图**：BRIEF §三.8 要求「示意图用 tikz 重画不得省略」。逐页核查底本 PDF：33 页的 `get_images()` 全为 0、
   `get_drawings()` 全为空——**底本没有任何插图**，此条无对象。已在 `translator.tex` 与 `编译报告.md` 写明。
2. **原文脚注**：底本没有脚注（逐页确认）。故正文没有「原注：」条目；所有脚注/补白均为译者所加：「译者注：」（`\tn`）
   或独立成段的【译注】。已在 `translator.tex` 说明。
3. **页数**：30 页 vs 底本 33 页（容差 33±4 内）。未用放大字号或空白凑页；说明见 `编译报告.md`。
4. **`RELEASE_REGISTER.csv`**：按禁令未改，故台账无 SY02-92 行；`版权与署名.md` 用手工版（非 stamp 脚本），
   已在文件头注明，台账补录后可重跑覆盖。
5. **`build.bat`**：内容正确，但本次构建时在 MSYS bash 下 `cmd //c "工程文件\build.bat"` 未能转交执行；
   改用 bash 直接循环调用 `xelatex.exe` 三遍 + `cp` 完成，产物与脚本预期一致（见 `编译报告.md`「复现」）。

## 四、遗留待核项（不影响交付，已如实标注）

| 项 | 内容 | 位置 |
|---|---|---|
| Q20 参考文献 [25] | M. Thaddeus, (private communication) August 20th (2001)，无出版信息 | 正文参考文献 + 疑点清单 Q20 |
| 期刊信息 | 底本为 arXiv 预印本，正式发表信息未核实（BRIEF 允许写「待核」） | `版权与署名.md` §1 |
| 文献 [10] | cameral 曲线的出处，按底本照录，未核页码 | §6.2 译注、`datasets/hit06/NOTES.md` §4 |
| §4.3 计数 | `2^{4m(g−1)}`、`2^{4m(g−1)−1}` 的两点独立性，底本只给结论 | 正文照译 + NOTES §4 |
| 命题 5 | 底本引 Carocca et al [7]，未展开证明 | 正文照译 + NOTES §4 |

## 五、工作纪律的执行情况

- **先通读后落笔**：`通读笔记.md`、`疑点清单.tsv` 落盘在前，正文 chunk 在其后（文件 mtime 可查）；疑点未解清零后才开译。
- **术语先冻结**：`术语表.tsv` 136 条，正文与卡集 `terms.tsv` 用同一份；lint 的旧术语映射 0 命中。
- **分节编译**：§1–§3、§4、§5a、§5b、§6 各自写完后即编译，未攒到最后一次性编译。
- **公式核对**：公式密集页（p.3、p.8、p.9、p.11、p.16、p.21、p.24、p.28、p.29、p.30）用 PyMuPDF 渲染 170 dpi PNG 后逐符号核对；
  发现并记录底本笔误 2 处（p.21 三项重复、p.26 缺 `x`），正文照录 + 译注。
- **不越界**：未改 `RELEASE_REGISTER.csv`、未 git 提交、未动其他工程/datasets/playbook；底本 PDF 只留在 `工程文件/work/`，未进 deliverable。

## 六、Lead 验收修订（2026-12-05 10:45）

- 发现前置与正文遗留 8 处 Markdown 粗体 `**…**`（`front/preface.tex` 4 处、`chunks/ch-4.tex` 3 处、`chunks/ch-5a.tex` 1 处），编译后在 PDF 里显示为字面星号。已统一改为 `\textbf{…}`。
- 重新三遍 xelatex：0 error / 0 Overfull / 0 Underfull / 0 缺字，**30 页**；`lint.py` 0 issues（33 个页锚）；`card_spec_check --strict` 30 卡 0 hard 0 warn；`check_quotes` 30 条 0 失败（修订后复跑，结论不变）。
- 交付 PDF 更新后为 377,047 字节（上表"375,526 字节"为修订前快照）。
- 抽检：PDF 第 3 页目录、第 4 页导读、第 10/20 页正文渲染核对，公式、页锚、页眉均正常。

## 七、复现方式

```bash
cd "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/源码"
xelatex -interaction=nonstopmode main.tex   # ×3
cp main.pdf "../deliverable/SY02-92_G2谱曲线与Langlands对偶_译注本.pdf"

cd ../..
python 工程文件/lint.py
python tools/card_spec_check.py --set hit06 --strict
python datasets/hit06/tools/check_quotes.py --pdf-text "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/工程文件/work/底本_full.txt"
```
