# Model portfolios

Six paper-traded model portfolios (South Africa and global, three risk levels each), run by
pre-registered rules. **Research model portfolios, not financial advice.** No real money is traded;
managing other people's money in South Africa requires an FSCA licence.

Built with AI assistance (Claude).

## Result so far

No strategy beat the plain quarterly-rebalanced benchmark in training or in the one-time holdout, so
the live portfolios run the benchmark. See [results/FINDINGS.md](results/FINDINGS.md).

## How it works

1. **Pre-registration** ([PREREGISTRATION.md](PREREGISTRATION.md), [configs/prereg.yaml](configs/prereg.yaml)):
   portfolios, nine strategies with every variant, costs, periods and the selection rule, approved by
   the owner and frozen on 3 December 2026 at commit `9da9e08`, before any return data was downloaded.
   The code refuses to run if either file differs from that commit.
2. **Training tournament** (2010–2018): every variant of every strategy on every portfolio; each
   strategy's variant is chosen by neighbourhood median Sharpe; strategies that beat the benchmark by
   0.05 Sharpe without a drawdown more than 5 points worse are shortlisted (at most four).
   The shortlist is committed before the holdout runs.
3. **Holdout, run once** (2019 to November 2026) on the same data snapshot. Every result is published,
   including failures, with the deflated Sharpe ratio and the Ledoit–Wolf test.
4. **Live paper trading** with the survivors, updated daily.

## Layout

| Path | What |
|---|---|
| `data/download.py` | Downloads prices (Yahoo) and rates (IMF/OECD via DBnomics, FRED fallback). Raw data stays out of git |
| `mp/panel.py` | Monthly sleeve returns in rand and dollars, synthetic SA bonds before 2020 |
| `mp/engine.py` | Portfolios, Regulation 28 limits, the strategies and the monthly simulator |
| `mp/tournament.py` | Training, variant choice, shortlist, holdout |
| `tests/` | Mechanics tests on synthetic data, including a no-look-ahead check |
| `results/` | Metrics and monthly strategy returns written by the runs |

Reproduce: run the `tournament` workflow with stage `training`, then `holdout` with the training run's id.
