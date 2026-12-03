# Findings (training 2010–2018, holdout January 2019 to November 2026)

Research model portfolios, not financial advice. Every rule below was frozen on 3 December 2026
(commit `9da9e08`) before any return data was downloaded. Full tables: [TRAINING.md](TRAINING.md),
[HOLDOUT.md](HOLDOUT.md); machine-readable: [shortlist.json](shortlist.json), [holdout.json](holdout.json).

## Result

**No strategy beat the plain benchmark.** None of the seven contenders cleared the training bar
(+0.05 Sharpe on average with no drawdown more than 5 points worse), so the shortlist was empty.
The holdout was still run once, as declared, and every contender's chosen variant also trailed the
benchmark's Sharpe ratio on average there. Under the pre-registered rule, **the six live portfolios
run the benchmark**: strategic weights, rebalanced quarterly, within Regulation 28 limits.

| Strategy (chosen variant) | Training Sharpe vs benchmark | Holdout Sharpe vs benchmark | Holdout: worst drawdown vs benchmark |
|---|---|---|---|
| 1 Hybrid demon rebalancer (2.5 pp, quarterly) | −0.01 | −0.01 | 0.1 pp deeper |
| 2 Risk parity (36 months) | +0.04 | −0.26 | 0.9 pp deeper |
| 3 Volatility targeting (3 months) | −0.02 | −0.09 | 0.3 pp deeper |
| 4 Trend filter (6 months) | −0.28 | −0.17 | 3.2 pp shallower |
| 5 Dual momentum (6 months, top 5) | −0.21 | −0.08 | 1.2 pp shallower |
| 6 Volatility-scaled trend with bear switch (12 months) | −0.41 | −0.50 | 1.4 pp shallower |
| 7 Rand-hedge rule (6 months, SA only) | +0.01 | −0.08 | 1.5 pp deeper |

Sharpe differences are averages over the portfolios each strategy runs; drawdown columns are the
portfolio where the strategy did worst against the benchmark.

## What is still worth knowing

- **Risk parity came closest in training**, helped by SA portfolios (+0.11 to +0.13 Sharpe), then trailed
  the benchmark by 0.24 to 0.34 Sharpe in five of six portfolios in the holdout. That's the kind of
  in-sample edge the holdout is there to catch.
- **The trend filter cut global drawdowns** from 16–25% to 3–7% in the holdout at a similar Sharpe
  ratio, but it lost heavily in SA portfolios, so it fails the rule, which is judged across all portfolios.
- **Sihlangu's hybrid rebalancer against never rebalancing** (its own hypothesis): in the global
  portfolios over the holdout it raised the Sharpe ratio by 0.10 to 0.16 and cut the maximum drawdown
  by 10 to 14 points, for 1.3 to 1.6 points a year less return. That's consistent with the hypothesis.
  In SA portfolios it made almost no difference (Sharpe −0.03 to −0.04, drawdown within ±0.6 points).
  Part of the global gap is likely never-rebalanced Bitcoin growing well beyond its 2–5% weight,
  which is the kind of risk rebalancing exists to control.
- **Statistical tests on the holdout** (deflated Sharpe ratio against 21–23 trials, Ledoit–Wolf test
  against the benchmark) are in `holdout.json`. No contender shows a significant improvement anywhere.

## Data notes

- Prices from Yahoo Finance, SA rates from IMF statistics via DBnomics (to March 2025) and the same
  IMF T-bill series via FRED after that, with November 2026 carried forward from October.
- SA government bond returns before June 2020 are synthetic, built from the 10-year yield.
- One bad print was corrected by the pre-declared cleaning rule (STX40.JO, 25 April 2025, one day).
  See [data_manifest.json](data_manifest.json).

Built with AI assistance (Claude).
