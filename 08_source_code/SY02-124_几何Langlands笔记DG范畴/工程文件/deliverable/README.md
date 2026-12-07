# 成品交付说明

- 成品：`SY02-124_几何Langlands笔记DG范畴_中译注本_v1.0.pdf`（18 页 A4，xelatex 3 遍，0 error / 0 Overfull / 0 Underfull / 0 缺字）
- sha256：`1b38e576e3392e0a067c651ab69f502ede3ec90bf70dd8d55dc26bf7fb842f4f`
- 注：PDF 每次重建都会写入新的 CreationDate，字节数与 sha256 随构建时刻变化；上两行为 v1.0 定稿构建的实测值，页数与内容不变。
- 底本：Dennis Gaitsgory, *Notes on Geometric Langlands: Generalities on DG Categories*（作者网页自印讲义，末署 2012-12-30），17 页，无 arXiv/DOI。
- 权利：底本权利归原作者；本译本为演绎作品，按 `RELEASE_REGISTER.csv` 行 SY02-124 的口径——**成品不公开、成品 PDF 不入仓**（`.gitignore` 已排除本目录 PDF），源码 L2 公开·受限（作者要求即撤），底本 PDF/页图/文字层不入库。
- 重建：`python 工程文件/tools/build_book.py --passes 3 --out <本文件名>`（需 XeLaTeX，MiKTeX）。

## 内容

- 6 节全译 + 参考文献；52 条编号条目（编号由计数器生成，与底本逐条一致）；行间公式 109 处、tikz-cd 交换图 3 幅；译注 29 条（原文笔误 13 / 术语背景 8 / 存疑 5 / 原文省略 3）；`\todo` 0 条。
- 页锚 `\srcpage{n}` 覆盖底本 17 页；目录 28 条。
- 编译统计与逐页观感核验见 `工程文件/reports/build.md`；译文口径见 `translations.md`；逻辑与事实核验见 `logic.md`；全书闸门结果见 `qa.md`。
