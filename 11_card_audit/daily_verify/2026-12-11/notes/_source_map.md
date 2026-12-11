# 2026-12-11 源定位（lead 预处理）

- 本地一手 PDF 已按页切到 `/tmp/dvsrc/<id>/pNNN.txt`（`pdftotext -layout`，页码=PDF 页）。
- arXiv 全量 PDF 在 `/tmp/dvsrc/<id>.pdf`，页数见下。

| 卡 | 集 | 源 | 本地文本位置 | 备注 |
|---|---|---|---|---|
| 1 | ggl44 | arXiv:1003.4578v2 | `/tmp/dvsrc/1003.4578/pNNN.txt` | PDF p17 = 印刷 p17（§3.1 已确认）；共 54 页 |
| 2 | satake17 | Ben-Zvi/Debray 讲义 | `08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/原文/s13_p34-38.txt`、`原文全文.txt` | 印刷页=PDF 页；p.35 在 s13 |
| 3 | sy02124 | Gaitsgory, Generalities on DG Categories | 本地无英文全文；中文锚 `08_source_code/SY02-124_几何Langlands笔记DG范畴/源码/chunks/s03.tex` | 需外找原 PDF 或判 unverifiable |
| 4 | ggl27 | arXiv:1311.3167v2 | `/tmp/dvsrc/1311.3167/pNNN.txt`（61 页） | 另 C=arXiv:1808.03886（19 页） |
| 5 | whittaker | arXiv:1811.02468v6 | `/tmp/dvsrc/1811.02468/pNNN.txt`（82 页） | PDF p3 = 印刷 p3 |
| 6 | whittaker | 同上 | 同上 | p.12 |
| 7 | kp08 | arXiv:0811.3264v1 | `/tmp/dvsrc/0811.3264/pNNN.txt`（18 页） | PDF p14 = 印刷 p13（偏移 +1） |
| 8 | pchar | arXiv:1403.3981v3 | `/tmp/dvsrc/1403.3981/pNNN.txt`（57 页） | 印刷页待定 |
| 9 | pchar | 同上 | 同上 | p.30 |
| 10 | ggl08 | arXiv:0905.2720 | `/tmp/dvsrc/local/ggl08/pNNN.txt`（30 页） | 卡 PDF p.8–9；另有 C 源需查卡 |
| 11 | functoriality | arXiv:2210.11159 | `/tmp/dvsrc/local/functoriality/pNNN.txt`（68 页） | p.9–10 |
| 12 | ggl45 | arXiv:1004.5323v2 | `/tmp/dvsrc/1004.5323/pNNN.txt`（62 页） | p.59–60 |
| 13 | grassmann | Clay 14 ch8 = Pareschi–Popa, Regularity III | `/tmp/dvsrc/local/pp0802.1021/pNNN.txt`（25 页） | 需确认 ch8 是否即此文；中文页 138=英文页 154 |
| 14 | functoriality | 同 11 | 同上 | p.29–31 |
| 15 | lbook04 | Bernstein–Gelbart 2004 | `08_source_code/SY02-24_朗兰兹纲领导论_全书中文译注/工程文件/work/en/booksrc.txt` | 英文全文；卡 pdf_pages 12–13 |
| 16 | sy02-31 | AMS PSPM 112.2 | 本地无英文底本 | 需外找或 unverifiable |
| 17 | csw | Witten 1989 CMP 121 | `datasets/_audit/.../sources/witten1989.pdf` 是坏文件（Incapsula HTML） | 需外找原 PDF 或 unverifiable |
| 18 | sandvik25 | Sandvik 2025 讲义 | `08_source_code/SY02-40_.../工程文件/work/原文/fulltext.txt`（有 `===== PDF p.N =====` 标记） | p.5 |
| 19 | grassmann | Clay 14 ch5 | 本地无 | 需外找或 unverifiable |
| 20 | leanstmt | 无 sources | — | 按 §3/§6 直接 unverifiable |

约束：`witten1989.pdf`、`lbook.pdf` 本地文件损坏，不要当证据。
