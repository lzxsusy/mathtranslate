

## 七、单篇版补充

### 7. 单篇版的坑（与合卷版不同，都是踩出来的）

- **必须**加 `bbm`、`framed`、`adjustbox`、`xspace` 四个宏包，否则 `\xspace`、`\mathbbm`、`\begin{framed}` 报 undefined。
- `! \textfont 8 is undefined (character ().`：某宏包把 ASCII 括号/方括号的 `\mathcode` 重映射到符号族，B 项目族号偏移到未声明族（nullfont）。**修法**（已内建，勿删）：
  `\AtBeginDocument{\mathcode`\(`"4028 \mathcode`\)`"5029 \mathcode`\[`"405B \mathcode`\]`"505D}`
  注意源码里是「反引号 + 括号 + 双引号」的写法，抄错会变成别的东西。移除 `stmaryrd`/`bbm` 只是把族号挪走，不能根治。
- builder 里排除块号必须写 `cid != "a09"`，**不能**写 `endswith("09")`——会误删正文块 `b09`（相对紧化），导致 16 处 undefined reference。
- B 篇 `\begin{thm}` 等在源码里改名为 `bthm/bprop/bcor/bconj`（共享 `bthm` 计数器），显示「定理 X.Y」不变；`lemma/crit/defn-prop/remark` 未改名。