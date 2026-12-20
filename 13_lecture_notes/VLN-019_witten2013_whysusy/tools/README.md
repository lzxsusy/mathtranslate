# VLN-019 工具与复现

所有原始中间产物只写条目的 `_local/`（已 gitignore）；脚本不含个人绝对路径。Python 需要 `requests`、`av`（PyAV）、`numpy`、`Pillow`、`PyMuPDF`（fitz）、`faster-whisper`/`ctranslate2`；最后一步需要 MiKTeX/TeX Live 的 `xelatex`（ctex 宏包）。Windows PowerShell 示例，其它 shell 换环境变量语法即可。

在条目目录运行：

```powershell
cd 13_lecture_notes\VLN-019_witten2013_whysusy

# 1. 公开元数据 + 两路 DASH（最高 720p H.264 / AAC）；原始响应留在 _local/ref
python tools/fetch.py

# 2. 把来件或公开镜像的 PDF 副本放到 _local/ref/witten_slides.pdf
#    （公开镜像：https://member.ipmu.jp/yuji.tachikawa/stringsmirrors/2013/Witten.pdf）
#    它不随仓分发；原图/原视频都不入库

# 3. 5 Hz 扫描右侧投影区，2286 s 教学录像约得到 11430 行 frame_trace.tsv
python tools/scan_slide_changes.py 0.2

# 4. 把每个稳定画面与 96 页 PDF 逐页渲染比较，输出 _local/analysis/slide_matches.tsv
#    抽出的 state 裁剪图/渲染页只在 _local/frames、_local/analysis/deck_render
python tools/match_slides.py

# 5. ASR。VLN_MODEL 指向任何本机已有的 faster-whisper large-v3 CTranslate2 权重目录
$env:VLN_MODEL = '<path-to-large-v3-ctranslate2-dir>'
python tools/asr.py                                  # 默认读 _local/media/p10_audio.m4s
# -> _local/asr/v3.json、v3.srt（535 段，原始不改）

# 6. 构建发布层。需要 _local/translate/blocks_input.json 与人工/AI校译层 part1..5.jsonl；
#    后者是本地工作层，不入库。块的 en_raw 来自 v3.json；本仓发布稿已经含全部结果。
python tools/build_corpus.py
python tools/write_metadata.py

# 7. 编译讲记（三遍以稳定 longtable、hyperref），复制为交付名
cd notes
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
Copy-Item main.pdf 'VLN-019_超对称为何与众不同_中译讲记_v1.pdf'
cd ..

# 8. 离线交付自检（只用已发布层；不调用网络或模型）
python tools/verify_delivery.py | Tee-Object -FilePath source\verification.txt
```

## 各脚本

| 文件 | 作用 |
|---|---|
| `paths.py` | 条目的相对路径与环境变量 `VLN_REPO` / `VLN_WORK` / `VLN_MODEL`；不含个人路径 |
| `fetch.py` | 查 Bilibili 公开 view JSON、取 p10 DASH 最高流并下载；支持 `--metadata-only`、`--force` |
| `asr.py` | faster-whisper large-v3、CUDA float16、beam 5、condition_on_previous_text=False；resumable 1200 s 分块，原始输出不修 |
| `scan_slide_changes.py` | PyAV 解码；每 0.2 s 比较右半屏灰度均差与左半屏运动；输出 `frame_trace.tsv` |
| `match_slides.py` | 从 trace 取稳定状态代表帧，裁出右侧 777×599 面板；渲染 96 页 PDF，下采样到 263×200 做归一化相关；输出匹配表 |
| `build_corpus.py` | 验证 `blocks_input.json` + `part1..5.jsonl` 全覆盖；生成双语 JSONL/Markdown、中文全译、timeline、terms、corrections、slides_shown |
| `write_metadata.py` | 从发布层现算统计并写 `source/metadata.json` |
| `verify_delivery.py` | 交付闸门：行数、时间、字段、非空中译、置信度、时间轴连续、术语 T 号存在、元数据统计一致、PDF 页数/魔数、八节、工具无个人绝对路径、发布层无原始媒体 |

## 对齐口径

- `frame` 是**稳定的视频画面匹配到的 PDF 页号**（1--94），不是印刷页码；问答区 `frame=null`。
- 帧差事件是候选，不是页数。100 个候选里有 2 个只是鼠标/光标在 p59、p66 上移动；经 PDF 匹配剔除。开头 p4--p6 的回翻是真显示，保留。
- `source/slides_shown.tsv` 的 98 行是实际出现过的画面状态（含 4 次重看，94 个不同页）；p95--p96 只在 PDF 里，录像约 2046 s 切到讲者近景后再没返投屏。
- 图像相关仅作辅助定位；本条目质量是 B，公式引用前回原 PDF 或原录像。
