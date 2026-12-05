# 交接：SY02-108 镜像对称、Hitchin 方程与 Langlands 对偶

## 一句话状态

已结项：16 页成品，259,833 字节（sha256 前 16 位 `0a9bb6d8c8435bcb`），三遍编译零 error / 零 Overfull / 零缺字 / 零未定义引用，gate 与 check 全过。

## 文件地图

- 版式与拼稿：`tools_build_main.py`（CTEX 注入块、`CHUNK_RANGES`、FRONT、`--split`）
- 拼稿入口：`源码/main.tex`（**生成物**；要改结构请改 `tools_build_main.py` 后重跑，别直接改 main.tex）
- 译文：`源码/chunks/c01–c03.tex`；底本：`源码/源文/orig.tex`；参考文献：`源码/refs.tex`（由 `HitchinFinal.bbl` 生成）
- 校验：`工程文件/work/check_chunk.py`、`mathdiff.py`；通读笔记 / 术语 / 定义 / 疑点 / 契约都在 `工程文件/work/`
- 统计与出厂：`tools_finalize.py`（`NAME` 已设为 `SY02-108_镜对称希钦方程与Langlands对偶`）
- 成品：`成品/SY02-108_镜对称希钦方程与Langlands对偶.pdf`；元信息：`03_translations_meta/SY02-108/投稿信息.md`

## 复现

```
python tools_build_main.py --split      # 首次或改切点（已存在则跳过）
python tools_build_main.py              # 生成 源码/main.tex
cd 源码 && xelatex -interaction=nonstopmode main.tex   # ×3 至目录与引用收敛
cd .. && python tools_finalize.py       # 三遍编译 + 统计 + 拷成品 + 打印 sha256
```

## 已知问题

1. **字体**：本机 MiKTeX 26.5 的 `fontset=fandol` 会静默丢字——PDF 不嵌入 CJK 字体、`pdftotext` 提不出汉字、`mutool draw` 报 `Missing language pack for 'Adobe-GB1'`。本工程用 `fontset=windows`（SimSun / SimHei）。**换到无 Windows 字体的环境重编时必须换字体并重新 `pdffonts` 核查**，否则会重演静默空白。
2. **`\remark` 原稿只起不结**：`source/HitchinFinal.tex` L275、L537 都没有 `\endremark`。中文版照录，渲染出「注记 2.1.」，节标题与后续缩进未见破坏（最小复现：amsart 里写 `\remark 正文` 不闭合，其后所有文字被吞进该环境）。他日重排可补 `\endremark` 再做一次版面比对。
3. **公式编号左置**：amsart 风格，不是缺陷（英文底本同样如此）。
4. **译注 7 条**：改写任一条时注意 `check_chunk.py` 会把译注里新增的 `$` 计入差值；`translate_kit.py check` 要求每条含 `[来源：`。
5. **工程号**：原计划 SY02-102 已被《Khovanov 同调与规范理论》占用，本工程为 SY02-108；`RELEASE_REGISTER.csv` 与 `_meta/` 尚未登记，交由主人在发布环节补。

## 2026-12-05 重建记录

16:23 前后本工程目录被并发进程清空（`source/`、`tools_*.py`、`源码/`、`成品/`、`work/` 多数文件消失；`.git/index` 同一分钟被改动，疑为仓库级清理）。已在原目录重建：从 arXiv 重下底本（`HitchinFinal.tex` 995 行 / 51,076 字节，与原件逐字节一致）、重写两个施工脚本、重写 work 五件套与三份契约、三块重新翻译。旧成品（260,579 字节，`b42ededd3a724db7`）留存于 `C:\Users\admin\AppData\Local\Temp\sy02108\fin2.pdf`。本次全程未做 git 操作。
