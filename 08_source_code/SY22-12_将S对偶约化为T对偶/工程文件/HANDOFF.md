# SY22-12 HANDOFF（定稿）

## 一、当前状态

**S1 翻译、S2 校对、S3 资料卡/论证地图/结构图、S4 登记/质量门/本地提交均完成；远端推送与回填实测见文末「S4 实测回填」。** 本篇《将 S-对偶约化为 T-对偶》（P2022-0705，arXiv:hep-th/9501022v2，底本14页）已完整交付；施工表本行状态、最终 commit、合流/双推哈希或失败原文见文末、`工程文件/reports/Lead验收记录.md`、`work/check_report.md` 与参考目录施工表。下一班从队列下一顺位（SY22-13）接续，不重做本篇。

## 二、最终实测资产

- 底本 `source/main.pdf`（L4）173,489 字节，SHA-256 `d5d89820c2e893ff7d2d9c6e891cd6d19d160bc2d2827718ca23226b94f50322`；e-print `arxiv_src/src.tar.gz` 13,076 字节，SHA-256 `c63aaf3e9185796ce3432c87830ffaffd55c44d2b2ff4d7a1255e4e63c3f4520`；原始 tex 919行/33,360字节。
- 成品 `成品/SY22-12_将S对偶约化为T对偶.pdf`：**9 页、369,662 字节、SHA-256 `14b422de7e9f706e2bca496c99dc8cb457e08bc1bdf9f53bfc31692b0c43e98e`**；`源码/main.pdf` 由 Lead 以该验证成品同步，同字节同哈希。xelatex三遍 exit0，`passes_ok=3 errors=0 overfull_hbox=0 overfull_vbox=0 underfull_hbox=0 underfull_vbox=0 missing_char=0 undef_ref=0`；唯一非阻断 `Package amsmath Warning: Foreign command \over;`。
- 源：`源码/main.tex`（`tools_build_main.py` 生成，article+ctex/Fandol 11pt A4单栏）、`frontmatter.tex`、`refs.tex`（14条英文照录按p14印刷序）、`chunks/ch01–ch13.tex`（13块全译）。
- 正文汉字 **4482**（逐块 608/337/186/651/313/305/182/304/602/250/275/278/191）；蓝 `\zhnote` **3**（ch03 y05→注3、ch04 y09→注4、ch06 y13→注8）；原脚注 **11** 条黑字照译（成品号1,2,5,6,7,9,10,11,12,13,14）；总注号1–14。36编号式：(1)–(30) 全局、(A.1)–(A.6) 附录；另有1个ch05原脚注5内无编号 `$$`；`tools_matheq` 行间体37、行内数学332、失败0。`\cite`21次/25键次/14键、`\eqref`26、`\emph`12。
- 术语表156数据行（6列无空格）；定义26条（5列）；疑点20条 y01–y20（12列；已解16、存档4 y07/y08/y12/y15、未解0）；契约13张已审；handoff/report各13份。
- S3：`资料卡/00-速览.md`、`01-概念.tsv`44行、`02-命题.tsv`34行 P01–P34、`02-论证地图.md`27节点 N01–N27/40边 E01–E40（实32虚8）、`03-条款索引.md`、`04-术语文献勘误.md`；`figs/结构图.tex`14,359字节 SHA-256 `697ce5efecf2e4d77a7cd74708bc16dd61d22194a67ece55366228d879341067` → `结构图.pdf` 1页147,149字节 SHA-256 `4c13ef79c37f6e2de83af630a6b954cff82c73dff8b172fc9fa400c9ad6dde77` → `结构图.png` 2170×1461px RGB 442,006字节 SHA-256 `67454b3731c4ab3abf8711170e9f6aba32c49d066a4b43ac0a6c3b76d24755db`（200dpi，mutool）。
- 文案：`03_translations_meta/SY22-12/投稿信息.md`、根 `RELEASE_REGISTER.csv` 本行、根 `.gitignore` 本工程成品例外、`MANIFEST.json`（以本次提交tree重建）。

## 三、重建/复验命令（工程根 = `D:\数译发布\gitee_shuyi\08_source_code\SY22-12_将S对偶约化为T对偶`；Python=`C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`，UTF-8 env）

```powershell
& $py 工程文件\work\tools_checkchunks.py -v       # 13/13 PASS；汉字4482，蓝注3，失败0
& $py 工程文件\work\tools_matheq.py -v             # 13/13 PASS；行间37，行内332，失败0
& $py 工程文件\work\tools_build_main.py            # 从frontmatter/chunks/refs生成源码/main.tex
& $py 工程文件\work\tools_finalize.py              # 三遍xelatex、统计、拷成品（整分秒会改PDF时间戳哈希）
& $py 工程文件\work\tools_render.py                # mutool 150dpi → work/pages_png/p01–p09.png
& $py ..\..\..\04_playbook\tools\translate_kit.py gate  .    # G0：通读/疑点0/术语定义/契约/先后 mtime
& $py ..\..\..\04_playbook\tools\translate_kit.py check .    # 静态：黑名单/来源/引用/标点/残留，全部通过
& $py ..\..\..\04_playbook\tools\translate_kit.py contract . --check # 13/13已审
& $py ..\..\..\tools\check_delivery.py .           # [ok] 交付完整
```

注意：重跑 `latex_look`/xelatex/finalize 会改变 PDF 创建时间/哈希；已签收定稿是上列 SHA-256，除非必要不要重编。若重编，必须重跑机器门、目检并把新哈希回填 BRIEF/check_report/资料卡/登记。

## 四、独立审校与已知偏差/遗留

- 独立只读 review12：未参与翻译，只读；逐块13/13、目视原页p1–p14与成品p1–p9，核对36式、11原脚注+3蓝、14文献/引用号；机器复核与Lead一致。最终 **严重0、一般0、可选2，可签收**。原报告 `工程文件/reports/独立审校_review12.md`；Lead处置 `reports/审校.md`、`reports/Lead验收记录.md`。
- 可选 R12-01：ch06、ch09 两处原脚注码留在中文句号「。」之后，与体例「句末标点前」略不一致；无漏注/错号。Lead留痕不改。
- 可选 R12-02：ch09 致谢「GM 感谢 E. Verlinde 初期在这些问题上的部分合作」略拗口但语义正确。Lead留痕不改。
- 两项均不阻断，为保持已签收成品哈希未做纯风格重编；最终无严重/一般问题/未解阻塞。
- 原文：式(17) `\vec X_j` 疑似笔误（唯一疑似数学笔误），照源保留并蓝注；式(16)箭头不对称、式(4)plain Tr、式(29)(30)v,w混用存档；`\upsilon`保留；英文小疵自然译出未改数学。全文不是严格证明：式(9)红外共形作用量与p10强耦合点增强对称性是猜想/展望，地图以N07虚框、E07/E09/E15/E30–E34虚线和文字标明条件性。
- 未逐条外核14条文献外部元数据；未独立证明/重算原论文物理结论；L4 源/PDF/页图/清理源/探针在 `.gitignore`，不入库。
- 全仓共享脏树：只暂存本工程、SY22-12元数据、RELEASE_REGISTER本行、根.gitignore本工程例外与MANIFEST；他人未提交改动全保留。`check_compliance` 仅他人存量R5（SY02-145）等仓级/历史欠账，详见 check_report，不代改。

## 五、S4 实测回填

（本地 commit、合流、atomgit/origin push、ls-remote 与施工表终态由 Lead 完成提交/推送后回填；见下。）
