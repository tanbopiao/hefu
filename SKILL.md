---
name: hefu
description: 合符·东西方工程化握手体系——五行四象×贝叶斯闭环的理论文档与教学参考实现。需要理解或引用这套映射、跑通五行贝叶斯闭环演示、或为新模块做道统命名时使用。
---

# 合符（HeFu）技能卡

## 何时使用

- 需要向他人解释「五行四象×贝叶斯闭环」或「东西方工程化握手」时，引用本仓文档。
- 需要一个可运行的五行贝叶斯闭环最小演示时，运行 `hefu.py`。
- 给新工程模块取道统命名时，按 `docs/04-engineering-mapping.md` 的命名流程操作。

## 最小用法

```bash
# 自测（9 项，全绿）
python3 hefu.py selftest

# 演示：五行闭环把真值 0.7 的硬币猜出来
python3 hefu.py demo
```

```python
from hefu import HeFuLoop

loop = HeFuLoop(alpha=2.0, beta=2.0)   # 土：立先验锚点
loop.update(7, 3)                      # 木：新证据更新信念
p = loop.infer()                       # 火：推演下一步
if loop.converged():                   # 金：相对锚点收敛
    loop.iterate()                     # 水：凝新锚点开新轮
```

## 文档索引

- 理论总览：`README.md`
- 核心对应：`docs/01-wuxing-bayes-loop.md`
- 握手谱系：`docs/02-east-west-handshake.md`
- 太玄三值：`docs/03-taixuan-trivalent.md`
- 工程映射：`docs/04-engineering-mapping.md`
- 证据对账：`docs/EVIDENCE.md`
