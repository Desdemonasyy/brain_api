# 【Alpha灵感】社媒声量因子

## 参考文献

- WorldQuant BRAIN 数据字段说明：socialmedia12 数据集，`scl12_buzz`、`scl12_sentiment`。
- 本项目前序实验记录：TOP1000 / TOP3000 社媒单腿测试（2026-11 内部台账）。

## 概述

`scl12_buzz` 是 socialmedia12 里的社交媒体声量分数。它在中小盘池里一直不好用：单腿 Sharpe 为负，换成 `-ts_std_dev` 也只到 0.78，塞进已有基座后相关性 99% 同质。本文换到 TOP200 重新验证，单腿仍然只有 0.73，但把它当作四腿结构的第四条腿后，得到 IS Sharpe 2.66 / Fitness 3.62 的 legJOM22。记录的重点是"社媒信号应该放在哪里"，而不是某一组参数。

## 问题背景

社媒数据是日频的，噪声大、方向弱，这是它的固有属性。之前的做法是把它当方向信号，用 `ts_std_dev` 或 `ts_delta` 去抓声量变化，结果都不理想；另一种做法是直接塞进已有 alpha，结果因为同源，相关性过不了。

这次没有继续在信号形态上打转，而是换池子。TOP200 是超大盘，媒体覆盖密度高，社媒字段在这些名字上的缺失和噪声都比小票少。如果社媒在超大盘仍然无效，那就可以彻底放弃；如果有效，它更可能是作为一条补充分支存在，而不是单独成立。

先按最小改动测单腿：

```
rank(ts_backfill(scl12_buzz, 5))
```

TOP200 / SUBINDUSTRY / decay 10 / truncation 0.02 下，Sharpe 0.73、Fitness 0.26、Turnover 39.35%。sentiment 更弱（0.25），buzz 与 sentiment 的背离是负的（-0.12），`ts_zscore` 和 `ts_delta` 也没有改善。单腿这条路在 TOP200 同样走不通。

## 数据使用

- `scl12_buzz`：社交媒体声量分数，越高表示讨论度越高；
- `scl12_sentiment`：社交媒体情绪分数；
- `anl4_afv4_eps_mean`、`close`：分析师前瞻 EPS 与价格；
- `implied_volatility_call_60`、`parkinson_volatility_60`：call 隐含波动与 Parkinson 已实现波动；
- `operating_income`、`equity`：盈利能力。

Region 固定 USA，Universe TOP200，Delay 1。

## Alpha 构建

单腿失败后，把社媒接到一个已经成立的三腿基座上。基座是前瞻 E/P、IV 溢价和 ROE：

```
rank(ts_rank(anl4_afv4_eps_mean / close, 126))
+ rank(ts_backfill(implied_volatility_call_120 / parkinson_volatility_120, 20))
+ 1.5 * rank(ts_rank(operating_income / equity, 126))
+ 0.5 * rank(ts_backfill(scl12_buzz, 5))
```

SUBINDUSTRY / decay 3 下，Sharpe 1.89、Fitness 1.49、Turnover 18.57%、self 0.474。同一基座换成 sentiment 只有 1.66 / 0.95，换成反转基座 1.84 / 1.12，换手 39%。到这里可以确认，社媒的作用是补一条和基座不重叠的信息，buzz 比 sentiment 合适。

第二步调社媒腿的接法。权重 0.3 / 0.5 / 0.8 都试过，聚合方式在 `ts_backfill`、`ts_rank`、`ts_zscore` 之间换，buzz + sentiment 双腿也试了。权重 0.8 的 Sharpe 最高（1.94），但换手 24%，Fitness 只有 1.36；decay 提到 10 后换手降到 10%，Fitness 回到 1.55。聚合方式和双腿都没有额外收益，最后保留最简单的 backfill + rank。

第三步换中性化。TOP200 只有 200 只票，SUBINDUSTRY 分组后每组只剩几只，截面排序被切得很碎。把中性化换成 MARKET 后，同一表达式的 Fitness 从 1.36 升到 2.64：

```
rank(ts_rank(anl4_afv4_eps_mean / close, 126))
+ rank(ts_backfill(implied_volatility_call_120 / parkinson_volatility_120, 20))
+ 1.5 * rank(ts_rank(operating_income / equity, 126))
+ 0.8 * rank(ts_backfill(scl12_buzz, 5))
```

MARKET / decay 3 下 Sharpe 2.44、Fitness 2.64、Turnover 20.00%、self 0.667。同一批里加动量、加周转率、抬 ROE / IVHV 权重、加反转、六腿全骨架，Fitness 都在 1.0–1.5，没有一条跑赢换中性化。

第四步用 decay 把换手压进 12.5%。decay 1 的换手 39.66%、Fitness 1.84；decay 10 的换手 9.63%、Fitness 3.01。decay 继续加到 30，Fitness 在 3.0 附近走平（10 / 15 / 20 / 30 分别为 3.01 / 3.00 / 3.02 / 2.99），说明这不是某个参数碰巧对上。

第五步扫窗口。四条腿分别换窗口后，IVHV 越短越好：60 日 Fitness 3.46，90 日 3.41，120 日 3.01，180 日 3.00；FwdEP 相反，63 到 252 往上走，378 和 504 才回落；ROE 在 63 附近最好；Buzz 60 与 120 基本打平，选 60 是为了和 IVHV 的时间尺度一致。三条提升项叠加后，结构变成：

```
rank(ts_rank(anl4_afv4_eps_mean / close, 252))
+ rank(ts_backfill(implied_volatility_call_60 / parkinson_volatility_60, 20))
+ 1.5 * rank(ts_rank(operating_income / equity, 63))
+ 0.8 * rank(ts_backfill(scl12_buzz, 60))
```

MARKET / decay 10 下 Sharpe 2.63、Fitness 3.57、Turnover 10.27%、self 0.479。

最后在 decay 12 / 18 / 20 上收口。三个点的 Fitness 是 3.57 / 3.62 / 3.61，选中间的 18：Sharpe 2.66、Fitness 3.62、Turnover 7.62%、Returns 23.14%、Drawdown 5.89%、self 0.4718。分年 Sharpe 为 2.55 / 2.75 / 2.37 / 2.97 / 3.05，五年全正。

## 深入探讨（统计视角）

### 单腿与组合的差别

同一个 `scl12_buzz`，单腿 0.73，放进三腿基座 1.89。差别不在信号强度，而在它提供的信息是否与基座重叠。社媒反映的是关注度和讨论热度，和估值、期权情绪、盈利质量的截面排序不一样，所以它更适合做第四腿，而不是方向。

### 中性化的影响

SUBINDUSTRY 到 MARKET 是这次最大的结构变化：Fitness 1.36 → 2.64。原因不是 MARKET 更"高级"，而是 TOP200 的样本量太小，行业分组后没有足够的截面宽度。代价是 self 从 0.47 升到 0.667，后面要靠窗口和权重再压回来，最终回到 0.4718。

### 换手与窗口

社媒是日频信号，换手天然高。用 decay 压换手比改信号本身有效：decay 1 到 10，换手 39.66% → 9.63%，Fitness 1.84 → 3.01；再往上加只进入平台期。窗口方面，IVHV 和 FwdEP 的方向相反——前者越短越好，后者越长越好——都需要扫到拐点再停，不能凭感觉选。

### 提交前的稳健性

在 d18 上分别换 truncation、中性化、universe、ROE 权重和 buzz 权重。truncation 0.02 的 Fitness 3.64 略高，但 Returns 和 Drawdown 一起放大；换回 SUBINDUSTRY 直接掉到 1.84 / 1.77；ROE 权重 1.8 的 Sharpe 2.68、Fitness 3.57，和原版同一水平。

buzz 权重 1.0 的 legJkg9O 是当天数字最好看的一条：Sharpe 2.68、Fitness 3.66。但它和 legJOM22 的相关性 0.999，同一族只能留一条。最后留 legJOM22，回撤低 0.2 个百分点，验证也更完整。本地相关性最高 0.4718（对 LL8VXO86），其余在库 alpha 在 0.30–0.41。

需要说明的两点：prod correlation 接口返回 403，只能在平台网页人工确认；TOP1000 那条验证在当天模拟报错，没有产出结果，提交前需要补跑。

## 总结

社媒声量本身不是一条能单独成立的 alpha，它的价值在于提供与估值、期权情绪、盈利质量不同的截面信息。这次能成立，主要靠三件事：换到 TOP200、把中性化改成 MARKET、用 decay 控制换手。参数只决定最终分数，结构决定它能不能过相关性。

*个人研究记录，不构成投资建议。指标均为 BRAIN 平台 IS 回测结果。*
