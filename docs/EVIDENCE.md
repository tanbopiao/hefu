# 证据对账（EVIDENCE.md）

「声称即对账」：本仓每条可检验的声称都给出复现命令与预期结果。

| 声称 | 证据类型 | 如何复现 | 预期结果 |
|------|---------|---------|---------|
| 五行闭环可落成可运行代码 | 自测 | `python3 hefu.py selftest` | 9/9 PASS，退出码 0 |
| 金克木闸门真实生效（证据不足拒绝更新） | 自测项 | 同上（第 2 项） | PASS：`金克木·证据不足拒绝更新` |
| 闭环能把信念从 0.5 收敛到真值 0.7 附近 | 演示 | `python3 hefu.py demo` | 最终信念 ≈ 0.697（±0.05 内） |
| 锚点被循环重塑（火生土） | 自测项 | `python3 hefu.py selftest`（第 8 项） | PASS：`火生土·锚点被重塑` |
| 纯标准库、零依赖 | 源码 | `grep -n "^import" hefu.py` | 仅 `math`、`sys` |

## 一键复现

```bash
git clone https://github.com/tanbopiao/hefu.git && cd hefu && python3 hefu.py selftest
```

## 回链

体系成果册：https://www.huodouai.com
