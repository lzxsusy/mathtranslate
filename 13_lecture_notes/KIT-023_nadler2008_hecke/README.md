# KIT-023 · Nadler 2008 · Introduction to Hecke functors and geometric Satake（P1 骨架）

KITP miniprogram *Gauge Theory and Langlands Duality*（2008 夏）讲。
讲者 David Nadler，2008-07-28，时长 **01:10:00**。
形态：**纯手写讲义**（7 页扫描，无文字层）。

## 交付物

| 文件 | 说明 |
| --- | --- |
| `notes/main.tex` | 中文骨架笔记（P1：每页 5–8 条要点，不写衔接语） |
| `notes/KIT-023_讲义笔记_v1.pdf` | 编译产物，xelatex 两遍，0 error |
| `source/KIT-023_timeline.jsonl` | 7 节时间轴（节起点由转写定位） |
| `source/terms.tsv` | 中英术语 12 条 |
| `source/KIT-023_cards.jsonl` | 知识卡 9 张 |

## 内容主线

1. 二维 TFT 的范畴 $Z_G(C)=\Dmod(\Bun_G(C))$；三维图像中 $Z_G(S^2)$ 经 't Hooft 修改
   作用于 $Z_G(C)$。
2. Hecke 空间 $\Bun_G(\widetilde C)$、三映射及局部模型
   $\Bun_G(D)=L^+G\backslash LG/L^+G$。
3. 余权格 $\Lambda_T$、Cartan 分解与经典 Satake 对应
   $C_c(L^+G\backslash LG/L^+G)\cong K_0(\Rep G^\vee)$。
4. 几何 Satake 的范畴提升；仿射 Grassmannian $\Gr=LG/L^+G$；环路群模型
   $\Omega G_c$ 与 $GL_n$、$SO_3$ 例子。
5. 环路群分支（字长 mod 2）、球面轨道；$\Gr$ 的无限维子空间定义。
6. 分支指标、球面 D-模与几何 Satake 重述；整体截面读出表示；$SO_3$ 例。
7. 交换性、$E_3$ 与 $E_\infty$；扭曲复形的导出版本与 $S^2$ 上 $G^\vee$-联络。

## 口径

- `[p=N]` 指讲义 PDF 页；`[t=hh:mm:ss]` 是该节在录像里的起点（由转写定位到句）。
- **不发布逐字稿**：录像、音频、讲义原页版权归 UC Regents 与讲者本人，只发中文笔记/时间轴/术语/卡。
- `_local/`（原页、音频、抽帧、转写中间件）与 `source/asr.*` 不入库。

## 复现

```bash
cd tools
KIT_ROOT=../ python fetch.py nadler1       # 拉讲义 PDF 与音频（需网络）
python pages.py 200                        # 渲染讲义页
python asr.py                              # 内部定位用，产物不入库
cd ../notes && xelatex main.tex && xelatex main.tex
```
