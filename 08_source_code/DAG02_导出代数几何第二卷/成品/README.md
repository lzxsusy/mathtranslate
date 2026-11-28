# 成品

- `vol2.pdf`：405 页，1.8 MB，XeLaTeX 3 遍，0 error、0 缺字，Overfull 12 处均 ≤5.5pt。
- 台账 DAG02：成品级别「随仓公开」，成品在仓「是」，权利人通知即撤。

重建方法：

```bash
cd ../源码
xelatex main-vol2.tex   # 跑 3 遍，处理目录与交叉引用
```
