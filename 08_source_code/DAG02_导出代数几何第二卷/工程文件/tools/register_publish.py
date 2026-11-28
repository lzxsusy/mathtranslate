# -*- coding: utf-8 -*-
"""把 SY02-51 登记进 RELEASE_REGISTER.csv，并在 CHANGELOG/README 顶部署名。"""
import csv, io, os, sys

REPO = r"C:/Users/admin/Desktop/数译发布/gitee_shuyi"
NAME = "SY02-51_导出代数几何两卷（Gaitsgory–Rozenblyum）"
DIR = f"08_source_code/{NAME}"

row = {
    "id": "SY02-51",
    "中文题名": "导出代数几何（Gaitsgory–Rozenblyum 两卷中译）",
    "工程目录": DIR,
    "底本类型": "图书",
    "底本标识": "Dennis Gaitsgory, Nick Rozenblyum, A Study in Derived Algebraic Geometry, "
              "Vol. I: Correspondences and Duality (568 pp.), Vol. II: Deformations, Lie Theory "
              "and Formal Geometry (467 pp.), AMS Mathematical Surveys and Monographs 221, 2017",
    "权利状态": "演绎作品；底本权利归原作者/出版方",
    "风险": "高",
    "源码级别": "L2 公开·受限（可撤下）",
    "成品级别": "成品不公开",
    "成品在仓": "否",
    "成品直链": "",
    "原文级别": "L4 禁入",
    "判定方式": "人工",
    "状态": "合规",
    "复核日期": "2026-11-28",
    "备注": "两卷全译 153 单元（V1 77 / V2 76）；译本 477+405 页，0 error 0 缺字；"
            "术语表 485 行 + §9.1 新词 64 条；nLab 卡 81 张；缺口 42 条；"
            "errata 246 条（V1 165 / V2 81）；本仓只放源码与工程文件，成品 PDF 不公开",
}
cols = ["id", "中文题名", "工程目录", "底本类型", "底本标识", "权利状态", "风险",
        "源码级别", "成品级别", "成品在仓", "成品直链", "原文级别", "判定方式", "状态",
        "复核日期", "备注"]

reg = os.path.join(REPO, "RELEASE_REGISTER.csv")
raw = io.open(reg, encoding="utf-8-sig").read()
if "SY02-51" in raw:
    print("already registered"); sys.exit(0)
if not raw.endswith("\n"):
    raw += "\n"
buf = io.StringIO()
w = csv.writer(buf, lineterminator="\n")
w.writerow([row[c] for c in cols])
io.open(reg, "w", encoding="utf-8-sig", newline="").write(raw + buf.getvalue())
print("register +1")

cl = os.path.join(REPO, "CHANGELOG.md")
s = io.open(cl, encoding="utf-8").read()
marker = "\n\n## 2026-11-28 · 百科页"
entry = f"""

## 2026-11-28 · SY02-51 Gaitsgory–Rozenblyum《导出代数几何》两卷全译

- 新增工程 `{DIR}/`：Dennis Gaitsgory, Nick Rozenblyum, *A Study in Derived Algebraic Geometry*
  Vol. I（568 页）/ Vol. II（467 页），AMS Mathematical Surveys and Monographs 221, 2017。
- 规模：两卷 **153 个单元**（V1 77 / V2 76）全部译完；译本 PDF **477 + 405 = 882 页**，
  三遍 xelatex 均 **0 error、0 缺字**；第二卷 Overfull 12 处、最大 5.5pt。
- 体例：编号段落逐段对应（`0.1.1.`、`1.2.3.` 照录），定理/命题/推论带原文编号，
  公式沿用原编号；原书笔误照译并加译者注，`errata-vol1.tsv`（165 条）+ `errata-vol2.tsv`（81 条）
  合计 246 条；人名、定理名、缩写保留英文。
- 术语：`TERMINOLOGY.md` 冻结表 485 行（同一英文词唯一中文；ind-/inf-/pro- 前缀保留英文；
  QCoh/IndCoh/Ind/Pro/DAG 不译），第二卷新增 64 条进 §9.1 待议区（含 3 条冲突待裁）。
- 查证：凡读过的 nLab 条目均落卡，`资料卡/nlab-cards/` **81 张**（V1 63 / V2 17 / 跨卷 1），
  `nlab_card.py check --strict` 0 error 0 todo；语料空白登记 `资料卡/gaps.tsv` **42 条**（G-001–G-042）。
- 质量：`term_check.py --strict` 184 个 .tex 0 可疑；`check_all2.py` 75 个节文件 0 问题；
  五组独立审计（ch01–ch04、ch05、ch06、ch07、ch08 + 跨章一致性 + 页级覆盖），A 级问题全部返修重编。
- 成品：底本为在版图书，按 `COMPLIANCE.md` R3 登记 `成品不公开`，PDF 不随仓；
  `成品/说明.md` 给复现命令。源码 L2、原文 L4 禁入。
"""
if "## 2026-11-28 · SY02-51" not in s:
    s = s.replace(marker, entry + marker, 1)
    io.open(cl, "w", encoding="utf-8").write(s)
    print("changelog +1")

rd = os.path.join(REPO, "README.md")
r = io.open(rd, encoding="utf-8").read()
anchor = "## 最近更新（2026-11-24 ~ 11-28）\n"
bullet = ("\n- **新增两卷全译**：`SY02-51`《导出代数几何》（Gaitsgory–Rozenblyum，AMS MSM 221, 2017，"
          "原书 568 + 467 页）→ 中译注本 **477 + 405 页**，153 个单元全部译完，两卷三遍 xelatex "
          "0 error、0 缺字；编号段落逐条对应、定理带原文编号，原书笔误照译加注（errata 246 条）；"
          "术语冻结表 485 行、§9.1 新词 64 条；nLab 卡 81 张、缺口 42 条。"
          "底本为在版图书，成品 PDF 不随仓。\n")
if "SY02-51" not in r:
    assert anchor in r
    r = r.replace(anchor, anchor + bullet, 1)
    io.open(rd, "w", encoding="utf-8").write(r)
    print("readme +1")
