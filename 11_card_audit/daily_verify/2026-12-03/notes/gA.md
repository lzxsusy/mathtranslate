# gA · 2026-12-03 外部核验笔记

仓库根 `C:/Users/admin/Desktop/数译发布/gitee_shuyi`。只读了 `datasets/**` 与 `08_source_code/**`；本文件与 `gA.json` 是本组唯一产物。

## 一、页码口径（自测）

| set | 源文件 | 实测 | 偏移 |
|---|---|---|---|
| mloc | `datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf` | PDF p.53 页眉 `3. INTERTWINING FUNCTORS 49` | **PDF = 印刷 + 4**（51=47、52=48、53=49、58=54、59=55） |
| gtgl15 | `.../tmp/sources/gtgl15.pdf` | PDF p.71 页脚 `– 69 –`、p.73 页脚 `– 71 –`、p.75 页脚 `– 73 –` | **PDF = 印刷 + 2** |
| lbook04 | `.../tmp/sources/lbook.pdf`（截断，0 页）→ `08_source_code/SY02-24_…/工程文件/work/en/ch07_raw.txt` + `datasets/lbook04/MAP.md` | raw 页标记 `PDF PAGE 146 (BOOK 142)`、`PDF PAGE 147 (BOOK 143)`；MAP.md ch7 行「142–143」 | **BOOK = PDF − 4** |
| glc（两卡） | `.../tmp/sources/glc.pdf` | 页眉 p.3 印 3、p.67 印 67、p.50 印 50 | **PDF = 印刷页（偏移 0）** |

取文本的命令（均以仓库根为 cwd）：

```bash
pdftotext -f 53 -l 53 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf -
pdftotext -f 73 -l 73 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/gtgl15.pdf -
pdftotext -f 50 -l 50 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf -
pdftotext -f 67 -l 68 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/glc.pdf -
```

唯一 issue 的三条 evidence quote 可直接复现（MSYS Bash，UTF-8）：

```bash
cd "C:/Users/admin/Desktop/数译发布/gitee_shuyi"
pdftotext -f 53 -l 53 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf - | grep -F "3. INTERTWINING FUNCTORS"
pdftotext -f 53 -l 53 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf - | grep -F "(ii) Let λ ∈ h∗ . Then"
pdftotext -f 53 -l 53 -layout datasets/_audit/third_party_2026-11-26/tmp/sources/mloc.pdf - | grep -F "(Dwλ )p1 = (Dλp2 )Tw ."
```

`lbook.pdf` 的损坏情况：`6991872 bytes`，无 `startxref`/`trailer`；`qpdf --check` 报 `unable to find trailer dictionary`，`mutool info` 与 PyMuPDF 均返回 0 页。因此改用该项目自己从 283 页原 PDF 重抽的 `ch07_raw.txt`（每条页界显式写 `PDF PAGE n (BOOK m)`），并拿 `MAP.md` 的页段交叉验证。

## 二、逐卡结论

### n=1 mloc/concept/intertwining-functor-i-w — issue（1 条 minor）

- definition/定理 3.14 与源逐字一致（PDF p.52-53、p.59；中译 ch03c.tex:76-78、ch03d.tex:77-87）。
- **issue**：`sources[1].pages` 写 `[47, 48]`（pdf_pages `[51, 52]`），但该条的 section 是「Z_w、T_w 与引理 3.3」、anchor 是 `ch03c.tex:47-53`，而 3.3(ii)（卡 theorems[0] 的公式 `(Dwλ)p1 = (Dλp2)Tw`）在 **PDF p.53 = 印刷 p.49**，只到 48 的 pages 覆盖不到。severity minor（页码）；should_be `[47, 49]`。
- 把握程度：**高**。三条证据均为 `pdftotext -layout` p.53 的逐字子串（本地已 assert 通过）：页眉 `3. INTERTWINING FUNCTORS`、`(ii) Let λ ∈ h∗ . Then`、`(Dwλ )p1 = (Dλp2 )Tw .`。
- 同一根因还表现为 `theorems[0].source` 写 `"引理 3.3 / 原书 §3.3, p.48"`（(ii) 在 p.49），为避免一条根因重复计数，只在 notes 说明，未单列 issue。

### n=2 gtgl15/deriv/magnetic-hecke-eigenvalue — pass

- (7.5)(7.6) 在 PDF p.73 = 印刷 p.71；(7.10) 在 p.75 = 73；(7.13) 在 p.76 = 74；配对 (6.17) 在 p.63 = 61。卡 steps/result 的磁本征值公式与源逐字一致。
- 三条 sources 的 pages 全是**印刷页**，与 anchor（p.71/p.73/p.72）一致，没有口径混用：(68,71) 覆盖 §7.1.1 起页到 (7.6)；(73,74) 覆盖 §7.2.1；(71,73) 覆盖 §7.1.2 全段。
- §7.1.2（PDF p.74 = 印刷 72）确有 `d = Σd_i ≠ 0` 的「另一类膜 / c_1(L)=d」现象学讨论；§7.2.2（PDF p.76-77 = 印刷 74-75）确有 Δ≠0 依赖 M、建议取 SU(N) 的免责说明，卡 gaps/pitfalls 与之一致。
- 非 issue 观察：`steps[1].locator` 写 `A p.70 eq (7.5)`，(7.5) 编号公式在印刷 p.71 顶部，但推导句从 p.70 末开始，属定位粒度，不报。

### n=8 lbook04/concept/ch7-multiplicity-one — pass

- 定理 2.6(iii)(iv) 在 `ch07_raw.txt` L491-505（PDF 146-147 = BOOK 142-143）逐字可读；卡 definition 的条件、方向、结论一致，(iii) 省略 `A_0(π1)=A_0(π2)` 是 π≅π' 的直接推论，不算错。
- sources `[142,143]/[146,147]` 与 MAP.md / raw 页标记一致；anchor `ch07.tex:409-429` 覆盖定理全文。
- 注意（不报 issue，因不在卡内）：中译 `ch07.tex:415-418` 把定理 2.6(ii) 的方向译成 ⟹，源 OCR 显示 `=?`（应为 ⟺）；卡没有复述 (ii) 的方向，不能用 `card_says` 指认。
- `key_points[2]` 说 1/8 来自「Taylor 的密度估计（Invent. Math. 116 (1994) 645–649）」，与 `annotations`（Ramakrishnan 附录、Taylor 1994）及译注 `ch07.tex:423-427` 相容，不报。

### n=11 glc/concept/hitchin-base — pass

- definition 与 glc.pdf p.67-68 逐句一致（c_{Ǧ}、c_{Ǧ,Ω}、指数 d_i、`Hitch := Γ(X,c)`、`the same affine space appears twice`）；中译 ch14.tex:3-8 一致，:2 注释「原PDF第67页」印证偏移 0。
- formulas 三条与源相同；`Γ(X,⊕Ω^{d_i+1}) ≅ ⊕H^0` 是向量空间，key_points 的「仿射空间」有源句支撑。
- notation 的 ch11/Beilinson–Drinfeld 约定与 `ch11.tex:101-102`（`A_G := ⊕_i H^0(X,Ω_X^{d_i})`，d_i 是生成元次数）数学上自洽；`d_i^{deg}` 是卡自造记号，按「记号选择不算错」不报。
- summary「临界中心谱」是 definition「临界水平中心的相伴分次」的缩写，不报。

### n=19 glc/concept/generalized-vanishing-theorem — pass

- glc.pdf p.50 定理 9.3.2 逐字与卡 statement 一致；无 proper/support 附加条件，卡也未加；方向正确（作用经 QCoh(LocSys) 分解）。
- sources `[50]/[50]` 偏移 0 正确；anchor `ch09.tex:65-71` 准确（`\srcpage{50}` 在 :64）。
- key_points[3]「谱作用不再需要额外选择」有 p.49 末句 `Thus the spectral action has no further choices once the Ran Hecke action is known.` 支撑；proof step 1 的 Verdier 商对应定理 9.3.1（p.49）；pitfall 的 §9.5 D_Nilp 见 `ch09.tex:99-104`。

## 三、自检

```bash
python -X utf8 -c "import json;d=json.load(open('11_card_audit/daily_verify/2026-12-03/notes/gA.json',encoding='utf-8'));print(len(d))"   # 5
```

`card_says` 去空白子串自检（实际执行，全部 True）：

```python
import json, re
d = json.load(open('11_card_audit/daily_verify/2026-12-03/notes/gA.json', encoding='utf-8'))
for x in d:
    raw = open(x['path'], encoding='utf-8').read()
    for i in x['issues']:
        assert re.sub(r'\s+', '', i['card_says']) in re.sub(r'\s+', '', raw)
```

`evidence` 的 3 条 quote 对 `pdftotext -layout mloc.pdf` p.53 全文做了子串断言，全部 True。

## 四、把握程度与遗留

- 唯一 issue 为 mloc 页码 minor，把握高（页眉/公式/公式行三处 ASCII+Unicode 子串均可在 PDF 文本层定位）。
- lbook04 因审计 PDF 截断而使用项目重抽文本层，页界是机器写出的 BOOK/PDF 双标记，与 MAP.md 独立吻合；未用别的版次替代原文。
- 其余 4 卡无 issue，也无 unverifiable 方面。
