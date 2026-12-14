# BRAIN Learn 教程文档（全量）

> 来源：platform.worldquantbrain.com/learn/documentation


# 【Getting Started】discover-brain


## *Read this First * - Starter Pack

✨
    Summary


  
    This article introduces the full beginner journey on BRAIN and explains why users do not need a finance or coding background to begin building Alpha ideas. It connects basic market concepts, long/short positions, portfolio weights, and PnL calculation to the process of turning a simple investment hypothesis into a testable expression.
Welcome to WorldQuant BRAIN

The objective this guide is to provide a basic overview of the BRAIN consultant program and simple bite-sized concepts to help you get started on Alpha making. This is by no means an exhaustive list, but after completing this guide, you will gain sufficient knowledge to try your hands at simulating ideas. It will be a learning process, many have done this before, and so you can do it too regardless of your background. Good luck!
Research Consultant – An opportunity to work with WorldQuant
Finance Basics – The stock market and how it functions
Quantitative Analysis – And its relation to BRAIN
How to Use BRAIN – Fast Expression, Operator and Data Field
Common Financial Analysis Methods with Examples – Technical and Fundamental Analysis

## Research Consultant

Become a Consultant with us
WorldQuant is a global quantitative asset management firm. Founded in 2007 by Igor Tulchinsky, our team of more than 850 employees worldwide develops and deploys investment strategies across a variety of asset classes in global markets. We provide global talent the opportunity to become research consultants in select approved countries and participate in WorldQuant’s greater research efforts.
A Global Community

We seek to produce high-quality predictive signals (Alphas) through our proprietary research platform so as to employ financial strategies focused on exploiting market inefficiencies. Our teams work collaboratively to drive the production of Alphas and financial strategies. WorldQuant BRAIN introduces its users to the intriguing world of quantitative finance in an interactive way through its simulation platform consisting of data sets and tools, performance dashboards and value-add measures.
550,000+ Users | 16,000+ Consultants | 17 Regions
Benefits of being a Consultant

As a research consultant, you will have the following opportunities:
- Receive merit-based financial compensation. Earn up to $120 per day (Activity-based) and $25,000 per quarter (Performance-based)
- Opportunity to be considered for potential internships and full-time positions for eligible BRAIN consultants
- Membership within an elite community of global quants
- Access to create Alphas in more regions across Europe and Asia
- Access to 85,000+ data fields
- Access to special features: data-visualization, advanced webinar series, multi-simulations, SuperAlphas, BRAIN API documentation with Python, and Python simulations.
- And much more.
Who is eligible?

No specific background required! Prior knowledge in Science, Technology, Engineering, Mathematics (STEM) or any other related field that is highly analytical and quantitative will be useful.
Users need to score at least 10,000 points on the WorldQuant Challenge to be eligible for this role. At present, we are offering this opportunity exclusively to residents of:

- Armenia
- Mainland China
- Hong Kong
- Taiwan
- Hungary
- Kenya
- Korea
- Indonesia
- India
- Malaysia
- Singapore
- UK
- Vietnam
- Thailand
- USA
- Georgia
- Nigeria
Read about the stories of our consultants :

![Azmi-Fauzi-Hero-Image-QA-scaled.jpg](https://api.worldquantbrain.com/content/images/O4KygmJEoHFhZh80ayjc_Z7wZn4=/149/original/consultant_1.jpg)

Azmi Fauzi – Indonesia

![consultant 2.jpg](https://api.worldquantbrain.com/content/images/Ld0_Ffq63gPZD1iKWXIz7ClChyQ=/150/original/consultant_2.jpg)

Aradhana Singh – India

![consultant 3.jpg](https://api.worldquantbrain.com/content/images/Yudxfh2eoj_T_2scny5yegcdrHo=/151/original/consultant_3.jpg)

Zhuangzhuang Meng - China

![resized_2_Consultant-Spotlight_Donghwa-Seo.jpg](https://api.worldquantbrain.com/content/images/zkHyQPDLxA6nCPIVZoh6xtIUV3Q=/299/original/resized_2_Consultant-Spotlight_Donghwa-Seo.jpg)

Donghwa Seo - Korea

## Finance Basics

Many of our consultants started out from non-financial specializations, so don’t be worried if you don’t have prior financial knowledge. This section will brush you up with some basic know-how.
How the Stock Market works

The stock market refers to public markets that exist for issuing, buying, and selling stocks that trade on a stock exchange or over-the-counter. Stocks, also known as equities, represent fractional ownership in a company, and the stock market is a place where investors can buy and sell ownership of such investible assets [1].
Seeking Returns

Investors seek to profit from buying stocks by selling their stock for a profit if the stock price increases from their purchase price. For example, if an investor buys shares of a company’s stock at $10 a share and the price of the stock subsequently rises to $15 a share, the investor can then realize a 50% profit on their investment by selling their shares [1]. Returns is defined by WorldQuant as the return on capital traded:

$$
Annual Return = Annualized PnL / Half of Capital Traded
$$

It signifies the amount made or lost during the period and is expressed in %
Long a Stock

Taking a long position in a stock simply means buying it, and if the stock increases in value, you will make money.
Short a Stock

On the other hand, taking a short position in a stock means borrowing an equity that you do not own, usually from your broker, then selling it, and hoping that it declines in value. When that happens, you can buy it back at a lower price than you have paid for it and return the borrowed shares to your broker.
Defining Volume

Volume is the amount of an asset or security that changes hands over some period of time, often over the course of a day. For instance, stock trading volume could refer to the number of shares of a security traded between its daily open and close. Trading volume, and changes to volume over the course of time, are important inputs for technical traders [2].
Defining what is Close / Open Price

The opening price is the price at which a security first trades upon the opening of an exchange on a trading day. The closing price is the price of the final trade before the close of the trading session. These prices are important because they are used to create traditional line stock charts, as well as when calculating moving averages and other technical indicators [3, 4].
Further Reading & References:

[1] Corporate Finance Institute. (2022, October 28). Stock market. https://corporatefinanceinstitute.com/resources/wealth-management/stock-market/
[2] What is volume of a stock, and why does it matter to investors? (2003, November 23). Investopedia. https://www.investopedia.com/terms/v/volume.asp#:~:text=Volume%20is%20the%20amount%20of,its%20daily%20open%20and%20close
[3] Close. (2003, November 18). Investopedia. https://www.investopedia.com/terms/c/close.asp
[4] Opening price: Definition, example, trading strategies. (2005, July 3). Investopedia. https://www.investopedia.com/terms/o/openingprice.asp#:~:text=The%20opening%20price%20is%20the,is%20its%20daily%20opening%20price

## Quantitative Analysis

There are many methods to determine whether to long (buy) a stock or to short it. Quantitative analysis (QA) in finance is an approach that emphasizes mathematical and statistical analysis to help determine the value of a stock. Quantitative trading analysts (also known as "quants") use a variety of data—including historical investment and stock market data—to develop trading algorithms and computer models. The information generated by these computer models helps investors analyze investment opportunities and develop what they believe will be a successful trading strategy [5].
About BRAIN

Utilizing the quantitative analysis approach, BRAIN is a web-based simulator of global financial markets that was created to explore Alpha research. It accepts an Alpha expression as input and plots its Profit and Loss (PnL) as output.

![graph3 (1).jpg](https://api.worldquantbrain.com/content/images/JiLXJGyIpKqCO0PmxJ_ukgVFBZA=/164/original/graph3_1.jpg)

The input expression is evaluated for each financial instrument, every day over historical dates, and a portfolio is constructed accordingly. BRAIN invests in each financial instrument according to the value of the expression. It takes positions (either buying or short selling) and assigns weights to each instrument.
What is an Alpha?

An Alpha is an algorithm that transforms the input data (price-volume, news, fundamental, etc.) into a vector in which values are proportional to the positions and weights we want to hold in each instrument for each day.
Weights

Imagine market data being a matrix, with each row representing one date and each column representing one stock. For example, the matrix for close price data could look like this:

![graph4 (1).jpg](https://api.worldquantbrain.com/content/images/O9YJ_pMYXCKByYOltPqRmJQy8Rc=/162/original/graph4_1.jpg)

Table: Closing stock prices of company A, B and C for 3 respective days.
The role of the Alpha expression is to transform the input matrix to an output vector of weights, with each weight corresponding to one of the stocks. The Alpha output vector, having weights as values corresponding to each instrument in the Universe, could look something like this:

![graph5 (1).jpg](https://api.worldquantbrain.com/content/images/FYD8Quwp2wQBIE2ucxOMfJAIp9E=/163/original/graph5_1.jpg)

Table: Output vector to indicate the direction as well as sizing for company A, B and C.
Cumulative Profit & Loss (PnL)

Once we have got the weights of the stock from the Alpha expression, the next step is to get each day’s profit and loss (PnL).
From the above table, I have weight_A = 0.2, weight_B = -0.5 and weight_C = 0.3. Now the amount of money I have got to invest is called the "book size". Suppose my book size is 100 USD. So I calculate the money I want to invest in each of the stocks:
money_A = 0.2 * 100 USD = 20 USD Long
money_B = -0.5 * 100 USD = 50 USD Short
money_C = 0.3 * 100 USD = 30 USD Long
Now, I buy 20 USD worth of A, sell 50 USD worth of B and buy 30 USD worth of C. Now I have a portfolio, which is worth a total of 100 USD.
I keep this portfolio for one full day, and sell it the next day in the simulation period. Now in one day, the prices of stocks A, B, C have changed. So the total value of my portfolio has also changed, say from 100 USD to 105 USD. So, I have made a profit of 5 USD on that day.
Now I again calculate the Alpha values for the stocks, and again calculate weights, and again trade 100 USD worth of portfolio. [Note: In BRAIN, we use constant book size for all the days, regardless of whether your portfolio makes money or loses money.]
This is repeated for each day in the simulation period to calculate and plot the cumulative PnL.

![graph1 (2).png](https://api.worldquantbrain.com/content/images/tmOql3-Ue9AY6tbifw55JI_rNQ4=/165/original/graph1_2.png)

Reducing Risk and Volatility

A good Alpha tends to ideally have consistently increasing PnL, high Annual Return, and more importantly, few fluctuations in the cumulative profit graph. If the standard deviation is low, there tends to be lesser fluctuations in the graph. If the graph shows high fluctuations/volatility, despite the returns being high, the Alpha will not be deemed good enough.
WorldQuant aims to develop equity long-short market neutral Alphas that have low volatility and risk. Such investments are attractive because they are expected to produce substantially better risk-adjusted returns than long-only portfolios. Equity long-short market neutral strategy is used commonly by hedge funds, with the goal of minimizing exposure to the market and profit from the changes in the spread between two stocks.
Further Reading & References:
[5] What to know about quantitative analysis. (2014, April 11). Investopedia. https://www.investopedia.com/articles/investing/041114/simple-overview-quantitative-analysis.asp

## How to Use the Brain Platform

Enough theory for now, let’s delve into how to write your first Alpha on BRAIN.

No Coding Experience Required
To all the non-coders, the good news of using BRAIN is that no prior coding experience is required.

BRAIN’s Way of Coding
BRAIN uses the fast expression language that consists of two main elements: Data fields and Operators.

Can I use Python / R / MATLAB etc. for Alphas?
One of our users has asked us: Are there plans to allow users to utilize Python/MATLAB/R to interact with the BRAIN API, to analyze datasets and submit the Alpha vectors?
Our reply is that: BRAIN is currently available for use with Fast Expressions and Python. Regarding APIs, we currently do not prohibit programmatic access to BRAIN when API communication is conducted with low intensity.

Data Fields, Datasets
Data fields refer to a named collection of data, for example 'open price' or 'close price'.
Datasets are a collection of data fields. For example, ‘open price’ and ‘close price’ can be found in the price volume dataset here. Most users typically start out with price volume and fundamental datasets.

Operators
An Operator is a set of mathematical or statistical techniques required to implement your Alpha ideas, for example mathematical operators: + - / * or cross-sectional operators such as ‘rank’. Read Learn/Operators for more details.
Here are some common examples of Alphas build using data fields and operators:

![graph2.png](https://api.worldquantbrain.com/content/images/CkufFbl94S5uR8mcY2ibtUNFKeA=/166/original/graph2.png)

You can try out some sample Alphas by clicking on the Example button (bottom left corner) on the simulator page. Leverage the hint and test out a few simulations! Click here to try now: Simulate Page

## Methods of Analyzing the Stock Market

You might ask us, how do you come up with ideas for new Alphas? This section will take you through two Alpha ideas utilizing technical analysis and fundamental analysis, and explain the thought process behind them.

Technical Analysis
Technical analysis is a trading discipline employed to evaluate investments and identify trading opportunities by analyzing statistical trends gathered from trading activity, such as price movement and volume. Technical analysts believe past trading activity and price changes of a security can be valuable indicators of the security's future price movements.
Across the industry, there are hundreds of patterns and signals that have been developed by researchers to support technical analysis trading. These include trend lines, channels, moving averages, and momentum indicators [6].

Volume as an indicator
If a company’s stock has high volume, it means that many people are buying and selling the stock. Suppose our hypothesis is that the company with more shares traded is more desirable than another company with low volume. We will then allocate more weight to the company with higher volume.
One way to express this idea is through the Alpha expression here:

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=INDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

volume
```


![graph26.png](https://api.worldquantbrain.com/content/images/aZI3aquOPQJbVqZ1-uzAhVjjEqY=/167/original/graph26.png)

Fundamental Analysis
Fundamental analysis is a method of measuring a security's intrinsic value by examining related economic and financial factors. Fundamental analysts study anything that can affect a security's value, from macroeconomic factors such as the state of the economy and industry conditions to microeconomic factors like the effectiveness of the company's management.
Analysts could compare the company’s growth rates to the industry and sector that it operates in, along with the other information provided, to see if the company is valued correctly [7].

Inventory Turnover
Financial ratios are ratios of fundamental data which give insights into the health and investment decisions of the company. One common financial ratio is the inventory turnover. It is a type of activity ratio that measures how quickly a company sells through and replaces its inventory. It is calculated as:

$$
Inventory Turnover = Sales / Average Inventory
$$

Sales divided by average inventory.

The hypothesis is that a stock with higher inventory turnover ratio will have a better performance and thus be allocated more weight.
 The Alpha expression is as such:

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=MARKET, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

inventory_turnover
```


![invemtory_turnuverupdated.png](https://api.worldquantbrain.com/content/images/FAqTmy4O5eC-fzwuST1xlvWNseA=/266/original/invemtory_turnuverupdated.png)

Time Series & Cross Sectional
Additionally, there are two frequently used operator categories: time series and cross sectional.
Time series analysis can be useful to see how a given variable changes over time. Suppose you wanted to analyze a time series of daily closing stock prices for a given stock over a period of one year. You could obtain a list of all the closing prices for the stock from each day for the past year and analyze the time series data with technical analysis tools to know whether the stock’s time series shows any seasonality. This will help you to determine if the stock goes through peaks and troughs at regular times each year [8].
Alternatively, you can use cross-sectional analysis, where you compare a particular company to its industry peers. Cross-sectional analysis may focus on a single company for head-to-head analysis with its biggest competitors or it may approach it from an industry-wide lens to identify companies with a particular strength. Essentially, cross-sectional analysis shows an investor which company is best given the metrics you care about [9].
We hope you’ve enjoyed this guide! To get started, you may click on the Example Button (bottom left corner) on the Simulate Page. There you will find some sample Alphas with hints to improve it.
If you have any research related questions, you can check out our Community forum and post your questions there.

Further Reading & References:
[6] Technical analysis: What it is and how to use it in investing. (2003, November 24). Investopedia. https://www.investopedia.com/terms/t/technicalanalysis.asp
[7] Fundamental analysis: Principles, types, and how to use it. (2003, November 23). Investopedia. https://www.investopedia.com/terms/f/fundamentalanalysis.asp
[8] Time series definition. (2006, March 12). Investopedia. https://www.investopedia.com/terms/t/timeseries.asp
[9] What is cross sectional analysis and how does it work? (2007, May 21). Investopedia. https://www.investopedia.com/terms/c/cross_sectional_analysis.asp


## 10 Steps to Start on BRAIN

✨
    Summary


  
    This article covers a practical 10-step learning path for new BRAIN users, explaining how beginners can move from Platform orientation to their first Alpha simulation without getting lost in the full documentation. It highlights the most useful starting resources, including introductory videos, starter materials, simulation guides, results pages, webinars, and community posts.
10 Steps to Start on BRAIN
- Watch the “Introduction to Alphas” training series
- Read the starter pack series under “Discover BRAIN” section
- Simulate three simple formulas using the data field: close and the operator: rank
- Understand the simulation settings, starting with delay and neutralization .
- Click the Example button on the bottom left of the Simulate page for examples. Try to improve these expressions using the Hint and then submit
- Understand the Simulation Results and submission tests.
- Simulate Alphas discussed in the "Create Alphas" sections Run your First Alpha and Another Sample Alpha. Pay attention to the settings.
- Check the Events page to attend training webinars.
- Read the BRAIN TIPS series and the Beginner posts in FAQs/ Forums
- Try to create Alphas using available Price volume data fields or and, Operators


## Introduction to Alphas

✨
    Summary


  
    This article introduces Alpha as the core unit of research on BRAIN and explains why it matters: it turns an investment idea into daily long and short stock weights that can be tested historically before being used in production. It also explains how BRAIN converts those expressions into portfolios, positions, and daily PnL.
BRAIN is a web-based tool for backtesting trading ideas. An Alpha is a concrete trading idea that can be simulated historically.

## Alphas

In BRAIN, an 'Alpha' refers to a mathematical model, written as an expression, which places different bets (weights) on different instruments (stocks), and is expected to be profitable in the long run. After a user enters an Alpha expression that consists of data, operators and constants, the input code is evaluated for each instrument to construct a portfolio. Then BRAIN makes investments in each instrument for a one-day period in proportion to the values of the expression. The process repeats each day.

## Alpha Lifecycle

The flow chart below shows the lifecycle of an Alpha:
[图片:alpha_lifecycle]
First, one might peruse blogs, journals and research papers on the internet to come up with an idea. The Alpha expression is entered in BRAIN and operations (like truncation,neutralization, decay) are performed on the raw Alpha. BRAIN makes investments (goes long or short) for all the instrumentsof the universe chosen in the Settings panel and the PnL is simulated. Then the performance is calculated (Sharpe, Turnover, Returns) as seen in the Simulation Results page. And if the Alpha is not deemed worthy, the Alpha idea is revised. Else, it enters production.

## Weights

In simple terms, BRAIN uses an Alpha to create a vector of weights, with each weight corresponding to one of the stocks in the selected universe. These weights may or may not be market neutralized, as per your neutralization setting (by market, industry, sub-industry or none). This creates a portfolio for each day in the simulation period, which can then be used to calculate that day's Profit and Loss (PnL).

## Assigning weights

Suppose in the Expression box, you type in 1/close, and set the simulation settings as follows: Region = US, Universe = TOP3000, Delay = 1, Decay = 0, Neutralization = None, Truncation = 0. Now, once you hit "Simulate" button, then for each day in the Simulation Duration (5 years), the simulator does the following:
It calculates 1/close (using the closing price for the previous day), for each instrument in the basket "US: TOP3000" (i.e. top 3000 stocks in the US, by market capitalization). This creates a vector of 3000 values (one for each stock). This vector is then normalized, i.e. divided by the sum of its values(so that all the values sum up to 1). This creates a vector of "weights" for all the stocks, which is called a "Portfolio". Each weight represents the fraction of money invested in that stock. If our booksize is $20 Million, then the money invested in each stock is $20M x (weight of that stock in the portfolio). This is done for each day in the simulation period, and at the end of each day the total profit or loss made by our portfolio is calculated.

## Positive and Negative weights

BRAIN assigns positive weights to indicate long positions in stocks, and negative weights to indicate short positions in stocks. The greater the magnitude of the weight on a stock, the larger the long or short position taken on it.
It is easy to invest $100 in stock, but negative positions (shorts) are common too. E.g. one can get $100 now by shorting a stock (i.e. investing -$100), which must be bought back later. PnL would be the opposite of $100 invested, as seen in the table below. Negative weights are called short positions and positive weights are called long positions. Typically investors take short positions when they expect stock price to decrease and long positions (i.e. buying stocks) when they expect price to increase. Please refer to Investopedia for more details on short selling.
The below table gives an example of payoffs from a $100 short and a $100 long position, for a 1% price change in each direction. For simplicity, it does not account for dividends, margin and financing costs.

| Position | Name | PnL if stock price rises 1% | PnL if stock price falls 1% |
|---|---|---|---|
| $100 | Long | $1 | -$1 |
| -$100 | Short | -$1 | $1 |


## BRAIN

BRAIN is a web-based simulator of global financial markets that was created to explore Alpha research. It accepts an Alpha expression as input and plots its Profit and Loss (PnL) as output. The input expression is evaluated for each financial instrument, every day over historical dates, and a portfolio is constructed accordingly. BRAIN invests in each financial instrument according to the value of the expression. It takes positions (either buying or short selling) and assigns weights to each instrument. The weights are then scaled to book size (amount of money invested), based on which a PnL graph is plotted. These weights are not constant; they change over time based on current information and the history of the changes of some variables (such as prices, volumes, etc.).
[图片:alphas_and_brain]


## Intermediate Pack - Understand Results [1/2]

✨
    Summary


  
    This article explains how to read BRAIN simulation results and judge whether an Alpha is genuinely strong rather than just occasionally profitable. It focuses on the key performance metrics—Sharpe, turnover, fitness, returns, drawdown, and margin—and explains how common failures can guide further improvement.
This Intermediate guide aims to further your understanding of the Alphas you have simulated. The documentation will provide you with an in-depth understanding of commonly used operators and get you up to speed to improve your ability to create a high-performing Alpha.

## Understanding Your Results

Cumulative PnL Chart

![Cumulative PnL Chart](https://api.worldquantbrain.com/content/images/GwEgi_phuPYB7VPoAsMSdEiuEcA=/424/original/Intermediate_Results_1_Graphs.png)

If you’ve followed the examples in the Starter pack, chances are you’ve ended up with the first 2 graphs. What both graphs have in common is that they have multiple periods of significant losses, producing a graph with high fluctuations. This means that your simulated portfolio could lose a large percentage of its value in one day, and that wouldn’t be ideal. Rather, a good Alpha should produce a steadily rising PnL chart (3rd graph) with few fluctuations and no major drawdown.
In-sample (IS) Summary
In-sample simulation uses data over a 5-year timeframe, and tests out how well your Alpha performs in the historical period. After the simulation, you will see the IS Summary row with 6 metrics: Sharpe, Turnover, Fitness, Returns, Drawdown, and Margin.

![pic_155.png](https://api.worldquantbrain.com/content/images/KKvc6QqVmU1sEaOO6Wg6MsnBDc0=/243/original/pic_155.png)

Sharpe
This ratio measures the excess return (or risk premium) per unit of deviation of returns of an Alpha. It takes the mean of the PnL divided by the standard deviation of the PnL. The higher the Sharpe Ratio or Information Ratio (IR), the more consistent the Alpha’s returns are potentially likely to be, and consistency is an ideal trait. The passing requirement for Sharpe on BRAIN is to be above 1.25 for Delay 1 Alphas, above 2.0 for Delay 0 Alphas.

$$
Sharpe =\sqrt{252} * \left(\frac{Mean(PnL)}{Stdev(PnL)}\right)
$$

Turnover
Turnover of an Alpha is metric that measures the simulated daily trading activity, i.e., how often the Alpha trades. It can be defined as the ratio of value traded to book size. The higher the turnover, the more often a trade occurs. Since trading incurs transaction costs, reducing turnover is generally an ideal trait. The passing requirement for turnover on BRAIN is to be between 1% and 70%.

$$
Turnover= \frac{Dollar Trading Value}{Booksize}
$$

Fitness
Fitness of an Alpha is a function of Returns, Turnover & Sharpe. Fitness is defined as:

$$
Fitness =Sharpe *  \sqrt{\frac{abs(Returns)}{max(Turnover,0.125)}}
$$

Good Alphas generally have high fitness. You can seek to improve the performance of your Alphas by increasing Sharpe (or returns) and reducing turnover. The passing requirement for fitness on BRAIN is to be greater than 1.0 for Delay 1 Alphas, above 1.5 for Delay 0 Alphas.
Returns
Returns is the amount made or lost by the Alpha during a defined period and is expressed in percentages. BRAIN defines returns as:

$$
Annual Return = \frac{Annualized PnL}{0.5 *  Book Size}
$$

Drawdown
Drawdown of an Alpha is the largest reduction in simulated PnL during a given period, expressed as a percentage. It is calculated as follows:

$$
Drawdown = \frac {Dollar Amount Of Largest Peak To Trough Gap In PnL}{0.5 * Book Size}
$$

Margin
Margin is the simulated profit per dollar traded of an Alpha; calculated as:

$$
Margin = \frac{PnL}{Total Dollars Traded}
$$


## Passing IS Stage and Troubleshooting


![pic2.png](https://api.worldquantbrain.com/content/images/lzw_pauL0IDC-LmLZSajF_zIzpA=/240/original/pic2.png)

- One of the most common challenges users face is Low Sharpe, and users commonly see that their Sharpe ratio is below the specified cutoff. How do you get a higher Sharpe? We suggest that you can either increase you Alpha return or reduce your volatility. Read more here.
- Another challenge is the weight test that measures the capital concentration in each stock. You might see these error messages in your IS tests: “Maximum weight on an instrument is greater than 10%” OR “Weight is too strongly concentrated” OR “Too few instruments are assigned weight.” Common fixes to this include: Adding range-normalized functions such as rank, setting truncation at 0.1, and using ts_backfill. Read more here.
- Another difficulty is that the Sub-universe Sharpe is not above cutoff. This means that the Sharpe in the sub-universe must be higher than at least one threshold. There are 2 thresholds that scale down Sharpe with sub-universe size.

![threshold main.PNG](https://api.worldquantbrain.com/content/images/9_dK9gcR2tOpkDKpj8bImpzlH0Q=/195/original/threshold_main.PNG)

Thus, you can try to improve the Sub-Universe Sharpe by increasing the Universe of instruments (i.e. selecting Top3000).

## Common Error Messages

Syntax error in expression.
Check your spelling of the data fields and operators and ensure that your expression is logical. The tokens (operators and keywords) allowed in your Alpha expression can be found in the Available Market Data and Available Operators pages. Alpha expressions also accept integers and floating point numbers.
Incompatible unit for input at index 0, expected "Unit[]", found "Unit[CSPrice:1]"
Unit warnings are provided for reference in simple cases and do not prevent submission. Usually, this warning appears when data fields having two different units are added or multiplied. E.g. if you add "close" to "cap". "close" has units of price but "cap" has units of price*shares. You can safely ignore these warnings if you're sure the Alpha correctly handles data units.


## Intermediate Pack - Improve your Alpha [2/2]

✨
    Summary


  
    This article explains practical ways to improve an Alpha after the first simulation by adjusting both the expression and the simulation settings. It shows why operator choices and settings such as region, universe, decay, truncation, and neutralization matter for controlling risk, turnover, and weight concentration.

## Use Different Operators

Remember the cross-sectional operators and time-series operators from the Starter pack? You can use them here. Secondly, you can try out different data fields. We recommend exploring the price volume dataset, model dataset and fundamental dataset. Lastly, you can tinker with different simulation settings. These tips should help improve the performance of your second Alpha.
Divide (/)
We can divide data fields with other data fields.
Imagine market data being a matrix, with each row representing one date and each column representing one stock. For example, the matrix for close price data of stocks in universe US TOP3000 would look like this:

![pic3.png](https://api.worldquantbrain.com/content/images/zyZvfOxlAnwgdTTZ-B7UB9AVFc0=/241/original/pic3.png)

And the matrix for open data of above stocks would look like this:

![pic4.png](https://api.worldquantbrain.com/content/images/b_PTsgVo_U8vN0mZVDsXNWvw0Kk=/242/original/pic4.png)

Say you enter an Alpha expression like close/open in the Simulate page found in the Alphas dropdown tab. When you click Simulate, BRAIN will evaluate the Alpha expression against the matrix of market data for each date and each stock.

Rank(x)
Description: the Rank operator ranks the value of the input data x for the given stock among all instruments, and returns float numbers equally distributed between 0.0 and 1.0
Alpha expression: rank(sales/assets). If company B has a higher asset turnover ratio (sales/assets) than company A, stock B may outperform stock A. The rank operator helps to limit the extreme values of that ratio.
For example:

![pic5.png](https://api.worldquantbrain.com/content/images/5DyPSU56mesHoyLmobTGUGtGF6Q=/222/original/pic5.png)

The numbers imply that if you have $126, you must use $100 to go long stock E (~80% of your total capital). So, your strategy would depend crucially on how the last stock performs. But, isn’t that too risky? Applying the rank function to the alpha expression rank(sales/assets), you get:

![pic18.png](https://api.worldquantbrain.com/content/images/YrFJODUY_L-Tzube67j_76TriVk=/223/original/pic18.png)

This time you see that the stock with the largest weight occupies only 40% of your portfolio.
Ts_rank & Ts_delta Operator

![pic6.png](https://api.worldquantbrain.com/content/images/ZaDUxf6tcA4QYK2CTUc0QBCpGr0=/224/original/pic6.png)

Visual Illustration of Ts_rank Operator:

![pic7.png](https://api.worldquantbrain.com/content/images/jN-BbRAavK12pOvzlkizS2DfCms=/225/original/pic7.png)


## Change Simulation Settings

In your first Alpha simulation, you left the simulation settings on default. Changing certain simulation settings may help you improve your Alpha results. We will go through Region, Universe, Neutralization, Decay and Truncation. The other settings will be covered in a later guide.

![pic8.png](https://api.worldquantbrain.com/content/images/WhHMxH-cWr_2qPP6vrblhP9QRPA=/226/original/pic8.png)

Region
Region refers to the market in which the Alpha will simulate trades, for example, the U.S. equity market or Chinese equity market.
Universe
Universe is a set of trading instruments ranked by their liquidity. For example, “US: TOP3000” represents the top 3,000 most liquid stocks in the U.S. market.
Decay
Decay is used for averaging the Alpha signal within a specified time window. The settings perform linear decay on the Alpha. Tip: Decay can be used to reduce turnover, but decay values that are too large will attenuate the signal.

![pic9 (1).png](https://api.worldquantbrain.com/content/images/68s3CAL6Jmp2VQi-0-8SI4zVQFM=/217/original/pic9_1.png)

Truncation
Truncation sets the maximum weight for each stock in the overall portfolio. It aims to guard against excessive exposure to movements in individual stocks. The recommended setting is between 0.05 and 0.1 (entailing 5-10%).
Neutralization
Market risks and industry specific risks are prevalent risks within equities. However, these risks can be reduced by creating long-short neutral portfolios using a concept called neutralization. After neutralizing the portfolios to market or industry specific groups, no net position is taken with respect to that group, i.e. allotting the same amount of dollars in long (buying) and short (selling) positions. That way, you are less exposed to risk, whether the entire market goes up or down.
When Neutralization = “Market/Industry/Sub-industry” it does the following operation: Alpha = Alpha – mean(Alpha) where Alpha is the vector of weights.

![pic10.png](https://api.worldquantbrain.com/content/images/oe90T3rIXhTei2CRLQ83P4y2m0o=/227/original/pic10.png)

If the hypothetical book size is 20 million, we would end up investing $10 million in long positions and $10 million in short positions. Thus, no net position is taken with respect to the market. In other words, the long exposure cancels out the short exposure completely, making this hypothetical strategy market neutral.
The three different neutralization methods determine which groups are used for neutralizing Alpha values. The correct choice of neutralization depends on the logic or formula used by the Alpha. The results should indicate which neutralization will be most effective.


## WorldQuant Challenge

✨
    Summary


  
    This article explains the WorldQuant Challenge, an ongoing online competition where users are ranked based on the Alphas they submit, and why it can become a path toward Research Consultant opportunities. It summarizes how points, daily limits, and Bronze, Silver, and Gold levels work, including how higher levels unlock additional learning resources.

## Overview

The WorldQuant Challenge is a perpetual, online, solo competition. Users can submit Alphas to improve their scores and ranking.
Individuals who score 10,000 points may be eligible to receive an invitation for the research consultant opportunity, subject to other criteria(e.g. if they are residents in countries where the BRAIN consultant program is offered). Users who make it to Gold and Silver levels will have access to special training sessions and videos through the Events page.
New users are automatically enrolled into the challenge. The Leaderboard ranks all eligible users and can be filtered by country, university and/or city.

## Scoring criteria


### Summary

- Your score is based on the quantity and quality (performance in the 5 year in-sample period) of Alphas that you submit on the platform
- Your score also depends on quantity and quality of Alphas submitted by other users that day
- Score is calculated per day (EST timezone), and not per Alpha
- Highest daily score you can achieve is 2,000. Typically, this involves submitting 1 to 2 Alphas a day
- There are no negative points. Your score cannot decrease
- Scores refresh once every day at 3 AM EST
- Participants with the same score will have the same rank
- You can reach three levels in WorldQuant Challenge:- Bronze (score > 1,000)
- Silver (score > 5,000)
- Gold (score > 10,000)

### Details

Each day, all Alphas submitted by a user accumulated and two factors are calculated:
Quantity Factor: Larger the number of Alphas you submit during a day. Larger the factor, higher your score
Quality factor: Quality factor is calculated as an average of the quality factor of all Alphas submitted during the day. Larger the factor, higher your score. It depends on the following settings and results in the in-sample period:
- Universe (smaller universes get more score)
- SelfCorrelation (the lesser the better)
- Fitness (the higher the better)
- Delay (D1 Alphas contribute more to the score than D0 Alphas)
Both factors are then normalized across all the users who submitted at least one Alpha on that particular day. Your final daily score is then function of normalized Quantity and Quality Factors. The daily score is capped at 2,000 points.


## Intermediate Pack - Conditional Operators [3/3] 🥉


## Conditional Operators

TradeWhen Operator
Syntax: trade_when(Event_condition, Alpha_expression, -1)
The trade_when operator has several uses: it is used in order to change Alpha values under a specified condition, close Alpha positions simulated under a specified condition and to hold Alpha values in other cases. It is instrumental in reducing turnover.
The operator takes as input, the event condition and the Alpha expression. If exit condition is true, the Alpha is equal to NaN (does not trade). If exit condition is false and event condition is true, Alpha = Alpha expression. Finally, if exit condition is false and event condition is false, the Alpha is equal to the previous day’s Alpha, thus the same positions are held.
Example:
rank(trade_when(volume>adv20,-returns,-1)). Suppose we believe that stocks that give high returns today could give low returns tomorrow (this concept is known as “reversion”). We note that reversion is typically observed more profoundly in stocks showing high volume trading activity or high 'volatility' in stock returns. Thus, we should implement the Alpha expression based on only when the number of stocks traded today is higher than the monthly average by using trade_when(volume>adv20).
If-else Operator
Another conditional operator is the if_else operator. The syntax is as follows: if_else(Event_condition, Alpha_expression_1, Alpha_expression_2)

## Detailed Walkthrough of Creating an Alpha

The first and foremost step of building an Alpha is coming up with an Alpha idea. In the beginning, the Learn section of the platform is a good resource for sourcing ideas. For instance, the “Example” tab and Alpha concepts page are very useful. Here are some general guidelines to build Alphas:
Know your Operators: The second step of the research process is to implement your Alpha idea using operators. Hence, it is important to understand the concept of operators well. We recommend you go through the detailed operator descriptions before reading the research papers.
Formulating your alpha: The final step is to formulate your Alpha. This is where your understanding of the operators comes in. Try to replicate the idea suggested in the paper and assess its performance, then think of any improvements that can be made on this version using any additional operators / data.
We will take you through an example to show you how you can come up with an idea and refine it to create an Alpha.
Iteration 1
In this example we are using the if_else conditional operator, ts_delta(close,2) (difference of close price today and 2 days ago), volume (volume today) and adv20 (average daily volume in past 20 days) datafields.
Our Hypothesis is: If the stock price of a company has increased over the last 2 days, it may decrease in the future. Also, if the number of stocks bought and sold today is higher than the monthly average, then the reversion effect may be observed more profoundly.
Implementation: We will take positions according to the difference of close price today and 3 days ago with alpha_2 using the ts_delta operator. When current volume is higher than average daily volume, we will take a larger position by multiplying by 2 to get alpha_1. Simulation settings are left as default.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=3, neutralization=SUBINDUSTRY, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

event=volume>adv20;
alpha_1=2*(-ts_delta(close,3));
alpha_2=(-ts_delta(close,3));
If_else(event,alpha_1,alpha_2)
```


![pic11.png](https://api.worldquantbrain.com/content/images/mqhb7xwGxl5PrCVEQrz4bRCbW0U=/228/original/pic11.png)


![pic_155.png](https://api.worldquantbrain.com/content/images/KKvc6QqVmU1sEaOO6Wg6MsnBDc0=/243/original/pic_155.png)

The Alpha can’t be submitted but the results aren’t too bad either. This is a good sign for us and increases our confidence in the idea since our first implementation has shown decent results. Performance metrics give us a direction that we need to focus on increasing the fitness.
Iteration 2
In our first iteration, we used the if_else operator, what if we used the trade_when operator? We can try another implementation of our idea by entering our positions when current volume is higher than average daily volume, and maintain this position for the remainder of the quarter.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=4, neutralization=SUBINDUSTRY, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

event=volume>adv20;
alpha=(-ts_delta(close,3));
trade_when(event,alpha,-1)
```


![pic13.png](https://api.worldquantbrain.com/content/images/QqsSq3CUOiYEr58z9KtOqDnWteQ=/230/original/pic13.png)


![pic_175.png](https://api.worldquantbrain.com/content/images/qwcCDQC5hzep-FhMC6fFg-TBXdc=/244/original/pic_175.png)

Our turnover has decreased since we moved from if_else to trade_when operator and take positions in all the stocks. Our fitness has increased, going from 0.71 to 0.93. However, the fitness is still below 1 and remains un-submittable. Let’s see how else we can improve this idea.
Iteration 3
For iteration 3, we will use the same Alpha expression as Iteration 2 and adjust the simulation settings.
We will change decay to 2, neutralization to Industry and truncation to 0.01.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=2, neutralization=INDUSTRY, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

event=volume>adv20;
alpha=(-ts_delta(close,3));
trade_when(event,alpha,-1)
```

Here is the result:

![pic16.png](https://api.worldquantbrain.com/content/images/nyUZmPfnkW1kQ_M-K0cR8pDTrqw=/233/original/pic16.png)


![pic_193.png](https://api.worldquantbrain.com/content/images/S4dAm3palGmJ6n8G04pWqn3j6Hk=/245/original/pic_193.png)

We see a significant improvement in most of our performance metrics. Sharpe has increased from 1.75 to 1.93, fitness has improved from 0.93 to 1.07, but turnover has increased. Thus, we see from this iteration that this mean reversion strategy works better when it is industry neutralized, decay is lowered and truncation is reduced.
Summary:
You can use different implementations for the same idea on the BRAIN platform or use any of the numerous data fields at your disposal to improve an idea. Implementing new ideas will help you build higher Sharpe Alphas. After reading this Intermediate pack, you now have an array of operators and datafields at your disposal, let’s get simulating!
Some Additional Tips
- This paper lists 101 Alpha expressions. Although most are not submittable, they provide a good starting point. See if you can improve some of the simpler expressions, or explain them in words
- Reading helps. Research papers are helpful in guiding you to think in a certain direction, which you might otherwise miss completely. Before reading, also make sure that the dataset given in the research paper exists in BRAIN. This will save you a lot of time in case you read a research paper only to realize the dataset isn’t available.
- Do not spend an extraordinary amount of time improving a single idea either. Move on to another datafield or operator. Try to understand more about how each operator functions and the characteristics of each datafield.


# 【Getting Started】create-alphas


## Simulate your first Alpha

✨
    Summary


  
    This article covers the process of running a first Alpha simulation on BRAIN, from entering an expression to interpreting the initial results. It explains what a good Alpha generally looks like—stable PnL, reasonable turnover, limited drawdown, and strong Sharpe—and how users can submit an alpha.
Alphas are created and simulated on the Simulate page in the Alphas dropdown tab. To run your first simulation, click on the gear icon at the top right-hand side corner. This will open the settings panel. Here, select “US: TOP3000” for Region and Universe, “Subindustry” for Neutralization and apply your settings. Make sure both Code and Result are ticked by clicking on them. In the Alpha expression text box, enter -Delta(close, 5) for now and click on "Simulate". The Simulation Result page will show a graph for Cumulative Profit. This graph can be zoomed in to plot area for shorter time periods (1 month or 1 year).
[图片:first_alpha]
The display consists of 2 graphs, one for PnL vs. Time and the other for Sharpe Ratio vs. Time.
In the Stats tab, a good Alpha tend to have consistently increasing PnL and high Annual Return, Sharpe Ratio, % Profitable Days and Profit per Dollar Traded. It should have low Drawdown and Turnover. And more importantly, it shouldn’t have high fluctuations in the cumulative profit graph. If the standard deviation is low, there tends to be lesser fluctuations in the graph. If the graph shows high fluctuations/volatility, despite the returns being high, the Alpha will not be deemed good enough. An Alpha is considered to be “good” if:
- Its turnover is low, but not less than 1%
- Its Percentage Drawdown is less than 10%
- Its Sharpe is greater than 2.0 for delay 0 Alphas and greater than 1.25 for delay 1 Alphas
The graph above for Alpha expression -Delta(close, 5) shows several significant drawdowns, as well as a flattening of returns in 2017. The table below marks this Alpha as Inferior (Needs Improvement). PnL and Sharpe for 2017 drop low, and drawdown is large in 2014 and 2015. This Alpha is Inferior (Needs Improvement) due to high volatility and low returns.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=MARKET, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

-ts_delta(close, 5)
```


![stats](https://api.worldquantbrain.com/content/images/lCamCGS0yYrQ-bUoy0tnOH1hRpA=/43/original/first_alpha_stats.PNG)

Use the green refreshing button in the Correlation block to get the information about the correlation of the currently simulated Alpha with the Alphas in your own OS (Out-of-Sample) pool. This will be explained further in the Simulation Results page.
The image below shows the Properties of the Alpha. You can name your Alpha, assign a category and color code, and add user-defined tags to them. You can add a brief description about your Alpha for your reference. Suggestion - keep the number of user-defined tags low so that they don't proliferate and are easily searchable in the My Alphas page.

![properties](https://api.worldquantbrain.com/content/images/jltN00KXkYt2eAJDpyVnypHn8d4=/44/original/first_alpha_properties.PNG)

To Submit Alpha for OS Test, click the "Submit Alpha" button in the Submission tab of the results panel. This will check if the Alpha meets the Correlation and Sharpe criteria before submitting it.
Check out the below video for another example.


## Test Period

✨
    Summary


  
    This article explains the Test Period feature and why it helps reduce overfitting by separating development and validation within the in-sample period. It clarifies that the feature does not change the simulation itself, but changes how statistics and charts are split so users can better judge whether an Alpha generalizes.

![Settings dropdown](https://api.worldquantbrain.com/content/images/KzCW120eYiUuNb6ERHERlWEUqLk=/288/original/Settings_dropdown.png)

The Test Period is a feature designed to enhance your Alpha and SuperAlpha testing process. This tool allows you to set a separate test period from your IS period, providing a more flexible approach to testing your research ideas.
Using the Feature:
The Test Period feature is designed to help you avoid overfitting. It allows you to divide your In-Sample (IS) period into a Train and Test period. The Train period can be utilized to develop your Alphas and SuperAlphas, while the Test period is ideal for validating them. An Alpha or SuperAlpha that is developed based on the simulation results of Training Period and performs well in both periods is likely a strong candidate for submission and may have avoided overfitting.
While choosing a Test period does not directly affect the simulation, it influences the statistics and the visualization. The submission tests will run on the entire 5-year period, with the simulation running on the entire 5-year IS. However, if a testing period is chosen, the simulation stats will be divided into two sections: one covering the training period and another for the test period.
Navigating the Feature:
- Selecting the Test Period: In Simulation Settings, you can define a test period corresponding to the final 0-5 years of the IS period. By default, no test period is set (0 years).
- Visualizing the Test Period: The Stats Summary defaults to the training period. You can view the stats for the test period by clicking on the “Show test period” button.
- Identifying the Test Period on Graphs: The lines representing the test period on the graphs are colored orange.
- Choosing the Stats Summary: You can select between the Stats Summary for the test period or the entire IS period by choosing the “TEST” or “IS” in the Summary section, respectively.
- Hiding the Test Period: A button “Hide test period” allows you to hide the test period, if desired. Note that an Alpha or SuperAlpha can only be submitted when the Test Period is revealed by clicking on the “Show test period” button.
- Understanding the Stats: The yearly IS stats are divided between Train and Test periods, represented by blue and orange indicators respectively.

![Test Period Graph and Table.png](https://api.worldquantbrain.com/content/images/1RnCajncEttX4z-UdUdbZ0djH3Y=/425/original/Test_Period_Graph_and_Table.png)

A. Orange - test period PnL, Blue - Train period PnL. B. View IS summary by selecting different periods


## How to choose the Simulation Settings

✨
    Summary


  
    This article explains the key simulation settings on BRAIN and why they matter for turning an Alpha expression into a realistic portfolio. It shows how choices such as region, universe, delay, decay, truncation, neutralization, Pasteurization, NaN handling, and unit handling affect risk exposure, turnover, coverage, and final performance.
The settings panel can be found by clicking the Settings button at the top right hand corner of the Simulate page. You can specify parameters like language, instrument type, universe, delay, neutralization, etc., which will be applied to your next simulation after clicking the "Apply" button.

## Language

Fast Expression is available on BRAIN. To learn more, refer to Available Operators

## Instrument type

Only Equity instrument type can be used at the moment

## Region and Universe

The only region currently available to all BRAIN users is the US market. The regions Europe and Asia are currently available only to our research consultants.
Universe is a set of trading instruments prepared by BRAIN. For example, "US: TOP3000" represents the top 3000 most liquid stocks in the US market (determined by highest average daily dollar volume traded).

## Delay

Delay refers to the availability of data, relative to decision time. In other words, delay is the assumption of when we can trade stock once we decide on a position.
Assume that you are looking at the data today before market close and you decide that you want to buy stock. We can choose an aggressive approach and trade stock in the time left till market close. In this case, the position is based on data available on the same day (today). This is called Delay 0 simulation.
Alternatively, we could choose a conservative trading strategy and trade stock the next day(tomorrow). Then the position is achieved tomorrow and it is based on today’s data. In this case, there is a lag of 1 day. This is called Delay 1 simulation. In expression language, delay is applied automatically and you do not have to bother about it.

## Decay

This performs a linear decay function over the past n days by combining today’s value with previous days’ decayed value. It performs the following function:

$$
Decay\_linear(x,n)=\frac{x[date]*n +x[date-1]*(n-1)+...+x[date-n-1]}{n+(n-1)+...+1}
$$

Legal values for Decay: Integer 'n' where n >= 0. NOTE: Using negative or non-integer values for Decay will break simulations.
Tip: Decay can be used to reduce turnover, but decay values that are too large will attenuate the signal.

## Truncation

The maximum weight for each stock in the overall portfolio. When it is set to 0, there is no restriction.

Legal values for Truncation: Float 'x' where 0 <= x <= 1 (NOTE: Any values for Truncation outside this range can impact/break simulations.)
Tip: Truncation aims to guard from being too exposed to movements in individual stocks. The recommended setting is between 0.05 and 0.1 (entailing 5-10%).

## Neutralization

Neutralization is an operation used to make our strategy market/industry/sub-industry neutral. When Neutralization = “Market” it does the following operation:
Alpha = Alpha – mean(Alpha)
where Alpha is the vector of weights.
Basically, it makes the mean of the Alpha vector zero. Thus no net position is taken with respect to the market. In other words, the long exposure cancels out the short exposure completely, making our strategy market neutral.
When Neutralization = Industry or Subindustry, all the instruments in the Alpha vector are grouped into smaller buckets corresponding to industry or sub-industry and neutralization is applied separately to each of the buckets. For illustration of industry/subindustry classification, see GICS (note: this is not necessarily the same classification standard used by BRAIN platform).
To learn more about Neutralization, refer the Neutralization FAQ section.

![settings_view](https://api.worldquantbrain.com/content/images/1C1nl6f3g3jFuu-vDUjkkVADAdA=/24/original/settings_merged.png)


## Pasteurize


![simulation_settings_pasteurize.png](https://api.worldquantbrain.com/content/images/AU2Dt8D2W3HWchE9sAKAYJT4l1U=/444/original/simulation_settings_pasteurize.png)

Pasteurization replaces input values with NaN (pasteurizes) for instruments not in the Alpha universe. When Pasteurize = ‘On’, inputs to will be converted to NaN for instruments not in the universe selected in Simulation Settings. When Pasteurize = ‘Off’, this operation does not happen and all available inputs are used.

Pasteurized data has non-NaN values only for instruments in the Alpha universe. While pasteurized data contains less information, it may be more appropriate when considering cross-sectional or group operations. The default Pasteurize setting is ‘On’. Researchers can switch it to ‘Off’ and use pasteurize(x) operator for manual pasteurization.

Example
Assume the following settings are used: Universe TOP500, Pasteurize: ‘Off’. The following code calculates the difference between sector rank of sales_growth in Alpha universe and sector rank of sales_growth among all instruments:

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=4, neutralization=MARKET, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

group_rank(pasteurize(sales_growth),sector) - group_rank(sales_growth,sector)
```

The pasteurize operator in the first group_rank pasteurizes input to the Alpha universe (TOP500), while the second group_rank ranks sales_growth among all instruments.

## Nan Handling


![simulation_settings_nan_handling.png](https://api.worldquantbrain.com/content/images/tVRsAlPd040erK5r3XAiMgmJNQo=/443/original/simulation_settings_nan_handling.png)

NaNHandling replaces NaN values with other values. If NaNHandling: ‘On’, NaN values are handled based on operator type. For time series operators, if all inputs are NaN, 0 is returned. For group operators returning one value per group (e.g. groupmedian, groupcount), if the input value for an instrument is NaN, the value for the group is returned.

If NaNHandling : ‘Off’, NaNs are preserved. For time series operators, if all inputs are NaN, NaN is returned. For group operators, if the input value for an instrument is NaN, NaN is returned. Researchers should handle NaNs manually in this case. The default setting NaNHandling value is ‘Off’. Some ways to manually handle NaN values can replicate “On” behavior.

Example

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=4, neutralization=MARKET, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

ts_zscore(etz_eps, 252)
```

Assume NaNHandling = ‘On’. Then for a stock with etz_eps == NaN for all 252 days, 0 is returned. However, ts_zscore(x, d) also returns 0 when x == tsmean(x, d), which is different from x == NaN (“no data is available”). This means that NaNHandling = ‘On’ increases coverage, but may introduce ambiguous information into the Alpha.

If NaNHandling = ‘Off’, NaNs can be handled other ways:

is_nan(ts_zscore(etz_eps, 252)) ? ts_zscore(est_eps, 252) : ts_zscore(etz_eps, 252)

Here, est_eps is used when etz_eps has NaN value for all 252 days.

Example

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=3, neutralization=NONE, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

groupmax(sales, industry)
```

When NaNHandling = ‘Off’ and sales is NaN for a given instrument, the operator’s output is NaN. When NaNHandling = ‘On’ and sales is NaN for a given instrument, the operator’s output is the maximum value of sales in the instrument’s industry.

## Unit Handling

Unit Handling option allows raising a warning when incompatible units are used in an operator. This warning appears if expression uses data fields that are incompatible, for example, a warning will be shown for an attempt to add price to volume.


## ⭐ How BRAIN works

✨
    Summary


  
    This article explains what happens inside BRAIN when an Alpha is simulated, helping users understand how a written expression becomes a PnL chart. Using a small stock example, it shows how Alpha values are transformed through neutralization, normalization, book allocation, position sizing, and daily PnL calculation.
The below post illustrates in detail how the BRAIN platform works and what happens in the background when you simulate an Alpha. Even though you’ll never need to do these calculations yourselves, developing an intuition for them will help you in the Alpha making process.
Imagine market data being a matrix, with each row representing one date and each column representing one stock. For example, the matrix for close price data of stocks in universe US TOP3000 would look like this:

![1 table.png](https://api.worldquantbrain.com/content/images/290v4zN6dVd09ELH52-1BLCEtIg=/246/original/1_table.png)

When you input the simulation settings and click “Simulate”, the BRAIN platform will evaluate the Alpha expression against the matrix of market data for each date in a five year span, taking a long or short position for each financial instrument to generate the PnL chart.

![2_simulate_771x.png](https://api.worldquantbrain.com/content/images/NwdRXoZepImHCXsWwisSJipBYbQ=/259/original/2_simulate_771x.png)

Behind the scenes, seven steps, or operations, are performed before the final PnL chart is generated.
Normally, in an Alpha simulation, there would be between 200 and 3,000 stock instruments in the universe. But to better understand this concept, we’ll assume a hypothetical scenario in which the simulation universe has only eight stocks. We simulate the expression rank(-returns) with market neutralization, Delay 1 and Decay 0 settings for now.
The hypothesis in this expression is that we want to buy, or go long on, those stocks tomorrow that had negative or comparatively lower returns today, and we want to sell, or go short on, those stocks tomorrow that had positive or comparatively higher returns today.

We’ve used the rank operator, which ranks the input values inside the operator and return values equally distributed between zero and 1. This is an example of a reversion idea.

![3 table.png](https://api.worldquantbrain.com/content/images/21_y9-wzhl0hc08V2_q6iBlIGOg=/249/original/3_table.png)

In Column B, we have the eight stocks in the Alpha vector. Column C shows the returns of these stocks as of February 1st. These serve as the input data of the Alpha expression.
Step1: Evaluate the expression for each stock to generate the Alpha vector for the given date.
In our case, this date would be February 2nd, because we’ve assumed Delay 1 settings. The Delay 1 setting uses data as of T-1 date to create the Alpha vector as of T date.
To produce the Alpha vector, the simulator performs the rank operation on negative returns and produces a vector of values corresponding to each stock.

![4 table.png](https://api.worldquantbrain.com/content/images/XpIzC8CMeVY_hhMY01UeksNeu6g=/250/original/4_table.png)

The resulting vector depends on the operators used in the Alpha expression. In our case, since we’ve used the rank operator, we see equally distributed values between 0 and 1 in Column D. Note that the stock with the lowest return has the highest value, and vice versa, in line with our hypothesis.
Step 2: From each value in the vector, subtract the average of the vector values in the group. Sum of all vector values = 0. This is called neutralization.
The group can be the entire market, but we can also perform this neutralization operation on sector, industry or subindustry groupings of stocks.

![5 table.png](https://api.worldquantbrain.com/content/images/bSCbjW3xSTCOReSxQDS9SANd-XA=/251/original/5_table.png)

Since we have only eight stocks in our simulation universe, we’ve assumed to neutralize the stocks over the market.
So we take the average of the numbers in Cell D12 and subtract the average from each stock. This gives us a new vector in Column F. Note that both the sum and the average of these new numbers are now zero. Also, the sum of positive values is equal to the sum of negative values.
Step 3: The resulting values are scaled or ‘normalized’ such that absolute sum of the Alpha vector values is 1. These values can be called as normalized weights.

![6 table.png](https://api.worldquantbrain.com/content/images/MAMy_pb98V3wa96cybcwjrmnOEM=/252/original/6_table.png)

That means, we sum the absolute values of each row and find the sum, which is 2.3. Then we divide each row by this sum, which results in normalized values. By normalize, we mean that the total absolute sum of Column H is 1. We can also call this vector a normalized vector of weights.
Note: On each iteration/day, the expression rank(-returns) will have access to all the data for returns up to that day, and the matrix will grow by one line every day until it reaches the most recent date. The role of the expression is to transform the input matrix to an output vector of weights as we see in this hypothetical example.
Step 4: Using normalized weights, the BRAIN simulator allocates capital (from a fictitious book of $20 million) to each stock to construct a portfolio.

![7 table.png](https://api.worldquantbrain.com/content/images/0zjHFMsINZDVlpwLEVA_skZ2-es=/253/original/7_table.png)

Column J has a total of $20 million of fictional money allocated to the stocks, using the normalized weights in Column H. This means we have a position of minus $4.4 million in Stock 1 — that is, we’ve shorted $4.4 million worth of Stock 1 — and a long position of $0.6 million in Stock 5. That is, we’ve invested $0.6 million in Stock 5.
This is called long-short market neutralization, and it’s the backbone of creating these predictive models, or Alphas, on BRAIN. With this technique, a strategy can have the potential to be profitable regardless of the direction of the market.
Step 5: Calculate next day PnL generated by the Alpha based on observed stock returns the next day
That is, after allocating dollar positions on the stocks, we calculate the PnL generated by each stock, based on the returns each stock had that day.

![8 table.png](https://api.worldquantbrain.com/content/images/V_X2U8gzlp9lsHoc6cyieR9dRDM=/254/original/8_table.png)

Suppose the actual returns on these stocks as of February 2nd are as shown in Column K. We see that although we expected Stock 1 and Stock 2 to fall in price, they actually went up, so we had a loss, shown in Column L.
We expected Stock 6 to go up in price, but it stayed flat. So we were wrong about three stocks, but we were right about five. In total, we made a gain of $0.03 million on this day with our Alpha, calculated by adding the PnLs of all stocks in our vector. This is how the simulator calculates the PnL generated by the Alpha for any given date.
Step 6: Perform the operations in Step 1 to Step 5 for each date in a several-year history span also called the In-sample period (IS) to get daily PnL generated for each day
For each day, the expression is evaluated and the values in the Alpha output vector represent the weights to allocate to each stock. Alpha weights are not how much you want to buy or sell, but a weighting position you would reach this day. These weights are multiplied by book size (total money invested in the portfolio) to get the dollar value held in each stock. For example, if the Alpha weight (after neutralization and scaling) for MSFT is 0.2423, then we’ll have MSFT stocks with the total value 0.2423*book size.
The weight can be negative, meaning you would take a short position on these stocks. If the value is positive, you would take a long position on these stocks, i.e. buy the stocks. A NAN value would mean no weight is allocated to that instrument (i.e. no money is allocated). The value of stocks you buy/sell on a particular day is determined by the difference between weights today and weights yesterday. The percentage of your portfolio traded in a day (by dollar value) is called ‘turnover’. The turnover reported in simulation results is the average daily turnover over the simulation.
Step 7: Calculate the cumulative PnL of the Alpha from the start of the in-sample period to get the PnL chart of the Alpha.
Based on those daily positions, PnL is calculated and displayed. By default, the BRAIN platform will normalize your weights (according to the operations you enter) and create a portfolio of $20 million (total booksize) worth of equity. (Note that a portfolio is just a collection of securities.)
This can be better understood with the help of the PnL chart of the Alpha in our example rank(-returns)

![How BRAIN Works PnL Chart.png](https://api.worldquantbrain.com/content/images/gaxwY6YwJ4u5MI2hkXYt8I7ssBs=/426/original/How_BRAIN_Works_PnL_Chart.png)

In this chart, we have an IS period of five years, from February 2016 to January 2021. Using the steps from the example, the simulator would calculate the daily PnL of the Alpha and derive the cumulative PnL chart, as we see here. Note that the two years from February 2021 to January 2023 are not visible to us in the simulation window. That’s called the out-of-sample, or the OS, period. After you submit an Alpha, several tests are run to analyze the Alpha’s performance in the OS period. An Alpha that passes both the in-sample and out-of-sample tests can be said to be a robust Alpha.
This is how the BRAIN simulator creates the PnL chart from an Alpha.
In our example, we’ve assumed that we’re using market neutralization and Decay 0 settings. But if we used any other neutralization settings, the same operations would be performed on the Alpha.
Say we have 80 stocks in our simulation universe — ten industries with eight stocks each. The simulator would perform the same operations (first Step 1 to Step 5) on each of the ten groups and finally add the PnL from each group to get the daily PnL of the Alpha and create the cumulative PnL chart (Step 6 and Step 7)
However, if we introduce decay into our Alpha settings, an additional step must be performed to get the final Alpha vector.
Suppose we use a decay of 3 in our simulation settings. The final vector of weights in the Alpha would be calculated by combining today’s value with the previous day’s decayed value. In our example, we calculated the normalized weights in the Alpha as of February 2nd. Let’s assume that the normalized weights of stocks in the Alpha vector on February 1st and January 31st are as shown in Columns N and O, respectively.

![10 table.png](https://api.worldquantbrain.com/content/images/RC4miaFltfYX2hKtqxeCgKLZe1M=/256/original/10_table.png)

Then the final weights in the Alpha would be calculated using the given weighted average formula:

$$
Decay\_linear(x,n)=\frac{x[date]*n +x[date-1]*(n-1)+...+x[date-n-1]}{n+(n-1)+...+1}
$$

which is implemented in Column P. Using this new derived vector, the simulator would calculate the daily PnL and consequently the cumulative PnL chart. Note that even if decay is used, more weight is assigned to the most recent values. So decay is an important factor in reducing transaction costs or turnover, as it includes information from previous days, preventing the Alpha from being reactive.
To summarize, once we input the Alpha expression and simulation settings in the BRAIN simulator, it performs the operations discussed above to take long or short positions for each financial instrument and generates the PnL chart.


## Introduction to BRAIN Expression Language

✨
    Summary


  
    This article introduces Fast Expression, BRAIN’s proprietary language for writing and testing Alpha ideas, and explains why it was designed as a simplified pseudo-code syntax so researchers can focus on investment logic rather than programming mechanics. It walks through the core building blocks—data fields and operators—and the basic punctuation rules needed to write a valid expression.

## What is Fast Expression?

“Fast expression” is a proprietary programming language used by WorldQuant BRAIN that is designed to make it easier to write and test financial models. The language can be thought as a form of pseudo code, which uses natural language and simple programming constructs to convey the logic of the algorithm.
The goal of using “Fast expression” on BRAIN is to provide a clear and concise way to express complex ideas and algorithms that can be easily understood by other developers and researchers. By abstracting away the details of the underlying implementation, it can allow BRAIN users to focus on the high-level logic of their algorithms, rather than getting bogged down in the implementation details.

## Characteristics of Fast Expression

Just like how an English sentence consists of a subject, verb and object; Fast expression can include data fields, operators and numerical values.

### Data fields

Data fields refer to a named collection of data, for example 'open price' or 'close price'.

![Datasets and data fields](https://api.worldquantbrain.com/content/images/IaAoDv9Y8tslj4pCv6M9pFU6TWM=/177/original/dataset_1.png)


### Operators

Operators refer to a set of mathematical techniques required to implement your Alpha ideas.

![Operators](https://api.worldquantbrain.com/content/images/0kiNQvb4d7dnltnIbeuU-K7zL_4=/178/original/Operators_1.png)


## Further Knowledge of Fast Expression


![Punctuation](https://api.worldquantbrain.com/content/images/Qvkynvp_PtZnsLtCWadN9FkSEZ4=/179/original/Punctuation.png)

- /* helps to create block comments that span multiple lines of text, while */ denotes the end of the comment. Comments consist of explanatory text to help understand what the code does. [1]
- ; (semicolon) acts as a semicolon in a sentence, separating the end of one sentence from the beginning of another sentence. For the last line of the code (line 13) ; is not needed. [2]
- The last sentence of the entire expression is the Alpha expression that the BRAIN simulator use to calculate the positions to take in each stock. [3]
Lastly, Fast expression does not have classes, objects, pointers, or functions.
In summary, Fast expression provides a clear and concise way for users to express complex ideas and algorithms. Don’t worry if you’re not familiar with Fast expression yet. With a bit of practice, we believe you’ll pick it up in no time!


# 【Getting Started】examples


## ⭐ Alpha Examples for Beginners

✨
    Summary


  
    This article covers beginner-friendly Alpha examples that show how simple economic hypotheses can be translated into working BRAIN expressions. Rather than encouraging users to copy formulas directly, it explains the reasoning behind each idea and offers practical settings and improvement hints for building better signals.

## Operating Earnings Yield

Hypothesis
If the operating income of a company is currently higher than its past 1 year history, buy the company’s stock and vice-versa.

Implementation
Using ts_rank to identify current performance of the company compared to its own history, using the fundamental data field "operating_income".

Hints to Implement
Rather than comparing the value directly, can calculating a ratio that includes stock market moves, improve the signal?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=SUBINDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

ts_rank(operating_income,252)
```


## Appreciation of liabilities

Hypothesis
An increase in the fair value of liabilities could indicate a higher cost than expected. This may deteriorate the company's financial health, potentially leading to lower profitability or financial distress.

Implementation
Go short when there is an increase in the fair value of liabilities within a year and long when the opposite occurs using fundamental data.

Hints to Implement
Could observing the increase over a shorter period improve accuracy?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=SUBINDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

-ts_rank(fn_liab_fair_val_l1_a,252)
```


## Power of leverage

Hypothesis
Companies with high liability-to-asset ratios – excluding those with poor financial health or weak cashflows – often leverage debt as a strategic tool to pursue aggressive growth initiatives. By effectively utilizing financial leverage, these firms are more likely to deliver outsized returns, as they reinvest borrowed capital into high-potential opportunities.

Implementation
Use the ‘liabilities’ and ‘assets’ to design the ratio.

Hint to improve the Alpha
This ratio can vary significantly across industries. Would it be worth considering alternative neutralization settings?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=MARKET, truncation=0.01, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

liabilities/assets
```


## Earnings Yield Momentum

Hypothesis
Stocks whose earnings yield has been high more often over the last quarter, relative to their own history, may be undervalued thus we should long them

Implementation
Use EPS-to-price ratio as earnings yield proxy, compare over its own past, and compare it within its industry.

Hint to improve the Alpha
Use NAN HANDLING to preprocess data and boost the performance

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=INDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

group_rank(ts_rank(est_eps/close, 60),industry)
```


## Short-Term Sentiment Volume Stability

Hypothesis
A high 10-day standard deviation of sentiment volume for a stock means that investor attention is unstable, with frequent spikes and drops in how much the stock is discussed. This unstable attention is often driven by short-lived news or hype and may lead to noisy, unsustainable price moves, causing the stock to underperform afterward.

Implementation
Take the 10-day rolling standard deviation of relative sentiment volume scl12_buzz and negate it.

Hint to improve the Alpha
Would observing stability over a shorter horizon be more effective for more liquid stocks?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=INDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

-ts_std_dev(scl12_buzz, 10)
```



## ⭐ Alpha Examples for Bronze Users 🥉

✨
    Summary


  
    This article covers Bronze-level Alpha examples that help users move from basic valuation or volatility concepts to testable expressions. It explains the hypothesis behind each idea, how it can be implemented, and how users can improve the signal using fundamental, analyst estimate, and options data.

## Valuation based on cash flow

Hypothesis
A lower EV/CF usually suggests the company is becoming cheaper relative to its cash-generating ability; a higher multiple suggests it’s getting more expensive.
Implementation
Use ts_zscore to standardize the chang of the ratio and group_rank to control the turnover.
Hint to Improve Alpha
There are various types of cash flow, and switching the type used in the metric may improve its performance.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=INDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

group_rank(-ts_zscore(enterprise_value/cashflow, 63),industry)
```


## Overpriced stocks

Hypothesis
When analyst price target estimates (est_ptp) and free cashflow estimates (est_fcf) move highly in sync over the past month (high positive correlation), it may signal that the market has already fully priced in the cash flow expectations into price targets — leaving little room for further upside.
Implementation
Using est_ptp to capture price estimate and est_fcf to capture free cash flow and calculate the dynamics between them with ts_corr.
Hint to Improve Alpha
The window of 1 year might be too long to react on the price correction. Try shorter window.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=MARKET, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

-ts_corr(est_ptp,est_fcf,252)
```


## Volatility arbitrage

Hypothesis
Higher volatility is often observed during bearish markets, while lower volatility is typically seen during bullish markets. A lower Parkinson's volatility coupled with a higher implied volatility may suggest that there could be a stronger bullish sentiment for the stock in the future.
Implementation
Long the stock if its implied volatility significantly exceeds its historical volatility and short the opposite
Hint to Improve Alpha
Can you use ts_backfill to avoid missing data on certain days?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP200, delay=1, decay=0, neutralization=SECTOR, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

implied_volatility_call_120/parkinson_volatility_120
```



## ⭐ Alpha Examples for Silver Users🥈

✨
    Summary


  
    This article covers more advanced Alpha examples for Silver users, showing how richer datasets and operators can support more nuanced investment ideas. It explains how concepts such as implied volatility spreads, peer performance gaps, cash flow quality, and news reactions can be implemented and refined in BRAIN.

## Implied Volatility Spread as a predictor

Hypothesis
If the Call Open interest is higher than the Put Open interest, the stock may rise based on the intensity of the implied volatility spread or vice versa.
Implementation
Use 'trade_when' operator, with condition on the call-put open interest ratio. If it is less than unity, go long on stock based on intensity of the (Implied Volatility) IV spread, using option data.
Hint to improve the Alpha
Can using custom neutralization on the Alpha based on self-created groups (like historical volatility) help improve sub-universe performance? Use floor or bucket operator combined with rank operator to implement custom neutralization

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=4, neutralization=MARKET, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

trade_when(pcr_oi_270 < 1, (implied_volatility_call_270-implied_volatility_put_270), -1)
```


## 6-Month Call–Put Volatility Skew

Hypothesis
When call implied volatility is higher than put implied volatility relative to average ATM volatility, options traders may be more focused on upside moves than downside risk, indicating bullish sentiment.
Implementation
Take the ratio of the difference between 6‑month call implied volatility and 6‑month put implied volatility over the 6‑month mean implied volatility and prefer stocks with higher values.
Hint to improve the Alpha
Preprocess data with ts_backfill() to pass the Weight Test. Also, the turnover is too high, can you come up with ideas to reduce it?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=0, decay=0, neutralization=SUBINDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

(implied_volatility_call_180- implied_volatility_put_180)/implied_volatility_mean_180
```


## 5-Day Peer vs. Stock Performance Gap

Hypothesis
If peers have done much better than the stock, the stock may be a short-term laggard that could mean-revert up
Implementation
Comparing the 5-day cumulative return of peer group to the 5-day cumulative return of the stock
Hint to improve the Alpha
When the gap is small and volatile, the signal may trade too much. Can you use trade_when to execute trades only when the gap is significant?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=SECTOR, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

cum_rel_return = (1+ts_delay(rel_ret_all,4))*(1+ts_delay(rel_ret_all,3))*(1+ts_delay(rel_ret_all,2))*(1+ts_delay(rel_ret_all,1))*(1+rel_ret_all);
cum_return = (1+ts_delay(returns,4))*(1+ts_delay(returns,3))*(1+ts_delay(returns,2))*(1+ts_delay(returns,1))*(1+returns);
cum_rel_return -cum_return
```


## Investing for the Future

Hypothesis
The firms those invest more and more to the long-term may get more profit in the future than those who do not thus we should long them
Implementation
Use fnd6_newqv1300_ivltq as the long-term investment measure. Backfill it over 60 days and sum over 252 days to create a rolling yearly long-term investment series.
Run ts_regression( … , ts_step(1), 756, rettype = 2) over 3 years with ts_step(1) as the time variable; this extracts the trend of yearly long-term investment.
Hint to improve the Alpha
Can you boost performance by adding more weight to firms that also have recently increasing revenue?

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=SUBINDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

ts_regression(ts_sum(ts_backfill(fnd6_newqv1300_ivltq,60),252),ts_step(1),756,rettype = 2)
```


## Free Cash Flow Quality and Inventory Efficiency Signal

Hypothesis
Companies with persistently high estimated operating cash flow relative to their capital expenditure are expected to outperform. This reflects superior free cash flow generation, which the market tends to reward with higher valuations over time.
Implementation
Using est_cashflow_op - est_capex as Proxy for Free Cash Flow quality then normalize across time series (252-day window) and smooth signal with ts_decay.
Hint to improve the Alpha
When those same companies also show a dramatic improvement in inventory turnover (>50% better than a year ago), the signal is amplified — suggesting accelerating business momentum.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=2, neutralization=INDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

ts_decay_linear(ts_scale(est_cashflow_op,252),22)-ts_decay_linear(ts_scale(est_capex,252),22)
```


## Bull Trap

Hypothesis
When the multi-day slope of first-minute reactions is deteriorating but a large up-spike occurs today, it flags potential trap.
Implementation
Compute the 5‑day slope of first‑minute news reactions using ts_regression on news_pct_1min with rettype =2, then multiply the negative of the recent max post‑news upside return by the absolute value of this slope. Finally, winsorize the result with std = 4 to normalize extreme values and use it to flag potential bull traps.
Hint to improve the Alpha
Try to improve turnover.

```text
# settings: instrumentType=EQUITY, region=USA, universe=TOP3000, delay=1, decay=0, neutralization=INDUSTRY, truncation=0.08, pasteurization=ON, unitHandling=VERIFY, nanHandling=OFF, language=FASTEXPR, maxTrade=OFF

slope = ts_regression(ts_backfill(news_pct_1min,60), ts_step(1), 5, rettype=2);
winsorize(-ts_backfill(news_max_up_ret,60) * abs(slope),std = 4)
```



# 【Interpreting Results】interpret-results


## Clear these tests before submitting an Alpha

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


## Parameters in the Simulation results

✨
    Summary


  
    This article explains the main metrics shown on the simulation results page and why each one matters when evaluating an Alpha. It connects return, Sharpe, IR, fitness, turnover, margin, drawdown, PnL, self-correlation, and Alpha status to the broader question of whether a signal is stable, useful, and worth submitting.
In the Simulation result page, you will find a ratings panel in the Stats tab of Results that says Spectacular, Excellent, Good, Average or Needs Improvement depending on your Alpha’s Fitness as shown below:

| Label | Fitness for Delay 1 | Fitness for Delay 0 |
|---|---|---|
| Spectacular | > 2.5 | > 3.25 |
| Excellent | > 2 | > 2.6 |
| Good | > 1.5 | > 1.95 |
| Average | > 1 | > 1.3 |
| Needs Improvement | <= 1 | <= 1.3 |


## Return

Return is the gain or loss of a security or portfolio in a particular period. Return consists of the income received plus capital gains, relative to the amount of the investment. In BRAIN, return = annualized PnL / half of book size.

## Sharpe and IR

Information ratio (IR) measures the prediction ability of a model. In BRAIN, it is defined as the ratio of a portfolio’s mean daily returns to the volatility of those returns:

$$
IR = \frac{mean(PnL)}{stdev(PnL)}
$$

where PnL is the daily profit and loss, in dollars.
Sharpe is the annualized version of the IR statistic, i.e. Sharpe = sqrt (252)*IR ≈ 15.8*IR; where 252 is the average number of trading days (days the markets are open) in the USA in a year.
Sharpe or IR measures the returns of an Alpha while attempting to identify its consistency. The higher the IR, the more consistent the Alpha’s returns are, and consistency is an ideal trait. High Sharpe (or IR) is more desirable than just high return.
Note: Sharpe and IR may be defined somewhat differently elsewhere than in BRAIN.

## Fitness

Fitness of an Alpha is a function of Returns, Turnover and Sharpe:

$$
Fitness = Sharpe \cdot \sqrt{\frac{abs(Returns)}{max(Turnover,0.125)}}
$$

Good Alphas have high fitness. You can optimize the performance of your Alphas by increasing Sharpe (or returns) and reducing turnover. Improving one factor normally has an adverse impact on the other factor. As you work on optimizing your Alpha, an improvement in its fitness is an indication that your changes are having a positive impact.

## Cumulative PnL Chart

Cumulative PnL Chart: A graph (shown below) of an Alpha’s performance (PnL) over entire simulation. This graph can be zoomed in by clicking and dragging below the plot area. Start and end dates for PnL plotting can also be changed here. Clicking the Sharpe Ratio in dropdown menu at the upper right from PnL graph displays the Sharpe ratio graph (Sharpe over time). Make sure that the PnL graph has an upward trend, the Sharpe is high and the Drawdown is kept to a minimum.

![Cumulative PnL](https://api.worldquantbrain.com/content/images/q9drQriu1gSqBNnw2eoWE6U88VY=/9/original/Cumulative_PnL.png)


## IS Summary

IS Summary: Scrolling down to the Stats block (shown below) of the simulation results shows various metrics about the Alpha's performance.

![IS_Result.PNG](https://api.worldquantbrain.com/content/images/Mo8HCP_leffAynw_hsX6NAj4XKc=/260/original/IS_Result.PNG)

Year: The year on which the data was simulated. The last row shows the Alpha’s performance over all years.
Long/Short Count: The number of instruments in long or short positions, respectively.
Sharpe: Sharpe = IR * Sqrt(252), where IR = Avg(PnL)/Std_dev(PnL) over the observed time period.
Fitness is defined in the Alpha Performance help page: Fitness = Sharpe * sqrt(abs(Returns) / max(Turnover, 0.125)).
Returns: The return on capital traded: Annual Return = Annualized PnL / Half of Book Size. It signifies the amount you made or lost during the period observed and is expressed in %. Book size refers to the amount of capital (money) used to trade during the simulation. Book size is constant and is set to $20 million every day throughout the simulation. Profit is not reinvested, and losses are replaced by cash injection into the portfolio. BRAIN assumes you have $10 million and will invest in assets up to $20 million. This is called leverage. Performance (like Returns, Sharpe) is computed on a base of $10 million.
Turnover: Turnover signifies how often one trades. It can be defined as the ratio of value traded to book size. Daily Turnover = Dollar trading volume/Book size. Good Alphas have low turnover, since low turnover means lower transaction costs.
Margin: The profit per dollar traded; calculated as PnL divided by total dollars traded for a given time period.
PnL: Profit and Loss (PnL) is the money that the positions and trades generate (which means it is the amount of money you lost or made during the year), expressed in dollars.
daily_PnL = sum of (size of position * daily_return) for all instruments, where the daily return per instrument = (today’s close / yesterday’s close) – 1.0.
Drawdown - the largest reduction in PnL during a time period, expressed as a percentage. It is calculated as follows: find the largest peak to trough drawdown in PnL, and divide its dollar amount by half of book size ($1

## Self-Correlation

Generate Self Correlation: Clicking the Down Arrow button in a Self Correlation row will produce a table with the performance statistics of up to the 5 most correlated Alphas you submitted that qualified for OS testing. This information is meant to help the user ensure they have a diverse set of Alphas. This information can also be accessed by clicking on the Alpha in the Alphas page.

![Correlation](https://api.worldquantbrain.com/content/images/6nYq2R2YwLwHF4Vx5OySMgMjbXo=/39/original/Correlation.PNG)


## IS, Semi-OS & OS

The rolling 5-year In-Sample simulation period begins seven years ago and ends two years ago, updating daily. Using simulation settings, you can divide your In-Sample (IS) period into a Train and Test period. The Train period can be utilized to develop your Alphas and SuperAlphas, while the Test period is ideal for validating them. An Alpha developed based on the simulation results of training period and performs well in both periods is likely a strong candidate for submission and may have avoided overfitting.
The latest two years of data, the Semi-OS, are hidden for scoring and testing purposes. Consultants have access to a 10-year In-sample period, instead of 5-year.
Keeping the last 2 years of data hidden leads to higher confidence in the Out-Sample (OS) performance of Alphas and their scores. Statistics shown in the OS Tab of My Alphas page will be populated as data becomes available by each passing day.

![IS, Semi OS and OS](https://api.worldquantbrain.com/content/images/GBxJv7oA55p6vNjbyby5-t8lTIw=/290/original/image_2.png)


## Alpha Statuses

- Following successful simulation, the Alpha is labeled as "UNSUBMITTED."
- Upon submission, the Alpha is assigned the "ACTIVE" status.
- For consultants, ACTIVE Alphas are qualified to accumulate weight and are eligible to contribute to the consultants' quarterly payments, as further described in their respective consulting or service agreements. This ACTIVE status will be kept until the dataset they rely upon is decommissioned or if WorldQuant otherwise decommissions an Alpha, in its discretion.
- In case the dataset in no longer available or there is prolonged underperformance of the Alpha in the Out-Sample period, the Alpha's status is revised to "DECOMMISSIONED".
- Decommissioned Alphas do not accrue weight and are not eligible to contribute to your quarterly payment.

![Alpha Lifecycle](https://api.worldquantbrain.com/content/images/YmSm8cBVOMDvyDAQbW2aqo7AiaU=/279/original/lifecycle_alpha_latest.png.jpg)



## How to pass the Sub-universe test? 🥈

Sub-universe test is one of the robustness tests performed on an alpha by the BRAIN platform before submission. In simple words, it ensures that your alpha works not only in the universe you are trying to submit, but that it would also work in the next more liquid (or smaller) universe to some extent.
E. g. if you are trying to submit an alpha on USA TOP3000, the platform will also check its performance on USA TOP1000. If it performs poorly, then it means that your alpha is generating most of the profit on the non-liquid portion of stocks, which is one of the signs that your alpha is not robust enough and most likely will not perform as well as expected in out-of-sample testing. That’s why such alphas are not allowed to be submitted on Brain.
Technical details:
- The threshold to pass the sub-universe test is defined by the formula:
subuniverse_sharpe >= 0.75 * sqrt(subuniverse_size / alpha_universe_size) * alpha_sharpe
- Sub-Universe Sharpe is calculated using PnL of Alpha obtained through the following process (notice that it is similar to the Sharpe of an alpha simulated in the sub-universe, but not exactly the same, as you will see in the example below):- Pasteurize to the target universe, that is, for all stocks not in the sub-universe, assign value of NaN
- Apply market neutralization to resulting set (subtract mean of all values from each value) and then scale Alpha back to original size.
- Calculate PnL using resulting Alpha values

Consider an alpha in USA TOP3000 which fails sub-universe test:

![check111.png](https://api.worldquantbrain.com/content/images/1wfhNpE5XxOjla9kRCkMef4-U6w=/262/original/check111.png)


![Subuniverse 3.png](https://api.worldquantbrain.com/content/images/YmzeSY0hG6D_LPaNmL_uiF2upS8=/263/original/Subuniverse_3.png)

Notice cutoff 0.75 * sqrt(subuniverse_size / alpha_universe_size) * alpha_sharpe = 0.75 * sqrt(1000 / 3000) * 2.73 = 1.18
Let’s check this alpha performance on next more liquid universe, TOP1000

![subuniverse 5.png](https://api.worldquantbrain.com/content/images/RyI4S_xylf7vnzH7LYZhlI4-Oc8=/264/original/subuniverse_5.png)


![subinverse 6.png](https://api.worldquantbrain.com/content/images/j0s5ua5v4ni94ys_tskBOA9TYBM=/265/original/subinverse_6.png)

As you see, Sharpe ratio degraded significantly to 1.17, less than the cutoff of 1.18.

Tips to help you improve your alpha(s) and pass the sub-universe test:
- Avoid using multipliers related to the size of the company in your alphas, e.g. rank(-assets), 1 – rank(cap), etc. These multipliers may significantly shift the distribution of your alpha weights to more/less liquid side and it may affect the sub-universe performance
- Try decaying separately the liquid and non-liquid parts of your signal. As a proxy for liquidity you can use cap or volume*close, for example instead of
“ts_decay_linear(signal, 10)”
you can try
“ts_decay_linear(signal, 5) * rank(volume*close) + ts_decay_linear(signal, 10) * (1 – rank(volume*close))”
- Check out your alpha improvements step by step, maybe one of them resulted in better stats, but at the same time alpha started to fail sub-universe test?
- Try these tips to improve overall Sharpe of your alpha
- If nothing helps - don’t get upset. Some signals are just not robust. It is always sad to discard an alpha with good IS performance, but remember: your long-term success as a quant depends on how your alphas will perform in out-of-sample, not during in-sample simulation. Most likely, you just dodged a bad alpha.


# 【Data】understanding-data


## Understanding Data in BRAIN: Key Concepts and Tips

✨
    Summary


  
    This article explains the core data concepts in BRAIN and why understanding a field’s coverage, frequency, and value behavior is essential before using it in an Alpha. It helps users move from guessing with unfamiliar fields to testing whether a dataset actually supports a meaningful investment signal.

## Data Fundamentals


### Data Field

A named collection of data, which has constant type and business meaning. For example, 'open price' is of constant type (numeric), and it consistently means the price of a security at the starting time of the trading period. 'Close price' has the same type as 'open price', but it’s a different field as it differs in business meaning.
A Dataset is a collection of Data Fields. Dataset can be identified by its name (text format, longer and explanatory) or its dataset ID (short alphanumeric format, only relevant for advanced scripting).

#### Matrix

Basic type of field which has just one value of every date and instrument. There is no special syntax for using this in simulation. Some examples of matrix fields are close, returns, cap.

#### Vector

Type of field which has more than one value for every date and instrument. Vector data fields have to be converted into matrix data fields using vector operators before using with other operators and matrix data fields. Otherwise, an error message will be returned.
You can learn more about it here: Vector data fields

![vector desc.png](https://api.worldquantbrain.com/content/images/9Sm7kRCELQv-CNQI9qqQd8Fb3G8=/160/original/vector_desc.png)


### Dataset

A source of information on one or more variables of interest for the WorldQuant investment process. A collection of data fields. For example: “price volume data for US equities” or “analyst target price predictions for US equities". See Datasets.

## Tips on working with new data

WorldQuant BRAIN has thousands of data fields for you to create Alphas. But how do you quickly understand a new data field? Here are 6 ways. Simulate the below expressions in “None” neutralization and decay 0 setting. And obtains insights of specific parameters using the Long Count and Short Count in the IS Summary section of the results.

| Sr. No | Expression | Insight |
|---|---|---|
| 1 | datafield | % coverage, would approximately be ratio of (Long Count + Short Count in the IS Summary )/ (Universe Size in the settings) |
| 2 | datafield != 0 ? 1 : 0 | Coverage. Long Count indicates average non-zero values on a daily basis |
| 3 | ts_std_dev(datafield,N) != 0 ? 1 : 0 | Frequency of unique data (daily, weekly, monthly etc.).  Some datasets have data backfilled for missing values, while some do not. The given expression can be used to find the frequency of unique data field updates by varying N (no. of days).  Data fields with a quarterly unique data frequency tend to see a Long Count + Short Count value close to its actual coverage when N = 66 (quarter). When N = 22 (month) Long Count + Short Count tend to be lower (approx. 1/3rd of coverage) and when N = 5 (week), Long Count + Short Count tend to be even lower. |
| 4 | abs(datafield) > X | Bounds of the data field. Vary the values of X and see the Long Count. For example, X=1 will indicate if the field is normalized to values between -1 and +1? |
| 5 | ts_median(datafield, 1000) > X | Median of the data field over 5 years. Vary the values of X and see the Long Count. Similar process can be applied to check the mean of the data field. |
| 6 | X < scale_down(datafield) && scale_down(datafield) < Y | Distribution of the data field. scale_down acts as a MinMaxScaler that can preserve the original distribution of the data. X and Y are values that vary between 0 and 1 that allow us to check how the data field distribute across its range. |

For example, if you simulate [close <= 0], You will see Long and Short Counts as 0. This implies that closing price always has a positive value (as expected!)

## Dataset Value Score (available for Consultants only)

Dataset Value Score is a measure which signifies underutilization of a dataset. Consultants are advised to research and make Alphas using datasets with a higher value score. Don't confuse this with Value Factor.

## Data Coverage

Coverage refers to the fraction of the total instruments present in the universe for which the given data field has a defined value. Low coverage fields can be handled by making use of backfill operators like ts_backfill, kth element, group_backfill, etc. Make use of the visualization feature to analyze the coverage of the data fields. Read this BRAIN Forum Post to know more about coverage handling.

## Further Resources

- Building Technical Indicators with Data Fields
- Finite Differences
- Statistics in Alpha Research


## How to use the Data Explorer

✨
    Summary


  
    This article explains how to use Data Explorer to find useful BRAIN data fields based on an investment idea rather than random browsing. It helps users search, filter, and compare datasets by coverage, value score, crowdedness, and terminology so they can identify fields with stronger research potential.

## Data Explorer

Powered by advanced AI technologies, such as NLP, the Data Explorer helps you quickly and accurately identify the data fields to implement your idea.

![DE1.png](https://api.worldquantbrain.com/content/images/uX3FNijw_zpBHgbRrsqABsebM48=/360/original/DE1.png)


### Searching for fields based on an idea

Let’s say you have an Alpha idea using market sentiment. You can easily search for related datasets and data fields in the Data Explorer. Notice that you will have to pre-define region, delay and universe prior to your search. Some data fields are present only in certain regions and delays.

![DE2.png](https://api.worldquantbrain.com/content/images/6MUJQIldo-YDtcPzfaaU8bt7-I8=/361/original/DE2.png)


### Searching for fields based on specific criteria

You can filter data fields based on criteria such as coverage, type, count of Alphas and users. For example, you can search for high coverage data fields from Company Fundamental Data for Equity dataset in CHN region and were used in at least 5 submitted Alphas. You can later sort these data fields by Alpha count to see which fields are used less, i.e., less crowded.

![DE3.png](https://api.worldquantbrain.com/content/images/hjZPx_ax-2exAd5yDSSUrnY2qlA=/362/original/DE3.png)


### Searching and filtering datasets

While you can click on the “browse by category” button, you can also search for datasets using “dataset category” or “dataset name”. This is helpful because it also allows you to filter these datasets by coverage, value score and crowdedness (measured by Alpha and user count). For example, you can search for datasets related to “fundamental” that have more than 100 active users. Note that you have to go to the “Datasets” tab to see the results.

![DE4.png](https://api.worldquantbrain.com/content/images/o-uf3XHqNl96HWC0wmmOlkJ-KCw=/363/original/DE4.png)


## Rule of thumb when searching for data fields

Try to follow the 3Ss rule: keep your searches short, simple and straightforward. Try to use terminologies within your searches to increase the chance of finding the data fields you are looking for. In case you aren’t sure of the correct terminology, first try explaining it using your own words. For example, if you are looking for “insider trading” data but haven’t quite found the phrase, try, “trade by people inside company” and you can achieve the results.

## Maximize your results!

For some well-known concepts, try searching for the abbreviations along with the full name. This simple practice will not only increase your chances of finding the data fields that you are looking for but you can also obtain additional options to choose from. For example, try searching for both “earnings per share” and “eps,” both “implied volatility” and “IV”, etc.
The flowchart below is a suggested research framework with the inclusion of Data Explorer. You can use it as a reference for creating one for yourself.

![data_explorer_flow.png](https://api.worldquantbrain.com/content/images/tUd2maOr6EUN-o_eFmQkLMxBUZ4=/313/original/data_explorer_flow.png)



## Vector Data Fields 🥉

✨
    Summary


  
    This article explains vector data fields and why some datasets must preserve multiple daily observations instead of reducing everything to one value too early. It shows how vec_ operators convert event-level information into usable Alpha inputs, and why these signals often require careful smoothing or decay.
Vector Data are a distinct type of data fields that do not have a fixed size. In such type of data fields, the number of events recorded per day per instrument varies, so they are typically stored in a vector. This is unlike regular matrix data that you work with, which has one value per day per instrument. For example: If a dataset covers news data, it could be a vector because for each instrument there can be different number of news/events happening hence, covering such information in a matrix data tends to result in missing useful information. For example, a vector field reporting multiple news events for a single instrument in a day.

Now, whenever you write an Alpha expression, the end result is a matrix of Alpha values which is the position that is taken in the market. And all the operators on platform are made for matrix input, hence use the matrix operator only after using the vec_ operators to convert the vector data field to matrix field. This is done by aggregating vector for each day and instrument into a single value like a matrix has. The same is depicted in figure below:

![vector desc.png](https://api.worldquantbrain.com/content/images/9Sm7kRCELQv-CNQI9qqQd8Fb3G8=/160/original/vector_desc.png)

Following are the different operators to convert vector data field into a matrix each differing in the way vector for a particular date and instrument is aggregated to a single value:




Operator
Description




vec_avg(x)
Taking mean of the vector field x



vec_choose(x,nth=k)
Choosing kth item(indexed at 0) from each vector field x



vec_count(x)
Number of elements in vector field x



vec_ir(x)
Information Ratio (Mean / Standard Deviation) of vector field x



vec_kurtosis(x)
Kurtosis of vector field x



vec_max(x)
Maximum value form vector field x



vec_min(x)
Minimum value form vector field x



vec_norm(x)
Sum of all absolute values of vector field x



vec_percentage(x,percentage=0.5)
Percentile of vector field x



vec_powersum(x,constant=2)
Sum of power of vector field x



vec_range(x)
Difference between maximum and minimum element in vector field x



vec_skewness(x)
Skewness of vector field x



vec_stddev(x)
Standard Deviation of vector field x



vec_sum(x)
Sum of vector field x




 

Some examples:


- nws12_afterhsz_1_minute is a field which gives the percentage change in price within first minute of news release. There can be many news items per day for different instruments. Hence, the count of news can be different for different instruments. Suppose we want to apply a reversion/momentum predictor idea i.e. a general observation that when a stock has high intensity, it follows momentum and when a stock has low news intensity, it follows reversion, we require news count data. For this, we need to use vec_count functions on nws12_afterhsz_1_minute (or rather any similar field like nws12_afterhsz_10_min or nws12_afterhsz_120_min) field. This will convert vector of percentage changes to count of such occurrences. You can use vec_count(nws12_afterhsz_120_min) for getting news count. Below are the plots for average value and turnover of vec_count. You can see the raw turnover is very high and sometimes touching 200%. It tends to be necessary to reduce its turnover using decay operators before combining it with base data or other fields to make Alphas.


- ONLY FOR CONSULTANTS WITH ACCESS TO CONSULTANT DATASETS: scl15_d1_sentiment is a field which gives sentiment score of various events in a day. Since we can take only one position for each instrument, as an input as well, we just need one value of sentiment. For AAPL for certain date, if there are 5 sentiment scores and we have to use just one, generally mean of all those scores can be reasonable representative of sentiment in that entire day. So, to convert this sentiment vector to a matrix field, we will use vec_avg(scl15_d1_sentiment). If you think a median could be a better representative, you can use vec_median(scl15_d1_sentiment) instead. Below are again the average value and turnover plots for the vec_avg field. Average value hovers densely  around 15,000 and turnover around 130%. Here as well, you need to reduce turnover by using ts_rank or ts_decay in your Alpha expression.


## Group Data Fields 🥈

✨
    Summary


  
    This article explains group data fields and why comparing stocks against true peers, such as industries or sectors, can produce more meaningful Alpha signals than market-wide comparisons. It shows how group fields, custom buckets, densification, and group operators help users build more targeted relative-value signals.

## Group Data Fields

Group Data Fields are fields which have information about instrument segregation into various groups. They are supposed to be used as an input to the group operator. Some grouping type fields are industry, subindustry and sector.
Group Data Fields are available across various datasets. For instance, commonly used groups such as sector, industry, subindustry, and exchange can be located in the pv1 dataset by applying a type == 'group' filter within Data Explorer. In addition, other group data fields can be discovered by browsing all fields and utilizing the same 'group' filter in Data Explorer.

## How to utilize Group Data Fields


### Using group data fields

Type of field which has more than one value for every date and instrument. Vector data fields have to be converted into matrix data fields using vector operators before using with other operators and matrix data fields. Otherwise, an error message will be returned. Some examples include pv13 and pv17 dataset for USA and ASI.

### Creating new groups

Apart from using group data, you can also create new group using bucket() operator. This operator creates new groups based on value of any data field.
For example:
asset_group = bucket(rank(assets), range="0.1, 1, 0.1")
This will create a new group consisting of 10 buckets based on rank of assets. Stocks with highest assets will be in top bucket and stocks with lowest assets will be in bottom bucket. You can find the full syntax here
Finally, you can use group data directly in grouping operator:
group_zscore(<alpha>, <group>)
Do note, it is a good practice to apply densify() operator to groups before using them. Densify operator removes empty groups and improves Alpha performance. You can read more about it here
The group operator will hence be written as:
asset_group = bucket(rank(assets), range="0.1, 1, 0.1");
 group_zscore(<alpha>, densify(asset_group))

## Group Operators

Group operators are a type of cross-sectional operator that compares stocks at a finer level, where the cross-sectional operation is applied within each group, rather than across the entire market. One such example is group_rank vs rank, where in group_rank, the instruments are allocated to their specified group, then within each group, it ranks the instruments based on their input value, as compared to rank, where the ranking is done across all instruments.


## Option6 Implied volatility (IV)

✨
    Summary


  
    This article explains the Option6 implied volatility dataset and why the most useful questions often involve the shape, forecast, and confidence of the volatility surface rather than today’s IV level alone. It helps users understand which fields are better suited for forecasting, filtering, neutralization, and avoiding noisy short-window signals.
Option6 Implied volatility (IV) is one of the most studied numbers in equity markets. But it is also closely tied to its own past. The interesting questions in vol research are rarely "what is IV today?". They are "what does the shape of the surface tell us?", "what does the model think IV could be in 20 days?", and "how sure is the model in that view?".
The Option6 dataset is built around those questions.

## Dataset Highlight

The Option6 dataset sits under the Option category > Option Volatility subcategory.
- Data Type: MATRIX only
- Delays: 0 (131 Fields) and 1 (133 Fields)
- Universes: TOP3000, TOP500, TOP200, TOP1000, TOPSP500, TOP2000
- Coverage: 95% on USA/D1 and 97% on USA/D0

## Dataset Feature

The Option6 fields fall into six families. Knowing which family a field belongs to is the most useful thing you can do before building an Alpha.

### Constant-Maturity Implied Volatility

he IV surface is interpolated to fixed tenors. The at-the-money level is then published. The main fields are opt6_30div (short-dated constant-maturity implied volatility; the field name says "30" but the underlying window is 20 days - use it as your short-dated anchor) and opt6_vimta3m (at-the-money implied volatility for options expiring in the third calendar month). A 1-month range percentile, opt6_ivpctile1m, is also published. These series move slowly by construction. The interpolation acts as a filter. So they behave like macro-style data. Time-series operators on a quarter window tend to work better than short-window deltas.

### Volatility Surface Shape (Skew, Slope, Curvature)

The IV surface is parameterized as a level, a slope (skew across strikes), and a derivative (curvature). The slope cluster comes pre-aggregated. You get opt6_slopeavg1m and opt6_slopeavg1y (rolling averages), opt6_slopestd1y (its yearly dispersion), opt6_slopepctile (one-year percentile rank), and opt6_slopeinf (the implied infinite slope). For curvature you get opt6_derivinf (the implied derivative of the surface extrapolated to the infinite-strike limit) and opt6_vired, which measures how quickly the vol smile tilts as you move away from at-the-money toward out-of-the-money calls. A large opt6_vired means the smile bends sharply; a small one means it is nearly flat. The slope captures the demand for downside puts versus upside calls. The derivative captures the demand for tail risk versus body. These shape signals are richer than raw IV. They tend to mean-revert at the sector level.

### Forecast Family

This is the defining feature of the dataset. It carries 20-day forward forecasts of both historical realized volatility and implied volatility, plus the goodness of fit of those forecasts. Fields with fcst in the name belong here. Two key ones are opt6_2rtscf (R-squared of the 20-day realized-volatility forecast - how well the model predicted where realized vol landed) and opt6_fcstr2imp (R-squared of the implied-volatility forecast - how well the model predicted where implied vol landed 20 days later). The R² fields are not directional. They are confidence signals. A stock whose forecast R² has been steady and high is a stock where the options model is "in regime" and signals from this dataset carry more weight. That makes them ideal trade_when gates.

### Earnings-Effect Series

A real strength of this dataset is that many series come in both "with earnings" and "ex-earnings" variants. opt6_impliediee is the market-implied earnings effect. It is solved from a term-structure equation where the earnings effects adjust the months affected by earnings. opt6_absavgernmv is the average percentage absolute stock-price move tied to the next earnings announcement. opt6_lastern gives the date of the last earnings release. (Note: opt6_nexterntod and opt6_lasterntod are flagged as deprecated in the field descriptions - avoid them.) These are options model inputs computed continuously from the live option surface, not sparse event-driven fields. They do not need aggressive backfilling - a short ts_backfill of 5 days is enough to handle the occasional missing day

### Dividend Cluster

Often overlooked. The dataset publishes the annualized dividend yield (opt6_divyield), the dividend frequency (opt6_divfreq), and the dividend amount (opt6_divamt) as inputs to the options pricing engine. These are really fundamental data riding inside an options dataset. They are less crowded than the equivalent fields in pure fundamental datasets. The dividend group is one of the most rewarding starting points in the dataset.

### Cross-Asset Ratios

For most key metrics, the dataset publishes the ratio against SPY and the ratio against the matched sector ETF, along with 1-month and 1-year averages of those ratios. The fields share an iv...ratio... pattern: opt6_ivspyratio, opt6_ivspyratioavg1y, opt6_ivetfratio, opt6_ivetfratioavg1m. Pair correlations like opt6_correlspy1m and opt6_correletf1y go with them. Using a ratio field means the cross-asset adjustment is already done for you. Then neutralizing such a signal at the market level is often cleaner than at the sector level.

## Usage Advice

- Backfill sparingly. Option6 fields update continuously from the live option surface, so long backfill windows introduce stale option pricing assumptions. A short ts_backfill of 5 days is enough to handle occasional missing days. The interpolated IV fields and forecast R² fields are dense and need no backfill at all.

- Neutralization. We recommend Market or Sector for option datasets. As a rule, signals built on raw vol-surface fields (slope, IV level, derivative) benefit from Sector neutralization, since volatility is priced sector by sector. Signals built on the *ivspyratio* or *ivetfratio* fields already have the market exposure removed. So Market neutralization is the cleaner pair.

- Watch the timescales. The constant-maturity IV fields and the ratio averages (avg1m, avg1y) are already smoothed. A ts_mean on top is redundant. Prefer ts_delta, ts_av_diff, or ts_zscore over windows on the order of a quarter. Asking "what changed in the last 5 days?" mostly measures noise on these series. Asking "where does today sit relative to the last 60 days?" measures signal.

- Be cautious with ts_corr between two Option6 fields. Many fields are mechanically related. IV is anchored to HV. Slope is bounded by surface shape. Correlations between them tend to capture the dataset's internal structure rather than any real cross-asset behaviour. Prefer ts_regression(..., rettype=0) to extract the residual part. Or take the standardized spread: subtract(ts_zscore(X, 60), ts_zscore(Y, 60)).

- Use forecast confidence as a filter. Stocks with steadily high opt6_fcstr2imp over the last quarter are stocks where the volatility model is "in regime". Many soft signals improve sharply when gated by trade_when(ts_mean(opt6_fcstr2imp, 60) > 0.5, signal, -1). This is a quiet but powerful technique.


# 【Getting Started】advanced-topics


## Must-read posts: How to improve your Alphas🥉

✨
    Summary


  
    This article covers a curated set of must-read posts for users who want to improve Alphas before submission. It explains why durable research habits—raising Sharpe, improving returns, lowering correlation and turnover, smoothing PnL, choosing neutralization carefully, and avoiding overfitting—matter more than any single dataset or operator.
The transition you make from being a user to a consultant is not straightforward since you will work on many open-ended problems in the process of making alphas. There are no right or wrong answers in the alpha-making process since quant research is a mixture of creative and scientific thinking.
Typically, the alpha research cycle is comprised of 3 stages:
- Coming up with an intuitive alpha idea;
- Implementing it using the available datasets and operators; and
- Optimizing the parameters and neutralization settings of the alpha in order to submit it in its best form.
While the alpha idea, datasets and operators keep changing, the techniques and methodologies needed to achieve the three remain largely the same. Hence, the following posts are a generic guide for your alpha research journey and will act as solid foundations for you:
How to get a higher Sharpe
How to potentially increase returns of an alpha
How to reduce correlation of an alpha
How to reduce turnover
How to potentially decrease PnL fluctuations
How to gain intuition for Neutralization
How to avoid overfitting
These readings answer some of the most common problems faced during the process of making alphas. Incorporating the practices suggested above should assist you in your journey with WorldQuant Brain, and may lead to significantly better results in the long run.


## Neutralization 🥉

✨
    Summary


  
    This article explains neutralization and why removing group-level exposure helps an Alpha focus on stock-specific differences rather than broad market, sector, or industry moves. It shows how BRAIN’s group hierarchy and neutralization tools can make signals more balanced and less vulnerable to common shocks.
I. Basic Neutralization:
Neutralization is an operation in which the raw Alpha values are split into groups, and then normalized (the mean is subtracted from each value) within each group. The group can be the entire market, or the groups could be made using other classifications like industry or sub-industry.
This is done to focus on the relative returns of stocks within the group, and minimize risk exposure to the returns of the group. As a consequence of neutralization, the portfolio is half long, half short, and may guard the portfolio from market or industry shocks.
For example, while trading, we don't want to bet in the direction of market, in order to minimize "market risk". This is done by taking equal long and short positions, i.e. amount invested in long positions is roughly equal to that in short positions. This is called "market neutralization". In order to do this in BRAIN platform, we set Neutralization = market (or industry or sub-industry, as desired) in the simulation settings.
In addition to market neutralization, Sector, industry, and subindustry neutralization are present on BRAIN. Examining the hierarchy on the BRAIN, a sector is a super set of an industry, which in turn is a super set of a subindustry. For example, industrials is a sector that includes the machinery industry, within which the agricultural and farm machinery subindustry resides.
Suppose we have Alpha = -ts_delta (close, 5), where Alpha is the vector of values. Setting neutralization = market, would make the mean of the Alpha vector equal to zero, i.e. the Alpha vector would undergo the change: Alpha = Alpha - mean(Alpha).
This new vector is then normalized and scaled to booksize. The portfolio thus formed would contain equal money invested in long and short positions, and can be used to calculate that day's PnL.
When you simulate an Alpha, the platform automatically performs some operations in Setting on your submission. "Neutralization in Simulation Settings" neutralizes your alpha as the last step in the operations. This ensures that your Alpha is long short neutral.
“Neutralization in Simulation Settings” and ‘group_neutralize(x, group)’ use the same operation.
When to use group_neutralize: You can use group_neutralize(x, group) when you want to apply neutralization in a more granular fashion on your Alpha with different values of group.
What settings to use with group_neutralize: If you use `group_neutralize(x, group)` as the last operator, you can set “None” in Neutralization, “0” in Decay and “0” in Truncation in Simulation Settings ( value 0 will disable decay and truncation operators) . You can insert a decay/truncation operator directly in your alpha expression before group_neutralize.
Are ‘group_neutralize(x, group)’ and “Neutralization in Simulation Settings” interchangeable?
Yes, for example:
Suppose we have Alpha = -rank(ebit/capex), where Alpha is the vector of values.
alpha1 = -zscore(ebit/capex) with industry in Neutralization “0” in Decay and “0” in Truncation in Simulation Settings
alpha1 = group_neutralize(-zscore(ebit/capex),industry) “None” in Neutralization, “0” in Decay and “0” in Truncation
Tips:
- Always pick a value for neutralization; only leave it as None if neutralization is manually incorporated in the Alpha.
- Try larger stock groups for more liquid universes that have less number of stocks since we want to have the decent number of stocks in each group
- Try smaller stock groups for illiquid universes
- Use ‘country’ and ‘exchange’ neutralization options for EUR, ASI regions

Below are some of the recommended neutralization based on the dataset category. We highly recommend you to try these in your research
Dataset
Market
Sector
Industry
Subindustry
Remarks




Fundamental Datasets


✔️

Fundamentals of a company can affect stock price in a different way depending on the industry, so an industry neutralization is recommended. 



Analysts Datasets


✔️

Analyst datasets provide an estimate of future fundamental data, hence an industry neutralization is recommended here as well



Model Datasets
✔️
✔️
✔️
✔️
Model datasets can be extremely variable depending on the subcategory of the dataset available. Try experimenting with different neutralization categories based on those subcategories to find the best result. 



News Datasets



✔️
News could have very different impact on different companies, based on their subindustry. Impact of a CEO change can be different for Twitter and Apple Inc even though both are in the broader Tech industry. Hence, try neutralizing for subindustry.



Option Datasets
✔️
✔️


For Options datasets, we suggest neutralizing for Market or Sector, because the impact of options on a stock price is almost similar across broader industries.



Price Volume Datasets
✔️
✔️


Generic ideas work well across all instruments, using Industry or Subindustry neutralization could reduce the performance. 



Social Media Datasets


✔️
✔️
Social media impact could have different impact on different companies, based on the subindustry, so try neutralizing at the subindustry level.  You can also try neutralizing at the industry level as well depending on how broadly applicable the news is.



Institutions Datasets

✔️
✔️

Depends on the type of institution datasets available, who provides them, and its implications. Test out neutralizations for Sector or Industry.



Short Interest Datasets


✔️

Industry neutralization is recommended for Short Interest datasets. Try others as well!



Insider Datasets


✔️
✔️
Insider news will not necessarily affect each company in a similar way, since it is based on the industry or subindustry. Hence, neutralize for those categories with these datasets.  



Sentiment Datasets


✔️
✔️
Similar to insider/social media, sentiment could have different impact on different companies, based on the industry or subindustry, so neutralize for those categories.



Earnings Datasets


✔️

For Earnings datasets, Industry neutralization recommended, similar to Fundamental datasets



Macro Datasets
✔️
✔️
✔️

Sector/Market/Industry are macro-economic activities, so neutralizing Macro datasets for those categories will be best. There is not much difference across subindustries.


## D0

✨
    Summary


  
    This article introduces D0 Alphas and explains why using same-day information near the market close can help capture opportunities that Delay-1 Alphas miss. It focuses on how D0 data can respond faster to events such as earnings surprises, while requiring extra attention to liquidity, turnover, and regional rules.
Introduction to D0
Both Delay-0 and Delay-1 Alphas[1] (referred to as D0 and D1 Alphas respectively throughout) try to capitalize by rebalancing the Alpha positions daily. D0 Alphas are Alphas that also try to benefit from using the most recent information. These Alphas utilize the same available data during the day and usually simulate trades some period before the market close.
The below illustration gives you a glimpse of how D1 and D0 Alphas differ. The D1 Alpha's positions are determined by the prior day's data, while D0 Alpha's positions are calculated using the latest data on the same date

![alpha_d0_1.jpg](https://api.worldquantbrain.com/content/images/t4XSQ9orx-KsSzSyUkay8lNqYB0=/276/original/alpha_d0_1.jpg)

The D0 Alpha can typically react faster to spontaneous events in the market, so it can capture stock returns that realize faster in a shorter time horizon, such as earnings surprises, a company's new product announcement(s), or other macroeconomic news.
To go a bit more in-depth, an Alpha’s simulated PnL can decompose into two categories: the simulated trading PnL and the holding PnL. For a daily Alpha on BRAIN (the D1 and D0 Alpha), the PnL typically mainly comes from the holding PnL. The purpose of D0 Alphas is to try to capture more holding PnL with a longer holding period. Besides, there is a phenomenon in the financial market called "Overnight Returns" where the stock price changes in the after-hours session due to companies often releasing news/reports after market close, which is not captured by D1 Alphas.
Moreover, the D0 Alphas enter simulated trades before their D1 Alpha counterparts, so they're expected to have higher performance.
[1] WorldQuant defines “Alphas” as mathematical models that seek to predict the future price movements of various financial instruments.

![alpha_d0_2.jpg](https://api.worldquantbrain.com/content/images/loqgEpdvVljRNNOUPLJbCSM3oSM=/277/original/alpha_d0_2.jpg)

Because of the nature of D0 Alphas, only a subset of the dataset has D0 data fields. Please check the dataset page or data explorer to get such data. Currently, D0 Alphas are only available for the USA, EUR, and CHN regions.
Tips and Tricks for Researching D0 Alphas
Alphas that try to capture some financial event premium can work well in D0, like M&A events, earnings announcements, stock repurchases, etc. Try to utilize the trade_when operator to capture these Alphas.
For the regions with price limits like CHN, if a stock reaches the price limit, the Alpha shouldn't change the position for that particular stock.
Since the submission criteria for D0 Alphas are high, it's not easy to start researching D0 Alpha ideas at first. One way to approach this problem is to re-simulate all your D1 Alphas in D0 settings, try to reimplement the ideas in D0, or try to change the used data fields to equivalent data fields in D0.
Because the D0 Alphas enter trades near the end of the regular trading hours, to ensure that the Alphas' positions can be filled, you should build Alphas on stocks with a higher liquidity profile (i.e., using a liquid universe like TOP1000 or higher for the USA region).
Alpha Robustness
Due to D0 Alphas normally having higher turnover than D1 Alphas, to compensate for the increasing transaction costs, higher Sharpe and higher returns are required. But there are also other tests that you have to consider, such as the SubUniverse test and the RobustUniverse test for the CHN region. Good performance in the liquid universe means that the Alpha should have higher capacity.
Also, be sure to self-check your Alpha's performance on D1 (if the data field is also available in D1). A good D0 Alpha should also retain some performance in D1, but there may be a decrease in performance.
