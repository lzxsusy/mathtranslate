# KIT-004 · Frenkel 2008 · Introduction to the Langlands Program, IV

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）第四讲的中文要点笔记。

| 项 | 值 |
|---|---|
| 讲者 | Edward Frenkel（Berkeley） |
| 日期 | 2008-07-24 |
| 时长 | 01:13:35（见 `source/KIT-004_timeline.jsonl` 末条 `t_end`） |
| 形态 | 黑板/手写讲稿 |
| 讲义 | 7 页，纯扫描手写，无文字层 |
| 等级 | P0 完整笔记（中文重述，非逐字稿） |

## 产物

- `notes/main.tex` / `notes/KIT-004_讲义笔记_v1.pdf`：中文要点笔记（7 节），公式 LaTeX 重排，
  每处判断带 `[p=N]` 与 `[t=hh:mm:ss]`。
- `source/KIT-004_timeline.jsonl`：章节时间轴（7 节）。
- `source/terms.tsv`：术语对照（24 条）。
- `source/KIT-004_cards.jsonl`：知识卡（6 张）。
- `source/pageinfo.json`：讲义页信息（页数、文字层字符数=0，说明是纯扫描）。

## 讲什么

第四讲把前三讲的类比对推到**无分歧情形**，并第一次把两侧的对象都换成几何对象：

1. 无分歧朗兰兹：$\{\pi_1(X)\to{}^LG\}\leftrightarrow\{G(\A_F)\text{ 的自守表示}\}$，
   自守侧退化成 $G(F)\backslash G(\A_F)/G(\OO_F)$ 上的 Hecke 特征函数。
2. Frobenius 在 $\pi_1(X)$ 里只有共轭类意义；$\mathrm{Fr}_x$ 的迹与 Hecke 算子的本征值配对，
   这就是**匹配条件** $H_{V,x}(f_\sigma)=\tr(\sigma(\mathrm{Fr}_x),V)f_\sigma$。
3. 基域换成 $\C$：$\pi_1(C)\to{}^LG$ 就是 $\Mflat({}^LG,\C)$ 的点；
   两侧分别是 B-膜与 A-膜，Hecke 算子对应 't Hooft 算子。
4. 几何化三步：函数 → $\ell$-adic 层 → $\C$-层 → $D$-模 → A-膜，模叠取 $Z=\Bun_G$；
   几何朗兰兹陈述为 $\{\pi_1(C)\to{}^LG\}\leftrightarrow\{\Bun_G\text{ 上 Hecke 特征 }D\text{-模}\}$。
5. $G=\GL_1$ 时这是定理（Fourier--Mukai）；已知结果还有 Gaitsgory--Vilonen--Frenkel（$\GL_n$，不可约）
   与 Beilinson--Drinfeld（半单、"开"情形，共形块丛）。
6. 范畴化：$D(\text{coherent})=$ B-膜 $\leftrightarrow$ $D(\text{$D$-模})=$ A-膜，
   $\delta_{\mathcal{E}}\leftrightarrow A_{\mathcal{E}}\leftrightarrow\mathcal{F}_{\mathcal{E}}$，
   经 SYZ 镜像对；三条线索：Kapustin--Witten、Gukov--Witten、Frenkel--Witten（内视）。

## 与 KIT-003 的衔接

第三讲把表搬到 $\F_q$ 上的曲线并证明 Drinfeld/Lafforgue 定理；第四讲把同一对应**几何化**：
从"曲线上的点/表示"走到"$\Bun_G$ 上的层"。第二讲里"椭圆曲线给出二维伽罗瓦表示"的
数论例子，在第四讲对应到"曲面纤维化给出基本群表示"，再进一步就是 Hecke 特征层的构造。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。本条目**不发布逐字稿**；
`_local/` 内音视频、讲义原页、ASR 产物全部 gitignore。引用讲者观点时保留时间戳。

## 复现

```bash
cd tools
python fetch.py frenkel4          # 只取音频（本讲未用画中板书）
python pages.py 200
python asr.py                     # 仅内部定位 [t=]
python timeline.py                # 生成 source/KIT-004_timeline.jsonl
```

模型复用 `13_lecture_notes/KIT-001_kavli2008_frenkel_intro/_local/models/large-v3`
（`tools/paths.py` 的 `DEFAULT_MODEL`），不重复下载。

## 闸门记录

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error，0 Overfull |
| `make_stats.py --check` | 见本批 commit message（README 统计块待仓库所有者重算） |
| `tools/check_numbers.py` | 不扫 `13_lecture_notes/`，对条目无影响 |
| `build_manifest.py` + `tools/check_manifest.py` | `RESULT: OK`（随本批一起提交） |
