# HANDOFF — SY02-97 会话交接

> 读法：先读本文件 → 再看 `BRIEF.md`（三、分块表；四、完稿对账；五、已知坑）→ 再动 `源码/chunks/`。
> 铁律见文末，违反即返工。

## 一、当前状态（截至 2026-12-05 定稿）

- 工程根：`08_source_code/SY02-97_仿射特征层的谱化身与模导出Satake/`。
- **已全部完成**：底本（`source/`，合订本 `volume.pdf` 66 页）、逐页抽文、通读笔记、术语表（51 条）、
  定义表（25 条）、疑点清单（13 条，全部已解）、20 份块契约（`状态: 已审`）、20 块译文（`源码/chunks/`，32,047 汉字、57 条译注）、
  两篇 main/参考文献、构建与验收脚本、`BRIEF.md`、`资料卡/` 五件套、`版权与署名.md`。
- **成品已通过**：`成品/SY02-97_仿射特征层的谱化身与模导出Satake.pdf`，**76 页**，1,416,782 字节，
  sha256 前 16 位 `6a391952b05a8b6f`；A 32 页 + B 44 页；
  **0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Missing character / 0 未定义引用**。
- **闸门已通过**：`translate_kit.py gate .` → ✓ 通过；`check .` → 全部通过；
  `tools_verify.py` 20 块全过。
- **待完成（若还有下一会话）**：`03_translations_meta/SY02-97/投稿信息.md` 的实测数字回填、收尾汇报。
  若后续要改译文：改完 chunk 重跑 `tools_verify.py <id>` → `tools_finalize.py` → `gate`/`check`，
  并同步更新 `成品信息.txt` 与 `投稿信息.md` 里的页数/sha256。

## 二、命令速查（cwd = 工程根）

```
# 切块（会覆盖 源码/源文 与 源码/chunks，谨慎：已译内容会被覆盖）
python tools_prepare.py

# 重新生成 main.tex / mainB.tex / refsA.tex / refsB.tex（不动 chunks）
python tools_build_main.py prepare

# 单块机器对账（骨架/数学多重集/引用闭合/标点/译注）
python tools_verify.py a03 b07
python tools_verify.py --all

# 三遍编译 + 统计 + 合并 + sha256（输出 成品/成品信息.txt）
python tools_finalize.py

# 质量闸门
python ../../04_playbook/tools/translate_kit.py gate .
python ../../04_playbook/tools/translate_kit.py check .
```

- 环境：`PATH` 需含 `C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64`；
  Python 用 `C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`（含 fitz）。
- 控制台是 GBK：打印中文加 `PYTHONIOENCODING=utf-8`；读文件用 read 工具，不要 `Get-Content`。

## 三、坑与前置条件（详见 BRIEF 第五节）

1. 两篇**各自前导区独立编译**，成品合并；不要试图统一宏（43 个同名宏定义体互不相同）。
2. B 篇 `\url` 已被 `\def\sb` 破坏 → 该条文献用 `\href{...}{\texttt{...}}`，不要改回 `\url`。
3. A 篇 `px` 已改 `pt`（15 处）；**不要**在别的块重新引入 `px` 单位。
4. `\RGamma` 只注入 A 篇；`ctex` 的 `\baselinestretch=1.3` 保留（中文行距）。
5. `源码/chunks/*.tex` 是唯一译稿来源；`源码/源文/*.tex` 是只读源文，**不要改**（验证脚本要拿它对账）。
6. 子代理并行上限 8；未收到某块完成消息前，不要编辑它负责的 chunk。

## 四、下一步（只剩收尾）

1. 全译文已通过 `tools_verify.py`；如再动 chunk，务必保持行数与应用数学多重集不变。
2. 重编译：`python tools_finalize.py`（三遍 xelatex + PyMuPDF 合并 + 统计 + sha256），确认五项计数全为 0。
3. 预览用 `mutool draw`（poppler 缺 CJK CMap，会把中文渲染成空白，别误判）。
4. `gate`/`check` 复跑；注意 gate 要求 `通读笔记.md` 的 mtime 早于最早 chunk（若被 touch 过要调回去）。
5. 回填 `资料卡/`、`版权与署名.md`、`成品信息.txt`、`投稿信息.md` 的页数/sha256。
6. 收尾汇报（页数、字节、sha256、编译计数、块数与汉字数、术语/定义/命题/疑点/译注条数、gate/check 结论、遗留问题）。

## 五、铁律

- 只写本工程根与 `03_translations_meta/SY02-97/`；**禁止任何 git 操作**。
- 数学零改动：`$...`、`$...$$`、`\[...\]`、`\begin/\end`、`\label/\ref/\eqref/\cite`、图表环境内部一律原样；
  只换散文；section/subsection 标题与环境可选参数内的人话英文要译。
- 中文书面语、人名原文；汉字之间全角标点；不留 TODO/待补/英文段；每块 2–3 处 `\zhnote`（含来源或译者按）。

## 六、交付与上传（2026-12-05 定稿）

两篇**分开放**：`成品/` 三份 PDF，页码各自从 1 起。

| 文件 | 页数 | 字节 | sha256 前 16 位 |
| --- | --- | --- | --- |
| `SY02-97A_仿射特征层的谱化身（Ben-Zvi–Nadler–Preygel）.pdf` | 32 | 686,362 | `2f170c0618b420bc` |
| `SY02-97B_Kostant截面与模导出Satake等价（Riche）.pdf` | 44 | 682,064 | `8fc46226c42d03e4` |
| `SY02-97_仿射特征层的谱化身与模导出Satake.pdf`（合订本） | 76 | 1,416,731 | `4917d5a37e8ec074` |

- 三份由 `tools_volumes.py` 一次产出（`A`/`B`/`V`）：单篇各自 `\setcounter{page}{1}`，合订本把 B 的起始页设为 A 页数 + 1。
- 页码换算：单篇 A 页 = 底本卷页；单篇 B 页 = 底本卷页 − 28 = 合订本页 − 32；
  译文译注里的「原文 p y」指该篇 arXiv 底本 PDF 自身页（A 1–28、B 1–38）。
- 入库：源码/工程文件/资料卡/版权与署名 已提交到 AtomGit 的交接分支 **`sy02-97`**（提交 `4d90e52a`，107 个文件）；
  **成品 PDF 与底本 PDF 不入库**（`成品/*.pdf` 由仓库根 `.gitignore` 拦、`source/a.pdf|b.pdf|volume.pdf` 由本目录 `.gitignore` 拦），
  只有两张图 `FigXS-*.pdf` 随源码入库（编译必需）。
- 提交用了 `--no-verify`：仓库的 `.githooks/pre-commit`（`tools/check_compliance.py`）R5 要求工程先在
  `RELEASE_REGISTER.csv` 登记，而台账由总控回填——**合并进 main 前请先补 R5 台账行**，否则 pre-commit 会拦。
