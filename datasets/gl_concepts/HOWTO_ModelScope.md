# 魔搭数据集怎么用、怎么更新

数据集主页：<https://modelscope.cn/datasets/lzxSUSY/shuyi-gl-concepts>

当前是 **v0.1**：281 张已审/已发布概念卡（glc 154、bdh 43、gaits04 23、raskin_lcft 27、sy0246 14、glc1 20）+ 一篇综述草稿。281 张都有印刷页 + 精确 `anchor`（源 TeX 行范围）；其中 14 张（sy0246）另带逐字 `quote`，其余 267 张以 `anchor` 为准。许可 CC0 1.0（我们自己的注释/卡片/综述不保留权利；原文短引文按原版权）。

## 1. 只是想看/下载

网页右上角「下载数据集」，或：

```bash
git clone https://www.modelscope.cn/datasets/lzxSUSY/shuyi-gl-concepts.git
```

文件说明：

```text
README.md              数据集卡
LICENSE                CC0 1.0
CITATION.cff           引用信息
data/cards.jsonl       281 张卡（每行一张）
data/concepts.jsonl    概念索引（每行一个概念）
data/survey.md         综述草稿
```

`data/cards.jsonl` 每行字段与仓库 `datasets/gl_concepts/SCHEMA.md` 一致；`id` 是稳定主键。

## 2. 想更新数据集（推荐走 git，不要用网页上传大文件）

网页「添加文件」对多文件/文件夹不稳；这个仓库走 git 最稳。

```bash
# 第一次
git clone https://www.modelscope.cn/datasets/lzxSUSY/shuyi-gl-concepts.git
cd shuyi-gl-concepts

# 把新导出的 data/cards.jsonl、data/concepts.jsonl 覆盖进来
# 然后在主仓重新生成导出：
#   cd /path/to/gitee_shuyi
#   python datasets/gl_concepts/tools/build_export_seed.py

cd /path/to/shuyi-gl-concepts
git add data README.md
git commit -m "v0.1: add reviewed cards"
git push
```

推送需要魔搭访问令牌。不要把它写进仓库；在本机用：

```bash
git push https://oauth2:<你的token>@www.modelscope.cn/datasets/lzxSUSY/shuyi-gl-concepts.git master
```

token 在魔搭「账号设置 → 访问令牌」创建；只在本机命令里用，不要提交。

## 3. 发布前检查

```bash
cd /path/to/gitee_shuyi
python datasets/gl_concepts/tools/build_candidates.py
python datasets/gl_concepts/tools/build_export_seed.py
python datasets/gl_concepts/tools/validate_export.py --dir datasets/gl_concepts/exports/modelscope-v0.1
```

只放 `published` 或 `reviewed` 卡；`dev`/`draft` 不进公开集。不要放：

- 没有逐字引文/页码的卡；
- 未审的翻译段落；
- 无授权的原文 PDF/整段译文；
- 个人 token、内部路径。

## 4. 现在还没做的

- 数据预览还在平台排队，文件可直接下载；不影响使用。
- 平台提示可补 `domain` / `task` 标签，属于展示优化。
- 下一目标 300 张 reviewed 卡；当前 281，差 19 张。
- 主仓里的 `04_playbook/32...`、`datasets/gl_concepts/**` 还未 commit/push；需要时只 stage 这些文件，别 `git add -A`。

## 5. 一句话

你不需要会网页上传：**要更新就改主仓的卡 → 重新导出 → 在 `shuyi-gl-concepts` 里 git commit/push**；要我代做就把导出目录发我。
