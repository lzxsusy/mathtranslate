# sy0363 资料卡生产流程（P6，2026-12-12）

## 0. 一句话

12 张卡全部由**底本 PDF 页 + 原文 LaTeX + 工程内通读/疑点记录**三路证据重写；
每张卡过 `tools/card_spec_check.py --set sy0363 --strict`，hard = 0、warn = 0。

## 1. 证据链（E1 为主）

| 证据 | 路径 | 用途 |
|---|---|---|
| E1 底本 PDF 文字层 | `工程文件/work/text/p001–p047.txt`（由 `底本/SY03-63_底本_1312.5746.pdf` 抽取） | 逐字引文、页码核对（印刷页 = PDF 页 − 1） |
| E1 原文 LaTeX | `源码_原文/onezeroFINALv3.tex`（只读） | 公式符号、编号、宏名核对 |
| I 中译源码 | `源码/sections/chunk_01–12.tex` | `anchor` 行号；术语落地 |
| I 通读笔记 | `工程文件/通读笔记.md` §2、§11 | 论证地图、五个关键构造的物理读法 |
| I 疑点清单 | `工程文件/疑点清单.md` A1–A14、B1–B11、C1–C9、D1–D9、E4、F1–F10 | caveat 的来源（每条 pitfall 指向编号） |
| I 术语表 | `工程文件/术语表.md` | 英—中—依据—状态 |

## 2. 步骤

1. **定位**：把 12 张卡的主题映射到底本节/式/页（§1–§2、§3、§4、§5、§6、§8、附录 B/C）。
2. **取证**：对每个主题在 PDF 文字层找到原句；只把连字 `ﬁ/ﬂ` 还原，其余逐字进 `quote`；
   公式另写进 `formulas`，符号回 `源码_原文/onezeroFINALv3.tex` 核对。
3. **写卡**：按 `04_playbook/23_资料卡制作规范_v1.md` 的字段写；`related` 只连语义相关卡。
4. **补 caveat**：每卡至少一条 `pitfalls`（推导卡为 `gaps`），写清“错在哪 + 依据页码/疑点号”。
5. **生成**：`python make_cards.py` 重写 `cards/`、`md/`、`index.jsonl`、`verification.jsonl`、
   `taxonomy.md`、`MAP.md`，保证卡与 md 同步。
6. **校验**：`python <repo>/tools/card_spec_check.py --set sy0363 --strict`。
7. **记录**：`verification.jsonl` 每卡 3 条核验记录（页码 + 引文 + 数学），由 `make_cards.py` 从卡内
   `verification.checks` 生成。

## 3. 本轮的独立复算

推导卡 `sy0363/deriv/blowdown-13131` 的矩阵与吹落链用 numpy 独立复算：

```
A(diag 1,3,1,3,1; subdiag −1)
eig = [0, 0.585786, 1, 3.414214, 4]      det = 0      零向量 ∝ (1,1,2,1,1)
13131 → 1221 → 121 → 11 → 0             每步 det = 0
```

与 (3.12)(3.13) 的结论一致；原文省略的 `121` 一步按 (4.1)(4.2) 补出（疑点 E4）。

## 4. 已知边界（不掩盖）

- 本集**未做** `11_card_audit/` 的双盲审计，故 `status = dev`，不标 `reviewed`/`published`。
- 引文取自 PDF 文字层；上标/分式在文字层会丢层级，凡涉及公式的断言一律另回页图与 LaTeX 源核对，
  校验记录见各卡 `verification.checks`。
- 表 1 与表 2 的 20/21 差异、表 2 `264`、附录 D `v_1=(q,1)` 三处“原文如此”的异常，
  卡内按原文陈述并指向疑点 D1–D3/D7、F4/F6，**未擅自改数**。

## 5. 复跑

```bash
cd datasets/sy0363/tools && python make_cards.py
cd <仓库根> && python tools/card_spec_check.py --set sy0363 --strict
```
