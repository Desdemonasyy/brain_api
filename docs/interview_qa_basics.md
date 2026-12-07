# BRAIN 面试基础速记（2026-12 整理）

> 面向「笔试 + 面试」基础考点的背诵版，覆盖 Learn 页 Documentation / Operators 的核心概念。
> 与 [interview_brain_qa.md](./interview_brain_qa.md)（进阶 + 个人经历）互补。

---

## 一、结果指标公式（必背）

```text
Sharpe   = mean(daily_pnl) / std(daily_pnl) × √250          # 日收益信噪比年化
Fitness  = Sharpe × √(|Returns|) / max(Turnover, 0.125)     # 综合质量分，0.125 是换手锁底
Turnover = 日均成交金额 / Book Size                          # 换手率
Returns  = 年化 PnL / (Book Size / 2) × 100%                 # 年化收益
Margin   = 总 PnL / 总成交金额（单位 bps = 万分之一 ‱）       # 每成交 1 美元净赚多少
Drawdown = 峰值到谷值的最大跌幅百分比                        # 最大回撤
```

三条可串起来的关系：

1. `Fitness = Sharpe × √(|Returns|) / max(Turnover, 0.125)` —— `0.125` 是换手锁底；
2. `Returns ≈ Margin × 2 × Turnover × 252` —— 收益、保证金、换手是同一个三角；
3. `Sharpe = 日 PnL 的信息比率（IR）` —— 平台口径的 Sharpe 本质是日收益信噪比年化。

关键细节：Turnover 低于 12.5% 时，Fitness 分母锁定 0.125，再压换手不加分。

---

## 二、提交门槛（Delay-1）

| 检查 | 门槛 |
|---|---|
| LOW_SHARPE | Sharpe ≥ 1.25（Delay-0 需 ≥ 2.0） |
| LOW_FITNESS | Fitness ≥ 1.0（Delay-0 需 ≥ 1.3） |
| LOW_TURNOVER | ≥ 1% |
| HIGH_TURNOVER | ≤ 70% |
| CONCENTRATED_WEIGHT | 单票权重 < 10% |
| LOW_SUB_UNIVERSE_SHARPE | 子池 Sharpe 达标（防小盘依赖） |
| SELF_CORRELATION | 相关性 < 0.7（例外：新 Alpha Sharpe 比相关那条高 10% 以上可提交） |

---

## 三、持仓流水线（表达式 → 持仓）

```
表达式原始分数
  → 缺失值处理（NaN → 0）
  → 中性化（减组均值，去行业/市场暴露）
  → Decay 衰减（过去 N 天线性加权平均）
  → 归一化（权重绝对值之和 = 1）
  → 截断（单票权重封顶）
  → 持仓 = 权重 × Book Size
  → 最大交易限制（单日交易量不超过 ADV 比例）
```

要点：**表达式只负责打分，前五步把分数修成权重比例，最后两步把比例换成钱和交易。**

- 正权重 = 多头（买入），负权重 = 空头（卖出）。
- Long Count + Short Count = 当天有持仓（有数据）的股票总数；NaN 的股票权重为 0，两边都不计入。

---

## 四、设置项速记

| 设置 | 默认 | 说明 |
|---|---|---|
| Delay | 1 | 1 = 看昨天做今天；0 = 看今天做今天（更难、门槛更高） |
| Decay | 4 | 线性衰减加权平均，n 越大越平滑、换手越低、信号越滞后 |
| Truncation | 0.01 | 单票最大权重上限，防集中 |
| Neutralization | MARKET | 减组均值：MARKET/INDUSTRY/SUBINDUSTRY/NONE |
| Pasteurize | ON | NaN 按 0 处理 |
| NaN Handling | OFF | 建议 Off + 手动 backfill（On 会把「真 0」和「全 NaN」混淆） |
| Unit Handling | VERIFY | 检查单位相容（close 价格 + volume 股数 会报警） |
| Universe | TOP3000 | 按流动性取前 N 只：TOP3000/2000/1000/500/200 |
| Region | USA | 市场：USA/EUR/ASI/GLB |

---

## 五、运算符分类（7 类 + 前缀规则）

| 前缀 | 维度 | 代表 |
|---|---|---|
| 算术 | 逐元素 | add/subtract/multiply/divide/abs/log/sqrt/power/signed_power/sign/reverse/inverse/min/max |
| 逻辑 | 返回 0/1 | and/or/not/if_else/比较/is_nan |
| `ts_` | 单股过去 N 天 | ts_delay/ts_delta/ts_mean/ts_sum/ts_std_dev/ts_zscore/ts_rank/ts_corr/ts_regression/ts_backfill/ts_decay_linear/hump |
| 横截面 | 同天全市场 | rank/zscore/normalize/scale/winsorize/quantile |
| `group_` | 同行业内 | group_rank/group_neutralize/group_zscore/group_mean/group_backfill |
| 变换 | 结构变换 | bucket/trade_when |
| `vec_` | 向量压标量 | vec_sum/vec_avg |

`ts_regression` 的 rettype：`0=β(斜率) 1=α(截距) 2=残差 3=预测值 4=R²`。

---

## 六、维度与字段类型（易混，重点）

### 数据形状（0/1/2 维，没有三维）

| 概念 | 维度 | 含义 | close 举例 |
|---|---|---|---|
| 标量 | 0 维 | 一个数 | `5`、`252` |
| 向量 | 1 维 | 一串数 | 某一天所有股票的 close |
| 矩阵 | 2 维 | 一张表（行=日期，列=股票） | 所有天 × 所有股票的 close |

Fast Expression 最终输出的是**向量**（每股当天一个值 = 权重）。

### 字段类型（与「形状」是两码事）

| 字段 | 每股每天 | 使用 |
|---|---|---|
| matrix 字段 | 一个值（如 close） | 直接用 |
| vector 字段 | 多个值（如多位分析师目标价） | 先 `vec_avg()`/`vec_sum()` 压成单值 |

`rank(analyst_price_target)` 报错，因为每股有多个值无法排序；正确是 `rank(vec_avg(analyst_price_target))`。

---

## 七、前视偏差（Look-ahead Bias）

- 定义：回测使用了决策时点尚不可得的信息（信息泄漏 / 时间错位），导致收益虚高、实盘不可复现。
- 典型：① 用当日收盘价做当日交易；② 财报发布前就用了该期数据。
- 规避：Delay=1（用昨天已确定数据，明天交易）+ point-in-time 数据 + `ts_delay(earnings, 1)`。

---

## 八、数据探索（判断覆盖率 / 更新频率）

模拟设 `Neutralization=None, Decay=0`，跑：

```text
X                                     # 覆盖率：看 Long+Short ÷ Universe
if_else(X != 0, 1, 0)                 # 非零覆盖：每天多少股票有非零值
if_else(ts_std_dev(X, N) != 0, 1, 0)  # 更新频率：N=5/22/66 → 周/月/季
```

看的位置都是 **Long Count / Short Count**：有值/有波动的进多头，没值/没波动的进空头。

---

## 九、易混概念对照（踩过的坑）

| 概念 A | 概念 B | 区别 |
|---|---|---|
| Sub-universe | 权重集中 | 小池子 Sharpe vs 单票权重 < 10% |
| 单位 | 数据类型 | 价格/股数量纲 vs matrix/vector |
| rank 输出 | vec_avg 作用 | 排到 0~1 vs 压成单值 |
| rank | group_rank | 全市场 vs 行业内 |
| ts_delta | ts_delay | 变化量 vs N 天前的值 |
| ts_rank | ts_zscore | 时序排名(0~1) vs 时序标准化 |
| 中性化 | 归一化 | 减均值去暴露 vs 绝对值之和=1 |

---

## 十、六大选股表达式

| 策略 | 逻辑 | 表达式 | 买谁/卖谁 |
|---|---|---|---|
| 反转 | 涨多了会跌 | `rank(-returns)` | 买跌卖涨 |
| 动量 | 涨的继续涨 | `rank(ts_delta(close, 20))` | 买涨卖跌 |
| 价值 | 便宜的好 | `rank(-cashflow_op / cap)` | 买现金流收益率高 |
| 质量 | 赚钱强的优 | `rank(ts_rank(operating_income / equity, 126))` | 买 ROE 排名高 |
| 低波动 | 稳的更好 | `rank(-ts_std_dev(returns, 20))` | 买波动小 |
| 量价背离 | 量价该同步 | `rank(-ts_corr(rank(volume), rank(close), 10))` | 买量价异常 |

多因子合成：先各自 rank（压到 0~1 统一量纲），再等权 `vec_avg(...)` 或加权 `0.6*rank(...) + 0.4*rank(...)`。

---

## 十一、高频问答（背答案）

1. **Delay 0/1 区别** → 1 看昨天做今天，0 看今天做今天。
2. **前视偏差** → 用了决策时点不可得的信息。
3. **Fitness 低最常见原因** → 换手率过高（Turnover 拖大分母）。
4. **降换手** → 加 Decay / trade_when / 低频数据 / hump。
5. **财报为什么 backfill** → 季度稀疏、NaN 多、有发布延迟。
6. **vector 字段为什么不能直接 rank** → 每股多值，先 vec_avg。
7. **为什么行业中性** → 消除行业押注，只赚个股相对强弱。
8. **怎么防小盘依赖** → group_rank 替代 rank(assets)。
9. **自相关高怎么办** → 换数据集 / 换窗口 / 换中性化 / 换 Universe。
10. **Sharpe 和 Fitness 区别** → Sharpe 只看收益稳定性，Fitness 还看收益/换手效率。
