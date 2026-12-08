# KIT-005 · Aspinwall 2008 · D-Branes, III

KITP miniprogram *Gauge Theory and Langlands Duality*（2008）中 Paul Aspinwall 的
D-膜第三讲，**P1 骨架条目**（每页要点，不是完整笔记）。

| 项 | 值 |
|---|---|
| 讲者 | Paul Aspinwall（Durham） |
| 日期 | 2008-07-23 |
| 时长 | 01:04:07 |
| 形态 | 黑板/手写讲稿 |
| 讲义 | 7 页正文（第 8 页空白），纯扫描手写，无文字层 |
| 等级 | P1 骨架（时间轴 + 术语 + 每页 5–8 条要点） |

## 产物

- `notes/main.tex` / `notes/KIT-005_骨架笔记_v1.pdf`：按讲义页分节的要点笔记，
  公式 LaTeX 重排，每条带 `[p=N]` 与 `[t=hh:mm:ss]`。
- `source/KIT-005_timeline.jsonl`：7 节时间轴（页 ↔ 时间）。
- `source/terms.tsv`：术语对照（14 条）。

## 讲什么

把 D-膜（B 型）的第三讲收在**矩阵分解**上：

1. 目标：把 $\C^3/\mathbb{Z}_3$ 的导出范畴与它的分解（blowup）$\mathcal{O}_{\PP^2}(-3)$ 对上，
   写成商 $\D(X)=\D(\gr\text{-}S)/T$；矩阵分解是"约束 $f=x^3+y^3+z^3=0$"的代数实现。
2. 用 $A=k[x,y,z]/(f)$ 的自由分解（Eisenbud 矩阵）得到 $M=A/(x,y,z)$ 的矩阵分解；
   Avramov--Grayson 算法给出一般算法。
3. 添变量 $p$ 与额外分次，得 $S=k[p,x,y,z]$；由 $\{d_0,d_n\}$ 递推定义
   $d=\sum p^n d_n$，算得 $d^2=-pf\cdot\id$，从而 $\D(\gr\text{-}A)\simeq\DGrS(W)$，$W=pf$。
4. 按同调分次的偶/奇拆分给出 $\alpha\beta=\beta\alpha=-f\cdot\id+p$ 的带参分解。
5. 两个相：分解相 $\mathcal{O}_{\PP^2}(-3)$（商掉 $(x,y,z)$ 的幂零化）与
   轨形相 $\C^3/\mathbb{Z}_3$（商掉 $p$ 的幂零化）；令 $p=1$ 得
   $\D(X)=\bigoplus_{\mathbb{Z}}\DGr B(f)$。
6. 例子：椭圆曲线上一点的矩阵分解；$\mathcal{O}_X(3)$ 的分解与 LG 相的 $4\times4$ 矩阵分解。

## 权利边界

讲义、录像、音频版权归 UC Regents 与讲者本人。本条目**不发布逐字稿**；
`_local/` 内音视频、讲义原页、ASR 产物全部 gitignore。引用讲者观点时保留时间戳。

## 复现

```bash
cd tools
python fetch.py aspinwall3
python pages.py 200
python asr.py          # 仅内部定位 [t=]
python timeline.py
```

模型复用 `13_lecture_notes/KIT-001_kavli2008_frenkel_intro/_local/models/large-v3`。

## 闸门记录

| 闸门 | 结果 |
|---|---|
| `xelatex` 两遍 | 0 error，0 Overfull |
| `make_stats.py --check` | 见本批 commit message（README 统计块待仓库所有者重算） |
| `tools/check_numbers.py` | 不扫 `13_lecture_notes/`，对条目无影响 |
| `build_manifest.py` + `tools/check_manifest.py` | `RESULT: OK` |
