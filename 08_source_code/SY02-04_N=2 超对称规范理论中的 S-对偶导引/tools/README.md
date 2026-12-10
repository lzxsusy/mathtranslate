# tools/ —— 号差核查与保真核查

两个脚本，一硬一软，都只看**可机械判定**的东西。

## 1. `check_conventions.py` —— 公式保真 + 底本号差

把**作者原始 LaTeX 源码**与译文分片里的每一个显示公式抽出来，去掉注释、
标签、空白，先逐字符比，再对 `\matrix` → `array` 这类历史写法做 token 级等价判定。

```bash
cd 源码
python ../tools/check_conventions.py --root . --orig /path/to/sw.tex   # 基准=作者原始源码
python ../tools/check_conventions.py --root .                          # 基准=translate/src（仅自检）
```

**必须用 `--orig`。** `translate/src/` 是工作副本，会被后续脚本改脏；拿它当基准
等于自己跟自己比，会给出假的 100%（本项目就吃过这个亏，见
`工程文件/号差核查报告.md` §2.1）。

## 2. `signature_audit.py` —— 轻量号差指纹器（v0.1）

只回答一个问题：这段 LaTeX 写的是 `(+,-,-,-)` 还是 `(-,+,+,+)`。

指纹库（v0.1）：

| 类别 | (+,-,-,-) | (-,+,+,+) |
|---|---|---|
| 度规声明 | `diag(1,-1,-1,-1)` / `{+,-,-,-}` | `diag(-1,1,1,1)` / `{-,+,+,+}` |
| 场强与电场 | `F_{0i}=+E^i`，`F^{0i}=-E^i` | `F_{0i}=-E^i`，`F^{0i}=+E^i` |
| 动能项 | `(∂₀φ)²-(∂ᵢφ)²` | `-(∂₀φ)²+(∂ᵢφ)²` |
| 传播子分母 | `p₀²-p⃗²` | `-p₀²+p⃗²` |
| 四动量平方 | `p²=p₀²-p⃗²` | `p²=-p₀²+p⃗²` |

```bash
python tools/signature_audit.py audit 源码/translate   # 判号差；MIXED 退出码 2
python tools/signature_audit.py flip file.tex --to plus --dry-run
python tools/signature_audit.py flip file.tex --to plus --in-place
```

`flip` 翻完**立刻重审**：只要还有一处旧指纹残留，就退出码 1、报「不合格」。
**"只改声明、不改公式"这种操作在这个工具面前活不过一秒。**

## 3. `_selftest.py`

三分钟的自检：分别喂一段 mostly-minus、一段 mostly-plus、一段混用，
确认审计器判得对。

```bash
python tools/_selftest.py
```

## 边界（v0.1 故意不做）

不碰 $\gamma$ 矩阵、$\sigma^{\mu\nu}$、旋量双线性、超代数、$\theta$ 项符号。
这些留给 v0.2。在那之前，`flip` 之后若报「不合格」，被列出来的位置就是要人工重推的位置。
