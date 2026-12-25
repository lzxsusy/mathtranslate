# SY22-12 质量门与验收实测记录

> 工程：SY22-12《将 S-对偶约化为 T-对偶》（P2022-0705，§6.3，W1，arXiv:hep-th/9501022v2，底本 14 页）。施工：2026-12-25 夜班（Asia/Shanghai）。本报告所有数字均由 Lead 亲自运行/读取文件核对；候选值若经独立审校修订后重编，以文末「定稿回填」与 `reports/Lead验收记录.md` 为最终基线。

## 一、底本、来源与规范化

| 项 | 实测 |
| --- | --- |
| 底本 PDF | `source/main.pdf` 173,489 字节；SHA-256 `d5d89820c2e893ff7d2d9c6e891cd6d19d160bc2d2827718ca23226b94f50322`；14 页；元数据 title `arXiv:hep-th/9501022v2  2 Mar 1995` |
| arXiv e-print | `curl -L --fail https://arxiv.org/e-print/hep-th/9501022` HTTP 301→200，`application/gzip`；`src.tar.gz` 13,076 字节；SHA-256 `c63aaf3e9185796ce3432c87830ffaffd55c44d2b2ff4d7a1255e4e63c3f4520`；解出 `9501022.tex` 33,360 字节、919 行（latin-1→UTF-8） |
| 原页派生 | `orig_pages/orig_p1–p14.png` 150 dpi；`pages/p001–p014.txt` mutool 抽取；均 L4 gitignore |
| 规范化 | `tools_split.py`：去 TeX 注释；36 `\eqn` → equation+label；13 `\eqalign`→aligned、7 `\pmatrix`→pmatrix、1 `\matrix`→matrix，深度0 `\cr`→`\\`；11 `\foot`→`\footnote`；`{\it ...}`→`\emph{...}`；`\refs`/裸引用键→`\cite`（21 处）；裸公式标签→`\eqref`（26 处）；`\appendix{A}{...}`→`\appendix`+计数器 A.n+`\section`；3 `\subsec`→`\subsection`。原始 `arxiv_src/9501022.tex` 未改 |
| 参考文献 | `源码/refs.tex` 14 bibitems 按底本 PDF p14 印刷顺序 mol,gno,wol,nisf,crdy,shap,filq,sen,vw,withoo,olivrev,bsv,bourbaki,humphreys；仅展开 `\pl`、`\semi` 等显示宏；英文不译 |
| 英文探针 | 初译前以规范化英文源＋同一主前导区试编：`work/probe_en.pdf` 10 页；三遍 exit0，0 error/0 Overfull/0 Underfull/0 Missing/0 undefined；验证环境/宏/编号可行（非交付） |

## 二、G0／G1 准备与计数

- 接班施工表实测：115 数据行；已完成 **11**、进行中 **0**、待译 **104**（6092 页）；无推送失败备注。最早待译 SY22-12；20:00 将本行置进行中并记 `S1 开工`；原表备份 `施工表.bak_before_SY22-12_20261225_2000.tsv`（参考目录）。
- `work/通读笔记.md`：主旨／论证／体裁／阅读顺序四节齐（11,339 字节）；mtime 早于最早译文 chunk。`glossary.tsv` **156 数据行**（6 列，无空格／重复键）；`definitions.tsv` **26 条** d01–d26（5 列，来源全填）；`疑点清单.tsv` **20 条** y01–y20（12 列；已解 **16**、存档 **4** y07/y08/y12/y15、未解 **0**）。`chunks.json` 13 块。
- `translate_kit.py gate <工程>`：`✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`（exit0；在写入任何译文 chunk 之前运行）。
- `translate_kit.py contract <工程> --check`：13 块全部 `✓`，`✓ 全部契约已填已审`（exit0）。
- 译手：tr-ch01…tr-ch13（deepseek-account/deepseek-flash，high），并发上限 8，空闲即补；各只写自己的 `源码/chunks/chNN.tex`、`work/handoff/chNN.md`、`work/reports/chNN.md`；13/13 均交且 Lead 逐块读过；无 git、无 xelatex（译手自述不充当验收证据）。

## 三、逐块机器门（Lead 重跑）

| chunk | 主题 | 汉字 | `\zhnote` | 行间公式体 | 行内数学 | checkchunks | matheq |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| ch01 | 引言(一) 猜想/SL(2,Z)/(1)(2) | 608 | 0 | 2 | 26 | PASS | PASS |
| ch02 | 引言(二) 检验纲领 | 337 | 0 | 0 | 17 | PASS | PASS |
| ch03 | 四维作用量/约化 (3)–(8) | 186 | 1 | 6 | 22 | PASS | PASS |
| ch04 | 红外猜想 (9)／批判 | 651 | 1 | 1 | 35 | PASS | PASS |
| ch05 | 整体等同 (10)–(15) | 313 | 0 | 7 | 26 | PASS | PASS |
| ch06 | 对偶群 (16)–(19) | 305 | 1 | 4 | 31 | PASS | PASS |
| ch07 | T-对偶约定 (20)–(26) | 182 | 0 | 7 | 20 | PASS | PASS |
| ch08 | SU(2) 例 (27)–(30) | 304 | 0 | 4 | 34 | PASS | PASS |
| ch09 | 展望/补记/致谢 | 602 | 0 | 0 | 24 | PASS | PASS |
| ch10 | 附录A.1 (A.1) | 250 | 0 | 1 | 25 | PASS | PASS |
| ch11 | A.2 前半 (A.2) | 275 | 0 | 1 | 24 | PASS | PASS |
| ch12 | A.2 后半 (A.3)(A.4) | 278 | 0 | 2 | 25 | PASS | PASS |
| ch13 | A.3 检验 (A.5)(A.6) | 191 | 0 | 2 | 23 | PASS | PASS |
| **合计** | | **4482** | **3** | **37** | **332** | **13/13 PASS** | **13/13 PASS** |

- `tools_checkchunks.py -v`：`合计：汉字 4482，译注 3，失败项 0`，exit0。检查含 \label、\ref/\eqref/\cite 多重集、行间/行内数学、环境计数、section/subsection、汉字/译注来源、半角标点、残留标记。
- `tools_matheq.py -v`：`合计：行间公式体 37 条，行内数学 332 条；失败 0`，exit0。37 = 36 个编号 equation（含其内 aligned/pmatrix/matrix 整体）＋ ch05 原脚注 5 内 `$$...$$` 1 个无编号显示式。
- `translate_kit.py check <工程> --out work/check_kit.txt`：`检查文件: 13 个 chunk，17,458 字符`；环境数 原文0/译文0；译注密度0.6条/千字正常；路线注0缺0；译注3、缺来源0；术语表157行含表头（156数据），未字面出现21项（提示，不阻断）；`全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。` exit0。
- `translate_kit.py gate`（译文写入后复跑）：仍通过（通读笔记 mtime 20:06:50 早于最早译文）。最终见文末。

## 四、三遍 xelatex 与编号（候选定稿）

`tools_finalize.py`（MiKTeX xelatex，工作目录 `源码/`）输出：

```
pass 1 exit 0
pass 2 exit 0
pass 3 exit 0
passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0
  WARN Package amsmath Warning: Foreign command \over;
pdf: 成品\SY22-12_将S对偶约化为T对偶.pdf
bytes: 369662
pages: 9
sha256_16: 14b422de7e9f706e
sha256: 14b422de7e9f706e2bca496c99dc8cb457e08bc1bdf9f53bfc31692b0c43e98e
```

- 唯一日志警告为 `Package amsmath Warning: Foreign command \over;`（底本 32 处旧式分数写法照源；与 SY22-09/10 同类非阻断）。无 error / Overfull hbox / Overfull vbox / Underfull hbox / Underfull vbox / Missing character / undefined reference/citation。
- `tools_render.py` mutool 150dpi 输出 `work/pages_png/p01–p09.png`；Lead `read_image` 逐页目检，另用 `latex_look` 在微调 ch03 蓝注位置后重新编译并查看 p2（图片显示注码在「如下」后，未再像指数）。最终若再改，见「定稿回填」。

`main.aux` 的 36 个 `\newlabel`（编号/成品页；底本页见 `S3_事实基线.md`、`资料卡/03-条款索引.md`）：

| label→编号/页 | label→编号/页 | label→编号/页 |
| --- | --- | --- |
| tgt→(1)/p1 | stu→(2)/p1 | ii→(3)/p2 |
| metlie→(4)/p2 | llml→(5)/p2 | flds→(6)/p2 |
| vi→(7)/p3 | metric→(8)/p3 | xiii→(9)/p3 |
| gts→(10)/p4 | crooti→(11)/p4 | dfcroot→(12)/p4 |
| xxix→(13)/p4 | xxixb→(14)/p4 | xiv→(15)/p4 |
| lieeuc→(16)/p4 | cfti→(17)/p4 | cftii→(18)/p5 |
| dualgpii→(19)/p5 | cftiii→(20)/p5 | cftiiv→(21)/p5 |
| compare→(22)/p5 | xxiii→(23)/p5 | qdfrm→(24)/p5 |
| qdfrmi→(25)/p6 | rotation→(26)/p6 | estt→(27)/p6 |
| mstt→(28)/p6 | wndg→(29)/p6 | wndgi→(30)/p6 |
| genmet→(A.1)/p7 | crtiii→(A.2)/p7 | csas→(A.3)/p8 |
| dulgpiii→(A.4)/p8 | abgss→(A.5)/p8 | finalstp→(A.6)/p8 |

编号与底本 PDF p2–p9、p11–p13 逐号一致；正文全局连续无分节重置，附录另起 A.1–A.6。

## 五、版本呈现与脚注

- 候选成品 9 页（底本 14 页）；页脚 1–9 与 PDF 页序一致。p1 题名/摘要/式(1)(2)；p2 ch01末+ch02+式(3)–(6)+脚注2黑/3蓝；p3 式(7)–(9)+脚注4蓝/5黑；p4 式(10)–(17)+脚注6–7黑；p5 式(18)–(24)+脚注8蓝/9–10黑；p6 式(25)–(30)+脚注11黑；p7 展望/补记/致谢/附录A及A.1–A.2开头+式(A.1)(A.2)+脚注12黑；p8 式(A.3)–(A.6)+参考文献[1]–[3]+脚注13–14黑；p9 参考文献[4]–[14]。版本是中文单栏重排，不是删节。
- 成品自动脚注号 1–14：黑 11（原1–11）＋蓝 3（y05→3、y09→4、y13→8）。完整映射见 `S3_事实基线.md`、`资料卡/03-条款索引.md`。
- 原文献 14 条英文照录（仅显示宏展开）；源内 `\lref` 定义顺序不是印刷顺序，已按 p14 重排并用 aux 引用解析核对。未逐条外核元数据。

## 六、Lead 自审要点与修订留痕

详见 `reports/审校.md`。摘要：Lead 逐块读稿、目检 9 页与关键源页；文字性修订 4 处（ch02 用词、ch03 扩展超对称、ch03 蓝注位置、ch08 末句消歧），不改数学；ch04 一次试改删掉 `$Z's$` token 被 tools_checkchunks 立即拦截，已恢复并 PASS。式 (25) 另以 Python 复数随机 5 组做数值恒等式抽验，最大误差 2.22e-16（仅自检，不入译文/不声称证明物理结论）。

## 七、独立只读审校（已完成）

- 审校人 review12，未参与翻译；只读通读全部冻结件、13 组源块／译稿，目视 `orig_pages/orig_p1–p14.png` 与成品 `work/pages_png/p01–p09.png`，独立重跑 checkchunks/matheq/gate/check，核对 PDF 元数据/页数、公式顺序、脚注号、14 条 bibcite、21 次 cite 的印制号；只写自己的报告 `reports/独立审校_review12.md`（114→最终约15410字节）。
- **最终结论：可签收。严重 0；一般 0；可选 2。**
  - R12-01（可选）：ch06、ch09 两处原脚注码在中文句号后，与体例「句末标点前」略不一致；非漏注/错号。Lead 留痕不改，保持已签收成品（对应源文英文句点后的位置）。
  - R12-02（可选）：ch09 致谢句略拗口但语义正确；Lead 留痕不改，纯文字润色不阻断，避免无谓重编。
- Lead 对审校对象未做实质修订；初编候选即定稿，SHA-256 `14b422…c43e98e`。签收后仅把验证成品复制回 `源码/main.pdf` 统一哈希，未改内容。详见 `reports/审校.md`、`reports/Lead验收记录.md`。

## 八、定稿回填（审校后最终）

（待独立审校意见处理、S3 Lead 核验、S4 登记/推送后填入最终 PDF 哈希、各门真实输出与 commit/远端哈希。）
