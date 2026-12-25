# plugins/ — dsh-kb 插件分发

`dsh-kb` 是本仓库配套的 DeepSeek Harness 插件：**把数译的四层语料变成 agent 能直接检索、定位和回源的工具**。
包内自带 `data/kb/`（188,221 个知识单元 / 253 部作品）、`data/cards/`（5,681 张资料卡 / 76 部作品）、
`data/zh/`（50,130 段中文译文 / 86 个工程）与 `data/src/`（7,644 段底本原文抽文 / 33 个工程）。
装好即查，不需要 clone 本仓库，不需要 Python、不需要 SQLite、不需要配置任何路径。

**当前版本 v1.1.0（2026-12-25）适配 DSH Desktop `0.4.0-alpha.1`**，`engines.dsh = "^0.4.0-alpha.1"`。
本机已热加载实测：10 个 `kb_*` 工具全部注册并返回新索引的数据。

## 安装（三种方式，任选其一）

**① 直接给 DSH 一条命令（推荐，最快）**

```powershell
dsh plugin --profile desktop add https://atomgit.com/api/v5/repos/lzxSUSUY/mathtranslate/raw/plugins/dsh-kb-1.1.0.tgz
```

GitHub 镜像同路径：`https://github.com/lzxsusy/mathtranslate/raw/main/plugins/dsh-kb-1.1.0.tgz`。

或在 DSH 会话里：

```
plugin_manager({ action: "install_bundle",
                 target: "https://atomgit.com/api/v5/repos/lzxSUSUY/mathtranslate/raw/plugins/dsh-kb-1.1.0.tgz" })
```

**② 从本地 tarball 装**（已下载 `dsh-kb-1.1.0.tgz` 时）

```
plugin_manager({ action: "install_bundle", target: "file:C:/path/to/dsh-kb-1.1.0.tgz" })
```

**③ 从源码目录装**（想改代码）

```
plugin_manager({ action: "install_bundle", target: "file:C:/path/to/dsh-kb-1.1.0" })
```

安装或更新后按 DSH 提示 Reload／重启。会话里应有 10 个工具：
`kb_locate`（把一句困惑定位到某书某节某条定理与页面）、`kb_get_unit`、`kb_outline`、`kb_neighbors`、
以及 `kb_search`（`layer=cards|zh|source|both|all`）/ `kb_zh` / `kb_source` / `kb_card` / `kb_brief` / `kb_stats`。
每个工具返回 `{ok, text, value?}`；定位不到时明确说明，不硬凑。

## 数据更新（v1.1.0）

索引从 AtomGit `main` 最新提交 `797809640` 的干净快照重建：

| 层 | v1.0.1 | v1.1.0 | 变化 |
|---|---:|---:|---:|
| 知识单元 / 作品 | 110,316 / 135 | **188,221 / 253** | +77,905（+70.6%）/ +118 |
| 带编号单元 | 31,884 | **45,882** | +13,998 |
| 带原书页单元 | 72,465 | **80,360** | +7,895 |
| 资料卡 / 作品 | 5,675 / 76 | **5,681 / 76** | +6（合并最新提交新增、去重） |
| 中文译文 / 工程 | 48,765 / 84 | **50,130 / 86** | +1,365 段 / +2 |
| 原文抽文 / 工程 | 7,644 / 33 | 7,644 / 33 | 本次未变 |

- 默认只检索已核资料卡（`checked` + `verified`，2,101 张）；`draft` 必须显式请求。
- 新增的 118 部作品中不少源 TeX 没有原书页标记，因此带页单元虽增加 7,895，带页率却从 65.7% 降到 42.7%。无页码单元仍可定位，引用前请回原文核页。
- 构建记录 244 条告警（多为未解析 `\ref`、空公式文本）；独立结构 QA `ERRORS 0 / WARNINGS 1`（`SY02-94` 有陈述但未识别到编号/页码）。这些限制会由 `kb_stats` 如实报告。

## 挂到自己的数据（可选）

插件默认读包内数据。想用更新/更大的库，在 profile 插件配置里指到任意含 `kb/cards/*.jsonl` 的仓库根：

```yaml
- id: dsh-kb
  name: dsh-kb
  config:
    repo: "C:\\path\\to\\mathtranslate"
    pageRoots:
      glc: "C:\\path\\to\\pages"     # 可选：回源页码对应的页图目录
```

知识单元层按 `repo/data/kb → repo/kb → 包内 data/kb → out/kb → out` 探测；译文、原文层优先外部仓库，没有就用包内的 gzip 数据。

## 自带一个市场目录（DSHM_REGISTRY_URL）

`plugins.json` 是一份最小可用的市场目录（只有一个条目）。把它挂成镜像：

```powershell
$env:DSHM_REGISTRY_URL = "https://atomgit.com/api/v5/repos/lzxSUSUY/mathtranslate/raw/plugins/plugins.json"
```

## 版本

| 版本 | 变化 |
|---|---|
| **1.1.0** | 2026-12-25 · 适配 DSH `0.4.0-alpha.1`（`engines.dsh=^0.4.0-alpha.1`）；从最新提交重建并扩容知识单元、译文、卡片层；41 项单元测试含兼容性回归；`data/kb/units.jsonl.gz`、`data/zh`、`data/src` 改为确定性 gzip 随包，`units` 315 MB → 36 MB |
| 1.0.1 | 2026-12-22 · 修复中文段落 `para` 非唯一（`para_id` 精确找回）、`glc/bdh` 单元层缺失、英文术语桥；验收 PASS 18 / FAIL 0 |
| 1.0.0 | 2026-11-25 · 从「关键词高亮器」升级为「知识定位器」，新增 `kb_locate / kb_get_unit / kb_outline / kb_neighbors`，共 10 个工具 |
| 0.3.3 | 2026-12-03 · 资料卡 2,782 张、三层旧检索（cards / zh / source），6 个工具；DSH 0.3 时代 |
| 0.3.1–0.3.2 | 新增译文层；资料卡扩至 2,782 张、gen2 解析与最长连续子串兜底 |
| 0.3.0 | 新增原文层与 `kb_source` |
| 0.2.1 | 数据随包、纯 JS、中文 bigram 检索 |
| 0.1.0 | 首个版本（Python + SQLite FTS5） |

## 已知限制

- 没有向量检索，也没有调用模型；定位靠结构、术语概念与可解释打分。体量扩到 18.8 万单元后，首次按需加载实测约 4.6 s，warm p50 约 0.17–0.24 s。
- 新收录作品覆盖不均：253 部中 239 部有 TeX、14 部走中文兜底；只有部分作品有完整原书页码锚点。
- 中文检索按 bigram 切分，单个汉字查询会退化为全库扫描；卡片复核对数不一，`draft` 默认不返回。
- 原文层只覆盖公开了底本文本的 33 个工程，不是全书全文。译文对齐仅在单元带精确 `zh_para_ids` 时生效，否则回退到 `kb_zh` 同书检索并如实提示。
- 纯 JS、零外部依赖、不联网、不调模型；许可 CC-BY-4.0。
