# WorldQuant BRAIN 面试问答背诵版

> 数据底稿（截至 2026-11-28，来自平台 API 与本地台账）
> 注册 **2026-11-10**；等级 **GOLD**；累计模拟 **1046 条**；已提交且 ACTIVE **26 条**；首条提交 **2026-11-20**；最高等级 `legJOM22` **SPECTACULAR（S2.66 / F3.62 / T7.62%）**。

## 0. 先记住这几个数字

| 项 | 数值 |
|---|---|
| 注册日期 | 2026-11-10 |
| 平台等级 | GOLD |
| 累计模拟 | 1046 条 |
| 已提交 / ACTIVE | 26 条 |
| 提交率 | 约 2.5% |
| 首条提交 | 2026-11-20 |
| 最高等级 Alpha | `legJOM22`，SPECTACULAR |
| `legJOM22` 指标 | S2.66 / F3.62 / T7.62% / R23.14% / DD5.89% |
| 常用四部分结构 | `rK0pjmM1`，S2.32 / F2.52 / T19.67% |
| 平台默认 decay | 4（我脚本里默认写 30，是我自己的默认） |

Fitness 公式要背下来：

```text
Fitness = Sharpe * sqrt(abs(Returns) / max(Turnover, 0.125))
```

turnover 在 12.5% 处有分母地板，这是后面很多答案的底层逻辑。

### 0.1 平台默认 decay 和 12.5% 地板怎么理解

**平台默认 decay 是 4。** decay 是对 Alpha 信号做过去 n 天的线性加权平均：n 越大，信号越平滑，turnover 通常越低。平台默认的 4 表示“近 4 天线性加权”，不是 30；我脚本 `BASE_SETTINGS` 里写 30，只是批量回测时的一个起始值，不是平台默认。

**Fitness 公式：**

```text
Fitness = Sharpe * sqrt(abs(Returns) / max(Turnover, 0.125))
```

把它拆开看：

- `Returns` 是年化收益，`Turnover` 是平均日交易比例；
- 分母是 `max(Turnover, 0.125)`，也就是 turnover 和 12.5% 取较大值；
- 当 turnover **高于 12.5%** 时，分母就是 turnover 本身，降低 turnover 会直接提高 Fitness；
- 当 turnover **低于 12.5%** 时，分母固定在 12.5%，再降低 turnover 不会提高 Fitness，反而可能因为交易变少、收益下降而拖低 Fitness。

**举例：**

假设 Returns 都是 20%：

- Turnover 40%：`sqrt(0.20 / 0.40) = 0.707`；
- Turnover 10%：`sqrt(0.20 / 0.125) = 1.265`，Fitness 提高约 79%；
- Turnover 5%：分母还是 0.125，`sqrt` 不变，但收益可能下降，所以再降低 turnover 不划算。

所以 turnover 不是越低越好，**12.5% 是分界线**：高于它，降低 turnover 是划算的；低于它，应该转头去提 Sharpe 和 Returns。

我的 `legJOM22` 用 decay 18，Turnover 7.62%，Fitness 3.62；decay 15/18/20 的 Fitness 是 3.61/3.62/3.61，说明 18 附近是平台期，不是碰巧对上一个点。

---

## 一、个人经历与操作类

### 1. 什么时候注册的？提交了多少个 alpha？

2026-11-10 注册，11-20 提交第一条。到现在平台上是 **26 条 ACTIVE**，背后累计跑过 **1046 条模拟**，提交率大概 2.5%。早期 11-20 到 11-23 以单字段/单算子和简单组合为主，11-24 之后集中在 TOP1000 的四部分组合，11-28 是 TOP200 的社媒版。

### 2. 提交的 alpha 数量比较多，自己采用什么样的方式去研究、生成 alpha？

不是手工一条条点。我用的是“批量生成 + 严格筛选”的半自动流水线：先写经济假设，再用模板批量生成候选，走平台 API 并发回测，本地台账过闸门，最后人工在网页确认 prod correlation 再提交。

我没有做全自动工厂，我的做法是按自己的研究流程：先有经济假设，再把假设拆成可回测的表达式，批量跑 simulation，最后按 IS 指标、分年表现、相关性和子池做筛选。26 条 ACTIVE 背后是 1046 条模拟，大部分时间花在筛掉不合适的候选，而不是多写几条。

### 3. 自己搭建或者复刻因子工厂用的什么逻辑？

我的逻辑是四步：

1. **假设**：先确定这条 Alpha 要赚什么钱，比如反转、估值、期权情绪、质量、社媒；
2. **表达式**：用 data fields + operators 写成 Fast Expression，先跑单字段/单算子，再加不同源的表达式项；
3. **回测**：同一假设下只改一个变量做对照，窗口、权重、universe、neutralization、decay 分开测；
4. **筛选**：看 IS Summary 和 checks，再做分年、Sub-universe、相关性/家族聚类，过了才进提交队列。

我没有做全自动工厂，生成可以宽，筛选必须严；最后一步仍然人工确认。

### 4. 怎么降低 turnover？

首选 **decay**，不是去平滑信号。我实测同一条表达式 decay 1 → 10，turnover 39.66% → 9.63%，Fitness 1.84 → 3.01；最后 `legJOM22` 用 decay 18 压到 7.62%。

关键结论是 Fitness 的分母 `max(Turnover, 0.125)` 在 12.5% 有地板：turnover 高于 12.5% 时，降低 turnover 会直接提高 Fitness；低于 12.5% 后再降，只会丢收益。

另外三条经验：

- 不要动信号本身的截面排序。把 5 日反转先做均值平滑，Sharpe 从 2.03 掉到 0.86；
- truncation 在 rank 线性复合下经常空转，我扫 0.05 三档，结果完全一样；
- 加 ROE、IV 这类 turnover 较低的表达式项，可以同时提 Sharpe、降低 turnover。

### 5. 问使用的代码有修改什么地方？

这里问的是**提交的 Alpha 代码**，也就是平台里的 Fast Expression，不是本地 Python 脚本。我改的是表达式项和 settings，不是平台源码。

具体的改动路径：

- 早期 `rK0pjmM1` 是 5 日反转 + 前瞻 E/P + IV/HV + ROE：

```text
-rank(ts_rank(returns, 5))
+ rank(ts_rank(anl4_afv4_eps_mean / close, 126))
+ 0.5 * rank(ts_backfill(implied_volatility_call_120 / parkinson_volatility_120, 20))
+ 0.5 * rank(ts_rank(operating_income / equity, 126))
```

- 后来 `legprrG8` 把反转项去掉，换成销售额/资产：

```text
rank(ts_rank(anl4_afv4_eps_mean / close, 126))
+ rank(ts_backfill(implied_volatility_call_120 / parkinson_volatility_120, 20))
+ 1.5 * rank(ts_rank(operating_income / equity, 126))
+ 1.0 * rank(ts_rank(sales / assets, 126))
```

- `QPWXPlZX` 在同样的基础上加新闻项，中性化从 MARKET 换到 SUBINDUSTRY；
- `legJOM22` 固定到 TOP200 / MARKET：前瞻 E/P 窗口 126→252，IV/HV 120→60，ROE 126→63，加入社媒项 `scl12_buzz`，权重 0.8，decay 3→18。

所以“改代码”主要改的是：加/换表达式项、改窗口、改权重、改 universe / neutralization / decay，不是改平台源码。

### 6. 怎么了解到的这个平台？

朋友推荐注册的，平台后台 campaign 里记录的是 referral。注册后先看官方 Training Videos 和社区公开的 Alpha 灵感文章，再自己写脚本做批量回测和统计。

### 7. 平台里默认 decay 是多少？

平台默认 **4**。

这里要区分一下：我脚本 `BASE_SETTINGS` 里写的是 30，那是我自己的省事默认，不是平台默认。面试官如果看代码问起来，要主动说明这一点。

### 8. 平时找因子会用代码吗？怎么弄的？

会用代码，但主要用在两件事：一是用平台的 Fast Expression 写 Alpha 表达式；二是用 Python 调 simulation 接口批量跑候选，把 IS 指标和相关性汇总出来，省掉重复点击。

找因子的起点还是经济逻辑，不是让代码穷举；代码只是把回测和统计自动化。提交前会人工确认相关性，再在平台提交。

---

## 二、因子相关

### 9. 问一个提交过的因子的表达式

`legJOM22`，2026-11-28 提交，SPECTACULAR：

```text
rank(ts_rank(anl4_afv4_eps_mean / close, 252))
+ rank(ts_backfill(implied_volatility_call_60 / parkinson_volatility_60, 20))
+ 1.5 * rank(ts_rank(operating_income / equity, 63))
+ 0.8 * rank(ts_backfill(scl12_buzz, 60))
```

设置：USA / TOP200 / Delay 1 / MARKET / Decay 18 / Truncation 0.01。

IS：Sharpe 2.66，Fitness 3.62，Turnover 7.62%，Returns 23.14%，Drawdown 5.89%，long 99 / short 95。

#### 30 秒口述版

> 这是一条由四个部分线性相加的 Alpha expression：第一部分是前瞻 E/P，找估值便宜的；第二部分是 call IV / 已实现波动，找期权情绪偏贵的；第三部分是 ROE，找质量好的；第四部分是社媒声量，找关注度高的。每部分先做时序分位再截面 rank，等权相加，TOP200 上用 MARKET 中性化、decay 18 压低 turnover，最后 Sharpe 2.66 / Fitness 3.62 / Turnover 7.62%。

#### 逐项拆解

- 第一项：`anl4_afv4_eps_mean / close` 是分析师未来四个季度 EPS 一致预期均值除以收盘价，也就是前瞻 E/P。先 `ts_rank(..., 252)` 看它在自己过去一年里的位置，再 `rank` 做全市场截面排序，越便宜分越高。
- 第二项：`implied_volatility_call_60 / parkinson_volatility_60` 是 call 的 60 日隐含波动除以 Parkinson 60 日已实现波动。比值高，说明期权市场愿意为上行付的溢价高于实际波动，可以当作期权情绪/对冲需求的代理；`ts_backfill(..., 20)` 补缺失。
- 第三项：`operating_income / equity` 是营业利润除以净资产，ROE 的代理，做 63 日时序分位再 `rank`，权重 1.5，是质量项，用来过滤“便宜但烂”的公司。
- 第四项：`scl12_buzz` 是社媒声量，`ts_backfill(..., 60)` 后 `rank`，权重 0.8，提供关注度/讨论度的补充信息。

#### 追问时怎么答

- 为什么 `ts_rank` 再 `rank`：`ts_rank` 让每只票和自己历史比，消掉量纲；`rank` 再在截面上比，避免极端值。
- 为什么 `ts_backfill`：IV/HV 和社媒字段有缺失，backfill 20/60 天保覆盖率。
- 为什么 TOP200 用 MARKET：TOP200 只有 200 只票，SUBINDUSTRY 分组后每组太小，截面排序被切碎；换 MARKET 后 Fitness 从 1.36 升到 2.64。
- 为什么 decay 18：15/18/20 的 Fitness 是 3.61/3.62/3.61，属于平台期，选中间；turnover 压到 7.62%，低于 12.5% 的分母地板。
- 为什么权重 1.5 和 0.8：ROE 质量项更强，给 1.5；社媒噪声大，给 0.8，是扫出来的，不是拍脑袋。
- 为什么能赚钱：四个部分分别对应估值、期权情绪、质量、关注度，相关性低，复合后信息更稳，不是靠单一信号。

### 10. 举一个你常用的因子，说一下表达式

最常用的是这套四部分结构 `rK0pjmM1`，SPECTACULAR：

```text
-rank(ts_rank(returns, 5))
+ rank(ts_rank(anl4_afv4_eps_mean / close, 126))
+ 0.5 * rank(ts_backfill(implied_volatility_call_120 / parkinson_volatility_120, 20))
+ 0.5 * rank(ts_rank(operating_income / equity, 126))
```

设置：USA / TOP1000 / Delay 1 / MARKET / Decay 10 / Truncation 0.01。

IS：Sharpe 2.32，Fitness 2.52，Turnover 19.67%，Returns 23.17%。这条是我后面很多变体的母版。

> 术语提醒：本文只使用平台文档里的概念：Alpha expression、data fields、operators、constants。描述结构时用“部分 / 项 / 表达式”，不引入社区口语。

### 11. 解释一下这个因子是什么意思

四个部分分别讲四件事：

- `-ts_rank(returns, 5)`：5 日反转，短期超跌的票给正权重；
- `anl4_afv4_eps_mean / close`：分析师前瞻 EPS / 价格，等价于前瞻 E/P，越便宜分越高；
- `implied_volatility_call_120 / parkinson_volatility_120`：call 隐含波动 / Parkinson 已实现波动，衡量期权市场愿意为上行付多少溢价；
- `operating_income / equity`：ROE，质量过滤，把“便宜但烂”的公司压下去。

外层 `rank` 做截面排序，`ts_rank` 做时序分位，`ts_backfill` 补缺失。四个部分不同源，所以复合后 Sharpe 和 Fitness 都能抬；decay 10 把 turnover 压在 20% 以内，MARKET 中性化让多空平衡（long 494 / short 492）。

### 12. 怎么获得一个因子？

官方文档 [learn/documentation](https://platform.worldquantbrain.com/learn/documentation) 把 Alpha research cycle 分三步：

1. **Coming up with an intuitive alpha idea**：先有经济直觉；
2. **Implementing it using the available datasets and operators**：用 data fields + operators + constants 写成表达式；
3. **Optimizing the parameters and neutralization settings**：调参数和中性化，把 Alpha 调到最好的提交状态。

文档给的可操作改进方向是：提高 Sharpe、提高 Returns、降低 correlation、降低 turnover、降低 PnL 波动、理解 neutralization、避免 overfitting。

我实际跑的时候，在这三步外面加了两个约束，所以面试可以这样答：

1. **先有经济逻辑**：反转、估值、期权情绪、质量、社媒，先想清楚这条信号赚的是什么钱；
2. **用 data fields + operators 实现**：写成 Fast Expression，先跑最小配置，看 IS Summary 六项：Sharpe、Turnover、Fitness、Returns、Drawdown、Margin；
3. **按 Fitness 公式决定优化方向**：turnover 高于 12.5% 就先降低 turnover，低于 12.5% 就转头提 Sharpe/Returns；
4. **调 settings**：region、universe、delay、decay、truncation、neutralization，一次只动一个变量；
5. **做稳健性和相关性**：Test Period 的 Train/Test、分年、Sub-universe、self/prod correlation，过了才提交。

拿 `rK0pjmM1` 这条线举例：

- 起点反转 + 前瞻 E/P：S1.62 / F0.98 / T56.68%；
- 加 IV 溢价：S2.03 / F1.38 / T53.13%；
- 加 ROE：S2.32 / F2.52 / T19.67%；
- 最后把 decay 和权重推上去：S2.42 / F3.15 / T9.52%。

每一步只动一个变量，数字能对上，面试时也讲得清。

---

## 三、概念理解类

### 13. 什么是 Alpha？

Alpha 是预测未来价格或收益的数学模型。在 BRAIN 里，它是一条表达式，每天给每只股票打一个分，平台按这个分构建多空组合，再回测出 Sharpe、Fitness、Turnover 这些指标。

平台文档的说法是：Alpha 是一个数学表达式，对不同股票下不同的权重，长期期望能赚钱；表达式由 data、operators、constants 组成。

### 14. Data field 是什么？

Data field 是平台提供的原始数据列，比如 `close`、`returns`、`operating_income`、`anl4_afv4_eps_mean`、`implied_volatility_call_60`、`scl12_buzz`。

平台的定义是“named collection of data”，每个字段有 region、universe、delay 的覆盖限制，用之前要确认覆盖率。

### 15. Operator 是什么？

Operator 是平台提供的函数/算子，比如截面类的 `rank`、`zscore`、`group_rank`，时序类的 `ts_rank`、`ts_backfill`、`ts_mean`、`ts_zscore`，条件类的 `trade_when`、`if_else`。

Alpha 表达式就是“data fields + operators + constants”的组合。

### 16. Alpha expression 最终产生什么？

最终产生一个每日更新的截面权重向量：每只股票一个权重，经过中性化、decay、truncation 后变成多空持仓，平台据此计算 PnL 和各项指标。

平台文档的流程是：表达式 → alpha vector → 中性化 → 归一化 → 乘以 book size 得到持仓 → 日 PnL → 累计 PnL。

### 17. 什么叫 long（做多）？

买入，正权重，价格上涨赚钱。我的 alpha 里 long count 就是正权重股票数，`legJOM22` 是 99 只。

### 18. 什么叫 short（做空）？

卖出/负权重，价格下跌赚钱。`legJOM22` 的 short count 是 95 只。

### 19. Long-short Alpha 为什么市场上涨也可能赚钱？

因为多空对冲掉了市场 beta，赚的是多空两端的相对强弱，不是市场方向。

市场涨的时候，只要多头涨得比空头多，或者空头跌得比多头多，组合照样赚钱；市场跌的时候反过来也一样。我的 `legJOM22` 是 MARKET 中性，long 99 / short 95，收益来源是四个部分的截面排序，不是押注大盘。

### 20. Simulation 是什么？

Simulation 是平台在 IS 历史上回测你的表达式和设置，输出 Sharpe、Fitness、Turnover、Returns、Drawdown、margin 和各项 checks。

它不消耗每天 2 条的提交配额，但占用模拟并发槽，平台并发满的时候会返回 429。

### 21. PnL 是什么？

PnL 是累计盈亏曲线。平台用日 PnL 算 Sharpe、回撤和相关性。

我本地台账 `alpha_pnl` 存的是累计 PnL，算相关性前会先做一阶差分，否则会显著高估相关性，这个坑我踩过并修了。

### 22. 中性化是什么意思？

中性化是去掉某个维度的暴露。MARKET 是减去全市场均值，让多空金额平衡；INDUSTRY / SUBINDUSTRY 是减去行业组均值或做行业回归，让组合不在行业上押注。

平台文档的公式是：`Alpha = Alpha - mean(Alpha)`。

我的实际例子：TOP200 用 SUBINDUSTRY 时每组只剩几只票，截面排序被切碎，换成 MARKET 后 Fitness 从 1.36 升到 2.64，但 self correlation 从 0.47 升到 0.667，后面再靠窗口和权重压回 0.4718。

### 23. turnover 是什么？越高越好还是越低越好？

turnover 是每天被交易的持仓比例，平台报告的是整个模拟期的平均日交易比例。

不是越低越好：平台要求 1%–70%，Fitness 的分母在 12.5% 有地板。turnover 高于 12.5% 时，降低 turnover 会直接提高 Fitness；低于 12.5% 后，再降低 turnover 只会丢收益。

我的做法是先把 turnover 压到 12.5% 以下留缓冲，再转头去抬 Sharpe 和 Returns。

### 24. 样本 0 和样本 1 区别是什么？

平台文档里没有“Sample 0 / Sample 1”这个正式叫法，最接近的是 **Test Period**：把 5 年 IS 切成 **Train** 和 **Test** 两段。

- 样本 0 通常指 **Train**，用来挖因子、调参；
- 样本 1 通常指 **Test**，不参与调参，只做验证；
- 默认 test period 是 0 年，也就是不切；设了之后 Stats Summary 会分 Train/Test 两段；
- 提交测试仍然跑完整 5 年 IS，不会只跑 Test 段。

它和 IS/OS 的区别是：Train/Test 都在 IS 内，OS 是提交后才看到的样本。注意别和 delay 0 / delay 1 混，delay 是数据时点口径，sample 0/1 是同一口径下的时间切分。

如果面试官追问，核心答“分样本稳健性”：只在 Train 有效、Test 失效，说明因子吃的是某一段行情，不是稳定信号。

### 25. 什么是 IS（In-Sample）？

IS 是样本内，模拟时能看到的历史回测期。

平台文档写的是 rolling 5-year，从 7 年前到 2 年前，每天滚动更新；你这边显示的是 2019-01-01 起的 5 年。咨询顾问是 10 年 IS。

IS 用来挖因子、调参、看分年表现。所有提交前的 Sharpe / Fitness / Turnover 都是 IS 指标。

### 26. 什么是 OS（Out-of-Sample）？

OS 是样本外。平台文档把样本分成三段：

- **IS**：5 年可见，用来开发和调参；
- **Semi-OS**：最新 2 年，隐藏起来用于打分和测试；
- **OS**：提交后才开始，数据每天累积，决定 Alpha 是 ACTIVE 还是 DECOMMISSIONED。

你提交后看到的 4 项 PENDING 就是 OS 检查：SHARPE、SELF_CORRELATION、IS_SHARPE、OTHERS。OS 表现持续差，Alpha 会被 DECOMMISSIONED。

### 27. Simulate 和 Submit 有什么区别？

Simulate 是回测，拿 IS 指标，不消耗每天 2 条的提交配额，但占模拟并发槽。

Submit 是正式提交，消耗配额，触发 OS 检查、grade 和积分，还要过 self/prod correlation。

我的流程是 simulate → gate → approve → submit → verify，submit 必须人工确认，不会让脚本自动提交。

平台文档里的提交门槛（普通用户）：

| 检查 | 门槛 |
|---|---|
| Fitness | Delay 0 > 1.3；Delay 1 > 1 |
| Sharpe | Delay 0 > 2；Delay 1 > 1.25 |
| Turnover | 1% < Turnover < 70% |
| Weight | 单只股票最大权重 < 10% |
| Sub-universe | 子池 Sharpe 要过公式门槛 |
| Self-correlation | 与已提交池相关性 < 0.7 |

---

## 四、术语和口径提醒

1. **本文只使用平台文档里的术语**：Alpha expression、data fields、operators、constants；描述结构用“部分 / 项 / 表达式”，不使用社区口语。
2. **平台默认 decay 是 4**，我脚本里默认 30 是我自己的默认，不是平台默认，要主动区分。
3. **样本 0/1 对应 Test Period 的 Train/Test**，不是 delay 0/1；两者都在 IS 内，OS 是提交后才开始。
4. **IS / Semi-OS / OS** 是三段：IS 5 年可见；最新 2 年 Semi-OS 隐藏；提交后 OS 每天累积。
5. **Fitness 的 12.5% 地板**是 turnover 问题的核心，记住公式 `Fitness = Sharpe * sqrt(abs(Returns) / max(Turnover, 0.125))`。

---

## 五、数据来源

- 平台 `GET /users/self`：注册日期、等级、账号信息；
- 平台 `GET /users/self/alphas`：累计模拟 1046 条、ACTIVE 26 条、grade 和提交日期；
- 平台 `GET /alphas/{id}`：表达式、settings、IS 指标、OS 检查；
- 平台文档：`https://platform.worldquantbrain.com/learn/documentation`；
- 本地台账：`data/ledger.db`、`data/reports/`、`posts/`。
