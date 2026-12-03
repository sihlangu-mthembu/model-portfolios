# Pre-registration: six model portfolios and the strategies that run them

**Status: APPROVED by the owner on 3 December 2026 and frozen at git tag `prereg-frozen`.** Nothing
below had been tested when it was frozen; return data is downloaded only after that tag exists.
`configs/prereg.yaml` holds the same rules in machine-readable form, plus the implementation details
fixed at the same time (section 8). Any later change is recorded as a dated amendment, never a silent edit.

Author: Sihlangu Mthembu. Research only, not financial advice. Built with AI assistance (Claude).

## 1. What this project tests

Which of nine published or home-grown allocation strategies, written down before seeing any data,
improve risk-adjusted returns over a plain fixed-weight portfolio, for South African and global
investors at three risk levels. Strategies that survive a training test and then a one-time holdout
test become the engines of six paper-traded model portfolios with a public daily track record.

## 2. The six portfolios

All weights are percentages. "Offshore" for the SA portfolios is held through US-listed funds converted
to rand at the daily USD/ZAR rate, with a currency conversion cost.

| Asset (data source) | SA Cons | SA Bal | SA Growth | Gl Cons | Gl Bal | Gl Growth |
|---|---|---|---|---|---|---|
| SA large-cap equity (STX40.JO) | 22 | 35 | 42 | | | |
| SA listed property (CSPROP.JO to Feb 2017, then STXPRO.JO) | 5 | 5 | 5 | | | |
| SA government bonds (synthetic from 10-year yield to May 2020, then STXGOV.JO) | 33 | 18 | 8 | | | |
| SA inflation-linked bonds (STXILB.JO, from Feb 2017) | 10 | 5 | | | | |
| SA cash (3-month Treasury bill rate) | 15 | 5 | 5 | | | |
| Gold in rand (GLD.JO) | 5 | 5 | 5 | | | |
| Global equity: US / developed ex-US / emerging (SPY / EFA / EEM, 60/30/10) | 10 | 22 | 30 | 25 | 48 | 67 |
| Global bonds (IEF) | | 5 | 5 | | | |
| US Treasuries 1-3y (SHY) | | | | 25 | | |
| US Treasuries 7-10y (IEF) | | | | 20 | 15 | 8 |
| US Treasuries 20y+ (TLT) | | | | | 7 | 5 |
| US inflation-linked (TIP) | | | | 10 | 5 | |
| US investment-grade credit (LQD) | | | | 10 | 8 | |
| US high yield (HYG) | | | | | 3 | 3 |
| Global property (VNQ 50 / RWX 50) | | | | | 5 | 7 |
| Gold (GLD) | | | | 5 | 4 | 3 |
| Commodities (DBC) | | | | | 2 | 2 |
| Bitcoin (BTC-USD, from Sept 2014) | | | | 2 | 3 | 5 |
| Cash (3-month T-bill, ^IRX) | | | | 3 | | |
| **Volatility target (a year)** | 6% | 10% | 14% | 6% | 10% | 14% |

**Regulation 28 limits, enforced on every SA portfolio at every rebalance:** equity (SA and offshore)
at most 75%, offshore at most 45%, listed property at most 25%, commodities (gold) at most 10%.
**Bitcoin:** global portfolios only, never above its strategic weight (2%, 3% and 5%).

**Missing history rule:** before an asset's data starts, its weight is shared out pro rata across the
portfolio's other assets.

## 3. The strategies

Every strategy outputs target weights for each portfolio on the last trading day of each month and
trades at the next month's first close (no look-ahead). Every strategy obeys the portfolio's limits
above; if a rule would breach a limit, weights are scaled back to the limit and the excess goes to cash.

| # | Strategy | Rule | Variants (all declared now) |
|---|---|---|---|
| B | **Benchmark** (the yardstick, not a contender) | Strategic weights, rebalanced quarterly | 1 |
| R | **Never rebalance** (reference) | Strategic weights at the start, then left to drift | 1 |
| 1 | **Owner's hybrid demon rebalancer** (Sihlangu's Shannon's-demon algorithm) | Rebalance to strategic weights when any weight drifts more than a threshold from its target, and also on a calendar | threshold 2.5 / 5 / 7.5 pp × calendar quarterly / none = **6** |
| 2 | **Risk parity** | Weights proportional to 1 / volatility over a trailing window, within each portfolio's asset list, then mixed with cash to hit the volatility target | window 12 / 24 / 36 months = **3** |
| 3 | **Volatility targeting** | Strategic weights; the risky part is scaled to the portfolio's volatility target using trailing volatility; the rest in cash; no leverage | window 3 / 6 / 12 months = **3** |
| 4 | **Trend filter** | Hold each risky asset at its strategic weight only while its price is above its trailing average; otherwise that weight goes to cash | average 6 / 10 / 12 months = **3** |
| 5 | **Dual momentum** | Rank risky assets by trailing return; hold the top N equally weighted within the risky share, only those beating cash | lookback 6 / 12 months × N 3 / 5 = **4** |
| 6 | **Volatility-scaled trend with a bear switch** (the survivor of the Quantpedia paper, applied to asset classes) | Trend-filtered weights scaled by inverse volatility; if the main equity asset's trailing return is negative, equity weight moves to bonds | equity lookback 12 / 24 months = **2** |
| 7 | **Rand-hedge rule** (SA portfolios only) | Offshore share sits at the portfolio's strategic level, raised by 10 pp (within the 45% cap) while USD/ZAR is above its trailing average, cut by 10 pp while below | average 6 / 12 months = **2** |
| 8 | **AI news signal** (live only) | Each day a language model reads that day's market headlines and scores SA equity, global equity, bonds and gold from −1 to +1; weights tilt by up to ±5 pp. Prompt, model and every score are logged. **No backtest**: it is tracked as a separate shadow portfolio from the first live day | 1 (live) |

Total tested variants: 23 for SA portfolios and 21 for global (the rand-hedge rule is SA-only),
plus the benchmark and the never-rebalance reference. This count is used in the deflated Sharpe ratio.

Strategy 1 is judged against its own stated purpose: Sihlangu's simulations found it raised returns in
only 41% of cases but reduced volatility and drawdowns in most. Its hypothesis is therefore **a higher
Sharpe ratio and a smaller maximum drawdown than never rebalancing, at a similar return**, not a
higher return.

## 4. Data, costs and timing

- **Frequency:** monthly decisions on month-end closes; daily prices are used only to compute monthly
  returns and, for strategy 1, to check drift at each month-end. (The live system also checks drift
  daily; that difference is a known limitation of the test.)
- **Sources:** Yahoo Finance via `yfinance` (adjusted closes), IMF statistics via DBnomics for South
  African 10-year bond and 3-month Treasury bill yields. All free. Raw data is not stored in the repo.
- **Synthetic SA bond return** before STXGOV.JO: monthly return = previous yield / 12 − 7 × change in
  yield.
- **Costs, charged on every rand or dollar traded:** JSE ETFs 0.30%, US-listed ETFs 0.05%, Bitcoin
  0.30%, plus 0.50% currency conversion on any trade in offshore assets for SA portfolios.
- **Training period:** January 2010 to December 2018 (the first lookbacks use 2009 data).
- **Holdout period:** January 2019 to November 2026. Run **once**, after the shortlist is frozen.
- **Live paper trading:** starts the first trading day after go-live, with R1,000,000 per SA portfolio
  and US$100,000 per global portfolio.

## 5. How winners are chosen (decided now)

1. **Pick each strategy's variant on training data only:** the variant whose *neighbourhood* (itself
   and its adjacent settings) has the best median Sharpe ratio across the six portfolios.
2. **Shortlist** the strategies whose chosen variant, on training data, beats the benchmark's Sharpe
   ratio on average across the portfolios by at least 0.05 **and** has a maximum drawdown no more than
   5 percentage points worse than the benchmark's. At most four strategies go through.
3. **Holdout, run once:** a shortlisted strategy **survives** if its average Sharpe ratio across the
   portfolios beats the benchmark in the holdout and its drawdown condition still holds. Report the
   deflated Sharpe ratio and the Ledoit–Wolf test against the benchmark for every survivor.
4. **What runs live:** each portfolio is run by an equal blend of the survivors' target weights,
   checked against its limits. If nothing survives, the portfolios run on the benchmark, and the
   write-up says so.
5. Every strategy's holdout result is published, including the ones that fail.

## 6. What will be published

A daily-updated public page per portfolio (value, return since inception, volatility, drawdown,
holdings, every trade with its reason), the training and holdout results with all failures, and the
code that produced them.

## 7. Limits stated in advance

- Paper trading at closing prices with modelled costs; real fills would differ.
- JSE data before 2009 and SA bond ETF data before 2020 are not available free; the SA bond series
  before 2020 is synthetic.
- 9 to 17 years of data is short for allocation strategies; a strategy can fail the holdout by chance.
- Nothing here is advice. Managing other people's money in South Africa requires an FSCA licence.

## 8. Implementation details fixed before any data (full list in `configs/prereg.yaml`)

- **Volatility** is the standard deviation of monthly returns over the window, annualised (section 4
  says decisions use monthly data). The 3-month volatility-targeting variant therefore uses three
  observations; that is a known weakness of that variant, kept as declared.
- **Execution:** each month's return is split into the first trading day (old weights) and the rest
  (new weights). Series with no daily data (synthetic SA bonds, cash rates) spread the month evenly.
- **Lookbacks with short history:** a sleeve needs at least min(window, 6) monthly observations to be
  used by a strategy; until then its weight is shared pro rata, as in the missing-history rule.
- **Strategies 2 to 7 trade to their targets every month;** the benchmark and strategy 1 trade only on
  their triggers. Costs are charged on every trade.
- **Drawdown test** for the shortlist and the holdout applies in every portfolio, not on average.
- **Neighbourhood:** a variant plus every variant one grid step away in one setting.
- **SA interest rates:** IMF statistics via DBnomics first; if that series is unavailable, the same
  official rates through OECD on DBnomics, then FRED, in the order listed. The manifest records which.
