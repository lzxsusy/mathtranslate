# arXiv 底本与 LaTeX 源码记录

- 篇目：Anton Kapustin, *Wilson-'t Hooft operators in four-dimensional gauge theories and S-duality*。
- arXiv：hep-th/0501015；摘要页显示 [v1] 2005-01-04、[v2] 2005-01-11、[v3] 2006-05-14。
- 本工程以 **v3** 为底本；arXiv 页注 `Comments: 32 pages, latex. v2: references added. v3: numerical factors corrected, other minor changes`，期刊信息 Phys. Rev. D 74, 025005 (2006)，DOI `10.1103/PhysRevD.74.025005`。
- 取得自 `https://arxiv.org/e-print/hep-th/0501015`（e-print 分发包为 gzip 单文件）。解压所得原始 TeX 保存在 [`arXiv源.tex`](arXiv源.tex)，未改一字。
- e-print gzip 包 SHA-256：`005ba08da0cda02098034bffef54701f4d8429dc0a6ded9fbec68e91fbcef890`。
- 解压后 `wilson.tex`（74,590 字节）SHA-256：`a99ad08ec5b04ec7a5f8c3dcdb0692c8da24282cecbb9dbfc5ad99ac8b775994`。
- arXiv 下载的 v3 编译 PDF 为 34 页（Letter，12 pt），SHA-256：`92fc1fb32c20de7dc3338126de7cb56a84cc94e548be49190cee2604ff98500e`；PDF 只留仓外用于逐页核对，不入库。
- arXiv 页面所链许可：`http://arxiv.org/licenses/assumed-1991-2003/`（arXiv 非独占分发许可）。底本著作权归 Anton Kapustin；本仓库不主张对底本的权利。原始 TeX 仅作学术回源与研究之用。
- 编译：原 `wilson.tex` 是 2005 年的 LaTeX 源码（`article`、`amsmath`、`amssymb`、`latexsym`），用本机 `pdflatex` 两遍可从源码重建。中文译注本另建导言与分块源码，不依赖对原文件的就地修改。
- 页码口径：本工程一律写 **底本 PDF 第 N 页**（1–34），不是刊物印刷页。原文从 p.2 起为 §1，p.5 §2，p.8 §3，p.14 §4，p.26 §5，p.28 附录 A，p.31 起为致谢与参考文献。
