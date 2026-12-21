# VLN-020 工具说明（可复制命令）

所有脚本只使用相对路径／环境变量；`_local/` 被条目 `.gitignore` 排除，录像、官方 PPT、抽帧、模型和 raw ASR 都不入库。在 PowerShell 中先进入条目根：

```powershell
cd 13_lecture_notes\VLN-020_hu2021_weil
$py = 'python'                 # 需要 3.12 环境，见下
```

## 0. 依赖

Python 包：`requests`、`av`（PyAV 解码）、`numpy`、`Pillow`、`PyMuPDF`、`faster-whisper`（含 CTranslate2/CUDA 运行库）。LaTeX 需 XeLaTeX + ctex/amsmath/booktabs/longtable/enumitem/hyperref/url。对页与编译不需要 GPU；只有重新 ASR 需要。最终跑的模型是本地 faster-whisper large-v3 CTranslate2 目录（`model.bin` 等，约3GB），**权重不入仓**。把 `VLN_MODEL` 设为你合法取得的目录；若 `_local/models/large-v3` 存在脚本也自动用它。

```powershell
$env:VLN_MODEL = '…\models\large-v3'   # 示例占位符：换成自己的目录，不要提交本机路径
```

## 1. 取元数据、官方 PPT、两 P 流

```powershell
$py tools\fetch.py --metadata-only   # view API、分P/cid/时长，写 _local/ref/
$py tools\fetch.py                   # 也取校方页面、官方PDF、p01/p02 DASH音视频
```

- 只走公开 view/playurl 和校方附件；不登录、不使用 Cookie／付费访问。`--force` 重下媒体与 PDF。
- 预期官方 PDF 907344 字节，SHA-256 `46d4f56a163891eab3053cb95533cc8852a478cbf53fcc17203b15f2aad4de34`；view API pubdate 对应 2021-07-31。日期论证见 `../source/review_notes.md`。
- 实际落盘：`_local/media/p01_video.m4s`、`p01_audio.m4s`、`p02_video.m4s`、`p02_audio.m4s`、`_local/ref/hu_weil_slides.pdf`、`nju_page.html`、`bilibili_view.json`、`playurl_p*.json`。均为本地证据，不提交。

## 2. 原始中文 ASR

本次最终命令（每 P 分别跑；先跑一个再跑另一个，6GB卡不要并行加载模型）：

```powershell
$env:VLN_BEAM = '1'             # greedy；脚本默认是5，最终运行用环境变量覆盖为1
$env:VLN_FALLBACK = '0'         # 只用 temperature=0，不跑六温度回退
$py tools\asr.py p01 300        # 300s分块，写 _local/asr/p01_v3.json/.srt 与 .live.jsonl
$py tools\asr.py p02 300
```

- 默认 `VLN_LANG=zh`、CUDA float16、VAD on、`initial_prompt=HOT` 只含术语/人名拼写；`condition_on_previous_text=False`。每产出段直接追加 `.live.jsonl`；这里 `*.live.jsonl` 只是断点观察用，并且被 `.gitignore` 挡在 `_local/` 内，不发布。
- 该机实测：batched batch8 与默认六温度回退在本机6GB显存／共享环境曾极慢或长停；greedy单温度分段可稳定产出。可恢复：正式 JSON/SRT 每块写完；若中断重跑同命令会跳过已完成的完整块。最终模型的 raw JSON 是发布层 `zh_raw` 的唯一来源。
- 脚本不含任何个人绝对路径。`VLN_WORK` 可改 `_local` 的根；`VLN_MODEL` 指权重；`VLN_DEVICE=cpu`/`VLN_COMPUTE=int8` 可退 CPU（会很慢）。`VLN_FALLBACK=1` 恢复库默认温度回退，`VLN_BATCHED=1` 与 `VLN_BATCH=4` 可选 batched；均非本次最终配置。
- 原始 ASR **不修**：谐音、错字、重复都留在 `_local` raw 及其发布镜像 `zh_raw`。不要用 ASR 当公式或人名依据。

## 3. 官方 PDF × 录屏对页

```powershell
$py tools\scan_slides.py 0.5    # 本地CPU约数分钟；写 _local/analysis/slide_trace.tsv（p01约6547行+p02约5334行）
$py tools\build_states.py       # 读本地trace → 发布层 source/slides_shown.tsv
```

- `scan_slides.py`：对每个时间格取首帧，灰度中心4:3区域→288×216，去掉底部191行以下工具栏，官方PDF90页同栅格；输出best/second页、归一化互相关、margin。
- `build_states.py`：自动候选→人工复核常量的代码化：p38→p37（两页位图相同）；p01 1646.0–1647.0孤立p89→p21（缩略条遮挡，实为仍显示p21）；非幻灯片段349.5–359.5、1584.5–1603.0（p01）及2512.0–2541.5（p02）标GAP无页锚点。**必须**保留 `SMOOTH/GAPS` 注释，因为原trace保留未被篡改的模型预测。输出137行=134状态+3间隙、89种不同渲染页（1..90除重复38）。

## 4. 语料底稿与人读版

`source/VLN-020_zh.jsonl` 是发布层文本唯一底稿：由整理者读完 raw、对照PPT和术语后写 `zh`（**改述要点，不是逐字稿**），同时机械填入原始 `zh_raw/raw_idx`。`build_corpus.py` **不生成也不改 `zh`**，只校验原始下标覆盖、块与时间轴、统计并从底稿自动导出 `source/VLN-020_zh.md`：

```powershell
$py tools\build_corpus.py       # 如本地有raw还会在verify里另核zh_raw逐字等于raw拼接
```

词表 `source/terms.tsv` 与主题时间轴 `source/timeline.jsonl` 是人工维护的结构化来源；如改讲记页数/块数，请同步 `source/metadata.json` 与 README 的统计。元数据统计不由 build_corpus 回写（防止自动美化口径）。

## 5. 编译讲记并交付

```powershell
cd notes
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
Copy-Item main.pdf 'VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf' -Force
cd ..
$py tools\verify_delivery.py
```

- 只交付 `notes/VLN-020_…_v1.pdf`；`notes/main.pdf`、aux/log/out/synctex 等由 `.gitignore` 忽略。重编后务必看 `latex_look` 或渲染抽页，检查无缺字、无Overfull、无悬空 `??`。
- 仓库术语表位置相对本条目 `../../01_corpus_zh/数语规范/TERMS.tsv`；离线验证会逐个核对59行中已有T号是否存在。仓外单独搬走该栏时，没有术语表也不能误报通过；脚本会按空表处理并把已有编号视作未知（搬栏后请连同术语依赖一起带走）。

## 6. 校验语义

```powershell
$py tools\verify_delivery.py
```

输出 `RESULT: PASS checks=N …` 是**结构性交付检查**：文件存在、字段、raw下标覆盖、时间轴连续、词表ID存在、表格计数、八节与PDF可抽字等。它不评审数学正确性，也不替代逐句听校。A级升级条件不在本脚本内，见 `../source/review_notes.md` §6。
