# -*- coding: utf-8 -*-
r"""SY22-13 S3 论证地图 / 结构图 只读一致性检查。

检查：
  1. 02-论证地图.md 的节点表 Nxx、边表 Exx 的连续性与唯一性；
  2. 图是否为 DAG（Kahn），根/叶/可达性，拓扑序；
  3. 类型与线型统计；
  4. 与 资料卡/figs/结构图.tex 的节点定义、\draw 边端点、{Enn} 标签交叉核对。

只读，不写任何文件。用法：python 工程文件/work/s3_map_check.py
"""
from __future__ import annotations

import heapq
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "资料卡"
MAP = CARD / "02-论证地图.md"
TEX = CARD / "figs" / "结构图.tex"


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    text = read(MAP)
    lines = text.splitlines()
    nodes = []
    node_rows = {}
    edges = []
    edge_rows = {}
    for line in lines:
        m = re.match(r"^\|\s*(N\d+)\s*\|", line)
        if m:
            nid = m.group(1)
            nodes.append(nid)
            node_rows[nid] = line
            continue
        m = re.match(r"^\|\s*(E\d+)\s*\|\s*(N\d+)\s*→\s*(N\d+)\s*\|", line)
        if m:
            eid, a, b = m.group(1), m.group(2), m.group(3)
            edges.append((eid, a, b))
            edge_rows[eid] = line

    print("== 02-论证地图.md ==")
    print("nodes", len(nodes), "unique", len(set(nodes)), "first/last", nodes[0], nodes[-1])
    print("edges", len(edges), "unique ids", len(set(e[0] for e in edges)), "first/last", edges[0][0], edges[-1][0])
    ok_ids = nodes == [f"N{i:02d}" for i in range(1, len(nodes) + 1)]
    ok_eids = [e[0] for e in edges] == [f"E{i:02d}" for i in range(1, len(edges) + 1)]
    print("node ids continuous:", ok_ids, "edge ids continuous:", ok_eids)

    pairs = [(a, b) for _, a, b in edges]
    dup = [p for p, c in Counter(pairs).items() if c > 1]
    self_loops = [(eid, a, b) for eid, a, b in edges if a == b]
    print("duplicate pairs:", dup, "self-loops:", self_loops)
    print("all from<to:", all(int(a[1:]) < int(b[1:]) for _, a, b in edges))

    adj = {n: [] for n in nodes}
    indeg = Counter({n: 0 for n in nodes})
    outdeg = Counter({n: 0 for n in nodes})
    for eid, a, b in edges:
        adj[a].append((b, eid))
        indeg[b] += 1
        outdeg[a] += 1
    # Kahn with smallest node number first
    heap = [n for n in nodes if indeg[n] == 0]
    heapq.heapify(heap)
    deg = dict(indeg)
    topo = []
    while heap:
        n = heapq.heappop(heap)
        topo.append(n)
        for b, _ in sorted(adj[n]):
            deg[b] -= 1
            if deg[b] == 0:
                heapq.heappush(heap, b)
    print("DAG:", len(topo) == len(nodes), "Kahn popped", f"{len(topo)}/{len(nodes)}")
    print("topo:", ", ".join(topo))
    print("identity order is topo:", topo == nodes)
    roots = [n for n in nodes if indeg[n] == 0]
    leaves = [n for n in nodes if outdeg[n] == 0]
    print("roots", roots, "leaves", leaves)
    # reachability from roots
    seen = set()
    stack = list(roots)
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        stack.extend(b for b, _ in adj[n])
    print("reachable from roots", len(seen), "of", len(nodes), "unreachable", sorted(set(nodes) - seen))
    print("indeg sum", sum(indeg.values()), "outdeg sum", sum(outdeg.values()))

    # type counts from node rows (color token in the type column)
    colors = Counter()
    for n in nodes:
        m = re.search(r"／(灰|绿|红|蓝|紫)\s*\|", node_rows[n])
        colors[m.group(1) if m else "?"] += 1
    print("node type colors:", dict(colors))
    dashed = [e[0] for e in edges if "**虚线**" in edge_rows[e[0]]]
    print("dashed edges:", len(dashed), dashed, "solid", len(edges) - len(dashed))

    print("\n== 结构图.tex ==")
    if not TEX.exists():
        print("MISSING", TEX)
        return 1
    tex = read(TEX)
    tnodes = re.findall(r"\\node\[[^\]]*\]\s*\((N\d+)\)", tex)
    tex_pairs = []
    tex_edge_ids = []
    draw_matches = list(re.finditer(r"\\draw\[[^\]]*\](.*?);", tex, flags=re.S))
    for k, m in enumerate(draw_matches):
        body = m.group(1)
        ns = re.findall(r"N\d+", body)
        eids = re.findall(r"\{(E\d+)\}", body)
        if not eids:
            # Some long edges carry the label in a separate \node[elabel] right
            # after the \draw command (before the next \draw).
            nxt = draw_matches[k + 1].start() if k + 1 < len(draw_matches) else len(tex)
            tail = tex[m.end():nxt]
            eids = re.findall(r"\{(E\d+)\}", tail)
            if not eids:
                print("WARN draw without edge label:", ns)
                continue
            eids = eids[:1]
        if len(ns) < 2:
            print("WARN draw without 2 node endpoints:", eids, ns)
        tex_pairs.append((eids[0], ns[0], ns[-1]))
        tex_edge_ids.append(eids[0])
    print("tex node defs", len(tnodes), "unique", len(set(tnodes)), "match map:", set(tnodes) == set(nodes) and len(tnodes) == len(nodes))
    print("tex edge labels", len(tex_edge_ids), "unique", len(set(tex_edge_ids)), "match map:", set(tex_edge_ids) == set(e[0] for e in edges) and len(tex_edge_ids) == len(edges))
    print("tex edge pairs match map:", set(tex_pairs) == set(edges))
    if set(tnodes) != set(nodes):
        print(" node diff:", sorted(set(nodes) - set(tnodes)), sorted(set(tnodes) - set(nodes)))
    if set(tex_edge_ids) != set(e[0] for e in edges):
        print(" edge id diff:", sorted(set(e[0] for e in edges) - set(tex_edge_ids)), sorted(set(tex_edge_ids) - set(e[0] for e in edges)))
    if set(tex_pairs) != set(edges):
        print(" pair diff map-tex:", sorted(set(edges) - set(tex_pairs)), "tex-map:", sorted(set(tex_pairs) - set(edges)))
    # every node definition should carry a \npag{...}
    node_blocks = re.split(r"(?=\\node\[[^\]]*\]\s*\(N\d+\))", tex)
    missing_pag = []
    for b in node_blocks:
        m = re.match(r"\\node\[[^\]]*\]\s*\((N\d+)\)", b)
        if m and "\\npag{" not in b.split(";")[0]:
            missing_pag.append(m.group(1))
    print("node defs missing \\npag:", missing_pag)

    print("\n== overall ==")
    all_ok = (
        ok_ids and ok_eids and not dup and not self_loops and len(topo) == len(nodes)
        and set(tnodes) == set(nodes) and len(tnodes) == len(nodes)
        and set(tex_edge_ids) == set(e[0] for e in edges) and len(tex_edge_ids) == len(edges)
        and set(tex_pairs) == set(edges) and not missing_pag
    )
    print("ALL CHECKS PASS:", all_ok)
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
