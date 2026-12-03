# Pre-registration, round 2: four strategies built on round 1's lessons

**Status: APPROVED by the owner on 3 December 2026 and frozen** at the commit that adds this file
and `configs/prereg_round2.yaml`; no round-2 strategy was run on any data before that. Round 1 (`PREREGISTRATION.md`, frozen at
`9da9e08`) and its results stay exactly as published.

Author: Sihlangu Mthembu. Research only, not financial advice. Built with AI assistance (Claude).

## 1. Why a second round, and what it may not do

Round 1 found no strategy that beat the quarterly-rebalanced benchmark. Round 2 openly uses what
round 1 taught us (listed against each strategy below). Because both of us have now seen 2010 to
November 2026, **that period cannot be used as proof**. It is used only to pick each strategy's
setting, and is reported as in-sample. Proof comes from data no one has looked at:

- **Global portfolios:** January 2005 to December 2009, before round 1's start. The US-listed funds
  exist then (the 2008 crash is inside it). Bitcoin, high yield before April 2007, global property
  before January 2007 and commodities before March 2006 did not exist; their weights are shared pro
  rata, as in round 1.
- **SA portfolios:** no untouched history exists (free JSE data starts in 2009). SA versions are
  proven **only live**.
- **Live paper trading** for every round-2 strategy, alongside the benchmark portfolios, from go-live.

## 2. What round 1 taught us

1. Trading to targets every month cost 0.7 to 1.5% a year on the JSE (0.30% plus 0.50% currency on
   offshore trades). Costs alone sank several strategies.
2. The trend filter cut global drawdowns from 16–25% to 3–7% in 2019–2026, but whipsawed in SA.
3. The owner's rebalancer controlled risk well against never rebalancing, but did not beat the
   quarterly benchmark.
4. Three-month volatility estimates were too noisy; the rand-hedge rule added nothing. Both are dropped.

## 3. The strategies

All use round 1's portfolios, weights, Regulation 28 and Bitcoin limits, costs, monthly decisions,
next-month execution and missing-history rule unchanged.

| # | Strategy | Rule | Lesson used | Variants |
|---|---|---|---|---|
| T1 | **Hybrid demon rebalancer with a crash brake** | Owner's rebalancer (drift threshold plus quarterly calendar). While the portfolio's main equity sleeve is below its 10-month average at a month-end, the equity targets are halved and the difference goes to the destination. A change of brake state also triggers a rebalance | 2, 3 | threshold 2.5 / 5 pp × destination bonds / cash = **4** |
| T2 | **Growth-asset trend overlay with a buffer** | Only growth sleeves are filtered (equity, property, commodities, high yield, Bitcoin; in SA portfolios only the offshore equity sleeve). A sleeve leaves for cash when it is more than *b* below its 10-month average and returns when more than *b* above. Bonds and SA sleeves are untouched. Trades only when a signal changes, plus the quarterly rebalance | 1, 2 | buffer 0 / 2 / 4% = **3** |
| T3 | **Core and satellite** | 80% core at strategic weights, 20% satellite run by a signal. Trades only when a sleeve is more than 2.5 pp from the combined target, or at quarter-end | 1, 3 | satellite = trend-filtered strategic weights (10 months) / dual momentum (12 months, top 3) = **2** |
| T4 | **Low-cost risk parity and dual momentum** | Round 1's risk parity (24-month window) and dual momentum (12 months, top 5), but trading only when some sleeve's target is more than the band away from its holding; then trade fully to target | 1 | strategy RP24 / DM12-5 × band 3 / 5 pp = **4** |

New trials: 13. With round 1's, **36 for SA and 34 for global** in the deflated Sharpe ratio. Each
T4 strategy is judged separately (two strategies, two variants each).

## 4. How results are judged (decided now)

1. **Setting:** each strategy's variant is the one whose neighbourhood has the best median Sharpe
   ratio over 2010 to November 2026 across its portfolios (in-sample, as round 1's rule).
2. **Global history test, 2005–2009, run once:** a strategy passes if its average Sharpe ratio across
   the three global portfolios beats the benchmark's and its maximum drawdown is no more than 5
   points deeper in any of them. Deflated Sharpe and Ledoit–Wolf results are reported.
3. **Live:** every strategy's chosen variant paper-trades as a shadow portfolio on all six
   portfolios from go-live, with the same costs. The live benchmark portfolios are unchanged.
4. **Promotion review:** a strategy replaces the benchmark as the engine of a group's live portfolios
   only if, measured from go-live, its average Sharpe ratio beats the benchmark's across the group
   and its drawdown is no more than 5 points deeper in any portfolio, **and**
   - global group: it also passed the 2005–2009 test; reviewed after 12 months live;
   - SA group: reviewed after 24 months live, as there is no history test.
   If several qualify, the group runs an equal blend of them. The review is published either way.

## 5. Limits stated in advance

- Five years of history (2005–2009) is short, and one crash dominates it: a pass shows the strategy
  helps in a crash like 2008, not that it helps in general.
- 12 to 24 months of live results is a small sample; the review rule is a decision rule, not proof.
- Round 2 was designed after seeing round 1. That is stated, not hidden; the untouched data and the
  live record are what make its tests fair.
- Nothing here is advice. Managing other people's money in South Africa requires an FSCA licence.
