# 智能体自装手册

本仓无 MCP 服务、无 PyPI 包，走源码安装路径。

## 1. 环境确认

- Python 3.6+（纯标准库，无第三方依赖）。

```bash
python3 --version
```

## 2. 安装

```bash
git clone https://github.com/tanbopiao/hefu.git
cd hefu
```

或仅取单文件 `hefu.py` 直接使用。

## 3. 验证

```bash
python3 hefu.py selftest
```

预期：9 项自测全部 PASS，退出码 0。

## 4. 首次调用自检

```python
from hefu import HeFuLoop
loop = HeFuLoop(alpha=2.0, beta=2.0)
loop.update(7, 3)
assert abs(loop.infer() - 0.7) < 0.1
print("OK")
```

预期输出 `OK`。

## 5. 常见问题

- **Q：`update` 抛 ValueError？** 这是「金克木」闸门：单批证据少于 5 个观测时拒绝更新，属预期行为。攒够证据再调。
- **Q：`converged()` 一直 False？** 收敛需要最近 3 次更新后信念变差 < 0.05。证据流太杂时信念会持续摆动，这是映射的设计而非缺陷。
- **Q：能用于生产吗？** 不能。这是教学参考实现，演示映射如何落成代码；生产贝叶斯请用成熟概率库。
