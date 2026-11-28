# SY08-04 算术几何

*Arithmetic Geometry*（Clay Mathematics Proceedings, Vol. 8, AMS/CMI, 2009）中文译注本。

- 底本：2006 年哥廷根 Clay 暑期学校 19 篇讲义，Darmon / Ellwood / Hassett / Tschinkel 编；卷首 Elkies《Rational curves on a K3 surface》。
- 规模：547 页，汉字 230,143，译注 131 条，定理类环境 703 个。
- 状态：**v0.1 已入库**（2026-11-28）。源码可编译，校对为抽检级。

## 目录

| 路径 | 内容 |
|---|---|
| `源码/main.tex` | 主文件（文档类、字体开关、定理环境、封面） |
| `源码/chapters/` | 22 个章节源（ch01–ch19 + 序 + 译者说明 + 关于封面） |
| `源码/figs/` | 26 张插图 |
| `工程文件/BRIEF.md` | 底本、结构、编译、合规、待办 |
| `工程文件/校对记录/` | 校对报告（问题清单 + 修复顺序） |
| `成品/` | 成品 PDF 不随仓；`说明.md` 写获取方式 |

## 编译

```powershell
powershell -ExecutionPolicy Bypass -File 工程文件\build.ps1
```

或直接用 latexmk：

```bash
cd 源码
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=_build main.tex
```

Windows 字体（Noto Serif SC / KaiTi）为默认；Linux/macOS 在 `main.tex` 把 `\agwinfontsfalse` 打开，回落到 Noto Serif CJK SC / AR PL KaitiM GB。

## 权利

底本为在版图书：译文源码 L2「公开·受限」，成品 PDF 不公开发布（`COMPLIANCE.md` §4），原书 PDF/扫描件 L4 不入库。详见 `BRIEF.md` §6。
