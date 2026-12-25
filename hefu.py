#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""合符 · 五行四象×贝叶斯闭环 教学参考实现。

纯标准库，无第三方依赖。这是流程层映射的最小标本，用于演示与教学，
不是生产级贝叶斯库。

五行对应：
    土（中宫） 先验锚点  —— 不参与循环但被每轮循环重塑的基准
    木         更新      —— 新证据进来，先改信念
    火         推演      —— 拿更新后的信念预测下一步
    金         收敛      —— 判断相对锚点稳定下来
    水         迭代      —— 收敛不是终点，新证据出现再开一轮

用法：
    python3 hefu.py selftest     # 运行自测
    python3 hefu.py demo         # 运行演示
"""

import math
import sys

# 相克闸门的默认参数
DEFAULT_TOL = 0.05          # 金：收敛判据（信念均值变差阈值）
DEFAULT_WINDOW = 3          # 金：收敛观察窗口（最近 N 次更新）
MIN_EVIDENCE_FOR_UPDATE = 5  # 金克木：证据不足不许大幅改信念


class HeFuLoop:
    """带五行注解的贝叶斯闭环（Beta-Bernoulli 共轭）。

    信念用 Beta(alpha, beta) 表示，均值 alpha/(alpha+beta)。
    """

    def __init__(self, alpha=1.0, beta=1.0):
        # —— 土：立先验锚点（中宫）——
        self.alpha = float(alpha)
        self.beta = float(beta)
        self.anchor = self.mean()          # 锚点：本轮起点信念
        self.history = []                  # 每次更新后的信念均值
        self.converged_round = None        # 金：收敛发生在第几次更新

    def mean(self):
        """当前信念均值。"""
        return self.alpha / (self.alpha + self.beta)

    # —— 木：贝叶斯更新 ——
    def update(self, successes, failures):
        """新证据进来，先改信念，不推翻重来。

        金克木闸门：单批证据过少时拒绝大幅更新（证据不足不许乱改信念）。
        """
        n = successes + failures
        if n < MIN_EVIDENCE_FOR_UPDATE:
            raise ValueError(
                "金克木：证据不足（%d < %d），不许更新信念"
                % (n, MIN_EVIDENCE_FOR_UPDATE)
            )
        self.alpha += successes
        self.beta += failures
        self.history.append(self.mean())
        return self.mean()

    # —— 火：贝叶斯推演 ——
    def infer(self):
        """拿更新后的信念预测下一步：下一次观测为「成」的概率。

        水克火纪律：推演结论必须回到循环里被下一轮实证检验，
        本实现通过 history 留痕，由调用方在下一轮 update 中核对。
        """
        return self.mean()

    # —— 金：贝叶斯收敛 ——
    def converged(self, tol=DEFAULT_TOL, window=DEFAULT_WINDOW):
        """收敛 = 相对锚点稳定：最近 window 次信念均值变差 < tol。

        收敛是相对锚点稳定，不是绝对——基准在中宫（土）。
        """
        if len(self.history) < window:
            return False
        recent = self.history[-window:]
        spread = max(recent) - min(recent)
        if spread < tol and self.converged_round is None:
            self.converged_round = len(self.history)
        return spread < tol

    # —— 水：贝叶斯迭代 ——
    def iterate(self):
        """收敛不是终点：把当前信念凝成新锚点，开新一轮。

        火生土：推演产出沉淀为新锚点；水生木：新证据触发新一轮更新。
        """
        self.anchor = self.mean()
        self.history = []
        self.converged_round = None
        return self.anchor

    def report(self):
        """五行状态一览。"""
        return {
            "土·锚点": round(self.anchor, 4),
            "木·信念": round(self.mean(), 4),
            "火·推演": round(self.infer(), 4),
            "金·收敛": self.converged(),
            "水·轮次": None if self.converged_round is None else self.converged_round,
        }


# ---------------------------------------------------------------- 自测

def selftest():
    """自测：五行各环各就各位，闭环真实转起来。"""
    checks = []

    def check(name, cond):
        checks.append((name, cond))
        print("  [%s] %s" % ("PASS" if cond else "FAIL", name))

    print("合符自测：")

    # 土：先验锚点就位
    loop = HeFuLoop(alpha=2.0, beta=2.0)  # 弱先验，均值 0.5
    check("土·锚点初始化为 0.5", abs(loop.anchor - 0.5) < 1e-9)

    # 金克木：证据不足拒绝更新
    try:
        loop.update(1, 1)
        rejected = False
    except ValueError:
        rejected = True
    check("金克木·证据不足拒绝更新", rejected)

    # 木：更新让信念向真值移动（真值 0.7）
    for _ in range(10):
        loop.update(7, 3)  # 每批 10 个观测，70% 为成
    check("木·更新后信念接近 0.7", abs(loop.mean() - 0.7) < 0.05)

    # 火：推演与信念一致且留痕
    p = loop.infer()
    check("火·推演输出信念均值", abs(p - loop.mean()) < 1e-9)

    # 金：持续同源证据后收敛
    for _ in range(20):
        loop.update(7, 3)
    check("金·信念相对锚点收敛", loop.converged())

    # 水：迭代凝新锚点、清空窗口
    new_anchor = loop.iterate()
    check("水·迭代后锚点更新为当前信念", abs(new_anchor - loop.mean()) < 1e-9)
    check("水·迭代后窗口清空", loop.history == [])

    # 火生土：锚点确实被循环重塑（不再是最初的 0.5）
    check("火生土·锚点被重塑", abs(loop.anchor - 0.5) > 0.1)

    # 水生木：新锚点下新一轮更新照常运转
    loop.update(7, 3)
    check("水生木·新轮更新照常运转", len(loop.history) == 1)

    failed = [n for n, c in checks if not c]
    print("结果：%d/%d 通过" % (len(checks) - len(failed), len(checks)))
    return 0 if not failed else 1


def demo():
    """演示：一枚真值 0.7 的硬币，看五行闭环把它猜出来。"""
    loop = HeFuLoop(alpha=2.0, beta=2.0)
    print("初始：", loop.report())
    for round_no in range(1, 4):
        for _ in range(10):
            loop.update(7, 3)   # 真值 0.7 的证据流
        print("第 %d 轮更新后：" % round_no, loop.report())
        if loop.converged():
            print("  → 金：收敛，凝锚开新轮（水）")
            loop.iterate()
    print("真值 0.7，最终信念：", round(loop.mean(), 4))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selftest"
    if cmd == "selftest":
        sys.exit(selftest())
    elif cmd == "demo":
        demo()
    else:
        print(__doc__)
        sys.exit(2)
