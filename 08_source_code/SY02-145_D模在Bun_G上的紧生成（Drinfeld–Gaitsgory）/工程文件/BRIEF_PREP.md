# SY02-145 预置说明（给新会话）

> 本文件是 Lead 在 2026-12-12 交接时留下的预置记录。开工前读同目录 `KICKOFF_新会话.md`（完整规范）。

## 已预置

| 项 | 路径 | 状态 |
|---|---|---|
| arXiv v8 源文件 | `工程文件/work/source/DG.tex`（7,285 行，单文件） | 已解压自 `https://arxiv.org/e-print/1112.2402` |
| 逐页文本 | `工程文件/work/pages/p001.txt` … `p078.txt` | 来自投喂 PDF，页号 = 印刷页（偏移 0） |
| 工具模板 | `tools/{check_chunk.sh,build.sh,verify_all.py,term_check.py,apply_errata.py}` | 抄自 SY02-144，`build.sh` 的成品名已改 |
| 目录 | `源码/chunks`、`成品`、`资料卡`、`工程文件/{work/{contracts,reports,源文}}` | 已建 |

## 已实测的编译事实（省你时间）

1. **原样编译**：`xelatex DG.tex` → 0 error，**76 页**（源文件 10pt、`\textwidth=14.5cm`；投喂 PDF 78 页，页锚仍以 PDF 的 78 页为准）。
2. **加 ctex 后**（`fontset=windows,scheme=chinese,linespread=1.0`）：
   - amsart 的 `abstract` 环境里只要有数学括号（`$(X)$`）就报 `! \textfont 6 is undefined (character ()`；
   - **解法**：重定义 `abstract` 环境（见 KICKOFF S2 的注入块），重定义后全文 0 error；
   - 剩余 4 处 `Missing character ^^V`（`lmsans10`），来自空 `\sssec{}` 的书签，不影响数学；可在空标题里放 `\mbox{}` 消掉。
3. **定理编号**：`\newtheorem{thm}[subsubsection]{Theorem}`，全文 233 个 `\sssec`；**命令一个都不能删/并**，否则编号整体错位。
4. `\ssec`=subsection，`\sssec`=subsubsection（自定义宏，分布言区 71 行附近）。

## 建议的第一步

```bash
cd "<工程根>"
sed -n '1,120p' 工程文件/work/source/DG.tex      # 看导言区宏
sed -n '569,700p' 工程文件/work/source/DG.tex     # 看文档头与摘要
```
然后按 KICKOFF 的 S0 出《通读笔记》《结构图》《疑点清单》，再开译。
