# dsh-kb v1.1

**数译知识库**是 DeepSeek Harness 的本地知识检索插件：把一个概念困惑定位到某本书的某一节、某条定理和原文页码，也能直接检索资料卡、中文译文与底本原文。纯 JavaScript、零外部依赖、不联网、不调用模型。

## 版本与兼容性

- **v1.1.0（2026-12-25）**：适配 DSH Desktop **0.4.0-alpha.1**，`engines.dsh = "^0.4.0-alpha.1"`。
- 在运行中的 DSH 0.4.0-alpha.1 里热加载成功，10 个 `kb_*` 工具全部注册并可用。
- 验收：18 PASS / 0 FAIL / 2 SKIP；单元测试 41 PASS；独立金标 13 PASS；独立结构 QA 0 ERRORS / 1 WARNING。

## 10 个工具

| 工具 | 用途 |
|---|---|
| `kb_locate(question, work?, kind?, limit?)` | 把自然语言困惑定位到可引用的知识单元，给 `cite / excerpt / why / needs / confidence` |
| `kb_get_unit(uid \| work+number \| work+section)` | 取整条单元：陈述、原书页、TeX 源码位置、引用关系、对齐译文 |
| `kb_outline(work, depth?, numbers_only?)` | 看一部作品的目录骨架 |
| `kb_neighbors(uid, dir?)` | 看先修、被引用、证明和相邻编号陈述 |
| `kb_search(query, layer?, ...)` | 检索 cards / zh / source 任一层或三层同查；支持中文、英文术语桥接、限定作品/类型/等级 |
| `kb_card(id)` | 读单张资料卡全文、来源与 caveat |
| `kb_brief(work? \| query?)` | 生成跨书阅读前置包 |
| `kb_source(pkg, page?, query?)` | 读底本原文整页上下文 |
| `kb_zh(pkg, para?, para_id?, query?)` | 读中文译文某段及前后文；para 重复时用全书唯一 para_id 精确取段 |
| `kb_stats()` | 卡片、原文、译文、知识单元四层覆盖度与加载状态 |

所有工具返回 `{ ok, text, value? }`；`text` 给人/Agent 读，`value` 是同一结果的结构化对象。定位不到时会明确说明，不硬凑。

## 随包数据（v1.1）

| 层 | 内容 | 规模 |
|---|---|---|
| `data/kb` 知识单元 | 书 / 章 / 节 / 类型 / 编号 / 原书页 / TeX 行号 | **188,221 单元 / 253 部作品**；带编号 45,882，带页 80,360 |
| `data/cards` 资料卡 | 结构化结论、来源、可信度与 caveat | **5,681 张 / 76 部作品**；已核可检索 2,101 张，`draft` 默认不检索 |
| `data/zh` 中文译文 | 逐段中文译文，支持全文检索与上下文 | **50,130 段 / 86 个工程 / 406.5 万汉字** |
| `data/src` 底本原文 | 已公开底本文本的逐字抽文 | **7,644 段 / 33 个工程 / 5.2M 字符** |

从 v1.0.1 到此版：知识单元 **+77,905（+70.6%）**、作品 **+118**、带编号单元 **+13,998**、带页单元 **+7,895**；译文 **+1,365 段**（+2 个工程）；卡片去重合并后 **+6 张**；原文层不变。

数据取自 AtomGit `lzxSUSUY/mathtranslate` 最新提交快照。知识单元、译文、原文三个大层以确定性 gzip 随包发布，包体约 54 MiB（`units.jsonl.gz` 从 315 MB 压到 36 MB）；运行时在内存解压。首次按需加载约 4.6 s，warm p50 约 0.17–0.24 s。新增作品中不少源文件没有原书页标记，因此带页率由 65.7% 降到 42.7%；无页码单元仍可定位，但引用前须回原文核对。

## 安装

从 AtomGit 预打包 tarball：

```text
dsh plugin --profile desktop add https://atomgit.com/api/v5/repos/lzxSUSUY/mathtranslate/raw/plugins/dsh-kb-1.1.0.tgz
```

也可用 `plugin_manager({action:"install_bundle", target:"file:<绝对路径>"})` 安装解包目录或 tarball。安装/更新后按 DSH 提示 Reload 或重启；本机 v1.1 已通过 `set_bundle` 热加载，无需重启。

## 配置

默认只用包内数据。要让插件指向更新的外部仓库，可设 `config.repo` 为仓库根：插件优先读其中的 `kb/cards`、`01_corpus_zh`、`01_corpus_src`。知识单元层按 `repo/data/kb → repo/kb → 包内 data/kb → out/kb → out` 探测。

## 边界

- 纯本地检索，不生成数学内容，不调用模型；结果是带证据的线索，不是结论。
- 质量取决于源 TeX 的结构还原；`build_report.json` 的告警汇总在 `kb_stats`。v1.1 有 244 条构建告警（多为未解析引用、空公式文本），独立 QA 另提示 `SY02-94` 未识别到编号或页码。
- `data/kb/units.jsonl.gz`、`data/zh`、`data/src` 使用确定性 gzip；运行时解压到内存后建索引，不落额外文件。`loadKb` 仍兼容未压缩的 `units.jsonl`。
- 许可 CC-BY-4.0；来源与校对记录在每个数据集的元数据/卡片的 `sources`、`review` 字段。
