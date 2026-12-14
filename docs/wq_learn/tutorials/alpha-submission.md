# Clear these tests before submitting an Alpha

> 分类: Getting Started | 时长: PT11M | 更新: 2026-11-25T10:45:53.173541-05:00

✨
    Summary


  
    This article explains the tests an Alpha must pass before submission and why these checks are designed to identify signals that may continue working on unseen data. It focuses on the main submission criteria, including fitness, Sharpe, turnover, weight distribution, sub-universe performance, self-correlation, and special rules for certain Alpha types and regions.
- The following performance tests are run till the end of the In-Sample Period.
- The 'Submit Alpha' button (in the Submission tab of the simulation results panel) is used to start out-of-sample (OS) testing for Alphas meeting the performance and correlation cutoffs
- Only submitted Alphas are considered for scoring. Submitted Alphas show up on the Out-of-Sample tab of the Alphas page.
Below table is for submission test for Alphas
Note: The thresholds below apply to general BRAIN users.
Research Consultants are subject to stricter thresholds and additional tests before an Alpha can be submitted — including Prod-correlation (measured against all Alphas in the entire BRAIN pool, not just your own), the Check-IS-Sharpe (IS-Ladder) test and the Bias test. See Consultant Submission Tests for the full list of consultant criteria.

## Submission Tests for Alphas


![article_6_core_requirements.png](https://api.worldquantbrain.com/content/images/5JPEbrEy2wnZKC_Gvp4oQRTNrNQ=/439/original/article_6_core_requirements.png)


| SUBMISSION CRITERIA | THRESHOLDS FOR USERS |
|---|---|
| Fitness | At least “Average”: Greater than 1.3 for Delay-0 or Greater than 1 for Delay-1 |
| Sharpe | Greater than 2 for Delay-0 Alphas or Greater than 1.25 for Delay-1 Alphas |
| Turnover | 1% < Turnover < 70% |
| Weight test | Max weight in any stock < 10%. This measures if sufficient number of stocks are assigned weight for sufficient days in a year. Number varies with simulation universe (Top 3000, Top 2000 etc.) |
| Sub universe test | The Sharpe in the sub universe must be higher than at least one threshold. These thresholds scale down Sharpe with sub universe size. You can find detailed example below. |
| Self-Correlation | <0.7 PnL correlation. Or Sharpe at least 10% greater than other correlated Alphas submitted by user |


### Self-correlation

- Alphas can also qualify if their Sharpe is greater, by 10% or more, than that of all Alphas with which their correlation is higher than the cutoff.- For example, if your earlier submitted Alpha X has a Sharpe of 3.18, you can submit a highly correlated Alpha Y, if its Sharpe is 3.5 or more
- This allows for making improvements to an existing Alpha.
- The Sharpe value used for this comparison (3.18) is visible in the correlation summary table in the simulation results.

- Self correlation operates on a four-year window whereas the inner correlation operates on the intersect of the selected Alpha's PnL time periods.

### Weight

Alphas are also tested on the distribution of Alpha weights across stocks. Alphas can fail this test if:
- Too few stocks are assigned weight for significant number of days in a year. Note that assigning zero weights to all stocks at the start of the simulation does not fail this condition, it only applies after the Alpha starts assigning weights. The exact number of minimum stocks varies with the simulation universe.
- Alpha weight is too concentrated in any one stock. For example, if one stock has 30 percent of all Alpha weight, it will fail this test.

### Sub Universe Test

Sub-universe test is one of the robustness tests performed on an Alpha by the BRAIN platform before submission. In simple words, it ensures that your Alpha works not only in the universe you are trying to submit, but that it would also work in the next more liquid (or smaller) universe to some extent.
E. g. if you are trying to submit an Alpha on USA TOP3000, the platform will also check its performance on USA TOP1000. If it performs poorly, then it means that your Alpha is generating most of the profit on the non-liquid portion of stocks, which is one of the signs that your Alpha is not robust enough and most likely will not perform as well as expected in out-of-sample testing. That’s why such Alphas are not allowed to be submitted on Brain.
Technical details:
- The threshold to pass the sub-universe test is defined by the formula:
subuniverse_sharpe >= 0.75 * sqrt(subuniverse_size / alpha_universe_size) * alpha_sharpe
- Sub-Universe Sharpe is calculated using PnL of Alpha obtained through the following process (notice that it is similar to the Sharpe of an Alpha simulated in the sub-universe, but not exactly the same, as you will see in the example below):- Pasteurize to the target universe, that is, for all stocks not in the sub-universe, assign value of NaN
- Apply market neutralization to resulting set (subtract mean of all values from each value) and then scale Alpha back to original size.
- Calculate PnL using resulting Alpha values

Consider an Alpha in USA TOP3000 which fails sub-universe test:

![check111.png](https://api.worldquantbrain.com/content/images/1wfhNpE5XxOjla9kRCkMef4-U6w=/262/original/check111.png)


![Subuniverse 3.png](https://api.worldquantbrain.com/content/images/YmzeSY0hG6D_LPaNmL_uiF2upS8=/263/original/Subuniverse_3.png)

Notice cutoff 0.75 * sqrt(subuniverse_size / alpha_universe_size) * alpha_sharpe = 0.75 * sqrt(1000 / 3000) * 2.73 = 1.18
Let’s check this Alpha performance on next more liquid universe, TOP1000

![subuniverse 5.png](https://api.worldquantbrain.com/content/images/RyI4S_xylf7vnzH7LYZhlI4-Oc8=/264/original/subuniverse_5.png)


![subinverse 6.png](https://api.worldquantbrain.com/content/images/j0s5ua5v4ni94ys_tskBOA9TYBM=/265/original/subinverse_6.png)

As you see, Sharpe ratio degraded significantly to 1.17, less than the cutoff of 1.18.

![article_6_subuniverse_test.png](https://api.worldquantbrain.com/content/images/zi-tl7bvwSnTZN4NWZIVcRJ3tMk=/447/original/article_6_subuniverse_test.png)

Tips to help you improve your Alpha(s) and pass the sub-universe test:
- Avoid using multipliers related to the size of the company in your Alphas, e.g. rank(-assets), 1 – rank(cap), etc. These multipliers may significantly shift the distribution of your Alpha weights to more/less liquid side and it may affect the sub-universe performance
- Try decaying separately the liquid and non-liquid parts of your signal. As a proxy for liquidity you can use cap or volume*close, for example instead of
“ts_decay_linear(signal, 10)”
you can try
“ts_decay_linear(signal, 5) * rank(volume*close) + ts_decay_linear(signal, 10) * (1 – rank(volume*close))”
- Check out your Alpha improvements step by step, maybe one of them resulted in better stats, but at the same time Alpha started to fail sub-universe test?
- Try these tips to improve overall Sharpe of your Alpha
- If nothing helps - don’t get upset. Some signals are just not robust. It is always sad to discard an Alpha with good IS performance, but remember: your long-term success as a quant depends on how your Alphas will perform in out-of-sample, not during in-sample simulation. Most likely, you just dodged a bad Alpha.

## Interpreting Status Messages in Simulation Results

When “Check Submission” or “Submit Alpha” button is pressed, tests are performed in the order described below. In case Alpha fails any of the tests, respective Test Message is displayed.

| SR. NO. | TEST RESULT | TEST MESSAGE |
|---|---|---|
| 1 | Alpha fails Weight test | Maximum weight on an instrument is greater than 10% OR Weight is too strongly concentrated or too few instruments are assigned weight. |
| 2 | Alpha fails Correlation test | Reduce max correlation |
| 3 | Alpha fails fitness test | Improve fitness |
| 4 | Delay 0 Alpha fails checkDelay1Sharpe | Alpha better suited for Delay 1 |
| 5 | Alpha fails SubUniverse test | Improve Sharpe in SubUniverse |

- Example: if an Alpha clears criteria 1, 2 and 3 but fails at criteria 4, recommendation would be “Improve Sharpe or reduce turnover”.

## Selecting Alphas For Submission

- Do not submit Alphas as soon they clear the performance cutoff. Improve the idea until you have the best version: in terms of both performance and correlation.
- However, do not spend extraordinary amount of time improving a single idea either:- It is generally better to try out new ideas with low correlation to previous ones than to improve performance of Alphas with high correlation.
- Generally, low correlation is more important than minor increase in performance. Example: An Alpha with slightly better performance but high correlation is worse that an Alpha with slightly lower performance but much lower correlation
