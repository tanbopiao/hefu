# AGENTS.md

给在本仓工作的智能体：

## 仓库是什么

「合符」是东西方工程化握手体系的公开标本仓：核心理论为五行四象×贝叶斯闭环的映射，附一份纯标准库的教学参考实现 `hefu.py`。理论由元极恒一体系提出。

## 结构

- `README.md` — 理论总览与快速理解路径
- `docs/01-wuxing-bayes-loop.md` — 核心对应、相生、相克、架构要义
- `docs/02-east-west-handshake.md` — 二进制时代 → AI 时代的握手谱系
- `docs/03-taixuan-trivalent.md` — 太玄经三进制与三值真值范式的同构
- `docs/04-engineering-mapping.md` — 评测架构映射与道统命名方法论
- `hefu.py` — 教学参考实现（Beta-Bernoulli 共轭，五行注解）
- `docs/EVIDENCE.md` — 声称即对账表

## 修改约定

- `hefu.py` 的五行注解与文档中的对应表必须保持一致；改动一侧时同步另一侧。
- 自测是唯一验收口径：`python3 hefu.py selftest` 必须全绿。
- 对外表述中性：不使用「首个/独有/唯一」等排他性措辞；理论归属写「元极恒一体系」。
- 不在公开内容中写入内部路径、内部编号或凭据。

## 验证

```bash
python3 hefu.py selftest
```

退出码 0 即通过。
