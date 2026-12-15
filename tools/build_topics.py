#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数译站点：专题综述页 + 几何 Langlands 导航页 + 综述版本页 的构建器。

不要手改 site/：本模块由 tools/build_site.py 在「许可」页之后、
「爬虫发现层（sitemap/llms.txt）」之前调用，因此这里写出的页面
会被 build_site.py 的 os.walk 自动收进 sitemap.xml / llms.txt。

用法（build_site.py 内部）：

    from build_topics import build_topics
    build_topics(ROOT, out, projs, reg, page, write_page)

- ROOT: 仓库根
- out:  site 输出目录
- projs: build_site.py 的工程列表（id/dir/cn/orig/author/level/kind/release/risk/tex/files/...）
- reg:   RELEASE_REGISTER.csv 解析结果（本模块暂未使用，保留接口）
- page / write_page: build_site.py 的页面模板函数
"""
import glob
import html
import importlib.util
import io
import json
import os
import re
import shutil
import sys
import urllib.parse

GH = "https://github.com/lzxsusy/mathtranslate"
ARXIV = "https://arxiv.org/abs/"
GL_DIR = "datasets/encyclopedia/pages"
VERSIONS_FILE = "VERSIONS.json"
GL_SLUG = "geometric-langlands"
PHYS_SLUG = "geometric-langlands-physics"
# 与数学版综述并排、直接渲染到 site/gl/ 的长篇综述（不写入 topics/）
GL_REVIEW_SLUGS = (GL_SLUG, PHYS_SLUG)
# 物理版综述成品 PDF 的页数（v1.0.0，2026-12-15）；图版数从正文 ![..] 自动统计
PHYS_PAGES = 207
# 站点上已有渲染页的百科 topic（新增 topic 页时同步这里，以便 md 互链改写）
TOPIC_SLUGS = ("geometric-langlands", "geometric-langlands-physics", "kapustin-witten", "langlands-program")
# 与几何 Langlands 直接相关、但不在 SY02 主线里的工程由 _meta/gl_taxonomy.json 决定，
# 这里只保留历史默认值，供 taxonomy 缺失时兜底。
GL_EXTRA = ("SY01-07", "SY05-25", "SY03-20", "SY99-02")
# 资料卡集（用于专题页统计）
GL_CARD_SETS = ("benzvi_glc", "glc", "glc1", "kw06", "raskin_glc", "sy0246", "frenkel09")

# 五部曲与正特征论文（2024–2025），外部 arXiv 原文
FIVE_PAPERS = [
    ("GLC I", "Proof of the geometric Langlands conjecture I: construction of the functor",
     "Gaitsgory–Raskin", "2405.03599"),
    ("GLC II", "Proof of the geometric Langlands conjecture II: Kac–Moody localization and the FLE",
     "Arinkin–Beraldo–Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum", "2405.03648"),
    ("GLC III", "Proof of the geometric Langlands conjecture III: compatibility with parabolic induction",
     "Campbell–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum", "2409.07051"),
    ("GLC IV", "Proof of the geometric Langlands conjecture IV: ambidexterity",
     "Arinkin–Beraldo–Chen–Færgeman–Gaitsgory–Lin–Raskin–Rozenblyum", "2409.08670"),
    ("GLC V", "Proof of the geometric Langlands conjecture V: the multiplicity one theorem",
     "Gaitsgory–Raskin", "2409.09856"),
    ("char p", "Geometric Langlands in positive characteristic from characteristic zero",
     "Gaitsgory–Raskin", "2508.02237"),
]

# 专题页的分类主数据（唯一事实源）。渲染时按 sides → groups → items 走；
# 工程是否已经入 git 由 build_site.py 的 projs（git ls-files）决定，分类表本身
# 也收尚未入库的工程，它们会渲染成「待入库」行。
GL_TAXONOMY = os.path.join("_meta", "gl_taxonomy.json")


def _load_taxonomy(root):
    with io.open(os.path.join(root, GL_TAXONOMY), encoding="utf-8") as f:
        return json.load(f)


def _taxonomy_count(tax):
    return sum(len(g["items"]) for s in tax["sides"] for g in s["groups"])

DOC_STYLE = """<style>
.doc{max-width:960px}
.doc h1{font-size:25px;line-height:1.35;margin:8px 0 14px;color:#fff}
.doc h2{font-size:19px;line-height:1.4;margin:38px 0 12px;padding-left:11px;border-left:3px solid var(--accent)}
.doc h3{font-size:16px;margin:26px 0 8px;color:#e6eefb}
.doc h4{font-size:14.5px;margin:20px 0 6px;color:#cfe0ff}
.doc p{margin:9px 0;line-height:1.85}
.doc ul,.doc ol{margin:9px 0;padding-left:22px}
.doc li{margin:5px 0;line-height:1.8}
.doc blockquote{margin:12px 0;padding:6px 16px;color:#b9c8e6;background:rgba(77,124,254,.08);
  border-left:3px solid rgba(77,124,254,.5);border-radius:0 10px 10px 0}
.doc table{margin:14px 0;font-size:13.5px}
.doc pre{background:#0e1524;border:1px solid var(--line);border-radius:12px;padding:12px 15px;
  overflow:auto;line-height:1.55}
.doc pre code{background:none;border:none;padding:0;font-size:12.5px;color:#cfe0ff}
.doc img{display:block;max-width:100%;max-height:70vh;width:auto;height:auto;margin:18px auto 6px;padding:10px;
  background:#0b1220;border:1px solid var(--line);border-radius:14px}
.doc p:has(> img){text-align:center;margin:18px 0 2px}
.doc p:has(> img) + p em{display:block;color:var(--txt3);font-size:12.5px;text-align:center;
  margin:0 0 16px;font-style:normal}
.doc code.m{color:#cfe0ff}
.doc .mathblk{overflow:auto;padding:2px 0}
.doc hr{border:none;border-top:1px solid var(--line);margin:26px 0}
.doc a{color:#8fb4ff}
.doc .mmnote{color:var(--txt3);font-size:12px;margin:6px 0 0}
.anchors{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 4px}
.anchors a{padding:4px 11px;border:1px solid var(--line);border-radius:99px;font-size:12.5px;
  background:var(--panel);color:#cfe0ff;text-decoration:none}
.anchors a:hover{border-color:var(--accent)}
</style>"""

MATHJAX_HEAD = """<script>window.MathJax={tex:{inlineMath:[["\\\\(","\\\\)"]],displayMath:[["\\\\[","\\\\]"]]},
options:{skipHtmlTags:["script","noscript","style","textarea","pre","code"]}};</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>"""

DOC_HEAD = DOC_STYLE + MATHJAX_HEAD


def _esc(s, quote=False):
    return html.escape("" if s is None else str(s), quote=quote)


def _strip_md(s):
    """去掉摘要/标题里常见的 markdown 记号，用于 meta description。"""
    s = s or ""
    s = re.sub(r"```.*?```", " ", s, flags=re.S)
    s = re.sub(r"[*_`#>]+", "", s)
    s = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


# ---------------------------------------------------------------- markdown

def _load_md2html(root):
    path = os.path.join(root, "tools", "md2html.py")
    spec = importlib.util.spec_from_file_location("_shuyi_md2html", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_FENCE_RE = re.compile(r"^```[^\n]*\n.*?^```[ \t]*$", re.S | re.M)
_LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")


def _github_url(path, frag=""):
    path = path.strip()
    while path.startswith("../"):
        path = path[3:]
    while path.startswith("./"):
        path = path[2:]
    if not path:
        return ""
    is_file = bool(re.search(
        r"\.(pdf|md|tex|txt|json|jsonl|csv|tsv|py|png|jpe?g|svg|zip|ya?ml|bib|html?)$",
        path, re.I))
    kind = "blob" if is_file else "tree"
    url = "%s/%s/master/%s" % (GH, kind, urllib.parse.quote(path, safe="/"))
    if frag:
        url += "#" + frag
    return url


def _render_markdown(md, md2html, loc="gl"):
    """把百科 topic 页的 markdown 渲染为站点 HTML（含公式、资料卡宏、仓库链接）。

    loc 指出当前页面在站点里的位置（"gl" 或 "topics"），用于把 markdown 里
    指向其它 topic 页的相对链接（如 `kapustin-witten.md`）改写成站点页面链接。
    """
    md = md or ""
    fences = []

    def stash_fence(m):
        fences.append(m.group(0))
        return "@@FENCE%d@@" % (len(fences) - 1)

    md = _FENCE_RE.sub(stash_fence, md)

    blocks = []

    def stash_block(m):
        blocks.append(m.group(1))
        return "@@DMATH%d@@" % (len(blocks) - 1)

    md = re.sub(r"\$\$(.+?)\$\$", stash_block, md, flags=re.S)
    md = re.sub(r"\\\[(.+?)\\\]", stash_block, md, flags=re.S)

    inlines = []

    def stash_inline(m):
        inlines.append(m.group(1))
        return "@@IMATH%d@@" % (len(inlines) - 1)

    md = re.sub(r"\$([^$\n]+)\$", stash_inline, md)

    md = re.sub(r"\{\{card:([^}\s]+)\}\}",
                lambda m: "[〔资料卡 %s〕](../cards/index.html)" % m.group(1), md)
    md = re.sub(r"\{\{entry:([^}\s]+)\}\}", lambda m: "`%s`" % m.group(1), md)

    imgs = []  # (src, 已做属性转义的 alt)

    def stash_img(m):
        # 图片先整体占位、等 md2html 之后再还原：alt 里的行内公式还原成纯 TeX
        # 文本并做属性转义，避免把 <span class="math"> 插进 alt="…" 破坏标签。
        alt = re.sub(r"@@IMATH(\d+)@@",
                     lambda mm: "$%s$" % inlines[int(mm.group(1))], m.group(1))
        src = m.group(2)
        if loc == "gl":
            src = src.replace("../assets/", "assets/", 1)
        else:
            src = src.replace("../assets/", "../gl/assets/", 1)
        imgs.append((src, html.escape(alt, quote=True)))
        return "@@IMG%d@@" % (len(imgs) - 1)

    md = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", stash_img, md)

    def fix_link(m):
        label, href = m.group(1), m.group(2)
        if href.startswith(("http://", "https://", "#", "mailto:", "/", "@@")):
            return m.group(0)
        # 站点内部链接（资料卡入口等）原样保留
        if href.startswith(("../cards/", "../p/", "../index", "../terms", "../corpus")):
            return m.group(0)
        base, _, frag = href.partition("#")
        # 指向其它 topic 页的 markdown 链接：改写成站点页面
        slugm = re.match(r"^(?:\.{2}/)*(?:datasets/encyclopedia/pages/)?([a-z0-9-]+)\.md$", base)
        if slugm and slugm.group(1) in TOPIC_SLUGS:
            slug = slugm.group(1)
            if slug in GL_REVIEW_SLUGS:
                # 两篇长篇综述都渲染在 gl/ 下：gl 页内互链用同目录文件名，其它页用 ../gl/…
                site_href = (slug + ".html") if loc == "gl" else ("../gl/%s.html" % slug)
            elif loc == "topics":
                site_href = slug + ".html"
            else:
                site_href = "../topics/%s.html" % slug
            return "[%s](%s%s)" % (label, site_href, ("#" + frag) if frag else "")
        url = _github_url(base, frag)
        if not url:
            return m.group(0)
        return "[%s](%s)" % (label, url)

    md = _LINK_RE.sub(fix_link, md)

    for i, f in enumerate(fences):
        md = md.replace("@@FENCE%d@@" % i, f)

    htm = md2html.convert(md)

    for i, (src, alt) in enumerate(imgs):
        htm = htm.replace("@@IMG%d@@" % i,
                          '<img src="%s" alt="%s" loading="lazy">' % (_esc(src, quote=True), alt))

    used_ids = {}

    def heading_id(m):
        lvl, inner = m.group(1), m.group(2)
        text = re.sub(r"<[^>]+>", "", inner)
        # 只有二级标题「## §N」才用 sN 锚点；三级标题里提到「向 §4 的接口」等走普通 slug
        mm = re.search(r"§\s*(\d+)(?:\s*\.\s*(\d+))?", text) if lvl == "2" else None
        if mm:
            sid = "s%s%s" % (mm.group(1), ("-" + mm.group(2)) if mm.group(2) else "")
        else:
            # 只有二级标题「## 附录 X」才用 appendix-x 锚点；「### 附录 D–F 小结」等保持普通 slug
            am = re.match(r"\s*附录\s*([A-Fa-f])(?![A-Za-z0-9])", text) if lvl == "2" else None
            if am:
                sid = "appendix-" + am.group(1).lower()
            else:
                sid = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "-", text).strip("-")[:60] or "section"
        # 同名标题（如各章「本章小结与易错点」、含 §4 的三级标题）去重；首次出现保留原名
        if sid in used_ids:
            used_ids[sid] += 1
            sid = "%s-%d" % (sid, used_ids[sid])
        else:
            used_ids[sid] = 1
        return '<h%s id="%s">%s</h%s>' % (lvl, sid, inner, lvl)

    htm = re.sub(r"<h([1-6])>(.*?)</h\1>", heading_id, htm)

    for i, x in enumerate(inlines):
        htm = htm.replace("@@IMATH%d@@" % i,
                          '<span class="math">\\(%s\\)</span>' % _esc(x))
    for i, x in enumerate(blocks):
        htm = htm.replace("@@DMATH%d@@" % i,
                          '<div class="mathblk">\\[%s\\]</div>' % _esc(x.strip()))

    # mermaid 图源码：静态站点不执行脚本，明确提示“下面是图源码”
    def mm(m):
        return ('<p class="mmnote">▼ mermaid 图源码（静态站点不渲染图形；可粘贴到 mermaid 工具查看）</p>'
                '<pre><code class="language-mermaid">%s</code></pre>' % m.group(1))
    htm = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>', mm, htm, flags=re.S)
    return htm


# ---------------------------------------------------------------- front matter

_LIST_FIELDS = ("aliases", "related", "entries", "parents", "reviewed_by")


def _split_front_matter(md):
    if not md.startswith("---"):
        return {}, md
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?", md, re.S)
    if not m:
        return {}, md
    fm, cur = {}, None
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        if line.startswith(("  - ", "- ")) and cur:
            fm.setdefault(cur, []).append(line.split("- ", 1)[1].strip())
            continue
        mm = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if mm:
            cur = mm.group(1)
            val = mm.group(2).strip()
            if val:
                fm[cur] = val
                cur = None
            else:
                fm[cur] = []
    return fm, md[m.end():]


def _first_paragraph(body):
    for line in body.splitlines():
        line = line.strip()
        if line and not line.startswith(("#", "|", ">", "```", "-", "!", "[", "{{")):
            return _strip_md(line)
    return ""


# ---------------------------------------------------------------- data

def _read_versions(root):
    path = os.path.join(root, GL_DIR, "versions", VERSIONS_FILE)
    if not os.path.exists(path):
        return {}
    with io.open(path, encoding="utf-8") as f:
        return json.load(f)


def _card_count(root):
    total = 0
    for name in GL_CARD_SETS:
        total += len(glob.glob(os.path.join(root, "datasets", name, "cards", "**", "*.json"),
                              recursive=True))
    return total


def _gl_projects(projs, ids=None):
    if ids is None:
        keep = set(GL_EXTRA)
        out = [p for p in projs if p["id"].startswith("SY02") or p["id"] in keep]
    else:
        out = [p for p in projs if p["id"] in ids]
    out.sort(key=lambda p: p["id"])
    return out


def _pill(text, level=None):
    t = text or ""
    if level:
        cls = "a" if level == "A" else ("c" if level == "C" else "b")
        return '<span class="pill %s">%s</span>' % (cls, _esc(level + " 级"))
    if "随仓" in t:
        return '<span class="pill a">%s</span>' % _esc(t)
    if "不公开" in t and "申请" not in t:
        return '<span class="pill c">%s</span>' % _esc(t)
    return '<span class="pill b">%s</span>' % _esc(t)


def _proj_row(p, note=""):
    pid = p["id"]
    detail = "../p/%s.html" % pid
    cn = _esc(p["cn"])
    sub = " · ".join(x for x in (_strip_md(p["orig"]), _strip_md(p["author"])) if x)
    if note:
        sub = (sub + " · " if sub else "") + note
    src = _github_url("08_source_code/%s/" % p["dir"], "")
    src_txt = "tex×%d" % p["tex"] if p["tex"] else "无 tex"
    if p["files"]:
        src_txt += " · %d 文件" % p["files"]
    return (
        '<tr><td style="white-space:nowrap"><a href="%s">%s</a></td>'
        '<td><b>%s</b><div class="meta" style="color:var(--txt3);font-size:12px">%s</div></td>'
        '<td>%s</td>'
        '<td><a href="%s" title="GitHub 源码目录">%s</a></td>'
        '<td>%s</td></tr>'
        % (detail, _esc(pid), cn, _esc(sub[:220]),
           _esc(p["kind"] or ""), src or detail, _esc(src_txt),
           _pill(p["release"]))
    )


def _proj_row_pending(pid, title, note=""):
    """尚未入库的工程：给编号与题名，不生成详情页/源码链接。"""
    return (
        '<tr><td style="white-space:nowrap"><span class="meta" style="color:var(--txt3)">%s</span></td>'
        '<td><b>%s</b><div class="meta" style="color:var(--txt3);font-size:12px">%s</div></td>'
        '<td>—</td><td>—</td><td><span class="pill b">待入库</span></td></tr>'
        % (_esc(pid), _esc(title), _esc(note))
    )


def _proj_table_head():
    return ('<table><tr><th>编号</th><th>题名 / 底本</th><th>底本类型</th>'
            '<th>源码（GitHub）</th><th>成品发布</th></tr>')


def _proj_table(projs):
    return _proj_table_head() + "".join(_proj_row(p) for p in projs) + "</table>"


# ---------------------------------------------------------------- pages

def _render_topic(root, relpath, md2html, banner="", loc="gl"):
    with io.open(os.path.join(root, relpath), encoding="utf-8") as f:
        md = f.read()
    fm, body = _split_front_matter(md)
    title = fm.get("title") or os.path.basename(relpath)[:-3]
    desc = _strip_md(fm.get("note") or "") or _first_paragraph(body) or title
    html_body = _render_markdown(body, md2html, loc=loc)
    if banner:
        html_body = ('<div class="card"><div class="meta">%s</div></div>' % _esc(banner)) + html_body
    return fm, title, desc[:240], '<article class="doc">%s</article>' % html_body


def _hub_body(root, projs, versions_doc, phys_fm=None, phys_figs=0):
    current = ((versions_doc.get("versions") or [{}])[0])
    phys_fm = phys_fm or {}
    phys_version = phys_fm.get("version") or ""
    phys_status = phys_fm.get("status") or ""
    phys_date = phys_fm.get("updated") or phys_fm.get("date") or ""
    tax = _load_taxonomy(root)
    tax_ids = set(it["id"] for s in tax["sides"] for g in s["groups"] for it in g["items"])
    gl = _gl_projects(projs, tax_ids)
    n_total = _taxonomy_count(tax)
    n_cards = _card_count(root)

    # 两篇并排的长篇综述卡片（数学版 + 物理版）
    review_cards = (
        '<a class="tcard" href="geometric-langlands.html"><h3>数学版 · 几何 Langlands 纲领：综述与导航</h3>'
        '<div class="en">Geometric Langlands · v%s · %s</div>'
        '<div class="cnt">§0 导读 → §1 罗塞塔石碑 → §2 现代陈述 → §3 2024 五部曲 → §4 物理侧 → §5 展望 · 附录 A–F · 定理级引用</div></a>'
        '<a class="tcard" href="geometric-langlands-physics.html"><h3>物理版 · 规范场论与几何 Langlands 纲领：物理进路综述</h3>'
        '<div class="en">Gauge Theory &amp; Geometric Langlands · v%s · %s</div>'
        '<div class="cnt">%d 页 · %d 张图版 · §0–§11 + 附录 A–F · 从 4d N=4 SYM 的 S-对偶到 D-模与 Hecke 特征层</div></a>'
        % (_esc(current.get("version", "")), _esc(current.get("status", "") or "—"),
           _esc(phys_version), _esc(phys_status or "—"), PHYS_PAGES, phys_figs)
    )

    # 阅读路线（数学版）
    routes = [
        ("15 分钟", "只读 §0 导读与 §2 主定理", [("§0 导读", "#s0"), ("§2 主定理", "#s2")]),
        ("两小时", "§1 罗塞塔石碑 → §2 现代陈述", [("§1", "#s1"), ("§2", "#s2")]),
        ("一天", "加上 §3 五部曲的 10 步论证地图", [("§3", "#s3")]),
        ("一周", "§4 物理侧与 §5 展望，再回 §2 重读陈述", [("§4", "#s4"), ("§5", "#s5")]),
    ]
    route_rows = "".join(
        "<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>"
        % (_esc(a), _esc(b), " ".join('<a href="geometric-langlands.html%s">%s</a>' % (h, _esc(l))
                                      for l, h in links))
        for a, b, links in routes)

    # 版本表（数学版；物理版 v1.0.0 只有一版）
    vrows = []
    for v in (versions_doc.get("versions") or []):
        file_stem = v["file"][:-3] if v["file"].endswith(".md") else v["file"]
        is_cur = v.get("version") == current.get("version")
        href = "geometric-langlands.html" if is_cur else (file_stem + ".html")
        status = v.get("status") or ""
        if status == "reviewed":
            pill = '<span class="pill a">reviewed</span>'
        elif status == "draft":
            pill = '<span class="pill c">draft</span>'
        else:
            pill = '<span class="pill b">%s</span>' % _esc(status)
        vrows.append(
            "<tr><td><b>v%s</b></td><td>%s</td><td>%s</td><td>%s</td><td><a href=\"%s\">%s →</a></td></tr>"
            % (_esc(v.get("version")), _esc(v.get("date")), pill,
               _esc(v.get("label")), href,
               "当前版" if is_cur else "版本快照"))

    # 五部曲原始文献
    paper_rows = "".join(
        '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td><a href="%s%s">arXiv:%s</a></td></tr>'
        % (_esc(tag), _esc(title), _esc(authors), ARXIV, aid, _esc(aid))
        for tag, title, authors, aid in FIVE_PAPERS)

    # 工程分组：分类来自 _meta/gl_taxonomy.json（数学侧 / 物理侧 / 跨侧）
    by_id = {p["id"]: p for p in gl}
    covered = set()
    side_blocks = []
    for side in tax["sides"]:
        blocks = []
        n_items = 0
        n_pending = 0
        for g in side["groups"]:
            rows = []
            for it in g["items"]:
                pid = it["id"]
                covered.add(pid)
                p = by_id.get(pid)
                note = it.get("note", "")
                if p is not None:
                    rows.append(_proj_row(p, note))
                else:
                    n_pending += 1
                    rows.append(_proj_row_pending(pid, it.get("title", pid), note))
            n_items += len(rows)
            blocks.append(
                '<h4 style="font-size:15px;color:#dbe8ff;margin:24px 0 4px">%s · %s</h4>\n'
                '<p class="meta" style="color:var(--txt3);font-size:12.5px;margin:4px 0 8px">%s</p>\n'
                '%s%s</table>'
                % (_esc(g["id"]), _esc(g["name"]), _esc(g.get("intro", "")),
                   _proj_table_head(), "".join(rows)))
        cnt = "%d 部" % n_items + ("（%d 部待入库）" % n_pending if n_pending else "")
        side_blocks.append(
            '<h3 style="margin-top:32px;color:#fff">%s <span class="meta" '
            'style="color:var(--txt3);font-size:13px;font-weight:400">%s</span></h3>\n'
            '<p class="meta" style="color:var(--txt3);font-size:12.5px">%s</p>\n%s'
            % (_esc(side["name"]), cnt, _esc(side.get("intro", "")), "\n".join(blocks)))
    rest = [p for p in gl if p["id"] not in covered]
    if rest:
        sys.stderr.write("[gl] %d 个工程未归入 _meta/gl_taxonomy.json：%s\n"
                         % (len(rest), ", ".join(p["id"] for p in rest)))
        side_blocks.append(
            '<h3 style="margin-top:32px;color:#fff">未归类 <span class="meta" '
            'style="color:var(--txt3);font-size:13px;font-weight:400">%d 部</span></h3>\n'
            '<p class="meta" style="color:var(--txt3);font-size:12.5px">'
            '这些工程还没有在 <code>_meta/gl_taxonomy.json</code> 里分类。</p>\n%s'
            % (len(rest), _proj_table(rest)))
    groups_html = "\n".join(side_blocks)

    body = """
<h1>几何 Langlands 纲领 · 专题导航</h1>
<p class="lead">这是一个<strong>无需任何插件</strong>的专题入口：顶部并排放着两篇长篇中文综述——
<b>数学版</b>《几何 Langlands 纲领：综述与导航》（v%s）与<b>物理版</b>《规范场论与几何 Langlands 纲领：物理进路综述》（v%s，%d 页 · %d 张图版）——
再顺着综述里的〔…〕出处标记与〔资料卡 …〕链接跳到已译文献、源码目录与资料卡。
所有页面都是普通 HTML，打开网页即可阅读；要编译或二次加工时再取仓库源码。</p>
<p class="meta" style="color:var(--txt3);font-size:12.5px">不想开网页时，仓库根目录
<a href="https://github.com/lzxsusy/mathtranslate/blob/master/GL-INDEX.md">GL-INDEX.md</a> 是同一套索引的纯 Markdown 版，AtomGit / GitHub 的仓库网页可直接渲染阅读。</p>

<h2 class="sec">两篇长篇综述</h2>
<div class="themes">%s</div>

<div class="stats">
<div class="stat"><b>2</b><span>篇长篇综述（数学版 + 物理版）</span></div>
<div class="stat"><b>%d</b><span>个数学版综述版本</span></div>
<div class="stat"><b>%d</b><span>部相关译注工程</span></div>
<div class="stat"><b>%d</b><span>张相关资料卡</span></div>
<div class="stat"><b>%d</b><span>篇证明原始论文（arXiv）</span></div>
</div>

<h2 class="sec">先读哪条路</h2>
<p>数学版按时间预算选一条；链接直接跳到数学版综述的对应小节。物理版按读者背景给出三条路线（物理研究生 / 数学背景 / 研究入门），见
<a href="geometric-langlands-physics.html#appendix-c">物理版附录 C 阅读路线</a>；想先看结论，可直接读
<a href="geometric-langlands-physics.html#s0">§0 导读与约定</a> 与
<a href="geometric-langlands-physics.html#s10">§10 2021 解析形式、2024 数学证明与物理的地位</a>。</p>
<table><tr><th>预算</th><th>读什么</th><th>直达</th></tr>%s</table>

<h2 class="sec">数学版综述版本</h2>
<p>数学版当前版是 v%s（%s）。旧版完整保留，可随时回看；以后出新版会自动出现在这张表里。物理版当前为 v%s（%s，status: %s），暂无历史版本，正文即上方「物理版」卡片。</p>
<table><tr><th>版本</th><th>日期</th><th>状态</th><th>说明</th><th>入口</th></tr>%s</table>
<p class="meta" style="color:var(--txt3);font-size:12.5px">版本规则见仓库
<a href="%s">datasets/encyclopedia/pages/versions/VERSIONS.md</a>；
机器可读清单 <a href="%s">VERSIONS.json</a>。</p>

<h2 class="sec">已译文献（按学科与主题分组）</h2>
<p>先按<b>数学侧 / 物理侧 / 跨侧</b>分开，再按主题细分组；分类口径写在
<code>_meta/gl_taxonomy.json</code>，逐条说明见 <code>04_playbook/34_几何Langlands资料分类_v1.md</code>。
<b>源码</b>列直达 GitHub 上的 <code>08_source_code/&lt;目录&gt;/</code>；<b>成品发布</b>列说明中译成品是否随仓公开。
标「待入库」的工程已经翻译、尚未提交进仓库，先列出来免得重复劳动；点编号进入工程详情页。</p>
%s

<h2 class="sec">证明的原始文献（arXiv，本站未翻译）</h2>
<table><tr><th>论文</th><th>标题</th><th>作者</th><th>链接</th></tr>%s</table>
<p class="meta" style="color:var(--txt3);font-size:12.5px">综述 §3 按这条证明线组织；五篇之间的分工与依赖见 §0.4 与附录 E。</p>

<h2 class="sec">怎么用这个站点</h2>
<ol>
<li><b>读综述</b>：数学版打开 <a href="geometric-langlands.html">当前版</a>；物理版打开 <a href="geometric-langlands-physics.html">物理进路综述</a>（%d 页 · %d 张图版）。两篇都按「本节回答」或「主要结论」开篇，并给出易错点提示。</li>
<li><b>查引用</b>：正文里的〔简称 编号/节, 页码〕是出处；简称表与页码基准见综述 §0.5 与附录 C。
有编号的定理/定义给编号，BZ26 这类无编号综述给节 + 页码。</li>
<li><b>读文献</b>：点工程编号进 <code>../p/SY02-xx.html</code>；成品不公开的工程仍能看到底本信息与源码目录。</li>
<li><b>取源码</b>：工程详情页的「源码」链接到 GitHub；本地仓库路径是 <code>08_source_code/&lt;工程目录&gt;/</code>。</li>
<li><b>查术语与卡片</b>：术语表在 <a href="../terms.html">术语</a>，资料卡总入口在 <a href="../cards/index.html">资料卡</a>。</li>
<li><b>给机器读</b>：<a href="../llms.txt">llms.txt</a>、<a href="../llms-full.txt">llms-full.txt</a>；目录数据在
<a href="../catalog.json">catalog.json</a>。</li>
</ol>

<h2 class="sec">其它入口</h2>
<div class="themes">
<a class="tcard" href="../topics/index.html"><h3>全部专题页</h3><div class="en">Encyclopedia topics</div>
<div class="cnt">百科 topic 页的渲染版本（含两篇长篇综述入口）</div></a>
<a class="tcard" href="../p/index.html"><h3>工程总表</h3><div class="en">All projects</div>
<div class="cnt">全部译注工程，可搜索</div></a>
<a class="tcard" href="../plan.html"><h3>每日翻译计划</h3><div class="en">Daily translation plan</div>
<div class="cnt">几何 Langlands 讲座清点与队列</div></a>
<a class="tcard" href="../index.html"><h3>回到总览</h3><div class="en">Shuyi home</div>
<div class="cnt">语料库规模与主线</div></a>
</div>
""" % (
        _esc(current.get("version", "")), _esc(phys_version), PHYS_PAGES, phys_figs,
        review_cards,
        len(versions_doc.get("versions") or []), n_total, n_cards, len(FIVE_PAPERS),
        route_rows,
        _esc(current.get("version")), _esc(current.get("date")),
        _esc(phys_version), _esc(phys_date), _esc(phys_status or "—"), "".join(vrows),
        _gh("datasets/encyclopedia/pages/versions/VERSIONS.md"),
        _gh("datasets/encyclopedia/pages/versions/VERSIONS.json"),
        groups_html, paper_rows,
        PHYS_PAGES, phys_figs,
    )
    return body


def _gh(path):
    return "%s/blob/master/%s" % (GH, urllib.parse.quote(path, safe="/"))


def build_topics(root, out, projs, reg, page, write_page):
    md2html = _load_md2html(root)
    pages_dir = os.path.join(root, GL_DIR)
    versions_doc = _read_versions(root)
    current = (versions_doc.get("versions") or [{}])[0]

    # 综述配图：源文件放在 datasets/encyclopedia/assets/，构建时复制到站点。
    assets_src = os.path.join(os.path.dirname(pages_dir), "assets")
    if os.path.isdir(assets_src):
        dest = os.path.join(out, "gl", "assets")
        os.makedirs(dest, exist_ok=True)
        for fn in os.listdir(assets_src):
            src = os.path.join(assets_src, fn)
            if os.path.isfile(src):
                shutil.copy2(src, os.path.join(dest, fn))

    # ---- 1. 两篇并排的长篇综述：数学版（canonical + 版本快照）与物理版 ----
    fm, title, desc, doc_html = _render_topic(root, os.path.join(GL_DIR, GL_SLUG + ".md"), md2html)
    write_page(out, "gl/%s.html" % GL_SLUG, title, doc_html, depth=1, desc=desc,
               extra_head=DOC_HEAD)

    # 物理进路综述：与数学版并排放在 site/gl/ 下；正文里的 ../assets/glp-*.jpg
    # 由 loc="gl" 改写为 assets/glp-*.jpg（资产已在上方从 datasets/encyclopedia/assets 复制）。
    phys_fm, phys_title, phys_desc, phys_html = _render_topic(
        root, os.path.join(GL_DIR, PHYS_SLUG + ".md"), md2html, loc="gl")
    write_page(out, "gl/%s.html" % PHYS_SLUG, phys_title, phys_html, depth=1, desc=phys_desc,
               extra_head=DOC_HEAD)
    phys_figs = phys_html.count("<img ")

    for v in (versions_doc.get("versions") or []):
        rel = os.path.join(GL_DIR, "versions", v["file"])
        if not os.path.exists(os.path.join(root, rel)):
            continue
        stem = v["file"][:-3] if v["file"].endswith(".md") else v["file"]
        banner = ("历史版本 v%s（%s，%s）——最新版请看「当前版」。本页是完整快照，保留当时的内容与编号。"
                  % (v.get("version"), v.get("date"), v.get("label")))
        vfm, vtitle, vdesc, vhtml = _render_topic(root, rel, md2html, banner=banner)
        write_page(out, "gl/%s.html" % stem, "%s（v%s 快照）" % (vtitle, v.get("version")),
                   vhtml, depth=1, desc=vdesc, extra_head=DOC_HEAD)

    # ---- 2. 专题导航页 ----
    body = _hub_body(root, projs, versions_doc, phys_fm, phys_figs)
    write_page(out, "gl/index.html", "几何 Langlands 纲领 · 专题导航", body, depth=1,
               desc="几何 Langlands 纲领专题入口：数学版与物理版两篇长篇中文综述（数学版 v%s、"
                    "物理版 v%s）、已译文献与源码索引、综述历史版本，无需插件直接浏览。"
                    % (current.get("version", ""), phys_fm.get("version", "")),
               extra_head=DOC_HEAD)

    # ---- 3. 其它百科 topic 页（两篇长篇综述已渲染在 gl/，这里只列入口，不重复写 topics 页） ----
    topics = []
    for fn in sorted(os.listdir(pages_dir)):
        if not fn.endswith(".md"):
            continue
        slug = fn[:-3]
        if slug in GL_REVIEW_SLUGS:
            with io.open(os.path.join(pages_dir, fn), encoding="utf-8") as f:
                tfm, tbody_md = _split_front_matter(f.read())
            ttitle = tfm.get("title") or slug
            tdesc = _strip_md(tfm.get("note") or "") or _first_paragraph(tbody_md) or ttitle
            href = "../gl/%s.html" % slug
        else:
            tfm, ttitle, tdesc, thtml = _render_topic(root, os.path.join(GL_DIR, fn), md2html,
                                                      loc="topics")
            write_page(out, "topics/%s.html" % slug, ttitle, thtml, depth=1, desc=tdesc,
                       extra_head=DOC_HEAD)
            href = "%s.html" % slug
        topics.append((href, ttitle, _strip_md(tfm.get("note") or "") or tdesc,
                       tfm.get("version", ""), tfm.get("status", "")))

    trows = "".join(
        '<tr><td><a href="%s"><b>%s</b></a></td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (href, _esc(ttitle), _esc(tdesc[:200]),
           _esc(("v" + ver) if ver else ""),
           '<span class="pill a">reviewed</span>' if st == "reviewed"
           else '<span class="pill c">%s</span>' % _esc(st or ""))
        for href, ttitle, tdesc, ver, st in topics)
    tbody = """
<h1>专题页 · Encyclopedia topics</h1>
<p class="lead">百科 topic 页的静态渲染版本。每个页面是一篇自足的专题综述/导航，
用〔…〕标出处、用〔资料卡 …〕链到资料卡；全部无需插件。</p>
<p class="meta" style="color:var(--txt3);font-size:12.5px">两篇长篇综述（数学版与物理版）的正文在
<code>../gl/</code> 下并排展示；本表只给直达入口，不重复生成 topics 页。</p>
<table><tr><th>专题</th><th>说明</th><th>版本</th><th>状态</th></tr>%s</table>
<p class="meta" style="color:var(--txt3);font-size:12.5px">
原始 markdown 在仓库 <a href="%s">datasets/encyclopedia/pages/</a>；版本规则见
<a href="%s">VERSIONS.md</a>。</p>
""" % (trows, _gh(GL_DIR + "/"), _gh(GL_DIR + "/versions/VERSIONS.md"))
    write_page(out, "topics/index.html", "专题页 · Encyclopedia topics", tbody, depth=1,
               desc="数译百科专题页：数学版与物理版几何 Langlands 长篇综述、Kapustin–Witten、Langlands 纲领等长文的静态渲染版。",
               extra_head=DOC_HEAD)

    return {
        "gl_page": "gl/%s.html" % GL_SLUG,
        "phys_page": "gl/%s.html" % PHYS_SLUG,
        "gl_hub": "gl/index.html",
        "gl_versions": sum(1 for v in (versions_doc.get("versions") or [])
                           if os.path.exists(os.path.join(root, GL_DIR, "versions", v["file"]))),
        "topics": len(topics),
    }
