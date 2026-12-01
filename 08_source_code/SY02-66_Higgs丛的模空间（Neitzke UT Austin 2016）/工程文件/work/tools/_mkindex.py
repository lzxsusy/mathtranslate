# -*- coding: utf-8 -*-
"""生成 资料卡/03-条款索引.md：239 条编号陈述的全量索引 + 120 条习题附录。

编号一律取自 tools/_inventory.py —— 那是唯一权威清单（贪心恢复「章内连续」序列，
习题走另一套计数器，不能被混进陈述表）。
"""
import io, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _inventory as inv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.dirname(os.path.dirname(ROOT))

NAME = {"Definition": "定义", "Proposition": "命题", "Theorem": "定理", "Lemma": "引理",
        "Corollary": "推论", "Example": "例", "Remark": "注"}

st = inv.statements()
ex = inv.exercises()
subs = inv.subsections()

L = []
L.append("# 条款索引（全 239 条陈述 + 120 条习题）")
L.append("")
L.append("本卡是原书 **全部编号条目**的定位表：编号 → 类型 → 标题 → 原文页。")
L.append("用法：")
L.append("- 查某条是什么：直接搜编号（如 `6.33`）。")
L.append("- 查哪条最要紧：见 `01-结果清单.md`（承重条目）。")
L.append("- 查依赖关系与主线：见 `02-论证地图.md`。")
L.append("")
L.append("编号体例：`类型 X.Y（标题）`，定理类陈述（含例、注）在章内连续，")
L.append("数量为 §2 的 56 条、§3 的 52 条、§4 的 27 条、§5 的 37 条、§6 的 40 条、§7 的 27 条，")
L.append("合计 239 条；§1 是导引，无编号陈述。")
L.append("")
L.append("**习题另有一套计数器**（`Exercise X.Y`，与陈述编号无关，§3 就有 47 道），")
L.append("单列在文末附录，不与陈述混排。")
L.append("")
L.append("## 一、编号陈述")
L.append("")
L.append("| 编号 | 类型 | 英文标题（原文括注） | 原文页 |")
L.append("|---|---|---|---|")
sec = None
for s in st:
    if s["sec"] != sec:
        sec = s["sec"]
        sub = [x for x in subs if x["sec"] == sec]
        span = f"（{sub[0]['title']} … {sub[-1]['title']}）" if sub else ""
        pg = f"p{sub[0]['page']:03d}" if sub else ""
        L.append(f"| **§{sec}** | | {span.replace('|', '/')} | {pg} |")
    ti = s["title"].replace("|", "/")
    L.append(f"| {s['key']} | {NAME.get(s['type'], s['type'])} | {ti} | p{s['page']:03d} |")
L.append("")
L.append(f"合计 {len(st)} 条陈述；小节 {len(subs)} 个。")
L.append("")
L.append("## 二、附录：习题")
L.append("")
L.append("原文习题自成一套编号，且**没有标题**。译文把每道题编号保留、题面照译；")
L.append("这部分不计入 239 条陈述，统计口径见 `00-速览.md`。")
L.append("")
L.append("| 编号 | 原文页 |")
L.append("|---|---|")
sec = None
for e in ex:
    if e["sec"] != sec:
        sec = e["sec"]
        cnt = sum(1 for x in ex if x["sec"] == sec)
        L.append(f"| **§{sec}**（{cnt} 道） | |")
    L.append(f"| 习题 {e['key'][1:]} | p{e['page']:03d} |")
L.append("")
L.append(f"合计 {len(ex)} 道习题。")

out = os.path.join(PROJ, "资料卡", "03-条款索引.md")
io.open(out, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("写入", out, "：陈述", len(st), "习题", len(ex), "小节", len(subs))
