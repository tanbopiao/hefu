# 合符 · 东西方工程化握手体系

> **HeFu — An East–West engineering handshake: mapping the Five Phases (Wuxing) onto the Bayesian closed loop.**
>
> 一套把东方道统与西方概率工程接成同构标本的映射体系。由元极恒一体系提出。

## 这是什么

两千多年前，扬雄作《太玄》，用三进制象数体系推演世界；同一片土地上，五行四象早已给出一套「更新—推演—收敛—迭代」的认知循环。两千年后，贝叶斯方法在西方长成了同样的闭环。

**合符（HeFu）**主张：这不是巧合，而是一张可以工程化落地的双向接口——

- **向西看**：五行四象的每个环节都锚定到一个可计算、可验证的贝叶斯环节，道统语言获得工程学的严格性；
- **向东看**：贝叶斯闭环的每一步都能在道统里找到现成的取象与伦理位置（相生为动力、相克为闸门），工程流程获得文化母语的叙事。

## 五行四象 × 贝叶斯闭环

| 五行 | 贝叶斯环节 | 职责 |
|------|-----------|------|
| 木 | 贝叶斯更新 | 新证据进来，先改信念，不推翻重来 |
| 火 | 贝叶斯推演 | 拿更新后的信念往前推一步，预测下一步 |
| 金 | 贝叶斯收敛 | 证据攒够，判断相对锚点稳定下来，不摇摆 |
| 水 | 贝叶斯迭代 | 收敛不是终点，新证据出现就再开一轮 |
| 土（中宫） | 贝叶斯先验 / 锚点 | 不参与循环但被每轮循环重塑的基准 |

**相生为动力**：木生火（有证据才谈得上推演）→ 火生土（推演产出沉淀为新锚点）→ 土生金（有锚点收敛才有基准）→ 金生水（收敛结论交给迭代）→ 水生木（迭代跑出新证据，闭环合拢）。

**相克为闸门**：金克木（证据不足不许乱改信念）、水克火（推演未经下一轮实证不能当真）。

**架构要义**：四象动而中宫不动——更新、推演、收敛、迭代在转，先验锚点看似静止，实则被每轮循环重塑。

## 谱系：从二进制握手到 AI 时代握手

- **二进制时代**：易经阴阳爻 ↔ 二进制。莱布尼茨见先天图而叹二进制之同，是第一次东西方数学握手——但那是巧合式的共振，没有共同的作品留下来。
- **AI 时代**：太玄经（三进制象数体系）与五行四象 ↔ 贝叶斯闭环。第二次握手，目标不再是「发现相似」，而是把同构做成工程化落地的标本。

详见 [docs/02-east-west-handshake.md](docs/02-east-west-handshake.md)。

## 快速理解路径

1. 读 [docs/01-wuxing-bayes-loop.md](docs/01-wuxing-bayes-loop.md)——核心对应与生克结构（10 分钟）。
2. 跑 `python3 hefu.py selftest`——看五行闭环真实转起来（1 分钟）。
3. 读 [docs/04-engineering-mapping.md](docs/04-engineering-mapping.md)——怎么用到你自己的架构里（10 分钟）。

## 参考实现

`hefu.py` 是一份纯标准库的教学参考实现：一个带五行注解的贝叶斯闭环最小类（木=update、火=infer、金=converge、水=iterate、土=prior anchor），附自测。

```bash
python3 hefu.py selftest
```

## 文档地图

| 文档 | 内容 |
|------|------|
| [docs/01-wuxing-bayes-loop.md](docs/01-wuxing-bayes-loop.md) | 五行四象×贝叶斯闭环：对应表、相生、相克、架构要义 |
| [docs/02-east-west-handshake.md](docs/02-east-west-handshake.md) | 东西方握手谱系：二进制时代 → AI 时代 |
| [docs/03-taixuan-trivalent.md](docs/03-taixuan-trivalent.md) | 太玄经三进制与三值真值范式的同构 |
| [docs/04-engineering-mapping.md](docs/04-engineering-mapping.md) | 工程化落地映射：评测架构与道统命名方法论 |
| [docs/EVIDENCE.md](docs/EVIDENCE.md) | 声称即对账：证据与一键复现 |
| [docs/agent-setup.md](docs/agent-setup.md) | 智能体自装手册 |

## 许可

Apache-2.0。理论由元极恒一体系提出，本仓为公开化标本。
